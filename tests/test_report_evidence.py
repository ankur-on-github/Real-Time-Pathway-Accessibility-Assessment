from pathlib import Path
import unittest

from report_evidence import render


class ReportTests(unittest.TestCase):
    def test_published(self):
        folder = Path(__file__).resolve().parents[1]/"docs/m13"
        self.assertEqual(render(folder), (folder/"comparison.md").read_text(encoding="utf8"))
