"""Recheck survey thresholds and route regression separately, render from aggregates."""
import json
from pathlib import Path

from stress_routes import original, noisy, score
from width_calibration import OUT, records
from width_comparison import predictions


def decision(value, radius, threshold):
    if value is None:
        return "missing"
    if value-radius > threshold:
        return "above"
    if value+radius < threshold:
        return "below"
    return "uncertain"


def check(rows, name, radius, threshold):
    labels = [decision(r[name], radius, threshold) for r in rows]
    actual = [r["field"] >= threshold for r in rows]
    hits = sum(r[name] is not None and abs(r[name]-r["field"]) <= radius for r in rows)
    return dict(n=len(rows), available=len(rows)-labels.count("missing"), hits=hits,
                actual_below=actual.count(False), above=labels.count("above"),
                below=labels.count("below"), uncertain=labels.count("uncertain"),
                missing=labels.count("missing"),
                false_above=sum(v == "above" and not a for v, a in zip(labels, actual)),
                false_below=sum(v == "below" and a for v, a in zip(labels, actual)))


def run():
    models = json.loads((OUT/"models.json").read_text())
    rows = predictions(records(), models)
    results = {str(cm): {key: check(rows, key, model["radius_m"], cm/100)
                         for key, model in models.items()} for cm in (80, 90)}
    reference = json.loads(Path("docs/m13/stress.json").read_text())
    for suite, trials in (("paired", original()), ("noise", noisy())):
        if score(list(trials)) != reference[suite]["all"]:
            raise ValueError("Unexpected change in simulated route decisions")
    results["route_regression"] = {k: reference[k]["all"] for k in ("paired", "noise")}
    (OUT/"decisions.json").write_text(json.dumps(results, indent=2)+"\n")


def render(root):
    stats = json.loads((root/"comparison.json").read_text())["combined"]
    decisions = json.loads((root/"decisions.json").read_text())
    lines = ["# M14 · Seoul width results", "",
             "Archives 2 and 3 contain 344 evaluation photographs. All seven methods "
             "returned an estimate on the same 266 photographs. Errors are in centimetres. "
             "Signed bias is positive for overestimation.", "",
             "| Method | Estimated | MAE | RMSE | Bias | Within 3 cm | Matched MAE |",
             "|---|---:|---:|---:|---:|---:|---:|"]
    names = dict(median="Constant median", raw="M13", raw_scaled="M13 scaled",
                 guided="Guided mask", guided_scaled="Guided mask scaled",
                 plane="Ground plane", plane_scaled="Ground plane scaled")
    for key, label in names.items():
        s = stats["available"][key]
        lines.append(f"| {label} | {s['n']} | {100*s['mae_m']:.2f} | {100*s['rmse_m']:.2f} "
                     f"| {100*s['bias_m']:+.2f} | {s['within_3cm']}/{s['n']} "
                     f"| {100*stats['common'][key]['mae_m']:.2f} |")
    lines.extend(["", "## How often does the estimated interval resolve a width threshold?", "",
                  "The interval must lie entirely on one side of the threshold. Equality means "
                  "uncertain. Missing photos remain in the denominator. Every measured sidewalk "
                  "exceeded both thresholds, so the false-above rate is unidentifiable. "
                  "The constant median ignores the photo and cannot identify a narrow stretch.", "",
                  "| Method | References in interval | Missing | Definite at 80 cm | Definite at 90 cm | "
                  "Uncertain at 90 cm | Incorrect below at 90 cm |",
                  "|---|---:|---:|---:|---:|---:|---:|"])
    for key, label in names.items():
        x, y = (decisions[t][key] for t in ("80", "90"))
        def pct(r):
            n = r["above"]+r["below"]
            return f"{n}/{r['n']} ({n/r['n']:.1%})"
        lines.append(f"| {label} | {y['hits']}/{y['available']} | {y['missing']} | "
                     f"{pct(x)} | {pct(y)} | {y['uncertain']} | {y['false_below']} |")
    lines.extend(["", "## Separate simulation regression", "",
                  "We reran the original ground-grid experiment and stress suite without feeding "
                  "photo intervals into the planner. All four M13 methods reproduced their aggregate "
                  "counts. The stress suite includes deliberately incorrect error bounds.", "",
                  "| Suite | Method | Definite | False clear | False block |",
                  "|---|---|---:|---:|---:|"])
    for suite, methods in decisions["route_regression"].items():
        for name in ("original", "combined"):
            r = methods[name]
            lines.append(f"| {suite} | {name} | {r['definite']}/{r['n']} | "
                         f"{r['false_clear']}/{r['blocked']} | {r['false_block']}/{r['passable']} |")
    lines.extend(["", "These are separate outcomes. An image width estimate cannot establish a "
                  "continuous route. Physical calibration remains pending."])
    return "\n".join(lines)+"\n"


if __name__ == "__main__":
    run()
    (OUT/"report.md").write_bytes(render(OUT).encode())
