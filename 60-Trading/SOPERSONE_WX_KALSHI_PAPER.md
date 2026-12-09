# SoperSone Weather-Forecast Edge — Kalshi NYC Temperature (PAPER-ONLY strategy card)

Source: @sopersone tweet 2097754572404273250 (34-min video, transcribed 2026-09-09 — `SOPERSONE_2097754572404273250_TRANSCRIPT.md`).

Status: DRAFT. Paper-only. Not live. Not an order. No venue keys, no real-money Kalshi account, no leverage. Risk 0.2–0.5% of paper NAV per trade.

**Charter flag:** Kalshi is a real-money prediction market, not the BTC paper lane. This card simulates fills in a journal only. Unlocking it on a real venue requires an explicit Jeremy gate — the existing paper charter does not cover real-money prediction markets.

## The mechanism (one sentence, true regardless of the author's results)

Any continuous-outcome market (weather, CPI, sports) can be beaten **only if you hold a forecast that is both better than what the price implies and better than the median other participant** — then you buy the bucket priced far below your model's probability and skip every day the price already reflects your edge.

## Why this could be real edge (and why it might not)

- **Real structure:** Google WeatherNext-3 is a serious operational forecast model. Retail weather-market liquidity is thin and often priced off the NWS point forecast / vibes. A quantitatively better distributional forecast at Central Park (the exact Kalshi resolution station) is a genuine information edge *if* WeatherNext's point forecast beats the crowd at the daily horizon. The video's own Miami test failing while NYC tested stronger is the right kind of honesty — edge is market-specific.
- **Unproven:** the video shows ONE backtest (40 min of agent-run compute) reporting "model 0.64 vs market 0.74 Brier-like score at open+1min" on an unstated sample. One number, no folds, no walk-forward, no trial count. Under `X_INSIDER4_BACKTEST_VALIDATION.md` this does not even reach CANDIDATE review — it needs the full leakage + deflated-Sharpe + walk-forward gates.
- **The author's own live demo failed:** the bot's uncertainty checks vetoed its own 67%-edge entry at open, then a state bug replaced 67% with 37% ("a scenario that assumed one farmer for that warmer forecast"). The autonomous layer never placed the trade; the manual fill was a test override. This is a tutorial showing plumbing, not a validated edge.

## SCAM-CHECK flags (honest funnel audit)

| Flag | Evidence in video | Weight |
|---|---|---|
| Funnel CTA | "Run the same AI fund in two clicks, free to try: join.horizon.trade/sopersone-x" — the video is the top of a referral funnel | HIGH |
| Unverifiable P&L | "we are about 12% up on this trade" (one control trade, one day, no account statement); "some of them lose money some of them have been money" — no verifiable track record anywhere | HIGH |
| LLM worship framing | "GPT-6 Astra" is the hook; the model builds code, it is NOT the edge — the weather data is. The framing sells the tool, the mechanism is ordinary quant data-edge | MEDIUM |
| One-number backtest | 0.64 vs 0.74 with no sample size, no out-of-sample, no fees table shown on screen | MEDIUM |
| Real-money push | VPS + live API keys + "upgrade this to live soon" normalization — the danger is charter, not deception | MEDIUM |
| Honest points (keep) | "we don't have enough data to establish an edge"; "does this mean our model is correct? No"; Miami failed; bot vetoed its own trade; costs ($16/mo VPS + fees) explicitly included in the math | — |

**Net verdict: not a scam in mechanism, a funnel in packaging.** The math shown (65% win prob, 50¢ price, 2¢ fee, 1¢ buffer → 12¢ edge) is internally consistent and correctly EV-shaped. The edge itself is unvalidated.

## EXTRACT — core framework

> Bet ONLY when your independent forecast probability exceeds the bucket's price by a threshold (house: 10¢ after fees) — with frozen pre-commitment forecast (no intraday repainting), exact resolution source (Central Park station, not "NYC"), liquidity-checked book, and full pass on days with no edge.

## CROSS-REFERENCE vs existing house cards

| File | Overlap | What's new |
|---|---|---|
| `BTCC_STRATEGY_PROMPTS.md` | Regime gates, risk band, one-module-live — all reused | **New market class**: continuous-outcome prediction markets (not candles). No ADX/Hurst applies; "regime" = forecast-skill horizon instead |
| `RITONCHAIN_REGIME_ADAPTIVE.md` | Paper-first discipline, risk bot separation — reused | Nothing new; weather card has no regime switching, it has a data-refresh cadence |
| `COACH.md` | Decision grading + Brier tracking — **directly applicable**: this card logs `predicted_probability` + `resolved_outcome` in GRAID_LEDGER format | Calibration (Brier) becomes the primary metric, not win-rate — matches existing doctrine |
| `VPIN_FILTER_RESULTS.md` | None (flow-toxicity vs forecast edge) | New edge type: **information edge vs market-implied probability**, not microstructure edge |
| `X_INSIDER4_BACKTEST_VALIDATION.md` | All 3 hard gates + trial ledger **mandatory** for this card | Applied to a new domain: leakage = forecast revision after market open (the video's 67%→37% bug is exactly this failure mode) |

**Genuinely new:** (1) first non-BTC market class in the vault; (2) first forecast-vs-price-threshold structure; (3) Brier-calibration as the live metric — already compatible with COACH.md.

## STRATEGY CARD — WXL-1: Weather Forecast Threshold (Kalshi NYC daily temp, PAPER)

```
LANE: wx-kalshi-paper. Simulated fills only. No Kalshi account, no API keys, no real orders. Ever, without Jeremy gate.
RISK: 0.2-0.5% of paper NAV per position. Max 1 position/day. No averaging down.

DATA (all free/public for paper):
- Forecast: NOAA/NWS point forecast for Central Park (public API) as the paper
  proxy stand-in. WeatherNext-3 requires BigQuery/Earth Engine access approval —
  NOT pursued while card is CANDIDATE.
- Resolution: Kalshi event rules state the exact station (Central Park, Belvedere
  Castle). Paper resolution source = NWS CLI/Official daily climate report for
  that station, read AFTER settlement.
- Market prices: recorded manually/observed at decision time into the journal.

LOGIC (one decision per market day):
1. T-15min (before the daily event opens at 16:00 ET): FREEZE forecast
   distribution over max temperature. No revision after freeze. Log it.
2. At open+1min: record each bucket's price = implied probability.
3. Edge check: buy a bucket ONLY if model_prob - price >= 0.10 after
   fees+1c buffer, AND the order book shows enough contracts at that price
   (paper: record liquidity; if unavailable, size 0).
4. Pick the single strongest-edge bucket. If none qualifies: NO TRADE. Log day.
5. Position resolves at settlement. Log predicted_probability + outcome.

VALIDATION (per X_INSIDER4 gates, before any promotion):
- Minimum 60 paper days before ANY evaluation. No peeking.
- Trial ledger line per parameter change (threshold, freeze time).
- Metric: Brier score vs market-implied Brier, per fold; walk-forward by month.
- Leakage gate: the 67%->37% bug class (post-freeze forecast mutation) is the
  named kill check — qa verifies frozen file hash before entry decision.
- KILL: 3 consecutive months of Brier worse than market-implied → RETIRED.
```

**Stage: CANDIDATE.** It does not advance to VALIDATED without the 60-day paper journal + ledger lines + Jeremy gate.

## Jeremy gates

1. **Charter check:** real-money prediction markets are outside the current paper charter — is a Kalshi (or Polymarket) paper-sim lane even in scope, or does this stay a NOAA-vs-journal thought experiment?
2. **Data gate:** approve (or deny) the WeatherNext-3 BigQuery access request — only worth doing after ~60 days of paper logs show the *proxy* (NWS forecast vs market price) has any threshold-crossing days at all. If the 10¢ edge almost never triggers on NWS data, the better model changes nothing.
3. **Funnel gate:** do NOT touch join.horizon.trade — the CTA is the monetization, not the edge.
