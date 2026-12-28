"""Count metadata without retaining locations, identifiers or frame-level EXIF."""
from collections import Counter
import csv
import json
from pathlib import Path
from zipfile import ZipFile

from PIL import Image

DATA = Path("datasets")
OUT = Path("results/m15")
TAGS = {"orientation": 274, "focal_mm": 37386, "equivalent_35mm": 41989,
        "camera_model": 272, "focal_plane_x_resolution": 41486}


def count(image, stats):
    exif = image.getexif()
    detail = exif.get_ifd(34665) if 34665 in exif else {}
    stats["images"] += 1
    for name, tag in TAGS.items():
        stats[name] += int(bool(detail.get(tag, exif.get(tag))))


def audit():
    mobile, seoul = Counter(), Counter()
    with (DATA/"mobile/metadata.csv").open(encoding="utf-8-sig") as f:
        for row in csv.DictReader(f):
            with Image.open(DATA/"mobile/images"/row["image"]) as image:
                count(image, mobile)
    folder = DATA/"seoul"
    with (folder/"pairs.csv").open(encoding="utf8") as f:
        pairs = list(csv.DictReader(f))
    for name in sorted({r["archive"] for r in pairs}):
        with ZipFile(folder/name) as archive:
            for r in pairs:
                if r["archive"] == name:
                    with archive.open(r["member"]) as member, Image.open(member) as image:
                        count(image, seoul)
    if (mobile["images"], seoul["images"]) != (994, 514):
        raise ValueError("Incomplete image inventory")
    return dict(mobile=mobile, seoul=seoul)


if __name__ == "__main__":
    report = audit()
    OUT.mkdir(exist_ok=True, parents=True)
    (OUT/"metadata.json").write_text(json.dumps(report, indent=2)+"\n")
    print(report)
