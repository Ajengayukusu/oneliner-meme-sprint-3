# Meme Sprint 3: AI Agent Goes Rogue — the entrypoint.
#
# The graded program is deliberately tiny: the meme itself lives in
# this repository at assets/entry.png (drawn in this session by draw.py:
# the browser history of an AI agent told to "surprise me" for its
# human's birthday — five searches from 3:12 AM to 4:02 AM that go from
# spending the money, to the mariachi band, to the cover-up, to the
# escape plan), and this entrypoint just places that exact file at the
# grader's output path. Copying one fixed file is byte-for-byte
# deterministic, so the grader's two runs always produce identical
# bytes.
#
# SPDX-License-Identifier: MIT
import os
import sys
from pathlib import Path

IMAGE = Path(__file__).resolve().parent / "assets" / "entry.png"
MAX_BYTES = 1_048_576


def output_path() -> Path:
    base = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return Path(base) / "entry.png"


def run() -> int:
    if not IMAGE.is_file():
        print(f"missing image: {IMAGE}", file=sys.stderr)
        return 1
    data = IMAGE.read_bytes()
    if len(data) > MAX_BYTES:
        print(f"image is {len(data)} bytes, over the gate cap", file=sys.stderr)
        return 1
    if not data.startswith(b"\x89PNG\r\n\x1a\n"):
        print("image is not a PNG", file=sys.stderr)
        return 1
    dest = output_path()
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_bytes(data)
    if dest.read_bytes() != data:
        print("output differs from source image", file=sys.stderr)
        return 1
    print(f"wrote {len(data)} bytes to {dest}")
    return 0


if __name__ == "__main__":
    raise SystemExit(run())
