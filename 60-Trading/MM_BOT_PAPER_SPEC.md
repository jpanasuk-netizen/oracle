# MM_BOT_PAPER_SPEC.md — Roan-style multi-agent Market-Making Bot (PAPER-ONLY)

## VERDICT BLOCK (read first)
- Source status: Roan's gated X article (x.com/i/article/2093262358676492288, "use Grok Bot to make a Market Making Bot like Hedge Funds") was NOT accessible — gated, fxtwitter 404. This spec is built from his PUBLIC threads + standard market-making engineering. It is NOT a transcription of the gated article.
- VIABLE PAPER-ONLY: quote engine on real read-only top-of-book (public exchange endpoints, no auth), spread model (Avellaneda-Stoikov / Nash-spread logic from Roan's public game-theory thread), inventory manager, risk guard, execution SIMULATOR (local fills against live quotes), journal writer. All mapped to Hermes cron (heartbeat) + Grok swarm-10 workers.
- BREAKS HOUSE RULES (do not build/run): any live order routing, broker.send_orders, exchange API keys, leverage, real fills, capital deployment. House charter = paper-only trading. Roan's own execution stage (broker.send_orders with position caps) is the part we stub out.

## Architecture (6 components, each a swarm worker)

1. QUOTE ENGINE (grok worker: `coder`)
   - Pulls real top-of-book bid/ask via public read-only endpoints (e.g., Binance/Coinbase public tickers), BTC-USD and a small watchlist.
   - Emits quotes.json every heartbeat: {ts, symbol, bid, ask, bid_sz, ask_sz}.
   - Read-only. No auth headers ever. If endpoint fails → writes last-known-good + error flag.

2. SPREAD MODEL (grok worker: `scout` logic)
   - Fair value = mid. Half-spread = f(volatility, adverse-selection proxy, inventory skew).
   - Roan's public game-theory framing: spread at Nash equilibrium where quoting tighter loses to informed flow, wider loses order flow. We approximate with A-S style: reserve price shifts with inventory, spread scales with sigma.
   - Inputs only from quotes.json + rolling vol state file. No hidden state.

3. INVENTORY MANAGER (grok worker: `builder` logic)
   - Tracks simulated position from local fills only. Skews quotes away from growing inventory (long inventory → quote lower/ask tighter).
   - Hard cap: simulated position ≤ 2% of paper NAV (Roan's own public cap).
   - State: inventory.json (append-only log).

4. RISK GUARD (grok worker: `qa` — independent checker, never the same agent that quotes)
   - Drawdown kill: paper drawdown > 5% → flatten simulated book, write KILL flag, halt quoting until Jeremy resets.
   - Maker/checker split per Roan's public loop thread: signal generator ≠ verifier. Risk guard reads only state files, cannot modify quotes.
   - No bot may mark "ran" without a state-file artifact (house charter rule 1).

5. EXECUTION SIMULATOR (local, deterministic)
   - Fills simulated locally: our simulated bid fills when live market ask ≤ our bid (we're crossed/first in line — conservative), and vice versa. Add simulated fee + slippage buffer.
   - ZERO exchange orders. Zero keys. The simulator is the only thing that "trades."

6. JOURNAL WRITER (grok worker: `watcher`)
   - Every heartbeat appends journal.csv: ts, quote pair, fills, inventory, paper P&L, kill-flag state.
   - Nightly cron digest: fills, adverse-selection estimate (did fills lose mark-out?), spread earned vs paid.

## Mapping to our stack
- Heartbeat: Hermes cron (existing nightly/trading cron lane) → invokes quote pull + sim step.
- Workers: Grok swarm-10 roles already in ~/.grok/agents/*.md — coder (quote engine), scout (spread model research), qa (risk guard verifier), builder (inventory/sim code), watcher (journal + diffs). poster/cleaner unused here.
- All state in HermesVault/60-Trading/mm_bot/ (quotes.json, inventory.json, journal.csv, KILL flag).

## Build order (paper-only, each gated on Jeremy's yes before code)
1. Quote engine + journal (pure read-only) — safe to build on approval.
2. Spread model + simulator backtest on historical intraday.
3. Risk guard + nightly digest.
4. NEVER: live orders, keys, real capital.

## STATUS (2026-09-06)
**BUILT + LIVE (paper-only):** `mm_paper/` — mm_tick.py (one-tick loop), cron d6d60e4e58a0 every 3min, fill-sim + kill-switch tests PASS.
**MULTI-VENUE:** runs against **Kraken AND Coinbase**. `MM_CONFIG=config.kraken.json python mm_tick.py` → Kraken /0/public/Depth (venue-tagged journal entries). Per-venue state files (`*_kraken.json`) prevent cross-contamination; `calibrate.py <config>` recomputes gamma per venue (Kraken σ 4.0bp vs Coinbase 2.9bp). Quote sanity clamp (half-spread ≤ 0.1% of mid). Tests: test_fillsim.py (coinbase) PASS, test_kraken.py PASS, test_killswitch.py PASS. Cron runs Coinbase; Kraken can be added as a second cron with MM_CONFIG set.
