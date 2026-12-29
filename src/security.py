"""Signed records and exact-byte startup verification for secure live mode."""
import hashlib
import json
import os
from pathlib import Path

from cryptography.exceptions import InvalidSignature
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey, Ed25519PublicKey


def encode(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":"), allow_nan=False).encode()


def digest(data):
    return hashlib.sha256(data).hexdigest()


def sign(key, purpose, data):
    return {"payload": data, "signature": key.sign(encode([purpose, data])).hex()}


def verify(key, purpose, record):
    try:
        data = record["payload"]
        key.verify(bytes.fromhex(record["signature"]), encode([purpose, data]))
        return data
    except (InvalidSignature, KeyError, TypeError, ValueError) as exc:
        raise ValueError("Invalid signed record") from exc


def private_file(path, data):
    with os.fdopen(os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600), "wb") as out:
        out.write(data)


def generate(folder, name):
    key = Ed25519PrivateKey.generate()
    private_file(folder / (name + ".key"), key.private_bytes_raw())
    (folder / (name + ".pub")).write_bytes(key.public_key().public_bytes_raw())
    return key


def private(folder, name):
    return Ed25519PrivateKey.from_private_bytes((folder / (name + ".key")).read_bytes())


def public(folder, name):
    return Ed25519PublicKey.from_public_bytes((folder / (name + ".pub")).read_bytes())


def approve(folder, profile, paths):
    """Run once during trusted enrolment. Never approve automatically on startup."""
    folder.mkdir(mode=0o700, parents=True, exist_ok=False)
    # Keep only the verification key after this one-time approval.
    signer = Ed25519PrivateKey.generate()
    (folder / "approval.pub").write_bytes(signer.public_key().public_bytes_raw())
    files = {name: digest(Path(path).read_bytes()) for name, path in paths.items()}
    record = sign(signer, "manifest-v1", dict(profile=profile, files=files))
    (folder / "manifest.json").write_bytes(encode(record))


def manifest(folder):
    record = json.loads((folder / "manifest.json").read_bytes())
    return verify(public(folder, "approval"), "manifest-v1", record)


def checked_inputs(folder, paths):
    approved = manifest(folder)
    buffers = {name: Path(path).read_bytes() for name, path in paths.items()}
    if approved["files"] != {k: digest(v) for k, v in buffers.items()}:
        raise ValueError("Unapproved model, reference or calibration")
    return approved, buffers
