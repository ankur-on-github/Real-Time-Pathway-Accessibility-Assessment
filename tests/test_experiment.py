import unittest
import numpy as np
from src.experiment import cases, connected, local, summed, supported


class ExperimentTests(unittest.TestCase):
    def test_design(self):
        data = list(cases())
        self.assertEqual(len({r["id"] for r, _ in data}), 160)
        self.assertEqual(sum(r["reference"] == "blocked" for r, _ in data), 60)
        hidden = [g for r, g in data if r["hidden"]]
        self.assertEqual(len(hidden), 20)
        self.assertTrue(all(np.array_equal(g, hidden[0]) for g in hidden))

    def test_horizon(self):
        grid = np.zeros((60, 36), dtype=np.uint8)
        grid[20, 18] = 1
        self.assertEqual(local(grid, 70), "passable")
        grid[19, 10] = 2
        self.assertEqual(local(grid, 70), "uncertain")
        grid[19, 25] = 1
        self.assertEqual(local(grid, 70), "blocked")

    def test_thresholds(self):
        for gap, expected in [(70, "blocked"), (75, "uncertain"),
                              (85, "uncertain"), (90, "passable")]:
            grid = np.zeros((60, 36), dtype=np.uint8)
            grid[26:32, :36-gap//5] = 1
            for method in (summed, connected):
                self.assertEqual(method(grid, 70), expected)
        grid[24:34] = 2
        self.assertEqual(connected(grid, 70), "uncertain")

    def test_ai_never_clears(self):
        class Mask:
            def support(self, rgb):
                return np.zeros(rgb.shape[:2], dtype=bool)
        grid = np.array([[0, 1, 2]], dtype=np.uint8)
        np.testing.assert_array_equal(supported(grid, Mask()), [[2, 1, 2]])
