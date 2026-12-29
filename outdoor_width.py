"""M16.5. Width error on Seoul with the unchanged M14 split and missing-data policy."""
import csv
import json
from math import ceil

import numpy as np

from cache_depth import CACHE
from outdoor_data import OUT
from seoul_benchmark import errors
from src.openings import openings, visible_width
from src.outdoor import fuse
from width_calibration import records
from width_report import check

METHODS = ("raw", "fused", "interior")


def observations():
    result = []
    for item in records():
        with np.load(CACHE/f"{item['index']}.npz") as data:
            z = data["depth"]
            mask = fuse(data["mask"], z)
            sections = openings(mask, z, float(data["focal"]))
        result.append(dict(index=item["index"], archive=item["archive"], field=item["field"],
                           raw=item["raw"], fused=visible_width(sections),
                           interior=visible_width(sections, interior=True)))
    return result


def evaluate(data):
    reserve = [r for r in data if r["archive"] == 1][2::3]
    test = [r for r in data if r["archive"] in (2, 3)]
    matched = [r for r in test if all(r[m] is not None for m in METHODS)]
    output = dict(evaluation=len(test), common=len(matched))
    for method in METHODS:
        residuals = sorted(abs(r[method]-r["field"]) for r in reserve if r[method] is not None)
        rank = ceil(.9*(len(residuals)+1))
        if rank > len(residuals):
            raise ValueError("Insufficient interval calibration")
        radius = residuals[rank-1]
        output[method] = dict(
            available=errors([r[method]-r["field"] for r in test if r[method] is not None]),
            matched=errors([r[method]-r["field"] for r in matched]),
            calibration=len(residuals), radius_m=radius,
            decisions={str(t): check(test, method, radius, t/100) for t in (80, 90)})
    return output


if __name__ == "__main__":
    samples = observations()
    result = evaluate(samples)
    with (OUT/"width.csv").open("w", newline="") as file:
        writer = csv.DictWriter(file, samples[0])
        writer.writeheader()
        writer.writerows(samples)
    (OUT/"width.json").write_text(json.dumps(result, indent=2, allow_nan=False)+"\n")
    for method in METHODS:
        value = result[method]
        print(method, value["available"], value["matched"]["mae_m"], value["decisions"]["90"])
