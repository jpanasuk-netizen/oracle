# RohOnChain 24/7 Bot Architecture → BTCC Paper Mapping (2026-09-11)

Source: BTCC build "RohOnChain" 24/7 bot architecture (full text in hand, per delegating brief).
Status: DRAFT. Paper-only. Not live. Not an order. Risk 0.2–0.5% per paper trade. BTC paper lane only.

## What the source claims (architecture only — no BTC numbers invented)

6 layers:
1. **Data** — 7 feeds, ~300 agents: equities / Hyperliquid / Polymarket / options / SEC / X / macro.
2. **Monitoring** — filter pre-reasoning, −70% compute claim (source's number, not ours).
3. **Reasoning** — Hypothesis → Backtest (5yr) → Validation (significance).
4. **Orchestration** — Chief-of-Staff NL routing.
5. **Enforcement** — Risk Bot zero-negotiation, 5% drawdown flatten.
6. **Output** — deploy approved + Telegram alert: instrument / Sharpe / drawdown / window / Kelly.

Principles (source): no bot grades own output; kill switches checkable externally.

## BTCC paper mapping (idea only — out-of-lane feeds are research-pattern only)

| Source layer | BTCC paper equivalent |
|---|---|
| 1. Data: 7 feeds / 300 agents | **BTC-only subset.** In-lane: Hyperliquid BTC-perp tape (read-only), X-sentiment veto, macro calendar veto. Out-of-lane feeds (equities / Polymarket / options / SEC) = research-pattern only — they teach filter/monitor shapes, never enter a BTC paper trigger. No 300-agent fleet in this lane. |
| 2. Monitoring: filter pre-reasoning | **Filter-first cost rule.** Data gates reject bad ticks before any logic sees them; no reasoning spend on un-gated input. Source's −70% figure is not adopted as ours — no invented compute numbers. |
| 3. Reasoning: Hypothesis → Backtest 5yr → Validation | **Ladder, no stage-skip.** CANDIDATE (hypothesis) → VALIDATED (backtest, evidence on file) → PAPER → PILOT (`PROALISHKE_3AM_TRIAGE.md`). Validation = independent grader + shuffled-label control must destroy the edge, or the edge isn't real. Builder never grades own paper. |
| 4. Orchestration: Chief-of-Staff NL routing | **NL-routing via Leo dispatch.** Plain-language intents route through a single dispatcher (intent → ledger → route); no side-channel orders. Dispatcher has no authority to skip PAPER→PILOT or widen risk. |
| 5. Enforcement: Risk Bot, 5% DD flatten | **5% → paper-demote rule + 90s deadman.** 5% paper drawdown = demote to PAPER-minimum / halt and re-validate from CANDIDATE — never a live flatten claim (nothing is live). 90s deadman: loop heartbeat monitored; >90s silence flattens all paper positions and halts (per 3AM triage). |
| 6. Output: deploy + Telegram alert | **Alert format with confluence-not-Kelly.** Paper alert fields: instrument / regime / confluence count (0–5) / window / paper size (0.2–0.5%). Kelly is reference-only — never a live sizing input in this lane. No live deploy path from this file. |

## Paper-loop controls (from 3AM triage, no stage skip)

- **Ledger-first**: intent → ledger → route (fill-sim) → reconcile. No ledger entry, no order.
- **Idempotent intent keys**: signal+side+size+bar hash; duplicates rejected — one intent never becomes two paper positions.
- **Broker-truth reconcile**: every simulated fill reconciled vs expected (price/size/stop); unverified stops die here.
- **Regime gate** (`RITONCHAIN_REGIME_ADAPTIVE.md` via `BTCC_STRATEGY_PROMPTS.md`): RANGE only if ADX-14 < 20 AND Hurst-100 < 0.5; TREND if ADX > 25 AND H > 0.5; else STAND (size 0). 3 consecutive confirming readings before any label change.
- **Risk**: 0.2–0.5% of paper NAV per trade; STAND = size 0.
- **Top-10 card + 3AM triage on file**: promotions require evidence; every paper loss becomes an executable gate, not a paragraph.

## KILL list (explicit, non-negotiable)

- **No 300-agent fleet.** No live multi-agent deployment from this file.
- **No live deploy.** PAPER→PILOT ladder only; no signal jumps states on narrative, backtest-only evidence, or impatience.
- **No Kelly-live.** Kelly is a reference field in paper alerts, never a live sizing input.
- **No out-of-lane triggers.** Equities / Polymarket / options / SEC feeds never enter a BTC paper decision — research-pattern only.
- **No invented Sharpe / drawdown / window numbers.** Every promotion claim needs evidence on file.
- No live orders / wallet moves / keys / leverage from this file. Draft only — no publish without jeremy-yes gate. (jackie exception only — named, explicit, never assumed.)

## RitOnchain cross-ref

- `RITONCHAIN_REGIME_ADAPTIVE.md` (tweet 2094705814317752701, archived 2026-09-07, possible same author): ADX + Hurst regime math, 3-confirmation delay, six-bot shape (Regime→Strategy→Risk→Execution→Reconciliation→Dashboard), paper-first. This file reuses its regime gate and independent-grading rule; it does not duplicate the article body.
- Regime math source-of-truth stays in `RITONCHAIN_REGIME_ADAPTIVE.md` via `BTCC_STRATEGY_PROMPTS.md`; loop controls source-of-truth stays in `PROALISHKE_3AM_TRIAGE.md`.

## Provenance

- Source: RohOnChain 24/7 bot architecture full text (in hand per delegating brief; fetch receipt not re-verified here — revisit and attach when accessible).
- Lane files: `GEX_CAGE_PAPER.md` (confluence count, paper-loop controls), `PROALISHKE_3AM_TRIAGE.md` (PAPER→PILOT ladder, 90s deadman), `RITONCHAIN_REGIME_ADAPTIVE.md` (regime gate), `BTCC_STRATEGY_PROMPTS.md` (selector card).
