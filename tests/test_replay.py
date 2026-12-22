"""Exercise the saved video as well as its decision log."""

import csv
from pathlib import Path
import tempfile
import unittest
from unittest.mock import Mock

import cv2
import numpy as np

from map_ground import fixture, move_box
from replay import evaluate, frames, replay, simulate


class ReplayTests(unittest.TestCase):
    def test_box_does_not_move_ground(self):
        edge, ref, *_ = fixture("Edge box")
        np.testing.assert_array_equal(move_box(edge, ref, 90), fixture("Centre box")[0])

    def test_recording_round_trip(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            video, ref, setup = simulate(folder)
            result = replay(video, ref, setup, folder, drops=(5,))
            with (folder/"frames.csv").open() as f:
                rows = list(csv.DictReader(f))
            with (folder/"transitions.csv").open() as f:
                events = list(csv.DictReader(f))
            self.assertEqual([(int(r["slot"]), r["cause"]) for r in events], [
                (0, "clearance"), (5, "dropped_frame"), (6, "clearance"),
                (11, "measurement"), (12, "insufficient_width"), (22, "measurement"),
                (23, "clearance"), (30, "hidden_camera"), (34, "clearance")])
            self.assertEqual(len(rows), 40)
            cap = cv2.VideoCapture(str(result))
            try:
                self.assertEqual(cap.get(cv2.CAP_PROP_FPS), 4)
                for i, row in enumerate(rows):
                    self.assertEqual(float(row["time_s"]), i/4)
                    self.assertGreaterEqual(float(row["processing_ms"]), 0)
                    self.assertTrue(row["reason"])
                    ok, frame = cap.read()
                    self.assertTrue(ok)
                    expected = i < 5 or 6 <= i < 11 or 23 <= i < 30 or i >= 34
                    self.assertEqual(row["status"] == "passable", expected)
                    self.assertEqual(row["route_shown"], str(expected))
                    if 12 <= i < 22:
                        self.assertEqual(row["status"], "blocked")
                    elif not expected:
                        self.assertEqual(row["status"], "uncertain")
                    # Allow for lossy MP4 encoding, excluding the green status text.
                    green = cv2.inRange(frame[110:460, 35:783], (65, 95, 0), (125, 145, 30))
                    self.assertEqual(cv2.countNonZero(green) > 100, expected, i)
                self.assertFalse(cap.read()[0])
            finally:
                cap.release()

    def test_decoder_gaps_and_early_end(self):
        cap = Mock()
        image = np.zeros((4, 4, 3), np.uint8)
        cap.read.side_effect = [(True, image)]*4 + [(False, None)]
        cap.get.side_effect = [6, 0, 250, 750, 750]
        slots = list(frames(cap, 4, ()))
        self.assertEqual([item[-1] for item in slots],
                         [None, None, "timestamp_gap", None, "stale_timestamp", "decode_failure"])
        for slot, _, _, frame, fault in slots:
            if fault:
                self.assertIsNone(frame)
                decision, _ = evaluate(frame, fault, image, None, str(slot))
                self.assertEqual(decision["status"], "uncertain")
                self.assertFalse(decision["route_xy_cm"])

    def test_invalid_camera_view(self):
        ref = np.zeros((32, 32, 3), np.uint8)
        for image, cause in [(ref[:16], "resolution_change"), (ref+128, "hidden_camera"),
                             (ref+255, "hidden_camera")]:
            decision, _ = evaluate(image, None, ref, None, "test")
            self.assertEqual(decision["cause"], cause)
            self.assertIsNone(decision["bottleneck_xy_cm"])
            self.assertFalse(decision["route_camera_px"])
