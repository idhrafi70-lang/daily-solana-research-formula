# The Daily Solana Research Formula

[![make.fun · u-cukimbekk-the-daily-solana-research-formula-6210d10f](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![rank](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/idhrafi70-lang/daily-solana-research-formula/rank.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![reward](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/idhrafi70-lang/daily-solana-research-formula/reward.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f)

Second evening revision of this make.fun entry, rebuilt on
8 December 2026 after blind round 1 ranked the previous formula
289 of 2553.

## What changed in the second revision

- A market-regime circuit breaker: if SOL falls 10% in 24 hours,
  signals pause instead of firing altcoin alerts into a liquidation.
- The alert payload is named: score, thesis and risks.
- The daily cadence is explicit. All three were paid for by
  telegraphic compression only; no source, weight, veto, routing,
  dedupe, cap or fail-safe was removed.
- Variants that failed head-to-head validation and were discarded:
  a LunarCrush sentiment source, a Sunday volume rule, and an
  evaluation loop that retunes weights. The shipped text won a
  reference-judge comparison in both presentation orders.

## What changed in the first evening revision

- ACT is finally defined: a score of 70 or more with two sources
  agreeing raises an alert and a paper-trade log entry. It never
  auto-buys. Anything weaker stays on the watchlist.
- GPT-4o has a concrete job now: a thesis plus the risks for each
  of the top 5 tokens, not a vague explanation.
- Rate limits degrade to a named fallback: when Birdeye answers
  429, DexScreener supplies the pair data instead of the run dying.
- Staleness has a number: data older than 15 minutes skips the
  token, rather than an undefined stale flag.
- Traded out to pay for those four fixes inside 600 characters:
  the 18:00Z digest and the Sunday volume rule.

## The loop that stayed

Fetch at 06:00Z from Birdeye, DexScreener, Helius, DeFiLlama, Dune,
RugCheck and TokenUnlocks, with a $50k liquidity floor. Score 0-100
on volume, holder growth, whale inflow, TVL growth and unlock size;
RugCheck Danger vetoes outright and top-10 concentration over 40%
costs 20 points. Alerts route to Telegram, with PagerDuty at 85 or
above, deduplicated per token for 24 hours and capped at 5 a day.
Operations stay fail-loud: three retries, then page and halt;
RugCheck errors block; a $5 daily cost cap; a 07:00Z dead-man
switch; and a 24-hour outcome evaluation closing the loop.

## Validation before replacing the live formula

Scored against the live text on a 27-point rubric from the judge
brief (25/27 vs 22/27); an independent reference judge picked the
new text in both presentation orders.

## Run it

```sh
python3 main.py
```

Writes the 595-character formula to `/output/entry.txt`,
deterministically, inside the 1-600 character gate.
