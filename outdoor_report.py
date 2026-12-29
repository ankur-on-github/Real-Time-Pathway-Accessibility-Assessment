"""Generate the outdoor comparison from aggregate JSON. Standard library only."""
import argparse
import json
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parent


def render(folder):
    def read(name):
        return json.loads((folder/(name+".json")).read_text(encoding="utf8"))
    depth = read("depth")["pooled"]
    masks = read("masks")["test"]
    spans = read("openings")["test"]
    width = read("width")
    visual = read("visual")
    lines = ["# M16 · Outdoor results", "",
             "## ETH3D depth", "",
             f"17 outdoor pairs supplied {depth['reference']:,} reference pixels. "
             "The errors use only locations supported by both methods. Availability uses all reference pixels.",
             "", "| Method | Available | MAE (m) | RMSE (m) | Mean absolute relative error |",
             "|---|---:|---:|---:|---:|"]
    for key, name in (("mono", "Depth Pro"), ("stereo", "Stereo")):
        r = depth[key+"_matched"]
        lines.append(f"| {name} | {depth[key]['n']/depth['reference']:.1%} | "
                     f"{r['mae_m']:.3f} | {r['rmse_m']:.3f} | {r['abs_rel']:.2%} |")
    lines.extend(["", "## Mobile outdoor test frames", "",
                  "Floor labels exclude annotated obstacle boxes. The width metric compares the longest "
                  "run on each sampled row, counting absent runs as zero. Edge error uses only rows where "
                  "both prediction and reference have a run.",
                  "", "| Mask | Floor IoU | Boundary F1 | Width MAE (px) | Edge MAE (px) | Matched rows |",
                  "|---|---:|---:|---:|---:|---:|"])
    for k, name in (("raw", "Original"), ("fused", "Depth filter")):
        r, s = masks[k], spans[k]
        lines.append(f"| {name} | {r['iou']:.2%} | {r['boundary_f1']:.2%} | {s['width_mae_px']:.2f} "
                     f"| {s['endpoint_mae_px']:.2f} | {s['matched']}/{s['rows']} |")
    lines.extend(["", "## Frame classification", "",
                  "A false clear here means that the method called a frame clear when the annotator "
                  "marked it constrained. It does not establish wheelchair fit. Balanced accuracy "
                  "weights the two labels equally. AUC measures how well scores rank the two labels.",
                  "", "| Score | Threshold | Validation balanced accuracy | Test balanced accuracy | "
                  "Test AUC | False clear | False constrained |",
                  "|---|---:|---:|---:|---:|---:|---:|"])
    for k, r in visual.items():
        t = r["test"]
        lines.append(f"| {k} | {r['threshold']:.5f} | {r['validation']['balanced_accuracy']:.1%} | "
                     f"{t['balanced_accuracy']:.1%} | {r['test_auc']:.3f} | "
                     f"{t['false_clear']}/{t['constrained']} | {t['false_constrained']}/{t['clear']} |")
    diag = read("diagnostic")
    lines.extend(["", "### Why width alone failed", "",
                  "The validation split had only 10 clear frames. It favoured a threshold requiring "
                  "a nearly full-width opening. All four rules missed every clear test frame. "
                  "All 18 incorrect clear calls came from the gate scene.",
                  "", f"With manual masks and the unchanged contiguous threshold, the rule still missed "
                  f"{diag['false_constrained']}/{diag['clear']} clear frames and mislabelled "
                  f"{diag['false_clear']}/{diag['constrained']} constrained frames. "
                  "This follow-up isolates a limitation of the width rule even with annotated boundaries.",
                  "", "## Seoul sidewalk widths", "",
                  f"MAE compares all methods on the same {width['common']} photos. The last columns count "
                  "definite width comparisons among all 344 evaluation photographs, including missing estimates.",
                  "", "| Method | Available | Matched MAE (cm) | Error radius (m) | At 80 cm | At 90 cm |",
                  "|---|---:|---:|---:|---:|---:|"])
    for k, name in (("raw", "Original"), ("fused", "Depth filter"), ("interior", "Exclude clipped spans")):
        r = width[k]
        resolved = []
        for threshold in ("80", "90"):
            d = r["decisions"][threshold]
            n = d["above"]+d["below"]
            resolved.append(f"{n}/{d['n']} ({n/d['n']:.1%})")
        lines.append(f"| {name} | {r['available']['n']} | {100*r['matched']['mae_m']:.2f} | "
                     f"{r['radius_m']:.2f} | "+" | ".join(resolved)+" |")
    lines.extend(["", "Seoul has no below-threshold examples for these widths. The physical false-clear "
                  "rate remains unknown. M5.2 is pending. The separate simulated ground-grid regression "
                  "uses the M13 tests. No photographic measurement is converted to a live route decision."])
    return "\n".join(lines)+"\n"


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--published", action="store_true")
    args = parser.parse_args()
    output = ROOT/"results/m16"
    output.mkdir(exist_ok=True, parents=True)
    if args.published:
        source = ROOT/"docs/m16"
        dest = output/"published.md"
    else:
        for step in ("data", "depth", "frames", "masks", "openings", "width", "compare"):
            subprocess.run([sys.executable, "outdoor_"+step+".py"], cwd=ROOT, check=True)
        source = output
        dest = output/"report.md"
    dest.write_bytes(render(source).encode())
    print(dest)
