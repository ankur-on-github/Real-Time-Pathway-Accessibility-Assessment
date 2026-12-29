"""Calibrate a fixed view, or run the independent synthetic ground example."""

import argparse
from datetime import datetime
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageOps

from src.calibration import Calibration
from src.perspective_transform import overhead

RESULTS = Path(__file__).resolve().parent / "results"
ORDER = ("far left", "far right", "near right", "near left")
CHECKS = [(30, 40), (155, 85), (75, 155), (140, 240), (55, 270)]


def fixture():
    """Render a 200 x 300 cm plane by ray coordinates, without the fitted matrix."""
    v, u = np.indices((500, 640))
    y = (440-v) / (2.4 - (440-v)/300)
    x = 100 + (u-320)*(1+y/300)/2
    inside = (x >= 0) & (x <= 200) & (y >= 0) & (y <= 300)
    rgb = np.full((500, 640, 3), (26, 46, 61), dtype=np.uint8)
    rgb[inside] = (215, 230, 225)
    lines = (abs((x+25)%50-25) < 1.3) | (abs((y+25)%50-25) < 1.3)
    rgb[inside & lines] = (126, 161, 159)
    for a, b in CHECKS:
        rgb[(x-a)**2 + (y-b)**2 <= 25] = (207, 66, 35)
    setup = Calibration("synthetic-01", (640, 500),
                        ((220, 80), (420, 80), (520, 440), (120, 440)), 200, 300)
    return Image.fromarray(rgb), setup


def comparison(image, result, setup):
    """Keep presentation labels separate from the scaled image."""
    paper = Image.new("RGB", (1140, 774), "#f3f6f6")
    draw = ImageDraw.Draw(paper)
    ink = "#173246"

    def label(x, y, text, size=19, fill=ink, anchor="mm"):
        draw.text((x, y), text, font=ImageFont.load_default(size=size),
                  fill=fill, anchor=anchor)

    label(32, 32, "PATHWAY    /    CAMERA CALIBRATION", 16, "#167365", "lm")
    label(32, 76, "From camera view to measured ground", 34, ink, "lm")
    label(32, 117, f"{setup.setup_id[:36]}    |    {setup.width_cm:g} x {setup.length_cm:g} cm"
          f"    |    {setup.cm_per_px:g} cm per pixel", 18, ink, "lm")
    for left, width, title, photo in [(32, 664, "01   Camera view", image),
                                       (716, 392, "02   Overhead view", result)]:
        draw.rounded_rectangle((left, 156, left+width, 732), 12, fill=ink)
        label(left+20, 187, title, 21, "white", "lm")
        thumb = ImageOps.contain(photo, (width-52, 408))
        x, y = left+(width-thumb.width)//2, 458-thumb.height//2
        paper.paste(thumb, (x, y))
        first, last = ("EXIT", "ENTRANCE") if left == 32 else ("ENTRANCE / ROW 0", "EXIT")
        label(left+width//2, 230, first, 15, "#81e7ce")
        label(left+width//2, 691, last, 15, "#81e7ce")
        label(left+36, 691, "L", 16, "white")
        label(left+width-36, 691, "R", 16, "white")
        if left == 32:
            pts = [(x+a*thumb.width/photo.width, y+b*thumb.height/photo.height)
                   for a, b in setup.corners]
            draw.line(pts+pts[:1], "#00a484", 3)
            for i, (a, b) in enumerate(pts, 1):
                draw.ellipse((a-12, b-12, a+12, b+12), fill="#006251")
                label(a, b, str(i), 16, "white")
    label(32, 753, "L = left     R = right     |     Only points on the ground plane are to scale.",
          16, ink, "lm")
    return paper


def export(image, setup):
    view = Image.fromarray(overhead(np.asarray(image), setup))
    folder = RESULTS / datetime.now().strftime("calibration-%Y%m%d-%H%M%S-%f")
    folder.mkdir(parents=True)
    setup.save(folder / "setup.json")
    view.save(folder / "overhead.png")
    comparison(image, view, setup).save(folder / "comparison.png")
    return folder


def read_image(path):
    with Image.open(path) as source:
        return ImageOps.exif_transpose(source).convert("RGB")


def window():
    import tkinter as tk
    from tkinter import filedialog, ttk
    from PIL import ImageTk

    root = tk.Tk()
    root.title("Pathway | Ground calibration")
    controls = ttk.Frame(root, padding=8)
    controls.pack(fill="x")
    fields = []
    for name, default in [("Setup ID", ""), ("Width cm", ""), ("Length cm", ""),
                          ("cm / pixel", "1")]:
        ttk.Label(controls, text=name).pack(side="left", padx=4)
        field = ttk.Entry(controls, width=13)
        field.pack(side="left")
        field.insert(0, default)
        fields.append(field)
    canvas = tk.Canvas(root, width=900, height=490, bg="#173246", highlightthickness=0)
    canvas.pack()
    message = tk.StringVar(value="Open a fixed camera photo or run the example.")
    ttk.Label(root, textvariable=message, wraplength=870, padding=8).pack()
    buttons = ttk.Frame(root, padding=6)
    buttons.pack()
    image = None
    points = []

    def render():
        if image is None:
            return
        canvas.delete("all")
        thumb = ImageOps.contain(image, (900, 490))
        canvas.photo = ImageTk.PhotoImage(thumb)
        canvas.create_image(450, 245, image=canvas.photo)
        for i, (a, b) in enumerate(points, 1):
            x = 450-thumb.width//2 + a*(thumb.width-1)/(image.width-1)
            y = 245-thumb.height//2 + b*(thumb.height-1)/(image.height-1)
            canvas.create_oval(x-9,y-9,x+9,y+9,fill="#ffca55")
            canvas.create_text(x,y,text=str(i))
        message.set("Mark " + ORDER[len(points)] if len(points)<4 else
                    "Check dimensions and setup ID, then generate the overhead view.")

    def click(event):
        if image is None or len(points) == 4:
            return
        w, h = canvas.photo.width(), canvas.photo.height()
        x, y = event.x-450+w//2, event.y-245+h//2
        if 0 <= x < w and 0 <= y < h:
            points.append((x*(image.width-1)/(w-1), y*(image.height-1)/(h-1)))
            render()

    def action(mode):
        nonlocal image
        try:
            if mode == "Open photo":
                path = filedialog.askopenfilename(filetypes=[("Photographs","*.jpg *.jpeg *.png *.webp")])
                if path:
                    candidate = read_image(path)
                    if min(candidate.size) < 2 or max(candidate.size) > 100*min(candidate.size):
                        raise ValueError('Choose a usable camera image.')
                    image = candidate
                    points.clear()
                    render()
                return
            if mode == "Example":
                source, setup = fixture()
            elif image is None:
                message.set("Open a photo first.")
                return
            elif mode == "Undo":
                if points:
                    points.pop()
                render()
                return
            elif mode == "Use saved setup":
                path = filedialog.askopenfilename(filetypes=[("Calibration", "*.json")])
                if not path:
                    return
                source, setup = image, Calibration.load(path)
            else:
                source = image
                setup = Calibration(fields[0].get(), image.size, points,
                                    *(float(e.get()) for e in fields[1:]))
            folder = export(source, setup)
            preview = tk.Toplevel(root)
            preview.title(str(folder))
            with Image.open(folder/"comparison.png") as picture:
                preview.photo = ImageTk.PhotoImage(ImageOps.contain(picture, (900, 610)))
            ttk.Label(preview, image=preview.photo).pack()
            message.set("Saved in results / " + folder.name)
        except (OSError, ValueError, OverflowError) as exc:
            message.set(str(exc))

    canvas.bind("<Button-1>", click)
    for name in ("Open photo", "Undo", "Generate", "Use saved setup", "Example"):
        ttk.Button(buttons, text=name, command=lambda n=name: action(n)).pack(side="left", padx=4)
    root.mainloop()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--demo", action="store_true")
    group.add_argument("--photo", type=Path)
    parser.add_argument("--setup", type=Path)
    args = parser.parse_args()
    if bool(args.photo) != bool(args.setup):
        parser.error("Supply --photo and --setup together.")
    if args.demo:
        print(export(*fixture()))
    elif args.photo:
        print(export(read_image(args.photo), Calibration.load(args.setup)))
    else:
        window()
