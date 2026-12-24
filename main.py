#!/usr/bin/env python3
"""THE SPARE KEY, No. 0 - a locksmith shopfront shaped like a giant brass key.

The picture was drawn at build time (600x800 PNG, committed beside this
file as entry.png) because the grading sandbox does not guarantee Pillow.
This program uses only the standard library: it copies the committed
picture to /output/entry.png, creating the output folder if needed and
leaving the file readable by every user, as the grader requires.
"""

import os
import shutil
import sys

SHOP_NAME = "THE SPARE KEY"
SHOP_NUMBER = "0"
PICTURE = "entry.png"
OUTPUT = "/output/entry.png"


def picture_path():
    """Find the committed picture next to this program file."""
    here = os.path.dirname(os.path.abspath(__file__))
    candidate = os.path.join(here, PICTURE)
    if os.path.isfile(candidate):
        return candidate
    return os.path.join(os.getcwd(), PICTURE)


def png_size(path):
    """Read width and height from a PNG header, standard library only."""
    with open(path, "rb") as handle:
        header = handle.read(24)
    if len(header) < 24 or header[:8] != b"\x89PNG\r\n\x1a\n":
        return None
    width = int.from_bytes(header[16:20], "big")
    height = int.from_bytes(header[20:24], "big")
    return width, height


def main():
    source = picture_path()
    if not os.path.isfile(source):
        print(f"missing committed picture: {source}", file=sys.stderr)
        return 1
    dims = png_size(source)
    if dims != (600, 800):
        print(f"picture must be 600x800, got {dims}", file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(OUTPUT), exist_ok=True)
    shutil.copyfile(source, OUTPUT)
    os.chmod(OUTPUT, 0o644)
    size = os.path.getsize(OUTPUT)
    if size > 1024 * 1024:
        print(f"picture over the 1 MiB gate: {size} bytes", file=sys.stderr)
        return 1
    print(f"{SHOP_NAME} No. {SHOP_NUMBER}: wrote {OUTPUT} "
          f"({dims[0]}x{dims[1]}, {size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
