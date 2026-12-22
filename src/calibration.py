"""Four-point calibration of a level rectangular ground plane."""

from __future__ import annotations

from dataclasses import asdict, dataclass
import json
from math import isfinite
from pathlib import Path

ORIENTATION = "near-left origin, x right, y toward far exit"


def _quad(points):
    import numpy as np

    p = np.asarray(points, dtype=np.float64)
    if p.shape != (4, 2) or not np.isfinite(p).all():
        raise ValueError("Provide four finite coordinate pairs.")
    edges = np.roll(p, -1, axis=0) - p
    following = np.roll(edges, -1, axis=0)
    turns = edges[:, 0]*following[:, 1] - edges[:, 1]*following[:, 0]
    tolerance = np.max(np.sum(edges**2, axis=1)) * 1e-4
    if not (np.all(turns > tolerance) or np.all(turns < -tolerance)):
        raise ValueError("Corners must form a convex, non-flattened quadrilateral.")
    return p


def estimate_homography(image_px, ground_cm):
    """Map four ordered image points to matching ground coordinates in cm."""
    import cv2
    import numpy as np

    src, dst = _quad(image_px), _quad(ground_cm)
    matrix, _ = cv2.findHomography(src, dst, method=0)
    if matrix is None or not np.isfinite(matrix).all():
        raise ValueError("Could not compute a stable ground mapping.")
    return matrix


@dataclass(frozen=True)
class Calibration:
    setup_id: str
    image_size: tuple[int, int]
    corners: tuple[tuple[float, float], ...]
    width_cm: float
    length_cm: float
    cm_per_px: float = 1.0
    orientation: str = ORIENTATION

    def __post_init__(self):
        if not isinstance(self.setup_id, str) or not self.setup_id.strip():
            raise ValueError("Enter a camera setup ID.")
        if self.orientation != ORIENTATION:
            raise ValueError("Unsupported orientation.")
        if len(self.image_size) != 2 or any(type(n) is not int or not 1 < n < 32767
                                            for n in self.image_size):
            raise ValueError("Invalid source image dimensions.")
        if not all(isfinite(n) and n > 0 for n in
                   (self.width_cm, self.length_cm, self.cm_per_px)):
            raise ValueError("Enter positive finite dimensions and scale.")
        if max(self.width_cm, self.length_cm) / self.cm_per_px > 32765:
            raise ValueError("Increase the scale in centimetres per pixel.")
        w, h = self.output_size
        if min(w, h) < 2 or w*h > 16000000:
            raise ValueError("Adjust scale to produce a usable view under 16 megapixels.")
        p = _quad(self.corners)
        if (p < 0).any() or (p >= self.image_size).any():
            raise ValueError("All corners must be inside the source image.")
        a, b, c, d = p
        if a[0] >= b[0] or d[0] >= c[0] or a[1] >= d[1] or b[1] >= c[1]:
            raise ValueError("Select far left, far right, near right, near left.")
        object.__setattr__(self, "image_size", tuple(self.image_size))
        object.__setattr__(self, "corners", tuple(map(tuple, p.tolist())))

    @property
    def output_size(self):
        """Include the origin and the last whole pixel inside each extent."""
        return tuple(int(n / self.cm_per_px + 1e-9) + 1
                     for n in (self.width_cm, self.length_cm))

    @property
    def matrix(self):
        w, h = self.width_cm, self.length_cm
        return estimate_homography(self.corners, [(0, h), (w, h), (w, 0), (0, 0)])

    def save(self, path):
        Path(path).write_text(json.dumps(asdict(self), indent=2), encoding="utf8")

    @classmethod
    def load(cls, path):
        fields = json.loads(Path(path).read_text(encoding="utf8"))
        if not isinstance(fields, dict) or set(fields) != set(cls.__dataclass_fields__):
            raise ValueError("Incomplete calibration file.")
        try:
            return cls(**fields)
        except (TypeError, OverflowError) as exc:
            raise ValueError("Invalid calibration values.") from exc
