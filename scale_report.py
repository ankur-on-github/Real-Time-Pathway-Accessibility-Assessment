"""Reproduce the M15 summary from aggregate results."""
import argparse
import json
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parent


def render(folder):
    def read(name):
        return json.loads((folder/name).read_text(encoding="utf8"))
    results = read("distances.json")
    data = results["pooled"]
    widths = read("decisions.json")
    lines = ["# M15 · Camera geometry and measurement accuracy", "",
             "## Middlebury stereo scenes", "",
             f"Ten scenes supplied {data['valid']} valid reference distances out of 480 targets. "
             f"Errors below use the {data['matched']} point pairs where all five methods gave an answer. "
             "Each method's availability uses all valid targets. Distances are in centimetres.",
             "", "| Method | Available | Mean absolute error | Median absolute error | RMSE | Within 3 cm |",
             "|---|---:|---:|---:|---:|---:|"]
    labels = dict(learned="Depth Pro", intrinsics="Depth Pro with camera intrinsics",
                  anchor="Depth Pro with one known length", both="Depth Pro with both",
                  stereo="Calibrated stereo")
    for key, label in labels.items():
        m = data[key]
        lines.append(f"| {label} | {m['available']}/{data['valid']} | {m['mae_cm']:.2f} | "
                     f"{m['median_abs_cm']:.2f} | {m['rmse_cm']:.2f} | "
                     f"{m['within_3cm']}/{data['matched']} |")
    lines.extend(["", "The known length comes from a separate reference segment in the same scene. "
                  "Stereo uses two calibrated views and can abstain where matching fails. "
                  "Its large RMSE relative to the median reflects occasional large errors.",
                  "", "## Seoul sidewalk widths", "",
                  "The camera height is unknown. These sensitivity tests use identical image boundaries "
                  "and an estimated ground normal. Error statistics use 267 available estimates. "
                  "All 344 evaluation photographs count toward decision coverage, including 77 missing estimates.",
                  "", "| Height assumption | MAE (cm) | Bias (cm) | Within 3 cm | Radius (m) | Definite at 80 cm | Definite at 90 cm |",
                  "|---|---:|---:|---:|---:|---:|---:|"])
    for key, result in widths.items():
        metrics = result["metrics"]
        cells = []
        for threshold in ("80", "90"):
            r = result["thresholds"][threshold]
            n = r["above"]+r["below"]
            cells.append(f"{n}/{r['n']} ({n/r['n']:.1%})")
        name = "M14 implied height" if key == "M14_plane" else key+" m"
        lines.append(f"| {name} | {100*metrics['mae_m']:.2f} | {100*metrics['bias_m']:+.2f} | "
                     f"{metrics['within_3cm']}/{metrics['n']} | {result['radius_m']:.2f} | "
                     + " | ".join(cells)+" |")
    lines.extend(["", "No measured sidewalk was below either threshold. The false-clear rate is therefore "
                  "unavailable. Resolving an interval above a width threshold does not establish route feasibility.",
                  "", "## Decision", "",
                  "Keep M15 offline. Calibrated stereo merits a future field trial. Neither assumed camera "
                  "height nor one reference length reliably corrected single-image estimates. "
                  "No physical field calibration was performed. The live settings are unchanged."])
    return "\n".join(lines)+"\n"


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--published", action="store_true")
    args = parser.parse_args()
    out = ROOT/"results/m15"
    out.mkdir(parents=True, exist_ok=True)
    if args.published:
        source = ROOT/"docs/m15"
        target = out/"published.md"
    else:
        for step in ("camera_audit", "height_study", "stereo_data", "distance_study", "scale_decisions"):
            subprocess.run([sys.executable, step+".py"], cwd=ROOT, check=True)
        source = out
        target = out/"report.md"
    target.write_bytes(render(source).encode())
    print(target)
