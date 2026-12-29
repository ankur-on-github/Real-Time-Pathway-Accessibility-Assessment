"""Camera coordinates are x right, y down and z forward. Distances in metres."""
import numpy as np


def rays(pixels, intrinsic):
    uv = np.asarray(pixels, dtype=float)
    k = np.asarray(intrinsic, dtype=float)
    if (uv.ndim != 2 or uv.shape[1] != 2 or not np.isfinite(uv).all()
            or k.shape != (3, 3) or not np.isfinite(k).all() or min(k[0, 0], k[1, 1]) <= 0
            or not np.allclose(k[2], [0, 0, 1]) or np.linalg.det(k) <= 0):
        raise ValueError("Invalid pixels or camera intrinsics")
    return np.column_stack((uv, np.ones(len(uv)))) @ np.linalg.inv(k).T


def ground_normal(pitch_deg, roll_deg=0):
    """Positive pitch looks down. Positive roll rotates the normal toward image right."""
    pitch, roll = np.deg2rad([pitch_deg, roll_deg])
    if not np.isfinite([pitch, roll]).all() or abs(pitch_deg) > 90:
        raise ValueError("Invalid orientation")
    return np.array([np.cos(pitch)*np.sin(roll), np.cos(pitch)*np.cos(roll), np.sin(pitch)])


def ground_points(pixels, intrinsic, normal, height_m):
    n = np.asarray(normal, dtype=float)
    if (n.shape != (3,) or not np.isfinite(n).all() or np.linalg.norm(n) == 0
            or not np.isfinite(height_m) or height_m <= 0):
        raise ValueError("Invalid ground plane")
    ray = rays(pixels, intrinsic)
    denom = ray @ (n/np.linalg.norm(n))
    if np.any(denom <= 1e-6):
        raise ValueError("Ray at or above horizon")
    return ray*(height_m/denom[:, None])
