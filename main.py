#!/usr/bin/env python3
"""Entry point: validate entry.png and copy it to the output directory.

Stdlib only, no network. Running twice produces byte-identical output.
Usage: MAKEFUN_OUTPUT_DIR=<dir> python3 main.py

Final entry.png sha256:
fd127b527276045ade485ed4e8f5a6849a067d57f5ad95dbcfe91ca6e3f9407d
"""

import hashlib
import os
import shutil
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
MAX_BYTES = 1024 * 1024
MAX_SIDE = 1024


def fail(msg):
    print("error:", msg, file=sys.stderr)
    sys.exit(1)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        fail("MAKEFUN_OUTPUT_DIR is not set")
    if not os.path.isfile(SRC):
        fail("entry.png not found next to main.py")
    data = open(SRC, "rb").read()
    if len(data) > MAX_BYTES:
        fail("entry.png is %d bytes, over the 1 MiB limit" % len(data))
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        fail("entry.png is not a PNG file")
    if len(data) < 33 or data[12:16] != b"IHDR":
        fail("entry.png has no IHDR chunk")
    width, height = struct.unpack(">II", data[16:24])
    if width > MAX_SIDE or height > MAX_SIDE:
        fail("entry.png is %dx%d, over the 1024x1024 limit" % (width, height))
    if width != 1024 or height != 1024:
        fail("entry.png must be 1024x1024, got %dx%d" % (width, height))
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")
    shutil.copyfile(SRC, dest)
    digest = hashlib.sha256(data).hexdigest()
    print("entry.png %dx%d %d bytes sha256=%s" % (width, height, len(data), digest))
    print("copied to", dest)


if __name__ == "__main__":
    main()
