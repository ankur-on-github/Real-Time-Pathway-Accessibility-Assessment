"""Single entry point for the fixed-camera prototype. Defaults to authenticated simulation."""
import argparse
from pathlib import Path
import subprocess
import sys


COMMANDS = {
    "desktop": ("desktop.py",),
    "demo": ("replay.py", "--demo"),
    "calibration": ("calibrate.py", "--demo"),
    "scenes": ("map_ground.py", "--demo"),
    "limits": ("map_ground.py", "--limits"),
    "replay": ("replay.py",),
    "visual-study": ("study_access.py",),
    "outdoor-study": ("outdoor_report.py",),
    "openings": ("outdoor_openings.py",),
    "scale-study": ("scale_report.py",),
    "reference": ("reference_length.py",),
    "width-study": ("run_width.py",),
    "evidence": ("run_evidence.py",),
    "section": ("photo_section.py",),
    "segment": ("segment.py",),
    "phone-kit": ("phone_kit.py",),
    "pair": ("secure_live.py", "pair"),
    "verify": ("secure_live.py", "verify"),
    "live": ("live.py",),
    "simulate": ("live.py", "--simulate"),
    "walkthrough": ("walkthrough.py",),
    "compare": ("compare.py",),
}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=COMMANDS, nargs="?", default="simulate")
    parser.add_argument("options", nargs=argparse.REMAINDER)
    args = parser.parse_args()
    script, *defaults = COMMANDS[args.mode]
    return subprocess.call([sys.executable, str(Path(__file__).with_name(script)),
                            *defaults, *args.options])


if __name__ == "__main__":
    raise SystemExit(main())
