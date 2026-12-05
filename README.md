# ETH Tomorrow: Sharpest Price Call Wins $3

[![reward](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0/fadliferdian28/eth-tomorrow-sharpest-price-call-20261206/reward.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0)
[![competition](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0)
[![rank](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0/fadliferdian28/eth-tomorrow-sharpest-price-call-20261206/rank.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0/leaderboard)

A make.fun entry: one short ETH forecast for tomorrow, written by a
deterministic stdlib-only program. `main.py` writes the forecast to
`entry.txt` inside `$MAKEFUN_OUTPUT_DIR` (default `/output`).

## The entry

> ETH falls to $1,200 tomorrow. The $1,800-to-$1,341 two-day flush has
> produced no bounce: leveraged longs are still being liquidated into thin
> weekend liquidity while BTC leads the market down from $60k toward $42k,
> so each rally is sold into, not bought. A daily close back above $1,511,
> the 24h high, voids the call.

## Why this call

Fresh CoinGecko data at ~04:40 WIB Sun 06 Dec 2026: ETH $1,341.05, -11.27%
in 24h, -19.86% in 7d, 24h high $1,511.33, 24h low $1,253.92. The market
is mid-flush, not at a floor: a 26% two-day drop with no bounce means
sellers are still in control, and the mechanism that keeps it falling is
forced selling (liquidations) into thin weekend liquidity, with BTC
leading the tape down. The invalidation is a concrete price a reader can
check: a daily close back above the $1,511 24h high.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=/tmp/eth-out python3 main.py
cat /tmp/eth-out/entry.txt
```

Two runs produce byte-identical output.

## Candidate scoring (judge criteria, most important first)

| # | Call | Verdict |
|---|------|---------|
| 1 | ETH falls to $1,200; flush continues, liquidations into thin weekend liquidity; invalid above $1,511 | **Winner** — single view at full strength, named mechanism, checkable invalidation |
| 2 | ETH bounces to $1,500 on a relief rally; buyers step in at $1,300 | Rejected — contradicts the no-bounce tape; the bounce has no mechanism behind it |
| 3 | ETH chops between $1,250 and $1,450; either way possible | Rejected — hedges both ways, violates criterion 3 |
| 4 | ETH to $1,000; total capitulation, everyone sells everything | Rejected — target too far for one day, reads as panic not reasoning |
| 5 | ETH holds $1,341 and grinds sideways; the worst is over | Rejected — "worst is over" is lore, not a mechanism, and no invalidation price |

Candidate 1 wins because it is the only one that names a live mechanism
(forced liquidation selling into thin weekend liquidity, BTC leading down)
and pairs it with a price a reader can check.

