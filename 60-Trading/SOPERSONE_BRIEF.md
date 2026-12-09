# SOPERSONE_BRIEF — tweet 2097754572404273250 (2026-09-09)

## Verdict

**NOT a scam in mechanism, a funnel in packaging. BUILD-WORTHY AS PAPER-ONLY, low priority.** The video (34 min, transcribed) builds a Kalshi NYC-daily-temperature bot using Google WeatherNext-3 forecasts as the edge signal, GPT-6/Codex as the code-builder. The core math is honest EV structure: freeze forecast at T-15min, buy a bucket only when model probability beats market price by ≥10¢ after fees, skip otherwise. The author himself admits "we don't have enough data to establish an edge," shows his Miami version failing, and his own bot vetoed its only live entry due to a forecast-state bug (67%→37% mutation) — so nothing here is a validated edge. But the funnel flags are real: referral CTA (join.horizon.trade/sopersone-x), one unverifiable "12% up" trade, one-number backtest (0.64 vs 0.74 Brier-like, no sample size, no folds).

## New vs overlap

- **Genuinely new (3):** first non-candle market class in 60-Trading (continuous-outcome prediction markets); first forecast-vs-implied-probability threshold structure; Brier calibration as the primary live metric — which slots directly into COACH.md's existing GRAID_LEDGER format.
- **Fully reused:** X_INSIDER4 validation gates (mandatory here), 0.2–0.5% risk band, paper-first rails, trial ledger. VPIN results irrelevant (different edge type). RitOnchain regime math inapplicable (no trend/range regime in a one-shot daily market).
- **Charter note:** Kalshi is real-money prediction market territory — outside the current BTC paper charter. Card stays simulation-only pending Jeremy's scope decision.

## Built files

| File | What |
|---|---|
| `60-Trading/SOPERSONE_2097754572404273250_TRANSCRIPT.md` | Full 434-line timestamped transcript |
| `60-Trading/SOPERSONE_WX_KALSHI_PAPER.md` | Scam-check + mechanism + strategy card WXL-1 (CANDIDATE) |
| `60-Trading/SOPERSONE_BRIEF.md` | This file |

Video source mp4: `%LOCALAPPDATA%\Temp\sopersone.mp4` (transcribe-able, kept for re-check).

## Jeremy gates

1. **Scope:** is a prediction-market paper-sim lane in charter at all?
2. **Data:** approve/deny WeatherNext-3 BigQuery access — only after 60 days of paper logs show NWS-proxy edges actually trigger; if the 10¢ threshold never fires on the free proxy, the paid model is moot.
3. **CTA:** never touch join.horizon.trade.
