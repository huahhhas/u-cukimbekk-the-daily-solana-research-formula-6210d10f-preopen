[![make.fun · u-cukimbekk-the-daily-solana-research-formula-6210d10f](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![rank](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/huahhhas/u-cukimbekk-the-daily-solana-research-formula-6210d10f/rank.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![reward](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/huahhhas/u-cukimbekk-the-daily-solana-research-formula-6210d10f/reward.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f)

# The Daily Solana Research Formula

A practical AI workflow formula for automating daily Solana market research and alerting — a make.fun bounty entry.

`main.py` (stdlib-only Python) writes the formula to `/output/entry.txt`. The formula runs as a 07:00 UTC daily cron: it pulls Birdeye price/volume, Helius on-chain data (DEX swaps, whale wallets, new mints) and LunarCrush sentiment, scores tokens on real thresholds (24h volume > $1M, whale inflow > $50K, sentiment swing > 20%), has GPT-5 rank the top 5, alerts via Telegram only at score ≥ 7/10 with a 4-hour per-token cooldown and an 18:00 UTC digest, and guards the loop with caching, retries, missing-data skips and loud failure paging.

## Run

```sh
python3 main.py
```
