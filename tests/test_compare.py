import unittest

import numpy as np

from src.scoring import scores, gaps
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

    def test_denominators_and_missing_pairs(self):
        rows = [dict(scene_id="one", reference="blocked", connected="passable",
                     measured_gap_cm=70, predicted_gap_cm=68),
                dict(scene_id="two", reference="blocked", connected="unassessable",
                     measured_gap_cm=80, predicted_gap_cm="")]
        self.assertEqual(scores(rows, "connected"), ["1/2 (50.0%)", "unavailable", "0/2 (0.0%)",
                                                      "1/2 (50.0%)", "1/2 (50.0%)"])
        self.assertEqual(gaps(rows), ([("one", 70, -2)], 1))
