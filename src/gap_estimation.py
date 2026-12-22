"""Measure individual free intervals across a pathway section."""

from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from numpy import ndarray


def gap_widths_cm(
    row: ndarray, cm_per_cell: float
) -> list[float]:
    """Measure individual free intervals across a pathway section."""
    # TODO: Count contiguous free cells in each run and convert to centimetres.
    raise NotImplementedError("gap_estimation is a planned stage.")
