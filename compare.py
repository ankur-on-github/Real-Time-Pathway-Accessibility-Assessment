"""Run summed-width and connected-route checks on identical saved maps."""

import argparse
import csv
from datetime import datetime
from pathlib import Path

import numpy as np

from map_ground import RESULTS, SCENES, LIMITS, assess_map, fixture, ground_map, sections
from src.scoring import report
from src.occupancy_grid import FREE, BLOCKED


def compare(grid, cell=5, width=70, margin=10, extra=0):
    if grid is None:
        return dict(connected="unassessable", summed="unassessable", reason="missing_grid")
    result = assess_map(grid, cell, width, margin, extra)
    required = result["required_cm"]
    error = result["error_cm"]
    observed = result["min_row_total_cm"]
    possible = int((grid != BLOCKED).sum(axis=1).min())*cell
    lower = max(0, observed-error)
    upper = possible+error if possible else 0
    summed = "passable" if lower > required else "blocked" if upper < required else "uncertain"
    return dict(connected=result["status"], summed=summed, reason=result["cause"],
                required_cm=required, error_cm=error,
                connected_cm=result["widest_confirmed_cm"], summed_cm=observed,
                connected_low=result["lower_cm"], connected_high=result["upper_cm"],
                summed_low=lower, summed_high=upper)


def examples():
    # Nominal openings at the contact line, independent of the measured grid.
    for name in (*SCENES, *LIMITS):
        image, empty, setup, visible = fixture(name)
        grid, _ = ground_map(image, empty, setup, 5, visible=visible)
        gap = {"Empty": 180, "Edge box": 120, "Centre box": 60}.get(name, LIMITS.get(name))
        group = {"Empty": "clear", "Edge box": "edge", "Centre box": "split",
                 "Hidden patch": "hidden", "Shadow": "hidden"}.get(name, "limit")
        # Both hidden fixtures start with a physically empty simulated floor.
        truth = "blocked" if gap is not None and gap < 90 else "passable"
        section = list(sections(grid, 5))[20]
        yield name, group, grid, truth, gap, section["largest_cm"] if gap else None
    for offset, truth in [(8, "blocked"), (30, "passable")]:
        # Opposite 70 cm intrusions leave 110 cm by either wall.
        # The close pair has corner distance <90 cm. The long one allows a lateral crossing.
        grid = np.zeros((60,36), np.uint8)
        grid[10:14,:14] = BLOCKED
        grid[14+offset:18+offset,22:] = BLOCKED
        yield f"Stagger {offset*5}", "staggered", grid, truth, None, None


def development(folder):
    for name, group, grid, truth, gap, measured in examples():
        filename = name.replace(" ", "-")+".npy"
        np.save(folder/filename, grid)
        yield dict(scene_id=name, group=group, grid=filename, reference=truth,
                   measured_gap_cm=gap, predicted_gap_cm=measured, **compare(grid))


def trial_rows(manifest):
    with manifest.open(encoding="utf-8-sig", newline="") as f:
        seen = set()
        frozen = None
        for row in csv.DictReader(f):
            name = row["scene_id"]
            if not name or name in seen or row["reference"] not in ("passable", "blocked"):
                raise ValueError("Use unique scene IDs with independent passable or blocked references.")
            seen.add(name)
            if not all(row[k] for k in ("revision", "session", "camera", "resolution", "setup")):
                raise ValueError("Missing capture metadata for "+name)
            settings = tuple(float(row[k]) for k in ("cell_cm","width_cm","margin_cm","extra_error_cm"))
            key = (row["revision"], row["camera"], row["resolution"], settings)
            if frozen is not None and key != frozen:
                raise ValueError("Do not mix settings in one comparison.")
            frozen = key
            grid = np.load(manifest.parent/row["grid"], allow_pickle=False) if row["grid"] else None
            outcome = compare(grid, *settings)
            if grid is None:
                outcome["reason"] = row["reason"] or "missing_grid"
            yield {**row, **outcome}


def paired_maps(folder):
    from PIL import Image, ImageDraw, ImageFont
    from src.visualization import COLOURS
    page = Image.new("RGB", (780, 570), "#f1f6f8")
    draw = ImageDraw.Draw(page)
    def text(x, y, message, size=18):
        draw.text((x,y), message, font=ImageFont.load_default(size=size), fill="#123349")
    text(28, 15, "Same box, different routes   /   Required 90 cm", 25)
    for x, name in [(68,"Edge-box"), (462,"Centre-box")]:
        grid = np.load(folder/(name+".npy"))
        result = compare(grid)
        view = Image.fromarray(np.asarray(COLOURS, np.uint8)[grid])
        page.paste(view.resize((240,400), Image.Resampling.NEAREST), (x,85))
        text(x, 53, name.replace("-", " "), 20)
        text(x, 495, f'Sum   {result["summed_cm"]:g} cm   {result["summed"]}')
        text(x, 526, f'Route   {result["connected_cm"]:g} cm   {result["connected"]}')
    page.save(folder/"pair.png")


def run(folder, manifest=None):
    folder.mkdir(parents=True)
    rows = list(trial_rows(manifest) if manifest else development(folder))
    if not rows:
        raise ValueError("No trials found.")
    with (folder/"observations.csv").open("w", newline="", encoding="utf8") as f:
        writer = csv.DictWriter(f, list(dict.fromkeys(k for row in rows for k in row)))
        writer.writeheader()
        writer.writerows(rows)
    if manifest is None:
        paired_maps(folder)
    report(folder, rows, manifest is None)
    return rows


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--manifest", type=Path, help="Local filled trial manifest")
    args = parser.parse_args()
    out = RESULTS/datetime.now().strftime("comparison-%Y%m%d-%H%M%S-%f")
    run(out, args.manifest)
    print(out)
