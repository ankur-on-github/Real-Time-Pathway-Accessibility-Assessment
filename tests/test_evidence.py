import unittest

import numpy as np

from src.evidence import allowance, interval, radius_factor, route_check, scale_m
from src.section import Section


class EvidenceTests(unittest.TestCase):
    def test_floor_and_cell(self):
        self.assertEqual(allowance(cell_cm=1), 5)
        self.assertEqual(allowance(cell_cm=1, verified_cm=2), 2)
        self.assertEqual(allowance(cell_cm=5, verified_cm=2), 5)
        self.assertEqual(allowance(cell_cm=1, residual_cm=6, repeat_cm=2), 8)
        for invalid in (-1, float("nan"), float("inf")):
            with self.assertRaises(ValueError):
                allowance(cell_cm=1, residual_cm=invalid)

    def test_more_error_withholds(self):
        g = np.zeros((20, 50), dtype=np.uint8)
        g[9:11, :6] = 1
        self.assertEqual(route_check(g, 70, 2).status, "passable")
        self.assertEqual(route_check(g, 70, 2, residual_cm=9).status, "uncertain")
        with self.assertRaises(ValueError):
            route_check(g, 70, 2, view=g)

    def test_photo_radius(self):
        good = Section(1., .02, 2., 11, False)
        weak = Section(1., .05, 4., 7, True)
        self.assertGreater(scale_m(weak), scale_m(good))
        samples = [(good, float(k)) for k in range(1, 11)] + [(None, 100)]
        self.assertEqual(radius_factor(samples, adaptive=False), 9)
        self.assertAlmostEqual(interval(good, radius_factor(samples))[1], 10)
        self.assertEqual(interval(good, 2, adaptive=False), (0, 3))
        self.assertIsNone(interval(None, 3))
        with self.assertRaises(ValueError):
            radius_factor(samples[:8])
