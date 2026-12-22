"""Resample a camera frame onto the calibrated ground plane."""

from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from numpy import ndarray


def warp_frame(
    frame: ndarray, homography: ndarray, size_px: tuple[int, int], cm_per_px: float
) -> ndarray:
    """Resample a camera frame onto the calibrated ground plane."""
    # TODO: Compose the metric scale with the homography and warp to the output size.
    raise NotImplementedError("perspective_transform is a planned stage.")
