"""Measure floor and boundary agreement. Keep Mobile and Seoul evidence separate."""
import json
from pathlib import Path

import numpy as np

from outdoor_data import OUT
from outdoor_frames import FRAMES, mobile
from src.boundary import counts, metrics
from src.outdoor import fuse


def frames(split):
    signature = json.loads(Path("docs/m13/seoul.json").read_text())["model_signature"].replace("-", "")
    for item, target in mobile(split):
        with np.load(FRAMES/(item["image"]+".npz")) as values:
            if str(values["signature"]) != signature:
                raise ValueError("Unexpected model revision")
            z = values["depth"]
            mask = values["mask"]
            truth = target[0].astype(bool) & (target[1] == 0)
            if mask.shape != truth.shape:
                raise ValueError("Misaligned prediction")
            yield item, truth, mask, z, float(values["focal"]), values["box"]


def evaluate(split):
    totals = np.zeros((2, 6), dtype=np.int64)
    removed = 0
    n = 0
    for _, truth, mask, depth, _, _ in frames(split):
        filtered = fuse(mask, depth)
        if np.any(filtered & ~mask):
            raise ValueError("Veto unexpectedly added free area")
        totals[0] += counts(mask, truth)
        totals[1] += counts(filtered, truth)
        removed += int((mask & ~filtered).sum())
        n += 1
    return dict(frames=n, withheld_pixels=removed, raw=metrics(totals[0]), fused=metrics(totals[1]))


if __name__ == "__main__":
    result = {split: evaluate(split) for split in ("val", "test")}
    (OUT/"masks.json").write_text(json.dumps(result, indent=2)+"\n")
    print(result)
