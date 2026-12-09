# WHOP Money Map — Pipe A (DRAFT, UNVERIFIED where marked)

> Status: working draft. Income figures are AUTHOR CLAIMS marked UNVERIFIED unless sourced. Never copy income claims into offer copy. No spend/move without Jeremy yes. Evidence required.
> Owners: MoneyBot = pipe A free-money + revenue report lane. ProposalCloser = Whop partner referral drafts (sends gated).
> Sources: `transcripts/everestchris_whop_blueprints.md` (blueprint/partner/ads mechanics), `transcripts/thekuchh_whop_x.md` (affiliate/X-distribution lane).

## 1. Platform snapshot (author claims — UNVERIFIED)

- Whop processing fee: **2.7% + 30c** per sale (per task brief; confirm against Whop docs before publishing).
- Scale claim: **$4B/yr, 145 countries** — AUTHOR CLAIM, **UNVERIFIED**. Do not use in offer copy.

## 2. Fee math — $79 one-time sale example

Assumption: flat 2.7% + $0.30 deducted from gross, no other fees.

- Gross: **$79.00**
- Percentage fee: 79 × 0.027 = **$2.133**
- Fixed fee: **$0.30**
- Total fee: 2.133 + 0.30 = **$2.433**
- **Net payout: 79 − 2.433 = $76.567 → $76.57**

Scale reference (same formula): 10 sales = $765.67 net; 100 sales = $7,656.70 net.

## 3. $50 ad test loop cashflow (pending → campaign → pixel)

Per author transcript (`everestchris_whop_blueprints.md` ll.116-139):

1. **Earn → pending balance.** Sales land in Whop pending balance.
2. **Fund same-day.** Fund Meta (Facebook/Instagram) campaigns directly from pending balance the same day — no waiting days for payout, no setup cost, no minimum; you pay only the ad spend.
3. **Run on agency accounts.** Campaigns run from Whop dashboard on Whop's agency accounts (claimed top-tier standing, Meta rep + Whop manager) instead of your own Meta Ads Manager. TikTok/Google/Snap/X/Reddit listed as coming.
4. **Pixel attribution.** Whop pixel attributes from real payment data (not browser signals), auto-provisioned on account connect, seeded with existing Whop sales; ships pre-installed on blueprint sites. Read via `whop stats get` / dashboard.
5. **Recycle.** Winning creative = the outreach message that already converted (rule: no paid ads until 2 weeks of outreach identifies the converting message). Losers killed fast; winners funded again from fresh pending balance.

$50 test shape: $50 pending → 1 campaign / 2-3 creatives (converted outreach messages) → pixel reads checkout events → kill or scale. NEVER launch without Jeremy yes (no-spend rule).

## 4. Partner + Blueprint cuts (AUTHOR CLAIMS — UNVERIFIED, per brief + transcript)

- **Partner program** (enroll once, referral link): claimed **30% lifetime revshare of Whop fees** on directly referred businesses, plus **~1% of referred businesses' ad spend**. Transcript adds: 4 income sources (sales = Whop gross profit share; ad spend = share of spend itself; transfers = profit on balance movements; card interchange = profit on Whop-card use) across **two tiers** (direct + second-tier smaller share). Percentages in this section are AUTHOR CLAIMS — UNVERIFIED.
- **Blueprint build**: claimed **10% of Whop's gross profit on every sale made by each business deployed from your blueprint**, recurring per business for as long as they run. Comes out of Whop's share, not the business's revenue. (Matches transcript ll.79-85.)
- **Stack**: business deployed from your blueprint via your partner link ⇒ blueprint 10% + partner earnings on all four sources + optional ads retainer (advertiser role = their ads dashboard, no business handover).
- Reads: `whop partners lists` (referred, settled/pending/paid) + public referrer leaderboard.

## 5. Sandbox coverage table (per brief; note CLI caveat)

Author transcript states **the Whop CLI has no sandbox — only key permissions stand between the agent and production** (l.144). Table below follows the task brief's sandbox scope; treat anything outside test-card payments as PRODUCTION unless verified otherwise.

| Area | Sandbox-safe? | Notes |
|---|---|---|
| Test-card payments | YES | Only confirmed sandbox coverage |
| Payouts / withdrawals | NO | Production money movement — Jeremy yes required |
| Apps / deploys / products | NO | Hits production account (key-permission gated) |
| Messaging / outreach sends | NO | Manual/batch approvals separate; ProposalCloser gated |
| Other payment methods | NO | Not covered — verify before use |
| Ads / ad spend | NO | Real spend — never launch without Jeremy yes |

## 6. DRAFT ONLY — Partner referral outreach (DO NOT SEND — ProposalCloser gated)

> Draft v1, 2026-09-08. No send. Awaiting Jeremy approval + evidence.

Subject: your niche + a live site in one click?

Hey [Name] — I built a Whop blueprint for [niche]: products, pricing, checkout and site already wired. Deploying gives you your own copy at your own whop.site address.

Want me to spin up a preview with your prices on it so you can see it live before you touch anything? If it fits, deploy here: [PARTNER_LINK].

— Jeremy

## 7. DRAFT ONLY — $79 one-time product brief (DO NOT CREATE — MoneyBot lane)

> Draft v1, 2026-09-08. No product created. Awaiting Jeremy approval.

- Name: [Niche] Quick-Start Pack — $79 one-time
- Promise: [one concrete outcome, no income claims]
- Includes: checklist + prompt/one-pager PDF + 20-min walkthrough video + DM support (7 days)
- Price: $79 one-time → net **$76.57** after 2.7%+$0.30 (see §2)
- Delivery: Whop product + checkout link; pixel-tracked
- Validation: deploy → 2-week manual outreach → kill/scale per §3; ads only after converting message found
- Forbidden: income claims, $4B/145-country stats, any UNVERIFIED figure in customer-facing copy
