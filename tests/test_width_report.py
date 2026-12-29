from pathlib import Path
import unittest

from width_report import check, decision, render


class DecisionTests(unittest.TestCase):
    def test_boundaries(self):
        self.assertEqual(decision(1.5, .5, 1.), "uncertain")
        self.assertEqual(decision(.5, .5, 1.), "uncertain")
        self.assertEqual(decision(None, .5, 1.), "missing")
        rows = [dict(field=.7, m=1.4), dict(field=1., m=None), dict(field=1., m=.3)]
        r = check(rows, "m", .1, .9)
        self.assertEqual((r["false_above"], r["false_below"], r["missing"]), (1, 1, 1))

    def test_published_report(self):
        root = Path(__file__).resolve().parents[1]/"docs/m14"
        self.assertEqual(render(root), (root/"report.md").read_text(encoding="utf8"))
