"""M14.3. Produce width estimates without opening the field width column for scoring."""
from pathlib import Path
import csv
import json

import numpy as np

from cache_depth import CACHE, check_manifest
from src.ground_plane import plane_width
from src.section import section
from width_audit import OUT

METHODS = ("raw", "guided", "plane")


def features(index, signature):
    with np.load(CACHE/f"{index}.npz") as item, np.load(OUT/"boundaries"/f"{index}.npz") as guide:
        if str(item["signature"]) != signature or str(guide["signature"]) != signature:
            raise ValueError("Mismatched model inputs")
        z, f = item["depth"], float(item["focal"])
        raw, guided = item["mask"], guide["mask"]
        values = [section(z, mask, f) for mask in (raw, guided)]
        return [v.width_m if v else None for v in values] + [plane_width(z, guided, f)]


if __name__ == "__main__":
    previous = json.loads((OUT/"boundary.json").read_text())
    source = json.loads(Path("docs/m13/seoul.json").read_text())
    if not check_manifest() == previous["members_sha256"] == source["members_sha256"]:
        raise ValueError("Image manifest changed")
    rows = [features(i, source["model_signature"]) for i in range(1, 515)]
    with (OUT/"features.csv").open("w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["index", *METHODS])
        for i, row in enumerate(rows, 1):
            writer.writerow([i, *row])
    available = {m: sum(v is not None for v in values) for m, values in zip(METHODS, zip(*rows))}
    (OUT/"available.json").write_text(json.dumps(available, indent=2)+"\n")
    print(available)
