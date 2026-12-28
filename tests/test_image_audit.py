import unittest
import numpy as np
from image_audit import ranks, span


class AuditTests(unittest.TestCase):
    def test_tied_ranks(self):
        np.testing.assert_allclose(ranks([4, 2, 1, 2]), [4, 2.5, 1, 2.5])

    def test_runs(self):
        floor = np.ones((10, 10), dtype=bool)
        floor[6:8, 4:6] = False
        self.assertAlmostEqual(span(floor), .4)
        self.assertEqual(span(~np.ones_like(floor)), 0)
