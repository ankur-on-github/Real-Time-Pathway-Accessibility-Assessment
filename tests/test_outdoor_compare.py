import unittest
import numpy as np
from outdoor_compare import auc, connected, features, select, confusion


class ComparisonTests(unittest.TestCase):
    def test_disconnected(self):
        band = np.zeros((10, 12), bool)
        band[:5, :6] = True
        band[5:, 6:] = True
        self.assertEqual(connected(band), 0.)
        self.assertGreater(connected(~np.zeros_like(band)), 0.)

    def test_split(self):
        mask = np.ones((100, 100), bool)
        mask[:, 40:60] = False
        values = features(mask, np.ones_like(mask, dtype=float))
        self.assertEqual(values["total"], .8)
        self.assertEqual(values["depth"], .4)

    def test_tie(self):
        rows = [dict(label=l, x=.2) for l in ("constrained", "clear")]
        self.assertEqual(auc(rows, "x"), .5)
        t = select(rows, "x")
        self.assertGreater(t, .2)
        self.assertEqual(confusion(rows, "x", t)["false_clear"], 0)
        self.assertIsNone(confusion(rows[:1], "x", t)["balanced_accuracy"])
        with self.assertRaises(ValueError):
            select(rows[:1], "x")

    def test_report(self):
        from outdoor_report import ROOT, render
        directory = ROOT/"docs/m16"
        self.assertEqual(render(directory), (directory/"report.md").read_text(encoding="utf8"))
