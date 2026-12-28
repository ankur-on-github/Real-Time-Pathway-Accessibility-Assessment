import unittest
import numpy as np

from src.section import section


class SectionTests(unittest.TestCase):
    def setUp(self):
        self.z = np.full((100, 200), 2.)
        self.mask = np.zeros_like(self.z, dtype=bool)
        self.mask[:, 20:100] = True

    def test_gaps_do_not_add(self):
        self.mask[:, 120:180] = True
        value = section(self.z, self.mask, 100)
        self.assertAlmostEqual(value.width_m, 1.6)
        self.assertEqual(value.valid_rows, 11)
        self.assertFalse(value.touches_edge)

    def test_edge_and_outlier(self):
        self.mask[:, :20] = True
        self.z[62] = 100
        value = section(self.z, self.mask, 100)
        self.assertTrue(value.touches_edge)
        self.assertAlmostEqual(value.width_m, 2.)

    def test_missing(self):
        self.z[:72] = np.nan
        self.assertIsNone(section(self.z, self.mask, 100))
        self.assertIsNone(section(self.z, self.mask*0, 100))
        with self.assertRaises(ValueError):
            section(self.z, self.mask, 0)
