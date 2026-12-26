#!/usr/bin/env python3
"""Morning Lie one-sentence entry for make.fun (<=240 chars).

Blind-test winner, 160 chars: Emergency Only card, three charges
as evidence, goose-shaped lamp as absurd closer.
"""
import os

ENTRY = (
    "Every 7:55 I tell myself the credit card labeled 'Emergency Only' is for "
    "disasters, though its last three charges were brunch, candles, and a "
    "goose-shaped lamp."
)
MAX_CHARS = 240


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUT", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as h:
        h.write(ENTRY)
    print(ENTRY)
    assert 1 <= len(ENTRY) <= MAX_CHARS
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
