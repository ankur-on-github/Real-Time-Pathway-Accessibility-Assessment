"""Local camera/display pairing and signed decision protocol."""
from datetime import datetime, timedelta, timezone
import ssl

from cryptography import x509
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import ec

from .security import generate, private_file, sign, verify


def identity(folder, role):
    key = ec.generate_private_key(ec.SECP256R1())
    name = x509.Name([x509.NameAttribute(x509.NameOID.COMMON_NAME, role)])
    now = datetime.now(timezone.utc)
    cert = (x509.CertificateBuilder().subject_name(name).issuer_name(name)
            .public_key(key.public_key()).serial_number(x509.random_serial_number())
            .not_valid_before(now - timedelta(minutes=1))
            .not_valid_after(now + timedelta(days=365))
            .add_extension(x509.SubjectAlternativeName([x509.DNSName(role)]), False)
            .add_extension(x509.BasicConstraints(ca=False, path_length=None), True)
            .sign(key, hashes.SHA256()))
    private_file(folder / (role + ".pem"), key.private_bytes(
        serialization.Encoding.PEM, serialization.PrivateFormat.PKCS8,
        serialization.NoEncryption()))
    (folder / (role + ".crt")).write_bytes(cert.public_bytes(serialization.Encoding.PEM))


def pair(folder):
    for role in ("camera", "display"):
        identity(folder, role)
    generate(folder, "route")


def context(folder, server):
    role, peer = ("camera", "display") if server else ("display", "camera")
    ctx = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER if server else ssl.PROTOCOL_TLS_CLIENT)
    ctx.minimum_version = ssl.TLSVersion.TLSv1_3
    ctx.verify_mode = ssl.CERT_REQUIRED
    ctx.load_verify_locations(cafile=str(folder / (peer + ".crt")))
    ctx.load_cert_chain(str(folder / (role + ".crt")), str(folder / (role + ".pem")))
    return ctx


def message(key, session, config, sample, status, *, preview=None):
    # Explicit allowlist. No frame, coordinates, location or file names on the wire.
    return sign(key, "route-v1", dict(session=session, config=config, seq=sample.number,
                                     capture=sample.at, status=status, preview=preview))


class Receiver:
    """Both processes use the same host monotonic clock."""
    def __init__(self, key, session, config, max_age):
        self.key, self.session, self.config = key, session, config
        self.max_age, self.last = max_age, 0
        self.current = None

    def accept(self, record, now, *, preview=None):
        self.current = None
        data = verify(self.key, "route-v1", record)
        if (not isinstance(data, dict) or set(data) != {"session", "config", "seq", "capture", "status", "preview"}
                or data["preview"] != preview
                or data["session"] != self.session or data["config"] != self.config
                or type(data["seq"]) is not int or data["seq"] <= self.last
                or type(data["capture"]) not in (int, float)
                or not 0 <= now - data["capture"] < self.max_age
                or data["status"] not in ("passable", "blocked", "uncertain", "unavailable")):
            raise ValueError("Invalid or obsolete guidance")
        self.last = data["seq"]
        self.current = data
        return self.visible(now)

    def visible(self, now):
        if self.current and 0 <= now - self.current["capture"] < self.max_age:
            return self.current["status"]
        self.current = None
        return "unavailable"
