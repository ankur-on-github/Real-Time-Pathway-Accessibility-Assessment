"""Check overlay geometry independently of how the display is drawn."""

import unittest

import numpy as np
from PIL import Image, ImageColor

from map_ground import fixture, assess_map
from src.obstacle_detection import ground_map
from src.visualization import MARKER, ROUTE, draw_assessment, project_xy


class OverlayTests(unittest.TestCase):
    def test_known_ground_coordinates(self):
        _, _, setup, _ = fixture("Empty")
        # Independent synthetic camera geometry, including the off-axis box.
        projected = project_xy([[0, 0], [180, 300], [120, 100]], np.linalg.inv(setup.matrix))
        np.testing.assert_allclose(projected, [[140, 440], [410, 80], [365, 260]], atol=1e-6)

    def test_mirrored_camera(self):
        frame, empty, setup, _ = fixture("Edge box")
        for rgb, x in [(frame, 365), (frame[:, ::-1], 275)]:
            grid, _ = ground_map(rgb, empty, setup, 1)
            result = assess_map(grid, 1, 70, 10)
            marked = draw_assessment(Image.fromarray(rgb), result, np.linalg.inv(setup.matrix),
                                     [(0,100), (180,100)])
            self.assertEqual(marked.getpixel((x, 260)), ImageColor.getrgb(MARKER))

    def test_direction_change_and_no_stale_route(self):
        source = Image.new("RGB", (200, 200))
        points = [[30, 0], [30, 100], [150, 100], [150, 199]]
        decision = dict(status="passable", route_xy_cm=points, bottleneck_xy_cm=points[1])
        for status in ("passable", "blocked", "uncertain"):
            decision["status"] = status
            view = draw_assessment(source, decision, np.eye(3), [(0,60), (199,60)])
            if status == "passable":
                self.assertEqual(view.getpixel((90,100)), ImageColor.getrgb(ROUTE))
                self.assertEqual(view.getpixel((30,100)), ImageColor.getrgb(MARKER))
            else:
                self.assertEqual(view.getpixel((90,100)), (0,0,0))
                self.assertEqual(view.getpixel((30,100)), (0,0,0))
        self.assertIsNone(source.getbbox())
