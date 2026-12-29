import unittest

from replay_experiment import pairs


class ReplayTests(unittest.TestCase):
    def test_pairs_and_routes(self):
        data = pairs()
        self.assertEqual(len(data), 80)
        for left, right in data:
            self.assertEqual(left["id"][:-1], right["id"][:-1])
            for item in (left, right):
                self.assertEqual(bool(item["route"]), item["connected"] == "passable")
                if item["hidden"] == "True":
                    self.assertTrue(all(band[-1] == 2 for band in item["bands"]))
        wall, central = data[8]
        self.assertEqual(wall["total"], central["total"])
        self.assertEqual((wall["connected"], central["connected"]), ("passable", "blocked"))
