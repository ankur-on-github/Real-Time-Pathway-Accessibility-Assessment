import unittest
from outdoor_width import evaluate


class WidthTests(unittest.TestCase):
    def test_matched_and_separate(self):
        rows = [dict(archive=1, raw=2., fused=2., interior=2., field=1.5) for _ in range(60)]
        test = dict(archive=2, raw=2., fused=2., interior=2., field=3.)
        rows.extend([test, dict(test, interior=None)])
        result = evaluate(rows)
        self.assertEqual(result["common"], 1)
        self.assertEqual(result["interior"]["decisions"]["90"]["missing"], 1)
        self.assertEqual(result["raw"]["radius_m"], .5)
        test["field"] = 1.
        self.assertEqual(evaluate(rows)["raw"]["radius_m"], .5)
