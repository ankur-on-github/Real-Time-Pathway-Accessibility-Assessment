import unittest
import numpy as np

from src.outdoor import fuse


class FusionTests(unittest.TestCase):
    def test_jump(self):
        z = np.ones((10, 12))
        z[:, 6:] = 4
        floor = np.ones_like(z, dtype=bool)
        floor[:, 2] = False
        result = fuse(floor, z)
        self.assertFalse(result[:, 5:7].any())
        self.assertFalse(result[:, 2].any())
        self.assertTrue(result[:, 7:].all())

    def test_invalid(self):
        mask = np.ones((5, 5), dtype=bool)
        for invalid in (np.nan, np.inf, 0, -1):
            z = np.ones((5, 5))
            z[2, 2] = invalid
            self.assertFalse(fuse(mask, z)[1:4, 1:4].any())
        with self.assertRaises(ValueError):
            fuse(mask, z[:, :4])
