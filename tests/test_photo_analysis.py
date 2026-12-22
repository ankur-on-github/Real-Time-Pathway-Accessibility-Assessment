"""Projection checks independent of the neural network and its weights."""

import unittest

import numpy as np

from src.photo_analysis import openings


class PhotoTests(unittest.TestCase):
    def test_uses_visible_edges_not_background(self):
        depth = np.full((100, 400), 2.0)
        depth[:, 110:290] = 8.0
        result, = openings(depth, 300)
        self.assertEqual((result["x1"], result["x2"]), (110, 290))
        self.assertAlmostEqual(result["width_cm"], 120)
        self.assertFalse(result["uncertain"])

    def test_frame_edge_is_not_an_obstacle(self):
        depth = np.ones((100, 400))
        depth[:, :180] = 3
        self.assertEqual(openings(depth, 300), [])

    def test_staggered_edges(self):
        depth = np.ones((100, 400))
        depth[:, 110:290] = 8
        depth[:, 290:] = 4
        self.assertTrue(openings(depth, 300)[0]["uncertain"])

    def test_invalid_focal(self):
        with self.assertRaises(ValueError):
            openings(np.ones((100, 400)), float("nan"))

    def test_smooth_road_is_not_an_opening(self):
        road = np.tile(4 - np.linspace(-1, 1, 400)**2, (100, 1))
        self.assertEqual(openings(road, 300), [])

    def test_one_band_is_not_enough(self):
        depth = np.ones((100, 400))
        depth[48:52, 110:290] = 4
        self.assertEqual(openings(depth, 300), [])
