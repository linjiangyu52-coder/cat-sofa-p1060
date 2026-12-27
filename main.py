"""Write the entry image to /output/entry.png.

The picture: an orange tabby sits beside a teal sofa wearing a face of
complete innocence, one paw raised as if swearing an oath, while the
shredded cushion, the stuffing on its whisker, and the thread still
joining its paw to the tear tell the other story.

The gate wants a whole PNG or JPEG, at most 1 MiB and 1024 by 1024
pixels, so the program checks the PNG header and size before copying
and refuses to hand over an image that would fail.
"""

import os
import shutil
import struct

MAX_BYTES = 1_048_576
MAX_SIDE = 1024
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def png_dimensions(path: str) -> tuple[int, int]:
    """Read width and height from a PNG's IHDR chunk."""
    with open(path, "rb") as handle:
        header = handle.read(24)
    if len(header) < 24 or not header.startswith(PNG_SIGNATURE):
        raise ValueError(f"{path} is not a PNG file")
    if header[12:16] != b"IHDR":
        raise ValueError(f"{path} has no IHDR chunk first")
    width, height = struct.unpack(">II", header[16:24])
    return width, height


def check_gate(path: str) -> None:
    size = os.path.getsize(path)
    if size == 0 or size > MAX_BYTES:
        raise ValueError(f"entry image is {size} bytes, gate allows 1..{MAX_BYTES}")
    width, height = png_dimensions(path)
    if width > MAX_SIDE or height > MAX_SIDE:
        raise ValueError(f"entry image is {width}x{height}, gate allows at most {MAX_SIDE} a side")


def main() -> None:
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    check_gate(source)
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(source, "/output/entry.png")
    check_gate("/output/entry.png")


if __name__ == "__main__":
    main()
