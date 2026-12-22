"""Visualise learned image evidence without asserting metric clearance."""
import argparse
import csv
import zipfile
from datetime import datetime
import json
import os
from pathlib import Path
from time import perf_counter

import cv2
import numpy as np

from calibrate import RESULTS, read_image
from prepare import DATA
from replay import writer


def overlay(rgb, scores):
    floor, box = scores >= .5
    image = rgb.copy()
    for region, colour in ((floor & ~box, (25,190,165)), (box, (248,150,45))):
        image[region] = image[region]*.45+np.array(colour)*.55
    scale = max(.35, rgb.shape[1]/1150)
    for i, text in enumerate(("Teal: visible floor    Orange: obstacle region",
                              "Image evidence only    /    No metric clearance")):
        y = round((32+i*35)*scale)
        cv2.rectangle(image, (0,y-round(30*scale)), (rgb.shape[1], y+round(6*scale)),
                      (18,43,60), -1)
        cv2.putText(image, text, (round(14*scale), y), cv2.FONT_HERSHEY_SIMPLEX,
                    scale, (255,255,255), max(1,round(scale)), cv2.LINE_AA)
    return image


def seoul_frame(index, root=DATA/"seoul"):
    """Read one verified archive member. The measured width never enters inference."""
    from PIL import Image, ImageOps
    with (root/"pairs.csv").open(encoding="utf8") as f:
        rows = list(csv.DictReader(f))
    if not 1 <= index <= len(rows):
        raise ValueError(f"Select a Seoul row from 1 to {len(rows)}")
    item = rows[index-1]
    with zipfile.ZipFile(root/Path(item["archive"]).name) as z:
        with z.open(item["member"]) as stream, Image.open(stream) as source:
            rgb = ImageOps.exif_transpose(source).convert("RGB")
            rgb.thumbnail((1280,1280), Image.Resampling.LANCZOS)
            return np.asarray(rgb)


def process(predictor, folder, image=None, video=None, seoul=None):
    folder.mkdir(parents=True)
    times = []

    def infer(rgb):
        t = perf_counter()
        scores = predictor(rgb)
        times.append((perf_counter()-t)*1000)
        return scores, cv2.cvtColor(overlay(rgb, scores), cv2.COLOR_RGB2BGR)

    if image or seoul is not None:
        rgb = seoul_frame(seoul) if seoul is not None else np.asarray(read_image(image))
        scores, panel = infer(rgb)
        for label, values in zip(("floor", "box-region"), scores):
            if not cv2.imwrite(str(folder/(label+".png")), np.uint8(values*255)):
                raise OSError("Could not save scores")
        if not cv2.imwrite(str(folder/"overlay.png"), panel):
            raise OSError("Could not save preview")
    else:
        cap = cv2.VideoCapture(str(video))
        output = None
        try:
            fps = cap.get(cv2.CAP_PROP_FPS)
            if not np.isfinite(fps) or fps <= 0:
                raise ValueError("No video frame rate")
            while True:
                ok, frame = cap.read()
                if not ok:
                    break
                if output is None:
                    size = frame.shape[1]//2*2, frame.shape[0]//2*2
                    output = writer(folder/"overlay.mp4", "mp4v", fps, size)
                _, panel = infer(cv2.cvtColor(frame, cv2.COLOR_BGR2RGB))
                output.write(panel[:size[1], :size[0]])
            if not times or len(times) < int(cap.get(cv2.CAP_PROP_FRAME_COUNT)):
                raise ValueError("Incomplete or empty recording")
        finally:
            cap.release()
            if output is not None:
                output.release()
    summary = dict(frames=len(times), device=predictor.device, epoch=predictor.epoch,
                   metric_clearance=None, first_ms=round(times[0],2),
                   median_after_first_ms=round(float(np.median(times[1:])),2) if len(times)>1 else None)
    (folder/"inference.json").write_text(json.dumps(summary, indent=2))
    return summary


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--pick", action="store_true", help="Choose a local image or video")
    group.add_argument("--seoul", type=int, help="Verified local Seoul row, starting at 1")
    group.add_argument("--image", type=Path)
    group.add_argument("--video", type=Path)
    parser.add_argument("--model", type=Path, default=DATA/"model"/"best.pt")
    args = parser.parse_args()
    if not args.model.is_file():
        parser.error("Checkpoint missing. See docs/datasets.md to train or supply --model.")
    if args.pick:
        import tkinter as tk
        from tkinter import filedialog
        root = tk.Tk()
        root.withdraw()
        selected = filedialog.askopenfilename(title="Select a photo or recording",
                     filetypes=[("Photos and videos", "*.jpg *.jpeg *.png *.webp *.bmp *.mp4 *.mov *.avi *.mkv")])
        root.destroy()
        if not selected:
            raise SystemExit(0)
        path = Path(selected)
        if path.suffix.lower() in {".mp4", ".mov", ".avi", ".mkv"}:
            args.video = path
        else:
            args.image = path
    from src.predictor import Predictor
    model = Predictor(args.model)
    output = RESULTS/datetime.now().strftime("segment-%Y%m%d-%H%M%S-%f")
    print(process(model, output, args.image, args.video, args.seoul), output)
    if args.pick and os.name == "nt":
        os.startfile(output/("overlay.png" if args.image else "overlay.mp4"))
