"""Adapted from shahalam22/WalkSafe pipeline/depth.py. See README."""

import os

# Set before importing PyTorch. Defer CUDA module loading on Windows.
os.environ.setdefault("CUDA_MODULE_LOADING", "LAZY")

import torch
import numpy as np
import cv2
from PIL import Image
from . import CFG, models


def estimate(frame_bgr, H, W, *, return_focal=False):
    processor, model, device = models.load()
    pil    = Image.fromarray(cv2.cvtColor(frame_bgr, cv2.COLOR_BGR2RGB))
    inputs = processor(images=[pil], return_tensors="pt")
    inputs = {k: v.to(device=device, dtype=model.dtype) for k, v in inputs.items()}
    with torch.inference_mode():
        outputs = model(**inputs)
    # Keep focal length and inverse-depth calculations in full precision.
    outputs.predicted_depth = outputs.predicted_depth.float()
    if outputs.field_of_view is not None:
        outputs.field_of_view = outputs.field_of_view.float()
    post = processor.post_process_depth_estimation(
        outputs, target_sizes=[(H, W)])
    field = post[0]["predicted_depth"].cpu().numpy().astype(np.float32)
    if return_focal:
        return field, float(post[0]["focal_length"].item())
    return field


def colormap(depth_arr):
    lo  = np.percentile(depth_arr, CFG["depth_pct_low"])
    hi  = np.percentile(depth_arr, CFG["depth_pct_high"])
    clp = np.clip(depth_arr, lo, hi)
    n   = ((clp - lo) / (hi - lo + 1e-8) * 255).astype(np.uint8)
    return cv2.applyColorMap(n, cv2.COLORMAP_VIRIDIS)
