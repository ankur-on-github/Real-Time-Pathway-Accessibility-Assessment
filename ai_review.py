"""Offline image/video smoke test and paired development checks for a frozen model."""
from datetime import datetime
import json

import cv2
import numpy as np

from compare import compare
from map_ground import RESULTS, SCENES, LIMITS, fixture, analyse_frame
from prepare import CACHE, SOURCE, DATA
from replay import writer
from segment import process
from src.predictor import Predictor


def validate(media, expected):
    cap = cv2.VideoCapture(str(media))
    try:
        for i in range(expected):
            ok, frame = cap.read()
            if not ok or not frame.size:
                raise ValueError(f"Frame {i} unreadable")
        if cap.read()[0]:
            raise ValueError("Unexpected extra frame")
    finally:
        cap.release()


def smoke(model, folder):
    with np.load(CACHE/"val.npz") as data:
        video_id = sorted(set(data["videos"]))[0]
        names = sorted(data["names"][data["videos"] == video_id])
    # These are sampled frames. This is a constructed clip, not the original recording.
    if len(names) < 2:
        raise ValueError("Need at least two frames from one validation video")
    video = folder/"sample.avi"
    out = writer(video, "FFV1", 4, (320,568))
    try:
        for name in names:
            frame = cv2.imread(str(SOURCE/"images"/name), cv2.IMREAD_COLOR | cv2.IMREAD_IGNORE_ORIENTATION)
            out.write(cv2.resize(frame, (320,568), interpolation=cv2.INTER_AREA))
    finally:
        out.release()
    single = process(model, folder/"still", image=SOURCE/"images"/names[0])
    sequence = process(model, folder/"sequence", video=video)
    validate(folder/"sequence"/"overlay.mp4", len(names))
    if cv2.imread(str(folder/"still"/"overlay.png")).shape[:2] != (2276,1280):
        raise ValueError("Expected native image dimensions")
    return dict(single=single, sequence=sequence)


def paired(model, folder):
    rows = []
    for scene in (*SCENES, *LIMITS):
        frame, ref, setup, visible = fixture(scene)
        base = analyse_frame(frame, ref, setup, scene, 5, visible)
        fused = analyse_frame(frame, ref, setup, scene, 5, visible, predictor=model)
        changed = analyse_frame(frame, ref, setup, scene, 5, visible, predictor=model, change_only=True)
        if np.any((base.grid != 0) & ((fused.grid == 0) | (changed.grid == 0))):
            raise AssertionError("Fusion revealed unobserved cells")
        fused.preview.save(folder/(scene+".png"))
        changed.preview.save(folder/(scene+"-change.png"))
        rows.append(dict(change_only=changed.decision["status"],
                         change_only_cm=changed.decision["widest_confirmed_cm"], scene=scene, original=base.decision["status"],
                         summed=compare(base.grid)["summed"], fused=fused.decision["status"],
                         original_cm=base.decision["widest_confirmed_cm"],
                         fused_cm=fused.decision["widest_confirmed_cm"]))
    return rows


if __name__ == "__main__":
    root = RESULTS/datetime.now().strftime("ai-review-%Y%m%d-%H%M%S-%f")
    root.mkdir(parents=True)
    net = Predictor(DATA/"model"/"best.pt")
    results = smoke(net, root)
    results["paired"] = paired(net, root)
    (root/"review.json").write_text(json.dumps(results, indent=2))
    print(root)
    print(results)
