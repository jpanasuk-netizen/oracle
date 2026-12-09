# POLY_DATA_EVAL — Polymarket free data duo vs BTCC lane (2026-09-08)

Verdict: **PARK-DIRECT / ADOPT-PATTERN** (paper research only, no live build, no sync, no donation)

## 1. Existence check (heads only, no sync / signup / donation)

| Service | URL | Status 2026-09-08 | Freshness | Size / cost observed on front page |
|---|---|---|---|---|
| poly_data (warproxxx) | github.com/warproxxx/poly_data | LIVE — README head fetched OK | Current: v2 pipeline (post 2026-04-28 CTF migration; v1 subgraph dead, preserved at `v1-final` tag) | ~1.5M markets via CLOB `/markets` (1000/page, minutes); chain backfill from V2 genesis ~Apr 2026; free tier HyperSync backfill "several hours to a few days", deltas "seconds"; paid Envio token faster. Requires free `HYPERSYNC_API` token (mandatory since 2025-11-03). GPL-3.0, Python/uv, offline pytest. |
| PendulumFlow archive | archive.pendulumflow.com | LIVE — front page head fetched OK | Newest published hour at fetch: `2026-09-03T22` ("within last couple hours"); V3 window 2026-08-18 → 2026-09-03 | V3 "military grade": 2.2B rows/day, hourly; 1 hr ≈ 1.26 GiB / ~119.3M rows; 279B+ total events counted 2026-09-03; 5,364 objects. Free, no signup/key/rate-limit. Donation-run solo — NO donation per rules (spend = gated). Gaps: 72 missing hrs listed (68 with no known source 2026-08-15→08-18). Per-file SHA256SUMS + manifest.json. |

What was NOT done (per task gates): no repo clone, no 3.1M-market overnight sync, no parquet download, no signup, no donation, no wallet.

## 2. Verdict — why PARK direct Polymarket edge

- **Out of lane.** BTCC lane = BTC-only signals (Coinbase/BTCC/Kraken/Kalshi), paper-only 0.2–0.5%, Top-10 card + 3AM triage + GEX paper on file. Direct Polymarket prediction-market edge (politics/culture order flow, 3.1M markets, 288B book events) does not plug into that loop.
- **Cost/scale mismatch.** poly_data first sync = overnight-scale disk/time job (needs Jeremy yes). Archive hour = 1.26 GiB; full history = hundreds of TB — Excel/Sheets won't open it, DuckDB required. No 3.1M sync without Jeremy yes.
- **Claim status: UNVERIFIED.** Author "~$10k/mo strategies" is an income claim with no evidence on file → treat as UNVERIFIED, not a decision input.
- **Action: PARK direct use**, keep pointer (URLs + table above) for future non-BTCC work.

## 3. ADOPT the pattern — mapped to BTC paper research (one section)

The architecture teaches; execution kills. Steal these three moves, BTC-native:

1. **Local trade archive (poly_data → BTC tape).** One-command append-only local CSV of every BTC fill/signal we already see (Coinbase/Kraken/Kalshi paper fills: who/when/price/size/counterparty) + resumable cursor (markets → chain → process order; `cursor_state.json` equivalent). Seconds-per-day deltas, not re-syncs. Tool: existing paper logs + DuckDB, not a new chain indexer.
2. **Book archive (PendulumFlow V3 → BTC L2 snapshots).** Don't store every tick forever — store hourly top-of-book/second snapshots around signals (pre-chart gate already requires pre-chart state; extend it: snapshot spread/depth 60s before + after each paper trigger). SHA-check anything imported. Redundancy lesson: 4–5 recorders → union; ours: 2 venues minimum before trusting a print.
3. **Plain-words quant loop (front-page Claude Code questions → BTCC prompts).** Copy the "five things to try, each with the sentence to hand your AI" format into `BTCC_STRATEGY_PROMPTS.md`: each prompt = one question + expected query/output (e.g. "show slippage vs size for last 50 paper fills", "which hour has worst fill quality"). Evidence required: every prompt result cites its local file + row count.

## 4. Gated next steps (nothing live without Jeremy yes)

1. [GATE] Paper-only BTC tape CSV spec (columns + cursor) — propose, don't build, until Jeremy approves disk/time budget.
2. [GATE] Extend pre-chart gate with 60s book snapshot rule — prompt-only change to BTCC_NEW_PRECHART_GATE.md.
3. [GATE] Add 5 copy-paste quant prompts to BTCC_STRATEGY_PROMPTS.md.
4. Explicit non-goals: no Polymarket market sync, no parquet bulk download, no donation, no live betting/wallet, no paid Envio tier.

*Sources: README head + archive front page fetched 2026-09-08 (heads only). may.crypto X pointer on file. Grok dead till 9/11 — no cross-check.*
