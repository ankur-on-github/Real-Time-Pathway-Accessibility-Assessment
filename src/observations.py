"""Offline second views and image-space temporal agreement."""
import cv2
import numpy as np

from .occupancy_grid import UNKNOWN, BLOCKED, FREE


def registered_pair(first, second, *, age_s, registered, static):
    """Caller verifies ground registration and unchanged scene. Reject stale evidence."""
    if (registered is not True or static is not True or not 0 <= age_s <= .5
            or first.shape != second.shape or first.ndim != 2 or first.size == 0
            or not all(np.isin(g, [FREE, BLOCKED, UNKNOWN]).all() for g in (first, second))):
        raise ValueError("Need aligned static grids within 0.5 seconds")
    if ((first != UNKNOWN) & (second != UNKNOWN) & (first != second)).any():
        raise ValueError("Conflicting observations")
    return np.where(first == UNKNOWN, second, first)


def agreement(previous, current, old_mask, new_mask):
    """Backward optical flow may veto uncertain pixels, never add free ground."""
    h, w = current.shape[:2]
    if previous.shape != current.shape or old_mask.shape != (h, w) or new_mask.shape != (h, w):
        raise ValueError("Frame and mask dimensions must match")
    now, old = [cv2.cvtColor(frame, cv2.COLOR_RGB2GRAY) for frame in (current, previous)]
    flow = cv2.calcOpticalFlowFarneback(now, old, None, .5, 3, 15, 3, 5, 1.2, 0)
    xy = np.indices((h, w), dtype=np.float32)[::-1].transpose(1, 2, 0) + flow
    warped = cv2.remap(old_mask.astype(np.uint8), xy, None, cv2.INTER_NEAREST)
    return new_mask.astype(bool) & (warped > 0)
