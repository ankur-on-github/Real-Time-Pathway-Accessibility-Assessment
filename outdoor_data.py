"""Retrieve the official ETH3D two-view training files to the ignored dataset tree."""
from concurrent.futures import ThreadPoolExecutor
import hashlib
import json
from pathlib import Path
import shutil
import subprocess

ROOT = Path("datasets/eth3d")
OUT = Path("results/m16")
ARCHIVES = ("two_view_training.7z", "two_view_training_gt.7z")


def fetch(name):
    import requests
    target = ROOT/name
    if not target.exists():
        temp = target.with_suffix(".part")
        with requests.get("https://www.eth3d.net/data/"+name, stream=True, timeout=120) as r:
            r.raise_for_status()
            with temp.open("wb") as f:
                for block in r.iter_content(1024*256):
                    f.write(block)
        temp.replace(target)
    digest = hashlib.sha256(target.read_bytes()).hexdigest()
    published = Path("docs/m16/data.json")
    if published.exists() and digest != json.loads(published.read_text())["sha256"][name]:
        raise ValueError("Unexpected ETH3D archive revision")
    exe = shutil.which("7z") or r"C:\Program Files\7-Zip\7z.exe"
    subprocess.run([exe, "t", str(target)], check=True, stdout=subprocess.DEVNULL)
    subprocess.run([exe, "x", str(target), "-o"+str(ROOT), "-y"], check=True,
                   stdout=subprocess.DEVNULL)
    return digest


def acquire():
    ROOT.mkdir(exist_ok=True, parents=True)
    OUT.mkdir(exist_ok=True, parents=True)
    with ThreadPoolExecutor(2) as pool:
        return dict(zip(ARCHIVES, pool.map(fetch, ARCHIVES)))


def scenes():
    selected = sorted(p for p in ROOT.iterdir() if p.is_dir() and p.name.startswith(
        ("electro_", "facade_", "forest_", "playground_", "terrace_")))
    if len(selected) != 17:
        raise ValueError("Expected 17 outdoor pairs")
    return selected


def load(folder):
    import cv2
    import numpy as np
    from stereo_data import read_pfm
    meta = dict(line.split("=", 1) for line in (folder/"calib.txt").read_text().splitlines())
    f = float(meta["cam0"][1:].split()[0])
    b, offset = float(meta["baseline"])/1000, float(meta["doffs"])
    left, right, mask = [cv2.imread(str(folder/name), cv2.IMREAD_GRAYSCALE)
                         for name in ("im0.png", "im1.png", "mask0nocc.png")]
    disp = read_pfm(folder/"disp0GT.pfm")
    shape = int(meta["height"]), int(meta["width"])
    if (any(a is None or a.shape != shape for a in (left, right, mask, disp))
            or not np.isfinite([b, f, offset]).all() or min(f, b) <= 0 or offset != 0):
        raise ValueError("Invalid stereo data")
    valid = (mask == 255) & np.isfinite(disp) & (disp+offset > 0)
    if not valid.any():
        raise ValueError("Missing reference")
    ref = np.divide(b*f, disp+offset, where=valid, out=np.full(shape, np.nan))
    return left, right, ref, f*b


def verify():
    import numpy as np
    from cache_depth import check_manifest, CACHE
    from outdoor_frames import mobile
    sha = acquire()
    stereo = {}
    for scene in scenes():
        left, _, ref, _ = load(scene)
        stereo[scene.name] = dict(shape=list(left.shape), valid=int(np.isfinite(ref).sum()))
    videos = set()
    frames = {}
    for split in ("val", "test"):
        rows = mobile(split)
        sources = {r["source_video"] for r, _ in rows}
        if sources & videos or any(t.shape != (2, 288, 160) for _, t in rows):
            raise ValueError("Overlapping videos or malformed mask")
        videos.update(sources)
        frames[split] = dict(images=len(rows), videos=len(sources))
    original = json.loads(Path("docs/m13/seoul.json").read_text())
    if check_manifest() != original["members_sha256"]:
        raise ValueError("Seoul data changed")
    for i in range(1, 515):
        with np.load(CACHE/f"{i}.npz") as item:
            if str(item["signature"]) != original["model_signature"]:
                raise ValueError("Seoul model changed")
    result = dict(eth3d=stereo, sha256=sha, mobile=frames, seoul=514)
    (OUT/"data.json").write_text(json.dumps(result, indent=2)+"\n")
    print(len(stereo), sum(s["valid"] for s in stereo.values()), frames)


if __name__ == "__main__":
    verify()
