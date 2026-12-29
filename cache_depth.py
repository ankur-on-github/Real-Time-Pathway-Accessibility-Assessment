"""Cache image evidence only. No reference dimensions enter the models."""
import csv
import hashlib
from pathlib import Path
from time import perf_counter

import cv2
import numpy as np

from prepare import DATA
from segment import seoul_frame

CACHE = Path("results/m13/depth")


def check_manifest(cache=CACHE, manifest=DATA/"seoul/pairs.csv"):
    """Bind index-based predictions to the same ordered archive members."""
    with manifest.open(encoding="utf8") as f:
        names = [(r["archive"], r["member"]) for r in csv.DictReader(f)]
    if len(names) != 514 or len(set(names)) != len(names):
        raise ValueError("Incomplete or duplicate Seoul images")
    digest = hashlib.sha256(repr(names).encode()).hexdigest()
    stamp = cache/"members.sha256"
    if stamp.exists():
        if stamp.read_text().strip() != digest:
            raise ValueError("Image order changed. Start with a fresh cache directory.")
    elif any(cache.glob("*.npz")):
        raise ValueError("Unidentified predictions. Start with a fresh cache directory.")
    else:
        stamp.write_text(digest)
    return digest


def infer(rgb, model):
    from src.walksafe.depth import estimate
    h, w = rgb.shape[:2]
    scale = min(1, 512/max(h, w))
    size = round(h*scale), round(w*scale)
    depth, focal = estimate(cv2.cvtColor(rgb, cv2.COLOR_RGB2BGR), *size, return_focal=True)
    mask = cv2.resize(model.support(rgb).astype(np.uint8), size[::-1],
                      interpolation=cv2.INTER_NEAREST)
    return depth, mask, focal


def generate():
    import torch
    from src.predictor import Predictor
    from src.walksafe.models import REVISION
    CACHE.mkdir(parents=True, exist_ok=True)
    check_manifest()
    weights = DATA/"model/best.pt"
    model = Predictor(weights)
    signature = REVISION+"-"+hashlib.sha256(weights.read_bytes()).hexdigest()
    print(torch.cuda.get_device_name() if model.device == "cuda" else "cpu", flush=True)
    start = perf_counter()
    for index in range(1, 515):
        path = CACHE/f"{index}.npz"
        if path.exists():
            with np.load(path) as data:
                if str(data["signature"]) == signature:
                    continue
        rgb = seoul_frame(index)
        depth, mask, focal = infer(rgb, model)
        temp = path.with_suffix(".tmp.npz")
        np.savez(temp, depth=depth, mask=mask, focal=focal, signature=signature)
        temp.replace(path)
        if index == 1 or index % 25 == 0:
            print(index, depth.shape, focal, round(perf_counter()-start, 1), flush=True)


if __name__ == "__main__":
    generate()
