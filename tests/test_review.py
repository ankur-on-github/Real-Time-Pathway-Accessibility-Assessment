import importlib.util
import tempfile
import unittest
from pathlib import Path

import cv2
import numpy as np

from check_review import check_pdf, drive_video, duration_ok, video_duration


class ReviewTests(unittest.TestCase):
    def test_duration(self):
        for seconds in (240, 270, 300):
            self.assertTrue(duration_ok(seconds))
        for seconds in (239.99, 300.01, float("nan")):
            self.assertFalse(duration_ok(seconds))

    def test_links(self):
        self.assertTrue(drive_video("https://drive.google.com/file/d/example/view?usp=sharing"))
        self.assertTrue(drive_video("https://drive.google.com/open?id=example"))
        self.assertFalse(drive_video("https://drive.google.com/drive/folders/example"))
        self.assertFalse(drive_video("https://example.org/file/d/example/view"))

    def test_short_clip(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp)/"test.avi"
            writer = cv2.VideoWriter(str(path), cv2.VideoWriter_fourcc(*"MJPG"), 10, (64, 64))
            try:
                if not writer.isOpened():
                    self.skipTest("Motion JPEG encoder unavailable")
                for _ in range(20):
                    writer.write(np.zeros((64, 64, 3), dtype=np.uint8))
            finally:
                writer.release()
            self.assertAlmostEqual(video_duration(path), 2)

    @unittest.skipUnless(importlib.util.find_spec("pymupdf"), "Optional Review-1 PDF dependency")
    def test_link_must_be_on_cover(self):
        import pymupdf
        with tempfile.TemporaryDirectory() as tmp:
            for index in (0, 1):
                path = Path(tmp)/f"example{index}.pdf"
                with pymupdf.open() as pdf:
                    for _ in range(12):
                        pdf.new_page()
                    pdf[index].insert_link(dict(kind=pymupdf.LINK_URI,
                                                uri="https://drive.google.com/file/d/example/view",
                                                **{"from": pymupdf.Rect(10, 10, 100, 40)}))
                    pdf.save(path)
                self.assertEqual(check_pdf(path), (12, index == 0))
