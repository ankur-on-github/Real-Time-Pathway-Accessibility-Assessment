import unittest
from profile_vision import check, measure


class ProfileTests(unittest.TestCase):
    def test_output_check_ignores_speed_only(self):
        row = measure(lambda a: {"points": [a]}, [(1,), (2,)], 2)
        base = {"route": row}
        check({"route": dict(row, median_ms=0)}, base)
        for changed in [dict(row, runs=1), dict(row, sha256="changed")]:
            with self.assertRaises(ValueError):
                check({"route": changed}, base)

    def test_unstable_result_fails(self):
        seq = iter([1, 2, 3])
        with self.assertRaises(ValueError):
            measure(lambda: {"value": next(seq)}, [()], 2)
