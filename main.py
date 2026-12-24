#!/usr/bin/env python3
"""The Paw Prints Are Circumstantial.

Entry for the make.fun bounty "The Cat Clearly Did Not Knock Over That Mug".

The square picture in this repository (cat-did-not-knock-mug.jpg) is an
AI-generated image created for this bounty. It shows a house cat sitting
calmly beside a freshly knocked-over coffee mug, wearing its most
convincing innocent face, with a trail of coffee paw prints leading
straight to the cat.

Running this script verifies the bundled picture and writes it out as
``entry.jpg`` next to this file, so the entry picture can be reproduced
from the repository alone with no network access and no dependencies
beyond the Python standard library.
"""

import hashlib
import shutil
import struct
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "cat-did-not-knock-mug.jpg"
OUTPUT = HERE / "entry.jpg"


def jpeg_size(data: bytes) -> tuple[int, int]:
    """Return (width, height) of a JPEG from its SOF marker, stdlib only."""
    if data[:2] != b"\xff\xd8":
        raise ValueError("not a JPEG file")
    pos = 2
    while pos + 4 <= len(data):
        if data[pos] != 0xFF:
            raise ValueError("corrupt JPEG marker stream")
        marker = data[pos + 1]
        length = struct.unpack(">H", data[pos + 2 : pos + 4])[0]
        # Start-of-frame markers carry the dimensions (excluding DHT/JPG/DAC).
        if marker in (0xC0, 0xC1, 0xC2, 0xC3, 0xC5, 0xC6, 0xC7,
                      0xC9, 0xCA, 0xCB, 0xCD, 0xCE, 0xCF):
            height, width = struct.unpack(">HH", data[pos + 5 : pos + 9])
            return width, height
        pos += 2 + length
    raise ValueError("no JPEG start-of-frame marker found")


def main() -> int:
    if not SOURCE.exists():
        print(f"missing entry picture: {SOURCE}", file=sys.stderr)
        return 1

    data = SOURCE.read_bytes()
    width, height = jpeg_size(data)
    if width != height:
        print(f"entry picture is not square: {width}x{height}", file=sys.stderr)
        return 1

    shutil.copyfile(SOURCE, OUTPUT)
    digest = hashlib.sha256(data).hexdigest()
    print("The Paw Prints Are Circumstantial")
    print(f"entry picture: {OUTPUT.name} ({width}x{height}, {len(data)} bytes)")
    print(f"sha256: {digest}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
