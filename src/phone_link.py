"""Single paired Android display. Never bind a wildcard interface."""
import ipaddress
import socket
import ssl
from threading import Event, Thread
from time import monotonic

from cryptography import x509
from cryptography.hazmat.primitives.serialization import Encoding

from .phone import PURPOSE, STATES
from .security import digest, encode, sign


def address(value):
    ip = ipaddress.IPv4Address(value)
    if not (ip.is_loopback or any(ip in ipaddress.ip_network(block) for block in
                                  ("10.0.0.0/8", "172.16.0.0/12", "192.168.0.0/16"))):
        raise ValueError("Choose a specific private Wi-Fi or loopback address.")
    return str(ip)


class Link:
    def __init__(self, folder, guard, host, port, phone_cert):
        self.guard = guard
        self.latest = None
        self.stop = Event()
        self.ctx = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
        self.ctx.minimum_version = ssl.TLSVersion.TLSv1_3
        self.ctx.verify_mode = ssl.CERT_REQUIRED
        cert = phone_cert.read_bytes()
        self.peer = x509.load_pem_x509_certificate(cert).public_bytes(Encoding.DER)
        self.ctx.load_verify_locations(cadata=cert.decode("ascii"))
        self.ctx.load_cert_chain(str(folder / "camera.crt"), str(folder / "camera.pem"))
        self.listener = socket.socket()
        try:
            self.listener.bind((address(host), port))
            self.listener.listen(1)
            self.listener.settimeout(.2)
        except Exception:
            self.listener.close()
            raise
        self.port = self.listener.getsockname()[1]
        self.thread = Thread(target=self.serve, daemon=True)
        print("Phone display", host, self.port, "| Certificate SHA-256", digest(cert), flush=True)

    def __enter__(self):
        self.thread.start()
        return self

    def __exit__(self, *_):
        self.latest = None
        self.stop.set()
        self.listener.close()
        self.thread.join(timeout=3)

    def update(self, verified):
        # Only receive a copy of a decision after LiveGuard.accept and audit write.
        self.latest = (verified["session"], verified["capture"], verified["status"]) if verified else None

    def response(self, challenge, seq):
        session = self.guard.session
        state, ttl = "unavailable", 0
        item = self.latest
        if item and item[0] == session and item[2] in STATES:
            age = monotonic() - item[1]
            if 0 <= age < self.guard.max_age:
                ttl = int((self.guard.max_age - age) * 1000)
                state = item[2]
        return sign(self.guard.signer, PURPOSE, dict(session=session, config=self.guard.config,
                    challenge=challenge, seq=seq, status=state, ttl_ms=ttl))

    def serve(self):
        while not self.stop.is_set():
            try:
                raw, _ = self.listener.accept()
            except socket.timeout:
                continue
            except OSError:
                return
            try:
                with raw:
                    raw.settimeout(1.5)
                    with self.ctx.wrap_socket(raw, server_side=True) as wire:
                        if wire.getpeercert(binary_form=True) != self.peer:
                            continue
                        print("Paired display authenticated", flush=True)
                        with wire.makefile("rb") as reader:
                            seq = 0
                            while not self.stop.is_set():
                                line = reader.readline(50)
                                if len(line) != 49 or line[-1:] != b"\n":
                                    break
                                challenge = line[:-1].decode("ascii")
                                if len(bytes.fromhex(challenge)) != 24:
                                    break
                                seq += 1
                                wire.sendall(encode(self.response(challenge, seq)) + b"\n")
            except (OSError, ValueError):
                continue
