import unittest

from width_calibration import fit, positive, predict


class ScaleTests(unittest.TestCase):
    def test_independent_subsets(self):
        rows = [dict(archive=1, field=2., raw=1., guided=1., plane=1.) for _ in range(60)]
        rows.append(dict(archive=2, field=5., raw=3., guided=4., plane=5.))
        original = fit(rows)
        rows[-1]["field"] = 500
        self.assertEqual(fit(rows), original)
        for row in rows[2:60:3]:
            row["field"] = 3.
        model = fit(rows)["plane_scaled"]
        self.assertEqual(model["factor"], 2.)
        self.assertEqual(model["radius_m"], 1.)
        self.assertIsNone(predict({"plane": None}, model))

    def test_bad_width(self):
        for value in ("inf", "-1", "nan", "0"):
            with self.assertRaises(ValueError):
                positive(value)
