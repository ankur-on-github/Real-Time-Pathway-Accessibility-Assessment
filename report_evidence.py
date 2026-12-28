"""Create a shareable M13 Markdown comparison from aggregate measurements only."""
import json
from pathlib import Path

ROOT = Path("results/m13")


def fraction(n, total):
    return f"{n}/{total} ({n/total:.1%})" if total else "unavailable"


def render(root):
    def read(name):
        return json.loads((root/name).read_text(encoding="utf8"))

    observation = read("observation.json")
    stress = read("stress.json")
    seoul = read("seoul.json")
    mobile = observation["mobile"]
    fit, test = seoul["fit"], seoul["evaluation"]
    lines = [
        "# M13 · What changes when a second observation is available?",
        "",
        "Methods and reproduction steps are in docs/m13/README.md. The planner is in docs/roadmap.md.",
        "",
        "## Mobile Path Passability",
        "",
        f"{mobile['images']} real frames from {mobile['videos']} videos, "
        f"including {mobile['pairs']} consecutive sampled pairs. "
        "Scores measure floor pixels outside obstacle boxes.",
        "",
        "| Mask | Precision | Recall | IoU | False positive pixels |",
        "|---|---:|---:|---:|---:|",
    ]
    for key, title in (("single", "Current frame"), ("agreement", "Temporal agreement")):
        row = mobile[key]
        lines.append(f"| {title} | {row['precision']:.2%} | {row['recall']:.2%} | "
                     f"{row['iou']:.2%} | {row['false_positive_pixels']:,} |")
    lines.extend([
        "", "## Seoul Sidewalk Accessibility", "",
        f"Archive 1 supplied {fit['calibration']} field widths and {fit['available']} usable "
        f"estimates for interval calibration. Its median field width was {fit['median_m']:.2f} m. "
        f"Across archives 2 and 3 the method withheld {test['missing']} estimates. "
        "Errors are in metres. Positive bias means overestimation.",
        "",
        "| Evaluation | Estimates | Direct MAE | Direct RMSE | Bias | Median baseline MAE on same photos | Within 3 cm |",
        "|---|---:|---:|---:|---:|---:|---:|",
    ])
    for key, title in (("archive_2", "Archive 2"), ("archive_3", "Archive 3"), ("evaluation", "Combined")):
        row = seoul[key]
        direct = row["direct"]
        if direct is None:
            lines.append(f"| {title} | 0/{row['total']} | n/a | n/a | n/a | n/a | n/a |")
            continue
        lines.append(f"| {title} | {fraction(row['available'], row['total'])} | "
                     f"{direct['mae_m']:.3f} | {direct['rmse_m']:.3f} | {direct['bias_m']:+.3f} | "
                     f"{row['baseline_matched']['mae_m']:.3f} | "
                     f"{fraction(direct['within_3cm'], row['available'])} |")
    lines.extend([
        "", f"The constant median has MAE {test['baseline_all']['mae_m']:.3f} m "
        "across all evaluation photos. The matched column above excludes missing predictions from both methods.",
        "", "| Width interval | Field widths inside interval among estimates | Median interval length |",
        "|---|---:|---:|",
    ])
    for key in ("fixed", "adaptive"):
        item = test[key]
        length = item["median_span_m"]
        display = f"{length:.2f} m" if length is not None else "unavailable"
        lines.append(f"| {key.capitalize()} | {fraction(item['hits'], test['available'])} | {display} |")
    lines.extend([
        "", "An interval can cover the true width simply by being wide. Read its length alongside its hit rate. "
        "The publisher describes sidewalk width in metres without specifying its exact image row. "
        "The predicted visible opening and the surveyed width may differ. Neither is a complete route label.",
        "", "## Simulated route decisions", "",
        "Each row uses the same cases within its group. The baseline uses 5 cm of total error. "
        "The reveal uses a second static view. Adaptive uses the declared error if larger. "
        "Combined uses both. Withheld cases remain in the denominators.",
        "", "| Scenario | Method | Definite | Uncertain | False clears | False blocks |",
        "|---|---|---:|---:|---:|---:|",
    ])
    for suite, group, name in (("paired", "all", "Original layouts"),
                               ("noise", "standard", "5 cm bound"),
                               ("noise", "degraded", "10 cm bound"),
                               ("noise", "misreported", "10 cm error declared as 5 cm")):
        for method, row in stress[suite][group].items():
            lines.append(f"| {name} | {method} | {fraction(row['definite'], row['n'])} | "
                         f"{row['uncertain']} | {fraction(row['false_clear'], row['blocked'])} | "
                         f"{fraction(row['false_block'], row['passable'])} |")
    lines.extend([
        "", "These are controlled comparisons with repeated layouts. Error frequencies describe "
        "this test set only. A second view cannot correct systematic bias shared by both views. "
        "Field validation and M5.2 remain pending."
    ])
    return "\n".join(lines)+"\n"


if __name__ == "__main__":
    (ROOT/"comparison.md").write_bytes(render(ROOT).encode())
