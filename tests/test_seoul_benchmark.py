import unittest
import tempfile
from pathlib import Path

from cache_depth import check_manifest

from seoul_benchmark import benchmark, errors
from src.section import Section


class BenchmarkTests(unittest.TestCase):
    def test_count_missing_and_split(self):
        pred = Section(2., .1, 3., 10, False)
        fit = [(1, pred, 2.)]*10
        first = benchmark(fit+[(2, pred, 4.), (3, None, 9.)])
        second = benchmark(fit+[(2, pred, 8.), (3, None, 1.)])
        self.assertEqual(first["fit"], second["fit"])
        self.assertEqual(first["evaluation"]["missing"], 1)
        self.assertEqual(first["evaluation"]["baseline_all"]["n"], 2)
        self.assertEqual(first["evaluation"]["baseline_matched"]["n"], 1)
        self.assertEqual(first["evaluation"]["direct"]["mae_m"], 2.)
        self.assertIsNone(first["archive_3"]["direct"])
        self.assertEqual(first["diagnostics"]["missing"]["median_field_m"], 9.)
        self.assertEqual(first["diagnostics"]["interior"]["n"], 1)

    def test_signed_error(self):
        self.assertEqual(errors([-1, 1])["bias_m"], 0)
        self.assertEqual(errors([-1, 1])["rmse_m"], 1)
        self.assertIsNone(errors([]))

    def test_reordered_cache(self):
        with tempfile.TemporaryDirectory() as name:
            root = Path(name)
            csv_file = root/"pairs.csv"
            members = [f"archive,{i}.jpg" for i in range(514)]
            csv_file.write_text("archive,member\n"+"\n".join(members))
            check_manifest(root, csv_file)
            members.reverse()
            csv_file.write_text("archive,member\n"+"\n".join(members))
            with self.assertRaises(ValueError):
                check_manifest(root, csv_file)
