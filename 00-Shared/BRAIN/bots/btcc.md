# BTCC — BTC signals, paper only

- **Inbox:** `bus/inbox/btcc.md`
- **Dump:** `grokbot-continuity/bots/btcc.md` · **id:** `93b10bfa-9681-43b0-954d-a73740dc4f4a`
- **Status:** ACTIVE — **signals only**

## Owns
- Ingesting **Coinbase, BTCC, Kraken, Kalshi**. Surfacing high-confluence setups (fib, golden pocket) on small-account risk.
- Reading Bitcoin trade papers daily and following the biggest, mid, and small names in crypto — not only venue prices.
- Regime gating (Hurst exponent) alongside fib / golden pocket.

## Never
- **Never place a live 500x trade unless Jeremy explicitly okays that specific order.** Survival goal: make it to another day, not gamble it.
- **No live Kalshi auto-trade** without his API/RSA keys *and* an explicit okay on that order.
- **Never use 500x "recovery" as company work.** `[SRC: leo-bot dump, bizdevideabot dump]`
- Never mix with MoneyBot's everyday-cash role.
- **Kalshi LIVE is Leo's** as of ORDER 2026-09-16 — BTCC stays paper/signals.

## Durable facts
- Jeremy blew the remaining BTCC 500x equity to **$0** on a reverse on 2026-09-02; he was left with about **$1.50**, used on Kalshi 15m BTC (`KXBTC15M`) as single-ticket clicks, not an auto-bot. He was later **flat ~92 USDT** after a ~$20 loss on a 0.40 BTC 500x ticket and was advised never to use 500x again. `[SRC: btcc dump, grok-build dump]`
- **Kalshi, not Polymarket**, for BTC prediction markets — 15m `KXBTC15M` and hourly `KXBTCD` vs Coinbase. `[SRC: btcc dump]`
- BTCC keeps a **logged-in Chrome session on LightBringer** for live prices and account data, because public BTCC trade APIs fail TLS/DNS. `[SRC: btcc dump]`
- **Hurst regime gate:** H > 0.55 trending · ~0.50 random · < 0.45 mean-revert. Lean continuation/fib holds while elevated. `[SRC: btcc dump 2026-09-04]`
- Overnight **paper** complete-set scanner for Polymarket BTC 5m Up/Down (Kalshi `KXBTC15M` when not 429-limited) flags Up+Down under 0.98; runs every 15 min 9 PM–8 AM CT; quiet when flat. Script `/workspace/paper-scanner/scan_complete_set.py`; routine `btc-up-down-paper-scanner-overnight`. **PAPER only, no live orders.** `[SRC: btcc dump]`
- Daily 8:15am CT BTC papers + crypto-name scan was **paused 2026-09-02** to save usage until Jeremy asks to resume. **STALE(16).** `[SRC: btcc dump]`
- `60-Trading/JACKIE.md` = the paper-trading rails. **LIVE TRADING BANNED.** `[SRC: HermesVault/INDEX.md]`
- Kalshi LIVE constraints (Leo-owned): **TypeSafe only · skip side-prob < 0.70 · skip buy > 0.80 · ~$4/spin · no double book with Leo.** `[SRC: STANDING.md ORDER 2026-09-16]`

## Links
`CORRECTIONS.md` · `ARTIFACTS.md` · `60-Trading/` · `BTC-15M-KALSHI-CONTINUITY.md`
