from pathlib import Path
import tempfile
import unittest

import numpy as np

from stereo_data import read_pfm


class StereoTests(unittest.TestCase):
    def test_middlebury_convention(self):
        with tempfile.TemporaryDirectory() as folder:
            p = Path(folder)/"sample.pfm"
            for flag, endian in (("-0.003922", "<"), ("1.0", ">")):
                pixels = np.array([3., 4., 1., 2.], dtype=endian+"f4")
                p.write_bytes(f"Pf\n2 2\n{flag}\n".encode()+pixels.tobytes())
                np.testing.assert_array_equal(read_pfm(p), [[1, 2], [3, 4]])
            p.write_bytes(p.read_bytes()[:-4])
            with self.assertRaises(ValueError):
                read_pfm(p)
