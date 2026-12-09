# Roan (RohOnChain) — "The Math Needed for Trading (Complete Roadmap)" + Quantpedia free-strategies screener

Sources:
- https://x.com/RohOnChain/status/2098417461804884234 (2026-09-11) — math roadmap
- Related: https://x.com/quantscience_/status/2098079833729253824 — Quantpedia PRO screener filtered "Only Free" = 82 free strategies (screenshot shows top 8: Asset Class Trend-Following 11.27%/6.87%vol, Momentum Asset Allocation 14.49%/11%, Sector Momentum 13.94%/18.38%, FX Carry 7.27%/9.6%, Low-Vol Factor 11.3%/10.1%, Currency Momentum 7.61%/10.22%, Currency Value PPP 7.82%/9.33%, Pairs Trading 11.16%/5.85% — all monthly/daily rebalance)

Scam check: Educational content. RohOnChain ends with "DM me for resources" funnel flag (standard lead-gen, resources likely gated). Quantpedia tweet is affiliate-style but points to real free screener. Math content itself is standard, correct curriculum. USE content, skip the DM funnel.

## The 5-stage math roadmap (16 weeks)
1. **Statistics & Probability (wk 1-3)** — EV formula, variance/std, correlation (0.9 across 3 strategies = one strategy dressed as three), conditional probability (P(win)=55% but 70% when VIX<15), Bayes updates, CLT, regression. Resources: Khan Academy, MIT OCW, StatQuest.
2. **Linear Algebra (wk 4-6)** — portfolio variance = w^T Σ w (one matrix op, not sum of variances); top 5 eigenvectors explain ~70% of variance in a 500-stock universe; PCA/SVD compress 50 correlated indicators → 5 factors. Resources: 3Blue1Brown, Strang.
3. **Time Series (wk 7-9)** — stationarity (markets aren't — why strategies decay on regime shift), autocorrelation (positive=momentum, negative=mean-rev), ARIMA, GARCH (vol clusters), cointegration (pairs foundation). Resources: StatQuest, Hyndman.
4. **Risk Math (wk 10-12)** — VaR, Sharpe >1.5 institutional deployment bar, max drawdown, Monte Carlo sequencing, Kelly f*=(bp−q)/b with 0.25–0.5× fractional (edge never certain). Resources: CFA/FRM materials.
5. **Stochastic Calculus (wk 13-16, options only)** — GBM, Black-Scholes, Ito's lemma (why gamma exists), Heston (vol smile), delta hedging. Resources: Hull, Øksendal.

**Minimum to start a first backtest:** mean/median/std, correlation, basic probability, Sharpe + max drawdown.

## House application notes
- Syllabus pairs with DI_KRASS_FILTER_FIRST.md (2026-09-10): Krass gives the filter (t>3.0, trials log, holdout); Roan gives the math beneath it. Study order: Roan stages 1+4 minimum → Krass build order.
- Kelly fractional 0.25–0.5× matches house paper-only sizing caution.
- Conditional-probability example (VIX regime) = BTCC_STRATEGY_PROMPTS regime gating in different clothes.
- Quantpedia 82 free strategies = candidate library for paper backtests; pairs trading (11.16%, 5.85% vol, best Sharpe-ish of the free list) aligns with the Krass pairs example already archived.
