# VPIN Filter Backtest — BTC Strategy Cards (PAPER ONLY)

Data: yfinance BTC-USD 1h, 2y (2024-09-09 -> 2026-09-09), 17488 bars. Zero-volume bars: 50.5%.

Caveat: candle-based BVC approximation of VPIN (real VPIN needs tick data); Yahoo hourly volume is noisy and partially zero-filled.

VPIN threshold: 0.65; ~20 nonzero-volume bars per bucket, 50-bucket rolling mean, VPIN ffilled between buckets.

VPIN coverage: 7846 bars (45%); mean 0.251, p90 0.285, max 0.333; bars above threshold: 0.0%.

## Test: trend-following card entry (close > SMA50 and ADX-proxy > 25)

| Variant | Trades | Win rate | Avg return/trade |
|---|---|---|---|
| No filter (full 2y) | 214 | 43.5% | +0.18% |
| No filter (VPIN-covered period only) | 186 | 43.5% | +0.15% |
| VPIN filter (skip VPIN>0.65) | 187 | 43.3% | +0.14% |

Synthetic sanity check: chop-regime VPIN ≈ 0.53 vs informed-run VPIN ≈ 0.79 — math separates regimes as designed.

VERDICT: the 0.65 threshold NEVER fires on real data (observed VPIN max = 0.333; the filter arm is a no-op, differing from the unfiltered arm only via ffill timing). On BTC hourly candles the BVC approximation compresses VPIN into a narrow 0.18-0.33 band because hourly volume zeros and bar-level classification wash out flow imbalance. The VPIN math itself is correct (synthetic informed-run separates cleanly: 0.53 chop vs 0.79 informed), so the failure is in the candle proxy, not the algorithm. Do not deploy this filter on hourly data; if VPIN gating is wanted, source tick/trade prints.
