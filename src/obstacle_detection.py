"""Compare aligned overhead frames to identify potential obstacles."""

from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from numpy import ndarray


def detect_changes(
    current: ndarray, reference: ndarray
) -> ndarray:
    """Compare aligned overhead frames to identify potential obstacles."""
    # TODO: Separate foreground changes from shadows and lighting shifts.
    raise NotImplementedError("obstacle_detection is a planned stage.")
