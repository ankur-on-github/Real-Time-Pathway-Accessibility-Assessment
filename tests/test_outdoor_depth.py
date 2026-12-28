import unittest
import numpy as np
from outdoor_depth import compare, summarize


class DepthTests(unittest.TestCase):
    def test_common_pixels(self):
        result = compare(np.array([2., 4., 0., np.nan]), np.array([3., 6., 0., 2.]),
                         np.array([np.nan, 5., 1., 2.]))
        stats = summarize([result, result])
        self.assertEqual(stats["reference"], 4)
        self.assertEqual(stats["mono"]["mae_m"], 1.5)
        self.assertEqual(stats["mono_matched"]["mae_m"], 2.)
        self.assertEqual(stats["stereo_matched"]["abs_rel"], .25)
        self.assertEqual(stats["stereo"]["n"], 2)

    def test_no_reference(self):
        a = np.zeros((2, 2))
        self.assertIsNone(summarize([compare(a, a, a)])["mono"]["mae_m"])
