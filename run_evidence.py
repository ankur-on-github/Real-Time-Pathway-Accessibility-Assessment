"""Reproduce the offline M13 comparison. Raw data and checkpoints remain local."""
import argparse
from pathlib import Path
import subprocess
import sys

from report_evidence import render

ROOT = Path(__file__).resolve().parent


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--published", action="store_true",
                        help="Rebuild the report from committed aggregates without models or images.")
    args = parser.parse_args()
    output = ROOT/"results/m13"
    output.mkdir(exist_ok=True, parents=True)
    if args.published:
        result = render(ROOT/"docs/m13")
        target = output/"published.md"
    else:
        # Release CUDA memory between model runs on laptop GPUs.
        for script in ("observe.py", "cache_depth.py", "seoul_benchmark.py", "stress_routes.py"):
            subprocess.run([sys.executable, str(ROOT/script)], cwd=ROOT, check=True)
        result = render(output)
        target = output/"comparison.md"
    target.write_bytes(result.encode())
    print(target)


if __name__ == "__main__":
    main()
