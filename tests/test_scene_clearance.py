"""M7.1 integration from simulated camera pairs to metric routes."""

import csv
import json
from pathlib import Path
import tempfile
import unittest

import numpy as np

from PIL import Image, ImageColor

from src.path_assessment import assess
from src.visualization import MARKER, ROUTE
from map_ground import LIMITS, SCENES, assess_map, example, fixture, ground_map


class SceneClearanceTests(unittest.TestCase):
    def test_all_simulated_exports(self):
        expected = {"Empty": "passable", "Edge box": "passable",
                    "Centre box": "blocked", "Hidden patch": "uncertain",
                    "Shadow": "uncertain"}
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.assertTrue(example(root).is_file())
            with (root/"summary.csv").open() as stream:
                summary = list(csv.DictReader(stream))
            self.assertEqual(len(summary), 10)
            for i, scene in enumerate(SCENES):
                for scale in (1, 5):
                    with self.subTest(scene=scene, scale=scale):
                        folder = root/f"{i}-{scale}cm"
                        data = json.loads((folder/"assessment.json").read_text())
                        self.assertEqual(data["status"], expected[scene])
                        self.assertEqual(data["required_cm"], 90)
                        self.assertFalse(data["field_validated"])
                        self.assertEqual(data["cm_per_cell"], scale)
                        row, = [r for r in summary if r["scene"] == scene
                                and int(r["cm_per_cell"]) == scale]
                        self.assertEqual(row["status"], data["status"])
                        self.assertTrue(data["reason"])
                        route = data["route_xy_cm"]
                        self.assertEqual(len(route), len(data["route_camera_px"]))
                        for filename in ("camera-overlay.png", "overhead-overlay.png"):
                            with Image.open(folder/filename) as im:
                                palette = {rgb for _, rgb in im.getcolors(im.width * im.height)}
                                for colour in (MARKER, ROUTE):
                                    self.assertEqual(ImageColor.getrgb(colour) in palette, bool(route))
                                if route:
                                    if filename == "camera-overlay.png":
                                        x, y = data["bottleneck_camera_px"]
                                    else:
                                        a, b = data["bottleneck_xy_cm"]
                                        x, y = a*(im.width-1)/180, b*(im.height-1)/300
                                    self.assertEqual(im.getpixel((round(x), round(y))),
                                                     ImageColor.getrgb(MARKER))
                                else:
                                    self.assertIsNone(data["bottleneck_camera_px"])
                        if data["status"] == "passable":
                            self.assertEqual(route[0][1], 0)
                            self.assertEqual(route[-1][1], 300)
                            self.assertIn(data["bottleneck_xy_cm"], route)
                        else:
                            self.assertEqual(route, [])
                            self.assertIsNone(data["bottleneck_xy_cm"])
                        if scene == "Centre box":
                            self.assertGreater(data["min_row_total_cm"], 90)
                            self.assertLess(data["widest_confirmed_cm"], 90)

    def test_left_and_right_off_centre(self):
        frame, ref, setup, _ = fixture("Edge box")
        for scale in (1, 5):
            for image, expected_x in [(frame, 120), (frame[:, ::-1], 60)]:
                grid, _ = ground_map(image, ref, setup, scale)
                result = assess_map(grid, scale, 70, 10)
                self.assertEqual(result["status"], "passable")
                self.assertAlmostEqual(result["widest_confirmed_cm"], 120, delta=scale)
                crossing = [x for x, y in result["route_xy_cm"] if y == 100]
                self.assertTrue(crossing)
                for x in crossing:
                    self.assertAlmostEqual(x, expected_x, delta=scale)

    def test_reuse_grid_after_changing_dimensions(self):
        frame, ref, setup, _ = fixture("Edge box")
        grid, _ = ground_map(frame, ref, setup, 5)
        self.assertEqual(assess_map(grid, 5, 100, 10)["status"], "uncertain")
        self.assertEqual(assess_map(grid, 5, 100, 11)["status"], "uncertain")
        self.assertEqual(assess_map(grid, 5, 90, 11)["status"], "passable")
        with self.assertRaises(ValueError):
            assess_map(grid, 5, 70, -1)

    def test_near_limit_exports(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            example(root, scenes=LIMITS)
            fine = ["blocked", "uncertain", "passable"]
            for i, gap in enumerate(LIMITS.values()):
                for cell in (1, 5):
                    folder = root/f"{i}-{cell}cm"
                    data = json.loads((folder/"assessment.json").read_text())
                    self.assertEqual(data["status"], fine[i] if cell == 1 else "uncertain")
                    self.assertEqual(data["error_cm"], cell)
                    self.assertLessEqual(abs(data["widest_confirmed_cm"] - gap), cell)
                    if data["status"] == "uncertain":
                        self.assertLessEqual(data["lower_cm"], 90)
                        self.assertGreaterEqual(data["upper_cm"], 90)
                        self.assertFalse(data["route_camera_px"])
                        self.assertIsNone(data["bottleneck_camera_px"])
                        for filename in ("camera-overlay.png", "overhead-overlay.png"):
                            with Image.open(folder/filename) as im:
                                colours = {rgb for _, rgb in im.getcolors(im.width * im.height)}
                                for colour in (ROUTE, MARKER):
                                    self.assertNotIn(ImageColor.getrgb(colour), colours)

    def test_error_is_separate_from_margin(self):
        grid = np.zeros((8, 92), dtype=int)
        self.assertEqual(assess_map(grid, 1, 70, 10)["status"], "passable")
        d = assess_map(grid, 1, 70, 10, extra_error=4)
        self.assertEqual((d["required_cm"], d["lower_cm"], d["upper_cm"]), (90, 87, 97))
        self.assertEqual((d["status"], d["cause"]), ("uncertain", "measurement"))
        self.assertFalse(d["route_xy_cm"])

    def test_limits_and_exact_manual_grids(self):
        grid = np.zeros((3, 18), dtype=int)
        self.assertEqual(assess(grid, 5, 90).status, "passable")
        for width, status in [(84, "passable"), (85, "uncertain"), (90, "uncertain"),
                              (95, "uncertain"), (96, "blocked")]:
            self.assertEqual(assess(grid, 5, width, error_cm=5).status, status)
        for error in (-1, float("inf"), float("nan")):
            with self.assertRaises(ValueError):
                assess_map(grid, 5, 70, 10, extra_error=error)
            with self.assertRaises(ValueError):
                assess(grid, 5, 90, error_cm=error)

    def test_hidden_ground_combined_with_error(self):
        grid = np.zeros((8, 17), dtype=int)
        grid[:, 10:] = 2
        for width, cause in [(75, "hidden_ground"), (90, "hidden_and_measurement"),
                             (91, "insufficient_width")]:
            result = assess(grid, 5, width, error_cm=5)
            self.assertEqual(result.cause, cause)
            self.assertEqual((result.lower_cm, result.upper_cm), (45, 90))
            self.assertFalse(result.route)
        self.assertEqual(assess(np.ones_like(grid), 5, 1, error_cm=5).status, "blocked")
