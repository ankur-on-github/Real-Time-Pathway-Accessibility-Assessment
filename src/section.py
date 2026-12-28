"""Estimate one visible horizontal cross-section from image evidence, never a route."""
from dataclasses import dataclass
from math import isfinite

import numpy as np


@dataclass(frozen=True)
class Section:
    width_m: float
    scatter_m: float
    distance_m: float
    valid_rows: int
    touches_edge: bool


def section(depth, mask, focal):
    """Sample 11 rows from 60% to 80% frame height with focal length in grid pixels."""
    depth, mask = np.asarray(depth), np.asarray(mask)
    if (depth.ndim != 2 or depth.shape != mask.shape or min(depth.shape) < 60
            or not isfinite(focal) or focal <= 0 or not np.isin(mask, (0, 1)).all()):
        raise ValueError("Need matching depth, floor mask and positive focal length")
    h, w = depth.shape
    widths, distances = [], []
    edge = False
    for y in np.linspace(.6*h, .8*h, 11).astype(int):
        ends = np.flatnonzero(np.diff(np.r_[0, mask[y], 0]))
        if not len(ends):
            continue
        lo, hi = max(ends.reshape(-1, 2), key=lambda pair: pair[1]-pair[0])
        if hi-lo < 5:
            continue
        z = depth[y, lo:hi]
        good = z[np.isfinite(z) & (z > 0)]
        if len(good) < .9*len(z):
            continue
        distance = float(np.median(good))
        widths.append(float(hi-lo)*distance/focal)
        distances.append(distance)
        edge |= bool(lo == 0 or hi == w)
    if len(widths) < 6:
        return None
    centre = float(np.median(widths))
    scatter = float(np.median(np.abs(np.asarray(widths)-centre)))
    return Section(centre, scatter, float(np.median(distances)), len(widths), edge)


def cached(path):
    with np.load(path, allow_pickle=False) as record:
        return section(record["depth"], record["mask"], float(record["focal"]))
