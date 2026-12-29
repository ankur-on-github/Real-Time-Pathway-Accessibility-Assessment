"""Run the offline width study or reproduce its report from published numbers."""
import argparse
from pathlib import Path
import subprocess
import sys

from width_report import render


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--published", action="store_true")
    args = parser.parse_args()
    root = Path(__file__).resolve().parent
    out = root/"results/m14"
    out.mkdir(exist_ok=True, parents=True)
    if args.published:
        report = out/"published.md"
        report.write_bytes(render(root/"docs/m14").encode())
    else:
        for task in ("width_audit", "boundary_study", "width_features", "width_calibration",
                     "width_comparison", "width_report"):
            subprocess.run([sys.executable, task+".py"], cwd=root, check=True)
        report = out/"report.md"
    print(report)
