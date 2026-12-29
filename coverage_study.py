"""Exploratory follow-up. The frozen protocol and deployed thresholds are unchanged."""
from collections import Counter
import csv
from pathlib import Path

import numpy as np

from src.experiment import cases
from src.occupancy_grid import FREE, BLOCKED, UNKNOWN
from src.path_assessment import assess


def combine(first, second):
    """Only for aligned observations of the same static ground, never consecutive scenes."""
    if (first.shape != second.shape or first.ndim != 2 or
            not all(np.isin(a, [FREE, BLOCKED, UNKNOWN]).all() for a in (first, second))):
        raise ValueError("Need two aligned occupancy grids")
    if ((first != UNKNOWN) & (second != UNKNOWN) & (first != second)).any():
        raise ValueError("Conflicting observations require review")
    return np.where(first == UNKNOWN, second, first)


def study():
    visible = {}
    rows = []
    with (Path(__file__).parent/"docs/m12/cases.csv").open(encoding="utf8") as f:
        archive = {r["id"]: r for r in csv.DictReader(f)}
    for data, grid in cases():
        name = data["id"]
        width = data["width_cm"]
        base = assess(grid, 5, width, 5, error_cm=5)
        if base.status != archive[name]["connected"] or data["reference"] != archive[name]["reference"]:
            raise ValueError("Original experiment changed")
        row = dict(id=name, truth=data["reference"], reason=base.cause, original=base.status,
                   second_view=base.status, tighter_bound=base.status, both=base.status)
        if data["family"] == "obscured" and not data["hidden"]:
            visible[name[:-1]] = grid
        if base.status == "uncertain":
            updated = combine(grid, visible[name[:-1]]) if data["hidden"] else grid
            row["second_view"] = assess(updated, 5, width, 5, error_cm=5).status
            row["tighter_bound"] = assess(grid, 5, width, 5, error_cm=2).status
            row["both"] = assess(updated, 5, width, 5, error_cm=2).status
        rows.append(row)
    return rows


def summary(rows):
    lines = ["# Exploratory coverage study", "",
             "The second view is a simulated reveal of the same scene. The 2 cm allowance "
             "is hypothetical. No additional measurements were collected. All widths are exact "
             "in the simulator. The original 5 cm setting remains unchanged.", "",
             "| Evidence | Definite | Uncertain | False clear | False block |",
             "|---|---|---|---|---|"]
    for key, title in [("original", "Original"), ("second_view", "Reveal only"),
                       ("tighter_bound", "Assume 2 cm only"), ("both", "Reveal and assume 2 cm")]:
        uncertain = sum(r[key] == "uncertain" for r in rows)
        counts = []
        for truth, error in (("blocked", "passable"), ("passable", "blocked")):
            subset = [r for r in rows if r["truth"] == truth]
            counts.append(f"{sum(r[key] == error for r in subset)}/{len(subset)}")
        total = len(rows)
        lines.append(f"| {title} | {total-uncertain}/{total} ({1-uncertain/total:.1%}) "
                     f"| {uncertain} | {counts[0]} | {counts[1]} |")
    lines += ["", "## Original uncertain decisions", ""]
    reasons = Counter(r["reason"] for r in rows if r["original"] == "uncertain")
    lines.extend(f"- {cause.replace('_', ' ')} · {count}" for cause, count in reasons.items())
    return "\n".join(lines)+"\n"


if __name__ == "__main__":
    results = study()
    output = Path("results/coverage")
    output.mkdir(parents=True, exist_ok=True)
    with (output/"cases.csv").open("w", newline="") as file:
        writer = csv.DictWriter(file, results[0])
        writer.writeheader()
        writer.writerows(results)
    report = summary(results)
    print(report)
    (output/"summary.md").write_bytes(report.encode())
