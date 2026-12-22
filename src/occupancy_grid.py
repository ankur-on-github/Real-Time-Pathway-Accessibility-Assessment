"""Ground masks on a uniform grid. Rows run from entrance to exit."""

from __future__ import annotations

FREE, BLOCKED, UNKNOWN = 0, 1, 2


def build_grid(changes, visible, pathway):
    """Combine aligned, binary footprint, visibility and pathway masks."""
    import numpy as np

    masks = [np.asarray(mask) for mask in (changes, visible, pathway)]
    if any(m.ndim != 2 or not m.size or m.shape != masks[0].shape
           or not np.isin(m, [0, 1, 255]).all() for m in masks):
        raise ValueError("Use nonempty binary masks of the same 2D shape.")
    occupied, seen, inside = (m.astype(bool) for m in masks)
    return np.where(~inside | occupied, BLOCKED,
                    np.where(seen, FREE, UNKNOWN)).astype(np.uint8)
