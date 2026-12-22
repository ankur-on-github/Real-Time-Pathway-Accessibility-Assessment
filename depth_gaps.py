"""Run the WalkSafe baseline on a metric depth map or two simulated layouts."""

import argparse
import math
from pathlib import Path

import numpy as np

from config.settings import EXAMPLE_CLEARANCE_CM
from src.walksafe import CFG, gaps


def estimate(depth: np.ndarray) -> list[dict]:
    """Reject invalid input and ambiguous full-frame detections."""
    if depth.ndim != 2 or not depth.size or depth.dtype.kind not in "fiu":
        raise ValueError("Expected a nonempty 2D numeric depth map in metres.")
    depth = depth.astype(float, copy=False)
    if not np.isfinite(depth).all() or np.any(depth <= 0):
        raise ValueError("Depth values must be finite and positive.")
    h, w = depth.shape
    if w < CFG["gap_min_width_px"]:
        raise ValueError("Image narrower than the detector minimum.")
    candidates = gaps.find(depth, h, w)
    if any(g["width_px"] == w for g in candidates):
        raise ValueError("Full-frame detection without distinct edges.")
    return candidates


def examples():
    """Simulate the same total opening in one or two intervals."""
    edge = np.ones((100, 400))
    edge[:, :180] = 1.905
    centre = np.ones_like(edge)
    centre[:, :90] = centre[:, -90:] = 1.905
    return [("Edge obstacle", edge), ("Centre obstacle", centre)]


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("depth", nargs="?", type=Path, help="2D .npy depth in metres")
    parser.add_argument("--clearance-cm", type=float, default=EXAMPLE_CLEARANCE_CM)
    args = parser.parse_args()
    if not math.isfinite(args.clearance_cm) or args.clearance_cm <= 0:
        parser.error("Clearance must be finite and positive.")
    if args.depth:
        if args.depth.suffix.lower() != ".npy":
            parser.error("Supply a .npy metric depth map.")
        try:
            scenes = [(args.depth.name, np.load(args.depth, allow_pickle=False))]
        except (OSError, ValueError, EOFError) as error:
            parser.error(str(error))
    else:
        print("Synthetic examples")
        scenes = examples()
    print(f"Assumed horizontal FOV {CFG['fov_deg']} degrees | "
          f"Requested width {args.clearance_cm:g} cm | No route verification")
    for name, depth in scenes:
        print(name)
        try:
            candidates = estimate(depth)
        except ValueError as error:
            print(f"  Uncertain. {error}")
            continue
        if not candidates:
            print("  Uncertain. No candidate gap detected.")
        for gap in candidates:
            width = round(100 * gap["width_m"])
            result = "meets" if width >= args.clearance_cm else "below"
            print(f"  {gap['direction']} | {width} cm | {result} requested width")


if __name__ == "__main__":
    main()
