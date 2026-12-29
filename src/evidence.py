"""Offline experimental uncertainty. Photo intervals are never route inputs."""
from math import ceil, isfinite

from .observations import registered_pair
from .path_assessment import assess


def allowance(*, cell_cm, residual_cm=0, repeat_cm=0, verified_cm=None):
    """Keep the original floor unless an independent bound is explicitly supplied."""
    values = (cell_cm, residual_cm, repeat_cm)
    if (any(not isfinite(v) or v < 0 for v in values) or not cell_cm > 0
            or (verified_cm is not None and (not isfinite(verified_cm) or verified_cm <= 0))):
        raise ValueError("Invalid uncertainty input")
    return max(5. if verified_cm is None else verified_cm, cell_cm, residual_cm + repeat_cm)


def route_check(grid, width_cm, cell_cm, *, residual_cm=0, repeat_cm=0,
                verified_cm=None, view=None, age_s=None, registered=False, static=False):
    """For registered ground grids only. Invalid evidence raises rather than allowing travel."""
    if view is not None:
        if age_s is None:
            raise ValueError("Second observation time required")
        grid = registered_pair(grid, view, age_s=age_s, registered=registered, static=static)
    error = allowance(cell_cm=cell_cm, residual_cm=residual_cm, repeat_cm=repeat_cm,
                      verified_cm=verified_cm)
    return assess(grid, cell_cm, width_cm, 5, error_cm=error)


def scale_m(section):
    """Fixed heuristic proxy for uncertainty, in metres. Calibrate residuals separately."""
    if not 6 <= section.valid_rows <= 11 or not all(
            isfinite(x) and x >= 0 for x in (section.scatter_m, section.width_m, section.distance_m)):
        raise ValueError("Invalid cross-section")
    return (.05 + section.scatter_m + .02*section.distance_m
            + .03*(11-section.valid_rows) + .25*section.touches_edge)


def radius_factor(samples, *, adaptive=True):
    """90% finite-sample order statistic on available calibration predictions."""
    values = []
    for section, truth in samples:
        if not isfinite(truth) or truth <= 0:
            raise ValueError("Invalid reference")
        if section is not None:
            error = abs(section.width_m-truth)
            values.append(error / scale_m(section) if adaptive else error)
    index = ceil(.9*(len(values)+1))-1
    if index >= len(values):
        raise ValueError("Need at least nine calibration predictions")
    return sorted(values)[index]


def interval(section, factor, *, adaptive=True):
    if section is None:
        return None
    if not isfinite(factor) or factor < 0:
        raise ValueError("Invalid calibration factor")
    half = max(.05, factor*(scale_m(section) if adaptive else 1))
    return max(0., section.width_m-half), section.width_m+half
