import unittest
import numpy as np

from distance_study import depth_from_disp, grid, summarize, METHODS


class DistanceTests(unittest.TestCase):
    def test_metric_units(self):
        result = depth_from_disp(np.array([30., -1., np.inf]), 400, .1, 10)
        self.assertEqual(result[0], 1.)
        self.assertTrue(np.isnan(result[1:]).all())
        self.assertEqual(grid(1920, 2820).shape, (54, 2, 2))

    def test_matched(self):
        r = dict(reference_m=1., **dict.fromkeys(METHODS, 1.02))
        report = summarize([r, dict(r, stereo=None, learned=15.)])
        self.assertEqual(report["matched"], 1)
        self.assertAlmostEqual(report["learned"]["mae_cm"], 2.)
        self.assertEqual(report["learned"]["available"], 2)
