"""Build aligned RGB, walkable-area and obstacle-box region targets."""
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
import csv
import json
from pathlib import Path

import cv2
import numpy as np

DATA = Path(__file__).resolve().parent/"datasets"
SOURCE = DATA/"mobile"
CACHE = DATA/"prepared"
W, H = 160, 288
SPLITS = ("train", "val", "test")


def rasterize(image, annotations):
    scale = np.array([W/image["width"], H/image["height"]])
    masks = np.zeros((2,H,W), np.uint8)
    for a in annotations:
        if a["category_id"] == 2 and a["segmentation"]:
            for poly in a["segmentation"]:
                points = np.array(poly).reshape(-1,2)
                if len(points) < 3 or not np.isfinite(points).all():
                    raise ValueError("Bad polygon")
                cv2.fillPoly(masks[0], [np.rint(points*scale).astype(np.int32)], 1)
        elif a["category_id"] == 1:
            x,y,w,h = a["bbox"]
            if min(w,h) <= 0:
                raise ValueError("Bad box")
            left, top = np.floor(np.maximum([x,y],0)*scale).astype(int)
            right, bottom = np.ceil(np.array([x+w,y+h])*scale).astype(int)
            masks[1,top:bottom,left:right] = 1
        else:
            raise ValueError("Unexpected category or absent floor mask")
    if not masks[0].any():
        raise ValueError("Empty floor mask")
    return masks


def convert(item):
    image, annotations = item
    path = SOURCE/"images"/Path(image["file_name"]).name
    bgr = cv2.imdecode(np.fromfile(path, np.uint8), cv2.IMREAD_COLOR | cv2.IMREAD_IGNORE_ORIENTATION)
    if bgr is None or bgr.shape[:2] != (image["height"], image["width"]):
        raise ValueError(f"Image size mismatch for {path.name}")
    rgb = cv2.resize(bgr, (W,H), interpolation=cv2.INTER_AREA)[:,:,::-1]
    return rgb, rasterize(image, annotations)


def build():
    CACHE.mkdir(exist_ok=True)
    with (SOURCE/"metadata.csv").open(encoding="utf-8-sig") as f:
        rows = list(csv.DictReader(f))
    if len(rows) != 994 or len({r["image"] for r in rows}) != len(rows):
        raise ValueError("Unexpected or duplicate frame IDs")
    sources, results = set(), {}
    for split, count in zip(SPLITS, (696,155,143)):
        meta = {r["image"]:r for r in rows if r["split"] == split}
        videos = {r["source_video"] for r in meta.values()}
        manifest = (SOURCE/"splits"/f"{split}.txt").read_text().splitlines()
        if len(manifest) != count or set(manifest) != set(meta):
            raise ValueError("Metadata differs from the official split")
        if sources & videos:
            raise ValueError("A source video appears in multiple splits")
        sources.update(videos)
        doc = json.loads((SOURCE/"annotations"/f"instances_{split}.json").read_bytes())
        images = {r["id"]: r for r in doc["images"]}
        if len(images) != count or {i["file_name"] for i in images.values()} != set(meta):
            raise ValueError("Image manifest differs from annotations")
        boxes = defaultdict(list)
        for ann in doc["annotations"]:
            if ann["image_id"] not in images:
                raise ValueError("Missing image for annotation")
            boxes[ann["image_id"]].append(ann)
        for k, image in images.items():
            item = meta[image["file_name"]]
            for category, field in [(2,"num_free_space_annotations"),(1,"num_obstacle_annotations")]:
                if sum(a["category_id"] == category for a in boxes[k]) != int(item[field]):
                    raise ValueError("Annotation count mismatch")
        with ThreadPoolExecutor(4) as pool:
            pairs = list(pool.map(convert, [(image, boxes[k]) for k,image in images.items()]))
        rgb, target = (np.stack(items) for items in zip(*pairs))
        names = [r["file_name"] for r in images.values()]
        np.savez(CACHE/f"{split}.npz", rgb=rgb, target=target, names=names,
                 videos=[meta[n]["source_video"] for n in names])
        results[split] = dict(images=count, videos=len(videos),
                              positive_pixels=target.mean(axis=(0,2,3)).round(5).tolist(),
                              annotated_box_frames=int(target[:,1].any(axis=(1,2)).sum()))
        print(split, results[split], flush=True)
    (CACHE/"coverage.json").write_text(json.dumps(results, indent=2))


if __name__ == "__main__":
    build()
