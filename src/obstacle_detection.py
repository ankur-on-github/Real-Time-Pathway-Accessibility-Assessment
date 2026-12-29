"""Compare fixed-camera RGB frames and localise likely ground contacts."""

from __future__ import annotations

from .occupancy_grid import FREE, UNKNOWN, BLOCKED, build_grid


def _changes(current, reference):
    import numpy as np

    if (current.shape != reference.shape or current.ndim != 3 or current.shape[2] != 3
            or not current.size or current.dtype != np.uint8 or reference.dtype != np.uint8):
        raise ValueError("Expected two matching uint8 RGB images.")
    # Correct a modest exposure change using sparsely sampled background.
    a, b = current[::8, ::8].mean(axis=2), reference[::8, ::8].mean(axis=2)
    valid = (b > 35) & (b < 235)
    gain = float(np.median(a[valid]/b[valid])) if valid.any() else 1.0
    gain = max(0.85, min(1.15, gain))
    # Pairwise operations avoid repeated reductions over millions of short RGB rows.
    def bounds(rgb):
        r, g, b = rgb[..., 0], rgb[..., 1], rgb[..., 2]
        return np.minimum(np.minimum(r, g), b), np.maximum(np.maximum(r, g), b)

    left, right = current.astype(np.float32), reference.astype(np.float32)
    low, high = bounds(left - right*gain)
    difference = np.maximum(-low, high)
    chroma = high - low
    # Keep brightness-only changes ambiguous, including coloured shadows.
    low, high = bounds((left + 5) / (right + 5))
    tint = high - low
    dark = (bounds(current)[1] < 16) | (bounds(reference)[1] < 16)
    ambiguous = (difference >= 24) | dark
    strong = (difference >= 42) & (chroma >= 36) & (tint >= 0.18) & ~dark
    return strong, ambiguous


def detect_changes(current, reference):
    """Return strong colour changes only. For visibility use ground_map."""
    return _changes(current, reference)[0]


def ground_map(current, reference, setup, cm_per_cell=5, *, visible=None, pathway=None, support=None):
    """Return grid and detailed masks. Optional binary masks use camera coordinates."""
    import cv2
    import numpy as np

    if current.shape[:2] != setup.image_size[::-1]:
        raise ValueError("Calibration resolution mismatch.")
    if not np.isfinite(cm_per_cell) or cm_per_cell < setup.cm_per_px:
        raise ValueError("A grid cell must span at least one overhead sample.")
    samples = round(cm_per_cell / setup.cm_per_px)
    if not np.isclose(samples*setup.cm_per_px, cm_per_cell, rtol=1e-8):
        raise ValueError("Use a whole number of overhead samples per cell.")
    cols = int(setup.width_cm / cm_per_cell + 1e-9)
    rows = int(setup.length_cm / cm_per_cell + 1e-9)
    if not cols or not rows:
        raise ValueError("Grid cells exceed the calibrated rectangle.")
    # Never drop part of the entrance-to-exit distance. A partial strip
    # at the right edge is excluded from the usable width.
    if not np.isclose(rows*cm_per_cell, setup.length_cm, rtol=1e-8):
        raise ValueError("Choose a cell size dividing the path length exactly.")
    scale = 1/setup.cm_per_px
    matrix = np.array([[scale, 0, -0.5], [0, scale, -0.5], [0, 0, 1]]) @ setup.matrix

    def project(mask):
        if mask.shape != current.shape[:2] or not np.isin(mask, [0, 1, 255]).all():
            raise ValueError("Expected a camera-sized binary mask.")
        return cv2.warpPerspective(mask.astype(np.uint8), matrix,
                                   (cols*samples, rows*samples),
                                   flags=cv2.INTER_NEAREST).astype(bool)

    strong, ambiguous = _changes(current, reference)
    seen = ~project(ambiguous)
    inside = np.ones_like(seen) if pathway is None else project(pathway)
    candidates = project(strong)
    if visible is not None:
        valid = project(visible)
        seen &= valid
        candidates &= valid

    # The entrance is row zero. Only the nearest visible edge of each
    # connected region is evidence of contact. Its extent behind is unknown.
    contacts = np.zeros_like(seen)
    count, labels, stats, _ = cv2.connectedComponentsWithStats(candidates.astype(np.uint8))
    for label in range(1, count):
        x, y, w, h, area = stats[label]
        if area < 6 or y == 0:
            continue
        patch = labels[y:y+h, x:x+w] == label
        first = patch.argmax(axis=0)
        # Ignore apparent overhangs far above the base of the object.
        keep = first <= max(1, round(3/setup.cm_per_px))
        contacts[y+first[keep], x+np.flatnonzero(keep)] = True
    # AI can withhold evidence, but cannot erase measured contacts or reveal hidden areas.
    if support is not None:
        seen &= project(support)
    detail = build_grid(contacts, seen, inside)

    def cells(mask):
        return mask.reshape(rows, samples, cols, samples)

    grid = build_grid(cells(detail == BLOCKED).any(axis=(1, 3)),
                      cells(detail == FREE).all(axis=(1, 3)),
                      cells(inside).all(axis=(1, 3)))
    return grid, detail
