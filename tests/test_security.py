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

    def test_signed_route(self):
        from types import SimpleNamespace
        from src.channel import message, Receiver
        from src.security import generate
        key = generate(self.folder, "sender")
        receiver = Receiver(key.public_key(), "session", "chair", 1)
        def packet(seq=1, session="session", config="chair", at=10):
            return message(key, session, config, SimpleNamespace(number=seq, at=at), "passable")

        self.assertEqual(receiver.accept(packet(), 10.1), "passable")
        self.assertEqual(receiver.visible(11), "unavailable")
        changed = packet(2)
        changed["payload"]["status"] = "blocked"
        for bad in (packet(), packet(2, "old"), packet(2, config="other"),
                    packet(2, at=11), packet(2, at=9), changed):
            with self.assertRaises(ValueError):
                receiver.accept(bad, 10.2)
            self.assertEqual(receiver.visible(10.2), "unavailable")
        self.assertEqual(receiver.accept(packet(2), 10.3), "passable")

    def test_mutual_tls(self):
        import socket
        from concurrent.futures import ThreadPoolExecutor
        from src.channel import pair, context
        pair(self.folder)
        with ThreadPoolExecutor(1) as pool:
            a, b = socket.socketpair()
            a.settimeout(3)
            b.settimeout(3)
            server = pool.submit(context(self.folder, True).wrap_socket, a, server_side=True)
            with context(self.folder, False).wrap_socket(b, server_hostname="camera") as client:
                with server.result() as conn:
                    self.assertEqual(conn.version(), "TLSv1.3")
                    self.assertTrue(conn.getpeercert())
                    conn.sendall(b"ok")
                    self.assertEqual(client.recv(2), b"ok")

    def test_audit_integrity(self):
        from src.audit import Audit, check
        from src.security import generate
        key = generate(self.folder, "audit")
        audit = Audit(self.root, self.folder, "test", key)
        audit.append("passable")
        audit.append("closed")
        def verify():
            return check(self.root, audit.head, key.public_key())
        self.assertEqual(verify(), 2)
        data = audit.path.read_bytes()
        for changed in (data.replace(b"passable", b"blocked"), b"", data + data,
                        data.splitlines(keepends=True)[0]):
            audit.path.write_bytes(changed)
            with self.assertRaises(ValueError):
                verify()
        audit.path.write_bytes(data)
        audit.head.write_bytes(audit.head.read_bytes().replace(b'"count":2', b'"count":0'))
        with self.assertRaises(ValueError):
            verify()

    def test_simulated_camera_to_display(self):
        from secure_live import enrol, run
        from src.audit import check
        from src.security import public
        folder = self.root / "simulation"
        enrol(folder, dict(simulate=True, camera=0, width=70, margin=10, cell=5, extra_error=0), {})
        count = run(folder, {}, 2, True)
        self.assertGreater(count, 0)
        head, = (folder / "checkpoints").glob("*.checkpoint")
        self.assertGreaterEqual(check(folder / "events", head, public(folder, "audit")), count + 1)

    def test_silent_camera_withdraws_status(self):
        from types import SimpleNamespace
        from unittest.mock import Mock, patch
        from secure_live import monitor
        from src.channel import Receiver, message
        from src.security import generate, encode
        key = generate(self.folder, "camera")
        receiver = Receiver(key.public_key(), "id", "profile", 1)
        data = message(key, "id", "profile", SimpleNamespace(number=1, at=10), "passable")
        wire, audit = Mock(), Mock()
        wire.pending.side_effect = [True, False, True]
        wire.recv.side_effect = [encode(data) + b"\n", b""]
        with patch("secure_live.monotonic", side_effect=[10, 10.1, 11]), \
                patch("secure_live.select.select", return_value=([], [], [])):
            self.assertEqual(monitor(wire, receiver, audit, True), 1)
        self.assertIsNone(receiver.current)
        self.assertEqual([c.args[0] for c in audit.append.call_args_list], ["passable", "unavailable"])
