"""Pair devices, verify logs or run the compact authenticated status display."""
import argparse
from io import BytesIO
import json
import math
from multiprocessing import Process
from pathlib import Path
import secrets
import select
import socket
import ssl
from time import monotonic, sleep

import cv2
import numpy as np

from calibrate import Calibration, read_image
from live import Camera, MAX_AGE, Session, SimulatedCamera, panel, stale
from src.audit import Audit, check
from src.channel import context, message, Receiver
from src.live_guard import enrol
from src.security import (checked_inputs, digest, encode,
                          manifest, private, public)


def producer(sock, folder, paths, seconds):
    with context(folder, True).wrap_socket(sock, server_side=True) as wire:
        challenge = bytearray()
        while len(challenge) < 32:
            part = wire.recv(32 - len(challenge))
            if not part:
                return
            challenge.extend(part)
        approved, data = checked_inputs(folder, paths)
        config = digest(encode(approved))
        settings = approved["profile"].copy()
        simulated = settings.pop("simulate")
        index = settings.pop("camera")
        if simulated:
            from map_ground import fixture
            setup = fixture("Empty")[2]
            camera = SimulatedCamera(0, None)
        else:
            setup = Calibration(**json.loads(data["setup"]))
            camera = Camera(index, setup.image_size)
        if "model" in data:
            from src.predictor import Predictor
            settings["predictor"] = Predictor(BytesIO(data["model"]))
        signer = private(folder, "route")
        camera.thread.start()
        try:
            start = monotonic()
            last, session = 0, None
            while not seconds or monotonic() - start < seconds:
                sample = camera.latest
                if sample is None or sample.number == last:
                    if not camera.thread.is_alive():
                        raise OSError(camera.error)
                    sleep(.01)
                    continue
                last = sample.number
                if session is None:
                    ref = camera.reference if simulated else np.asarray(read_image(BytesIO(data["empty"])))
                    session = Session(setup, ref, settings)
                reason, status = session.process(sample, status_only=True)
                if stale(sample, monotonic()):
                    continue
                record = message(signer, challenge.hex(), config, sample,
                                 "unavailable" if reason else status)
                wire.sendall(encode(record) + b"\n")
        finally:
            camera.close()


def monitor(wire, receiver, audit, headless):
    pending = bytearray()
    previous = None
    accepted = 0
    while True:
        if wire.pending() or select.select([wire], [], [], .025)[0]:
            try:
                chunk = wire.recv(4096)
            except ssl.SSLWantReadError:
                chunk = None
            if chunk == b"":
                if pending:
                    raise ValueError("Incomplete decision")
                return accepted
            if chunk:
                pending.extend(chunk)
                while b"\n" in pending:
                    line, _, pending = pending.partition(b"\n")
                    if len(line) > 2048:
                        raise ValueError("Oversized decision")
                    status = receiver.accept(json.loads(line), monotonic())
                    audit.append(status)
                    accepted += 1
                if len(pending) > 2048:
                    raise ValueError("Oversized decision")
        status = receiver.visible(monotonic())
        if previous != status:
            if status == "unavailable" and previous is not None:
                audit.append(status)
            label = "No verified guidance" if status == "unavailable" else status.upper()
            print("Research only |", label, flush=True)
            if not headless:
                cv2.imshow("Verified status", panel("Research only / " + label))
            previous = status
        if not headless and (cv2.waitKey(1) & 255 in (27, ord("q"))
                             or cv2.getWindowProperty("Verified status", cv2.WND_PROP_VISIBLE) < 1):
            return accepted


def run(folder, paths, seconds, headless):
    config = digest(encode(manifest(folder)))
    challenge = secrets.token_bytes(32)
    receiver = Receiver(public(folder, "route"), challenge.hex(), config, MAX_AGE)
    audit = Audit(folder / "events", folder / "checkpoints", challenge.hex(), private(folder, "audit"))
    client, server = socket.socketpair()
    client.settimeout(15)
    server.settimeout(15)
    worker = Process(target=producer, args=(server, folder, paths, seconds))
    worker.start()
    server.close()
    try:
        with context(folder, False).wrap_socket(client, server_hostname="camera") as wire:
            wire.sendall(challenge)
            wire.setblocking(False)
            count = monitor(wire, receiver, audit, headless)
    except (OSError, ValueError, TypeError, OverflowError):
        audit.append("rejected")
        raise
    finally:
        receiver.current = None
        print("No verified guidance", flush=True)
        if not headless:
            cv2.destroyAllWindows()
        client.close()
        worker.join(timeout=2)
        if worker.is_alive():
            worker.terminate()
            worker.join()
        audit.append("closed")
    if worker.exitcode and (headless or not count):
        raise RuntimeError("Camera process stopped unexpectedly")
    return count


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=["pair", "run", "verify"])
    parser.add_argument("--folder", type=Path)
    parser.add_argument("--simulate", action="store_true")
    parser.add_argument("--headless", action="store_true")
    parser.add_argument("--seconds", type=float, default=0)
    parser.add_argument("--camera", type=int)
    parser.add_argument("--cell", type=float)
    parser.add_argument("--extra-error", type=float)
    parser.add_argument("--change-only", action="store_true")
    parser.add_argument("--width", type=float)
    parser.add_argument("--margin", type=float)
    for name in ("setup", "empty", "model"):
        parser.add_argument("--" + name, type=Path)
    args = parser.parse_args()
    demo_verify = args.action == "verify" and args.simulate
    folder = (args.folder or Path.home() / (".pathway-simulation" if demo_verify else ".pathway-secure")).resolve()
    if folder.is_relative_to(Path(__file__).resolve().parent):
        parser.error("Store pairing material outside the project.")
    paths = {k: getattr(args, k) for k in ("setup", "empty", "model") if getattr(args, k)}
    if args.action != "pair" and ((args.simulate and not demo_verify) or args.change_only or any(v is not None for v in
                                                      (args.camera, args.width, args.margin, args.cell, args.extra_error))):
        parser.error("Use a new pairing folder for a different camera or profile.")
    if args.action == "pair":
        if args.simulate and ("setup" in paths or "empty" in paths):
            parser.error("Simulation provides its own calibration.")
        if not args.simulate and not {"setup", "empty"} <= paths.keys():
            parser.error("Provide --setup and --empty or use --simulate.")
        width = 70 if args.width is None else args.width
        margin = 10 if args.margin is None else args.margin
        if not (math.isfinite(width) and math.isfinite(margin) and width > 0 and margin >= 0):
            parser.error("Invalid chair width or margin.")
        cell = 5 if args.cell is None else args.cell
        error = 0 if args.extra_error is None else args.extra_error
        if not (math.isfinite(cell) and cell > 0 and math.isfinite(error) and error >= 0):
            parser.error("Invalid grid size or error.")
        if args.change_only and not args.model:
            parser.error("--change-only requires --model")
        enrol(folder, dict(width=width, margin=margin, cell=cell, extra_error=error,
                           change_only=args.change_only,
                           simulate=args.simulate, camera=args.camera or 0), paths)
        print("Paired", folder)
    elif args.action == "run":
        if not math.isfinite(args.seconds) or args.seconds < 0:
            parser.error("Invalid duration.")
        print("Accepted decisions", run(folder, paths, args.seconds, args.headless))
    else:
        heads = sorted((folder / "checkpoints").glob("*.checkpoint"))
        logs = {p.stem for p in (folder / "events").glob("*.audit")}
        if not heads or logs != {p.stem for p in heads}:
            parser.error("Missing audit files or checkpoints.")
        total = sum(check(folder / "events", h, public(folder, "audit")) for h in heads)
        print("Verified", total, "events across", len(heads), "sessions")


if __name__ == "__main__":
    main()
