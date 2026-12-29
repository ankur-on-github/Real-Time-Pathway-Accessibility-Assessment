"""Synthetic checks of the tape comparison workflow, without field claims."""

import tempfile
from pathlib import Path
import unittest

from calibrate import fixture
from validate_scale import check_span, save_results


class ScaleTests(unittest.TestCase):
    def test_six_spans_and_report(self):
        image, setup = fixture()
        rows = []
        for y in (20, 60, 120, 160, 220, 260):
            rows.append(check_span(setup, rows, (10,y), (90,y), 85 if y < 260 else 91))
        self.assertTrue(rows[0]["within_target"])
        self.assertFalse(rows[-1]["within_target"])
        with tempfile.TemporaryDirectory() as tmp:
            summary, out = save_results(Path(tmp), setup, rows, image)
            self.assertIn("Recheck setup", summary)
            self.assertIn("6.00 cm", summary)
            self.assertEqual(len((out/"spans.csv").read_text().splitlines()), 7)

    def test_invalid_checks(self):
        image, setup = fixture()
        row = check_span(setup, [], (10,20), (90,20), 80)
        for a,b,value in [((90,20),(10,20),80), ((1,150),(20,150),19),
                          ((0,0),(10,1),10), ((1,1),(1,1),1), ((2,2),(5,2),0)]:
            with self.assertRaises(ValueError):
                check_span(setup, [row], a, b, value)
        with self.assertRaises(ValueError):
            save_results(None, setup, [row], image)
