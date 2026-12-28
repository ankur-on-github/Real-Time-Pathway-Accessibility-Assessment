import csv
import unittest
from pathlib import Path

from score_experiment import paired, report


class ScoreTests(unittest.TestCase):
    def test_withheld(self):
        rows = [dict(reference="blocked", local="passable", connected=status)
                for status in ("blocked", "uncertain", "passable", "unassessable")]
        self.assertEqual(paired(rows, "local"), [2, 2, 1, 1, 0, 1])

    def test_archived(self):
        root = Path(__file__).resolve().parents[1]/"docs/m12"
        with (root/"cases.csv").open(encoding="utf8") as file:
            rows = list(csv.DictReader(file))
        self.assertEqual(report(rows), (root/"scores.md").read_text(encoding="utf8"))
        with self.assertRaises(ValueError):
            report(rows[:-1])
