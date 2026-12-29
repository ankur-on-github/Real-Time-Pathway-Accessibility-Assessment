"""Measure candidate horizontal openings from one photograph."""

import math

import numpy as np

from src.walksafe import CFG


def _edges(profile, band):
    """Locate sharp transitions, grouping neighbouring gradient samples."""
    change = np.log(profile[band:]) - np.log(profile[:-band])
    indices = np.flatnonzero(abs(change) > math.log(1.07))
    for run in np.split(indices, np.flatnonzero(np.diff(indices) > 1) + 1):
        if run.size:
            x = int((run[0] + run[-1] + band + 1) // 2)
            yield x, np.median(change[run]) > 0


def openings(depth: np.ndarray, focal_px: float) -> list[dict]:
    """Match two opposing depth edges across neighbouring horizontal bands."""
    if not math.isfinite(focal_px) or focal_px <= 0:
        raise ValueError("Invalid focal length.")
    if depth.ndim != 2 or not np.isfinite(depth).all() or np.any(depth <= 0):
        raise ValueError("Expected a positive metric depth map.")
    h, w = depth.shape
    band = max(3, round(w * 0.01))
    groups = []
    for level in range(10, 16):
        y = round(h * level / 20)
        radius = max(1, round(h * 0.025))
        profile = np.median(depth[y-radius:y+radius], axis=0)
        left = None
        for x, rising in _edges(profile, band):
            if rising:
                if left is None:
                    left = x
                continue
            if left is None:
                continue
            start, left = left, None
            if start < band or x + band > w or x-start < CFG["gap_min_width_px"]:
                continue
            a = float(np.median(profile[start-band:start]))
            b = float(np.median(profile[x:x+band]))
            near, far = sorted((a, b))
            if np.median(profile[start:x]) < far * 1.05:
                continue
            # Require agreement on both endpoints in adjacent bands.
            for group in groups:
                prev = group[-1]
                if prev[0] == level-1 and max(abs(prev[1]-start), abs(prev[2]-x)) <= w*0.06:
                    break
            else:
                group = []
                groups.append(group)
            group.append((level, start, x, near, far))
    results = []
    for group in groups:
        if len(group) < 2:
            continue
        level, start, stop, near, far = group[len(group)//2]
        results.append(dict(x1=start, x2=stop, y=round(h*level/20),
                            width_cm=round(100 * (stop-start) * near / focal_px, 1),
                            uncertain=far > 1.25 * near or len(group) < 3))
    return sorted(results, key=lambda item: item["x1"])


def analyse(path):
    """Read an oriented local photo and produce a report and display images."""
    from PIL import Image, ImageOps
    from src.walksafe import depth

    with Image.open(path) as source:
        if source.width * source.height > 50000000:
            raise ValueError("Please choose a photo under 50 megapixels.")
        photo = ImageOps.exif_transpose(source).convert("RGB")
    photo.thumbnail((1600, 1600))
    w, h = photo.size
    if min(w, h) < 96:
        raise ValueError("Use a photo at least 96 pixels on both sides.")
    frame = np.ascontiguousarray(np.asarray(photo)[:, :, ::-1])
    field, focal = depth.estimate(frame, h, w, return_focal=True)
    if field.shape != (h, w):
        raise ValueError("Depth map and photograph sizes differ.")
    try:
        gaps = openings(field, focal)
        note = "" if gaps else "No opening with two visible boundaries detected."
    except ValueError as exc:
        gaps, note = [], str(exc)
    heat = Image.fromarray(depth.colormap(field)[:, :, ::-1].copy())
    report = dict(size=[w, h], focal_px=round(focal, 2), gaps=gaps, note=note)
    return photo, heat, report
