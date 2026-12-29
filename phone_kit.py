"""Export a profile-specific Android receiver containing public information only."""
import argparse
from pathlib import Path
import zipfile

from src.live_guard import enrol
from src.security import digest, encode, manifest, public


def build(folder, output):
    approved = manifest(folder)
    profile = approved["profile"]
    if not profile["simulate"] and not {"setup", "empty"} <= approved["files"].keys():
        raise ValueError("Use a paired fixed camera or the simulation.")
    trust = dict(camera=(folder / "camera.crt").read_text(encoding="ascii"),
                 route=public(folder, "route").public_bytes_raw().hex(),
                 config=digest(encode(approved)), simulation=profile["simulate"])
    output.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(output, "x") as archive:
        archive.writestr("__main__.py", "from src.phone import main\nmain()\n")
        archive.writestr("trust.json", encode(trust))
        for name in ("__init__", "security", "channel", "phone"):
            archive.write(Path(__file__).parent / "src" / (name + ".py"), "src/" + name + ".py")
    print("Android receiver", output.resolve(), "\nSHA-256", digest(output.read_bytes()))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--folder", type=Path, default=Path.home() / ".pathway-simulation")
    parser.add_argument("--output", type=Path, default=Path("results/pathway.pyz"))
    args = parser.parse_args()
    if args.folder == Path.home() / ".pathway-simulation" and not args.folder.exists():
        enrol(args.folder, dict(simulate=True, camera=0, width=70, margin=10, cell=5, extra_error=0), {})
    build(args.folder, args.output)


if __name__ == "__main__":
    main()
