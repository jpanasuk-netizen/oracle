# Backtest Validation Gate — x_insider4 quant-stack adaptation (2026-09-09)

Status: DRAFT. Paper-only. Not live. Not an order. Risk 0.2–0.5% per trade. BTC paper lane only.
Source: @x_insider4 tweet 2094086302849179706 + X article 2094078837889945600 (extracted: `X_INSIDER4_2094086302849179706.md`, body in `_tmp_article.txt`).

This is a **validation-layer card**, not a signal card. It gates every strategy card in `BTCC_STRATEGY_PROMPTS.md` (modules 1–10) and the GEX Cage adaptation (`GEX_CAGE_PAPER.md`) before any paper strategy earns the VALIDATED stage of the PAPER ladder.

## The five-role pipeline (paper-desk adaptation)

| Role | Prompt spine | House owner |
|---|---|---|
| Hypothesis | "Give me a mechanism, not a pattern." Every card must state its economic reason or it does not get coded. | Strategy Bot prompt card, step 4 `reason` field |
| Code | Vectorized backtest; **signals shifted `shift(1)`**; costs included; no loops. | Backtest Bot (coder) |
| Critic | "Find every way this backtest lies. Do not reassure me." Run the 8-leakage checklist below on every backtest. | qa (builder never grades own work — already house law) |
| Statistician | Deflated Sharpe (Bailey & López de Prado) against the trial count from the TRIAL LEDGER. | NEW — see below |
| Risk | Size for the path. 0.2–0.5% house band, not the article's 1%. | reconcile (already owns) |

## Hard gates (all three must pass before CANDIDATE → VALIDATED)

1. **Leakage gate**: critic checklist clean — signal shifted one bar; no same-bar close used as entry; costs included; no survivorship bias; no parameter tuned on the test window.
2. **Deflated Sharpe gate**: Sharpe deflated for N trials from the TRIAL LEDGER must clear the bar. Every parameter tweak counts as a trial — the ledger is the count, not memory.
3. **Walk-forward gate**: judge on `positive_folds` and `worst_fold`, never the aggregate. A strategy that made everything in one fold and bled in the rest is a lottery ticket, not an edge.

## Heuristics (paper-desk red flags)

- Sharpe > 2 on daily BTC data = suspected leakage; > 3 = treat as certain leakage. Re-run with shift check before believing it.
- "Every AI-generated backtest showing Sharpe above 3 was missing shift(1)" — assume same for ours until proven otherwise.
- Kill condition is written **before** deployment (e.g. "worst_fold < 0 or DD > X% over N paper days → RETIRED"), while still objective.

## New operating artifacts

1. **TRIAL LEDGER** (`trial_ledger.jsonl`, this folder, created on first use): one line per backtest run — `{"ts","card","params","sharpe_raw","sharpe_deflated","folds_positive","worst_fold","leakage_check":"pass|fail"}`. Any promotion claim to VALIDATED must cite its ledger line. Lying to this count only works on yourself.
2. **Critic checklist** (paste into every Backtest Bot run): shift(1) on signals; costs included; no same-bar fills; test data untouched by tuning; entry price knowable at decision time; no silent re-index; costs at realistic paper spread; no in-sample parameter pick.
3. **Rejection quota**: running many hypotheses and rejecting most is the job working, not failing. A week with zero rejections means the critic gate is rubber-stamping.

## KILL list

- No live orders, no keys, no leverage. Paper lane only.
- The "$200K quant stack" framing is marketing — nothing here predicts. Validation gates reject; they never size up.
- Deflated Sharpe is a reject filter, not a profit forecast. A pass does not justify exceeding the 0.2–0.5% risk band.
- No publish / promotion claims without ledger evidence + jeremy-yes gate (jackie exception only — named, explicit).

## Provenance
- Tweet + article JSON: api.fxtwitter, live fetch 2026-09-09, code 200.
- Overlap audit: `X_INSIDER4_BRIEF.md` (same folder).
