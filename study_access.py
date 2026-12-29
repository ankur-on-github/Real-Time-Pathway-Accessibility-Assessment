"""M17 offline visual classification. Keep image-level data outside Git."""
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor
import csv
import hashlib
import json
import os

import cv2
import numpy as np

from prepare import CACHE, DATA, H, SOURCE, SPLITS, W

os.environ.setdefault("CUDA_MODULE_LOADING", "LAZY")
OUT = DATA.parent / "results/m17"
DOC = DATA.parent / "docs/m17"


def save(name, value):
    OUT.mkdir(parents=True, exist_ok=True)
    text = json.dumps(value, indent=2, allow_nan=False)
    (OUT / name).write_bytes((text + "\n").encode())
    print(text)


def outdoor(rows):
    groups = defaultdict(list)
    videos, names = {}, set()
    for row in rows:
        video, split = row["source_video"], row["split"]
        if not video or split not in SPLITS or videos.setdefault(video, split) != split:
            raise ValueError("Missing video or overlapping video splits")
        if not row["image"] or row["image"] in names:
            raise ValueError("Invalid or duplicate frame")
        names.add(row["image"])
        if row["scene"].startswith("outdoor_"):
            if row["status"] not in ("clear", "constrained"):
                raise ValueError("Unexpected outdoor label")
            groups[split].append(row)
    return groups


def metadata():
    with (SOURCE / "metadata.csv").open(encoding="utf-8-sig") as f:
        groups = outdoor(csv.DictReader(f))
    if [len(groups[s]) for s in SPLITS] != [571, 99, 143]:
        raise ValueError("Unexpected Mobile outdoor split sizes")
    return groups


def decode(row):
    path = SOURCE / "images" / row["image"]
    frame = cv2.imread(str(path), cv2.IMREAD_COLOR | cv2.IMREAD_IGNORE_ORIENTATION)
    if frame is None or frame.shape[:2] != (int(row["height"]), int(row["width"])):
        raise ValueError("Missing or incorrect source image")
    return cv2.resize(frame, (W, H), interpolation=cv2.INTER_AREA)[:, :, ::-1].copy()


def images(rows):
    with ThreadPoolExecutor(4) as workers:
        return np.stack(list(workers.map(decode, rows)))


def profile(rows):
    by_video = defaultdict(Counter)
    for row in rows:
        by_video[row["source_video"]][row["status"]] += 1
    return dict(frames=len(rows), videos=len(by_video),
                clear=sum(r["status"] == "clear" for r in rows),
                constrained=sum(r["status"] == "constrained" for r in rows),
                clear_videos=sum(c["clear"] > 0 for c in by_video.values()),
                mixed_videos=sum(len(c) == 2 for c in by_video.values()),
                scenes=dict(sorted(Counter(r["scene"] for r in rows).items())))


def audit():
    groups = metadata()
    seen, result = {}, {}
    for split in SPLITS:
        rows = groups[split]
        rgb = images(rows)
        with np.load(CACHE / (split + ".npz")) as data:
            idx = {name: i for i, name in enumerate(data["names"])}
            prepared, videos = data["rgb"], data["videos"]
            for row, frame in zip(rows, rgb):
                i = idx[row["image"]]
                if videos[i] != row["source_video"] or not np.array_equal(frame, prepared[i]):
                    raise ValueError("Source and prepared frames disagree")
                key = hashlib.sha256(frame).digest()
                if seen.setdefault(key, split) != split:
                    raise ValueError("Duplicate resized RGB across splits")
        result[split] = profile(rows)
    save("audit.json", dict(splits=result, unique_rgb=len(seen), shared_videos=0,
                            shared_rgb=0, mismatched_prepared=0))


METHODS = ("hog", "resnet")


def unit(x):
    if x.ndim != 2 or not np.isfinite(x).all():
        raise ValueError("Expected finite vectors")
    return x / np.maximum(np.linalg.norm(x, axis=1, keepdims=True), 1e-12)


def descriptors(rgb, device=None):
    import torch
    from torchvision.models import resnet18, ResNet18_Weights
    if rgb.dtype != np.uint8 or rgb.shape[1:] != (H, W, 3) or not len(rgb):
        raise ValueError("Invalid RGB batch")
    torch.backends.cudnn.allow_tf32 = False
    device = device or ("cuda" if torch.cuda.is_available() else "cpu")
    hog = cv2.HOGDescriptor((80, 144), (32, 32), (16, 16), (16, 16), 9)
    contours = np.stack([hog.compute(cv2.resize(cv2.cvtColor(x, cv2.COLOR_RGB2GRAY),
                                              (80, 144), interpolation=cv2.INTER_AREA)).ravel()
                         for x in rgb])
    model = resnet18(weights=ResNet18_Weights.IMAGENET1K_V1)
    model.fc = torch.nn.Identity()
    model.to(device).eval()
    mean = torch.tensor([.485, .456, .406], device=device).view(1, 3, 1, 1)
    std = torch.tensor([.229, .224, .225], device=device).view(1, 3, 1, 1)
    vectors = []
    with torch.inference_mode():
        for start in range(0, len(rgb), 32):
            batch = torch.from_numpy(rgb[start:start+32]).to(device).permute(0, 3, 1, 2)
            vectors.append(model((batch.float()/255 - mean)/std).cpu().numpy())
    return dict(hog=unit(contours), resnet=unit(np.concatenate(vectors)))


def fingerprint(rows):
    # Bind cached features to ordered images and their exact source bytes.
    h = hashlib.sha256()
    for r in rows:
        h.update(json.dumps(r["image"]).encode())
        h.update(hashlib.sha256((SOURCE / "images" / r["image"]).read_bytes()).digest())
    return h.hexdigest()


def extract():
    import torch
    if torch.cuda.is_available():
        torch.zeros(1, device="cuda")
    OUT.mkdir(parents=True, exist_ok=True)
    result = {"device": "cuda" if torch.cuda.is_available() else "cpu"}
    for split, rows in metadata().items():
        rgb = images(rows)
        values = descriptors(rgb)
        repeat = descriptors(rgb[:4])
        errors = {k: float(np.max(np.abs(values[k][:4] - repeat[k]))) for k in METHODS}
        if max(errors.values()) > 1e-4:
            raise ValueError("Inconsistent feature extraction")
        np.savez(OUT / f"{split}.npz", fingerprint=fingerprint(rows), **values)
        result[split] = dict(shape={k: list(v.shape) for k, v in values.items()}, repeat_max=errors)
    save("features.json", result)


def load_features(rows, split):
    with np.load(OUT / f"{split}.npz") as archive:
        if str(archive["fingerprint"]) != fingerprint(rows):
            raise ValueError("Stale image features. Repeat extraction.")
        return {m: archive[m].astype(np.float64) for m in METHODS}


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    actions = {name: globals()[name] for name in ["audit","extract"]}
    parser.add_argument("action", nargs="?", choices=actions, default="audit")
    actions[parser.parse_args().action]()
