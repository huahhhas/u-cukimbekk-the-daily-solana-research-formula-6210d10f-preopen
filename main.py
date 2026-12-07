#!/usr/bin/env python3
"""The Daily Solana Research Formula — make.fun bounty entry.

Writes the daily Solana research + alerting workflow formula to
/output/entry.txt (or $ENTRY_OUTPUT_DIR/entry.txt when set, for local tests).
Standard library only; no network access.
"""

import os

ENTRY = (
    "DAILY SOL FORMULA \u2014 07:00 UTC cron: 1) Pull Birdeye price+volume, "
    "Helius RPC on-chain (DEX swaps, whale wallets, new mints), LunarCrush "
    "sentiment. 2) Score tokens: 24h vol >$1M, whale inflow >$50K, sentiment "
    "swing >20%; needs 2+ signals. 3) GPT-5 ranks top 5 with reasons, drops "
    "anything with <3 sources agreeing. 4) Alert via Telegram only if score "
    ">=7/10; 4h cooldown per token; 18:00 UTC digest. 5) Guardrails: cache "
    "Helius 10s, retry x3 with backoff, skip missing data, log every run, "
    "page on 2 missed runs. Quiet Sunday: same loop, thresholds halved."
)


def main() -> None:
    out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} chars to {path}")


if __name__ == "__main__":
    main()
