"""Copy the finished entry image to the grader output locations.

The image itself (entry.jpg, 1024x1024 JPEG) is a composite of freely
licensed real photographs, disclosed in README.md. This program is
stdlib only and does no image processing.
"""

import os
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "entry.jpg"


def destinations():
    candidates = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        candidates.append(Path(env_dir) / "entry.png")
    candidates.append(Path("/output/entry.png"))
    candidates.append(Path.cwd() / "output" / "entry.png")
    unique = []
    for path in candidates:
        resolved = os.path.normpath(str(path))
        if resolved not in [os.path.normpath(str(p)) for p in unique]:
            unique.append(path)
    return unique


def check_source():
    """Fail early if the asset is missing, oversized, or not a JPEG."""
    if not SOURCE.is_file():
        raise SystemExit(f"missing entry image: {SOURCE}")
    size = SOURCE.stat().st_size
    if size > 1_048_576:
        raise SystemExit(f"entry image is {size} bytes, over the 1 MiB gate")
    with SOURCE.open("rb") as handle:
        magic = handle.read(3)
    if magic != b"\xff\xd8\xff":
        raise SystemExit("entry.jpg does not start with JPEG magic bytes")


def main():
    check_source()
    written = []
    for dest in destinations():
        try:
            dest.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(SOURCE, dest)
            written.append(str(dest))
        except OSError:
            # /output may not be writable outside the grader; the other
            # destinations still get their copy.
            continue
    if not written:
        raise SystemExit("could not write entry.png to any destination")
    print("wrote " + ", ".join(written))


if __name__ == "__main__":
    main()
