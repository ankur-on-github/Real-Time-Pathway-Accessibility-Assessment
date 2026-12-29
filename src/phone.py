"""Small Termux receiver. This module and its public trust data ship in a zipapp."""
import argparse
import json
from pathlib import Path
import secrets
import socket
import ssl
import time
import zipfile
import sys

from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PublicKey

from .channel import identity
from .security import digest, verify

PURPOSE = "phone-status-v1"
DISPLAY_RESERVE = .15  # Avoid re-showing a nearly expired decision between polls.
STATES = ("passable", "uncertain", "blocked", "unavailable")


def now():
    # Android suspend time must count towards expiry.
    if hasattr(time, "CLOCK_BOOTTIME"):
        return time.clock_gettime(time.CLOCK_BOOTTIME)
    return time.monotonic()


def initialise(home, export):
    home.mkdir(mode=0o700, parents=True, exist_ok=True)
    if not (home / "phone.pem").exists():
        identity(home, "phone")
    cert = (home / "phone.crt").read_bytes()
    export.write_bytes(cert)
    print("Public phone certificate", export, "\nSHA-256", digest(cert))


def connect(home, trust, host, port):
    ctx = ssl.SSLContext(ssl.PROTOCOL_TLS_CLIENT)
    ctx.minimum_version = ssl.TLSVersion.TLSv1_3
    ctx.load_verify_locations(cadata=trust["camera"])
    ctx.load_cert_chain(str(home / "phone.crt"), str(home / "phone.pem"))
    sock = socket.create_connection((host, port), timeout=5)
    try:
        return ctx.wrap_socket(sock, server_hostname="camera")
    except Exception:
        sock.close()
        raise


class Display:
    def __init__(self, trust):
        self.key = Ed25519PublicKey.from_public_bytes(bytes.fromhex(trust["route"]))
        self.config = trust["config"]
        self.session = None
        self.last = 0
        self.deadline = 0
        self.state = "unavailable"

    def accept(self, packet, challenge, started, received):
        self.state = "unavailable"
        data = verify(self.key, PURPOSE, packet)
        if (data["challenge"] != challenge or data["config"] != self.config
                or self.session is not None and self.session != data["session"]
                or type(data["seq"]) is not int or data["seq"] <= self.last
                or type(data["ttl_ms"]) is not int or not 0 <= data["ttl_ms"] <= 1000
                or data["status"] not in STATES):
            raise ValueError("Invalid device, profile or decision")
        self.session, self.last = data["session"], data["seq"]
        # Entire round trip counts against the remaining laptop capture budget.
        self.deadline = started + data["ttl_ms"] / 1000
        if started <= received and self.deadline - received >= DISPLAY_RESERVE:
            self.state = data["status"]
        return self.state


def show(status, simulation, count):
    label = "NO VERIFIED GUIDANCE" if status == "unavailable" else status.upper()
    colour = {"passable": 36, "blocked": 31, "uncertain": 33}.get(status, 37)
    mode = "SIMULATION" if simulation else "FIXED CAMERA"
    print(f"\033[2J\033[HPATHWAY   /   {mode}\n\n\033[1;{colour}m{label}\033[0m\n\n"
          f"Verified replies   {count}\nResearch only   /   Ctrl+C to close", flush=True)


def watch(wire, trust, render=show):
    view = Display(trust)
    previous = None
    try:
        while True:
            start = now()
            if view.state != "unavailable" and view.deadline - start < DISPLAY_RESERVE:
                view.state = "unavailable"
                render(view.state, trust["simulation"], view.last)
                previous = view.state
            limit = start + .8 if view.state == "unavailable" else min(start + .5, view.deadline)
            challenge = secrets.token_hex(24)
            wire.settimeout(limit - start)
            wire.sendall(challenge.encode("ascii") + b"\n")
            line = bytearray()
            while not line.endswith(b"\n"):
                remaining = limit - now()
                if remaining <= 0:
                    raise TimeoutError("Decision expired")
                wire.settimeout(remaining)
                chunk = wire.recv(2049 - len(line))
                if not chunk:
                    if line:
                        raise ValueError("Incomplete status reply")
                    return view.last
                line.extend(chunk)
                if len(line) > 2048:
                    raise ValueError("Oversized status reply")
            state = view.accept(json.loads(line), challenge, start, now())
            if state != previous or view.last % 5 == 0:
                render(state, trust["simulation"], view.last)
            previous = state
            wait = .10 if state == "unavailable" else min(.10, max(0, view.deadline - now()))
            time.sleep(wait)
    except (ConnectionAbortedError, ConnectionResetError, BrokenPipeError):
        if not view.last:
            raise
        return view.last
    finally:
        render("unavailable", trust["simulation"], view.last)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("host", help="init or the laptop's private IPv4 address")
    parser.add_argument("--port", type=int, default=8443)
    args = parser.parse_args()
    home = Path.home() / ".pathway-phone"
    if args.host == "init":
        initialise(home, Path("phone.crt"))
        return
    with zipfile.ZipFile(sys.argv[0]) as archive:
        trust = json.loads(archive.read("trust.json"))
    try:
        with connect(home, trust, args.host, args.port) as wire:
            watch(wire, trust)
    except KeyboardInterrupt:
        pass
    except (OSError, ValueError) as exc:
        parser.error(f"No verified guidance. {exc}")
