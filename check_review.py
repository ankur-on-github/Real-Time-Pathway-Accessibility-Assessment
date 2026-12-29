"""Local Review-1 checks. Never uploads files or opens the recording link."""
import argparse
import math
from pathlib import Path
from urllib.parse import parse_qs, urlsplit

import cv2


def drive_video(uri):
    try:
        url = urlsplit(uri)
        parts = url.path.strip("/").split("/")
        return url.scheme == "https" and url.netloc.lower() == "drive.google.com" and (
            (parts[:2] == ["file", "d"] and len(parts) >= 3 and bool(parts[2]))
            or (url.path == "/open" and bool(parse_qs(url.query).get("id"))))
    except ValueError:
        return False


def duration_ok(seconds):
    return math.isfinite(seconds) and 240 <= seconds <= 300


def video_duration(path):
    cap = cv2.VideoCapture(str(path))
    try:
        fps = cap.get(cv2.CAP_PROP_FPS)
        frames = cap.get(cv2.CAP_PROP_FRAME_COUNT)
        if not cap.isOpened() or not cap.read()[0] or not fps > 0 or not frames > 0:
            raise ValueError("Cannot read video or frame rate")
        return frames / fps
    finally:
        cap.release()


def check_pdf(path):
    import pymupdf
    with pymupdf.open(path) as doc:
        if not doc.is_pdf or doc.needs_pass or not len(doc):
            raise ValueError("Use an accessible PDF")
        links = doc[0].get_links()
        return len(doc), any(drive_video(item.get("uri", "")) for item in links)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("video", type=Path)
    parser.add_argument("pdf", type=Path)
    args = parser.parse_args()
    if not args.video.is_file() or not args.pdf.is_file():
        parser.error("Both inputs must be local files")
    seconds = video_duration(args.video)
    count, linked = check_pdf(args.pdf)
    print(f"Approximate video length {seconds:.2f} seconds (target 240 to 300)")
    print(f"PDF pages {count} (expected 12), slide 1 Drive file link found {linked}")
    print("Manually verify timing, face visibility, audio, PDF contents and signed-out Viewer access.")
    return 0 if duration_ok(seconds) and count == 12 and linked else 1


if __name__ == "__main__":
    raise SystemExit(main())
