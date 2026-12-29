"""Time vision kernels and check output equivalence against an earlier run."""
import argparse
from collections import defaultdict
import hashlib
import json
from pathlib import Path
from time import perf_counter_ns

import numpy as np

from map_ground import LIMITS, SCENES, assess_map, fixture
from src.obstacle_detection import _changes, ground_map
from study_access import decode, metadata

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "results/m18"


def mobile_pairs():
    videos = defaultdict(list)
    for rows in metadata().values():
        for row in rows:
            videos[row["source_video"]].append(row)
    for name in sorted(videos):
        rows = videos[name]
        yield decode(rows[0]), decode(rows[1])


def measure(fn, inputs, repeats):
    fn(*inputs[0])
    times = []
    signature = hashlib.sha256()
    for _ in range(repeats):
        current = hashlib.sha256()
        for args in inputs:
            start = perf_counter_ns()
            value = fn(*args)
            times.append((perf_counter_ns() - start)/1e6)
            if isinstance(value, dict):
                current.update(json.dumps(value, sort_keys=True).encode())
            else:
                for arr in value:
                    current.update(str(arr.shape).encode())
                    current.update(arr.tobytes())
        if times and len(times) > len(inputs) and current.digest() != signature.digest():
            raise ValueError("Unstable output")
        signature = current
    return dict(inputs=len(inputs), runs=len(times), median_ms=float(np.median(times)),
                p95_ms=float(np.percentile(times, 95)), sha256=signature.hexdigest())


def check(report, baseline):
    if set(report) != set(baseline):
        raise ValueError("Missing benchmark")
    for name, row in report.items():
        if any(row[k] != baseline[name][k] for k in ("inputs", "runs", "sha256")):
            raise ValueError("Changed benchmark output for " + name)


def run():
    scenes = [fixture(s) for s in (*SCENES, *LIMITS)]
    maps = [(frame, ref, setup, visible) for frame, ref, setup, visible in scenes]

    def project(frame, ref, setup, visible):
        return ground_map(frame, ref, setup, 5, visible=visible)

    grids = [(ground_map(a, b, c, cell, visible=d)[0], cell, 70, 10)
             for a, b, c, d in scenes for cell in (5, 2)]
    return dict(outdoor_changes=measure(_changes, list(mobile_pairs()), 5),
                simulated_mapping=measure(project, maps, 5),
                simulated_route=measure(assess_map, grids, 3))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--baseline", action="store_true")
    args = parser.parse_args()
    report = run()
    if not args.baseline:
        check(report, json.loads((ROOT / "docs/m18/baseline.json").read_bytes()))
    OUT.mkdir(parents=True, exist_ok=True)
    output = OUT / ("baseline.json" if args.baseline else "comparison.json")
    output.write_bytes((json.dumps(report, indent=2)+"\n").encode())
    print(report)
