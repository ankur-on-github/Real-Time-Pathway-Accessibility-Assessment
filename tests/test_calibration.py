"""Independent image-space and physical check points for M5.1."""

from dataclasses import replace
from pathlib import Path
import tempfile
import unittest

import cv2
import numpy as np

from calibrate import CHECKS, fixture
from src.calibration import Calibration, estimate_homography
from src.perspective_transform import overhead, warp_frame


def marker_errors(view):
    red = ((view[:, :, 0] > 185) & (view[:, :, 1] < 105)).astype(np.uint8)
    _, _, _, centres = cv2.connectedComponentsWithStats(red)
    return np.linalg.norm(centres[1:] - np.array(CHECKS), axis=1)


class CalibrationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        image, cls.setup = fixture()
        cls.frame = np.asarray(image)

    def test_five_independent_ground_markers(self):
        view = overhead(self.frame, self.setup)
        self.assertEqual(view.shape, (301, 201, 3))
        errors = marker_errors(view)
        self.assertEqual(len(errors), 5)
        self.assertLessEqual(errors.max(), 1.0)

    def test_orientation(self):
        points = np.array(self.setup.corners, dtype=float).reshape(1, 4, 2)
        mapped = cv2.perspectiveTransform(points, self.setup.matrix)
        np.testing.assert_allclose(mapped[0], [[0, 300], [200, 300], [200, 0], [0, 0]],
                                   atol=1e-6)

    def test_independent_oblique_projection(self):
        def project(x, y):
            z = 1 + 0.001*x + 0.002*y
            return ((60 + 2*x + 0.7*y)/z, (430 + 0.1*x - y)/z)
        points = [project(*p) for p in [(0, 300), (200, 300), (200, 0), (0, 0)]]
        config = replace(self.setup, corners=points)
        pixels = np.array([[project(*p) for p in CHECKS]])
        actual = cv2.perspectiveTransform(pixels, config.matrix)
        np.testing.assert_allclose(actual[0], CHECKS, atol=0.001)

    def test_scale(self):
        view = overhead(self.frame, replace(self.setup, cm_per_px=2))
        self.assertEqual(view.shape[:2], (151, 101))
        np.testing.assert_array_equal(view, overhead(self.frame, self.setup)[::2, ::2])

    def test_saved_view_and_changed_resolution(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp)/"setup.json"
            self.setup.save(path)
            restored = Calibration.load(path)
            self.assertEqual(restored, self.setup)
            np.testing.assert_array_equal(overhead(self.frame, restored),
                                          overhead(self.frame, self.setup))
            with self.assertRaises(ValueError):
                overhead(self.frame[:-1], restored)
            path.write_text("{}")
            with self.assertRaises(ValueError):
                Calibration.load(path)

    def test_invalid_geometry(self):
        a, b, c, d = self.setup.corners
        for corners in [(a, c, b, d), (a, b, b, d), (d, c, b, a),
                        (a, b, c, (-1, 300)), (a, b, c), (a, b, (300, 80.001), d)]:
            with self.subTest(corners=corners), self.assertRaises(ValueError):
                replace(self.setup, corners=corners)
        with self.assertRaises(ValueError):
            estimate_homography([a, b, c, d], [(0, 0), (1, 0), (2, 0.00001), (3, 0)])

    def test_invalid_parameters(self):
        for kwargs in [dict(width_cm=-1), dict(length_cm=0), dict(cm_per_px=0),
                       dict(cm_per_px=1e-8), dict(width_cm=float("inf")),
                       dict(orientation="wrong"), dict(setup_id=" "), dict(image_size=(0, 0))]:
            with self.subTest(kwargs=kwargs), self.assertRaises(ValueError):
                replace(self.setup, **kwargs)
        with self.assertRaises(ValueError):
            warp_frame(self.frame, np.zeros((3, 3)), (200, 300), 1)
