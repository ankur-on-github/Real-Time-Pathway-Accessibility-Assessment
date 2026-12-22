"""Check connectivity between the entrance and exit under a width constraint."""

from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from numpy import ndarray


def find_route(
    grid: ndarray, cm_per_cell: float, clearance_cm: float
) -> list[tuple[int, int]] | None:
    """Check connectivity between the entrance and exit under a width constraint."""
    # TODO: Apply boundary and obstacle margins before breadth-first search.
    raise NotImplementedError("path_assessment is a planned stage.")
