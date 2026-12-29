"""Scale a monocular reconstruction using one known 3D distance."""
import numpy as np
from .metric_camera import rays


def lengths(pairs, depth, intrinsic):
    """Nx2x2 integer (x,y) endpoints. Invalid depth yields a missing length."""
    uv = np.asarray(pairs)
    if (uv.ndim != 3 or uv.shape[1:] != (2, 2) or depth.ndim != 2
            or not np.issubdtype(uv.dtype, np.integer) or np.any(uv < 0)
            or np.any(uv >= np.array(depth.shape[::-1]))):
        raise ValueError("Invalid endpoint coordinates")
    xy = uv.reshape(-1, 2)
    z = depth[xy[:, 1], xy[:, 0]]
    z = np.where(np.isfinite(z) & (z > 0), z, np.nan)
    points = (rays(xy, intrinsic)*z[:, None]).reshape(-1, 2, 3)
    return np.linalg.norm(points[:, 1]-points[:, 0], axis=1)


def scaled(values, reference, known_m):
    if not np.isfinite([known_m, reference]).all() or min(known_m, reference) <= 0:
        raise ValueError("Need a positive known length and a usable reference")
    return np.asarray(values)*(known_m/reference)


def independent(pairs):
    a = np.array(pairs).reshape(-1, 2)
    if len(np.unique(a, axis=0)) != len(a):
        raise ValueError("Use separate reference and target endpoints")
