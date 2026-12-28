"""Inspect a single visible section. Do not infer a pass or a route."""
import argparse
from dataclasses import asdict

import numpy as np
from PIL import Image, ImageOps

from cache_depth import infer
from prepare import DATA
from src.section import section


if __name__ == "__main__":
    from src.predictor import Predictor
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("photo")
    args = parser.parse_args()
    with Image.open(args.photo) as source:
        frame = ImageOps.exif_transpose(source).convert("RGB")
        frame.thumbnail((1280, 1280), Image.Resampling.LANCZOS)
        result = section(*infer(np.asarray(frame), Predictor(DATA/"model/best.pt")))
    print("Experimental visible section only. No calibrated clearance or route decision.")
    print(asdict(result) if result else "Insufficient visible floor")
