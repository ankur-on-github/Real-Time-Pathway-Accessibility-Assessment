"""Repeated matched decisions with controlled measurement perturbations."""
from collections import Counter
import csv
import json
from itertools import product
from pathlib import Path

import numpy as np

from src.evidence import route_check
from src.experiment import cases
from src.occupancy_grid import UNKNOWN

ROOT = Path("results/m13")
OFFSETS = (-12, -8, -6, -4, -1, 0, 1, 4, 6, 8, 12)
METHODS = ("original", "reveal", "adaptive", "combined")


def classify(grid, width, residual, second=None):
    options = dict(view=second, registered=True, static=True, age_s=.2)
    first = route_check(grid, width, 1)
    pair = route_check(grid, width, 1, **options) if second is not None else first
    wide = route_check(grid, width, 1, residual_cm=residual) if residual > 5 else first
    if second is None:
        both = wide
    elif residual > 5:
        both = route_check(grid, width, 1, residual_cm=residual, **options)
    else:
        both = pair
    return dict(zip(METHODS, (d.status for d in (first, pair, wide, both))))


def noisy():
    # Instrument class, declared maximum error, signed perturbations.
    # The planner only receives the declared bound, never the true offset or noise.
    for group, bound, errors in (("standard", 5, (-5, 0, 5)),
                                 ("degraded", 10, (-10, 0, 10)),
                                 ("misreported", 5, (-10, 10))):
        for chair, delta, error, hidden in product((70, 80), OFFSETS, errors, (False, True)):
            aperture = chair + 10 + delta
            observed = aperture + error
            grid = np.zeros((24, 140), np.uint8)
            grid[8:16, :140-observed] = 1
            first = grid.copy()
            if hidden:
                first[6:18] = UNKNOWN
            yield dict(group=group, chair_cm=chair, delta_cm=delta, perturbation_cm=error,
                       hidden=hidden, declared_cm=bound,
                       truth="passable" if delta >= 0 else "blocked",
                       **classify(first, chair, bound, grid if hidden else None))


def original():
    previous = {}
    for data, grid in cases():
        name = data["id"]
        extra = {}
        if data["hidden"]:
            extra = dict(view=previous[name[:-1]], registered=True, static=True, age_s=.2)
        else:
            previous[name[:-1]] = grid
        base = route_check(grid, data["width_cm"], 5).status
        pair = route_check(grid, data["width_cm"], 5, **extra).status if extra else base
        yield dict(group=data["family"], id=name, truth=data["reference"],
                   original=base, reveal=pair, adaptive=base, combined=pair)


def score(rows):
    result = {}
    for method in METHODS:
        c = Counter((r["truth"], r[method]) for r in rows)
        blocked = sum(r["truth"] == "blocked" for r in rows)
        unknown = sum(r[method] == "uncertain" for r in rows)
        result[method] = dict(n=len(rows), blocked=blocked, passable=len(rows)-blocked,
                              definite=len(rows)-unknown, uncertain=unknown,
                              false_clear=c["blocked", "passable"], false_block=c["passable", "blocked"])
    return result


def export(name, rows):
    with (ROOT/(name+".csv")).open("w", newline="") as file:
        writer = csv.DictWriter(file, rows[0])
        writer.writeheader()
        writer.writerows(rows)
    groups = sorted({r["group"] for r in rows})
    return {"all": score(rows), **{g: score([r for r in rows if r["group"] == g]) for g in groups}}


if __name__ == "__main__":
    ROOT.mkdir(exist_ok=True, parents=True)
    report = dict(paired=export("paired", list(original())), noise=export("noise", list(noisy())))
    (ROOT/"stress.json").write_text(json.dumps(report, indent=2)+"\n")
    for name, results in report["noise"].items():
        print(name, results["original"], results["combined"])
