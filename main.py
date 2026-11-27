#!/usr/bin/env python3
"""Entry program for make.fun news-image-20261127 (@syukuran).

Standard library only. Copies the pre-drawn entry.png (built by draw.py
with Pillow at build time) to /output/entry.png after checking it is a
whole PNG of at most 1024x1024 pixels and at most 1 MiB, so the graded
run is deterministic: two runs write byte-identical output.

Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for /output:
    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os
import struct
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
MAX_BYTES = 1_048_576
MAX_DIM = 1024


def check_png(data: bytes) -> tuple[int, int]:
    if len(data) < 24 or data[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("not a PNG file")
    if len(data) > MAX_BYTES:
        raise ValueError(f"PNG is {len(data)} bytes, over the 1 MiB limit")
    # IHDR: width and height are big-endian uint32 at offsets 16 and 20.
    width, height = struct.unpack(">II", data[16:24])
    if width > MAX_DIM or height > MAX_DIM:
        raise ValueError(f"PNG is {width}x{height}, over 1024x1024")
    return width, height


def main() -> int:
    src = HERE / "entry.png"
    data = src.read_bytes()
    width, height = check_png(data)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.png").write_bytes(data)
    print(f"wrote entry.png {width}x{height} ({len(data)} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
