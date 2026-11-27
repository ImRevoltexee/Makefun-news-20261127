#!/usr/bin/env python3
"""Validate entry.png (PNG or JPEG) and copy it to the output directory.

Stdlib only. Reads entry.png beside this file by default, checks the image
signature and dimensions (PNG IHDR or JPEG SOF0/SOF2), enforces
<=1024x1024 and <=1048576 bytes, then writes the exact same bytes to
$MAKEFUN_OUTPUT_DIR/entry.png (default /output/entry.png).
Exits 1 for a non-image or invalid image.
"""
import os
import struct
import sys

MAX_DIM = 1024
MAX_BYTES = 1048576
PNG_SIG = b"\x89PNG\r\n\x1a\n"


def png_dims(data):
    if len(data) < 24 or not data.startswith(PNG_SIG):
        return None
    if data[12:16] != b"IHDR":
        return None
    width, height = struct.unpack(">II", data[16:24])
    return width, height


def jpeg_dims(data):
    if len(data) < 4 or data[0:2] != b"\xff\xd8":
        return None
    i = 2
    while i + 4 <= len(data):
        if data[i] != 0xFF:
            return None
        # Skip any 0xFF fill bytes before the marker code.
        j = i + 1
        while j < len(data) and data[j] == 0xFF:
            j += 1
        if j >= len(data):
            return None
        marker = data[j]
        i = j - 1
        if marker in (0xC0, 0xC2):  # SOF0 / SOF2
            if i + 9 > len(data):
                return None
            height, width = struct.unpack(">HH", data[i + 5:i + 9])
            return width, height
        if marker in (0xD8, 0x01) or 0xD0 <= marker <= 0xD9:
            i += 2
            continue
        seg_len = struct.unpack(">H", data[i + 2:i + 4])[0]
        if seg_len < 2:
            return None
        i += 2 + seg_len
    return None


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    try:
        with open(src, "rb") as f:
            data = f.read()
    except OSError as e:
        print(f"error: cannot read {src}: {e}", file=sys.stderr)
        return 1
    if len(data) == 0 or len(data) > MAX_BYTES:
        print("error: size out of range", file=sys.stderr)
        return 1
    dims = png_dims(data) or jpeg_dims(data)
    if dims is None:
        print("error: not a valid PNG or JPEG image", file=sys.stderr)
        return 1
    width, height = dims
    if not (0 < width <= MAX_DIM and 0 < height <= MAX_DIM):
        print(f"error: dimensions {width}x{height} exceed limit", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.png"), "wb") as f:
        f.write(data)
    return 0


if __name__ == "__main__":
    sys.exit(main())
