import unittest

import numpy as np

from compare import compare, examples


class ComparisonTests(unittest.TestCase):
    def test_equal_sums_different_connected_answers(self):
        grids = {name: grid for name, _, grid, *_ in examples()}
        for name in ("Edge box", "Centre box", "Stagger 40", "Stagger 150"):
            result = compare(grids[name])
            self.assertEqual(result["summed"], "passable")
            expected = "blocked" if name in ("Centre box", "Stagger 40") else "passable"
            self.assertEqual(result["connected"], expected)

    def test_both_share_unknown_and_margin_policy(self):
        grid = np.zeros((8, 20), dtype=int)
        for cells, expected in [(0,"passable"), (2,"uncertain"), (20,"uncertain")]:
            grid[:, :cells] = 2
            result = compare(grid)
            for method in ("summed", "connected"):
                self.assertEqual(result[method], expected)
        self.assertEqual(compare(None)["summed"], "unassessable")
        self.assertEqual(compare(None)["connected"], "unassessable")
