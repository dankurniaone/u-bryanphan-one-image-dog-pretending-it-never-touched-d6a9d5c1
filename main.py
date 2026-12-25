#!/usr/bin/env python3
"""Copy the committed entry image to the grader output paths.

The image is a disclosed program-drawn illustration (see README.md).
This entrypoint is standard library only and does no drawing itself.
"""
import os
import shutil
from pathlib import Path


def destinations():
    seen = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    candidates = []
    if env_dir:
        candidates.append(Path(env_dir))
    candidates.append(Path("/output"))
    candidates.append(Path.cwd() / "output")
    for cand in candidates:
        key = str(cand)
        if key not in seen:
            seen.append(key)
            yield cand


def main():
    source = Path(__file__).resolve().parent / "entry.png"
    data = source.read_bytes()
    if not data.startswith(b"\x89PNG\r\n\x1a\n"):
        raise SystemExit("entry.png is not a PNG")
    if len(data) > 1024 * 1024:
        raise SystemExit("entry.png exceeds the 1 MiB limit")
    # IHDR width/height sit at bytes 16..24, big-endian.
    width = int.from_bytes(data[16:20], "big")
    height = int.from_bytes(data[20:24], "big")
    if (width, height) != (1024, 1024):
        raise SystemExit(f"entry.png is {width}x{height}, expected 1024x1024")
    written = 0
    for dest_dir in destinations():
        try:
            dest_dir.mkdir(parents=True, exist_ok=True)
            target = dest_dir / "entry.png"
            if target.resolve() != source:
                target.write_bytes(data)
            written += 1
        except OSError:
            continue
    if written == 0:
        # Last resort: plain copy next to the working directory.
        shutil.copyfile(source, Path.cwd() / "entry.png")


if __name__ == "__main__":
    main()
