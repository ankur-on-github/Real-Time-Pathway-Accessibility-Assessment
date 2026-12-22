"""Individual free runs and the separate summed-width baseline."""

from math import isfinite
from .occupancy_grid import FREE, BLOCKED, UNKNOWN


def intervals_cm(row, cm_per_cell: float) -> list[tuple[float, float]]:
    """Return [left, right) distances from the left boundary in cm."""
    import numpy as np

    row = np.asarray(row)
    if (row.ndim != 1 or not row.size or not np.isin(row, (FREE, BLOCKED, UNKNOWN)).all()
            or not isfinite(cm_per_cell) or cm_per_cell <= 0):
        raise ValueError("Expected one valid grid row and a positive scale.")
    edges = np.flatnonzero(np.diff(np.r_[False, row == FREE, False]))
    return [(float(a * cm_per_cell), float(b * cm_per_cell))
            for a, b in edges.reshape(-1, 2)]


def gap_widths_cm(row, cm_per_cell: float) -> list[float]:
    return [right-left for left, right in intervals_cm(row, cm_per_cell)]


def sections(grid, cm_per_cell):
    """Summarise every cross-section from entrance to exit."""
    for i, row in enumerate(grid):
        spans = intervals_cm(row, cm_per_cell)
        widths = [b-a for a, b in spans]
        yield dict(row=i, start_cm=i*cm_per_cell, intervals_cm=spans,
                   widths_cm=widths, largest_cm=max(widths, default=0),
                   total_cm=sum(widths))
