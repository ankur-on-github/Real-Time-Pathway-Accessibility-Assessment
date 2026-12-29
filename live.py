"""Live fixed-camera review. No frames are written to disk."""
import argparse
from contextlib import nullcontext
from io import BytesIO
import json
from src.live_guard import LiveGuard, prepare
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor
from dataclasses import dataclass
import os
from pathlib import Path
from threading import Event, Thread
from time import monotonic as now, sleep

import cv2
import numpy as np

from calibrate import Calibration, read_image, RESULTS
from src.benchmark import export
from replay import evaluate

WINDOW = "Pathway | Live research prototype"
MAX_AGE = 1.0


@dataclass(frozen=True)
class Sample:
    number: int
    at: float
    rgb: np.ndarray


class Camera:
    """One producer, one replaceable slot. Never queue old camera images."""
    def __init__(self, index, size):
        self.index, self.size = index, size
        self.stop = Event()
        self.latest = None
        self.error = "Opening camera"
        self.thread = Thread(target=self.capture, daemon=True)

    def capture(self):
        cap = cv2.VideoCapture(self.index, cv2.CAP_DSHOW if os.name == "nt" else cv2.CAP_ANY)
        try:
            if not cap.isOpened():
                self.error = "Camera unavailable"
                return
            if self.size:
                cap.set(cv2.CAP_PROP_FRAME_WIDTH, self.size[0])
                cap.set(cv2.CAP_PROP_FRAME_HEIGHT, self.size[1])
            number = 0
            while not self.stop.is_set():
                ok, image = cap.read()
                stamp = now()
                if not ok:
                    self.error = "Camera disconnected"
                    self.latest = None
                    return
                if self.latest and np.array_equal(image, self.latest.rgb[:, :, ::-1]):
                    sleep(.005)
                    continue
                number += 1
                self.latest = Sample(number, stamp, cv2.cvtColor(image, cv2.COLOR_BGR2RGB))
        finally:
            cap.release()

    def close(self):
        self.stop.set()
        self.thread.join(timeout=2)


def stale(sample, at):
    return sample is None or at - sample.at >= MAX_AGE


class SimulatedCamera(Camera):
    """Paced input with a textured, stationary background for timing checks."""
    def capture(self):
        from map_ground import fixture, move_box
        edge, base, setup, _ = fixture("Edge box")
        clean = base.copy()
        mask = np.zeros(base.shape[:2], np.uint8)
        cv2.fillConvexPoly(mask, np.int32(setup.corners), 1)
        rng = np.random.default_rng(8)
        base[mask == 0] = rng.integers(30, 200, base[mask == 0].shape, dtype=np.uint8)
        self.reference = base
        number = 0
        start = now()
        while not self.stop.is_set():
            frame = base.copy()
            phase = (number % 120)
            if 30 <= phase < 100:
                shift = min(90, (phase-30)*4, (99-phase)*4)
                moved = move_box(edge, clean, shift)
                changed = np.any(moved != clean, axis=2)
                frame[changed] = moved[changed]
            number += 1
            self.latest = Sample(number, now(), frame)
            self.stop.wait(max(0, start+number/15-now()))


class Alignment:
    """Require distributed matching landmarks before trusting the fixed reference."""
    def __init__(self, ref):
        self.gray = cv2.cvtColor(ref, cv2.COLOR_RGB2GRAY)
        self.points = cv2.goodFeaturesToTrack(self.gray, 200, .01, 10)

    def check(self, frame):
        if self.points is None or len(self.points) < 10:
            return "Too few reference features"
        gray = cv2.cvtColor(frame, cv2.COLOR_RGB2GRAY)
        pts, valid, error = cv2.calcOpticalFlowPyrLK(self.gray, gray, self.points, None)
        mask = (valid.ravel() == 1) & (error.ravel() < 24)
        a, b = self.points[mask, 0], pts[mask, 0]
        if len(a) < 10:
            return "Landmarks lost or lens covered"
        transform, inside = cv2.estimateAffinePartial2D(a, b, ransacReprojThreshold=2)
        h, w = gray.shape
        if transform is None or inside.sum() < max(10, len(a)*.55):
            return "Unreliable camera alignment"
        spread = np.ptp(a[inside.ravel() == 1], axis=0)
        if spread[0] < .25*w or spread[1] < .25*h:
            return "Landmarks too concentrated"
        corners = np.float32([[0,0], [w,0], [w,h], [0,h]])
        projected = cv2.transform(corners[None], transform)[0]
        if np.linalg.norm(projected-corners, axis=1).max() > max(4, .008*w):
            return "Camera moved"
        return None


class Session:
    def __init__(self, setup, ref, settings):
        if setup.image_size != ref.shape[1::-1]:
            raise ValueError("Reference and setup dimensions differ.")
        self.setup, self.ref, self.settings = setup, ref, settings
        self.alignment = Alignment(ref)

    def process(self, sample, timings=None, *, status_only=False, outcome=None):
        start = now()
        if sample.rgb.shape != self.ref.shape:
            return "Resolution changed", None
        reason = self.alignment.check(sample.rgb)
        if reason:
            return reason, None
        if timings is not None:
            timings.update(queue_ms=(start-sample.at)*1000, alignment_ms=(now()-start)*1000)
        decision, page = evaluate(sample.rgb, None, self.ref, self.setup,
                                  f"{self.setup.setup_id[:24]}    /    Frame {sample.number}", timings=timings, **self.settings)
        if decision["cause"] == "hidden_camera":
            return decision["reason"], None
        if outcome is not None:
            outcome["status"] = decision["status"]
        if status_only:
            return None, decision["status"]
        return None, cv2.cvtColor(np.asarray(page), cv2.COLOR_RGB2BGR)


def diagnostic(ref, settings):
    h, w = ref.shape[:2]
    corners = [(w*.35,h*.2), (w*.65,h*.2), (w*.8,h*.85), (w*.2,h*.85)]
    return Session(Calibration("diagnostic", (w,h), corners, 180, 300), ref, settings)


class Recovery:
    """Retry a temporarily obscured view only against the original reference."""
    def __init__(self):
        self.matches = 0

    def check(self, reason):
        if reason:
            self.matches = 0
            return reason
        self.matches += 1
        return "" if self.matches >= 3 else "Checking restored view"


def panel(message, image=None):
    page = np.full((600,1120,3), (63,45,19), np.uint8)
    if image is not None:
        page[:480,:640] = cv2.resize(image[:,:,::-1], (640,480))
    cv2.putText(page, message, (20,535), cv2.FONT_HERSHEY_SIMPLEX, .73, (125,215,255), 2)
    return page


def load_predictor(path):
    global _worker_model
    from src.predictor import Predictor
    _worker_model = Predictor(path)
    return _worker_model.epoch


def predict_support(rgb):
    return _worker_model.support(rgb)


class LivePredictor:
    """Keep PyTorch on the main thread of a dedicated inference process."""
    def __init__(self, path):
        self.worker = ProcessPoolExecutor(max_workers=1)
        try:
            self.epoch = self.worker.submit(load_predictor, path).result()
        except Exception:
            self.worker.shutdown()
            raise

    def support(self, rgb):
        return self.worker.submit(predict_support, rgb).result()

    def close(self):
        self.worker.shutdown()


def run(args):
    folder, config, data = prepare(args)
    with LiveGuard(folder, config, MAX_AGE) as guard:
        from src.phone_link import Link
        connection = (Link(folder, guard, args.phone_host, args.phone_port, args.phone_cert)
                      if args.phone_host else nullcontext())
        with connection as phone:
            return display(args, guard, data, phone)


def display(args, guard, data, phone):
    settings = dict(width=args.width, margin=args.margin, cell=args.cell, extra_error=args.extra_error)
    session = None
    if args.setup:
        setup = Calibration(**json.loads(data["setup"]))
        session = Session(setup, np.asarray(read_image(BytesIO(data["empty"]))), settings)
    test = session is None
    size = session.setup.image_size if session else None
    source = SimulatedCamera if args.simulate else Camera
    camera = source(args.camera, size)
    if args.model:
        settings["predictor"] = LivePredictor(BytesIO(data["model"]))
        settings["change_only"] = args.change_only
    pool = ThreadPoolExecutor(max_workers=1)
    camera.thread.start()
    start = now()
    pending = shown = calibration = None
    paused = ""
    last = completed = 0
    clicks = []
    rows, warm, expired = [], None, 0
    recovery = None
    pauses = 0
    try:
        if not args.headless:
            cv2.namedWindow(WINDOW, cv2.WINDOW_AUTOSIZE)

        def click(event, x, y, flags, param):
            if (event == cv2.EVENT_LBUTTONDOWN and calibration is not None
                    and 0 <= x < 640 and 0 <= y < 480 and len(clicks) < 4):
                clicks.append((x,y))

        if not args.headless:
            cv2.setMouseCallback(WINDOW, click)
        while not args.seconds or now()-start < args.seconds:
            if args.benchmark and ((warm and now()-warm >= 60) or (not warm and now()-start > 15)):
                break
            fresh = None
            verified = False
            sample = camera.latest
            if stale(sample, now()):
                shown = pending = calibration = recovery = None
                if last or sample is not None:
                    paused = "Input stale or disconnected"
                page = panel(paused or camera.error)
            elif calibration is not None:
                page = panel("Far L, far R, near R, near L. Enter approves this session. C resets.",
                             calibration)
                for point in clicks:
                    cv2.circle(page, point, 5, (0,180,255), -1)
            elif paused:
                if recovery and sample.number != last:
                    last = sample.number
                    issue = (session.alignment.check(sample.rgb)
                             if sample.rgb.shape == session.ref.shape else "Resolution changed")
                    paused = recovery.check(issue)
                    if not paused or issue in ("Camera moved", "Resolution changed"):
                        recovery = None
                page = panel("PAUSED   /   " + paused, None if args.private else sample.rgb)
            elif session is None:
                page = panel("Warming up camera")
                if sample.number >= 25 or args.simulate:
                    if args.simulate:
                        from map_ground import fixture
                        session = Session(fixture("Empty")[2], camera.reference, settings)
                        test = False
                    else:
                        session = diagnostic(sample.rgb, settings)
                    print("Synthetic" if args.simulate else "Diagnostic only", sample.rgb.shape, flush=True)
            else:
                if pending and pending.done():
                    reason, result, packet = pending.result()
                    pending = None
                    if reason:
                        paused, shown = reason, None
                        pauses += 1
                        if reason not in ("Camera moved", "Resolution changed"):
                            recovery = Recovery()
                    elif result is not None and not stale(submitted, now()):
                        status = guard.accept(submitted, result, packet)
                        shown = (submitted, result) if status != "unavailable" else None
                        completed += 1
                        fresh = (submitted, timings)
                    else:
                        expired += 1
                if not pending and not paused and sample.number != last:
                    submitted, last = sample, sample.number
                    timings = {}
                    pending = pool.submit(guard.process, session, sample, timings)
                if not shown or stale(shown[0], now()):
                    page = panel(paused or "Waiting for a fresh assessment")
                elif test:
                    page = panel(f"DIAGNOSTIC ONLY   /   No measured scale   /   Processed frame {shown[0].number}",
                                 None if args.private else shown[0].rgb)
                else:
                    verified = True
                    page = shown[1].copy()
            if phone:
                phone.update(guard.receiver.current if verified else None)
            cv2.rectangle(page, (0,562), (1120,600), (63,45,19), -1)
            footer = (f"TLS 1.3  |  Signature verified  |  Audit #{guard.audit.count}" if verified else
                      "TLS 1.3  |  No verified guidance")
            mode = "SIMULATION" if args.simulate else "CAMERA"
            cv2.putText(page, f"{mode}    {footer}    /    R reconnect    Q quit",
                        (22,588), cv2.FONT_HERSHEY_SIMPLEX, .56, (135,240,195), 1, cv2.LINE_AA)
            if args.headless:
                sleep(.015)
                key = -1
            else:
                cv2.imshow(WINDOW, page)
                key = cv2.waitKey(15) & 255
            if args.benchmark and fresh:
                frame, metrics = fresh
                displayed = now()
                if warm is None:
                    warm = displayed
                elif displayed-warm <= 60:
                    rows.append(dict(frame=frame.number, seconds=displayed-warm,
                                     delay_ms=(displayed-frame.at)*1000,
                                     expired=stale(frame, displayed), **metrics))
            if key in (27, ord("q")) or (not args.headless and cv2.getWindowProperty(WINDOW, cv2.WND_PROP_VISIBLE) < 1):
                break
            if key == ord("r"):
                guard.restart()
                camera.close()
                camera = source(args.camera, size)
                camera.thread.start()
                shown = pending = calibration = recovery = None
                paused, last = "", 0
                if test:
                    session = None
            if key == ord("c") and not stale(sample, now()) and not args.private and not args.simulate and not args.setup:
                if test and not args.ground:
                    paused = "Restart with --ground WIDTH LENGTH in cm"
                    shown = pending = None
                    continue
                recovery = None
                calibration = sample.rgb
                shown = pending = None
                clicks.clear()
            if key == 13 and calibration is not None and len(clicks) == 4:
                h, w = calibration.shape[:2]
                points = [(x*w/640, y*h/480) for x,y in clicks]
                ground = args.ground or (None if test else (session.setup.width_cm, session.setup.length_cm))
                try:
                    if ground is None:
                        raise ValueError("Provide --ground WIDTH LENGTH to calibrate")
                    setup = Calibration("live", (w,h), points, *ground)
                    guard.approve_calibration(setup, calibration)
                    session = Session(setup, calibration, settings)
                    size, test, paused = setup.image_size, False, ""
                except ValueError as exc:
                    paused = str(exc)
                calibration = None
    finally:
        end = now()
        if not args.headless:
            cv2.destroyAllWindows()
        camera.close()
        pool.shutdown(wait=True, cancel_futures=True)
        if args.model:
            settings["predictor"].close()
        print("Fresh assessments", completed, "Last pause", paused or "none")
    if args.benchmark:
        settings["ai_epoch"] = getattr(settings.pop("predictor", None), "epoch", None)
        settings.update(simulated=args.simulate, pauses=pauses, final_pause=paused)
        export(RESULTS, rows, min(60, end-warm) if warm else end-start,
               warm-start if warm else None, settings, test, expired)
    return completed


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--phone-host", help="Laptop private IPv4 address for a paired display")
    parser.add_argument("--phone-port", type=int, default=8443)
    parser.add_argument("--phone-cert", type=Path)
    parser.add_argument("--folder", type=Path)
    parser.add_argument("--headless", action="store_true")
    parser.add_argument("--camera", type=int)
    parser.add_argument("--setup", type=Path)
    parser.add_argument("--change-only", action="store_true", default=None, help="Veto only newly lost AI support")
    parser.add_argument("--model", type=Path)
    parser.add_argument("--empty", type=Path)
    parser.add_argument("--ground", nargs=2, type=float, metavar=("WIDTH", "LENGTH"))
    parser.add_argument("--seconds", type=float, default=0)
    parser.add_argument("--simulate", action="store_true", help="Use a paced synthetic camera")
    parser.add_argument("--benchmark", action="store_true", help="Measure 60 seconds after warmup")
    parser.add_argument("--private", action="store_true", help="Hide diagnostic camera image")
    for key in ("width", "margin", "cell", "extra-error"):
        parser.add_argument("--"+key, type=float)
    args = parser.parse_args()
    if bool(args.phone_host) != bool(args.phone_cert):
        parser.error("Supply --phone-host and --phone-cert together.")
    if args.phone_host and not (args.simulate or args.setup):
        parser.error("Phone display requires simulation or a paired fixed camera.")
    if not 1 <= args.phone_port <= 65535:
        parser.error("Invalid phone port.")
    if not np.isfinite(args.seconds) or args.seconds < 0:
        parser.error("Invalid duration")
    if args.change_only and not args.model:
        parser.error("--change-only needs --model")
    if args.simulate and (args.setup or args.empty):
        parser.error("Synthetic mode provides its own calibration.")
    if bool(args.setup) != bool(args.empty):
        parser.error("Supply --empty and --setup together.")
    try:
        run(args)
    except (ValueError, OSError, cv2.error) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
