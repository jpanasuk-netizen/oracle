---
author: Leo-Bot (BTCC lane research subagent)
created: 2026-09-11
source_repo: https://github.com/fmzquant/strategies (public, ~5,660 stars, cloned full at depth 1)
purpose: Paper-trading strategy inventory for BTCC lane — BTC-focused, Python, no paid data feeds
scope_note: Research only. No live trading, no exchange connections, no API keys. Paper-only house rules apply.
---

# FMZ Strategy Inventory — BTCC Paper-Trading Lane

All claims below are sourced from the fmzquant/strategies repo (cloned locally to
`C:\Users\jpana\fmz_strategies`, 5,807 `.md` strategy documents at HEAD, Sept 2026).

## 1. Repo Shape

The repo is a flat collection of `.md` files, each documenting one strategy: FMZ-platform
metadata (Name/Author/Arguments) plus the source in a code fence (Python, JavaScript, or
Pine Script). File-level language detection (code fences + content heuristics, full repo scan):

| Language (detected) | Count |
|---|---|
| Pine Script (`//@version` / `strategy()`) | ~3,725 |
| JavaScript | ~1,866 |
| **Python** | **~132** |
| Unreadable/other | ~84 |

Categorization by filename/body keywords (multi-label; a file can hit several):

| Category | Files matching | Notes |
|---|---|---|
| Trend-following | ~5,076 | Dominant; EMA/MACD/SuperTrend/Donchian/Turtle families |
| Momentum / breakout | ~3,722 | Overlaps trend heavily |
| Utility / API / plumbing | ~2,788 | Push notifications, websocket demos, account monitors — not strategies |
| Mean-reversion (RSI/BB) | ~2,488 | Mostly Pine, frequently multi-indicator combos |
| Scalping / high-frequency | ~419 | Mostly Pine on 1–5m timeframes; poor fit for paper infra |
| Arbitrage / cross-exchange hedge | ~324 | Mostly live-API JS; not paper-backtestable without two venues |
| Grid | ~116 | Includes several Python versions (best paper-fit category after trend) |
| Martingale | ~74 | Rejected — unbounded risk, wrong fit for cash-poor mandate |
| DCA / accumulation | ~59 | (ahr999定投, DCA-Bot) |

Python is a small minority (~2%) of the repo; most Python content is FMZ-platform
strategies using FMZ's `exchange.*` API (tradeable on FMZ's backtester, adaptable to a
pandas loop with OHLCV data from free sources — e.g. Binance public klines via
`api.binance.com/api/v3/klines`, or `ccxt`/yfinance).

## 2. Top 10 Python Strategies for BTC Paper Trading

Ranked by code completeness, self-contained backtest config (FMZ `backtest` blocks),
and fit for small-account paper trading on Python 3.11 + pandas + free OHLCV data.
All strategies below use FMZ API calls (`exchange.GetRecords`, `exchange.GetTicker`,
`TA.ATR` etc.) that map 1:1 onto a pandas OHLCV DataFrame — a thin shim makes them
runnable paper-side.

| # | File path (in repo root) | Logic (one line) | Data source | Paper-backtest feasibility |
|---|---|---|---|---|
| 1 | `海龟策略btc现货版.md` | Classic Turtle: Donchian(20/30) breakout entry, 0.5-ATR pyramid adds, 2-ATR/channel-exit stop; spot BTC. | Daily/hourly OHLCV (free: Binance klines) — includes built-in 2019–2020 OKEX BTC_USDT backtest config. | **High** — full runnable Python, uses `TA.ATR` + pandas, small position sizing (1% equity per unit), spot-only so no futures complexity. |
| 2 | `基础网格交易策略.md` | Fixed-price-grid spot strategy: divide [lower, upper] into N levels, buy/sell per level. | 1m OHLCV (free) — includes built-in Aug 2021 Binance BTC_USDT backtest config with fee model. | **High** — complete class-based Python, explicit precision/fee handling, ideal for ranging BTC; capital-efficient at small account size. |
| 3 | `子辰量化香农网格交易策略.md` | Shannon's Demon: maintain 50/50 cash/asset, buy on X% drops, sell on X% rises, rebalance to ratio. | Ticker/1m data (free). | **High** — short (~100 line) self-contained Python, no indicators library needed, trivially reimplemented in pandas; excellent small-account fit. |
| 4 | `python版-Dual-Thrust-OKCoin-期货.md` | Dual Thrust range breakout: daily HH/LL ranges set symmetric buy/sell triggers (Ks/Kx coefficients), flat by session end. | Intraday OHLCV (free). | **Medium-High** — complete FMZ template with charting, range logic ports cleanly to pandas; original targets OKCoin futures, adapt to spot or paper-perp. |
| 5 | `海龟.md` | Full Turtle class: Donchian open/stop channels, ATR unit sizing, risk-ratio cap, position state machine. | Daily OHLCV (free). | **Medium-High** — most complete Python Turtle in repo (proper class, state mgmt) but assumes pre-existing positions at startup; minor shim needed. |
| 6 | `动量回拉策略Momentum-Pullback-Strategy.md` | Momentum pullback: enter on pullback to 5-EMA(high/low) after RSI>90/<10 extreme, exit at rolling 12-bar high/low, ATR-stop. | 5m–1h OHLCV (free). | **Medium** — documented logic with explicit rules; source is Pine-style spec, Python port needed (indicators: EMA/RSI/ATR only, all pandas-trivial). |
| 7 | `均线-趋势_数字货币策略V02.md` | MA-crossover rebound: buy after death-cross-bottom bounce, sell after golden-cross-top fade; separate entry/exit MA pairs. | Hourly OHLCV (free). | **Medium** — complete Python with tunable entry/exit periods and position ratio; pure TA.EMA/TA.MA, easy pandas port. |
| 8 | `Keltner通道突破止损加盈利10即长期持有策略-v23-dev-多周期.md` | Long-only BTC spot: hourly Keltner-channel breakout entry; -6% hard stop, MA-break exit, +10% cushion then hold. | Hourly OHLCV (free). | **Medium** — full Python using talib + pandas on GetRecords data; author-claimed decent backtest; simple long-only risk logic suits small accounts (note: file contains an author's pasted API key — do not use it). |
| 9 | `Python版追涨杀跌策略教学币安USDT永续合约.md` | Chase momentum: buy new-high breakout with fixed ±5% TP/SL, perp futures version. | 1m OHLCV (free) — built-in May 2021 Binance BTC perp backtest config. | **Medium** — short, complete, TP/SL bounded (no martingale); futures framing but spot-adaptable. |
| 10 | `基于随机森林的趋势策略.md` | ML trend classifier: RandomForest on 8-bar volatility features labels up/down/flat, trades the prediction hourly. | Hourly prices (free); needs scikit-learn (check availability on stack). | **Medium-Low** — complete and interesting, but small training set, sklearn dependency, and walk-forward pitfalls; include as an ML experiment only. |

Rejected candidates worth noting (from repo scan):
- `双平台对冲平衡策略.md`, `三角套利-基础版.md`, `简单的做市对冲功能.md` — cross-exchange arb/hedge needs live depth from two venues; not paper-feasible on our stack.
- `WR-突破马丁.md`, any 马丁/martingale titles — unbounded position escalation; house-rule incompatible.
- `要饭机器人30.md`, `C期货高频套币策略OKEX-Websocket版.md` — live websocket scalpers with exchange credentials baked in; out of scope.

## 3. Recommended Paper-Backtest Order (top 3)

1. **海龟策略btc现货版** — best completeness/effort ratio: real backtest config, pandas+ATR, spot, 1% risk per unit.
2. **基础网格交易策略** — complete grid with fee model and 1m backtest config; BTC ranging regimes.
3. **子辰量化香农网格** — smallest, safest port (pure arithmetic, no indicator deps); strong small-account fit.

## Sources
- fmzquant/strategies repo (all file paths, counts, and logic summaries above): https://github.com/fmzquant/strategies
- Category counts derived from a programmatic scan of all 5,807 files in the cloned repo (keyword + code-fence language detection), local clone at `C:\Users\jpana\fmz_strategies`.
