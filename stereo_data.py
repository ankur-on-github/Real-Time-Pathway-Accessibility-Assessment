"""M15.4. Local Middlebury 2014 training subset, full resolution perfect pairs."""
from concurrent.futures import ThreadPoolExecutor
import hashlib
import json
from pathlib import Path

import cv2
import numpy as np

ROOT = Path("datasets/middlebury2014")
OUT = Path("results/m15")
SCENES = "Adirondack Jadeplant Motorcycle Piano Pipes Playroom Playtable Recycle Shelves Vintage".split()
BASE = "https://vision.middlebury.edu/stereo/data/scenes2014/datasets/"
FILES = ("calib.txt", "im0.png", "im1.png", "disp0.pfm")


def read_pfm(path):
    with path.open("rb") as f:
        if f.readline().strip() != b"Pf":
            raise ValueError("Not a grayscale PFM")
        w, h = map(int, f.readline().split())
        scale = float(f.readline())
        # Middlebury encodes byte order in the sign and ignores magnitude.
        if not np.isfinite(scale) or scale == 0:
            raise ValueError("Unexpected PFM scale")
        values = np.fromfile(f, dtype="<f4" if scale < 0 else ">f4")
    return np.flipud(values.reshape(h, w)).astype(np.float32)


def load(scene):
    folder = ROOT/scene
    info = dict(line.split("=", 1) for line in (folder/"calib.txt").read_text().splitlines() if "=" in line)
    k = np.array([list(map(float, row.split())) for row in info["cam0"].strip("[]").split(";")])
    offset, baseline = float(info["doffs"]), float(info["baseline"])/1000
    shape = int(info["height"]), int(info["width"])
    left, right = (cv2.imread(str(folder/name)) for name in FILES[1:3])
    disp = read_pfm(folder/"disp0.pfm")
    if (any(img is None or img.shape[:2] != shape for img in (left, right))
            or disp.shape != shape or k.shape != (3, 3) or not np.isfinite(k).all()
            or min(k[0, 0], k[1, 1], baseline) <= 0 or not np.isfinite(disp).any()):
        raise ValueError("Invalid stereo data")
    return left, right, disp, k, offset, baseline


def fetch(scene):
    import requests
    folder = ROOT/scene
    folder.mkdir(parents=True, exist_ok=True)
    try:
        for name in FILES:
            path = folder/name
            if path.exists():
                continue
            temp = path.with_suffix(".part")
            for attempt in range(3):
                try:
                    with requests.get(BASE+scene+"-perfect/"+name, stream=True, timeout=60) as r:
                        r.raise_for_status()
                        with temp.open("wb") as f:
                            for block in r.iter_content(1 << 18):
                                f.write(block)
                    temp.replace(path)
                    break
                except requests.RequestException:
                    if attempt == 2:
                        raise
        left, _, disp, _, _, _ = load(scene)
        print(scene, left.shape, flush=True)
        return dict(shape=list(disp.shape), finite=int(np.isfinite(disp).sum()),
                    sha256={f: hashlib.sha256((folder/f).read_bytes()).hexdigest() for f in FILES})
    except Exception as exc:
        print(scene, str(exc)[:180], flush=True)
        return dict(error=type(exc).__name__)


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True, parents=True)
    with ThreadPoolExecutor(4) as pool:
        report = dict(zip(SCENES, pool.map(fetch, SCENES)))
    (OUT/"stereo.json").write_text(json.dumps(report, indent=2)+"\n")
    if any("error" in r for r in report.values()):
        raise SystemExit("Some scenes failed verification")
