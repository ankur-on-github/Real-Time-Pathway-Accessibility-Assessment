"""M6 controlled camera fixtures. No field measurements are implied."""

import json
from pathlib import Path
import tempfile
import unittest

import numpy as np

from map_ground import fixture, run
from src.gap_estimation import gap_widths_cm, intervals_cm, sections
from src.obstacle_detection import ground_map, detect_changes
from src.occupancy_grid import BLOCKED, FREE, UNKNOWN


def scene(name, cell=5):
    frame, empty, setup, visibility = fixture(name)
    return ground_map(frame, empty, setup, cell, visible=visibility)[0]


class MappingTests(unittest.TestCase):
    def test_empty_and_moderate_exposure(self):
        frame, ref, setup, _ = fixture("Empty")
        self.assertTrue((scene("Empty") == FREE).all())
        dim = (0.9 * frame).astype(np.uint8)
        self.assertFalse(detect_changes(dim, ref).any())
        self.assertTrue((ground_map(dim, ref, setup)[0] == FREE).all())

    def test_edge_contact_and_occlusion(self):
        for cell in (1, 5):
            grid = scene("Edge box", cell)
            self.assertEqual(grid.shape, (300//cell, 180//cell))
            row = 100//cell
            self.assertEqual(intervals_cm(grid[row], cell), [(60, 180)])
            self.assertEqual(grid[row, 25//cell], BLOCKED)
            self.assertEqual(grid[row+2, 25//cell], UNKNOWN)
            self.assertTrue((grid[:row] == FREE).all())

    def test_centre_resolution(self):
        for cell in (1, 5):
            g = scene("Centre box", cell)
            row = list(sections(g, cell))[100//cell]
            self.assertEqual(len(row["widths_cm"]), 2)
            self.assertTrue(all(abs(w-60) <= cell for w in row["widths_cm"]))
            self.assertEqual(row["largest_cm"], 60)
            self.assertEqual(row["total_cm"], 120 if cell == 1 else 115)

    def test_hidden_and_brightness_only(self):
        for name in ("Hidden patch", "Shadow"):
            g = scene(name)
            self.assertEqual(g[20,18], UNKNOWN)
            self.assertFalse((g == BLOCKED).any())

    def test_coloured_shadow(self):
        _, ref, setup, _ = fixture("Empty")
        ref[:] = (100, 155, 220)
        image = ref.copy()
        image[190:275,270:370] //= 2
        g, _ = ground_map(image, ref, setup)
        self.assertFalse((g == BLOCKED).any())
        self.assertEqual(g[20,18], UNKNOWN)

    def test_masks_and_precedence(self):
        frame, ref, setup, mask = fixture("Empty")
        mask[:, :320] = 0
        g, _ = ground_map(frame, ref, setup, visible=mask)
        self.assertEqual(g[10,1], UNKNOWN)
        g, _ = ground_map(frame, ref, setup, visible=mask, pathway=mask)
        self.assertEqual(g[10,1], BLOCKED)
        self.assertEqual(g[10,-1], FREE)

    def test_free_runs(self):
        self.assertEqual(gap_widths_cm([0, 0, 2, 0, 1, 0, 0], 5), [10, 5, 10])
        self.assertEqual(intervals_cm([2, 1], 5), [])
        self.assertEqual(intervals_cm([0, 0], 5), [(0, 10)])
        for row, scale in [([], 1), ([3], 1), ([0], 0)]:
            with self.assertRaises(ValueError):
                intervals_cm(row, scale)

    def test_bad_inputs(self):
        frame, ref, setup, mask = fixture("Empty")
        for scale in (0, -1, 2.5, 7, float("nan")):
            with self.assertRaises(ValueError):
                ground_map(frame, ref, setup, scale)
        with self.assertRaises(ValueError):
            ground_map(frame, ref[:-1], setup)
        with self.assertRaises(ValueError):
            ground_map(frame, ref, setup, pathway=mask[:2])

    def test_exports(self):
        frame, ref, setup, mask = fixture("Centre box")
        with tempfile.TemporaryDirectory() as tmp:
            dest = Path(tmp)/"run"
            run(frame, ref, setup, dest, "test", 5, mask)
            report = json.loads((dest/"sections.json").read_text())
            self.assertEqual(len(report["sections"]), 60)
            np.testing.assert_array_equal(np.load(dest/"grid.npy"), scene("Centre box"))
            self.assertTrue((dest/"comparison.png").exists())
