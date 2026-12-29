import unittest
import numpy as np

from src.observations import agreement, registered_pair


class ObservationTests(unittest.TestCase):
    def test_static_only(self):
        a, b = np.array([[2, 1]]), np.array([[0, 1]])
        for age, aligned, static in ((.6, True, True), (.1, False, True), (.1, True, False)):
            with self.assertRaises(ValueError):
                registered_pair(a, b, age_s=age, registered=aligned, static=static)
        np.testing.assert_array_equal(registered_pair(a, b, age_s=.2, registered=True, static=True), b)
        with self.assertRaises(ValueError):
            registered_pair(a, b*0, age_s=.2, registered=True, static=True)

    def test_temporal_veto(self):
        frame = np.zeros((32, 32, 3), np.uint8)
        mask = np.ones((32, 32), bool)
        self.assertFalse(agreement(frame, frame, mask, ~mask).any())
        self.assertFalse(agreement(frame, frame, ~mask, mask).any())
