#!/usr/bin/env python3
"""The Daily Solana Research Formula — make.fun entry.

Writes the final formula to /output/entry.txt (UTF-8, 1-600 chars).
Stdlib only. No network, no files read: the entry text lives here.
"""

import os

ENTRY = (
    "DAILY SOLANA DESK \u2014 06:00 UTC, re-check 15 min. "
    "1) PULL: Birdeye (SOL price, 24h vol), Helius (top-100 wallets, "
    "new mints), Dexscreener (top-20 pairs), Santiment (social volume); "
    "GPT-4o-mini scores each feed 0\u2013100: 1h move \u00b15% = 30, "
    "volume >3\u00d7 30d median = 25, whale net +$1M = 25, "
    "social spike >2\u03c3 = 20. "
    "2) ACT: \u226570 \u2192 Telegram #alerts + PagerDuty; "
    "40\u201369 \u2192 18:00 UTC digest; <40 \u2192 log only. "
    "3) DEDUP: Redis key asset+signal, 6h TTL; re-alert only if score +15. "
    "4) FAIL-SAFE: source down 2 polls \u2192 retry 3\u00d7 backoff, "
    "then page on-call, flag STALE, cost cap $5/day. "
    "Quiet Sunday: volume bar halved."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 600, f"entry is {len(text)} chars, must be 1-600"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote /output/entry.txt ({len(text)} chars)")


if __name__ == "__main__":
    main()
