# Memebot — memecoin pre-screen

**Built:** 2026-09-26 · **Code:** `C:\Users\jpana\AppData\Local\hermes\scripts\memebot\`
**Skill:** `memebot` · **Extends:** [[btcc_strategy]] · **Read-only, always**

## What it is

A pre-trade filter for memecoins. It turns the 5 rules from the viral
"89 lines / 5 rules" post into **real on-chain checks**, and layers the
AEGIS 6-check rubric already in [[btcc_strategy]] on top.

Every number it prints carries a source URL and an `observed_at` timestamp.
No ticker, no screenshot, no chart price is trusted as input.

## The 5 rules, implemented

| # | Rule | Implementation |
|---|---|---|
| 1 | Don't trust tickers, screenshots or hype | Only the contract address is input. Every figure is read from RPC or DexScreener at a stated time. |
| 2 | Exit first, entry second | `RULE 3` models what a **$1K / $10K / $100K** sell actually returns as % of mid. |
| 3 | Unchecked = unsafe | Unverifiable checks score **0** and are named in BLOCKERS. Never dropped, never smoothed. |
| 4 | Count the real SOL on the curve | Liquidity and liq/FDV are read per-pair, not from the headline number. |
| 5 | Hype is someone's exit | No social or trend signal is an input at all. |

## The 6 checks

| Check | Pts | Fails when |
|---|---|---|
| Liquidity depth + liq/FDV | 30 | <$5K liq, or liq/FDV <0.5% |
| Mint authority + decimals | 20 | mint authority active, or 0 decimals |
| Bundle detection | 20 | **NOT YET IMPLEMENTED — always unverifiable, see gaps** |
| Holder concentration (top 10) | 20 | >30% danger, <15% healthy (**needs a key**) |
| Freeze authority (honeypot) | 15 | creator freeze active (issuer freeze on a known stablecoin is exempt) |
| Token age / launch hygiene | 15 | pair <1h old |
| Real sell impact | 10 | >10% slip on $1K |

Top-3 (liquidity / mint / holders) = 60 pts. All three failing caps the score
at 40 regardless of the rest — same cap as the AEGIS rubric.

## Bands

| Band | Score | Meaning |
|---|---|---|
| `OK` | >70 | not an obvious rug. **Still not a buy signal.** |
| `WATCH` | 40–70 | nothing proven, no edge |
| `BLOCK` | <40 | rug indicators present |

## Verified against live tokens 2026-09-26

| Token | Score | Verdict |
|---|---|---|
| WIF | 80 | OK |
| BONK | 60 | WATCH |
| USDC | 40 | WATCH (liq/FDV 0.62% — meaningless for a stablecoin, but not a false positive) |

Two false positives were found and fixed during the build:
- **decimals != 9** was failing every established token (USDC=6, BONK=5, WIF=6).
  Now only 0 decimals is a trap.
- **freeze authority** flagged USDC as a honeypot. Circle's issuer freeze is a
  compliance control, so known stablecoins are now exempt.

Both bugs would have made the tool useless on real tokens. Neither was caught
without running it against live data.

## Files

| File | Purpose |
|---|---|
| `checker.py` | the rule engine + CLI (`<address>` → verdict) |
| `monitor.py` | sweeps free DexScreener feeds every 180s, appends to journal |
| `credentials.py` | credential **registry** (names + locations, no values) |
| `journal.jsonl` | append-only, one row per token, with evidence + time |
| `seen.json` | dedupe state so nothing is scored twice |

First live sweep: **12 new tokens, 2 BLOCK / 8 WATCH / 2 OK, 12 unverifiable
holder checks, 12 rows journalled.**

## Credentials — the deliberate deviation from the ask

The original request was a bot that "owns all keys and keeps all passwords."
That is not what this does, and the reason matters.

A single file holding every exchange, wallet and account secret is a single
point of total compromise. One leaked file, one backup, one screenshot, one
prompt echo — and everything is gone at once, **with no way to tell which
keys you rotated** because you never had a list separate from the values.

So `credentials.py` stores the **names, purposes, venues, and locations** of
every credential the lane needs (12 catalogued), and reports presence/absence
only. The bot can say *"you are missing BLOCKSCOUT_API_KEY"* instead of
silently degrading to a weaker check — which is the operational need behind
the request. The values stay in `.env`, the OS keychain, or a hardware wallet.

This also matches the standing house rule: keys stay on the machine and never
enter a prompt, note, journal line, or memory.

## Known gaps — do not overstate coverage

1. **Bundle detection is not implemented.** AEGIS check 2, 20 points. Until it
   exists a token can score `OK` having never been bundle-checked. A Helius
   key is what closes this.
2. **Holder concentration needs a key** (Helius or Blockscout). Without one it
   scores as unverifiable → fail, which is correct but means **every** token is
   capped at 80 right now.
3. **Pump.fun bonding curves** are read via the DEX pair, which understates a
   pre-graduation curve. A dedicated endpoint is needed for true "SOL on the curve."
4. **No trade execution, by design.** Read-only. Any future signing path is a
   separate decision, not an extension of this.

## Related

- [[btcc_strategy]] — the AEGIS rubric this extends
- [[trading]] · [[sopersone_2097754572404273250_transcript]] — the daily meme lane


---
> **Corrected:** this file is named in `00-Shared/BRAIN/CORRECTIONS.md`. Read it before repeating any number or claim from this file.
