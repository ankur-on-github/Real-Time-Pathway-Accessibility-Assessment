"""Synthetic checks for manual ground measurements."""

import unittest
from math import dist

from src.ground_measurement import ground_point


class GroundTests(unittest.TestCase):
    corners = [(240, 70), (600, 70), (780, 430), (60, 430)]

    def test_demo(self):
        a, b = [ground_point(self.corners, (240, 300), (x, 190)) for x in (300, 540)]
        self.assertAlmostEqual(dist(a, b), 120)
        self.assertAlmostEqual(a[1], 150)

    def test_oblique_camera(self):
        def project(u, v):
            z = 1 + 0.25*u - 0.4*v
            return ((50 + 310*u + 24*v)/z, (40 + 18*u + 250*v)/z)

        corners = [project(0, 0), project(1, 0), project(1, 1), project(0, 1)]
        for u, v in [(0, 0), (0.3, 0.8), (1, 1), (0.9, 0.1)]:
            x, y = ground_point(corners, (150, 500), project(u, v))
            self.assertAlmostEqual(x, u*150)
            self.assertAlmostEqual(y, v*500)

    def test_invalid_inputs(self):
        for corners, width, p in [(self.corners[::-1], 240, (420, 200)),
                                  ([(1, 1)]*4, 240, (1, 1)),
                                  (self.corners, 0, (420, 200)),
                                  (self.corners, 240, (0, 0))]:
            with self.assertRaises(ValueError):
                ground_point(corners, (width, 300), p)
