"""Estimate a distance using an identified reference object. Research use only."""
import argparse
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageOps

from src.segment_scale import lengths, scaled, independent


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("photo", type=Path)
    parser.add_argument("--reference", type=int, nargs=4, required=True, metavar=("X1","Y1","X2","Y2"))
    parser.add_argument("--metres", type=float, required=True)
    parser.add_argument("--target", type=int, nargs=4, required=True, metavar=("X1","Y1","X2","Y2"))
    args = parser.parse_args()
    with Image.open(args.photo) as image:
        rgb = np.asarray(ImageOps.exif_transpose(image).convert("RGB"))
    h, w = rgb.shape[:2]
    pairs = np.array([args.reference, args.target]).reshape(2, 2, 2)
    independent(pairs)
    if np.any(pairs < 0) or np.any(pairs >= [w, h]) or np.any(np.all(pairs[:, 0] == pairs[:, 1], axis=1)):
        parser.error("Select distinct endpoints within the upright photo")
    from src.walksafe.depth import estimate
    z, f = estimate(cv2.cvtColor(rgb, cv2.COLOR_RGB2BGR), h, w, return_focal=True)
    k = [[f, 0, (w-1)/2], [0, f, (h-1)/2], [0, 0, 1]]
    ref, target = lengths(pairs, z, k)
    if not np.isfinite(target):
        parser.error("No usable target depth")
    corrected = scaled(target, ref, args.metres)
    print(f"Raw {target:.3f} m, reference-adjusted {corrected:.3f} m. No passage decision.")


if __name__ == "__main__":
    main()
