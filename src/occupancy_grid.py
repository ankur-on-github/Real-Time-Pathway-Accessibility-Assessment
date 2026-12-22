"""Represent observed free, blocked and unknown ground cells."""

from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from numpy import ndarray


def build_grid(
    changes: ndarray, visible: ndarray, pathway: ndarray
) -> ndarray:
    """Represent observed free, blocked and unknown ground cells."""
    # TODO: Estimate footprints and preserve unobserved areas as unknown.
    raise NotImplementedError("occupancy_grid is a planned stage.")
