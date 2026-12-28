"""Frozen image audit. No metric route or navigation decisions."""
import csv
import json
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import cv2
import numpy as np

from prepare import CACHE, DATA, SOURCE, W, H
from segment import overlay, seoul_frame

OUT = Path("results/image-audit")


def ranks(values):
    _, keys, counts = np.unique(values, return_inverse=True, return_counts=True)
    return (np.cumsum(counts)-(counts-1)/2)[keys]


def span(mask):
    """Median longest contiguous visible run in the lower middle of the frame."""
    h, w = mask.shape
    lengths = []
    for line in mask[3*h//5:4*h//5]:
        edges = np.flatnonzero(np.diff(np.r_[0, line, 0]))
        lengths.append(max(edges[1::2]-edges[::2], default=0))
    return float(np.median(lengths)/w)


def preview(name, rgb, scores):
    cv2.imwrite(str(OUT/name), overlay(rgb, scores)[:, :, ::-1])


def mobile(model):
    counts = np.zeros((3, 3), dtype=np.int64)
    with np.load(CACHE/"test.npz") as archive:
        names, targets = archive["names"], archive["target"]
        assert len(names) == 143 and len(set(names)) == 143
        for i, (name, target) in enumerate(zip(names, targets)):
            frame = cv2.imread(str(SOURCE/"images"/name),
                               cv2.IMREAD_COLOR | cv2.IMREAD_IGNORE_ORIENTATION)
            rgb = cv2.resize(frame, (W, H), interpolation=cv2.INTER_AREA)[:, :, ::-1].copy()
            scores = model(rgb)
            if i in (0, 71, 142):
                preview(f"mobile-{i+1}.jpg", frame[:, :, ::-1], model(frame[:, :, ::-1].copy()))
            for j, pair in enumerate((scores >= .5, target.astype(bool))):
                floor, box = pair
                if j == 0:
                    pred = np.array([floor, box, floor & ~box])
                else:
                    truth = np.array([floor, box, floor & ~box])
            for k, mask in enumerate((pred & truth, pred & ~truth, ~pred & truth)):
                counts[:, k] += mask.sum(axis=(1, 2))
    result = {"images": len(names)}
    for key, (tp, fp, fn) in zip(("floor", "box_region", "floor_excluding_boxes"), counts.tolist()):
        result[key] = dict(tp=tp, fp=fp, fn=fn, iou=tp/(tp+fp+fn),
                           precision=tp/(tp+fp), recall=tp/(tp+fn))
    return result


def seoul(model):
    with (DATA/"seoul"/"pairs.csv").open(encoding="utf8") as f:
        widths = [float(r["width_m"]) for r in csv.DictReader(f)]
    assert len(widths) == 514
    spans = []
    with ThreadPoolExecutor(3) as pool:
        for start in range(1, len(widths)+1, 12):
            for i, rgb in enumerate(pool.map(seoul_frame, range(start, min(start+12, len(widths)+1))), start):
                scores = model(rgb)
                spans.append(span((scores[0] >= .5) & (scores[1] < .5)))
                if i in (1, 171, 341):
                    preview(f"seoul-{i}.jpg", rgb, scores)
            if len(spans) % 60 == 0:
                print(len(spans), flush=True)
    with (OUT/"seoul.csv").open("w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["row", "fraction", "width_m"])
        writer.writerows(zip(range(1, len(widths)+1), spans, widths))
    return dict(images=len(spans), min_m=min(widths), max_m=max(widths),
                under_90_cm=sum(w < .9 for w in widths), zero_span=spans.count(0),
                spearman=float(np.corrcoef(ranks(spans), ranks(widths))[0, 1]))


if __name__ == "__main__":
    import torch
    from src.predictor import Predictor
    OUT.mkdir(exist_ok=True, parents=True)
    predictor = Predictor(DATA/"model/best.pt")
    results = dict(device=torch.cuda.get_device_name() if predictor.device == "cuda" else "cpu",
                   epoch=predictor.epoch)
    for task in (mobile, seoul):
        results[task.__name__] = task(predictor)
        print(results, flush=True)
        (OUT/"metrics.json").write_text(json.dumps(results, indent=2)+"\n", encoding="utf8")
