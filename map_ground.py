"""M6 fixed-camera mapping and simulated scene inspection."""

import argparse
import csv
from datetime import datetime
import json
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageOps

from calibrate import Calibration, RESULTS, read_image
from src.gap_estimation import sections
from src.path_assessment import assess
from src.obstacle_detection import ground_map
from src.occupancy_grid import BLOCKED, UNKNOWN

COLOURS = np.array([(207, 238, 226), (39, 64, 84), (248, 185, 83)], np.uint8)
SCENES = ("Empty", "Edge box", "Centre box", "Hidden patch", "Shadow")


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
    elif scene == "Hidden patch":
        visible[181:290,270:370] = 0
        frame[visible == 0] = 0
    elif scene == "Shadow":
        frame[180:290,270:370] //= 2
    elif scene != "Empty":
        raise ValueError(scene)
    return frame, ref, setup, visible


def assess_map(grid, cell, width, margin):
    """Preserve the map orientation and export route points in ground centimetres."""
    result = assess(grid, cell, width, margin)

    def xy(point):
        row, column = point
        return [column * cell, row * cell]

    return dict(status=result.status, width_cm=width, margin_per_side_cm=margin,
                required_cm=result.required_cm, widest_confirmed_cm=result.widest_cm,
                min_row_total_cm=result.total_free_cm, cm_per_cell=cell,
                coordinates="x right, y toward exit from entrance left, centimetres",
                route_xy_cm=[xy(point) for point in result.route],
                bottleneck_xy_cm=xy(result.bottleneck) if result.bottleneck else None)


def panel(frame, detail, grid, name, cell, row, decision):
    paper = Image.new("RGB", (900, 400), "#ffffff")
    draw = ImageDraw.Draw(paper)

    def label(x, y, text, size=16):
        draw.text((x,y), text, font=ImageFont.load_default(size=size), fill="#173246")

    label(16, 10, name, 21)
    label(16, 45, "Camera")
    label(414, 45, "Ground evidence")
    label(628, 45, f"Grid   /   {cell:g} cm cells")
    for x, im, limit in [(16, Image.fromarray(frame), 370),
                         (414, Image.fromarray(COLOURS[detail]), 180),
                         (628, Image.fromarray(COLOURS[grid]), 180)]:
        thumb = ImageOps.contain(im, (limit, 222), Image.Resampling.NEAREST)
        paper.paste(thumb, (x, 74))
        if x == 628:
            y = 74 + int((row["row"]+.5)*thumb.height/len(grid))
            draw.line((x-7,y,x+thumb.width+7,y), fill="#cf3e41", width=2)
            label(x+thumb.width+12, y-10, f"{row['start_cm']:g} cm")
    gaps = " + ".join(f"{v:g}" for v in row["widths_cm"]) or "0"
    label(16, 306, f"Red section    |    Gaps {gaps[:40]} cm    |    Largest {row['largest_cm']:g} cm    |    Total {row['total_cm']:g} cm")
    label(16, 332, "Green = observed free     Dark = contact or boundary     Amber = unknown     Entrance at top of maps", 15)
    label(16, 360, f"{decision['status'].upper()}    /    Required {decision['required_cm']:g} cm"
          f"    /    Widest confirmed route {decision['widest_confirmed_cm']:.1f} cm"
          f"    /    Minimum row total {decision['min_row_total_cm']:g} cm", 17)
    return paper


def run(frame, ref, setup, folder, name, cell, visible=None, pathway=None, *,
        width=70, margin=10, summary=None):
    grid, detail = ground_map(frame, ref, setup, cell, visible=visible, pathway=pathway)
    rows = list(sections(grid, cell))
    # Select a narrow observed section with a contact for the preview.
    contact_rows = [r for r in rows if BLOCKED in grid[r["row"]]]
    row = min(contact_rows or rows, key=lambda r: r["largest_cm"])
    decision = assess_map(grid, cell, width, margin)
    decision.update(scene=name, setup_id=setup.setup_id, field_validated=False)
    preview = panel(frame, detail, grid, name, cell, row, decision)
    folder.mkdir(parents=True)
    np.save(folder/"grid.npy", grid)
    Image.fromarray(COLOURS[detail]).save(folder/"evidence.png")
    Image.fromarray(COLOURS[grid]).save(folder/"grid.png")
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
            "status", "widest_confirmed_cm", "min_row_total_cm")})
    print(name, cell, decision["status"], row["intervals_cm"], folder)
    return preview


def example(folder, width=70, margin=10):
    summary = []
    sheet = Image.new("RGB", (900, 408*len(SCENES)), "#d9e2e8")
    for i, scene in enumerate(SCENES):
        frame, ref, setup, visible = fixture(scene)
        for cell in (5, 1):
            view = run(frame, ref, setup, folder/f"{i}-{cell}cm", scene, cell, visible,
                       width=width, margin=margin, summary=summary)
            if cell == 5:
                sheet.paste(view, (0, 408*i))
    with (folder/"summary.csv").open("w", newline="", encoding="utf8") as output:
        writer = csv.DictWriter(output, fieldnames=list(summary[0]))
        writer.writeheader()
        writer.writerows(summary)
    sheet.save(folder/"examples.png")
    return folder/"examples.png"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--demo", action="store_true")
    for key in ("setup", "empty", "current", "visible", "pathway"):
        parser.add_argument("--"+key, type=Path)
    parser.add_argument("--cell", type=float, default=5)
    parser.add_argument("--width", type=float, default=70, help="Chair width in cm")
    parser.add_argument("--margin", type=float, default=10, help="Extra cm on each side")
    args = parser.parse_args()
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
            preview = example(folder, args.width, args.margin)
        else:
            if not all((args.setup, args.empty, args.current)):
                parser.error("Provide --setup, --empty and --current.")
            def mask(path):
                return np.asarray(read_image(path).convert("L")) if path else None
            run(np.asarray(read_image(args.current)), np.asarray(read_image(args.empty)),
                Calibration.load(args.setup), folder, "Fixed camera   /   unvalidated scale",
                args.cell, mask(args.visible), mask(args.pathway), width=args.width, margin=args.margin)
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
