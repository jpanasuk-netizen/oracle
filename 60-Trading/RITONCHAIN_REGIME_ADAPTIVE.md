# RitOnchain — Regime Adaptive Trading via 6 Grok Bots → 60-Trading intel (2026-09-06)

Source: x.com/RitOnchain/status/2094705814317752701 (full article, 15,885 chars)

## The core idea
Don't marry one strategy. Detect the regime (trending vs ranging vs transitional), then run the strategy built for that regime. Hamilton 1989 Markov regime switching is the formal math; retail uses ADX + Hurst as proxies.

## The two retail-accessible regime signals
1. **ADX (Wilder 1978):** >25 = trending, <20 = ranging, 20-25 = transitional/gray zone
2. **Hurst exponent:** H > 0.5 = trending, H < 0.5 = mean reverting, H ≈ 0.5 = random walk

## The six-bot architecture (maps to house swarm)
| Bot | Job | House equivalent |
|---|---|---|
| Regime Bot | Computes ADX + Hurst, publishes regime label + confidence | **watcher** (add regime detection) |
| Strategy Bot | Trend module + mean-reversion module, one active at a time | **coder** (two strategy modules) |
| Risk Bot | Hard limits, no negotiation. Daily DD > limit = halt all. | **reconcile** (enforces limits) |
| Execution Bot | Only fires when Strategy + Risk agree | **poster** (routes to venue) |
| Backtest Bot | Writes Python, runs historical tests, reports in plain language | **coder** (already does this) |
| Reconciliation Bot | Checks every fill vs expected, flags slippage | **qa** (verify fills) |

## The 8-step build (adapted for house swarm)
1. Workspace folders: /workspace/regime/ /workspace/strategy/ /workspace/fills/ /workspace/risk/ /workspace/dashboard/ /workspace/config/
2. Backtest Bot builds regime classifier (ADX 14-period + Hurst 100-period, 3-confirmation delay)
3. Backtest Bot builds both strategy modules (trend + mean reversion)
4. Backtest Bot runs historical backtests across 2+ market cycles
5. Risk Bot enforces: 2% position cap (1% during transitional), 4% daily DD halt
6. Deploy six named bots with role descriptions as instructions
7. Wire: Regime → Strategy → Risk → Execution → Reconciliation → Dashboard
8. **Paper trade first, then real capital as money you're prepared to lose**

## The honest caveats (critical)
- **Overfitting**: regime detector tuned to last 2 years finds noise, switches you wrong live
- **Whipsaw**: ADX/Hurst flip in choppy transitions; need confirmation delay (3+ readings)
- **Doesn't remove risk management**: changes WHICH strategy is live, doesn't guarantee either makes money
- **Backtested regime edges shrink live** more often than people admit

## House rules that apply
- **Paper-only**: this is a research architecture, not a live-trading deployment
- **Blast radius**: 3-confirmation delay before regime flip = the "undo in under a minute" rule applied to trading
- **No margin**: house rule (no leverage on small accounts)
- **0.2–0.5% risk per trade** (from Qullamaggie sizing intel) as the Risk Bot base, not the article's 2%
- **Reconciliation Bot = house qa**: deterministic checks first, builder never grades its own work

## The "where it genuinely works" assessment
Unlike market making, this is NOT a latency game. Regimes shift over hours/days/weeks, not microseconds. A patient retail builder with the six-bot architecture can genuinely compete here. But the edge is in the discipline (confirmation delays, risk caps, paper-first), not the math.

## Immediate actions
- None (paper-only trading rule). Architecture filed for when/if live trading unlocks.
- The regime-detection math (ADX + Hurst) is useful for any market analysis, even without trading.
- Selector prompt card (draft) lives in `BTCC_STRATEGY_PROMPTS.md` — do not duplicate the article body there.

## Full text archived 2026-09-07
- **Tweet ID:** 2094705814317752701
- **URL:** https://x.com/RitOnchain/status/2094705814317752701
- **Author:** @RitOnchain (Venus)
- **Engagement (refetch 2026-09-07):** 18 replies / 24 RT / 188 likes / 9 quotes / 567 bookmarks / ~242K views
- **Body:** already on file in this document (extract dated 2026-09-06, source noted as 15,885 chars). Not re-copied.
- **Confirm:** full article text has been fetched; core (regime-adaptive, ADX/Hurst, Hamilton 1989, six Grok bots, 8-step weekend build, paper first) matches the sections above.
