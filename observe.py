"""Evaluate temporal masks on real frames and registered pairs on static simulations."""
import json
from pathlib import Path

import numpy as np

from prepare import CACHE, DATA
from src.experiment import cases, connected
from src.observations import agreement, registered_pair


def mobile():
    from src.predictor import Predictor
    model = Predictor(DATA/"model/best.pt")
    with np.load(CACHE/"test.npz") as data:
        rgb, videos, names, targets = (data[k] for k in ("rgb", "videos", "names", "target"))
    totals = np.zeros((2, 3), dtype=np.int64)
    pairs = 0
    for video in np.unique(videos):
        last = None
        for i in sorted(np.flatnonzero(videos == video), key=lambda i: names[i]):
            current = model.support(rgb[i])
            joint = current
            if last is not None:
                joint = agreement(last[0], rgb[i], last[1], current)
                pairs += 1
            last = rgb[i], current
            floor, boxes = targets[i].astype(bool)
            target = floor & ~boxes
            for j, mask in enumerate((current, joint)):
                totals[j] += [(mask & target).sum(), (mask & ~target).sum(), (~mask & target).sum()]
    metrics = dict(images=len(names), videos=len(np.unique(videos)), pairs=pairs, device=model.device)
    for key, (tp, fp, fn) in zip(("single", "agreement"), totals.tolist()):
        metrics[key] = dict(iou=tp/(tp+fp+fn), precision=tp/(tp+fp), recall=tp/(tp+fn),
                            false_positive_pixels=fp)
    return metrics


def simulation():
    seen = {}
    counts = {k:dict(definite=0, false_clear=0, false_block=0) for k in ("single", "pair")}
    for r, grid in cases():
        new = grid
        if r["hidden"]:
            new = registered_pair(grid, seen[r["id"][:-1]], age_s=.2, registered=True, static=True)
        else:
            seen[r["id"][:-1]] = grid
        for key, view in (("single", grid), ("pair", new)):
            label = connected(view, r["width_cm"])
            counts[key]["definite"] += label != "uncertain"
            counts[key]["false_clear"] += label == "passable" and r["reference"] == "blocked"
            counts[key]["false_block"] += label == "blocked" and r["reference"] == "passable"
    return counts


if __name__ == "__main__":
    result = dict(mobile=mobile(), simulation=simulation())
    print(result)
    out = Path("results/m13")
    out.mkdir(parents=True, exist_ok=True)
    (out/"observation.json").write_text(json.dumps(result, indent=2)+"\n")
