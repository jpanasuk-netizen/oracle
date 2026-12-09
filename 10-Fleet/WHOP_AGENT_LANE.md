# WHOP Agent Lane — walkthroughs → house owners + gates

> No live calls, no auth. All IDs below are **ILLUSTRATIVE** (e.g. `whop_prod_EXAMPLE`, `chk_EXAMPLE`, `acct_EXAMPLE`). Do not treat as real.
> CLI: `@whop/cli` 0.16.3 · always via `HermesTools/whop-cli-lane/whop-safe.sh` (PLAN_FIRST) · `--format json` default · every run audit-logged.
> Hard lane rules: no CLI dry-run (use sandbox + approvals + plan-first) · scoped keys, CLI cannot create/rotate keys (dashboard-only, wrapper blocks) · sensitive = payouts/refunds/disputes/ad-budget-up (always Jeremy yes) · EIN/tax via Whop verification, never self-store · shared computer ≠ security boundary.

## A — LLC setup (`whop accounts llc`) → Owner: Jeremy + attorney note

- Illustrative: `whop accounts llc` quoted ~$400 via doola referral (state-dependent).
- Steps: `whop-safe.sh accounts llc --help` → read-only inspect → Jeremy decides state/entity → attorney note before filing → file in dashboard, never CLI money path without gate.
- **Gate A:** `JEREMY_YES=1` + written attorney note on file. No note → HOLD. Not legal advice.

## B — $79 Freelance OS product → plan → checkout link → Owner: Hermes-bot (draft link)

- Illustrative: product `whop_prod_EXAMPLE` ($79), plan `plan_EXAMPLE`, checkout `https://whop.com/checkout/chk_EXAMPLE`.
- Steps: `whop-safe.sh products list` (safe) → create product/plan as DRAFT → emit checkout link as draft → Hermes-bot serves draft link only; publish needs Gate B.
- **Gate B:** Hermes-bot draft link approved by Jeremy before any publish/price change (price change = money → `JEREMY_YES=1`).

## C — 7-day revenue → 2 creatives → $50 on winner → Owner: ads lane, draft creatives HOLD $50

- Illustrative: 7-day revenue export `stats_EXAMPLE.json` → creatives `creative_A_EXAMPLE`, `creative_B_EXAMPLE` → winner spend $50 from pending balance + first-party pixel.
- Steps: read-only `stats`/`exports --format json` → draft 2 creatives (no publish) → Jeremy picks winner → only then funded.
- **Gate C:** creatives stay DRAFT; any ad-budget-up requires `JEREMY_YES=1`; HOLD $50 cap; ads LAST after outreach per house skill. Wrapper holds `ad-budget|ad-spend|promot|boost` without approval.

## D — stats/exports JSON/CSV → Owner: MoneyBot nightly

- Illustrative: `whop-safe.sh stats --format json > stats_EXAMPLE.json`, `exports --format csv > revenue_EXAMPLE.csv`.
- Steps: MoneyBot nightly cron pulls JSON/CSV via wrapper (read-only, no gate) → revenue report → ProposalCloser/Hermes-bot/LEO digest consume it.
- **Gate D:** none for reads; any refund/dispute/payout surfaced in the report escalates to Jeremy (`JEREMY_YES=1` required to act). Membership-cancel always Jeremy.

## Gate list (canonical)

| # | Gate | Condition | Without it |
|---|------|-----------|------------|
| A | LLC file | `JEREMY_YES=1` + attorney note | HOLD |
| B | Product publish / price change | Jeremy approves Hermes-bot draft link; `JEREMY_YES=1` for money effect | stays DRAFT |
| C | Ad spend | `JEREMY_YES=1`, $50 cap, winner-only, pending balance, pixel attached | creatives DRAFT, spend HOLD |
| D-act | Refund / dispute / payout / membership-cancel | `JEREMY_YES=1` per action | report-only, HOLD |
| X | Auth-key create/rotate | dashboard-only, never CLI | wrapper BLOCKED, exit 1 |

House mapping: ProposalCloser (referrals/outbound) · Hermes-bot (checkout/license) · MoneyBot (revenue report) · tube clipping · Eve intel · LEO digest. Blueprints 2.0: deploy vs build. 4 income layers. Ads LAST after outreach.
