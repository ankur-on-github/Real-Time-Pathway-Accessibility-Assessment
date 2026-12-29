"""Edit a measured example pathway and inspect clearance from top to bottom."""

import tkinter as tk
from tkinter import ttk

import numpy as np

from src.occupancy_grid import BLOCKED, FREE, UNKNOWN
from src.path_assessment import assess

SCALE = 10
ROWS, COLS = 32, 18
PIXELS = 17
LAYOUTS = ("At the edge", "In the centre", "Staggered", "Hidden ground", "Empty")
COLOURS = ("#e7f0ee", "#43546a", "#efbc75")


def layout(name):
    grid = np.zeros((ROWS, COLS), dtype=np.uint8)
    if name == "At the edge":
        grid[12:20, :6] = BLOCKED
    elif name == "In the centre":
        grid[12:20, 6:12] = BLOCKED
    elif name == "Staggered":
        grid[10:15, :8] = BLOCKED
        grid[16:21, 10:] = BLOCKED
    elif name == "Hidden ground":
        grid[12:20, :6] = BLOCKED
        grid[12:20, 6:12] = UNKNOWN
    elif name != "Empty":
        raise ValueError(name)
    return grid


class Demo:
    def __init__(self, root):
        root.title("Wheelchair clearance | Measured layouts")
        root.configure(bg="#f6f8fa")
        self.map = tk.Canvas(root, width=COLS*PIXELS, height=ROWS*PIXELS,
                             highlightthickness=0)
        self.map.grid(row=0, column=0, padx=18, pady=18)
        panel = tk.Frame(root, bg="#f6f8fa")
        panel.grid(row=0, column=1, sticky="nw", padx=(0, 20), pady=14)

        def line(text="", size=11, bold=False):
            widget = tk.Label(panel, text=text, bg="#f6f8fa", fg="#20344a",
                              justify="left", wraplength=320,
                              font=("Segoe UI", size, "bold" if bold else "normal"))
            widget.pack(anchor="w", pady=3)
            return widget

        line("Wheelchair clearance", 18, True)
        line("Simulated layout   /   Entrance at the top")
        self.preset = tk.StringVar(value=LAYOUTS[0])
        menu = ttk.Combobox(panel, textvariable=self.preset, state="readonly",
                            values=LAYOUTS, width=30)
        menu.pack(anchor="w", pady=5)
        menu.bind("<<ComboboxSelected>>", self.reset)
        fields = ttk.Frame(panel)
        fields.pack(anchor="w", pady=5)
        self.width = tk.StringVar(value="70")
        self.margin = tk.StringVar(value="10")
        for i, (name, value) in enumerate([("Chair width (cm)", self.width),
                                            ("Extra per side (cm)", self.margin)]):
            ttk.Label(fields, text=name).grid(row=i, column=0, sticky="w", padx=4)
            ttk.Entry(fields, textvariable=value, width=10).grid(row=i, column=1, pady=3)
            value.trace_add("write", self.draw)
        self.verdict = line("", 16, True)
        self.details = line()
        line("Draw on the grid   /   10 cm per square", 10, True)
        self.brush = tk.IntVar(value=BLOCKED)
        brushes = ttk.Frame(panel)
        brushes.pack(anchor="w")
        for label, value in (("Obstacle", BLOCKED), ("Hidden", UNKNOWN), ("Erase", FREE)):
            ttk.Radiobutton(brushes, variable=self.brush, value=value,
                            text=label).pack(side="left")
        ttk.Button(panel, text="Reset layout", command=self.reset).pack(anchor="w", pady=6)
        line("Dark cells are obstacles. Amber cells are hidden. The green line shows a route and the dot marks a tight point.", 10)
        line("This model uses a circular footprint on level ground. It cannot confirm a safe wheelchair journey.", 10)
        self.map.bind("<Button-1>", self.paint)
        self.map.bind("<B1-Motion>", self.paint)
        self.reset()

    def paint(self, event):
        r, c = event.y // PIXELS, event.x // PIXELS
        if 0 <= r < ROWS and 0 <= c < COLS and self.grid[r, c] != self.brush.get():
            self.grid[r, c] = self.brush.get()
            self.draw()

    def reset(self, event=None):
        self.grid = layout(self.preset.get())
        self.draw()

    def draw(self, *_):
        canvas = self.map
        canvas.delete("all")
        for (r, c), state in np.ndenumerate(self.grid):
            x, y = c*PIXELS, r*PIXELS
            canvas.create_rectangle(x, y, x+PIXELS, y+PIXELS,
                                    fill=COLOURS[state], outline="#ffffff")
        try:
            result = assess(self.grid, SCALE, float(self.width.get()), float(self.margin.get()))
        except ValueError:
            self.verdict.configure(text="Check dimensions", fg="#a44530")
            self.details.configure(text="Enter a positive width and a margin of zero or more.")
            return
        colour = {"passable": "#007c68", "blocked": "#ae3727", "uncertain": "#946008"}
        self.verdict.configure(text=result.status.upper(), fg=colour[result.status])
        self.details.configure(text=f"Required width   {result.required_cm:g} cm\n"
                                    f"Widest confirmed route   {result.widest_cm:.1f} cm\n"
                                    f"Minimum row total   {result.total_free_cm:g} cm")
        if result.route:
            canvas.create_line([(c*PIXELS, r*PIXELS) for r, c in result.route],
                               width=5, fill="#007c68")
            r, c = result.bottleneck
            x, y = c*PIXELS, min(ROWS*PIXELS-6, max(6, r*PIXELS))
            canvas.create_oval(x-6, y-6, x+6, y+6, fill="#142e44", outline="white")


if __name__ == "__main__":
    root = tk.Tk()
    Demo(root)
    root.mainloop()
