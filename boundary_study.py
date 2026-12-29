"""M14.2. Run Mobile inference and refine all Seoul masks with their RGB photographs."""
from concurrent.futures import ThreadPoolExecutor
import json

import numpy as np

from cache_depth import CACHE, check_manifest
from prepare import CACHE as MOBILE, DATA
from segment import seoul_frame
from src.boundary import counts, metrics, refine
from width_audit import OUT


def mobile():
    from src.predictor import Predictor
    model = Predictor(DATA/"model/best.pt")
    totals = np.zeros((2, 6), dtype=np.int64)
    with np.load(MOBILE/"test.npz") as data:
        frames, targets = data["rgb"], data["target"]
        if len(frames) != 143 or len(targets) != len(frames):
            raise ValueError("Unexpected Mobile split")
        for rgb, (floor, boxes) in zip(frames, targets):
            truth = (floor > 0) & (boxes == 0)
            raw = model.support(rgb)
            for i, mask in enumerate((raw, refine(rgb, raw))):
                totals[i] += counts(mask, truth)
    return dict(device=model.device, frames=len(frames), raw=metrics(totals[0]),
                guided=metrics(totals[1]))


def one(index):
    with np.load(CACHE/f"{index}.npz") as item:
        original = item["mask"]
        signature = str(item["signature"])
    result = refine(seoul_frame(index), original)
    np.savez_compressed(OUT/"boundaries"/f"{index}.npz", mask=result, signature=signature)
    return int((original != result).sum())


if __name__ == "__main__":
    (OUT/"boundaries").mkdir(exist_ok=True, parents=True)
    result = dict(members_sha256=check_manifest(), mobile=mobile())
    print(result, flush=True)
    with ThreadPoolExecutor(3) as pool:
        changed = list(pool.map(one, range(1, 515)))
    result.update(seoul=len(changed), changed_images=sum(n > 0 for n in changed),
                  changed_pixels=sum(changed))
    (OUT/"boundary.json").write_text(json.dumps(result, indent=2)+"\n")
    print(result)
