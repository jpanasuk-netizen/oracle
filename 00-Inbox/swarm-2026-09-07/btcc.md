## btcc

Lane: BTC signals paper-only. Live trading banned. xAI-only. Risk 0.2–0.5%. No send/spend/post.

### ed9d56b5 — RitOnchain full-text stamp
- Tweet: https://x.com/RitOnchain/status/2094705814317752701 (ID 2094705814317752701)
- Engagement (refetch 2026-09-07): 18 replies / 24 RT / 188 likes / 9 quotes / 567 bookmarks / ~242K views
- Body: already extracted in `C:\Users\jpana\Documents\HermesVault\60-Trading\RITONCHAIN_REGIME_ADAPTIVE.md` (2026-09-06, 15,885 chars). **Not duplicated.** Appended a "Full text archived 2026-09-07" stamp with tweet ID, engagement, and on-file confirmation.
- One-line pointer added in `BTCC_STRATEGY_PROMPTS.md` (regime pointer → RITONCHAIN file).
- Core unchanged: don't marry one strategy; ADX>25 trend / ADX<20 range / Hurst H>0.5 trend / H<0.5 mean-rev; Hamilton 1989; six bots (Regime, Strategy, Risk, Execution, Backtest, Reconciliation); 8-step weekend build; paper first. House risk stays 0.2–0.5%, not the article's 2%.

### 7cfbda12 — Top-10 prompt card + selector (DRAFT)
- Source archive left intact: @quantscience_ 2096990919283150943 (pairs / scalping / SOR / MM / momentum / TWAP / VWAP / seasonality / vol / ML). That list is execution-mixed; house card is the **signal-strategy 10**.
- Appended a clearly marked **DRAFT** section to `BTCC_STRATEGY_PROMPTS.md`:
  - Copy-paste Strategy Bot prompt card
  - Modules: trend, mean-rev, breakout, scalping, arb, pairs, momentum, carry, sentiment, hybrid
  - Regime gate: ADX-14 + Hurst-100 + 3-bar confirm
  - Size: 0.2–0.5% paper NAV; gray/unconfirmed = no new entries
  - Scalping / arb / carry = research queue (no paper fills until unlocked); sentiment = overlay/veto only
  - Mermaid selector flowchart (regime → one module → Risk Bot → paper fill-sim → Reconciliation)
- Not live. No unlock path to real orders from this card.

### Files
- `C:\Users\jpana\Documents\HermesVault\60-Trading\RITONCHAIN_REGIME_ADAPTIVE.md` — archive stamp
- `C:\Users\jpana\Documents\HermesVault\60-Trading\BTCC_STRATEGY_PROMPTS.md` — pointer + DRAFT card
- `C:\Users\jpana\Documents\HermesVault\00-Inbox\swarm-2026-09-07\btcc.md` — this report

### Skipped
Non-trading tasks. No live routing, keys, or size above 0.5%.
