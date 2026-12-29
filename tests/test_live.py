import unittest
from unittest.mock import patch

import numpy as np

from live import SimulatedCamera, Recovery, Alignment, Camera, Sample, diagnostic, stale


class LiveTests(unittest.TestCase):
    def setUp(self):
        rng = np.random.default_rng(2026)
        self.ref = rng.integers(40, 210, (240,320,3), dtype=np.uint8)

    def test_pause_and_recheck(self):
        session = diagnostic(self.ref, dict(cell=5))
        moved = np.roll(self.ref, 8, axis=1)
        for number, image in enumerate([self.ref, moved, self.ref*0, self.ref[:80], self.ref]):
            reason, page = session.process(Sample(number, 0, image))
            if number in (0, 4):
                self.assertIsNone(reason)
                self.assertEqual(page.shape, (600,1120,3))
            else:
                self.assertTrue(reason)
                self.assertIsNone(page)

    def test_unreliable_background(self):
        self.assertTrue(Alignment(self.ref*0).check(self.ref))

    def test_recovery_requires_three_consecutive_matches(self):
        guard = Recovery()
        for issue in [None, None, "lost", None, None]:
            self.assertTrue(guard.check(issue))
        self.assertFalse(guard.check(None))

    def test_synthetic_stream_is_stationary(self):
        camera = SimulatedCamera(0, None)
        camera.thread.start()
        try:
            import time
            deadline = time.monotonic()+2
            while camera.latest is None and time.monotonic() < deadline:
                time.sleep(.01)
            self.assertIsNotNone(camera.latest)
            self.assertIsNone(Alignment(camera.reference).check(camera.latest.rgb))
        finally:
            camera.close()

    def test_timeout(self):
        self.assertTrue(stale(None, 1))
        sample = Sample(5, 10, self.ref)
        self.assertFalse(stale(sample, 10.9))
        self.assertTrue(stale(sample, 11))

    @patch("live.cv2.VideoCapture")
    def test_duplicate_frames_do_not_refresh_time(self, open_camera):
        camera = Camera(0, None)
        cap = open_camera.return_value
        def source():
            yield True, self.ref
            yield True, self.ref
            self.assertEqual(camera.latest.number, 1)
            yield True, self.ref+1
            self.assertEqual(camera.latest.number, 2)
            yield False, None
        cap.read.side_effect = source()
        camera.capture()
        self.assertIsNone(camera.latest)
        cap.release.assert_called_once()
