import tempfile
from pathlib import Path
import unittest

import numpy as np
from PIL import Image

from segment import process


class SegmentTests(unittest.TestCase):
    def test_uncalibrated_output(self):
        class Stub:
            epoch, device = 1, "cpu"
            def __call__(self, rgb):
                return np.zeros((2, *rgb.shape[:2]), dtype=np.float32)

        with tempfile.TemporaryDirectory() as root:
            path = Path(root)/"input.png"
            Image.new("RGB", (320,560)).save(path)
            out = Path(root)/"out"
            summary = process(Stub(), out, image=path)
            self.assertIsNone(summary["metric_clearance"])
            self.assertEqual(summary["frames"], 1)
            with Image.open(out/"overlay.png") as overlay:
                self.assertEqual(overlay.size, (320,560))
