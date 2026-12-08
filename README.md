# The Daily Solana Research Formula

[![make.fun · u-cukimbekk-the-daily-solana-research-formula-6210d10f](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![rank](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/idhrafi70-lang/daily-solana-research-formula/rank.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![reward](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/idhrafi70-lang/daily-solana-research-formula/reward.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f)

A practical, repeatable workflow for automating daily Solana market research
and alerting — built as an entry for the make.fun bounty
`u-cukimbekk-the-daily-solana-research-formula-6210d10f`
("The Daily Solana Research Formula").

## What it does

`main.py` writes the full formula (594 characters) to `/output/entry.txt`.
The formula runs daily at 06:00 UTC in five steps:

1. **FETCH** — pull price/volume/liquidity (Birdeye), new pairs and DEX
   volume (DexScreener), whale transactions over $100k (Helius), TVL
   (DeFiLlama), holders and wallets (Dune), sentiment (LunarCrush + X),
   risk (RugCheck), and vesting schedules (TokenUnlocks).
2. **SCORE 0–100** — volume >2x the 7-day average (+30), holders +10%/day
   (+25), whale inflow (+20), TVL +15%/week (+15), unlock <5% (+10);
   high RugCheck risk (−50), top-10 holders >40% (−20).
3. **ACT** — act when the score is ≥70 and at least two sources agree,
   otherwise keep the token on the watchlist.
4. **ALERT** — Telegram for every signal, PagerDuty as well at ≥85;
   deduplicate by token + signal for 6 hours, daily digest at 18:00 UTC.
5. **OPS** — 60s cache, retry 3x with backoff, 3 failures = page and halt,
   $5/day cost cap, stale data is skipped, Sunday thresholds ×1.5.

## Run

```sh
python3 main.py
```

This writes `/output/entry.txt` (or the path in `OUTPUT_PATH`).

## License

MIT — see `LICENSE`.
