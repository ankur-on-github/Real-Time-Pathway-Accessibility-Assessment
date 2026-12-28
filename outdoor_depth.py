"""M16.2. Compare single-image and stereo depth on the same reference pixels."""
import json
import os
import cv2
import numpy as np

from outdoor_data import OUT, scenes, load


def stereo(left, right, bf):
    matcher = cv2.StereoSGBM_create(minDisparity=0, numDisparities=128, blockSize=5,
                                    P1=200, P2=800, disp12MaxDiff=1, uniquenessRatio=10,
                                    speckleWindowSize=50, speckleRange=2,
                                    mode=cv2.STEREO_SGBM_MODE_SGBM_3WAY)
    d = matcher.compute(left, right).astype(np.float32)/16
    return np.divide(bf, d, out=np.full_like(d, np.nan), where=d > 0)


def errors(ref, estimate, mask):
    r = ref[mask]
    delta = np.abs(estimate[mask]-r)
    return [len(r), float(delta.sum()), float((delta**2).sum()), float((delta/r).sum())]


def compare(ref, mono, pair):
    valid = np.isfinite(ref) & (ref > 0)
    m = valid & np.isfinite(mono) & (mono > 0)
    p = valid & np.isfinite(pair) & (pair > 0)
    return dict(reference=int(valid.sum()), mono=errors(ref, mono, m),
                stereo=errors(ref, pair, p), mono_matched=errors(ref, mono, m & p),
                stereo_matched=errors(ref, pair, m & p))


def summarize(rows):
    out = {"reference": sum(r["reference"] for r in rows)}
    for name in ("mono", "stereo", "mono_matched", "stereo_matched"):
        n, absolute, squared, relative = np.sum([r[name] for r in rows], axis=0).tolist()
        out[name] = dict(n=int(n), mae_m=absolute/n if n else None,
                         rmse_m=(squared/n)**.5 if n else None, abs_rel=relative/n if n else None)
    return out


if __name__ == "__main__":
    os.environ.setdefault("CUDA_MODULE_LOADING", "LAZY")
    from src.walksafe.depth import estimate
    import torch
    stats = {}
    for folder in scenes():
        left, right, ref, bf = load(folder)
        mono = estimate(cv2.cvtColor(left, cv2.COLOR_GRAY2BGR), *left.shape)
        stats[folder.name] = compare(ref, mono, stereo(left, right, bf))
        print(folder.name, flush=True)
    result = dict(device=torch.cuda.get_device_name() if torch.cuda.is_available() else "cpu",
                  pooled=summarize(list(stats.values())),
                  scenes={name: summarize([v]) for name, v in stats.items()})
    (OUT/"depth.json").write_text(json.dumps(result, indent=2, allow_nan=False)+"\n")
    print(result["pooled"])
