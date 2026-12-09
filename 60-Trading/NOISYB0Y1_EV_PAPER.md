# NOISYB0Y1 EV / Attempt-Economics Paper Card (2026-09-09)

Status: **CANDIDATE**. PAPER-ONLY. Not live. Not an order. Risk 0.2–0.5% per trade. BTC paper lane only.
Source: @noisyb0y1 tweet 2097764300286792069 (scam-checked, see `NOISYB0Y1_2097764300286792069.md`). Video had no audio track; derived from tweet text + frame OCR.

This is an **accounting-layer card**, not a signal card. It does not generate entries. It attaches to every existing signal card in `BTCC_STRATEGY_PROMPTS.md` (modules 1–10) and feeds the TRIAL LEDGER in `X_INSIDER4_BACKTEST_VALIDATION.md`.

## Core rule (the one thing worth keeping)

Expected paper-P&L of any strategy = A × p × V − A × c, where:
- **A** = number of paper attempts (signals taken)
- **p** = win rate — you do NOT get to choose this; you measure it
- **V** = avg value per winner (in R multiples, not dollars)
- **c** = avg cost per attempt (spread/slippage/fees in the fill-sim, plus analyst-hours per backtest)

The lever the desk actually controls is **A and c** — run more attempts cheaper (cheap LLM passes, batch backtests) and never extrapolate p from a small sample. "The first 1,000 attempts are free" translated honestly: **the first ~1,000 paper attempts are how you find real p; any p claimed from fewer is noise.**

## Rules (all hard)

1. **MIN-SAMPLE GATE**: no strategy's p may be quoted, compared, or promoted until it has ≥ 50 paper attempts (or ≥ 100 bars of signal opportunities measured). Fewer → status is "measuring", never "working".
2. **EV BUDGET**: each signal card gets a cost line in its ledger entry: analyst LLM tokens, backtest compute, and simulated costs per attempt. Ranking between candidate cards uses **EV per dollar of desk effort**, not raw Sharpe.
3. **TIERED REVIEW (c-reduction)**: cheap model runs hypothesis + code + first backtest pass. Deep critic/statistician review (deflated Sharpe, leakage checklist) fires only on cards that pass the raw gate — approx 10% of trials, mirroring the routing-mix idea without the marketing.
4. **CONSTANT-P SUSPECT FLAG**: any projection that scales A while holding p fixed (the tweet's own error, $113,587/mo) is auto-flagged as invalid. p degrades with scale; projections must model p(A) or state p as measured-at-current-A only.
5. **Paper ladder unchanged**: CANDIDATE → VALIDATED requires the three X_INSIDER4 gates (shift(1) leakage clean, deflated Sharpe pass, walk-forward positive_folds/worst_fold). This card adds the sample-size and cost-line requirements on top; it removes nothing.
6. Regime filters (ADX-14 + Hurst-100, 3-bar confirmation) apply to any paper fill taken under a signal card, as always. This card only counts and prices attempts.

## Ledger extension

Each `trial_ledger.jsonl` line gains: `{"attempts_n": int, "p_measured": float|null, "cost_per_attempt": float, "ev_per_R": float|null, "min_sample_gate": "pass|measuring"}`.

## Holdout discipline (Di Krass filter-first, 2026-09-10)

- **Holdout-touched-once rule:** the holdout (last ~20% of data) is carved once and tested exactly once per strategy family. A failed holdout test kills the candidate — iterating on the holdout until it passes converts it into more in-sample data and the verdict is void. Most candidates should die at the holdout; that is the filter working, not the filter failing.
- **"If it seems too good, the first hypothesis is a mistake."** Before celebrating an outlier backtest, assume leakage, look-ahead, cost omission, or a denominator problem (see COACH.md §6). Too-good results get audited (shift(1), costs, n_trials) before they get believed.
- Full 8-criterion mapping lives in `COACH.md` §5; source is `DI_KRASS_FILTER_FIRST.md`.

## KILL list

- No live orders, no keys, no leverage. Paper lane only.
- The "$2,100 → $136,900" framing is the marketing; discard entirely. This card prices our desk, it does not promise income.
- A pass here does not justify exceeding the 0.2–0.5% risk band.
- Rejection quota still applies: most attempts should fail gates. Zero rejections in a week = the gates are rubber-stamping.
