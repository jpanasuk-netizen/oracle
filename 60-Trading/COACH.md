# COACH.md — Decision-Grading Doctrine (BTCC Paper Trading Loop)

> **PAPER-ONLY.** This file grades DECISION QUALITY. It never sizes trades, never
> opens positions, never suggests real-money entry. Every output carries the
> `PAPER-ONLY` watermark. No real money, no exchange connections, no spend-capable keys.

**Core law:** *A good decision can lose, a bad decision can win — only one teaches.*

---

## 1. The Decision Quadrant

Grade every closed trade on two axes: process (was the decision good?) and
outcome (did the trade win?).

| | **Good outcome** | **Bad outcome** |
|---|---|---|
| **Good decision** | ✅ Quadrant 1 — reproduce the process, don't worship the result | ✅ Quadrant 2 — **variance.** Keep executing. A+ setups lose ~40% of the time |
| **Bad decision** | ☠️ Quadrant 3 — **THE ACCOUNT KILLER.** Flag loudest. Getting paid for a mistake builds the habit that eventually destroys the account | ⚠️ Quadrant 4 — cheap tuition. Bad luck on a bad call is the least dangerous quadrant |

**Quadrant 3 rule:** any bad-decision/good-outcome trade gets a loud flag in the
daily log. It must be nameable ("that was a FOMO entry that worked"), never
celebrated. If quadrant 3 exceeds ~10% of weekly trades, the loop is learning
the wrong lessons — halt strategy iteration and re-grade process only.

## 2. Daily Review Protocol

Run once per day against yesterday's paper trades in `GRAID_LEDGER.jsonl`.

**Ledger record format** (one JSON object per line):
```json
{"ts": "...", "market": "...", "features": {...}, "predicted_probability": 0.0, "resolved_outcome": "win|loss", "brier": 0.0}
```

For each trade, grade **1–5** on four process dimensions:
1. **Setup quality** — did the trade match a strategy card (trend / mean-rev / breakout) with its stated entry criteria, or was it an improvised entry?
2. **Regime alignment** — was the regime filter respected? (trend: ADX>25 + Hurst>0.5; mean-rev: ADX<20; breakout: confirmed regime before entry)
3. **Risk sizing** — position risk within the 0.2–0.5% band? Sized from stop distance, not conviction?
4. **Exit discipline** — exited per plan (target/stop/time) or emotionally (moved stop, early cut, rode a loser)?

Decision grade = min of the four scores. A 3 on any dimension caps the trade at 3.

Then produce exactly:
- **ONE bias observed** — name it from the ledger: overconfidence (over-sizing after wins), revenge entries (re-entry within minutes of a stop-out), FOMO at VPIN spikes (chasing flow-toxicity signals instead of fading them), stop-dragging, or skip-the-filter.
- **ONE hard question for today** — a single, answerable question that targets yesterday's weakest dimension. Example: "Two of three entries today came without the ADX filter confirming — what check blocks that tomorrow?"

Keep the review to one page. No trade-by-trade essays.

## 3. Weekly Rollup

**Win-rate is vanity. Decision-grade distribution is the metric.**

Aggregate the week's grades:
- **Target: >70% of trades graded good-decision (grade ≥3 on all four dimensions), regardless of outcome.**
- Report the quadrant mix, not the P&L. A profitable week that is 30% quadrant 3 is a failing week.
- Track Brier score trend alongside grades — improving calibration with stable decision grades is the healthy signature.
- One weekly bias theme (the most repeated daily bias) and one process change proposed for next week — maximum one change; batching changes destroys attribution.

## 5. Di Krass 'filter-first' mapping (added 2026-09-10)

Source: `DI_KRASS_FILTER_FIRST.md` (Shaun Overton via Di Krass, 2026-09-10). Thesis: the generator is the easy half; the filter that says NO is what scales. The 8 validator criteria mapped against our existing rubric:

| # | Filter-first criterion | Where it lands here | Verdict |
|---|---|---|---|
| 1 | t-stat > 3.0 (not 2.0) | Not currently stated. X_INSIDER4 gate uses deflated Sharpe; no explicit t threshold | **Tightens** — adopt t>3.0 as the significance bar for any promoted card; deflated Sharpe alone can sit under it |
| 2 | ≥ 100 trades min sample | NOISYB0Y1 min-sample gate is ≥ 50 attempts | **Tightens** — 50 stays the "measuring" floor, but a full verdict ("working") needs ≥ 100 |
| 3 | OOS/IS decay ≥ 0.5 | Walk-forward positive_folds/worst_fold gate exists but no decay ratio | **Tightens** — add: OOS Sharpe < half of IS Sharpe = "you fitted the past" = reject |
| 4 | ≥ 60% of folds profitable | Walk-forward gate counts positive folds but sets no floor | **Tightens** — set explicit ≥ 60% positive-folds floor |
| 5 | Correlation to deployed strategies < 0.5 | Module table prevents same-regime stacking (one of {1,7} live), but no numeric correlation gate | **Gap** — pairs/arb cards especially; add corr<0.5 vs already-promoted cards before promoting |
| 6 | Costs subtracted before every judgement | Fill-sim + reconciliation + cost line per attempt (rule 2 here) | **Aligned** — already house practice (fees+spread+slippage in every judgement) |
| 7 | Capacity check vs ADV | Absent — paper lane never sized the question | **Gap (low stakes paper-only)** — note edge that dies at small size is a hobby; matters if any card is ever unlocked |
| 8 | Recency check (newest fold weakest = decaying edge) | Matches the SPY-momentum replication lesson in the tweet archive (edge weakened late 2025) | **Adopt** — newest-fold weakness is a kill/caution signal, not a footnote |

Conflicts: none hard. Items 1–4 are strict tightenings of the existing X_INSIDER4 ladder; 5, 7, 8 are new gates. Item 2 changes the NOISYB0Y1 threshold semantics (50 = measuring, 100 = verdict) — noted on that card too.

## 6. Trial-denominator discipline (Di Krass / Bailey–López de Prado)

**Every backtest logged with its trial count. A Sharpe from trial 400 is not a Sharpe from trial 4.**

- A t-stat (or Sharpe) is only meaningful relative to how many hypotheses were tried before it. 400 trials at t>2.0 ⇒ ~20 false positives by construction; the 8-criterion t>3.0 bar assumes you know the denominator.
- Every backtest, paper run, and card promotion logged in the ledger carries `n_trials` — the cumulative count of hypotheses tested on this desk for that strategy family, including discards. No `n_trials` field = the result is invalid for promotion.
- Discarded/rejected hypotheses count in the denominator. Not logging failures is how the denominator stays fictitiously small.
- Promotion rule of thumb: the effective bar rises with the trial count. If a card clears t>3.0 at n_trials=5 but everything else that week failed, treat it with the same suspicion as a t>2.0 hit at n_trials=400.
- This extends the NOISYB0Y1 `attempts_n` field (attempts by one card) to the desk level: `n_trials` = all hypotheses tested in the family, discarded included.

## 8. RuujSs loop/graph engineering — signal lifecycle doctrine (added 2026-09-11)

Source: RuujSs article 2094863867713347584 ("How to Use Loop and Graph Engineering to Build an Alpha Engine", 88 blocks; full text archived `_tmp_ruujss_text.txt` in 60-Trading; intel digest in `BTCC_INTEL_AEGIS_LOOP.md`). Thesis: **the best ops are built around infrastructure that manages signals, not around signals.** Maps directly onto this file's decision-grading doctrine.

**Architecture points adopted as doctrine:**

1. **Five-stage lifecycle, not two.** Every signal moves through Discovery → Validation → Deployment → Decay → Retirement. A backtest covers only the first two. Grading here extends past promotion: a promoted card's process grades continue until Retirement, not just its entry gate.
2. **Three decay forces to watch continuously** — crowding (edge compresses as others find it), regime change (embedded calibration assumptions invert — our ADX/Hurst labels are exactly this check), and capacity constraint (size vs liquidity; execution creates the adverse fill). None appear in a backtest; all need standing monitoring, not human noticing.
3. **The verifier is the entire loop.** Loop = goal → action (backtest) → observation → **verify** → iterate. Skipping the verifier turns research into "iterate until something passes its own bar" — guaranteed false positives on a fixed dataset. Our §5 filter-first gate and §6 n_trials denominator ARE the verifier half; this is independent confirmation of that design.
4. **Structural, not policy, enforcement.** Lockbox (sealed OOS window), Deflated Sharpe (rises with trial count — same logic as §6), multi-window walk-forward (3 consecutive passing windows floor), and sequential multiple-testing correction (bar tightens per trial). "Enforced in code, not by agreement" — a gate a good result can talk you out of is not a gate.
5. **Single-job node graph.** Research → Risk → Sizing → Execution, one directional path, no shortcuts, enforced at the data layer. Each node reads only what it needs; Risk holds hard veto (factor orthogonality, not advisory); Monitoring is the only full-read node and writes only FLAGs back to Research's queue. Our module table's one-module-live rule and Risk Bot ownership mirror this topology.
6. **Temporal persistence for decay flags.** Flag on sustained directional deterioration across multiple consecutive windows, never a single bad stretch — variance oscillates, decay is directional. Prevents monitor noise from desensitizing the loop. Same 3-confirm logic as our regime flip rule.
7. **Closed cycle.** Discovery feeds validation feeds deployment feeds monitoring feeds discovery. A flag's response is queued work for the research loop (replacement hypothesis), de-allocation in execution, recalibration in risk — the engine is always building the successor before the failure surfaces to a human.

**House mapping:** our doctrine already holds the verifier and graph pieces (§5, §6, module table, Risk Bot veto). The genuinely new adoption is #1/#2/#6: promoted cards get a standing decay watch (rolling process grades + ADX/Hurst regime divergence + capacity note from §5 item 7) with temporal-persistence flags, and a flagged card's replacement is queued research, not an afterthought.

## 9. Integration

- **Reads:** `GRAID_LEDGER.jsonl` (60-Trading directory) — the only input. No live data feeds, no order flow, no exchange connectivity.
- **Feeds:** `BTCC_STRATEGY_PROMPTS.md` — daily bias + hard question map back into the discipline rules of the trend / mean-rev / breakout cards; repeated setup-quality failures trigger a card revision note.
- **Scope guard:** this file and everything it produces operate inside the paper-only charter. If any output could be read as sizing, entry, or real-money advice, it is malformed — rewrite it as a process observation.

*PAPER-ONLY · No real money · No exchange connections · No spend-capable keys*
