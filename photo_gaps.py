"""Local photo picker and CLI for the WalkSafe depth baseline."""

import argparse
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime
import json
from pathlib import Path
from time import perf_counter
import tkinter as tk
from tkinter import filedialog, ttk

from PIL import ImageDraw, ImageTk

from src.photo_analysis import analyse

RESULTS = Path(__file__).resolve().parent / "results"


def process(path: Path):
    started = perf_counter()
    photo, heat, report = analyse(path)
    import torch
    from src.walksafe.models import load
    device = load()[2]
    report["device"] = torch.cuda.get_device_name() if device == "cuda" else "CPU"
    output = RESULTS / datetime.now().strftime("photo-%Y%m%d-%H%M%S-%f")
    output.mkdir(parents=True)
    w, h = photo.size
    labels = []
    for number, gap in enumerate(report["gaps"], 1):
        colour = "#ffbe55" if gap["uncertain"] else "#4af0dc"
        left, right = gap["x1"], gap["x2"] - 1
        y = gap["y"]
        top = y - h // 20
        width = max(2, w // 350)
        amount = f"{gap['width_cm']:.0f} cm"
        labels.append(f"{number}. ~{amount}" + (" (uncertain)" if gap["uncertain"] else ""))
        for view in (photo, heat):
            draw = ImageDraw.Draw(view)
            for x in (left, right):
                draw.line((x, top, x, y + h // 20), colour, width)
            draw.line((left, y, right, y), colour, width)
            x = (left + right) // 2
            size = max(12, min(w // 32, (right - left) // 5))
            caption = f"{number}  ~{amount}" if (right - left) > size * 6 else str(number)
            draw.text((x, y-5), caption, anchor="mb", fill=colour,
                      font_size=size, stroke_width=2, stroke_fill="#0a1824")
    photo.save(output / "openings.png")
    heat.save(output / "depth.png")
    report["processing_seconds"] = round(perf_counter() - started, 3)
    (output / "report.json").write_text(json.dumps(report, indent=2), encoding="utf8")
    summary = "     ".join(labels) or report["note"]
    timing = f"{report['device']} · {report['processing_seconds']:.2f} s"
    return (photo, heat), summary + "\n" + timing, output


def window():
    root = tk.Tk()
    root.title("Pathway | Photo measurements")
    root.geometry("960x720")
    root.minsize(640, 480)
    root.configure(bg="#101e2a")
    toolbar = ttk.Frame(root, padding=12)
    toolbar.pack(fill="x")
    status = tk.StringVar(value="Choose a photo with two visible obstacles facing the camera.")
    folder = tk.StringVar(value="Processed locally. Use a clear, level view of the ground.")
    toggle = tk.BooleanVar()
    views = []
    worker = ThreadPoolExecutor(max_workers=1)
    canvas = tk.Label(root, bg="#101e2a", fg="#c2ced9", font=("Segoe UI", 13),
                      text="JPEG   /   PNG   /   WebP")
    tk.Label(root, textvariable=folder, bg="#101e2a", fg="#b8c6d4",
             font=("Segoe UI", 10), pady=7).pack(side="bottom")
    tk.Label(root, text="Estimated widths only. Check the marked edges. No route or safety assessment.",
             bg="#101e2a", fg="#ffce80", pady=4).pack(side="bottom")
    tk.Label(root, textvariable=status, wraplength=620, bg="#101e2a",
             fg="white", font=("Segoe UI", 13, "bold"), pady=8).pack(side="bottom")
    canvas.pack(fill="both", expand=True)

    def display(event=None):
        if views:
            image = views[int(toggle.get())].copy()
            image.thumbnail((max(canvas.winfo_width(), 1), max(canvas.winfo_height(), 1)))
            canvas.image = ImageTk.PhotoImage(image)
            canvas.configure(image=canvas.image, text="")

    def finish(job):
        if not job.done():
            root.after(150, finish, job)
            return
        try:
            pair, summary, location = job.result()
            views.extend(pair)
            status.set(summary)
            folder.set("Saved in results / " + location.name)
            display()
        except Exception as error:
            canvas.configure(text="Could not analyse this photo")
            status.set(str(error)[:250] or type(error).__name__)
            folder.set("Check the image and the depth environment, then retry.")
        finally:
            choose.configure(state="normal")

    def pick():
        path = filedialog.askopenfilename(filetypes=[
            ("Photos", "*.jpg *.jpeg *.png *.webp"), ("All files", "*.*")])
        if path:
            choose.configure(state="disabled")
            views.clear()
            toggle.set(False)
            canvas.configure(image="", text="Estimating depth and looking for openings…")
            status.set(Path(path).name)
            folder.set("The first photo includes model startup. Keep the window open for faster repeats.")
            finish(worker.submit(process, Path(path)))

    choose = ttk.Button(toolbar, text="Choose photo", command=pick)
    choose.pack(side="left")
    ttk.Checkbutton(toolbar, text="Show depth map", variable=toggle,
                    command=display).pack(side="right")
    canvas.bind("<Configure>", display)
    root.mainloop()
    worker.shutdown(wait=False)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("photos", nargs="*", type=Path)
    args = parser.parse_args()
    if not args.photos:
        window()
    for path in args.photos:
        _, summary, output = process(path)
        print(path.name, summary, output, flush=True)
