"""Download public research data with checksum verification. Raw data stays local."""
import argparse
import csv
import zipfile
from concurrent.futures import ThreadPoolExecutor
import hashlib
import json
from pathlib import Path
import threading
import subprocess
import shutil
import time

import requests

ROOT = Path(__file__).resolve().parent/"datasets"
MOBILE = "VasilchikovAV/Mobile_path_passability_dataset"
REV = "7eaeea41b2fb9708978e0b9c746b50b04c0cf3d6"
LOCAL = threading.local()


def verify(path, size, algo, digest):
    if not path.is_file() or path.stat().st_size != size:
        return False
    h = hashlib.new(algo)
    if algo == "sha1":
        h.update(f"blob {size}".encode()+bytes(1))
    with path.open("rb") as f:
        for block in iter(lambda: f.read(1024*1024), b""):
            h.update(block)
    return h.hexdigest() == digest


def fetch(job):
    path, url, size, algo, digest = job
    path.parent.mkdir(parents=True, exist_ok=True)
    if verify(path, size, algo, digest):
        return True
    if not hasattr(LOCAL, "session"):
        LOCAL.session = requests.Session()
    temp = path.with_suffix(path.suffix+".part")
    for attempt in range(5):
        try:
            offset = temp.stat().st_size if temp.exists() and temp.stat().st_size < size else 0
            headers = {"Range": f"bytes={offset}-"} if offset else {}
            with LOCAL.session.get(url, stream=True, timeout=(15,90), headers=headers) as r:
                r.raise_for_status()
                with temp.open("ab" if r.status_code == 206 and offset else "wb") as f:
                    for block in r.iter_content(256*1024):
                        f.write(block)
            if verify(temp, size, algo, digest):
                temp.replace(path)
                return True
            problem = "checksum"
        except (requests.RequestException, OSError) as exc:
            problem = str(exc).split("?")[0][:140]
        time.sleep(2**attempt)
    print("Failed", path.name, problem, flush=True)
    return False


def zenodo(job):
    """Resume completed parts of the large archives across interrupted runs."""
    path, _, size, algo, digest = job
    if verify(path, size, algo, digest):
        return True
    url = f"https://zenodo.org/records/22908353/files/{path.name}?download=1"
    chunk = 16*1024*1024
    parts = path.parent/(path.name+".parts")
    parts.mkdir(exist_ok=True)

    def download(start):
        stop = min(size, start+chunk)
        part = parts/str(start)
        length = stop-start
        for attempt in range(8):
            offset = part.stat().st_size if part.exists() else 0
            if offset == length:
                return part
            if offset > length:
                raise ValueError("Previous range exceeds expected length")
            tail = part.with_suffix(".tail")
            if tail.exists():
                tail.unlink()
            result = subprocess.run(["curl", "--max-time", "600", "--connect-timeout", "30",
                                     "-fsSL", "-r", f"{start+offset}-{stop-1}", "-o", str(tail), url])
            if result.returncode in (0, 18, 28, 56) and tail.exists():
                if tail.stat().st_size > length-offset:
                    raise ValueError("Server ignored byte range")
                with part.open("ab") as dest, tail.open("rb") as src:
                    shutil.copyfileobj(src, dest)
                tail.unlink()
            if part.exists() and part.stat().st_size == length:
                break
            time.sleep(min(60, 2**attempt))
        else:
            raise ValueError(f"Incomplete byte range at {start}")
        return part

    with ThreadPoolExecutor(4) as workers:
        chunks = list(workers.map(download, range(0, size, chunk)))
    temp = path.with_suffix(path.suffix+".part")
    with temp.open("wb") as out:
        for part in chunks:
            with part.open("rb") as source:
                shutil.copyfileobj(source, out)
    if not verify(temp, size, algo, digest):
        raise ValueError(f"Checksum mismatch for {path.name}")
    temp.replace(path)
    for part in chunks:
        part.unlink()
    print("Verified", path.name, flush=True)
    return True


def destination(root, name):
    path = (root/name).resolve()
    if not path.is_relative_to(root.resolve()):
        raise ValueError("Unexpected dataset path")
    return path


def check_seoul(folder):
    with (folder/"summary_attributes.csv").open(encoding="utf-8-sig") as f:
        rows = list(csv.DictReader(f))
    names = {row["filename"] for row in rows}
    if len(rows) != 514 or len(names) != len(rows):
        raise ValueError("Unexpected measurement count")
    photos = []
    for part in (1,2,3):
        with zipfile.ZipFile(folder/f"imagery_{part}.zip") as z:
            if z.testzip():
                raise ValueError("Invalid archive member")
            photos.extend(Path(n).name for n in z.namelist()
                          if n.lower().endswith(".heic") and not Path(n).name.startswith("._"))
    if len(photos) != len(names) or set(photos) != names:
        raise ValueError(f"Found {len(photos)} photos with {len(names-set(photos))} missing matches")
    print(len(names), "measurements paired to images")


def jobs(dataset):
    root = ROOT/dataset
    root.mkdir(parents=True, exist_ok=True)
    source = root/"source.json"
    if not source.exists():
        url = (f"https://huggingface.co/api/datasets/{MOBILE}/revision/{REV}?blobs=true"
               if dataset == "mobile" else "https://zenodo.org/api/records/22908353")
        subprocess.run(["curl", "--retry", "3", "--max-time", "90", "-fsSL",
                        "-o", str(source.with_suffix(".tmp")), url], check=True)
        source.with_suffix(".tmp").replace(source)
    data = json.loads(source.read_bytes())
    if dataset == "mobile":
        if data["sha"] != REV:
            raise ValueError("Unexpected dataset revision")
        for f in data["siblings"]:
            name = f["rfilename"]
            algo, digest = ("sha256", f["lfs"]["sha256"]) if "lfs" in f else ("sha1", f["blobId"])
            yield destination(root, name), f"https://huggingface.co/datasets/{MOBILE}/resolve/{REV}/{name}", f["size"], algo, digest
    else:
        for f in sorted(data["files"], key=lambda item: item["size"]):
            algo, digest = f["checksum"].split(":")
            yield destination(root, f["key"]), f["links"]["self"], f["size"], algo, digest


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("dataset", choices=("mobile", "seoul"))
    args = parser.parse_args()
    tasks = list(jobs(args.dataset))
    tasks.sort(key=lambda task: task[2] > 200000 and task[0].suffix == ".jpg")
    with ThreadPoolExecutor(12 if args.dataset == "mobile" else 3) as pool:
        done = 0
        for i, ok in enumerate(pool.map(fetch if args.dataset == "mobile" else zenodo, tasks), 1):
            done += ok
            if i % 50 == 0 or i == len(tasks):
                print(i, "checked,", done, "verified", flush=True)
    if done != len(tasks):
        raise SystemExit(1)
    if args.dataset == "seoul":
        check_seoul(ROOT/"seoul")
