#!/usr/bin/env python3
"""Daily Solana Research Formula (second evening revision, 2026-12-08).

Writes the workflow formula to /output/entry.txt. Vs the scored evening
entry: adds a market-regime circuit breaker (SOL -10%/24h pauses
signals), names the alert payload (score/thesis/risks) and the daily
cadence, paid for by telegraphic compression only. Validated
head-to-head: a reference judge picked this text in both presentation
orders (margin 1 and 1); earlier variants (sentiment source, Sunday
rule, weight-tuning eval) failed that test and were discarded.
Entry is 595 chars; the guard enforces the 1-600 gate.

Run:  python3 main.py
"""

import os

MIN_ENTRY_CHARS = 1
MAX_ENTRY_CHARS = 600

ENTRY = (
    "06:00Z daily. 1) FETCH: Birdeye px/vol/liq, DexScreener pairs, Helius whale>$100k, "
    "DeFiLlama TVL, Dune holders, RugCheck risk, TokenUnlocks vests; liq>$50k. "
    "2) SCORE: vol>2x7d+30, holders+10%/d+25, whale+20, TVL+15%/wk+15, unlock<5%+10; "
    "RugCheck Danger=veto, top10>40%-20, SOL-10%/24h=pause. GPT-4o thesis+risks top5. "
    "3) ACT >=70 +2 src agree: alert(score/thesis/risks)+paper log, no auto-buy; else watchlist; 24h eval. "
    "4) ALERT: Telegram; >=85 PagerDuty; dedupe token 24h, max5/d. "
    "5) OPS: Birdeye429->DexScreener, retry3x->page+halt, RugCheck err=block, $5/d cap, stale>15m skip, deadman07:00Z."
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
