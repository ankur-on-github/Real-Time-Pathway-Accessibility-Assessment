import unittest
import numpy as np
from src.ground_plane import plane_width


class PlaneTests(unittest.TestCase):
    def test_known_ground(self):
        y = np.arange(200)[:, None]
        z = np.broadcast_to(1/(.25+(y+.5-100)/200), (200, 180)).copy()
        mask = np.zeros_like(z, dtype=bool)
        mask[100:, 40:140] = True
        z[110::8] *= 3
        # Median sampled row is y=140. Endpoints are 100 pixels apart.
        self.assertAlmostEqual(plane_width(z, mask, 200), .5/(.25+40.5/200), places=3)

    def test_invalid_or_sparse(self):
        z = np.ones((200, 180))
        self.assertIsNone(plane_width(z, z*0, 200))
        self.assertIsNone(plane_width(z, z, 200))
        with self.assertRaises(ValueError):
            plane_width(z, z, -1)
