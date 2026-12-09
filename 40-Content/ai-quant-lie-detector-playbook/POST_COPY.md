# @Jasper_Black — Why Winning Trades Blow Up AI Bots (6-Slide Infographics — DRAFT ONLY)

All 6 dark-terminal infographic slides (`1600×2000`): `slide-01.png` through `slide-06.png` in this folder.

> **How to post cleanly (`+` -> `Post all`):** Open X composer -> paste Tweet 1 + attach `slide-01.png` -> click **`+` (Add another post)** -> paste Tweet 2 + `slide-02.png` -> repeat through Tweet 7 -> hit **Post all** once so slides stay `1 -> 7` in order.

---

## Tweet 1/7 — Hook + `slide-01.png`
```text
Everyone on X shares AI backtests claiming Sharpe > 3.0. Almost nobody audits how their bots lie to them.

We tested 17,488 real BTC hourly bars, caught a quant filter firing 0.0% of the time, and built a paper-only lie detector. Here is the full breakdown (all open in Oracle):
```

## Tweet 2/7 — Quadrant 3: The Account Killer + `slide-02.png`
```text
Rule 1 (Decision Quadrant): A good decision can lose. A bad decision that wins kills your account.

Getting paid for FOMO or skipping a filter trains the exact habit that blows up later. If Quadrant 3 wins exceed 10% of a week, halt iteration and grade process only.
```

## Tweet 3/7 — The Dead VPIN Filter Receipt + `slide-03.png`
```text
Negative receipt across 17,488 hourly BTC bars (2 years, 50.5% zero-volume):

On synthetic runs, VPIN cleared our 0.65 cutoff cleanly (0.53 chop vs 0.79 informed). On real hourly bars, VPIN maxed at 0.333 — 0.0% fires. Total no-op. Killed before deploy.
```

## Tweet 4/7 — The 6-Stage AI Backtest Lie Detector + `slide-04.png`
```text
Rule of thumb from auditing LLM backtests: any AI script hitting Sharpe > 3.0 was missing shift(1).

Our 6 gates:
1. Economic mechanism before code
2. Strict shift(1) + real costs
3. Log discarded n_trials forever
4. t > 3.0 bar
5. OOS/IS decay >= 0.50
6. Test holdout ONCE
```

## Tweet 5/7 — One-Way Node Graph + Read-Only Sensors + `slide-05.png`
```text
Never rely on prompt promises for risk control. Enforce separation in code:

Research -> Critic QA (builder never grades self) -> Risk Veto (0.2-0.5% band) -> Read-only telemetry.

We pair that with zero-key spoof detectors like kraken-flow & trenchnet.
```

## Tweet 6/7 — Attempt Economics & Rejection Quotas + `slide-06.png`
```text
Generators are cheap. The filter that says NO is what scales.

We grade desk effort via EV = A*p*V - A*c, block constant win-rate extrapolation as invalid, and enforce a rejection quota: zero killed strategies in a week means the validator is broken.
```

## Tweet 7/7 — Open Research Links & Disclaimer
```text
Open research specs & read-only tools (paper-only, zero live keys):

- Decision Rubric + Gates: https://github.com/jpanasuk-netizen/oracle
- Fake-Wall Detector: https://github.com/jpanasuk-netizen/kraken-flow
- Watch-Only Tracker: https://github.com/jpanasuk-netizen/trenchnet
```
