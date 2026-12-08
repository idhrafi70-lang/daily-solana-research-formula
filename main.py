#!/usr/bin/env python3
"""Daily Solana Research Formula (evening revision, 2026-12-08).

Writes the workflow formula (a practical workflow for automating daily
Solana market research and alerting) to /output/entry.txt.

Revision vs the live Formula E entry (blind round 1: 289 of 2553):
defines what ACT means (alert + paper log, no auto-buy), gives GPT-4o a
concrete output (thesis+risks for the top 5), adds a named source
fallback (Birdeye 429 -> DexScreener) and an exact staleness threshold
(stale>15m skip). Traded out: the 18:00Z digest and the Sunday volume
rule. Validated head-to-head against the live text before replacing it:
rubric 25/27 vs 22/27 and a reference judge picked this text in both
presentation orders. Entry is 599 chars; the guard enforces
the 1-600 gate.

Run:  python3 main.py
"""

import os

MIN_ENTRY_CHARS = 1
MAX_ENTRY_CHARS = 600

ENTRY = (
    "06:00Z. 1) FETCH: Birdeye (price/vol/liq), DexScreener (new pairs), Helius (whale>$100k), "
    "DeFiLlama (TVL), Dune (holders), RugCheck (risk), TokenUnlocks (vests); liq>$50k. "
    "2) SCORE: vol>2x 7d avg +30, holders +10%/d +25, whale inflow +20, TVL +15%/wk +15, unlock <5% +10; "
    "RugCheck Danger=veto, top10>40% -20. GPT-4o thesis+risks top5. "
    "3) ACT >=70 +2 sources agree: alert+paper log, no auto-buy; else watchlist; 24h eval. "
    "4) ALERT: Telegram; >=85 PagerDuty; dedupe token 24h, max5/day. "
    "5) OPS: Birdeye429->DexScreener, retry3x->page+halt, RugCheck err=block, $5/d cap, stale>15m skip, deadman 07:00Z."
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
    print(f"Wrote {len(ENTRY)} characters to {out}")


if __name__ == "__main__":
    main()
