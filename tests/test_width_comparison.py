import unittest

from width_comparison import predictions, score


class ComparisonTests(unittest.TestCase):
    def test_different_denominators(self):
        rows = [dict(field=1., raw=a, plane_scaled=b, guided=c)
                for a, b, c in [(2., 1., 2.), (None, 1., 3.), (1., 2., None)]]
        result = score(rows, ("raw", "plane_scaled", "guided"))
        self.assertEqual(result["common_n"], 1)
        self.assertEqual(result["paired_n"], 2)
        self.assertEqual(result["available"]["plane_scaled"]["n"], 3)
        self.assertEqual(result["improved"], 1)
        self.assertEqual(result["worse"], 1)

    def test_holdout_only(self):
        rows = [dict(index=i, archive=i, field=2., raw=1.) for i in (1, 2, 3)]
        models = dict(raw=dict(source="raw", factor=1.))
        self.assertEqual([r["index"] for r in predictions(rows, models)], [2, 3])
