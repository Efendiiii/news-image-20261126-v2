#!/usr/bin/env python3
"""news-image-20261126 v2 entry: copy the front-page poster to output.

The poster (entry.png, 1024x1024) ships in this repository. The program
uses only the standard library, needs no network, and copies the image
to /output/entry.png (or $MAKEFUN_OUTPUT_DIR for local runs). It then
checks the copy is a whole PNG of the expected size. Both grader runs
copy the same bytes, so the two runs always agree.
"""
import os
import shutil
import sys

IMAGE = "entry.png"
SIZE = (1024, 1024)


def out_dir():
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def check_png(path):
    with open(path, "rb") as fh:
        head = fh.read(33)
    if head[:8] != b"\x89PNG\r\n\x1a\n" or head[12:16] != b"IHDR":
        raise ValueError("not a PNG file: " + path)
    w = int.from_bytes(head[16:20], "big")
    h = int.from_bytes(head[20:24], "big")
    if (w, h) != SIZE:
        raise ValueError("bad size %dx%d, expected %dx%d"
                         % (w, h, SIZE[0], SIZE[1]))
    return w, h


def main():
    src = os.path.join(os.path.dirname(os.path.abspath(__file__)), IMAGE)
    if not os.path.isfile(src):
        print("missing source image: " + src, file=sys.stderr)
        return 1
    if os.path.getsize(src) > 1048576:
        print("source image over 1 MiB", file=sys.stderr)
        return 1
    os.makedirs(out_dir(), exist_ok=True)
    dest = os.path.join(out_dir(), IMAGE)
    shutil.copyfile(src, dest)
    w, h = check_png(dest)
    print("wrote %s (%dx%d)" % (dest, w, h))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
