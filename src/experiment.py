"""Fixed synthetic design from docs/experiment.md. Distances are centimetres."""
from itertools import product

import numpy as np

from .occupancy_grid import BLOCKED, FREE, UNKNOWN
from .path_assessment import assess

FAMILIES = ("split", "staggered", "limit", "obscured")
SCALE = 5


def cases():
    for family, k, width, flip, variant in product(
            FAMILIES, range(-10, 11, 5), (70, 80), (0, 1), (0, 1)):
        d = width + 10
        grid = np.zeros((60, 36), dtype=np.uint8)

        def obstacle(x, y, span):
            grid[y//5:y//5+6, x//5:(x+span)//5] = BLOCKED

        hidden = family == "obscured" and variant == 1
        if family == "split":
            obstacle(60-k if variant else 0, 130, 60+2*k)
            fits = (60-k if variant else 120-2*k) >= d
        elif family == "staggered":
            obstacle(0, 60, 90)
            obstacle(90*variant, 90+d+k, 90)
            fits = not variant or k >= 0
        else:
            obstacle(0, (40, 200)[variant] if family == "limit" else 130, 180-d-k)
            fits = k >= 0
        if hidden:
            grid[24:34] = UNKNOWN
        if flip:
            grid = grid[:, ::-1].copy()
        yield dict(id=f"{family}_{k:+d}_{width}_{flip}_{variant}", family=family,
                   offset_cm=k, width_cm=width, flip=flip, variant=variant,
                   hidden=hidden, reference="passable" if fits else "blocked"), grid


def local(grid, width):
    half = (width+10)//10
    roi = grid[:20, 18-half:18+half]
    if (roi == BLOCKED).any():
        return "blocked"
    return "uncertain" if (roi == UNKNOWN).any() else "passable"


def summed(grid, width):
    observed = (grid == FREE).sum(axis=1).min()*SCALE
    possible = (grid != BLOCKED).sum(axis=1).min()*SCALE
    if observed-5 > width+10:
        return "passable"
    return "blocked" if possible+5 < width+10 else "uncertain"


def connected(grid, width):
    return assess(grid, SCALE, width, 5, error_cm=5).status


def supported(grid, predictor):
    colours = np.array([[180]*3, [160, 60, 40], [0]*3], dtype=np.uint8)
    rgb = colours[grid].repeat(8, axis=0).repeat(8, axis=1)
    votes = predictor.support(rgb).reshape(grid.shape[0], 8, grid.shape[1], 8)
    return np.where((grid == FREE) & (votes.mean(axis=(1, 3)) < .5), UNKNOWN, grid)
