"""M15.5. Compare real camera models on disjoint reference and scoring segments."""
import csv
import json

import cv2
import numpy as np

from src.segment_scale import lengths, independent, scaled
from stereo_data import SCENES, OUT, load

METHODS = ("learned", "intrinsics", "anchor", "both", "stereo")


def grid(h, w):
    # First row reserved for scale. All other rows are scored.
    pairs = np.array([[(round(w*x), round(h*y)), (round(w*(x+.08)), round(h*y))]
                      for y in np.linspace(.1, .9, 9)
                      for x in np.linspace(.05, .85, 6)], dtype=int)
    independent(pairs)
    return pairs


def depth_from_disp(d, focal, baseline, offset):
    denom = d+offset
    return np.divide(baseline*focal, denom, out=np.full(d.shape, np.nan, dtype=np.float32),
                     where=np.isfinite(d) & (d >= 0) & (denom > 0))


def stereo_map(left, right):
    h, w = left.shape[:2]
    size = (w//4, h//4)
    def grey(frame):
        return cv2.resize(cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY), size, interpolation=cv2.INTER_AREA)
    matcher = cv2.StereoSGBM_create(minDisparity=0, numDisparities=192, blockSize=5,
                                    P1=200, P2=800, uniquenessRatio=10, disp12MaxDiff=1,
                                    speckleWindowSize=50, speckleRange=2,
                                    mode=cv2.STEREO_SGBM_MODE_SGBM_3WAY)
    disparity = matcher.compute(grey(left), grey(right)).astype(np.float32)/16
    return cv2.resize(disparity*(w/size[0]), (w, h), interpolation=cv2.INTER_NEAREST)


def compare(scene):
    from src.walksafe.depth import estimate
    left, right, reference, k, offset, baseline = load(scene)
    h, w = left.shape[:2]
    uv = grid(h, w)
    z, focal = estimate(left, h, w, return_focal=True)
    learned_k = [[focal, 0, (w-1)/2], [0, focal, (h-1)/2], [0, 0, 1]]
    raw = lengths(uv, z, learned_k)
    # Depth Pro converts inverse depth to axial depth in proportion to focal length.
    calibrated = lengths(uv, z*(k[0, 0]/focal), k)
    stereo = lengths(uv, depth_from_disp(stereo_map(left, right), k[0, 0], baseline, offset), k)
    truth = lengths(uv, depth_from_disp(reference, k[0, 0], baseline, offset), k)
    valid = np.isfinite(truth) & (truth > 0)
    candidates = np.flatnonzero(valid[:6] & np.isfinite(raw[:6]) & np.isfinite(calibrated[:6]))
    if not len(candidates):
        raise ValueError(f"No independent anchor in {scene}")
    a = int(candidates[0])
    pred = dict(learned=raw, intrinsics=calibrated, anchor=scaled(raw, raw[a], truth[a]),
                both=scaled(calibrated, calibrated[a], truth[a]), stereo=stereo)
    rows = []
    for i in range(6, len(uv)):
        if valid[i]:
            rows.append(dict(scene=scene, pair=i, anchor_id=a, reference_m=float(truth[i]),
                             **{name: float(v[i]) if np.isfinite(v[i]) else None
                                for name, v in pred.items()}))
    return rows


def summarize(rows):
    matched = [r for r in rows if all(r[key] is not None for key in METHODS)]
    report = dict(valid=len(rows), matched=len(matched))
    if not matched:
        raise ValueError("No common valid segments")
    for key in METHODS:
        d = np.array([r[key]-r["reference_m"] for r in matched])
        report[key] = dict(available=sum(r[key] is not None for r in rows),
                           mae_cm=float(np.mean(np.abs(d))*100),
                           rmse_cm=float(np.sqrt(np.mean(d**2))*100),
                           median_abs_cm=float(np.median(np.abs(d))*100),
                           within_3cm=int((np.abs(d) <= .03).sum()))
    return report


if __name__ == "__main__":
    import os
    os.environ.setdefault("CUDA_MODULE_LOADING", "LAZY")
    import torch
    results = {"device": torch.cuda.get_device_name() if torch.cuda.is_available() else "cpu"}
    rows = []
    for scene in SCENES:
        sample = compare(scene)
        print(scene, len(sample), flush=True)
        results[scene] = summarize(sample)
        rows.extend(sample)
    results["pooled"] = summarize(rows)
    print(results["pooled"])
    with (OUT/"distances.csv").open("w", newline="") as file:
        writer = csv.DictWriter(file, rows[0])
        writer.writeheader()
        writer.writerows(rows)
    (OUT/"distances.json").write_text(json.dumps(results, indent=2, allow_nan=False)+"\n")
