"""M14.4. Calibrate only on archive 1, separating fit and interval rows."""
import csv
import json
from math import ceil, isfinite
from statistics import median

from cache_depth import check_manifest
from prepare import DATA
from width_audit import OUT
from width_features import METHODS


def positive(text):
    value = float(text)
    if not isfinite(value) or value <= 0:
        raise ValueError("Width must be positive and finite")
    return value


def records():
    if check_manifest() != json.loads((OUT/"boundary.json").read_text())["members_sha256"]:
        raise ValueError("Mismatched images")
    with (DATA/"seoul/pairs.csv").open(encoding="utf8") as f:
        labels = list(csv.DictReader(f))
    with (OUT/"features.csv").open() as f:
        features = list(csv.DictReader(f))
    if len(features) != 514:
        raise ValueError("Incomplete feature file")
    rows = []
    for i, (label, values) in enumerate(zip(labels, features, strict=True), 1):
        if int(values["index"]) != i:
            raise ValueError("Feature order changed")
        archive = label["archive"]
        if archive not in ("imagery_1.zip", "imagery_2.zip", "imagery_3.zip"):
            raise ValueError("Unexpected archive")
        widths = {m: positive(values[m]) if values[m] else None for m in METHODS}
        rows.append(dict(index=i, archive=int(archive[8]), field=positive(label["width_m"]), **widths))
    return rows


def predict(row, model):
    if model["source"] == "median":
        return model["constant"]
    width = row[model["source"]]
    return None if width is None else width*model["factor"]


def fit(rows):
    first = [r for r in rows if r["archive"] == 1]
    train = [r for i, r in enumerate(first, 1) if i % 3]
    reserve = [r for i, r in enumerate(first, 1) if not i % 3]
    models = {"median": dict(source="median", constant=median(r["field"] for r in train),
                             fit_n=len(train))}
    for m in METHODS:
        ratios = [r["field"]/r[m] for r in train if r[m] is not None]
        if not ratios:
            raise ValueError("No training observations")
        models[m] = dict(source=m, factor=1., fit_n=0)
        models[m+"_scaled"] = dict(source=m, factor=median(ratios), fit_n=len(ratios))
    for model in models.values():
        residuals = sorted(abs(value-r["field"]) for r in reserve
                           if (value := predict(r, model)) is not None)
        rank = ceil(.90*(len(residuals)+1))
        if rank > len(residuals):
            raise ValueError("Insufficient calibration cases")
        model.update(radius_m=residuals[rank-1], interval_n=len(residuals))
    return models


if __name__ == "__main__":
    models = fit(records())
    (OUT/"models.json").write_text(json.dumps(models, indent=2, allow_nan=False)+"\n")
    for name, model in models.items():
        print(name, model)
