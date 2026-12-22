import unittest

from src.benchmark import summarize


class BenchmarkTests(unittest.TestCase):
    def test_insufficient_samples(self):
        report = summarize([], 60)
        self.assertIsNone(report["delay_ms"])
        self.assertFalse(report["target_met"])

    def test_duration_rate_and_delay(self):
        sample = dict(queue_ms=10, alignment_ms=10, mapping_ms=50, route_ms=20,
                      render_ms=5, delay_ms=120, expired=False)
        rows = [sample]*120
        self.assertTrue(summarize(rows, 60)["target_met"])
        self.assertFalse(summarize(rows, 30)["target_met"])
        self.assertFalse(summarize(rows[:-1], 60)["target_met"])
        rows[-1] = dict(sample, expired=True)
        self.assertFalse(summarize(rows, 60)["target_met"])
        self.assertFalse(summarize([dict(sample, delay_ms=1000)]*120, 60)["target_met"])
