"""Map and visualise fixed-camera route assessments."""

import argparse
import csv
from datetime import datetime
import json
from pathlib import Path
from typing import NamedTuple
from time import monotonic

import cv2
import numpy as np
from PIL import Image

from calibrate import Calibration, RESULTS, read_image
from src.gap_estimation import sections
from src.path_assessment import assess
from src.obstacle_detection import ground_map
from src.occupancy_grid import BLOCKED, UNKNOWN
from src.visualization import COLOURS, PANEL_SIZE, render

SCENES = ("Empty", "Edge box", "Centre box", "Hidden patch", "Shadow")
LIMITS = {f"Gap {gap} cm": gap for gap in (85, 90, 95)}


def fixture(scene):
    """Independent perspective drawing. Box contact is 100 cm from the entrance."""
    setup = Calibration("m6-synthetic", (640, 500),
                        ((230,80),(410,80),(500,440),(140,440)), 180, 300)
    ref = np.full((500,640,3), (52, 69, 83), np.uint8)
    cv2.fillConvexPoly(ref, np.int32(setup.corners), (200, 206, 202))
    frame = ref.copy()
    visible = np.ones(frame.shape[:2], np.uint8)
    if scene in ("Edge box", "Centre box"):
        # At this depth 1 cm spans 1.5 camera pixels.
        x = 185 if scene == "Edge box" else 275
        cv2.rectangle(frame, (x,190), (x+89,260), (185,65,34), -1)
        cv2.fillConvexPoly(frame, np.int32([(x,190),(x+89,190),(x+80,168),(x+12,168)]),
                           (237,117,64))
    elif scene in LIMITS:
        # At the contact line, the right boundary is x=455. Round to a camera pixel.
        right = round(455 - 1.5 * LIMITS[scene])
        cv2.rectangle(frame, (185,190), (right-1,260), (185,65,34), -1)
    elif scene == "Hidden patch":
        visible[181:290,270:370] = 0
        frame[visible == 0] = 0
    elif scene == "Shadow":
        frame[180:290,270:370] //= 2
    elif scene != "Empty":
        raise ValueError(scene)
    return frame, ref, setup, visible


def move_box(edge, reference, shift):
    """Translate just the synthetic box, leaving the original path edges intact."""
    image = reference.copy()
    y, x = np.nonzero(np.any(edge != reference, axis=2))
    image[y, x+shift] = edge[y, x]
    return image


def assess_map(grid, cell, width, margin, extra_error=0):
    """Preserve the map orientation and export route points in ground centimetres."""
    if not np.isfinite(extra_error) or extra_error < 0:
        raise ValueError("Extra width error must be finite and nonnegative.")
    # Provisional floor from paired 1 cm / 5 cm simulation runs.
    grid_error = max(1.0, cell)
    result = assess(grid, cell, width, margin, error_cm=grid_error + extra_error)

    def xy(point):
        row, column = point
        return [column * cell, row * cell]

    return dict(cause=result.cause, lower_cm=result.lower_cm, upper_cm=result.upper_cm,
                grid_error_cm=grid_error, extra_error_cm=extra_error, error_cm=result.error_cm,
                status=result.status, width_cm=width, margin_per_side_cm=margin,
                required_cm=result.required_cm, widest_confirmed_cm=result.widest_cm,
                min_row_total_cm=result.total_free_cm, cm_per_cell=cell,
                coordinates="x right, y toward exit from entrance left, centimetres",
                route_xy_cm=[xy(point) for point in result.route],
                bottleneck_xy_cm=xy(result.bottleneck) if result.bottleneck else None)


class FrameAnalysis(NamedTuple):
    grid: np.ndarray
    detail: np.ndarray
    rows: list
    row: dict
    decision: dict
    camera: Image.Image
    overhead: Image.Image
    preview: Image.Image


def analyse_frame(frame, ref, setup, name, cell, visible=None, pathway=None, *,
                  width=70, margin=10, extra_error=0, timings=None, predictor=None,
                  change_only=False) -> FrameAnalysis:
    start = monotonic()
    support = predictor.support(frame) if predictor is not None else None
    if change_only:
        if predictor is None:
            raise ValueError("Change evidence requires a predictor")
        # Veto newly lost support only. The geometric visibility mask still applies.
        support = support | ~predictor.support(ref)
    grid, detail = ground_map(frame, ref, setup, cell, visible=visible, pathway=pathway,
                              support=support)
    rows = list(sections(grid, cell))
    # Select a narrow observed section with a contact for the preview.
    contact_rows = [r for r in rows if BLOCKED in grid[r["row"]]]
    row = min(contact_rows or rows, key=lambda r: r["largest_cm"])
    mapped = monotonic()
    decision = assess_map(grid, cell, width, margin, extra_error)
    decision.update(scene=name, setup_id=setup.setup_id, field_validated=False)
    if predictor is not None:
        decision.update(ai_support=True, ai_epoch=predictor.epoch,
                        ai_mode="change" if change_only else "strict")
    assessed = monotonic()
    camera, overhead, preview = render(frame, grid, setup, row, decision)
    if timings is not None:
        timings.update(mapping_ms=(mapped-start)*1000, route_ms=(assessed-mapped)*1000,
                       render_ms=(monotonic()-assessed)*1000)
    return FrameAnalysis(grid, detail, rows, row, decision, camera, overhead, preview)


def run(frame, ref, setup, folder, name, cell, visible=None, pathway=None, *,
        width=70, margin=10, extra_error=0, summary=None, predictor=None, change_only=False):
    grid, detail, rows, row, decision, camera, overhead, preview = analyse_frame(
        frame, ref, setup, name, cell, visible, pathway,
        width=width, margin=margin, extra_error=extra_error, predictor=predictor,
        change_only=change_only)
    folder.mkdir(parents=True)
    np.save(folder/"grid.npy", grid)
    Image.fromarray(np.asarray(COLOURS, np.uint8)[detail]).save(folder/"evidence.png")
    Image.fromarray(np.asarray(COLOURS, np.uint8)[grid]).save(folder/"grid.png")
    camera.save(folder/"camera-overlay.png")
    overhead.save(folder/"overhead-overlay.png")
    preview.save(folder/"comparison.png")
    setup.save(folder/"setup.json")
    report = dict(cm_per_cell=cell, shape=list(grid.shape), preview_row=row["row"],
                  omitted_right_cm=max(0, setup.width_cm-grid.shape[1]*cell),
                  unknown_cells=int((grid == UNKNOWN).sum()), sections=rows)
    (folder/"sections.json").write_text(json.dumps(report, indent=2), encoding="utf8")
    (folder/"assessment.json").write_text(json.dumps(decision, indent=2), encoding="utf8")
    if summary is not None:
        summary.append({key: decision[key] for key in (
            "scene", "cm_per_cell", "width_cm", "margin_per_side_cm", "required_cm",
            "status", "widest_confirmed_cm", "min_row_total_cm", "grid_error_cm",
            "extra_error_cm", "error_cm", "lower_cm", "upper_cm", "cause")})
    print(name, cell, decision["status"], row["intervals_cm"], folder)
    return preview


def example(folder, width=70, margin=10, extra_error=0, *, scenes=SCENES):
    summary = []
    stride = PANEL_SIZE[1]+8
    sheet = Image.new("RGB", (PANEL_SIZE[0], stride*len(scenes)), "#d9e2e8")
    for i, scene in enumerate(scenes):
        frame, ref, setup, visible = fixture(scene)
        for cell in (5, 1):
            view = run(frame, ref, setup, folder/f"{i}-{cell}cm", scene, cell, visible,
                       width=width, margin=margin, extra_error=extra_error, summary=summary)
            if cell == 5:
                sheet.paste(view, (0, stride*i))
    with (folder/"summary.csv").open("w", newline="", encoding="utf8") as output:
        writer = csv.DictWriter(output, fieldnames=list(summary[0]))
        writer.writeheader()
        writer.writerows(summary)
    sheet.save(folder/"examples.png")
    return folder/"examples.png"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--demo", action="store_true")
    parser.add_argument("--limits", action="store_true", help="Simulate 85, 90 and 95 cm openings")
    for key in ("setup", "empty", "current", "visible", "pathway"):
        parser.add_argument("--"+key, type=Path)
    parser.add_argument("--change-only", action="store_true", help="Veto only newly lost AI support")
    parser.add_argument("--model", type=Path, help="Optional AI support for a fixed camera pair")
    parser.add_argument("--cell", type=float, default=5)
    parser.add_argument("--width", type=float, default=70, help="Chair width in cm")
    parser.add_argument("--margin", type=float, default=10, help="Extra cm on each side")
    parser.add_argument("--extra-error", type=float, default=0,
                        help="Additional whole-width error in cm beyond grid uncertainty")
    args = parser.parse_args()
    args.demo = args.demo or args.limits
    if args.change_only and not args.model:
        parser.error("--change-only needs --model")
    if args.model and (args.demo or not args.setup):
        parser.error("--model requires a calibrated fixed camera pair.")
    gui = not any((args.demo, args.setup, args.empty, args.current, args.visible, args.pathway))
    folder = RESULTS/datetime.now().strftime("mapping-%Y%m%d-%H%M%S-%f")
    if gui:
        import tkinter as tk
        from tkinter import filedialog, messagebox, simpledialog
        root = tk.Tk()
        root.withdraw()
        args.width = simpledialog.askfloat("Chair width", "Width in cm", initialvalue=args.width, minvalue=0.01)
        if args.width is None:
            return
        args.margin = simpledialog.askfloat("Side margin", "Extra space per side in cm",
                                            initialvalue=args.margin, minvalue=0)
        if args.margin is None:
            return
        args.demo = messagebox.askyesno("Ground mapping", "Run five synthetic examples?\nChoose No to load your own fixed-camera images.")
        if not args.demo:
            for key, title in [("setup","Calibration setup.json"), ("empty","Empty reference photo"),
                               ("current","Current photo from the same camera")]:
                path = filedialog.askopenfilename(title=title)
                if not path:
                    return
                setattr(args, key, Path(path))
            args.cell = simpledialog.askfloat("Grid scale", "Cell size (cm). Use a multiple of cm/pixel that divides the path length.", initialvalue=5)
            if args.cell is None:
                return
    try:
        if args.demo:
            preview = example(folder, args.width, args.margin, args.extra_error,
                              scenes=LIMITS if args.limits else SCENES)
        else:
            if not all((args.setup, args.empty, args.current)):
                parser.error("Provide --setup, --empty and --current.")
            def mask(path):
                return np.asarray(read_image(path).convert("L")) if path else None
            predictor = None
            if args.model:
                from src.predictor import Predictor
                predictor = Predictor(args.model)
            run(np.asarray(read_image(args.current)), np.asarray(read_image(args.empty)),
                Calibration.load(args.setup), folder, "Fixed camera   /   unvalidated scale",
                args.cell, mask(args.visible), mask(args.pathway), width=args.width, margin=args.margin,
                extra_error=args.extra_error, predictor=predictor, change_only=args.change_only)
            preview = folder/"comparison.png"
        if gui:
            import os
            os.startfile(preview)
    except (ValueError, OSError, cv2.error) as exc:
        if gui:
            messagebox.showerror("Mapping failed", str(exc))
        else:
            parser.error(str(exc))


if __name__ == "__main__":
    main()
