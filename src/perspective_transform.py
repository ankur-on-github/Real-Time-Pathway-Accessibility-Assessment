"""Overhead resampling with row zero at the entrance."""

from __future__ import annotations

from .calibration import Calibration


def warp_frame(frame, homography, size_px: tuple[int, int], cm_per_px: float):
    """Compose image-to-centimetre mapping with the output scale."""
    import cv2
    import numpy as np

    if not np.isfinite(cm_per_px) or cm_per_px <= 0:
        raise ValueError("Invalid output scale.")
    if (len(size_px) != 2 or any(type(n) is not int or not 1 <= n < 32767 for n in size_px)
            or size_px[0]*size_px[1] > 16000000):
        raise ValueError("Invalid output shape.")
    matrix = np.asarray(homography, dtype=float)
    if (matrix.shape != (3, 3) or not np.isfinite(matrix).all()
            or np.linalg.matrix_rank(matrix) != 3):
        raise ValueError("Invalid ground mapping.")
    transform = np.diag([1/cm_per_px, 1/cm_per_px, 1]) @ matrix
    return cv2.warpPerspective(frame, transform, size_px, flags=cv2.INTER_LINEAR)


def overhead(frame, setup: Calibration):
    """Check resolution on every frame, including frames from a saved setup."""
    if frame is None or frame.shape[:2] != setup.image_size[::-1]:
        raise ValueError("Image dimensions changed. Recalibrate for this setup.")
    return warp_frame(frame, setup.matrix, setup.output_size, setup.cm_per_px)
