#!/usr/bin/env python3
"""Entrypoint: copy the front-page image to the harness output directory.

The image (entry.png, drawn by generate.py) sums up the world news of
Thursday 26 November 2026. Standard library only, no network, no
timestamps: two runs write byte-identical output.

Bundled image: entry.png, 117127 bytes, 1024x1024,
sha256 0cd2f28023bae7f923810dd934511cc8a94443af4456bb359d8fbcdb1362b100.
"""
import os
import struct
import sys

MAX_BYTES = 1_048_576
MAX_SIDE = 1024
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def read_image(path):
    with open(path, "rb") as handle:
        data = handle.read()
    if len(data) > MAX_BYTES:
        raise SystemExit(f"entry.png is {len(data)} bytes, over the 1 MiB limit")
    if data[:8] != PNG_MAGIC:
        raise SystemExit("entry.png is not a PNG file")
    width, height = struct.unpack(">II", data[16:24])
    if width > MAX_SIDE or height > MAX_SIDE:
        raise SystemExit(f"image is {width}x{height}, over the 1024x1024 limit")
    return data


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    data = read_image(os.path.join(here, "entry.png"))
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.png")
    with open(out_path, "wb") as handle:
        handle.write(data)
    print(f"wrote {out_path} ({len(data)} bytes)")


if __name__ == "__main__":
    main()
