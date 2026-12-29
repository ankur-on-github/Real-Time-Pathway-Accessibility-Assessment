"""M15.6 · Width thresholds for assumed mounting heights. No route inference."""
import csv
import json
from math import ceil

from camera_audit import OUT
from height_study import HEIGHTS
from width_report import check
from seoul_benchmark import errors


def evaluate(rows):
    calibration = [r for r in rows if r["archive"] == 1][2::3]
    evaluation = [r for r in rows if r["archive"] in (2, 3)]
    report = {}
    for height in (None, *HEIGHTS):
        def estimate(r):
            if height is None:
                return r["plane"]
            return None if r["unit"] is None else height*r["unit"]

        residuals = sorted(abs(estimate(r)-r["field"]) for r in calibration if estimate(r) is not None)
        rank = ceil(.9*(len(residuals)+1))
        if rank > len(residuals):
            raise ValueError("Not enough independent residuals")
        radius = residuals[rank-1]
        test = [dict(value=estimate(r), field=r["field"]) for r in evaluation]
        metrics = errors([r["value"]-r["field"] for r in test if r["value"] is not None])
        key = str(height) if height else "M14_plane"
        report[key] = dict(calibration_n=len(residuals), radius_m=radius, metrics=metrics,
                           thresholds={str(t): check(test, "value", radius, t/100) for t in (80, 90)})
    return report


def run():
    with (OUT/"heights.csv").open() as f:
        rows = [dict(archive=int(r["archive"]), field=float(r["field"]),
                     plane=float(r["plane"]) if r["plane"] else None,
                     unit=float(r["unit"]) if r["unit"] else None) for r in csv.DictReader(f)]
    if len(rows) != 514:
        raise ValueError("Incomplete height results")
    report = evaluate(rows)
    (OUT/"decisions.json").write_text(json.dumps(report, indent=2, allow_nan=False)+"\n")
    return report


if __name__ == "__main__":
    for key, value in run().items():
        print(key, value["radius_m"], value["thresholds"]["90"])
