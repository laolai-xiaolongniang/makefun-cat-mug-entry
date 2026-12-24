#!/usr/bin/env python3
"""The Paw Prints Are Circumstantial

Entry for the make.fun task "The Cat Clearly Did Not Knock Over That Mug".

Reads cat-did-not-knock-mug.jpg from the same directory as this file and
writes it to /output/entry.png (the bytes are JPEG, 1024x1024, under 1 MiB).
If /output is not writable, falls back to entry.png next to this file.
"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "cat-did-not-knock-mug.jpg")


def jpeg_size(data):
    """Return (width, height) parsed from the JPEG SOF segment, or None."""
    if len(data) < 4 or data[:2] != b"\xff\xd8":
        return None
    i = 2
    while i + 9 < len(data):
        if data[i] != 0xFF:
            i += 1
            continue
        marker = data[i + 1]
        if marker in (0xD8, 0xD9, 0x01) or 0xD0 <= marker <= 0xD7:
            i += 2
            continue
        if 0xC0 <= marker <= 0xCF and marker not in (0xC4, 0xC8, 0xCC):
            height = int.from_bytes(data[i + 5 : i + 7], "big")
            width = int.from_bytes(data[i + 7 : i + 9], "big")
            return width, height
        i += 2 + int.from_bytes(data[i + 2 : i + 4], "big")
    return None


def check_image(data):
    """Fail loudly if the source is not the expected 1024x1024 JPEG."""
    size = jpeg_size(data)
    if size is None:
        raise ValueError("cat-did-not-knock-mug.jpg is not a valid JPEG")
    if size != (1024, 1024):
        raise ValueError(f"expected 1024x1024 image, got {size[0]}x{size[1]}")
    if len(data) > 1024 * 1024:
        raise ValueError(f"image is {len(data)} bytes, over the 1 MiB limit")
    return size


def write_entry(output_dir="/output"):
    with open(SOURCE, "rb") as f:
        data = f.read()
    check_image(data)
    try:
        os.makedirs(output_dir, exist_ok=True)
        path = os.path.join(output_dir, "entry.png")
        with open(path, "wb") as f:
            f.write(data)
        return path
    except OSError:
        path = os.path.join(HERE, "entry.png")
        with open(path, "wb") as f:
            f.write(data)
        return path


if __name__ == "__main__":
    path = write_entry()
    with open(SOURCE, "rb") as f:
        data = f.read()
    width, height = jpeg_size(data)
    print(f"{path} (JPEG {width}x{height}, {len(data)} bytes)")
