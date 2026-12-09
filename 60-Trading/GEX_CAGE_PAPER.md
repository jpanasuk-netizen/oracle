# GEX Cage → BTCC Paper Adaptation (2026-09-08)

Source: https://x.com/x_insider4/status/2097344687807910169
Author: @x_insider4 (3,082 followers). Tweet JSON fetched live 2026-09-08 via api.fxtwitter → `/tmp/xinsider.json` (39,837 bytes, code 200; 60 likes / 1 RT / ~1,474 views at fetch).
Video: 21.7s twimg mp4 (not downloaded — heavy). Thumbnail only: `gex_cage_thumb.jpg` (79KB, same folder) ← `https://pbs.twimg.com/amplify_video_thumb/2097344611257651200/img/39wk49tq_Ko_rku7.jpg`.

Status: DRAFT. Paper-only. Not live. Not an order. Risk 0.2–0.5% per trade. BTC paper lane only.

## What the source claims (no numbers invented for BTC)

- Claim: Claude mapped QQQ options-dealer hedging structure and built a bot trading it live on MotiveWave, NQU6 futures.
- QQQ levels (Jul 21 '26 map, strikes $682–$722 — QQQ-only, do NOT port to BTC):
  - Call wall $705 (+40M gamma; dealers short calls sell pushes above) → resistance
  - Max pain $701 (expiry worthlessness point)
  - Put wall $700 (dealers short puts buy dips) → support
  - Gamma flip $697 (below: support → acceleration down)
- Cage thesis: the four levels form a range that price bounces inside until expiry; entries confidence-scored + numbered (sell 29,300 red / buy 28,850 blue on their NQ chart); DOM clusters 29,057 / 29,069 used for entry timing.
- Bot maxim: "does not predict — trades the dealer-built cage."

## BTCC paper mapping (idea only — mechanics do NOT transfer)

| Source concept | BTCC paper equivalent |
|---|---|
| Call/put walls | BTC **zones** from public BTC order-book / volume clusters only. QQQ gamma ≠ BTC signal. |
| Max pain | No BTC equivalent — journal as sentiment veto at most, never a trigger. |
| Gamma flip $697 | **Regime gate** from the strategy card (`BTCC_STRATEGY_PROMPTS.md`): RANGE only if ADX-14 < 20 AND Hurst-100 < 0.5; TREND if ADX > 25 AND H > 0.5; else STAND (size 0). 3 consecutive confirming readings before any label change. |
| Cage bounce entries | Mean-reversion module #2 ONLY: z-score fade to rolling mean, exit on mean or stop. Dies on breakouts — off when ADX > 25. |
| Confidence score | **Confluence count** (0–5, one point each): (1) RANGE regime confirmed ×3 bars, (2) price at mapped zone edge, (3) z-score beyond entry threshold, (4) BTC book/DOM cluster aligns, (5) no sentiment veto. Score < 3 = no paper entry. Score is a count, not a probability — never a prediction claim. |
| DOM clusters | BTC public book clusters only (read-only). Timing aid inside an already-gated paper setup, never standalone signal. |

## Paper-loop controls (from 3AM triage, no stage skip)

- **Ledger-first**: intent → ledger → route (fill-sim) → reconcile. No ledger entry, no order.
- **Idempotent intent keys**: every order intent hashed (signal+side+size+bar); duplicate keys rejected before routing — one intent can never become two paper positions.
- **Broker-truth reconcile**: every simulated fill reconciled vs expected (price/size/stop); unverified stops die here.
- **PAPER → PILOT ladder** (`PROALISHKE_3AM_TRIAGE.md`): CANDIDATE → VALIDATED → PAPER → PILOT → LIVE → RETIRED. No stage-skipping on narrative, backtest-only evidence, or impatience. A signal in PAPER cannot take PILOT-sized risk.
- **90s deadman**: loop heartbeat monitored; >90s silence flattens all paper positions and halts.
- **Independent grading**: builder never grades own paper; shuffled-label control must destroy the edge or the edge isn't real.
- **Risk**: 0.2–0.5% of paper NAV per trade; max single paper position 20–25% NAV; STAND = size 0.

## KILL list (explicit, non-negotiable)

- **No live NQ / futures.** BTC paper lane only. No venue orders, no keys, no leverage.
- **No MotiveWave live.** Source's live-execution stack is reference only — architecture teaches, execution KILLs.
- **No QQQ-gamma-as-BTC-signal.** QQQ call/put/flip numbers stay on QQQ. BTC zones come from BTC public data only. No invented BTC gamma numbers.
- **No prediction claims.** Confidence = confluence count, not win probability. The bot "trades the cage" only when the regime gate says RANGE.
- No live orders / wallet moves from this file. Draft only — no publish without jeremy-yes gate. Evidence required for every promotion claim. (jackie exception only — named, explicit, never assumed.)

## Provenance

- Tweet JSON: `/tmp/xinsider.json` (live fetch 2026-09-08, code 200).
- Thumbnail: `gex_cage_thumb.jpg` (this folder). Full 21.7s video deliberately not fetched.
- Regime math: `RITONCHAIN_REGIME_ADAPTIVE.md` via `BTCC_STRATEGY_PROMPTS.md` (211 lines). Loop controls: `PROALISHKE_3AM_TRIAGE.md` (56 lines).
