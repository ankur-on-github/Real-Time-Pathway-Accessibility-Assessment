"""Local launcher. All live actions use the mandatory authenticated viewer."""
from pathlib import Path
import queue
import subprocess
import sys
import threading
import tkinter as tk
from tkinter import messagebox

ROOT = Path(__file__).resolve().parent
NAVY = "#112c40"
INK = "#193245"
TEAL = "#006b60"
PAPER = "#f1f6f5"
WHITE = "#ffffff"
MODES = {
    "simulate": ("Moving obstacle", "Synthetic camera", "Start simulation",
                 "Watch the opening change as a box crosses the path."),
    "live": ("Camera check", "Webcam diagnostic", "Open diagnostic",
             "Check alignment and capture timing. Guidance stays hidden."),
    "verify": ("Audit history", "Signed records", "Verify history",
               "Check the simulation log against signed checkpoints on this laptop."),
}


def command(mode, benchmark=False):
    if mode not in MODES:
        raise ValueError("Unknown mode")
    args = [sys.executable, "-u", str(ROOT / "main.py"), mode]
    if mode == "verify":
        return args + ["--simulate"]
    if mode == "live":
        args.append("--private")
    if benchmark:
        args.append("--benchmark")
    return args


def label(parent, text, size=11, colour=INK, bold=False, **kw):
    return tk.Label(parent, text=text, font=("Segoe UI", size, "bold" if bold else "normal"),
                    bg=parent["bg"], fg=colour, anchor="w", justify="left", **kw)


def button(parent, title, action, bg=TEAL, fg=WHITE):
    return tk.Button(parent, text=title, command=action, bg=bg, fg=fg, relief="flat",
                     activebackground="#ccede8", activeforeground=NAVY, cursor="hand2",
                     font=("Segoe UI", 11, "bold"), padx=16, pady=9, bd=0)


def schematic(canvas):
    canvas.create_rectangle(0, 0, 215, 166, fill=NAVY, outline="")
    for i in range(4):
        canvas.create_line(44+i*41, 18, 44+i*41, 148, fill="#385366")
    for y in range(23, 150, 25):
        canvas.create_line(44, y, 167, y, fill="#385366")
    for x in (44, 167):
        canvas.create_line(x, 18, x, 148, fill="#a0b9c8", width=3)
    canvas.create_rectangle(45, 60, 87, 94, fill="#edb66d", outline="")
    canvas.create_line(102, 144, 104, 121, 131, 105, 131, 45, 110, 23, smooth=True,
                       width=4, fill="#66e2cf", arrow="last", arrowshape=(10, 11, 5))
    canvas.create_oval(96, 138, 108, 150, fill="#66e2cf", outline="")


class Desktop:
    def __init__(self, root):
        self.root = root
        root.title("Pathway | Accessibility research")
        root.configure(bg=PAPER)
        root.minsize(890, 540)
        self.busy = False
        self.messages = queue.Queue()
        self.measure = tk.BooleanVar(root)
        self.nav = {}
        sidebar = tk.Frame(root, bg=NAVY, padx=18, pady=24)
        sidebar.pack(side="left", fill="y")
        label(sidebar, "Pathway", 23, WHITE, True).pack(fill="x")
        label(sidebar, "VISION LAB", 9, "#80dbc9", True).pack(fill="x", pady=(0, 38))
        for mode, (title, *_) in MODES.items():
            item = button(sidebar, title, lambda key=mode: self.select(key), NAVY)
            item.configure(anchor="w")
            item.pack(fill="x", pady=3)
            self.nav[mode] = item
        label(sidebar, "Research prototype\nField checks pending", 10, "#b9d0df").pack(side="bottom")
        main = tk.Frame(root, bg=PAPER, padx=28, pady=23)
        main.pack(fill="both", expand=True)
        self.title = label(main, "", 22, INK, True)
        self.title.pack(fill="x")
        self.note = label(main, "", 11, wraplength=615)
        self.note.pack(fill="x", pady=(2, 16))
        hero = tk.Frame(main, bg=WHITE, padx=15, pady=15)
        hero.pack(fill="x")
        diagram = tk.Canvas(hero, width=215, height=166, highlightthickness=0, bg=NAVY)
        schematic(diagram)
        diagram.pack(side="left", padx=(0, 20))
        controls = tk.Frame(hero, bg=WHITE)
        controls.pack(side="left", fill="both", expand=True)
        label(controls, "Verification required", 13, TEAL, True).pack(fill="x")
        self.hint = label(controls, "", 10, wraplength=320)
        self.hint.pack(fill="x", pady=(3, 5))
        self.check = tk.Checkbutton(controls, text="Measure for 60 seconds", variable=self.measure,
                                    bg=WHITE, fg=INK, font=("Segoe UI", 10))
        self.check.pack(anchor="w")
        self.start = button(controls, "", self.launch)
        self.start.pack(anchor="w", pady=(9, 0))
        self.options = tk.Frame(main, bg=PAPER)
        self.options.pack(fill="x", pady=7)
        label(main, "Session activity", 12, INK, True).pack(fill="x")
        self.log = tk.Text(main, height=5, width=60, relief="flat", wrap="word", bg=WHITE,
                           fg=INK, padx=12, pady=8, font=("Consolas", 10), state="disabled")
        self.log.pack(fill="both", expand=True, pady=(6, 8))
        label(main, "For demonstration only. Do not use for navigation.", 10, "#794921").pack(fill="x")
        self.select("simulate")
        root.protocol("WM_DELETE_WINDOW", self.close)
        root.after(100, self.poll)

    def select(self, mode):
        if self.busy:
            return
        self.mode = mode
        for name, item in self.nav.items():
            item.configure(bg=TEAL if name == mode else NAVY)
        title, subtitle, action, note = MODES[mode]
        self.title.configure(text=subtitle)
        self.note.configure(text=note)
        self.start.configure(text=action)
        self.check.configure(state="disabled" if mode == "verify" else "normal")
        self.hint.configure(text="Verify simulation sessions on disk." if mode == "verify"
                            else "Press Q in the viewer to close and verify the audit log.")

    def write(self, text):
        self.log.configure(state="normal")
        self.log.insert("end", text.rstrip()+"\n")
        self.log.see("end")
        self.log.configure(state="disabled")

    def launch(self):
        if self.busy:
            return
        args = command(self.mode, self.measure.get())
        self.busy = True
        self.start.configure(state="disabled")
        self.write("Starting " + MODES[self.mode][1])
        threading.Thread(target=self.worker, args=(args,), daemon=True).start()

    def worker(self, args):
        try:
            with subprocess.Popen(args, cwd=ROOT, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                                  text=True, errors="replace") as proc:
                for line in proc.stdout:
                    self.messages.put(line)
                self.messages.put(proc.wait())
        except OSError as exc:
            self.messages.put(str(exc))
            self.messages.put(1)

    def poll(self):
        while True:
            try:
                item = self.messages.get_nowait()
            except queue.Empty:
                break
            if isinstance(item, int):
                self.busy = False
                self.start.configure(state="normal")
                self.write("Finished." if item == 0 else "Stopped. Check the message above.")
            else:
                self.write(item)
        self.root.after(100, self.poll)

    def close(self):
        if self.busy:
            messagebox.showinfo("Session active", "Close the running viewer with Q or wait for the check.")
        else:
            self.root.destroy()


if __name__ == "__main__":
    window = tk.Tk()
    Desktop(window)
    window.mainloop()
