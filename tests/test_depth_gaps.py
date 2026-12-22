"""Integration checks for the WalkSafe baseline."""

import unittest

import numpy as np

from depth_gaps import estimate, examples


class DepthTests(unittest.TestCase):
    def test_separate_openings(self):
        edge, centre = examples()
        self.assertEqual([g["width_m"] for g in estimate(edge[1])], [1.2])
        self.assertEqual([g["width_m"] for g in estimate(centre[1])], [0.6, 0.6])

    def test_ambiguous(self):
        with self.assertRaisesRegex(ValueError, "Full-frame"):
            estimate(np.ones((20, 400)))

    def test_invalid(self):
        for data in (np.zeros((10, 80)), np.full((10, 80), np.nan),
                     np.ones((5, 5, 3)), np.ones((0, 80)), np.ones((10, 20))):
            with self.assertRaises(ValueError):
                estimate(data)
