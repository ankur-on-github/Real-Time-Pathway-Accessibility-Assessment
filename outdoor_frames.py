"""Read only predeclared outdoor scenes. Cache predictions without class targets."""
import csv
import hashlib
import os

import cv2
import numpy as np

from outdoor_data import OUT
from prepare import CACHE, DATA, SOURCE, H, W

FRAMES = OUT/"mobile"


def mobile(split):
    with (SOURCE/"metadata.csv").open(encoding="utf-8-sig") as f:
        meta = {r["image"]: r for r in csv.DictReader(f)
                if r["split"] == split and r["scene"].startswith("outdoor_")}
    with np.load(CACHE/f"{split}.npz") as archive:
        names, targets = archive["names"], archive["target"]
        rows = [(meta[n], targets[i]) for i, n in enumerate(names) if n in meta]
    if len(rows) != len(meta) or len(rows) != {"val": 99, "test": 143}[split]:
        raise ValueError("Incomplete outdoor subset")
    return rows


def cache():
    os.environ.setdefault("CUDA_MODULE_LOADING", "LAZY")
    from src.predictor import Predictor
    from src.walksafe.depth import estimate
    from src.walksafe.models import REVISION
    FRAMES.mkdir(exist_ok=True, parents=True)
    weights = DATA/"model/best.pt"
    predictor = Predictor(weights)
    signature = REVISION+hashlib.sha256(weights.read_bytes()).hexdigest()
    print(predictor.device, flush=True)
    for split in ("val", "test"):
        for i, (item, _) in enumerate(mobile(split)):
            name = item["image"]
            path = FRAMES/(name+".npz")
            if path.exists():
                with np.load(path) as old:
                    if str(old["signature"]) == signature:
                        continue
            frame = cv2.imread(str(SOURCE/"images"/name),
                               cv2.IMREAD_COLOR | cv2.IMREAD_IGNORE_ORIENTATION)
            if frame is None or frame.shape[:2] != (int(item["height"]), int(item["width"])):
                raise ValueError("Invalid source frame")
            z, focal = estimate(frame, H, W, return_focal=True)
            rgb = cv2.resize(frame, (W, H), interpolation=cv2.INTER_AREA)[:, :, ::-1].copy()
            floor, box = predictor(rgb)
            temp = path.with_suffix(".part.npz")
            np.savez(temp, depth=z, focal=focal, mask=(floor >= .5) & (box < .5),
                     box=box >= .5, signature=signature)
            temp.replace(path)
            if (i+1) % 20 == 0:
                print(split, i+1, flush=True)


if __name__ == "__main__":
    cache()
