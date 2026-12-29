"""One append-only file per display session and a separately signed head."""
import json
import os

from .security import digest, encode, sign, verify


class Audit:
    def __init__(self, logs, checkpoints, session, key):
        self.key, self.session = key, session
        self.path = logs / (session + ".audit")
        self.head = checkpoints / (session + ".checkpoint")
        self.path.touch(mode=0o600, exist_ok=False)
        self.count, self.last = 0, digest(session.encode())
        self.checkpoint()

    def checkpoint(self):
        record = sign(self.key, "audit-v1", dict(session=self.session, count=self.count, last=self.last))
        temp = self.head.with_suffix(".tmp")
        with temp.open("xb") as out:
            out.write(encode(record))
            out.flush()
            os.fsync(out.fileno())
        temp.replace(self.head)

    def append(self, event):
        if event not in ("passable", "blocked", "uncertain", "unavailable", "rejected", "closed"):
            raise ValueError("Unknown audit event")
        line = encode(dict(index=self.count + 1, previous=self.last, event=event)) + b"\n"
        with self.path.open("ab") as out:
            out.write(line)
            out.flush()
            os.fsync(out.fileno())
        self.last = digest(line)
        self.count += 1
        self.checkpoint()


def check(logs, head, key):
    expected = verify(key, "audit-v1", json.loads(head.read_bytes()))
    session = head.stem
    last, count = digest(session.encode()), 0
    with (logs / (session + ".audit")).open("rb") as stream:
        for count, line in enumerate(stream, 1):
            entry = json.loads(line)
            if entry["previous"] != last or entry["index"] != count:
                raise ValueError("Broken audit chain")
            last = digest(line)
    if expected != dict(session=session, count=count, last=last):
        raise ValueError("Audit checkpoint mismatch")
    return count
