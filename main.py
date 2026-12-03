#!/usr/bin/env python3
"""Answering 'Apakah semua air sama?' in a single Indonesian line.

Running this module drops the line into a file called entry.txt
inside whichever folder MAKEFUN_OUTPUT_DIR points at. When that
variable is absent the folder falls back to /output.
"""

from pathlib import Path
import os

LINE = (
    "Tidak: air mata asin, air hujan ikhlas, air mineral naik harga "
    "sejak pakai botol bagus, dan air keran tetap setia meski tak "
    "pernah dipuji."
)


def emit_line() -> Path:
    folder = Path(os.getenv("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    # Write bytes directly so no trailing newline sneaks in.
    target.write_bytes(LINE.encode("utf-8"))
    return target


if __name__ == "__main__":
    assert LINE.strip(), "line must contain visible text"
    assert len(LINE) <= 150, f"line is {len(LINE)} chars, over the 150 limit"
    written_to = emit_line()
    print(f"saved to {written_to} ({len(LINE)} characters)")
