"""Mandatory local verification for the full camera and overhead viewer."""
from concurrent.futures import ThreadPoolExecutor
from contextlib import ExitStack
from dataclasses import asdict
import json
from pathlib import Path
import secrets
import socket
from time import monotonic

from .audit import Audit, check
from .channel import context, message, pair, Receiver
from .security import approve, checked_inputs, digest, encode, generate, private, public, sign, verify


def enrol(folder, profile, paths):
    approve(folder, profile, paths)
    pair(folder)
    generate(folder, "audit")
    for sub in ("events", "checkpoints"):
        (folder / sub).mkdir(mode=0o700)


def prepare(args):
    files = {name: getattr(args, name) for name in ("setup", "empty", "model")
             if getattr(args, name)}
    # Only built-in synthetic scenes and no-guidance camera diagnostics bootstrap.
    builtin = not files and args.folder is None
    folder = args.folder or Path.home() / (
        ".pathway-simulation" if builtin and args.simulate else
        ".pathway-diagnostic" if builtin else ".pathway-secure")
    folder = folder.resolve()
    if folder.is_relative_to(Path(__file__).resolve().parents[1]):
        raise ValueError("Keep the private pairing folder outside the repository.")
    if builtin and not folder.exists():
        enrol(folder, dict(simulate=args.simulate, camera=0, width=70, margin=10,
                           cell=5, extra_error=0), {})
    if not folder.is_dir():
        raise ValueError("Pair the trusted inputs first with python main.py pair.")
    approved, data = checked_inputs(folder, files)
    profile = approved["profile"]
    if profile["simulate"] != args.simulate:
        raise ValueError("Wrong camera mode for this pairing.")
    for name in ("width", "margin", "cell", "extra_error", "camera", "change_only"):
        expected = profile.get(name, False)
        requested = getattr(args, name)
        if requested is not None and requested != expected:
            raise ValueError(f"{name} differs from the signed profile. Pair a new configuration.")
        setattr(args, name, expected)
    return folder, digest(encode(approved)), data


class LiveGuard:
    """The viewer keeps pixels local. Only a signed decision and digest cross TLS."""
    def __init__(self, folder, config, max_age):
        self.resources = ExitStack()
        self.folder = folder
        self.base = self.config = config
        self.max_age = max_age
        self.signer = private(folder, "route")
        self.verifier = public(folder, "route")
        self.audit_key = public(folder, "audit")
        self.restart()
        self.audit = Audit(folder / "events", folder / "checkpoints",
                           self.session, private(folder, "audit"))

    def approve_calibration(self, setup, reference):
        # Explicit Enter approval of a newly measured, session-only reference.
        payload = [self.base, asdict(setup), digest(reference)]
        approval = sign(self.signer, "calibration-v1", payload)
        self.config = digest(encode(verify(self.verifier, "calibration-v1", approval)))
        self.restart()

    def restart(self):
        self.session = secrets.token_hex(32)
        self.receiver = Receiver(self.verifier, self.session, self.config, self.max_age)

    def __enter__(self):
        with ExitStack() as stack:
            a, b = socket.socketpair()
            for sock in (a, b):
                stack.enter_context(sock)
                sock.settimeout(2)
            server = context(self.folder, True)
            client = context(self.folder, False)
            with ThreadPoolExecutor(1) as pool:
                task = pool.submit(server.wrap_socket, a, server_side=True)
                self.rx = stack.enter_context(client.wrap_socket(b, server_hostname="camera"))
                self.tx = stack.enter_context(task.result())
            self.reader = stack.enter_context(self.rx.makefile("rb"))
            self.resources = stack.pop_all()
        print("Mutual TLS established |", self.rx.version(), "| Signed profile verified", flush=True)
        return self

    def __exit__(self, exc_type, *_):
        self.resources.close()
        if exc_type:
            self.audit.append("rejected")
        self.audit.append("closed")
        count = check(self.folder / "events", self.audit.head, self.audit_key)
        print("Verified audit events", count, flush=True)

    def process(self, session, sample, timings):
        status = {}
        reason, page = session.process(sample, timings, outcome=status)
        if reason or monotonic() - sample.at >= self.max_age:
            self.audit.append("unavailable")
            return reason, None, None
        packet = message(self.signer, self.session, self.config, sample, status["status"],
                         preview=digest(page))
        self.tx.sendall(encode(packet) + b"\n")
        line = self.reader.readline(2049)
        if len(line) > 2048 or not line.endswith(b"\n"):
            raise ValueError("Incomplete signed preview")
        return None, page, json.loads(line)

    def accept(self, sample, page, packet):
        status = self.receiver.accept(packet, monotonic(), preview=digest(page))
        if self.receiver.last != sample.number or self.receiver.current["capture"] != sample.at:
            raise ValueError("Wrong preview frame")
        self.audit.append(status)
        return self.receiver.visible(monotonic())
