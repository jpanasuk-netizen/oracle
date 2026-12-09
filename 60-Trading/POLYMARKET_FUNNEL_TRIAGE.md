# lksmlabc Polymarket "arbitrage bot" — TRIAGE (Leo, 2026-09-05)

Source: x.com/lksmlabc/status/2096403509302178108

## VERDICT: SCAM/FUNNEL — KILL. Do not install, do not connect wallet, do not touch the Telegram bot.

## Red flags (5)
1. **98% win rate over 502 predictions** on 15-minute BTC markets — statistically absurd; no real latency edge survives publication, fees, and slippage at that rate.
2. **Affiliate links everywhere** — polymarket.com/?r=xml (ref code) and Telegram bot with start=ref_000000 (tracked referral). The post IS the sales funnel.
3. **The actual product is a Telegram copy-trading bot** (PolyCop_BOT) — copy-trading "smart wallets" on Polymarket = classic front-running-your-fills scheme; the smart wallet sees YOUR copy order first.
4. **"Money printer" framing** — every house kill-list keyword.
5. **The described edge (Binance price-delay arbitrage)** — a real phenomenon but: 15m markets on Polymarket have thin liquidity, taker fees, and the moment a GitHub repo publicizes the edge it's competed away. The $55,840 screenshot is unverifiable.

## House rules triggered
- Kill trading farms / new pipelines (19-day cash war charter).
- No gambling-adjacent pipes (Kalshi was paper-only by exception; this is real-money prediction gambling).
- No wallet connections (MoneyBot guardrail).

## Only salvage (read-only, educational)
The GitHub repo's architecture — binance/Polymarket price-diff detection — could be studied as an example for the PAPER-ONLY MM simulator (MM_BOT_PAPER_SPEC.md): how to detect cross-venue price divergence and simulate whether a fill would have existed. Zero Polymarket interaction. Not scheduled; note only.

## Disposition
Nothing installed. No cron. Flagged in Jeremy's chat + btcc lane file. If the repo is ever referenced again: read-only study of diff-detection code only.
