#!/usr/bin/env python3
"""Daily Solana Research Formula.

Writes the workflow formula (a practical workflow for automating daily
Solana market research and alerting) to /output/entry.txt.

Run:  python3 main.py
"""

import os

# Kit gate: /output/entry.txt must be UTF-8, 1-600 characters, and not
# whitespace-only. Enforce it here so a bad edit fails loudly instead of
# silently producing an invalid entry.
MIN_ENTRY_CHARS = 1
MAX_ENTRY_CHARS = 600

ENTRY = (
    "06:00 UTC daily. 1) FETCH: Birdeye (price/vol/liq), DexScreener (new pairs, DEX vol), "
    "Helius (whale tx >$100k), DeFiLlama (TVL), Dune (holders, wallets), LunarCrush+X (sentiment), "
    "RugCheck (risk), TokenUnlocks (vests). 2) SCORE 0-100: vol >2x 7d avg +30, holders +10%/d +25, "
    "whale inflow +20, TVL +15%/wk +15, unlock <5% +10; RugCheck high -50, top10 >40% -20. "
    "3) ACT if >=70 + 2 sources agree, else watchlist. 4) ALERT: Telegram; >=85 also PagerDuty; "
    "dedupe token+signal 6h, digest 18:00 UTC. 5) OPS: 60s cache, retry 3x backoff, 3 fails=page+halt, "
    "$5/day cap, stale=skip, Sun thresholds x1.5."
)


def main() -> None:
    if not (MIN_ENTRY_CHARS <= len(ENTRY) <= MAX_ENTRY_CHARS):
        raise ValueError(
            f"ENTRY is {len(ENTRY)} chars; must be {MIN_ENTRY_CHARS}-{MAX_ENTRY_CHARS}"
        )
    if not ENTRY.strip():
        raise ValueError("ENTRY must not be whitespace-only")
    out = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
