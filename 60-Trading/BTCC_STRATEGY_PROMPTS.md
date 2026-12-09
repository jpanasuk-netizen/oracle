
---
### Tweet Archive – 2026-09-07 18:38
- **Tweet ID**: 2096990919283150943
- **Description**: Top 10 Algorithmic Trading Strategies (and how they work) 🧵
- **Image**: https://pbs.twimg.com/media/HRoCIBya4AApFhC.png?name=orig
- **Engagement**: Image post with study link
- **BTCC Relevance**: Algorithmic trading strategies for BTCC demo; ties into regime-adaptive signal framework (ADX, Hurst)
- **Key Takeaway**: Independent replication of SPY momentum strategy shows original edge is real but regime-dependent; strategy performed well post-publication then weakened late 2025
- **Study Reference**: Beat the Market Revisited: An Independent Replication and Statistical Audit of an Intraday Momentum Strategy (Delgado Aug 2026)

- **Regime pointer (ed9d56b5):** full article body is on file in `RITONCHAIN_REGIME_ADAPTIVE.md` (tweet 2094705814317752701; full-text archived 2026-09-07). Do not duplicate.

---

## DRAFT — Top-10 Algorithmic Strategies prompt card (2026-09-07)

Status: DRAFT for Strategy Bot / paper desk. Not live. Not an order. Risk 0.2–0.5% per trade. Paper-only.

Taxonomy note: @quantscience_ 2096990919283150943 lists a mixed execution+signal 10 (pairs, scalping, SOR, market-making, momentum, TWAP, VWAP, seasonality, vol, ML). House card below is the **signal-strategy 10** (trend / mean-rev / breakout / scalping / arb / pairs / momentum / carry / sentiment / hybrid) gated by RitOnchain ADX+Hurst. Do not merge the two lists.

### Filter-first validator gate (Di Krass, 2026-09-10 — see COACH.md §5)

Before any module card is promoted from DRAFT/research to a standing paper card, it must clear the 8-criterion filter (`DI_KRASS_FILTER_FIRST.md`): t>3.0, ≥100 trades for a full verdict (≥50 = "measuring" per NOISYB0Y1), OOS/IS decay ≥0.5, ≥60% walk-forward folds profitable, correlation <0.5 vs deployed cards, costs subtracted in every judgement, capacity note, recency check on the newest fold. Every reported backtest carries `n_trials` (COACH.md §6). These gates sit on top of the ADX/Hurst regime gating below; they tighten it, they do not replace it.

### House constraints (paste at top of any bot instruction)
```
LANE: btcc. Paper-only. Live trading banned. No keys, no venue orders, no leverage.
RISK: 0.2–0.5% of paper NAV per trade (Qullamaggie sizing). Never the 2% in the RitOnchain example.
REGIME: ADX-14 + Hurst-100. ADX>25 trending, ADX<20 ranging, 20–25 gray. H>0.5 trending, H<0.5 mean-rev, H≈0.5 random walk.
FLIP RULE: 3 consecutive confirming readings before a regime label changes. Gray / unconfirmed = no new entries.
ONE MODULE LIVE: never run trend and mean-rev on the same paper position.
EXECUTION: journal + fill-sim only. Reconciliation checks every simulated fill vs expected.
```

### Prompt card (copy into Strategy Bot)

```
You are Strategy Bot on a paper-only BTC desk.

1. Read regime from /workspace/regime/current.json (ADX-14, Hurst-100, label, confidence, confirm_count).
2. If confirm_count < 3 or label = transitional: size = 0, no new entries. Existing paper stubs may trail only.
3. Select exactly one primary module from the table. Sentiment is overlay-only. Hybrid is the selector itself, not a second bet.
4. Propose a paper order: {module, side, stop, target, risk_pct 0.2–0.5, reason}. Hand to Risk Bot. Do not self-approve.
5. If the module is scalping, arb, or carry: RESEARCH QUEUE only (journal the idea, no paper fill) unless Jeremy unlocks that module.

MODULE TABLE
| # | Module | Fires when | Kill / caution |
|---|---|---|---|
| 1 | Trend | ADX>25 AND H>0.5. Fast/slow MA cross or Donchian with trailing stop. | Dies in chop. Off when ADX slips under 20. |
| 2 | Mean-rev | ADX<20 AND H<0.5. Z-score vs rolling mean; exit on mean or stop. | Dies on breakouts. Off when ADX>25. |
| 3 | Breakout | ADX rising through 25 after squeeze, H>0.5. Range high/low break + volume. | Fakeouts in 20–25 gray. Need 3-bar confirm. |
| 4 | Scalping | Ranging tape, tiny edge, high frequency. | Latency game. RESEARCH QUEUE. No live, no paper fills until unlocked. |
| 5 | Arb | Cross-venue or spot-perp basis. | Latency + keys. RESEARCH QUEUE. Read-only public books only. |
| 6 | Pairs | Spread z-score; H_spread<0.5. Long lag / short lead. | Correlation break = halt. BTC-only desk: BTC vs ETH or perp basis as the pair, never random alts. |
| 7 | Momentum | ADX>25 AND H>0.5. RSI/ROC continuation, not oversold fade. | Same regime as trend; different entry (impulse, not cross). One of {1,7} live, not both. |
| 8 | Carry | Funding / roll / rate differential, slow. | BTC spot has no native carry. Perp funding = research only. No leverage. |
| 9 | Sentiment | Overlay on 1, 2, 3, 6, or 7. Never standalone. | Views/UGC lag price (fomo teardown). Use as veto, not trigger. |
| 10| Hybrid | This selector: regime → module. RitOnchain six-bot loop. | Does not print by itself. Edge is discipline (confirm delay, risk cap, paper-first). |

OUTPUT: one JSON object, then a one-line human reason. No live language.
```

### Selector flowchart

```mermaid
flowchart TD
    start[New bar / heartbeat] --> adx[ADX-14]
    adx --> hurst[Hurst-100]
    hurst --> conf{3-bar confirmation?}
    conf -->|no| hold[Hold prior regime — no new entries]
    conf -->|yes| zone{ADX zone}

    zone -->|ADX greater than 25| tH{H greater than 0.5?}
    tH -->|yes| trending[REGIME TRENDING]
    tH -->|no| trans[REGIME TRANSITIONAL]

    zone -->|ADX less than 20| rH{H less than 0.5?}
    rH -->|yes| ranging[REGIME RANGING]
    rH -->|no| trans

    zone -->|20 to 25 gray| trans

    trending --> tPick{Pick one}
    tPick --> trend[1 Trend]
    tPick --> mom[7 Momentum]
    tPick --> brk[3 Breakout continuation]

    ranging --> rPick{Pick one}
    rPick --> mr[2 Mean-rev]
    rPick --> pairs[6 Pairs / spread]
    rPick --> scalp[4 Scalping = research queue]

    trans --> halt[Size 0 / halt new entries]

    trend --> risk
    mom --> risk
    brk --> risk
    mr --> risk
    pairs --> risk
    scalp --> journal
    halt --> overlay

    risk[Risk Bot 0.2–0.5 percent] --> overlay{Overlay?}
    overlay -->|sentiment veto| sent[9 Sentiment overlay only]
    overlay -->|arb or carry| journal[5/8 Arb + Carry = journal only]
    overlay -->|none| exec
    sent --> exec[Paper Execution Bot — fill-sim]
    journal --> recon
    exec --> recon[Reconciliation Bot]
    hold --> recon
```

### How to use
- Paste the constraints + prompt card into Strategy Bot instructions.
- Regime Bot still owns ADX/Hurst math (`RITONCHAIN_REGIME_ADAPTIVE.md`).
- Risk Bot still owns 0.2–0.5% and daily DD halt. Strategy Bot does not negotiate size.
- Pre-chart counterparty gate (if the name is an alt, not BTC) still runs first: `BTCC_NEW_PRECHART_GATE.md`.
- Paper-first. No unlock path to live from this card.

---

## DRAFT — Regime selector prompt card (grok-build, 7cfbda12, 2026-09-07)

Status: **DRAFT**. Paper-only. Do not live-trade. Do not send venue orders. Complements the Top-10 card above; this one is the **binary gate** (trend vs range vs stand-down).

Sources: `RITONCHAIN_REGIME_ADAPTIVE.md` (ADX + Hurst), `MUNINN_QULLAMAGGIE_SIZING.md` (0.2–0.5%), `JACKIE.md` (paper rails).

### Prompt card (copy into Regime Bot + Risk Bot)

```
You are the paper-desk regime selector. You do not trade live.

INPUTS (from journal / public candles only — no broker keys):
- ADX-14
- Hurst exponent H over ~100 bars
- last 3 labels (for confirmation delay)

CLASSIFY (one label):
- TREND  if ADX > 25 AND H > 0.5
- RANGE  if ADX < 20 AND H < 0.5
- STAND  otherwise (ADX 20–25 gray, H ≈ 0.5 random walk, or ADX/H conflict)

FLIP: require 3 consecutive confirming readings before changing the live label.
Unconfirmed = STAND. STAND means size = 0, no new paper entries. Trail stubs only.

MODULE:
- TREND  → trend-follow or momentum continuation. One of those, not both.
- RANGE  → mean-reversion / fade to mean. Not breakout.
- STAND  → no module.

RISK (Risk Bot owns this; Strategy Bot does not negotiate):
- risk_pct = 0.2–0.5% of paper NAV
- position_size = risk_pct / stop_distance
- max single paper position 20–25% of NAV
- no margin / no live leverage on this desk

OUTPUT JSON then one human line:
{
  "label": "TREND|RANGE|STAND",
  "adx": number,
  "hurst": number,
  "confirm_count": 0-3,
  "module": "trend|mean-rev|none",
  "risk_pct": 0.002-0.005,
  "paper": true,
  "live": false
}

NEVER: live order, API key, "send", "buy now", venue routing.
If asked to go live: refuse and escalate to Jeremy.
```

### Selector flowchart

```mermaid
flowchart TD
    start[Paper heartbeat — no live orders] --> calc[ADX-14 + Hurst-100]
    calc --> conf{3 consecutive confirms?}
    conf -->|no| stand0[STAND — keep prior label, no new entries]
    conf -->|yes| adx{ADX}

    adx -->|ADX greater than 25| hTrend{H greater than 0.5?}
    hTrend -->|yes| trend[TREND]
    hTrend -->|no| stand1[STAND — conflict]

    adx -->|ADX less than 20| hRange{H less than 0.5?}
    hRange -->|yes| range[RANGE]
    hRange -->|no| stand2[STAND — conflict]

    adx -->|20 to 25 gray| stand3[STAND — gray zone]

    trend --> tMod[Module: trend-follow OR momentum]
    range --> rMod[Module: mean-reversion]
    stand0 --> zero[size = 0]
    stand1 --> zero
    stand2 --> zero
    stand3 --> zero

    tMod --> risk[Risk 0.2–0.5 percent of paper NAV]
    rMod --> risk
    risk --> size["size = risk / stop distance"]
    size --> paper[Paper fill-sim + journal]
    zero --> journal[Journal STAND — do not live-trade]
    paper --> recon[Reconciliation vs expected]
    journal --> recon
```

### House gates (this card)

- Paper-only. Live trading banned (`JACKIE.md`).
- Risk 0.2–0.5% per trade, not 1% and not the 2% in the RitOnchain example.
- ADX>25 trend / ADX<20 range / else stand-down.
- Hurst H>0.5 required for TREND; H<0.5 required for RANGE.
- Do not live-trade. No path from this markdown to a live order.

---

## OPTIONAL PRE-SCREEN — AEGIS 6-check memecoin/new-token gate (Andrey, 2026-09-11)

Status: **OPTIONAL, paper-only.** Runs ahead of the pre-chart counterparty gate (`BTCC_NEW_PRECHART_GATE.md`) when BTCC paper-tracks any memecoin or newly launched token. Tool adoption optional — the rubric below is chain-agnostic heuristics checkable by hand or with any read-only explorer; AEGIS itself is Andrey's product funnel, we take the doctrine, not the install.

Score each check, weight to 100. Top-3 heavy checks (1, 2, 3) carry 60 of 100 points; failing all three caps the score at ≤40 regardless of the rest. **<40 = no paper slot. 40–70 = journal only, no paper entry. >70 = proceed to the normal regime gate.**

| # | Check | Weight (of 100) | Pass | Fail |
|---|---|---|---|---|
| 1 | Mint authority revoked | 20 | Revoked at launch | Active = creator can print forever |
| 2 | Bundle detection | 20 | No same-block multi-wallet creator buying | Creator buying own token from multiple wallets in one block = fake demand |
| 3 | Holder concentration (top 10) | 20 | <15% healthy | >30% danger ($LAPTOP: one wallet held 10% pre-launch) |
| 4 | Freeze authority | 15 | Revoked | Active = honeypot, creator can lock your sell |
| 5 | LP status | 15 | Burned/locked | Unburned/unlocked = one-transaction rug ($LAPTOP: $48k liquidity vs $144B FDV) |
| 6 | Metadata flags | 10 | Normal metadata | Huge supply for tiny price, zero decimals, missing metadata — lighter weight |

House notes:
- Every flag is visible on-chain **before** retail entry; the $LAPTOP case scored <20/100 with all six flags showing. Even paper-only, scoring first prevents wasting a paper slot on a rug.
- Read-only, local-first, keys-stay-local — matches house doctrine. Any Grok-integration for human-language analysis stays optional and read-only.
- This gate is a **pre-screen**, not a signal: passing it says "not an obvious rug," never "buy." Regime card below still owns the entry decision.

## BTCC REVIEW — 2026-09-11 batch (AEGIS + RuujSs)

Sources: `BTCC_INTEL_AEGIS_LOOP.md` (full detail there; do not duplicate).
1. **AEGIS 6-check rubric** — added above as an optional pre-screen gate for any memecoin/new-token paper analysis. Verdict: adopt as heuristics, paper-only, tool adoption optional. Chain-agnostic; aligns with the existing pre-chart gate (runs before it).
2. **RuujSs loop/graph engineering** (article 2094863867713347584, 88 blocks, full text archived `_tmp_ruujss_text.txt` in 60-Trading) — signal-lifecycle doctrine extracted into `COACH.md` §8. Core thesis: infrastructure that manages signals beats signal-finding; our filter-first + trial-denominator gates are the verifier half of his loop, and the module table already mirrors his single-job node graph.
