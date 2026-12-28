"""M14.1 · Validate M13 cache identity and inspect archive 1 independently."""
import csv
import json
from pathlib import Path

import numpy as np

from cache_depth import check_manifest
from seoul_benchmark import read_records, benchmark, errors

OUT = Path("results/m14")


def audit(records):
    fit = [(i, s, w) for i, (a, s, w) in enumerate(records, 1) if a == 1]
    found = sorted(((i, s.width_m-w, s.touches_edge) for i, s, w in fit if s),
                   key=lambda row: -abs(row[1]))
    top = found[:20]
    report = dict(total=len(fit), missing=len(fit)-len(found),
                  over_1m=sum(abs(e) > 1 for _, e, _ in found),
                  top20_edge=sum(edge for _, _, edge in top),
                  top20_under=sum(e < 0 for _, e, _ in top),
                  worst_m=abs(found[0][1]) if found else None)
    for flag, name in [(True, "edge"), (False, "interior")]:
        report[name] = errors([e for _, e, edge in found if edge == flag])
    return report, found


if __name__ == "__main__":
    prior = json.loads(Path("docs/m13/seoul.json").read_text())
    records, version = read_records()
    if version != prior["model_signature"] or check_manifest() != prior["members_sha256"]:
        raise ValueError("M13 inputs changed")
    previous = benchmark(records)["evaluation"]["direct"]
    if not np.isclose(previous["mae_m"], prior["evaluation"]["direct"]["mae_m"]):
        raise ValueError("Cannot reproduce previous benchmark")
    result, ranked = audit(records)
    OUT.mkdir(exist_ok=True, parents=True)
    with (OUT/"largest.csv").open("w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["row", "signed_error_m", "touches_edge"])
        writer.writerows(ranked)
    (OUT/"audit.json").write_text(json.dumps(result, indent=2)+"\n")
    print(result)
