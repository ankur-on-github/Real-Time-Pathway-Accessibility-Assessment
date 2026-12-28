"""Reuse M14 endpoints and plane normal. Change only the camera-to-plane distance."""
import csv
import json

import numpy as np

from cache_depth import CACHE
from camera_audit import OUT
from src.ground_plane import fit_plane
from width_calibration import records
from width_audit import OUT as PRIOR
from seoul_benchmark import errors

HEIGHTS = (1.2, 1.5, 1.8)


def unit_width(row):
    if row["plane"] is None:
        return None
    with np.load(CACHE/f"{row['index']}.npz") as data, np.load(
            PRIOR/"boundaries"/f"{row['index']}.npz") as guided:
        beta = fit_plane(data["depth"], guided["mask"], float(data["focal"]))
    if beta is None:
        raise ValueError("Cached fit changed")
    # Plane is beta dot X = 1. Its perpendicular distance is 1 / ||beta||.
    # Every ray intersection scales by the same height ratio.
    return float(row["plane"]*np.linalg.norm(beta))


def study():
    rows = records()
    for row in rows:
        row["unit"] = unit_width(row)
    OUT.mkdir(parents=True, exist_ok=True)
    with (OUT/"heights.csv").open("w", newline="") as f:
        writer = csv.DictWriter(f, rows[0])
        writer.writeheader()
        writer.writerows(rows)
    test = [r for r in rows if r["archive"] != 1 and r["unit"] is not None]
    report = {"M14_plane": errors([r["plane"]-r["field"] for r in test])}
    for h in HEIGHTS:
        report[str(h)] = errors([r["unit"]*h-r["field"] for r in test])
    (OUT/"height.json").write_text(json.dumps(report, indent=2)+"\n")
    print(report)


if __name__ == "__main__":
    study()
