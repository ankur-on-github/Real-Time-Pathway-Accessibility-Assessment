"""Local, image-free timing reports for fixed-window runs."""
import csv
import json
from datetime import datetime

import numpy as np


def summarize(rows, duration):
    report = dict(seconds=duration, displayed=len(rows), assessments_per_second=len(rows)/duration)
    for key in ("queue_ms", "alignment_ms", "mapping_ms", "route_ms", "render_ms", "delay_ms"):
        values = [r[key] for r in rows]
        report[key] = dict(zip(("median", "p95"), np.percentile(values, [50,95]).tolist())) if rows else None
    report["target_met"] = bool(rows and duration >= 60 and report["assessments_per_second"] >= 2
                                and report["delay_ms"]["p95"] < 1000 and not any(r["expired"] for r in rows))
    return report


def export(root, rows, duration, startup, settings, diagnostic, expired):
    folder = root/datetime.now().strftime("benchmark-%Y%m%d-%H%M%S-%f")
    folder.mkdir(parents=True)
    report = summarize(rows, duration)
    report.update(startup_s=startup, settings=settings, diagnostic=diagnostic,
                  expired_before_display=expired)
    if expired:
        report["target_met"] = False
    if rows:
        with (folder/"frames.csv").open("w", newline="", encoding="utf8") as f:
            out = csv.DictWriter(f, rows[0].keys())
            out.writeheader()
            out.writerows(rows)
    (folder/"summary.json").write_text(json.dumps(report, indent=2), encoding="utf8")
    print(folder, report)
