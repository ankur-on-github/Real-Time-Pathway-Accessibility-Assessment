"""Fit inverse axial depth as an affine function of normalised image coordinates."""
import numpy as np


def fit_plane(depth, mask, focal):
    if (depth.ndim != 2 or mask.shape != depth.shape or not np.isfinite(focal)
            or focal <= 0 or not np.isin(mask, (0, 1)).all()):
        raise ValueError("Invalid camera evidence")
    h, w = depth.shape
    y, x = np.nonzero((mask > 0) & np.isfinite(depth) & (depth > .1))
    keep = (y >= h*.45) & (y < h*.95)
    y, x = y[keep], x[keep]
    if len(y) < 100 or np.ptp(y) < .15*h or np.ptp(x) < .1*w:
        return None
    step = max(1, len(x)//1500)
    y, x = y[::step], x[::step]
    rays = np.column_stack(((x+.5-w/2)/focal, (y+.5-h/2)/focal, np.ones(len(x))))
    inv = 1./depth[y, x]
    weights = np.ones_like(inv)
    for _ in range(5):
        weighted = rays*weights[:, None]
        beta, _, rank, singular = np.linalg.lstsq(weighted, inv*weights, rcond=None)
        if rank < 3 or singular[0] > 500*singular[-1]:
            return None
        residual = np.abs(inv-rays@beta)
        cutoff = max(1e-5, 2*np.median(residual))
        weights = np.sqrt(cutoff/np.maximum(cutoff, residual))
    if (beta[1] <= 1e-6 or not np.isfinite(beta).all()
            or np.median(residual/inv) > .15):
        return None
    return beta


def plane_width(depth, mask, focal):
    beta = fit_plane(depth, mask, focal)
    if beta is None:
        return None
    h, w = depth.shape
    widths = []
    for y in np.linspace(.6*h, .8*h, 11).astype(int):
        ends = np.flatnonzero(np.diff(np.r_[0, mask[y], 0]))
        if not len(ends):
            continue
        left, right = max(ends.reshape(-1, 2), key=lambda p: p[1]-p[0])
        if right-left < 5:
            continue
        rays = np.array([[(x-w/2)/focal, (y+.5-h/2)/focal, 1.] for x in (left, right)])
        inverse = rays@beta
        if np.any(inverse <= 0):
            continue
        points = rays/inverse[:, None]
        widths.append(np.linalg.norm(points[1]-points[0]))
    return float(np.median(widths)) if len(widths) >= 6 else None
