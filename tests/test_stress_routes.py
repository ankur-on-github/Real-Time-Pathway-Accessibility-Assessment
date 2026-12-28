import unittest

from stress_routes import noisy, score


class StressTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows = list(noisy())

    def test_nominal_and_invalid_bounds(self):
        self.assertEqual(len(self.rows), 352)
        valid = [r for r in self.rows if r["group"] != "misreported"]
        final = score(valid)["combined"]
        self.assertEqual(final["false_clear"], 0)
        self.assertEqual(final["false_block"], 0)
        self.assertGreater(score(self.rows)["combined"]["false_clear"], 0)

    def test_no_reveal_without_view(self):
        for row in self.rows:
            if not row["hidden"]:
                self.assertEqual(row["original"], row["reveal"])
                self.assertEqual(row["adaptive"], row["combined"])
