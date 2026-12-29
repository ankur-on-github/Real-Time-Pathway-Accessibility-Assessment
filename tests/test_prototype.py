"""Check shipped documentation, paired measurements and offline demo."""
import csv
from pathlib import Path
import re
import tempfile
import unittest
from xml.etree import ElementTree

import cv2
from PIL import Image

from compare import run
from walkthrough import produce


ROOT = Path(__file__).resolve().parents[1]


class PrototypeTests(unittest.TestCase):
    def test_local_references(self):
        for doc in [ROOT/"README.md", *(ROOT/"docs").rglob("*.md")]:
            for url in re.findall(r"\]\(([^)]+)\)", doc.read_text(encoding="utf8")):
                if "://" in url:
                    continue
                name, _, fragment = url.partition("#")
                target = doc.parent/name if name else doc
                self.assertTrue(target.is_file(), (doc.name, url))
                if fragment:
                    headings = re.findall(r"^#+ (.+)$", target.read_text(encoding="utf8"), re.M)
                    anchors = [re.sub(r"[^\w -]", "", h.lower()).replace(" ", "-") for h in headings]
                    self.assertIn(fragment, anchors, url)

    def test_reproduce_observations(self):
        published = ROOT/"docs"/"development"
        with tempfile.TemporaryDirectory() as temp:
            out = Path(temp)/"check"
            run(out)
            for name in ("comparison.md", "errors.svg"):
                self.assertEqual((out/name).read_text(encoding="utf8"),
                                 (published/name).read_text(encoding="utf8"))
            ElementTree.parse(out/"errors.svg")
            def rows(path):
                with (path/"observations.csv").open() as f:
                    return list(csv.DictReader(f))
            actual, expected = rows(out), rows(published)
            self.assertEqual(len(actual), len(expected))
            for a, b in zip(actual, expected):
                for key in a:
                    if key.endswith(("_cm", "_low", "_high")) and b[key]:
                        self.assertAlmostEqual(float(a[key]), float(b[key]), places=3)
                    else:
                        self.assertEqual(a[key], b[key])
            with Image.open(out/"pair.png") as image:
                self.assertEqual(image.size, (780,570))

    def test_extended_walkthrough(self):
        with tempfile.TemporaryDirectory() as temp:
            video = produce(Path(temp)/"review", review=True)
            cap = cv2.VideoCapture(str(video))
            try:
                self.assertEqual(cap.get(cv2.CAP_PROP_FPS), 4)
                self.assertEqual(cap.get(cv2.CAP_PROP_FRAME_COUNT), 212)
                for index in (119, 144, 168, 211):
                    cap.set(cv2.CAP_PROP_POS_FRAMES, index)
                    self.assertTrue(cap.read()[0])
            finally:
                cap.release()

    def test_walkthrough(self):
        with tempfile.TemporaryDirectory() as temp:
            video = produce(Path(temp)/"movie")
            cap = cv2.VideoCapture(str(video))
            try:
                self.assertEqual(cap.get(cv2.CAP_PROP_FPS), 4)
                for index in range(140):
                    ok, frame = cap.read()
                    self.assertTrue(ok, index)
                    self.assertEqual(frame.shape[:2], (600, 1120))
                self.assertFalse(cap.read()[0])
            finally:
                cap.release()
