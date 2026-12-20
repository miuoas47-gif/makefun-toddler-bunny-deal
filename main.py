#!/usr/bin/env python3
"""Toddler's One-Line Negotiation: one funny line, at most 120 characters.

The toddler treats a carrot as a future pet and immediately bills the
parent two bedtime stories for calming the pet down.
"""

import os
from pathlib import Path

LINE = (
    "Mama, if I eat this carrot it turns into a bunny in my tummy, "
    "and he'll hop all night unless you read him two stories."
)

assert "\n" not in LINE and 1 <= len(LINE) <= 120, "one line, 120 chars max"


def main() -> int:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
    except OSError:
        out_dir = Path("output")
        out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
