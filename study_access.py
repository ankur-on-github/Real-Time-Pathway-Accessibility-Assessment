"""M17 offline visual classification. Keep image-level data outside Git."""
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor
import csv
import hashlib
import json

import cv2
import numpy as np

from prepare import CACHE, DATA, H, SOURCE, SPLITS, W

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


if __name__ == "__main__":
    audit()
