# MMT (MMT_Official_) — "Scripting v3: The Whole Market Is Now Scriptable"

Source: https://x.com/MMT_Official_/status/2098093000593166456 (article 2097729467762323456, 2026-09-11)
Scam check: PLATFORM RELEASE ANNOUNCEMENT (marketing) — not educational. MMT is a trading terminal; the article pitches their v3 scripting engine + AI Agent + MCP server. No funnel trap per se, but treat perf claims (9.4x median speedup) as vendor benchmarks. House interest = the MCP integration, not the marketing.

## What v3 is
- Statically typed browser scripting language (v2 was JS, single handler). Compile-time checks, null-safe (`chart.close ?? 0.0`).
- Multiple concurrent subscriptions = multiple clocks in one file (1m handler + 4h confirmed handler + per-print tape handler).

## 8 data subscriptions (raw market, not summaries)
- `data.trades`: every print (price/size/side, minSize filter) — whale-print maps
- `data.book`: bids/asks, imbalance(), depth() — wall trackers
- `data.volume`: profile, poc(), valueArea()
- `data.ohlcv`: candles w/ buy+sell volume split
- `data.oi`, `data.cvd`, `data.vd`: open interest, cumulative delta, per-bar delta
- `data.stat`: liquidations by side/delta/total, funding, mark price
- Realtime tape: all plans. Historical tape: Ultra only.

## Backtest in-script
Same script runs as strategy; replays across loaded history modeling fees, slippage, leverage. Never sends real orders. (Paper-first philosophy — matches house doctrine.)

## AI Agent + MCP (the house-relevant part)
- Built-in Agent writes v3 from plain English; BYO model key (Anthropic/OpenAI/xAI/Google/etc., stored encrypted server-side).
- **MMT runs a standard MCP server**: "Claude Code sets up in one line; Codex and every MCP client connect with URL + token." 39 tools — reads candles w/ volume split, loads history, writes v3 scripts, compile-checks, attaches to charts.
- **Token scoping**: read-only / full-control / full-control+archive. No order execution, no exchange access, no publishing. (Read-only scope = house-compatible.)

## Performance claims (vendor-benchmarked, unverified)
Top-10 scripts on 10k bars: median 9.4x speedup vs v2; Session Levels 198.89ms→1.63ms; The Oracle 1,319.88ms→147.76ms.

## House application notes (BTCC lane)
- MCP server + read-only scope = BTCC bot could connect to MMT as a data/analysis surface (paper-only unchanged; MMT tokens grant no order execution anyway).
- Raw tape + OI/CVD/liquidation subscriptions = richer inputs than our current candle-level data for VPIN/order-flow experiments (VPIN was no-op on candles — this is the fix path, but historical tape needs Ultra plan).
- 21 worked examples at docs.mmt.gg/scripting (OI regimes, CVD divergence, absorption, session ranges).
- Decision needed (Jeremy): whether MMT becomes a BTCC data source (free tier first, read-only token) or stays parked.

## BTCC REVIEW (2026-09-11, paper-only eval)

**Verdict: PARK** — right fix, wrong plan economics; revisit only if Jeremy approves a paid tier or the free tier's realtime tape alone is enough to justify a read-only token signup (needs Jeremy).

**(1) Which subscriptions upgrade existing paper experiments**

| Sub | Upgrades what | Value for us |
|---|---|---|
| `data.trades` | **The VPIN fix.** VPIN_FILTER_RESULTS.md concluded the 0.65 threshold is a no-op on hourly candles (VPIN max 0.333, 50.5% zero-volume bars; failure is the BVC candle proxy, not the math). Real per-print tape (price/size/side) with minSize filter is exactly the tick data the backtest report said to source. | High |
| `data.oi` | New dimension entirely — we run nothing OI-aware today. Pairs with `data.stat` liquidations for regime context the trend card could gate on. | Medium |
| `data.cvd` / `data.vd` | Per-bar buy/sell split beats Yahoo volume zeros; CVD divergence is a plausible confirmation filter for the trend card. But it's still bar-aggregated — doesn't fix VPIN. | Medium |
| `data.book` | Wall/imbalance trackers — interesting, but our paper cards have no book-level logic to upgrade. | Low now |
| `data.volume` (profile/poc/VA) | Value-area context; nice-to-have, not blocking. | Low |
| `data.stat` | Liquidations + funding — good regime filter candidate. | Medium |
| `data.ohlcv` | Parity with what we already have (yfinance), plus buy/sell split. | Baseline |

VPIN no-op verdict: **yes, `data.trades` (raw tape) is the genuine fix path** — OI/CVD help elsewhere but only per-print data restores real BVC classification.

**(2) Free-tier limits vs our needs**

- Realtime tape: available on ALL plans — so live VPIN filtering on incoming prints is free-tier feasible.
- Historical tape: **Ultra only.** Our workflow is backtest-first (VPIN backtest used 2y of history). Without historical tape we can replay VPIN only forward-collected paper tape — weeks of accumulation before any verdict.
- In-script backtest engine models fees/slippage and never sends orders (matches house doctrine), but it replays *loaded history* — which for tape means Ultra.
- Vendor perf claims (9.4x) unverified, irrelevant to the verdict.

**(3) Plan + scope token if unparked**

- Scope: **read-only token** only (MMT tokens grant no execution anyway; house rule: read-only vendor tokens). MCP server + 39 tools would let the BTCC bot query candles/OI/CVD directly.
- Plan: free tier for a live-tape VPIN paper experiment (no signup without Jeremy's explicit OK); Ultra only if/when a forward-collected tape sample justifies historical replay — do not buy for the backtest-first workflow as-is.
- Alternative while parked: keep collecting free realtime tape via read-only MCP if Jeremy approves the token; cost = one read-only signup, no payment.
