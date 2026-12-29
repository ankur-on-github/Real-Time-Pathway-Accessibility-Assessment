"""Mark a reference rectangle and a gap on a local PNG or the demo scene."""

import tkinter as tk
from tkinter import filedialog, ttk
from math import dist

from src.ground_measurement import Point, ground_point

STEPS = ["far left", "far right", "near right", "near left",
         "left inner obstacle edge at ground level", "right inner edge at the same depth"]


def main() -> None:
    root = tk.Tk()
    root.title("Pathway | Ground measurement")
    controls = ttk.Frame(root, padding=10)
    controls.pack(fill="x")
    width, length = tk.StringVar(value="240"), tk.StringVar(value="300")
    for label, value in [("Ground width (cm)", width), ("Ground length (cm)", length)]:
        ttk.Label(controls, text=label).pack(side="left", padx=6)
        ttk.Entry(controls, textvariable=value, width=8).pack(side="left")
    canvas = tk.Canvas(root, width=840, height=480, bg="#132337", highlightthickness=0)
    canvas.pack()
    message = tk.StringVar()
    ttk.Label(root, textvariable=message, padding=10).pack()
    points: list[Point] = []
    photo = None

    def render(*_) -> None:
        canvas.delete("marks")
        for i, (x, y) in enumerate(points):
            canvas.create_oval(x-4, y-4, x+4, y+4, fill="#ffce4d", tags="marks")
            canvas.create_text(x+12, y-12, text=str(i+1), fill="white", tags="marks")
        if len(points) < 6:
            message.set(f"Click {len(points)+1}/6  •  {STEPS[len(points)]}")
            return
        try:
            size = float(width.get()), float(length.get())
            a, b = [ground_point(points[:4], size, p) for p in points[4:]]
        except ValueError as error:
            message.set(str(error))
            return
        canvas.create_line(*points[4], *points[5], fill="#ffce4d", width=3, tags="marks")
        message.set(f"Ground distance {dist(a,b):.1f} cm   |   Across {abs(a[0]-b[0]):.1f} cm"
                    f"   |   Depth difference {abs(a[1]-b[1]):.1f} cm   |   Single section only")

    def reset(keep=0) -> None:
        del points[keep:]
        render()

    def load() -> None:
        nonlocal photo
        path = filedialog.askopenfilename(filetypes=[("PNG image", "*.png")])
        if not path:
            return
        try:
            raw = tk.PhotoImage(file=path)
        except tk.TclError:
            message.set("Could not open that PNG.")
            return
        factor = max(1, (raw.width()+839)//840, (raw.height()+479)//480)
        photo = raw.subsample(factor, factor)
        canvas.delete("all")
        canvas.create_image(420, 240, image=photo)
        reset()
        width.set("")
        length.set("")

    def click(event) -> None:
        if len(points) < 6:
            points.append((event.x, event.y))
            render()

    for label, action in [("Open PNG", load), ("Undo", lambda: reset(-1)),
                          ("New gap", lambda: reset(4)), ("Reset", reset)]:
        ttk.Button(controls, text=label, command=action).pack(side="left", padx=4)
    canvas.bind("<Button-1>", click)
    for field in (width, length):
        field.trace_add("write", render)
    canvas.create_text(420, 24, text="DEMO   /   Mark the four corners, then the two cyan dots",
                       fill="white")
    canvas.create_polygon(240, 70, 600, 70, 780, 430, 60, 430,
                          fill="#30495b", outline="white", width=2)
    for x, left in [(300, 210), (540, 540)]:
        canvas.create_rectangle(left, 140, left+90, 190, fill="#ba6046")
        canvas.create_oval(x-5, 185, x+5, 195, fill="#50f3dd")
    render()
    root.mainloop()


if __name__ == "__main__":
    main()
