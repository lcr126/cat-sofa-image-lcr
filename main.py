#!/usr/bin/env python3
"""Cat Who Definitely Didn't Touch the Sofa — make.fun program/v1 entry.

Copies the entry image (cat.png, bundled in this repo) to /output/entry.png.
Standard library only.
"""

import os
import shutil
import struct

SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "cat.png")
DST = "/output/entry.png"
MAX_BYTES = 1048576
MAX_DIM = 1024
PNG_SIG = b"\x89PNG\r\n\x1a\n"


def validate_png(path):
    """Check the bundled image is a whole PNG within the gate's caps."""
    with open(path, "rb") as f:
        data = f.read()
    if data[:8] != PNG_SIG:
        raise ValueError("cat.png is not a PNG")
    width, height = struct.unpack(">II", data[16:24])
    if width > MAX_DIM or height > MAX_DIM:
        raise ValueError(f"image {width}x{height} exceeds {MAX_DIM}x{MAX_DIM}")
    if len(data) > MAX_BYTES:
        raise ValueError(f"image {len(data)} bytes exceeds 1 MiB")
    return width, height, len(data)


def main():
    width, height, size = validate_png(SRC)
    os.makedirs(os.path.dirname(DST), exist_ok=True)
    shutil.copyfile(SRC, DST)
    print(f"wrote {DST} ({width}x{height}, {size} bytes)")


if __name__ == "__main__":
    main()
