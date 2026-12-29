"""Experimental image-space measurements. These do not drive the live planner."""
import cv2
import numpy as np


def fuse(mask, depth):
    """Veto unreliable cells and 3x3 depth discontinuities over 25 percent."""
    z = np.asarray(depth, dtype=np.float32)
    if z.ndim != 2 or mask.shape != z.shape or not np.isin(mask, [0, 1]).all():
        raise ValueError("Expected aligned depth and binary floor")
    z = np.where(np.isfinite(z) & (z > 0), z, 0)
    kernel = np.ones((3, 3), np.uint8)
    low = cv2.erode(z, kernel)
    high = cv2.dilate(z, kernel)
    return mask.astype(bool) & (low > 0) & (high <= 1.25*low)
