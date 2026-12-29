"""Known layouts for the circular clearance model."""

import unittest

import numpy as np

from route_demo import layout
from src.occupancy_grid import build_grid
from src.path_assessment import assess, find_route


class RouteTests(unittest.TestCase):
    def test_same_total_different_routes(self):
        edge, centre = [assess(layout(name), 10, 70, 10)
                        for name in ("At the edge", "In the centre")]
        self.assertEqual(edge.total_free_cm, centre.total_free_cm)
        self.assertEqual((edge.widest_cm, centre.widest_cm), (120, 60))
        self.assertEqual((edge.status, centre.status), ("passable", "blocked"))
        self.assertEqual(edge.required_cm, 90)
        self.assertIn(edge.bottleneck, edge.route)
        self.assertFalse(centre.route)

    def test_margin_and_exact_fit(self):
        grid = layout("At the edge")
        self.assertEqual(assess(grid, 10, 100, 10).status, "passable")
        self.assertEqual(assess(grid, 10, 100, 11).status, "blocked")

    def test_staggered(self):
        result = assess(layout("Staggered"), 10, 90)
        self.assertEqual(result.total_free_cm, 100)
        self.assertEqual(result.status, "blocked")

    def test_unknown_only_changes_decision_if_relevant(self):
        grid = layout("Hidden ground")
        for width, answer in [(50, "passable"), (90, "uncertain"), (130, "blocked")]:
            self.assertEqual(assess(grid, 10, width).status, answer)

    def test_detour(self):
        grid = layout("Staggered")
        grid[16:21] = 0
        grid[26:, 10:] = 1
        path = find_route(grid, 10, 90)
        self.assertEqual((path[0][0], path[-1][0]), (0, 32))
        for (r, c), (i, j) in zip(path, path[1:]):
            self.assertEqual(abs(i-r) + abs(j-c), 0.5)

    def test_wall_and_diagonal_contact(self):
        for grid in ([[0, 0], [1, 1]], [[0, 1], [1, 0]]):
            self.assertIsNone(find_route(grid, 10, 1))

    def test_mask_precedence(self):
        grid = build_grid([[0, 0, 255, 0]], [[1, 0, 0, 1]], [[1, 1, 1, 0]])
        self.assertEqual(grid.tolist(), [[0, 2, 1, 1]])

    def test_invalid(self):
        for args in [([], 10, 90), ([[9]], 10, 90), ([[0]], 0, 90),
                     ([[0]], 10, float("nan")), ([[0]], 10, 90, -1)]:
            with self.assertRaises(ValueError):
                assess(*args)
