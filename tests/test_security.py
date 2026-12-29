import json
from pathlib import Path
import tempfile
import unittest

from src.security import approve, checked_inputs, manifest


class SecurityTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.folder = self.root / "pair"
        self.paths = {k: self.root / k for k in ("model", "setup", "empty")}
        for name, path in self.paths.items():
            path.write_bytes(name.encode())
        approve(self.folder, {"width": 70}, self.paths)

    def test_snapshot(self):
        _, data = checked_inputs(self.folder, self.paths)
        for name, path in self.paths.items():
            path.write_bytes(b"changed")
            self.assertEqual(data[name], name.encode())
            with self.assertRaises(ValueError):
                checked_inputs(self.folder, self.paths)
            path.write_bytes(name.encode())
        with self.assertRaises(ValueError):
            checked_inputs(self.folder, {})

    def test_changed_profile(self):
        path = self.folder / "manifest.json"
        record = json.loads(path.read_bytes())
        record["payload"]["profile"]["width"] = 99
        path.write_text(json.dumps(record))
        with self.assertRaises(ValueError):
            manifest(self.folder)
