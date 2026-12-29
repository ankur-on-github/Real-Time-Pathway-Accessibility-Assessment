import unittest
import numpy as np
from src.path_assessment import _widest, _search
from src.obstacle_detection import _changes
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

    def test_path_and_tie_order_against_exhaustive_bfs(self):
        rng = np.random.default_rng(18)
        for shape in ((1, 1), (1, 10), (8, 1), (9, 13), (20, 18)):
            for _ in range(30):
                d = rng.integers(0, 8, shape).astype(np.float32)
                expected = ([], 0.)
                for radius in range(7, 0, -1):
                    path = _search(d, radius)
                    if path:
                        expected = (path, float(radius))
                        break
                self.assertEqual(_widest(d), expected)
                self.assertEqual(_widest(d, route=False), ([], expected[1]))

    def test_colour_thresholds_match_reference(self):
        rng = np.random.default_rng(18)
        a, b = rng.integers(0, 256, (2, 101, 133, 3), dtype=np.uint8)
        for x, y in ((a, b), (a[:, ::-1], b[:, ::-1]), (a, a), (a, b*0)):
            c, r = x[::8, ::8].mean(axis=2), y[::8, ::8].mean(axis=2)
            valid = (r > 35) & (r < 235)
            gain = float(np.clip(np.median(c[valid]/r[valid]), .85, 1.15)) if valid.any() else 1.
            delta = x.astype(np.float32) - y.astype(np.float32)*gain
            diff = np.abs(delta).max(axis=2)
            dark = (x.max(axis=2) < 16) | (y.max(axis=2) < 16)
            tint = np.ptp((x.astype(np.float32)+5)/(y.astype(np.float32)+5), axis=2)
            strong, ambiguous = _changes(x, y)
            np.testing.assert_equal(strong, (diff >= 42) & (np.ptp(delta, axis=2) >= 36)
                                    & (tint >= .18) & ~dark)
            np.testing.assert_equal(ambiguous, (diff >= 24) | dark)
