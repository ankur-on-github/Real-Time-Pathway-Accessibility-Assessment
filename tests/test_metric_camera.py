import unittest
import numpy as np

from src.metric_camera import ground_points, ground_normal


class CameraTests(unittest.TestCase):
    k = np.array([[400., 0, 320], [0, 400, 240], [0, 0, 1]])

    def test_height_and_tilt(self):
        for pitch, roll in ((0, 0), (12, 4), (32, -8)):
            n = ground_normal(pitch, roll)
            x, z = np.array([-.6, .6]), np.array([3., 3.])
            points = np.column_stack((x, (1.5-n[0]*x-n[2]*z)/n[1], z))
            uv = (points@self.k.T)[:, :2]/z[:, None]
            np.testing.assert_allclose(ground_points(uv, self.k, n, 1.5), points)
            np.testing.assert_allclose(ground_points(uv, self.k, n, 1.8), 1.2*points)

    def test_horizon(self):
        for y in (239, 240):
            with self.assertRaises(ValueError):
                ground_points([[100, y]], self.k, ground_normal(0), 1.5)
