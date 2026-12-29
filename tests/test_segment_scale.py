import unittest
import numpy as np

from src.segment_scale import independent, lengths, scaled


class SegmentTests(unittest.TestCase):
    def test_distinct_ranges(self):
        pairs = np.array([[[0, 1], [10, 1]], [[3, 3], [23, 3]]])
        independent(pairs)
        z = np.ones((5, 30))*3
        z[3] = 6
        raw = lengths(pairs, z, np.diag([100, 100, 1]))
        # Scale all predictions down by a factor of three.
        self.assertAlmostEqual(scaled(raw[1], raw[0], .1), .4)
        z[3, 3] = np.nan
        self.assertTrue(np.isnan(lengths(pairs, z, np.eye(3))[1]))

    def test_errors(self):
        with self.assertRaises(ValueError):
            scaled(1, 0, .1)
        with self.assertRaises(ValueError):
            independent([[[1, 2], [3, 4]], [[3, 4], [5, 6]]])
