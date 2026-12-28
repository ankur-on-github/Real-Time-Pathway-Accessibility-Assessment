"""Run M12.5. Add --ai for the separate M11 transfer experiment."""
import argparse
import csv
import hashlib
import json
import platform
from pathlib import Path
from time import perf_counter_ns

import cv2
import numpy as np

from src.experiment import cases, local, summed, connected, supported


def run(folder, ai=False):
    methods = dict(local=local, summed=summed, connected=connected)
    meta = dict(cpu=platform.processor(), os=platform.system(), python=platform.python_version(),
                numpy=np.__version__, opencv=cv2.__version__, grid="60x36", scale_cm=5)
    if platform.system() == "Windows":
        import winreg
        with winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE,
                            r"HARDWARE\DESCRIPTION\System\CentralProcessor\0") as key:
            meta["cpu"] = winreg.QueryValueEx(key, "ProcessorNameString")[0].strip()
    if ai:
        import torch
        from src.predictor import Predictor
        checkpoint = Path("datasets/model/best.pt")
        model = Predictor(checkpoint)
        meta.update(torch=str(torch.__version__), epoch=model.epoch,
                    device=torch.cuda.get_device_name() if model.device == "cuda" else "cpu",
                    checkpoint_sha256=hashlib.sha256(checkpoint.read_bytes()).hexdigest())
        methods["ai"] = lambda grid, width: connected(supported(grid, model), width)
    warm = np.zeros((60, 36), dtype=np.uint8)
    for method in methods.values():
        method(warm, 70)
    rows = []
    names = list(methods)
    for i, (row, grid) in enumerate(cases()):
        shift = i % len(names)
        grid.setflags(write=False)
        for name in names[shift:]+names[:shift]:
            start = perf_counter_ns()
            try:
                row[name] = methods[name](grid, row["width_cm"])
                row[name+"_error"] = ""
            except Exception as exc:
                row[name] = "unassessable"
                row[name+"_error"] = f"{type(exc).__name__}: {exc}"
            row[name+"_ms"] = round((perf_counter_ns()-start)/1e6, 6)
        rows.append(row)
    folder.mkdir(exist_ok=True, parents=True)
    with (folder/"cases.csv").open("w", encoding="utf8", newline="") as f:
        writer = csv.DictWriter(f, rows[0], lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    (folder/"environment.json").write_text(json.dumps(meta, indent=2)+"\n", encoding="utf8")
    print(len(rows), "cases", meta)
    if any(row[n] == "unassessable" for row in rows for n in names):
        raise RuntimeError("Review retained failures in cases.csv")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--ai", action="store_true")
    parser.add_argument("--out", type=Path, default=Path("results/M12/run"))
    args = parser.parse_args()
    run(args.out, args.ai)
