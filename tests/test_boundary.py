import unittest
import numpy as np
from src.boundary import counts, metrics, refine


class BoundaryTests(unittest.TestCase):
    def test_local_only(self):
        mask = np.zeros((30, 40), np.uint8)
        mask[10:20, 10:30] = 1
        result = refine(np.zeros((30, 40, 3), np.uint8), mask)
        self.assertTrue(result[11:19, 11:29].all())
        self.assertFalse(result[:9].any())
        self.assertEqual(metrics(counts(mask, mask))["boundary_f1"], 1)
        self.assertEqual(metrics(counts(mask, mask*0))["boundary_f1"], 0)

    def test_no_floor(self):
        blank = np.zeros((30, 40), np.uint8)
        self.assertFalse(refine(np.zeros((30, 40, 3), np.uint8), blank).any())
