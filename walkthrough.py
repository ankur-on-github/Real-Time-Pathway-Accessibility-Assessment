"""Produce a synthetic, camera-free presentation of the development checks."""
import argparse
from datetime import datetime

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont

from compare import compare, examples
from map_ground import RESULTS, analyse_frame, fixture, move_box, assess_map
from replay import writer
from src.visualization import COLOURS, INK, PANEL_SIZE, draw_assessment


def title_page(title, subtitle, rows):
    page = Image.new("RGB", PANEL_SIZE, INK)
    draw = ImageDraw.Draw(page)
    def label(x, y, text, size, colour="white"):
        draw.text((x,y), text, font=ImageFont.load_default(size=size), fill=colour)
    label(56, 50, "PATHWAY ACCESSIBILITY     /     SYNTHETIC WALKTHROUGH", 19, "#8fe4d1")
    label(56, 122, title, 44)
    label(56, 190, subtitle, 24, "#c7d8e0")
    for i, row in enumerate(rows):
        label(56, 300+62*i, row, 25)
    label(56, 544, "Research prototype    /    Physical accuracy unverified", 18, "#ffcf75")
    return page


def staggered(settings):
    page = Image.new("RGB", PANEL_SIZE, "#f4f7f9")
    draw = ImageDraw.Draw(page)
    def label(x,y,value,size=20):
        draw.text((x,y), value, font=ImageFont.load_default(size=size), fill=INK)
    label(40,20,"Staggered boxes    /    Can the route change sides?",32)
    for name, group, grid, *_ in examples():
        if group != "staggered":
            continue
        x = 35 if name == "Stagger 40" else 580
        decision = assess_map(grid, 5, **settings)
        score = compare(grid, **settings)
        base = Image.fromarray(np.asarray(COLOURS, np.uint8)[grid]).resize((270,450), Image.Resampling.NEAREST)
        overlay = draw_assessment(base, decision, np.diag([269/180,449/300,1]), [(0,60),(180,60)])
        page.paste(overlay, (x,82))
        label(x+290,108,name+" cm")
        for i, method in enumerate(("summed","connected")):
            label(x+290,195+i*115,method.title())
            label(x+290,225+i*115,f"{score[method+'_cm']:.1f} cm   /   {score[method]}",17)
    label(35,555,"Manual test grids    /    Entrance at top    /    Green shows the connected route",18)
    return page


def produce(folder, width=70, margin=10):
    settings = dict(width=width, margin=margin)
    edge, ref, setup, _ = fixture("Edge box")
    folder.mkdir(parents=True)
    video = folder/"walkthrough.mp4"
    out = writer(video, "mp4v", 4, PANEL_SIZE)

    def hold(page, frames):
        frame = cv2.cvtColor(np.asarray(page), cv2.COLOR_RGB2BGR)
        for _ in range(frames):
            out.write(frame)

    try:
        hold(title_page("Can a wheelchair get through?", "One continuous route must connect both ends.", [
            f"Chair width   {width:g} cm     +     two side margins of {margin:g} cm",
            f"Required clearance   {width+2*margin:g} cm",
            "Follow the green line and the gold bottleneck marker."]), 16)
        for shift, count in [(None,10), (0,14), *((i,1) for i in range(10,90,10)), (90,16)]:
            frame = ref.copy()
            if shift is not None:
                frame = move_box(edge, ref, shift)
            result = analyse_frame(frame, ref, setup, "Box crossing the path", 5, **settings)
            hold(result.preview, count)
        score = compare(result.grid, **settings)
        hold(title_page("Two openings, one decision", "The box separates the left and right sides.", [
            f"Summed row minimum    {score['summed_cm']:g} cm    /    {score['summed']}",
            f"Connected width    {score['connected_cm']:g} cm    /    {score['connected']}",
            "The chair cannot use two disconnected gaps at once."]), 18)
        hold(staggered(settings), 22)
        hidden, _, _, mask = fixture("Hidden patch")
        hold(analyse_frame(hidden, ref, setup, "Occluded floor", 5, mask, **settings).preview, 14)
        hold(title_page("Timing and limits", "60-second development runs on the CPU with default settings", [
            "Synthetic stream    6.12 assessments/s    /    278 ms p95 delay",
            "Webcam    1.03 then 0 assessments/s after alignment loss",
            "A steady camera and physical measurements are still needed."]), 22)
    finally:
        out.release()
    return video


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--width", type=float, default=70)
    parser.add_argument("--margin", type=float, default=10)
    args = parser.parse_args()
    print(produce(RESULTS/datetime.now().strftime("walkthrough-%Y%m%d-%H%M%S-%f"),
                  args.width, args.margin))
