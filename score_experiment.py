"""Score the complete, paired M12 run without rerunning inference."""
import csv
import sys
from pathlib import Path

import numpy as np

from src.experiment import cases, FAMILIES
from src.scoring import rate, scores

DEFINITE = {"blocked", "passable"}


def paired(rows, baseline):
    both = [r for r in rows if r[baseline] in DEFINITE and r["connected"] in DEFINITE]
    wins = sum(r[baseline] != r["reference"] and r["connected"] == r["reference"] for r in both)
    losses = sum(r[baseline] == r["reference"] and r["connected"] != r["reference"] for r in both)
    errors = [sum(r[m] != r["reference"] for r in both) for m in (baseline, "connected")]
    return [len(both), *errors, wins, losses, len(both)-wins-losses]


def report(rows):
    expected = list(cases())
    if len(rows) != len(expected) or any(
            any(str(value) != r[key] for key, value in data.items())
            for r, (data, _) in zip(rows, expected)):
        raise ValueError("Missing, reordered or modified reference cases")
    methods = ["local", "summed", "connected"]
    if "ai" in rows[0]:
        methods.append("ai")
    lines = ["# M12.6 · Simulated clearance decisions", "",
             "Times measure grid decisions in ms. AI also includes rendering and inference. "
             "The AI row is a separate transfer test. Coverage means a definite answer.", ""]
    for family in ("all", *FAMILIES):
        group = [r for r in rows if family == "all" or r["family"] == family]
        lines.extend([f"## {family.title()}", "",
                      "| Method | False clear | False block | Uncertain | Invalid | Coverage | "
                      "Blocked coverage | Passable coverage | Median | p95 |",
                      "|---|---|---|---|---|---|---|---|---|---|"])
        for m in methods:
            times = np.array([float(r[m+"_ms"]) for r in group])
            if (not np.isfinite(times).all() or min(times) < 0 or
                    any(r[m] not in DEFINITE | {"uncertain", "unassessable"} for r in group)):
                raise ValueError("Invalid measurement")
            values = scores(group, m)
            for label in ("blocked", "passable"):
                subset = [r for r in group if r["reference"] == label]
                values.append(rate(sum(r[m] in DEFINITE for r in subset), len(subset)))
            values.extend(f"{v:.4f}" for v in np.percentile(times, [50, 95]))
            lines.append("| " + " | ".join([m, *values]) + " |")
        lines.append("")
    lines.extend(["## Jointly definite cases", "",
                  "Wins and losses refer to connected search. Each comparison uses its own subset.", "",
                  "| Baseline | Both definite | Baseline errors | Connected errors | Wins | Losses | Ties |",
                  "|---|---|---|---|---|---|---|"])
    for m in methods[:2]:
        lines.append("| " + " | ".join([m, *map(str, paired(rows, m))]) + " |")
    return "\n".join(lines)+"\n"


if __name__ == "__main__":
    root = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("results/M12/run")
    with (root/"cases.csv").open(encoding="utf8", newline="") as f:
        result = report(list(csv.DictReader(f)))
    (root/"scores.md").write_bytes(result.encode())
