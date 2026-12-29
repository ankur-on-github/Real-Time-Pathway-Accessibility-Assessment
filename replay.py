"""Offline route assessment for fixed-camera recordings at a nominal constant rate."""

import argparse
import csv
from datetime import datetime
import json
import os
from math import isfinite
from pathlib import Path
from time import perf_counter

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont

from calibrate import Calibration, RESULTS, read_image
from map_ground import analyse_frame, fixture, move_box
from src.visualization import INK, PANEL_SIZE


def writer(path, codec, fps, size):
    stream = cv2.VideoWriter(str(path), cv2.VideoWriter_fourcc(*codec), fps, size)
    if not stream.isOpened():
        raise OSError(f"Cannot create {path} with {codec}")
    return stream


def simulate(folder):
    """Record a moving box, recovery and a covered lens. Drop slot 5 on replay."""
    edge, ref, setup, _ = fixture("Edge box")
    setup.save(folder/"setup.json")
    Image.fromarray(ref).save(folder/"empty.png")
    video = folder/"sequence.avi"
    output = writer(video, "FFV1", 4, setup.image_size)
    try:
        for i in range(40):
            frame = ref.copy()
            if 8 <= i < 26:
                shift = min(90, (i-8)*15, (25-i)*15)
                frame = move_box(edge, ref, shift)
            if 30 <= i < 34:
                frame.fill(0)
            output.write(cv2.cvtColor(frame, cv2.COLOR_RGB2BGR))
    finally:
        output.release()
    return video, ref, setup


def unavailable(label, cause, reason):
    # Build a blank panel from scratch, including when a decode fails after a clear frame.
    page = Image.new("RGB", PANEL_SIZE, INK)
    pen = ImageDraw.Draw(page)
    for y, size, colour, message in [
        (115, 22, "white", label), (230, 46, "#ffce84", "UNCERTAIN"),
        (310, 26, "white", reason), (374, 20, "#cce2ea", "Route cleared pending a fresh view."),
        (540, 16, "#cce2ea", "RESEARCH DEMO   /   UNVALIDATED")]:
        pen.text((560, y), message, anchor="mm", fill=colour, font=ImageFont.load_default(size=size))
    return dict(status="uncertain", cause=cause, reason=reason, route_xy_cm=[],
                bottleneck_xy_cm=None, route_camera_px=[], bottleneck_camera_px=None,
                field_validated=False), page


def frames(cap, fps, drops):
    """Yield timeline slots, inserting blanks for gaps in the source timestamps."""
    count = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
    index = slot = 0
    origin = last_stamp = None
    while True:
        ok, bgr = cap.read()
        if not ok:
            if not index:
                raise ValueError("No readable frames in recording.")
            if slot < count:
                yield slot, index, None, None, "decode_failure"
            return
        stamp = cap.get(cv2.CAP_PROP_POS_MSEC)
        if isfinite(stamp) and stamp >= 0:
            if origin is None:
                origin = stamp
            if last_stamp is not None and last_stamp > origin and stamp <= last_stamp:
                yield slot, index, stamp, None, "stale_timestamp"
                slot += 1
                index += 1
                continue
            last_stamp = stamp
            target = round((stamp-origin)*fps/1000)
            if target-slot > 10*fps:
                yield slot, None, None, None, "timestamp_gap"
                raise ValueError("Timestamp gap exceeds ten seconds. Split the recording.")
            while slot < target:
                yield slot, None, None, None, "timestamp_gap"
                slot += 1
        else:
            stamp = None
        if index in drops:
            yield slot, index, stamp, None, "dropped_frame"
        else:
            yield slot, index, stamp, cv2.cvtColor(bgr, cv2.COLOR_BGR2RGB), None
        slot += 1
        index += 1


def evaluate(frame, fault, ref, setup, label, **settings):
    if fault:
        messages = {"dropped_frame": "Frame deliberately dropped in simulation.",
                    "stale_timestamp": "Source timestamp stopped advancing.",
                    "timestamp_gap": "Missing frame in the recording timeline.",
                    "decode_failure": "Recording ended before the expected frame count."}
        return unavailable(label, fault, messages[fault])
    if frame.shape != ref.shape:
        return unavailable(label, "resolution_change", "Frame dimensions no longer match calibration.")
    gray = cv2.cvtColor(frame, cv2.COLOR_RGB2GRAY)
    if gray.std() < 3 or np.mean((gray < 12) | (gray > 248)) > 0.95:
        return unavailable(label, "hidden_camera", "Camera view is blank or severely clipped.")
    result = analyse_frame(frame, ref, setup, label, **settings)
    return result.decision, result.preview


def replay(video, ref, setup, folder, *, cell=5, width=70, margin=10, extra_error=0, drops=(), predictor=None, change_only=False):
    if ref.shape != (*setup.image_size[::-1], 3):
        raise ValueError("Reference resolution does not match calibration.")
    cap = cv2.VideoCapture(str(video))
    output = None
    try:
        fps = cap.get(cv2.CAP_PROP_FPS)
        if not cap.isOpened() or not isfinite(fps) or fps <= 0:
            raise ValueError("Cannot open recording or determine frame rate.")
        output = writer(folder/"review.mp4", "mp4v", fps, PANEL_SIZE)
        settings = dict(cell=cell, width=width, margin=margin, extra_error=extra_error, change_only=change_only)
        setup.save(folder/"setup.json")
        (folder/"run.json").write_text(json.dumps(dict(
            video=video.name, fps=fps, setup_id=setup.setup_id, field_validated=False,
            simulated_drops=list(drops), ai_epoch=getattr(predictor, "epoch", None), **settings), indent=2), encoding="utf8")
        settings["predictor"] = predictor
        previous = None
        fields = ["slot", "time_s", "source_index", "source_ms", "processing_ms",
                  "status", "cause", "reason", "widest_confirmed_cm", "lower_cm",
                  "upper_cm", "required_cm", "route_shown"]
        with (folder/"frames.csv").open("w", newline="", encoding="utf8") as log, (
                folder/"transitions.csv").open("w", newline="", encoding="utf8") as events:
            all_rows, changes = [csv.DictWriter(f, fields) for f in (log, events)]
            all_rows.writeheader()
            changes.writeheader()
            for slot, index, stamp, frame, fault in frames(cap, fps, drops):
                start = perf_counter()
                seconds = round(slot/fps, 6)
                label = f"Replay    /    {seconds:.3f} s    /    Frame {slot}"
                decision, page = evaluate(frame, fault, ref, setup, label, **settings)
                output.write(cv2.cvtColor(np.asarray(page), cv2.COLOR_RGB2BGR))
                elapsed = round((perf_counter()-start)*1000, 3)
                row = {key: decision.get(key) for key in fields}
                row.update(slot=slot, time_s=seconds, source_index=index, source_ms=stamp,
                           processing_ms=elapsed, route_shown=bool(decision["route_xy_cm"]))
                all_rows.writerow(row)
                state = decision["status"], decision["cause"]
                if previous != state:
                    changes.writerow(row)
                    page.save(folder/f"{slot:06d}-{state[0]}.png")
                    print(label, *state)
                previous = state
                if fault == "decode_failure":
                    raise ValueError("Incomplete recording. Review the partial replay and frame log.")
    finally:
        cap.release()
        if output is not None:
            output.release()
    return folder/"review.mp4"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    source = parser.add_mutually_exclusive_group(required=True)
    source.add_argument("--demo", action="store_true")
    source.add_argument("--video", type=Path)
    parser.add_argument("--open", action="store_true", help="Open the finished review on Windows")
    parser.add_argument("--change-only", action="store_true", help="Veto only newly lost AI support")
    parser.add_argument("--model", type=Path)
    parser.add_argument("--empty", type=Path)
    parser.add_argument("--setup", type=Path)
    for key, default in [("width", 70), ("margin", 10), ("cell", 5), ("extra-error", 0)]:
        parser.add_argument("--"+key, type=float, default=default, help="Centimetres")
    args = parser.parse_args()
    if args.change_only and not args.model:
        parser.error("--change-only needs --model")
    if not args.demo and not (args.empty and args.setup):
        parser.error("Provide --video, --empty and --setup together.")
    folder = RESULTS/datetime.now().strftime("replay-%Y%m%d-%H%M%S-%f")
    folder.mkdir(parents=True)
    try:
        if args.demo:
            video, ref, setup = simulate(folder)
        else:
            video, ref, setup = args.video, np.asarray(read_image(args.empty)), Calibration.load(args.setup)
        predictor = None
        if args.model:
            from src.predictor import Predictor
            predictor = Predictor(args.model)
        path = replay(video, ref, setup, folder, cell=args.cell, width=args.width,
                      margin=args.margin, extra_error=args.extra_error, drops=(5,) if args.demo else (), predictor=predictor,
                      change_only=args.change_only)
        print(path)
        if args.open and os.name == "nt":
            os.startfile(path)
    except (ValueError, OSError, cv2.error) as exc:
        parser.error(f"{exc} Output folder {folder}")


if __name__ == "__main__":
    main()
