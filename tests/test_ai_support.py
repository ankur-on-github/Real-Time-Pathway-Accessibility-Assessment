import unittest

import numpy as np

from map_ground import analyse_frame, fixture
from src.occupancy_grid import BLOCKED, FREE, UNKNOWN


class SupportTests(unittest.TestCase):
    def test_rejecting_all_floor_clears_route_and_keeps_contacts(self):
        class Reject:
            epoch = 1
            def support(self, rgb):
                return np.zeros(rgb.shape[:2], bool)

        frame, ref, setup, _ = fixture("Edge box")
        base = analyse_frame(frame, ref, setup, "base", 5)
        fused = analyse_frame(frame, ref, setup, "ai", 5, predictor=Reject())
        self.assertEqual(base.decision["status"], "passable")
        self.assertEqual(fused.decision["status"], "uncertain")
        self.assertFalse(fused.decision["route_xy_cm"])
        np.testing.assert_array_equal(base.grid == BLOCKED, fused.grid == BLOCKED)
        self.assertFalse((fused.grid == FREE).any())

    def test_ai_cannot_reveal_unseen_floor(self):
        class Accept:
            epoch = 1
            def support(self, rgb):
                return np.ones(rgb.shape[:2], bool)

        frame, ref, setup, mask = fixture("Hidden patch")
        base = analyse_frame(frame, ref, setup, "base", 5, mask)
        fused = analyse_frame(frame, ref, setup, "ai", 5, mask, predictor=Accept())
        self.assertTrue((fused.grid == UNKNOWN).any())
        np.testing.assert_array_equal(base.grid, fused.grid)

    def test_only_new_loss_can_veto_geometry(self):
        frame, ref, setup, _ = fixture("Edge box")
        class Support:
            epoch = 1
            def support(self, rgb):
                return np.full(rgb.shape[:2], rgb is ref, dtype=bool)

        veto = analyse_frame(frame, ref, setup, "change", 5, predictor=Support(), change_only=True)
        self.assertEqual(veto.decision["status"], "uncertain")
        empty = analyse_frame(ref, ref, setup, "empty", 5, predictor=Support(), change_only=True)
        self.assertEqual(empty.decision["status"], "passable")
        self.assertEqual(empty.decision["ai_mode"], "change")
