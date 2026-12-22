"""M5.2. Compare six independent tape measurements with a calibrated view."""

import csv
from datetime import datetime
from math import dist, isfinite
from pathlib import Path
import tkinter as tk
from tkinter import filedialog, simpledialog, ttk

from PIL import Image, ImageDraw, ImageOps, ImageTk

from src.calibration import Calibration

ZONES = ("Near", "Middle", "Far")
TARGET = 5.0


def check_span(setup, rows, a, b, actual):
    """Coordinates are pixels on the full-resolution overhead image."""
    if len(rows) >= 6 or not isfinite(actual) or actual <= 0 or a == b:
        raise ValueError("Use two distinct points and a positive tape length.")
    w, h = setup.output_size
    zone = len(rows) // 2
    for x, y in (a, b):
        if not (0 < x < w-1 and 0 < y < h-1 and int(3*y/h) == zone):
            raise ValueError(f"Mark both endpoints inside the {ZONES[zone].lower()} third.")
    if any({a, b} == {(r["x1"], r["y1"]), (r["x2"], r["y2"])} for r in rows):
        raise ValueError("Choose another measured segment.")
    predicted = dist(a, b) * setup.cm_per_px
    error = abs(predicted - actual)
    return dict(span=f"{ZONES[zone]} {len(rows)%2+1}", x1=a[0], y1=a[1],
                x2=b[0], y2=b[1], tape_cm=actual, estimated_cm=predicted,
                error_cm=error, within_target=error <= TARGET)


def save_results(path, setup, rows, image):
    if len(rows) != 6:
        raise ValueError("Complete all six spans first.")
    output = path / datetime.now().strftime("check-%Y%m%d-%H%M%S-%f")
    output.mkdir()
    with (output / "spans.csv").open("w", newline="", encoding="utf8") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    setup.save(output / "setup.json")
    image.save(output / "measurements.png")
    errors = [row["error_cm"] for row in rows]
    status = "Within pilot target" if max(errors) <= TARGET else "Recheck setup"
    summary = f"{status} | Mean absolute error {sum(errors)/6:.2f} cm | Max {max(errors):.2f} cm"
    (output / "summary.txt").write_text(summary, encoding="utf8")
    return summary, output


def main():
    root = tk.Tk()
    root.withdraw()
    selected = filedialog.askopenfilename(title="Select the marked photo's calibration setup",
                                          filetypes=[("Setup", "setup.json")])
    if not selected:
        root.destroy()
        return
    folder = Path(selected).parent
    try:
        setup = Calibration.load(selected)
        with Image.open(folder / "overhead.png") as source:
            image = source.convert("RGB")
        if image.size != setup.output_size or min(image.size) < 6:
            raise ValueError("Regenerate the overhead image at a suitable scale.")
    except (OSError, ValueError) as exc:
        from tkinter import messagebox
        messagebox.showerror("Cannot load calibration", str(exc))
        root.destroy()
        return
    root.title("M5.2 | " + setup.setup_id)
    rows, points = [], []
    base = ImageOps.contain(image, (920, 515))
    w, h = base.size
    canvas = tk.Canvas(root, width=w, height=h, highlightthickness=0)
    canvas.pack()
    msg = tk.StringVar()
    ttk.Label(root, textvariable=msg, wraplength=600, padding=8).pack()
    controls = ttk.Frame(root)
    controls.pack(pady=6)

    def display(x, y):
        return x*(w-1)/(image.width-1), y*(h-1)/(image.height-1)

    def render():
        view = base.copy()
        draw = ImageDraw.Draw(view)
        for i in (1, 2):
            y = display(0, i*image.height/3)[1]
            draw.line((0,y,w-1,y), "#ffbe55", 2)
        for i, row in enumerate(rows, 1):
            a = display(row["x1"], row["y1"])
            b = display(row["x2"], row["y2"])
            draw.line([a, b], "#0ad9bd" if row["within_target"] else "#ff5252", 4)
            draw.text(a, str(i), fill="white", stroke_width=2, stroke_fill="black")
        if points:
            x, y = display(*points[0])
            draw.ellipse((x-4,y-4,x+4,y+4), fill="yellow")
        canvas.photo = ImageTk.PhotoImage(view)
        canvas.delete("all")
        canvas.create_image(0, 0, image=canvas.photo, anchor="nw")
        prompt = "Review and save." if len(rows)==6 else (
            f"{ZONES[len(rows)//2]} third, span {len(rows)%2+1}. Click endpoint {len(points)+1}.")
        msg.set(prompt)
        save.configure(state="normal" if len(rows)==6 else "disabled")
        return view

    def click(event):
        if len(rows) == 6:
            return
        points.append((round(event.x*(image.width-1)/(w-1)),
                       round(event.y*(image.height-1)/(h-1))))
        if len(points)==1:
            render()
            return
        a, b = points
        points.clear()
        actual = simpledialog.askfloat("Tape reading", "Measured length in cm", parent=root)
        if actual is None:
            render()
            return
        try:
            rows.append(check_span(setup, rows, a, b, actual))
        except ValueError as exc:
            render()
            msg.set(str(exc))
            return
        render()

    def undo():
        if points:
            points.clear()
        elif rows:
            rows.pop()
        render()

    def finish():
        summary, output = save_results(folder, setup, rows, render())
        msg.set(summary + " | Saved in " + output.name)

    ttk.Button(controls, text="Undo", command=undo).pack(side="left")
    save = ttk.Button(controls, text="Save report", command=finish)
    save.pack(side="left")
    canvas.bind("<Button-1>", click)
    render()
    root.deiconify()
    root.mainloop()


if __name__ == "__main__":
    main()
