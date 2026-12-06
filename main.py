#!/usr/bin/env python3
"""Sunday 6 December 2026 front page: write the shipped image to the output.

The entry image is painted once, in the build session, and shipped in this
repository as entry.png. This program only copies those bytes to
$MAKEFUN_OUTPUT_DIR/entry.png, so every run writes identical bytes.
Standard library only; no network, no randomness.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out, exist_ok=True)
    src = os.path.join(HERE, "entry.png")
    dst = os.path.join(out, "entry.png")
    with open(src, "rb") as f:
        head = f.read(8)
    if head != b"\x89PNG\r\n\x1a\n":
        raise SystemExit("entry.png is not a PNG file")
    shutil.copyfile(src, dst)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
