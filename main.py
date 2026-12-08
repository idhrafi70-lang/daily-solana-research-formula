#!/usr/bin/env python3
"""Daily Solana Research Formula (revised entry, 2026-12-08).

Writes the workflow formula (a practical workflow for automating daily
Solana market research and alerting) to /output/entry.txt.

Revision vs the live entry: named model (GPT-4o explains top5), RugCheck
Danger as a veto with fail-closed err=block, liquidity universe filter,
429 backoff, dead-man switch, 24h token dedupe, alert cap, 24h outcome
eval, and a Sunday volume rule that no longer multiplies the action
threshold. Entry is exactly 600 chars; the guard below enforces the gate.

Run:  python3 main.py
"""

import os

# Kit gate: /output/entry.txt must be UTF-8, 1-600 characters, and not
# whitespace-only. Enforce it here so a bad edit fails loudly instead of
# silently producing an invalid entry.
MIN_ENTRY_CHARS = 1
MAX_ENTRY_CHARS = 600

ENTRY = (
    "06:00Z. 1) FETCH: Birdeye (price/vol/liq), DexScreener (new pairs), Helius (whale tx >$100k), "
    "DeFiLlama (TVL), Dune (holders), RugCheck (risk), TokenUnlocks (vests); liq>$50k. "
    "2) SCORE: vol >2x 7d avg +30, holders +10%/d +25, whale inflow +20, TVL +15%/wk +15, unlock <5% +10; "
    "RugCheck Danger=veto, top10 >40% -20. GPT-4o explains top5. 3) ACT >=70 + 2 sources agree, else watchlist; log+24h eval. "
    "4) ALERT: Telegram; >=85 also PagerDuty; dedupe token 24h, max 5/day, digest 18:00Z. "
    "5) OPS: 429 backoff, 3x retry->page+halt, RugCheck err=block, $5/d cap, stale=skip token, deadman 07:00Z, Sun vol>3x."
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
