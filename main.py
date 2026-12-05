#!/usr/bin/env python3
"""make.fun entry: Sum up 5 December's world news in one image.

The front page (entry.png, 1024x1024, drawn with Pillow by
build_image.py) is copied byte-for-byte to the output directory.
No network, no randomness, no secrets: the same input always
produces the same output bytes.
"""
import os
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "entry.png"
MAX_BYTES = 1_048_576
MAX_SIDE = 1024


def main() -> int:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    if not SOURCE.is_file():
        print("entry.png missing next to main.py", file=sys.stderr)
        return 1
    data = SOURCE.read_bytes()
    if len(data) > MAX_BYTES:
        print(f"entry.png is {len(data)} bytes, over the 1 MiB cap", file=sys.stderr)
        return 1
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        print("entry.png is not a PNG", file=sys.stderr)
        return 1
    # Width and height live in the IHDR chunk, bytes 16-24 of a PNG.
    width = int.from_bytes(data[16:20], "big")
    height = int.from_bytes(data[20:24], "big")
    if width > MAX_SIDE or height > MAX_SIDE:
        print(f"entry.png is {width}x{height}, over 1024x1024", file=sys.stderr)
        return 1
    target = out_dir / "entry.png"
    shutil.copyfile(SOURCE, target)
    # The grader runs this program twice and compares bytes: prove the
    # copy is exact before we report success.
    if target.read_bytes() != data:
        print("copied entry.png does not match the source", file=sys.stderr)
        return 1
    print(f"wrote {target} ({width}x{height}, {len(data)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
