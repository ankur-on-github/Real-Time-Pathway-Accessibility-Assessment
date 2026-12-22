"""Estimate the image-to-ground homography from measured point pairs."""

from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from numpy import ndarray


def estimate_homography(
    image_px: ndarray, ground_cm: ndarray
) -> ndarray:
    """Estimate the image-to-ground homography from measured point pairs."""
    # TODO: Validate point geometry and check reprojection error.
    raise NotImplementedError("calibration is a planned stage.")
