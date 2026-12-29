from contextlib import ExitStack
import json
from pathlib import Path
import secrets
import tempfile
import time
import unittest
import zipfile

from phone_kit import build
from src.live_guard import enrol, LiveGuard
from src.phone import Display, connect, initialise, watch
from src.phone_link import Link, address
from src.security import digest, encode, manifest


class PhoneTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.folder = self.root / "laptop"
        self.home = self.root / "android"
        self.cert = self.root / "phone.crt"
        enrol(self.folder, dict(simulate=True, camera=0, width=70, margin=10, cell=5, extra_error=0), {})
        initialise(self.home, self.cert)
        build(self.folder, self.root / "receiver.pyz")
        with zipfile.ZipFile(self.root / "receiver.pyz") as apk:
            self.assertEqual(set(apk.namelist()), {"__main__.py", "trust.json", "src/__init__.py",
                                                   "src/security.py", "src/channel.py", "src/phone.py"})
            self.trust = json.loads(apk.read("trust.json"))
            self.assertEqual(set(self.trust), {"camera", "config", "route", "simulation"})
        config = digest(encode(manifest(self.folder)))
        stack = ExitStack()
        self.addCleanup(stack.close)
        self.guard = stack.enter_context(LiveGuard(self.folder, config, 1))
        self.link = stack.enter_context(Link(self.folder, self.guard, "127.0.0.1", 0, self.cert))

    def publish(self, age=0):
        self.link.update(dict(session=self.guard.session, capture=time.monotonic() - age, status="passable"))

    def test_tls_delivery_and_withdrawal(self):
        self.publish()
        seen = []
        def render(status, simulated, count):
            self.assertTrue(simulated)
            seen.append(status)
            if count == 1:
                self.link.update(None)
            elif count == 2 and not self.link.stop.is_set():
                self.link.stop.set()
        with connect(self.home, self.trust, "127.0.0.1", self.link.port) as wire:
            self.assertEqual(wire.version(), "TLSv1.3")
            watch(wire, self.trust, render)
        self.assertEqual(seen[0], "passable")
        self.assertEqual(seen[-1], "unavailable")

    def test_unpaired_phone_gets_no_guidance(self):
        other = self.root / "other"
        initialise(other, self.root / "other.crt")
        with self.assertRaises(OSError):
            with connect(other, self.trust, "127.0.0.1", self.link.port) as wire:
                wire.sendall(secrets.token_hex(24).encode() + b"\n")
                if not wire.recv(1):
                    raise ConnectionAbortedError

    def test_expiry_session_and_replay(self):
        view = Display(self.trust)
        self.publish()
        packet = self.link.response("a", 1)
        self.assertEqual(view.accept(packet, "a", 0, .05), "passable")
        with self.assertRaises(ValueError):
            view.accept(packet, "a", 0, .1)
        self.assertEqual(view.state, "unavailable")
        with self.assertRaises(ValueError):
            view.accept(self.link.response("wrong", 2), "b", 0, .1)
        self.assertEqual(view.accept(self.link.response("b", 2), "b", 0, 1.01), "unavailable")
        self.publish(age=2)
        self.assertEqual(view.accept(self.link.response("c", 3), "c", 0, 0), "unavailable")
        self.guard.restart()
        with self.assertRaises(ValueError):
            view.accept(self.link.response("d", 4), "d", 0, 0)

    def test_near_expiry_cannot_flash_back_on_screen(self):
        view = Display(self.trust)
        self.publish()
        self.assertEqual(view.accept(self.link.response("a", 1), "a", 0, .01), "passable")
        self.publish(age=.90)
        self.assertEqual(view.accept(self.link.response("b", 2), "b", 0, .01), "unavailable")
        self.assertEqual(view.accept(self.link.response("c", 3), "c", 0, .01), "unavailable")
        self.publish()
        self.assertEqual(view.accept(self.link.response("d", 4), "d", 0, .01), "passable")

    def test_signature_profile_and_binding(self):
        self.publish()
        packet = self.link.response("a", 1)
        with self.assertRaises(ValueError):
            Display(dict(self.trust, config="different")).accept(packet, "a", 0, .1)
        packet["payload"]["status"] = "blocked"
        with self.assertRaises(ValueError):
            Display(self.trust).accept(packet, "a", 0, .1)
        for host in ("0.0.0.0", "224.0.0.1", "8.8.8.8"):
            with self.assertRaises(ValueError):
                address(host)
        self.assertEqual(address("192.168.1.5"), "192.168.1.5")
