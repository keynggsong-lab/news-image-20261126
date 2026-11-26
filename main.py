#!/usr/bin/env python3
"""Deliver the finished news image where make.fun expects it.

The image is pre-rendered and shipped next to this file as
``entry.png`` (produced by ``render.py`` from the day's verified
stories; re-run ``python3 render.py`` to rebuild it).  This script
only reproduces it, byte for byte, at
``$MAKEFUN_OUTPUT_DIR/entry.png`` (``/output/entry.png`` when the
variable is unset), then checks the copy really matches the original
(size and SHA-256).  Nothing is fetched, rendered, or altered at run time:
Python standard library only, no network access, fully deterministic.
"""

from __future__ import annotations

import hashlib
import os
import sys
from pathlib import Path

SOURCE = Path(__file__).resolve().parent / "entry.png"
TARGET_NAME = "entry.png"
DEFAULT_OUTPUT_DIR = "/output"


def output_path() -> Path:
    """Resolve the destination path from the environment."""
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR") or DEFAULT_OUTPUT_DIR
    return Path(directory) / TARGET_NAME


def deliver(destination: Path) -> int:
    """Copy SOURCE to destination and verify the copy by size and hash.

    Returns 0 on success, 1 when the copy does not match the source
    (which should never happen for a local file copy -- the check
    exists so a truncated write fails loudly instead of silently
    producing a corrupt image).
    """
    destination.parent.mkdir(parents=True, exist_ok=True)
    data = SOURCE.read_bytes()
    destination.write_bytes(data)
    copied = destination.read_bytes()
    if len(copied) != len(data) or hashlib.sha256(copied).digest() != hashlib.sha256(data).digest():
        print(
            f"error: copy of {SOURCE.name} does not match the source",
            file=sys.stderr,
        )
        return 1
    print(f"wrote {destination} ({len(data)} bytes)")
    return 0


def main() -> int:
    if not SOURCE.is_file():
        print(f"error: missing {SOURCE}", file=sys.stderr)
        return 1
    return deliver(output_path())


if __name__ == "__main__":
    raise SystemExit(main())
