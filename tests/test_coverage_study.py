import unittest
import numpy as np

from coverage_study import combine, study
from src.path_assessment import assess


class CoverageTests(unittest.TestCase):
    def test_merge(self):
        first = np.array([[0, 1, 2, 2]])
        second = np.array([[2, 2, 0, 2]])
        np.testing.assert_array_equal(combine(first, second), [[0, 1, 0, 2]])
        with self.assertRaises(ValueError):
            combine(first, np.zeros_like(first))

    def test_reveal(self):
        rows = study()
        changed = [r for r in rows if r["original"] != r["second_view"]]
        self.assertEqual(len(changed), 8)
        for row in changed:
            self.assertEqual(row["original"], "uncertain")
            self.assertEqual(row["second_view"], row["truth"])

    def test_underestimated_error_can_falsely_clear(self):
        # A 79 cm gap overestimated by 5 cm looks like 84 cm. Need 80 cm.
        observed = np.zeros((20, 50), dtype=np.uint8)
        observed[8:12, :8] = 1
        self.assertEqual(assess(observed, 2, 70, 5, error_cm=5).status, "uncertain")
        self.assertEqual(assess(observed, 2, 70, 5, error_cm=2).status, "passable")
