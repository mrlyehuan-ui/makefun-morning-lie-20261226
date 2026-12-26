#!/usr/bin/env python3
"""Morning Lie one-sentence entry for make.fun (<=240 chars).

Ten-round polish winner, 207 chars: Emergency Only card, Maya
with receipts, morning lie survives breakfast.
"""
import os

ENTRY = (
    "At 7:55 I swear the 'Emergency Only' card shields chaos; Maya, my "
    "coupon-clipping, lamp-coveting neighbor, waves receipts—$42 brunch, "
    "$13 candles, $79 lamp, $214 rescue—so the morning lie survives breakfast."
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
