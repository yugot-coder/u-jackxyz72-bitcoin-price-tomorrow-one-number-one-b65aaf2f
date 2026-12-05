#!/usr/bin/env python3
"""Bitcoin Price Tomorrow: One Number, One Reason.

Writes one exact Bitcoin price call for the Binance BTC/USDT daily close
at 00:00 UTC on 7 December 2026 (the day after the entry deadline), plus
one sentence of concrete reasoning.

Call basis (checked live at build time, 2026-12-05 ~16:56 UTC / 23:56 WIB):
- BTC spot ~$42,955, down 15.3% in 24h (CoinGecko).
- 24h range $41,034 - $50,727; 7d change -28.7%; 30d change -46.0%.
- 24h volume ~$117B: a capitulation flush, not an orderly drift.

The call: after a vertical -15.6% flush on record capitulation volume,
forced selling exhausts at the $41,034 intraday low and short-covering
lifts price back toward the $44,000 round level into the 7 December close.
A modest +3% bounce, not a V-shaped recovery and not a straight
continuation of a one-day waterfall.

Standard library only; no network access at run time. The text is fixed
at build time so the two grading runs produce byte-identical output.
"""

import os

ENTRY = (
    "Bitcoin: $44,250 at the 00:00 UTC 7 December close. "
    "The $117B capitulation flush to the $41,034 low exhausts forced sellers, "
    "and short-covering lifts price back toward the $44,000 round level."
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
