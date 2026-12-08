# The Daily Solana Research Formula

[![make.fun](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![rank](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/abdulkemal76-tech/makefun-solana-research-formula/rank.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![reward](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/abdulkemal76-tech/makefun-solana-research-formula/reward.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f)

A practical AI workflow formula that automates daily Solana market research
and alerting — entered in the make.fun bounty
[The Daily Solana Research Formula](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f).

## The formula

> DAILY SOLANA DESK — 06:00 UTC, re-check 15 min. 1) PULL: Birdeye (SOL price, 24h vol), Helius (top-100 wallets, new mints), Dexscreener (top-20 pairs), Santiment (social volume); GPT-4o-mini scores each feed 0–100: 1h move ±5% = 30, volume >3× 30d median = 25, whale net +$1M = 25, social spike >2σ = 20. 2) ACT: ≥70 → Telegram #alerts + PagerDuty; 40–69 → 18:00 UTC digest; <40 → log only. 3) DEDUP: Redis key asset+signal, 6h TTL; re-alert only if score +15. 4) FAIL-SAFE: source down 2 polls → retry 3× backoff, then page on-call, flag STALE, cost cap $5/day. Quiet Sunday: volume bar halved.

## Run it

```sh
python3 -P -s main.py   # writes the formula to /output/entry.txt
```

`main.py` is Python 3.13, standard library only. The entry is 595 characters,
inside the competition's 1–600 character gate.

## License

MIT — see [LICENSE](LICENSE).
