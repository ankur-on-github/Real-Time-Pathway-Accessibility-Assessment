import unittest
from scale_decisions import evaluate


class ScaleDecisionTests(unittest.TestCase):
    def test_holdout(self):
        rows = [dict(archive=1, plane=2., unit=1., field=2.) for _ in range(60)]
        rows.extend([dict(archive=2, plane=2., unit=1., field=.5),
                     dict(archive=3, plane=None, unit=None, field=3.)])
        result = evaluate(rows)["1.5"]
        self.assertEqual(result["radius_m"], .5)
        self.assertEqual(result["thresholds"]["90"]["false_above"], 1)
        self.assertEqual(result["thresholds"]["90"]["missing"], 1)
        rows[-2]["field"] = 8.
        self.assertEqual(evaluate(rows)["1.5"]["radius_m"], .5)

    def test_published(self):
        from scale_report import ROOT, render
        folder = ROOT/"docs/m15"
        self.assertEqual(render(folder), (folder/"report.md").read_text(encoding="utf8"))
