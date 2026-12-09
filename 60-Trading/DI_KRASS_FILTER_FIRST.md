# Di Krass — "Your Own AI Trading Agent, Built in a Weekend. Most of What It Finds Is Noise."

Source: https://x.com/Di_Krass_/status/2098014011254325306 (article 2097606523769761792, 2026-09-10)
Summary tweet: https://x.com/Di_Krass_/status/2098046421652119693 (video)
Subject: Shaun Overton (converts trader ideas to code)
Scam check: No product pitch, no funnel, no affiliate. Author explicitly disclaims profit promises and cites real literature (Engle-Granger 1987, Heston 1993, Fama-French, Cohen/Malloy/Pomorski 2012, Bailey/López de Prado, Harvey/Liu/Zhu). Legit educational content. USE.

## Core thesis
- The generator (strategy discovery via AI) is the easy half. The filter that says NO is the hard half — and almost nobody builds it.
- Testing N candidates at t>2.0 yields ~N/20 false positives by construction. Scaling the generator without scaling the filter scales false discoveries proportionally.

## The 8 filter criteria (the part that matters)
1. t-stat > 3.0, not 2.0 (Harvey/Liu/Zhu) — cuts false positives ~50/1000 → ~1/1000
2. Minimum 100 trades — no sample, no verdict
3. OOS/IS decay ratio ≥ 0.5 — if OOS Sharpe < half of in-sample, you fitted the past
4. ≥ 60% of walk-forward folds profitable
5. Correlation to deployed strategies < 0.5 — else portfolio = one bet ×10
6. Costs subtracted before every judgement (fees+spread+slippage, e.g. 13bps all-in)
7. Capacity check: size vs ADV — edge that dies at $5k size is a hobby
8. Recency check: is the newest fold the weakest? Decaying edge = found too late

## The 4 real mispricing categories
1. Statistical arbitrage (cointegration / Ornstein-Uhlenbeck spread reversion)
2. Volatility mispricings (IV vs realized, Heston)
3. Factor residuals (Fama-French alpha)
4. Insider cluster signals (Cohen/Malloy/Pomorski — cluster buys in tight window)

## Build order (filter FIRST)
1. Clean data + written TRIAL LOG (log every hypothesis incl. discards — track the denominator)
2. Cost model function before any strategy
3. Walk-forward harness — sanity check: must fail a coin flip/random walk
4. Holdout (last 20%), carved once, touched exactly once
5. THEN the generator — one category, not four
6. t>3.0 + mandatory trial-count in every report
7. Single holdout test — most die here, that's the system working
8. Paper trade weeks with live costs; backtest-vs-paper gap = your self-deception estimate

## Stack
- Model layer (GPT-6/grok-4-class) — interchangeable, pick on cost/context/tools
- Runtime layer (agent platform or cron VPS)
- YOUR layer: trial log, holdout discipline, cost model, thresholds, harness — the only layer that lasts
- 4 bot roles minimum: Scanner, Researcher, Validator, Reporter
- READ-ONLY market data access. No broker keys, no withdrawal permissions.

## Code included (in article)
- net_return() cost model (fee_bps=5, slippage_bps=8)
- walk_forward() harness with random-walk sanity check
- validate() with trials.jsonl append log returning n_trials
- PairsStrategy (fit-on-train only, coint→None, z>2 entry, z<0.5 exit, z>4 stop, max_hold=3×half-life)

## BTCC application notes
- Reinforces NOISYB0Y1 lesson already in the board: min-sample ≥50 before quoting p (this article says 100 for full verdicts).
- The 8 criteria map cleanly onto BTCC_STRATEGY_PROMPTS.md gating; paper-only per house rule.
- Access rule matches house posture: BTCC stays paper-only, no live keys.
