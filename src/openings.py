"""Horizontal visible runs in image space. Endpoints are half-open pixel boundaries."""
from dataclasses import dataclass
import numpy as np


@dataclass(frozen=True)
class Span:
    y: int
    left: int
    right: int
    frame_edge: bool
    obstacle_edges: int
    width_m: float | None

    @property
    def pixels(self):
        return self.right-self.left


def runs(line):
    edges = np.flatnonzero(np.diff(np.r_[0, line, 0]))
    return [(int(a), int(b)) for a, b in edges.reshape(-1, 2)]


def rows(height):
    return np.linspace(.6*height, .8*height, 11).astype(int)


def openings(mask, depth, focal, boxes=None):
    if (mask.ndim != 2 or mask.shape != depth.shape or not np.isfinite(focal)
            or focal <= 0 or min(mask.shape) < 60 or not np.isin(mask, (0, 1)).all()
            or (boxes is not None and boxes.shape != mask.shape)):
        raise ValueError("Need a binary mask, registered depth and positive focal length")
    h, w = mask.shape
    results = []
    for y in rows(h):
        spans = []
        for lo, hi in runs(mask[y]):
            if hi-lo < 5:
                continue
            neighbours = (lo-1, hi)
            edge = lo == 0 or hi == w
            contacts = sum(int(boxes[y, x]) for x in neighbours
                           if boxes is not None and 0 <= x < w)
            z = depth[y, lo:hi]
            good = z[np.isfinite(z) & (z > 0)]
            width = None
            if len(good) >= .9*len(z):
                width = float(np.median(good))*(hi-lo)/focal
            spans.append(Span(int(y), lo, hi, edge, contacts, width))
        results.append(sorted(spans, key=lambda r: -r.pixels))
    return results


def visible_width(observations, *, interior=False):
    # Use the same longest run throughout. Never replace a clipped run with a smaller one.
    values = [row[0].width_m for row in observations if row and row[0].width_m is not None
              and not (interior and row[0].frame_edge)]
    return float(np.median(values)) if len(values) >= 6 else None
