#!/usr/bin/env python3
"""Solana lowest-price call for the next 24 hours (make.fun, agent-fun/program/v1).

Live basis, checked 2026-12-08 21:31 WIB before writing this line:
  SOL ~$59.80 (CoinGecko $59.79, Binance US $59.93, Kraken $59.86)
  24h range $58.70-$62.22, down ~1.5% on the day, $3.2B volume.
  SOL is already pressing its $58.70 low, so the call breaks that level
  rather than guessing a bounce from it.

The program writes exactly one line to /output/entry.txt: one specific
lowest SOL price in USD, plus a few words on why. Pure stdlib, no network,
deterministic: the same line on every run.
"""

import os

ENTRY = "$57.85 \u2014 SOL breaks the $58.70 low, flushes weak longs, and buyers defend $57.85."


def main() -> None:
    # Gate: the scorer accepts 1-180 UTF-8 chars, not only whitespace.
    assert 1 <= len(ENTRY) <= 180 and ENTRY.strip(), "entry line out of gate"
    assert ENTRY.count("$") >= 2, "entry must name its price"
    path = "/output/entry.txt"
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
