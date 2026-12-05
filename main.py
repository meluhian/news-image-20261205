#!/usr/bin/env python3
"""make.fun entry: Sum up 5 December's world news in one image.

The front page (entry.png, 1024x1024, drawn with Pillow by the
build script) is copied byte-for-byte to the output directory.
No network, no randomness, no secrets: the same input always
produces the same output bytes, so the grader's two runs agree.
"""
import os
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "entry.png"
MAX_BYTES = 1_048_576
MAX_SIDE = 1024
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def read_png_size(data):
    """Return (width, height) from a PNG's IHDR chunk, bytes 16-24."""
    width = int.from_bytes(data[16:20], "big")
    height = int.from_bytes(data[20:24], "big")
    return width, height


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    if not SOURCE.is_file():
        print("entry.png missing next to main.py", file=sys.stderr)
        return 1
    data = SOURCE.read_bytes()
    if len(data) > MAX_BYTES:
        print("entry.png is %d bytes, over the 1 MiB cap" % len(data),
              file=sys.stderr)
        return 1
    if data[:8] != PNG_MAGIC:
        print("entry.png is not a PNG", file=sys.stderr)
        return 1
    if len(data) < 24:
        print("entry.png is truncated, no IHDR chunk", file=sys.stderr)
        return 1
    width, height = read_png_size(data)
    if width > MAX_SIDE or height > MAX_SIDE:
        print("entry.png is %dx%d, over 1024x1024" % (width, height),
              file=sys.stderr)
        return 1
    target = out_dir / "entry.png"
    shutil.copyfile(SOURCE, target)
    # The grader runs this program twice and compares bytes: prove the
    # copy is exact before we report success.
    if target.read_bytes() != data:
        print("copied entry.png does not match the source", file=sys.stderr)
        return 1
    print("wrote %s (%dx%d, %d bytes)" % (target, width, height, len(data)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
