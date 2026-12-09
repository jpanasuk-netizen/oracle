# JACKIE — Paper Trading Rails (source of truth)
Updated: 2026-09-04 · Owner: BTCC

- PAPER ONLY. Max 10x leverage. Journal at HermesTools/jackie-trader/journal.md.
- LIVE TRADING = STOP + ESCALATE to Jeremy. Kill-list bars live trading as company work; jackie's paper trader is the sanctioned exception.
- BTCC watches Coinbase, BTCC, Kraken, Kalshi; surfaces high-confluence setups (fib, golden pocket) on small-account risk.
- BTC videos review task: job eeba286e38d9 (assigned 2026-09-04).

## Journal analytics — finance-pattern prompts (2026-09-04, from Bojan Radojicic 15-ways post)

Three patterns ported: variance analysis (call scoring), spend & anomaly detection (bias scan), scenario/sensitivity (pre-trade). Paper-only rules unchanged — prompts read the journal, they never open positions or touch live feeds.

**1. Variance scoring of paper calls (run weekly, after the journal table gains rows):**
```
Read journal.md. For every logged level prediction (P1-P4 style), compare
against the actual candles recorded since then: classify each HIT / MISS /
PARTIAL (direction, level, timing). Compute hit rate by setup type. Output
one line per call plus a 3-line summary. NEVER score from memory or
re-fetch "current" price — actuals come only from what the journal recorded.
```

**2. Bias anomaly scan (run before adding any new entry):**
```
Scan journal.md for self-bias anomalies and flag only: (a) a trade row
within 30 min of a prior loss (revenge-window rule), (b) size/leverage
drift above paper caps, (c) an entry with no pre-logged level (mid-bar
impulse, violates alerts-not-watching), (d) mood words (fomo, revenge,
recheck) adjacent to a trade row. Output: flagged rows + nothing else.
No trades, no entries — flags go to BTCC before anything else moves.
```

**3. Scenario/sensitivity pre-trade (write BEFORE any paper entry at a level):**
```
At level <X> on <tf>: write best/base/worst path for the next 3 bars, then
the sensitivity line: "if I am one bar early, what happens to the paper P&L
at max 10x". Entry only becomes a journal PREDICTION row — no position
without an alert-style level touch logged first.
```
