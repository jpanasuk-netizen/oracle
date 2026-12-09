
# papa_couch Solana memecoin auto-sniper — btcc triage (Leo, 2026-09-05)

Source: x.com/papa_couch/status/2096299700634923137

## What it is
Autonomous Solana memecoin pair sniper: 412 pairs/night scanned, 2 bought (4 SOL total), wallet-tracing rug filters before chart analysis. Claims x9/x11 fills.

## Verdict: KILL for live use. PAPER-RESEARCH only for the filter design.

## Why kill (house rules + risk)
1. **Memecoin sniping = the top of the risk pyramid** — worse odds than any Kalshi/spot position; most pairs are rugs by construction (his own 410/412 rejection rate proves the market is mostly poison).
2. **Autonomous real-money execution** violates house paper-only rule outright. No exchange keys, no live orders, ever.
3. **His claims unverifiable** — screenshots of fills, no audited track record, and "keeps printing" framing = the same money-printer pattern we kill on sight. Could be true; we don't underwrite it.

## The salvage (genuinely good — filter design, not execution)
His insight is a QUALITY GATE pattern, directly portable to our paper-only stack:
- **Trace funders before looking at charts** — counterparty analysis precedes price action
- **Shared funder → reject; 1-hop from deployer → reject** (syndicate/collusion detection)
- **Pool not locked → reject; top holder >30% → reject** (structural rug risk)
- **"The chart is the last thing it looks at"** — fundamentals-of-counterparty before technicals
- **410 no's for 2 yeses is the correct shape** — extreme selectivity beats volume
- **Return the failed UNIT not the batch** (one bad wallet kills only that pair's evaluation)

## Where it plugs in
- btcc watchlist research: add wallet/counterparty checks as a pre-filter row in the confluence board — read-only (public explorers: Solscan, Arkham), no execution
- MM_BOT_PAPER_SPEC: the unit-not-batch failure rule matches what we already folded from Hanako's graph engineering
- NOT scheduled, NOT installed, NO trading logic built


## IMPLEMENTATION (2026-09-05, second review) — the paper-only rug-filter gate
From papa_couch's design (filter logic ONLY — zero execution, zero keys, zero live anything):

### Pre-chart counterparty gate (for any token/pair btcc researches)
Run in order. ANY fail = token off the watchlist permanently, no second look.
1. **Funder trace:** map the first 10-20 buyers' funding wallets (public explorers: Solscan/Arkham/Bubblemaps).
   - Shared funder behind ≥2 buyers → REJECT (syndicate)
   - Any buyer within 1 hop of deployer → REJECT (insider ring)
2. **Structural checks:**
   - Liquidity pool locked? No → REJECT
   - Top holder >30% supply → REJECT
   - Mint authority revoked? No → REJECT
3. **Only if 1-2 pass:** look at chart/momentum/narrative — in that order, last.
4. **Selectivity is the feature:** expecting 99% rejection is CORRECT behavior. A watchlist that rejects everything some nights is working, not broken.
5. **Unit-failure isolation:** one failed check disqualifies only that token; never re-evaluates the whole batch.

### What btcc does with it
- Adds a COUNTERPARTY column to the confluence watchlist template: funder-trace status, pool lock, top-holder %
- Read-only data sources only (public explorers). No RPC nodes, no bot frameworks, no sniping tools installed.
- Applies to ANY token research, not just memecoins — the gate works at every market-cap level.
