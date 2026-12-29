"""Frame-level visual restriction labels, not physical passage decisions."""
from collections import Counter
import csv
import json

import cv2
import numpy as np

from outdoor_masks import frames, fuse, OUT
from src.openings import runs
from stress_routes import original, noisy, score

NAMES = ("total", "contiguous", "depth", "connected")


def connected(band):
    """Largest integer pixel radius with 4-connected top-bottom support."""
    h, w = band.shape
    padded = np.pad(band.astype(np.uint8), ((0, 0), (1, 1)))
    distance = cv2.distanceTransform(padded, cv2.DIST_L2, cv2.DIST_MASK_PRECISE)[:, 1:-1]
    low, high = 0, int(distance.max())
    while low < high:
        mid = (low+high+1)//2
        _, labels = cv2.connectedComponents((distance >= mid).astype(np.uint8), connectivity=4)
        if (set(labels[0]) & set(labels[-1])) - {0}:
            low = mid
        else:
            high = mid-1
    return max(0, 2*low-1)/w


def features(mask, z):
    h, w = mask.shape
    region = slice(int(.6*h), int(.8*h)+1)
    raw, filtered = mask[region], fuse(mask, z)[region]

    def bottleneck(band):
        return min(max((b-a for a, b in runs(line)), default=0) for line in band)/w

    return dict(total=float(raw.sum(axis=1).min()/w), contiguous=bottleneck(raw),
                depth=bottleneck(filtered), connected=connected(filtered))


def sample(split):
    items = []
    for item, _, mask, z, _, _ in frames(split):
        if item["status"] not in ("constrained", "clear"):
            raise ValueError("Unknown frame label")
        items.append(dict(scene=item["scene"], label=item["status"],
                          **features(mask, z)))
    return items


def confusion(rows, method, threshold):
    counts = Counter((r["label"], r[method] >= threshold) for r in rows)
    tp, fn = counts["clear", True], counts["clear", False]
    tn, fp = counts["constrained", False], counts["constrained", True]
    balanced = (tp/(tp+fn)+tn/(tn+fp))/2 if (tp+fn)*(tn+fp) else None
    return dict(n=len(rows), clear=tp+fn, constrained=tn+fp, correct_clear=tp,
                correct_constrained=tn, false_clear=fp, false_constrained=fn,
                accuracy=(tp+tn)/len(rows), balanced_accuracy=balanced)


def select(rows, method):
    candidates = {row[method] for row in rows} | {1.01}
    def key(t):
        metrics = confusion(rows, method, t)
        # Exact integer comparison avoids floating point tie-breaking.
        merit = (metrics["correct_clear"]*metrics["constrained"] +
                 metrics["correct_constrained"]*metrics["clear"])
        if metrics["balanced_accuracy"] is None:
            raise ValueError("Need both classes in validation")
        return merit, -metrics["false_clear"], t
    return max(candidates, key=key)


def auc(rows, method):
    """Proportion of clear/constrained pairs ordered correctly, half credit for ties."""
    positive = [r[method] for r in rows if r["label"] == "clear"]
    negative = [r[method] for r in rows if r["label"] == "constrained"]
    if not positive or not negative:
        return None
    return sum((x > y) + .5*(x == y) for x in positive for y in negative)/(len(positive)*len(negative))


def run():
    validation = sample("val")
    thresholds = {m: select(validation, m) for m in NAMES}
    test = sample("test")
    results = {}
    for method, t in thresholds.items():
        results[method] = dict(threshold=t, test_auc=auc(test, method), validation=confusion(validation, method, t),
                               test=confusion(test, method, t),
                               scenes={s: confusion([r for r in test if r["scene"] == s], method, t)
                                       for s in sorted({r["scene"] for r in test})})
    with (OUT/"visual.csv").open("w", newline="") as f:
        writer = csv.DictWriter(f, test[0])
        writer.writeheader()
        writer.writerows(test)
    # Post-hoc diagnosis only. Keep the original threshold and use manual masks.
    manual = []
    for item, truth, _, z, _, _ in frames("test"):
        manual.append(dict(label=item["status"], contiguous=features(truth, z)["contiguous"]))
    diagnostic = confusion(manual, "contiguous", thresholds["contiguous"])
    (OUT/"diagnostic.json").write_text(json.dumps(diagnostic, indent=2)+"\n")
    return results


if __name__ == "__main__":
    result = run()
    from pathlib import Path
    prior = json.loads(Path("docs/m13/stress.json").read_text())
    for suite, trial in (("paired", original()), ("noise", noisy())):
        if score(list(trial)) != prior[suite]["all"]:
            raise ValueError("Simulation regression")
    (OUT/"visual.json").write_text(json.dumps(result, indent=2, allow_nan=False)+"\n")
    for method, entry in result.items():
        print(method, entry["threshold"], entry["test"])
