import csv
import io
from pathlib import Path
import tempfile
import unittest
import zipfile

from PIL import Image

try:
    import requests
except ImportError:
    requests = None


@unittest.skipUnless(requests, "Optional dataset dependencies")
class SeoulTests(unittest.TestCase):
    def test_reconcile_extensions_and_reject_duplicates(self):
        from acquire import check_seoul
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            data = io.BytesIO()
            Image.new("RGB", (80,60)).save(data, format="JPEG")
            header = "filename,width_px,height_px,width"
            rows = [f"IMG_{i}.HEIC,80,60,1.7" for i in range(1,4)]
            path = folder/"summary_attributes.csv"
            path.write_text(chr(10).join([header]+rows), encoding="utf-8-sig")
            for i in range(1,4):
                with zipfile.ZipFile(folder/f"imagery_{i}.zip", "w") as z:
                    z.writestr(f"IMG_{i}.jpg", data.getvalue())
                    z.writestr(f"__MACOSX/._IMG_{i}.jpg", b"skip")
            check_seoul(folder, expected=3)
            from segment import seoul_frame
            self.assertEqual(seoul_frame(1, folder).shape, (60,80,3))
            with self.assertRaises(ValueError):
                seoul_frame(0, folder)
            with (folder/"pairs.csv").open() as f:
                self.assertEqual(len(list(csv.DictReader(f))), 3)
            path.write_text(chr(10).join([header]+rows+[rows[0]]))
            with self.assertRaises(ValueError):
                check_seoul(folder, expected=4)
