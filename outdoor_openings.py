"""Evaluate visible boundaries in pixels and show inferred spans locally."""
import argparse
import csv
import json
import cv2
import numpy as np

from outdoor_masks import frames, OUT, fuse
from src.openings import rows, runs, openings, visible_width


def compare(split):
    detail = []
    for i, (_, truth, mask, depth, focal, boxes) in enumerate(frames(split)):
        for method, view in (("raw", mask), ("fused", fuse(mask, depth))):
            for y, choices in zip(rows(len(mask)), openings(view, depth, focal, boxes)):
                candidates = [r for r in runs(truth[y]) if r[1]-r[0] >= 5]
                ref = max(candidates, key=lambda v: v[1]-v[0], default=None)
                pred = choices[0] if choices else None
                left, right = (pred.left, pred.right) if pred else (None, None)
                ref_width = ref[1]-ref[0] if ref else 0
                err = (abs(left-ref[0])+abs(right-ref[1]))/2 if ref and pred else None
                detail.append(dict(frame=i, method=method, y=y, reference_px=ref_width,
                                   left=left, right=right, endpoint_error_px=err,
                                   error_px=abs((pred.pixels if pred else 0)-ref_width),
                                   additional_runs=max(0, len(choices)-1),
                                   clipped=bool(pred and pred.frame_edge),
                                   box_contacts=pred.obstacle_edges if pred else 0,
                                   estimate_m=pred.width_m if pred else None))
    with (OUT/f"openings-{split}.csv").open("w", newline="") as f:
        writer = csv.DictWriter(f, detail[0])
        writer.writeheader()
        writer.writerows(detail)
    result = {}
    for method in ("raw", "fused"):
        items = [r for r in detail if r["method"] == method]
        both = [r["endpoint_error_px"] for r in items if r["endpoint_error_px"] is not None]
        result[method] = dict(rows=len(items), matched=len(both),
                              missed=sum(r["reference_px"] > 0 and r["left"] is None for r in items),
                              spurious=sum(r["reference_px"] == 0 and r["left"] is not None for r in items),
                              clipped=sum(r["clipped"] for r in items),
                              box_contacts=sum(r["box_contacts"] for r in items),
                              width_mae_px=float(np.mean([r["error_px"] for r in items])),
                              endpoint_mae_px=float(np.mean(both)) if both else None)
    return result


def preview(photo):
    import os
    os.environ.setdefault("CUDA_MODULE_LOADING", "LAZY")
    from cache_depth import infer
    from src.predictor import Predictor
    from prepare import DATA
    rgb = cv2.imread(str(photo))
    if rgb is None:
        raise ValueError("Cannot decode photograph")
    depth, mask, focal = infer(cv2.cvtColor(rgb, cv2.COLOR_BGR2RGB), Predictor(DATA/"model/best.pt"))
    h, w = mask.shape
    image = cv2.resize(rgb, (w, h))
    sections = openings(fuse(mask, depth), depth, focal)
    for group in sections:
        for span in group:
            colour = (30, 170, 245) if span.frame_edge else (215, 216, 40)
            cv2.line(image, (span.left, span.y), (span.right-1, span.y), colour, 1)
            for x in (span.left, span.right-1):
                cv2.circle(image, (x, span.y), 2, (20, 30, 210), -1)
    OUT.mkdir(exist_ok=True, parents=True)
    if not cv2.imwrite(str(OUT/"openings.png"), image):
        raise OSError("Cannot save preview")
    value = visible_width(sections, interior=True)
    print("Research preview only. No route decision.")
    print(f"Interior estimate {value:.2f} m" if value is not None else
          "Insufficient complete opening rows for a width estimate.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--photo")
    args = parser.parse_args()
    if args.photo:
        preview(args.photo)
    else:
        report = {split: compare(split) for split in ("val", "test")}
        (OUT/"openings.json").write_text(json.dumps(report, indent=2)+"\n")
        print(report)
