import unittest
import numpy as np

from src.openings import openings, visible_width


class OpeningTests(unittest.TestCase):
    def test_separate(self):
        mask = np.zeros((100, 160), bool)
        mask[:, 0:60] = True
        mask[:, 90:140] = True
        result = openings(mask, np.ones_like(mask, float)*2, 100, ~mask)
        self.assertEqual([s.pixels for s in result[0]], [60, 50])
        self.assertEqual([s.obstacle_edges for s in result[0]], [1, 2])
        self.assertAlmostEqual(visible_width(result), 1.2)
        self.assertIsNone(visible_width(result, interior=True))

    def test_insufficient(self):
        mask = np.zeros((100, 100), bool)
        mask[60:69, 25:75] = True
        self.assertIsNone(visible_width(openings(mask, np.ones_like(mask, float), 50)))
        mask[:] = True
        self.assertIsNone(visible_width(openings(mask, np.zeros_like(mask, float), 50)))
