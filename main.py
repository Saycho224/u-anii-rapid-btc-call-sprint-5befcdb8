#!/usr/bin/env python3
"""Rapid BTC Call Sprint — one committed Bitcoin price call.

Writes a single-line call to /output/entry.txt: direction, price level,
timeframe, and the signal behind it. Stdlib only, deterministic.
"""

import os
import sys

ENTRY = (
    "Bitcoin makes one more low to $40,000 within 48 hours as ETF "
    "outflows and forced selling keep buyers sidelined after the "
    "$46,000 break."
)


def main() -> int:
    # Gate self-check (mirrors the sealed scorer): 1-160 chars, one line.
    if not (1 <= len(ENTRY) <= 160):
        raise ValueError(f"entry is {len(ENTRY)} chars, must be 1-160")
    if "\n" in ENTRY or "\r" in ENTRY or not ENTRY.strip():
        raise ValueError("entry must be a single non-blank line")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
