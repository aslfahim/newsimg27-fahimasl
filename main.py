#!/usr/bin/env python3
"""Copy the pre-rendered news mosaic into the grader output directory.

The image itself is produced by gen_image.py (PIL, run locally at build
time). This entry point runs under a bare interpreter with no third-party
packages installed, so it uses only the standard library: it locates the
committed entry.png next to this file, copies it into
$MAKEFUN_OUTPUT_DIR, and verifies the copy is a well-formed PNG within
the competition's size and dimension limits before reporting success.
"""

import os
import shutil
import struct
import sys

SOURCE_NAME = "entry.png"
MAX_BYTES = 1024 * 1024          # 1 MiB
MAX_SIDE = 1024                  # pixels
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def read_png_dimensions(path):
    """Return (width, height) parsed from the PNG IHDR chunk."""
    with open(path, "rb") as handle:
        header = handle.read(33)
    if len(header) < 33:
        raise ValueError("not a PNG file: truncated header")
    if header[:8] != PNG_MAGIC:
        raise ValueError("not a PNG file: bad magic bytes")
    if header[12:16] != b"IHDR":
        raise ValueError("not a PNG file: first chunk is not IHDR")
    width, height = struct.unpack(">II", header[16:24])
    return width, height


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, SOURCE_NAME)
    if not os.path.isfile(source):
        print(f"error: {SOURCE_NAME} missing next to main.py", file=sys.stderr)
        return 1

    width, height = read_png_dimensions(source)
    size = os.path.getsize(source)
    if not 0 < size <= MAX_BYTES:
        print(f"error: {SOURCE_NAME} is {size} bytes, limit is {MAX_BYTES}",
              file=sys.stderr)
        return 1
    if width > MAX_SIDE or height > MAX_SIDE:
        print(f"error: image is {width}x{height}, limit is "
              f"{MAX_SIDE}x{MAX_SIDE}", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    destination = os.path.join(out_dir, SOURCE_NAME)
    shutil.copyfile(source, destination)

    # Re-verify the copy on disk, not just the source.
    out_width, out_height = read_png_dimensions(destination)
    out_size = os.path.getsize(destination)
    if (out_width, out_height) != (width, height) or out_size != size:
        print("error: copied file differs from source", file=sys.stderr)
        return 1

    print(f"wrote {destination} ({out_width}x{out_height}, {out_size} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
