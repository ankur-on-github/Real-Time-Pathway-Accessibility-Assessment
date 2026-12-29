"""Clearance-aware route search on a measured rectangular ground grid."""

from __future__ import annotations

from collections import deque
from dataclasses import dataclass
from math import isfinite
from typing import Literal

from .occupancy_grid import BLOCKED, FREE, UNKNOWN

# Coordinates are in cells from the top-left corner, including half steps.
Point = tuple[float, float]


@dataclass(frozen=True)
class Assessment:
    status: Literal["passable", "blocked", "uncertain"]
    required_cm: float
    route: tuple[Point, ...]
    bottleneck: Point | None
    widest_cm: float
    total_free_cm: float
    error_cm: float
    lower_cm: float
    upper_cm: float
    cause: str


def _diameters(blocked, scale):
    """Available disc diameters at corners, midpoints and cell centres."""
    import cv2
    import numpy as np

    h, w = blocked.shape
    surface = np.ones((2*h+1, 2*w+1), np.uint8)
    # Every occupied square includes its edges. This avoids rounding a
    # 120 cm corridor down to 110 cm when its centre lies between cells.
    for i in range(3):
        for j in range(3):
            surface[i:i+2*h:2, j:j+2*w:2][blocked] = 0
    surface[:, [0, -1]] = 0
    # Twice the distance times the half-cell pitch gives the diameter.
    return cv2.distanceTransform(surface, cv2.DIST_L2, cv2.DIST_MASK_PRECISE) * scale


def _search(diameters, required):
    """Find a four-connected path from any entrance to any exit point."""
    allowed = (diameters >= required) & (diameters > 0)
    h, w = allowed.shape
    queue = deque((0, c) for c in range(w) if allowed[0, c])
    parent = dict.fromkeys(queue)
    while queue:
        r, c = queue.popleft()
        if r == h-1:
            end = (r, c)
            path = []
            while end is not None:
                path.append(end)
                end = parent[end]
            return path[::-1]
        for i, j in ((r+1, c), (r, c-1), (r, c+1), (r-1, c)):
            if (0 <= i < h and 0 <= j < w and allowed[i, j]
                    and (i, j) not in parent):
                parent[i, j] = (r, c)
                queue.append((i, j))
    return []


def _widest(observed, *, route=True):
    import cv2
    import numpy as np

    # A component touching both ends certifies a path for this threshold.
    # Only reconstruct the winning path, preserving the original BFS tie order.
    options = np.unique(observed[observed > 0])
    lo, hi = 0, len(options)
    while lo < hi:
        mid = (lo + hi) // 2
        allowed = (observed >= options[mid]).astype(np.uint8)
        _, components = cv2.connectedComponents(allowed, connectivity=4)
        if (set(components[0]) & set(components[-1])) - {0}:
            lo = mid + 1
        else:
            hi = mid
    if not lo:
        return [], 0.0
    diameter = options[lo-1]
    return (_search(observed, diameter) if route else []), float(diameter)


def assess(grid, cm_per_cell: float, width_cm: float, margin_cm: float = 0,
           *, error_cm: float = 0) -> Assessment:
    """Search for the widest observed passage. Margin applies per side, error once to total width."""
    import numpy as np

    grid = np.asarray(grid)
    if (grid.ndim != 2 or not grid.size
            or not np.isin(grid, [FREE, BLOCKED, UNKNOWN]).all()):
        raise ValueError("Use a nonempty 2D grid with free, blocked or unknown cells.")
    required = width_cm + 2 * margin_cm
    if (not all(map(isfinite, (cm_per_cell, width_cm, margin_cm, required)))
            or min(cm_per_cell, width_cm) <= 0 or margin_cm < 0):
        raise ValueError("Use positive scale and width and a nonnegative margin.")

    if not isfinite(error_cm) or error_cm < 0:
        raise ValueError("Width uncertainty must be finite and nonnegative.")

    observed = _diameters(grid != FREE, cm_per_cell)
    best, widest = _widest(observed)
    # Several points can share the minimum clearance (e.g. a straight
    # route along a wall). Prefer a measured obstacle row over the gate.
    contacts = (grid == BLOCKED).sum(axis=1)

    def tightness(point):
        r = point[0]
        row = min(r // 2, len(grid)-1)
        return observed[point], -int(contacts[row]), abs(r-len(grid))

    tight = min(best, key=tightness) if best else None
    # The optimistic search is for bounding only. Never display its route.
    possible = widest
    if (grid == UNKNOWN).any():
        _, possible = _widest(_diameters(grid == BLOCKED, cm_per_cell), route=False)
    lower = max(0.0, widest - error_cm)
    upper = possible + error_cm if possible else 0.0
    if lower > required or (not error_cm and lower == required):
        status, cause = "passable", "clearance"
    elif upper < required:
        status, cause = "blocked", "insufficient_width"
    elif widest < required <= possible:
        status, cause = "uncertain", "hidden_ground"
    elif widest + error_cm < required:
        status, cause = "uncertain", "hidden_and_measurement"
    else:
        status, cause = "uncertain", "measurement"

    route = tuple((r/2, c/2) for r, c in best) if status == "passable" else ()
    bottleneck = (tight[0]/2, tight[1]/2) if route else None
    total = int((grid == FREE).sum(axis=1).min()) * cm_per_cell
    return Assessment(status, required, route, bottleneck, widest, total,
                      error_cm, lower, upper, cause)


def find_route(grid, cm_per_cell: float, clearance_cm: float) -> list[Point] | None:
    """Return a confirmed route in grid units, or None if none is confirmed."""
    return list(assess(grid, cm_per_cell, clearance_cm).route) or None
