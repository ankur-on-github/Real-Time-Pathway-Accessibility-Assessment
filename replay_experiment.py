"""Build a standalone paired viewer from the public M12 results."""
import csv
import json
from pathlib import Path

import numpy as np

from score_experiment import report
from src.experiment import cases, local, summed
from src.path_assessment import assess

ROOT = Path(__file__).resolve().parent


def pairs():
    with (ROOT/"docs/m12/cases.csv").open(encoding="utf8", newline="") as f:
        rows = list(csv.DictReader(f))
    report(rows)
    result = []
    for (params, grid), row in zip(cases(), rows):
        width = params["width_cm"]
        decision = assess(grid, 5, width, 5, error_cm=5)
        if [local(grid, width), summed(grid, width), decision.status] != [
                row[k] for k in ("local", "summed", "connected")]:
            raise ValueError("Decision changed for "+row["id"])
        bands = []
        for y, line in enumerate(grid):
            edges = np.flatnonzero(np.diff(np.r_[0, line != 0, 0]))
            for x, end in edges.reshape(-1, 2):
                bands.append([int(x)*5, y*5, int(end-x)*5, int(line[x])])
        route = " ".join(f"{x*5:g},{y*5:g}" for y, x in decision.route)
        row.update(bands=bands, route=route, reason=decision.cause,
                   widest=round(decision.widest_cm, 1), total=decision.total_free_cm)
        if not params["variant"]:
            result.append([row])
        else:
            result[-1].append(row)
    return result


if __name__ == "__main__":
    template = (ROOT/"docs/m12/viewer.template.html").read_text(encoding="utf8")
    payload = json.dumps(pairs(), separators=(",", ":")).replace("<", r"\u003c")
    path = ROOT/"results/M12/compare.html"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(template.replace("/*TRIALS*/[]", payload).encode())
    print(path)
