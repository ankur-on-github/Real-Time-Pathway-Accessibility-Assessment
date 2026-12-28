"""M13.4. Fit only on archive 1. Preserve unavailable predictions and residuals."""
from collections import Counter
import csv
import json
from pathlib import Path
from statistics import median

import numpy as np

from cache_depth import CACHE, check_manifest
from prepare import DATA
from src.evidence import interval, radius_factor
from src.section import cached


def errors(residuals):
    if not residuals:
        return None
    d = np.asarray(residuals, dtype=float)
    return dict(n=len(d), mae_m=float(np.abs(d).mean()), rmse_m=float(np.sqrt((d*d).mean())),
                bias_m=float(d.mean()), within_3cm=int((np.abs(d) <= .03).sum()))


def evaluate(rows, baseline, factors):
    valid = [(s, w) for s, w in rows if s is not None]
    result = dict(total=len(rows), available=len(valid), missing=len(rows)-len(valid),
                  baseline_all=errors([baseline-w for _, w in rows]),
                  baseline_matched=errors([baseline-w for _, w in valid]),
                  direct=errors([s.width_m-w for s, w in valid]))
    for adaptive, factor in enumerate(factors):
        bounds = [(interval(s, factor, adaptive=bool(adaptive)), w) for s, w in valid]
        hits = sum(lo <= w <= hi for (lo, hi), w in bounds)
        spans = [hi-lo for (lo, hi), _ in bounds]
        result["adaptive" if adaptive else "fixed"] = dict(
            hits=hits, median_span_m=median(spans) if spans else None)
    return result


def benchmark(records):
    train = [(s, w) for a, s, w in records if a == 1]
    test = [(s, w) for a, s, w in records if a in (2, 3)]
    baseline = median(w for _, w in train)
    factors = [radius_factor(train, adaptive=flag) for flag in (False, True)]
    counts = dict(calibration=len(train), available=sum(s is not None for s, _ in train),
                  median_m=baseline, fixed_radius_m=factors[0], adaptive_multiplier=factors[1])
    result = dict(fit=counts, evaluation=evaluate(test, baseline, factors))
    # Diagnostic only. Do not refit or discard difficult views.
    result["diagnostics"] = {}
    for group in ("missing", "edge", "interior"):
        subset = [(s, w) for s, w in test if
                  ("missing" if s is None else "edge" if s.touches_edge else "interior") == group]
        result["diagnostics"][group] = dict(
            n=len(subset), median_field_m=median(w for s, w in subset) if subset else None,
            error=errors([s.width_m-w for s, w in subset if s is not None]))
    for archive in (2, 3):
        result[f"archive_{archive}"] = evaluate(
            [(s, w) for a, s, w in records if a == archive], baseline, factors)
    return result


def read_records():
    with (DATA/"seoul/pairs.csv").open(encoding="utf8") as f:
        pairs = list(csv.DictReader(f))
    expected = {f"imagery_{i}.zip": n for i, n in enumerate((170, 170, 174), 1)}
    if (Counter(r["archive"] for r in pairs) != expected
            or len({r["filename"] for r in pairs}) != 514):
        raise ValueError("Unexpected Seoul archive manifest")
    records = []
    versions = set()
    for i, row in enumerate(pairs, 1):
        path = CACHE/f"{i}.npz"
        with np.load(path, allow_pickle=False) as data:
            versions.add(str(data["signature"]))
        estimate = cached(path)
        width = float(row["width_m"])
        if not np.isfinite(width) or width <= 0:
            raise ValueError("Invalid field width")
        records.append((int(row["archive"][8]), estimate, width))
    if len(versions) != 1:
        raise ValueError("Mixed model versions")
    return records, versions.pop()


if __name__ == "__main__":
    members = check_manifest()
    samples, signature = read_records()
    result = benchmark(samples)
    result["members_sha256"] = members
    result["model_signature"] = signature
    root = CACHE.parent
    with (root/"sections.csv").open("w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["index", "archive", "estimate_m", "field_m", "adaptive_low_m",
                         "adaptive_high_m", "touches_edge", "valid_rows"])
        for i, (a, s, w) in enumerate(samples, 1):
            limits = interval(s, result["fit"]["adaptive_multiplier"]) if a != 1 else None
            writer.writerow([i, a, s.width_m if s else None, w, *(limits or ("", "")),
                             s.touches_edge if s else None, s.valid_rows if s else None])
    (root/"seoul.json").write_text(json.dumps(result, indent=2, allow_nan=False)+"\n")
    print(result["fit"], result["evaluation"])
