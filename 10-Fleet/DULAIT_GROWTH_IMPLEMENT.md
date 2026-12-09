# DULAIT / ChatSEO Growth — Implement (house mapping, drafts only)

> Source: Dulait ChatSEO growth article (289 lines, read in full, local copy `dulait.txt`).
> Claims ($30K MRR, 630 payers, 20K signups, 25% reply, churn 40%→10%, ARPU $30→$40, 400 signups/48h, 3M LinkedIn impressions, 1M Reddit views, clicks 7.5k→22k) are AUTHOR-CLAIMED and UNVERIFIED, except "$30K MRR verified on TrustMRR" which is TrustMRR-cited (still third-party, not independently verified). No income/volume claim goes into copy, outreach, or reports as fact.
> Rule 3: NEVER run "comment X and I'll send you Y" keyword-DM funnels. Extract the lead-magnet idea only — gate delivery behind landing/email, never auto-DM.
> House rule: NO sends without Jeremy yes. The 60/day auto-send loop below is DRAFT ONLY. Shields pilot infra gates (SPF/DKIM/DMARC, suppression list) apply before any send step.
> Siblings: `WHOP_PARTNER_IMPLEMENT.md` (generator pilot, D1–D4 drafts), `SHIELDS_INTERCEPT_IMPLEMENT.md` (offer/infra/list-build), `BIZDEV-CHARLIE/` (Charlie lane).

## 1. Seven-step teardown

| # | Dulait step | What actually happened (author claim) | Transferable principle | House verdict |
|---|---|---|---|---|
| 1 | Validation: 2-day landing + LinkedIn lead-magnets → 400 signups/48h | One headline + email field ("get early access"), both founders post SEO playbook lead-magnets linking to waitlist | Email-for-playbook is the validation, not surveys; dual-poster distribution | Adopt (Rule-3-safe variant) — §2 |
| 2 | Activation paywall: message-5 gate, ~1%→~10% | Found activation point in data (5+ messages = sticky), killed daily free credits, paywall right behind activation | Find YOUR activation point in data, paywall behind it; renewing free credits let users extract value forever | Adopt — §3 |
| 3 | Pricing: middle plan + top-ups, ARPU $30→$40/mo | Added $49 Pro between $29/$79; top-ups that UPGRADE the subscription, not one-off | Middle-option bias + usage overage that ratchets MRR | Adopt — §4 |
| 4 | Channels: LinkedIn+YouTube+WOM = 80% payers; Reddit awareness-only | Tried everything; LinkedIn (1.5k→23k followers) + pre-existing YT brand + WOM paid; Reddit 1M views → ~no payers | Double down on what pays, label the rest top-of-funnel | Adopt — §5 |
| 5 | Outbound loop: extract→enrich→audit→Claude 1-finding message→Sheets→60/day, ~25% reply via share-link | LeadGravity/PhantomBuster leads → site audit via own API → Claude-crafted message around ONE finding + share-link into prospect's own analysis; product does the selling | One specific finding + interactive proof-link beats templated personalization | Adopt as DRAFT ONLY, Jeremy-gated — §6 |
| 6 | Email: 2–3/wk newsletters + 4 lifecycle sequences, clicks 7.5k→22k/4mo | Value newsletters to 8k base (testing daily); sequences: just-signed-up / hit-paywall-no-convert / trial-started / became-customer; freemium-sequence rebuild drove clicks | Lifecycle per journey stage, not one drip; newsletter is a revenue system | Adopt — §7 |
| 7 | Churn war: 100+ calls + pause-not-cancel + credits-die, ~40%→~10% net (~16% logo) | Calls did more than everything else combined; pause 1–3mo (SEO is batched sprints); lose credits on cancel + small cancel-flow friction | Calls > templates; fit retention mechanics to usage cadence (batch/pause, not always-on) | Adopt — §8 |
| + | ICP discovery: web designers upselling €500–1k retainers | 100+ calls surfaced hidden ICP: 1–5-person web shops saying yes to client SEO via one subscription; now outbound target, fastest close | Real ICP hides in customer calls, not the pitch deck | Adopt — §9 |
| + | Pivot: chat → semi-proactive human-in-loop agent | DIY chat expiring under agentic pressure; proactive fixes with human approval (SEO mistakes on live sites are expensive) | Re-check positioning quarterly; done-for-you + approval beats full-auto where errors are costly | Note for Charlie lane / calculator concierge framing |

What I'd-do-differently (author, adopted as doctrine): charge earlier (free unlimited = subsidizing usage + delaying the pay test); LinkedIn+YouTube from day one; Reddit = impressions only; budget for support load at scale.

## 2. Validation asset (house analog)

- **Asset:** one-headline + one-email-field waitlist page per pilot (CONNECT; one Whop-lane demo at a time). Copy the constraint: headline, email field, "get early access" — nothing else.
- **Lead-magnet (Rule-3-safe):** playbook/checklist/audit CTA links to the WAITLIST page, never a comment-trigger. Example: LinkedIn post gives the finding, CTA = "full checklist at [waitlist link]". No auto-DM, no keyword funnel.
- **Dual-poster:** Jeremy + one partner post coordinated (mirrors Dulait+Paul). Target signal: emails-per-48h after playbook posts; kill threshold set before launch (e.g. <50 emails/48h across 2 posts = weak signal, reposition).
- **Beta guard (learn from their burn):** capped beta (≤100 motivated waitlist), usage caps from day one, paywall date pre-announced. Never free-unlimited.

## 3. Activation analog

- Dulait's point: users with 5+ messages stayed; paywall moved to right after message 5; daily renewing credits removed.
- **House translation (per product):** find the sticky action in OUR data first (calculator: e.g. completed sizing + viewed quote path? CONNECT: e.g. N sends/pilot actions? — define from pilot logs, not by copying "5").
- **Rule:** paywall/ask sits directly behind the measured activation point; no perpetually-renewing free tier that lets value extraction loop forever. Free = bounded sample, then decision moment.

## 4. Pricing analog (CONNECT / Whop)

- **CONNECT ($99.99):** Dulait's middle-plan move maps to a 3-tier presentation where the target tier is the middle, not the cheapest. If/when CONNECT gets tiers: anchor high, sell middle; keep $99.99 framing as the "most pick this" middle, never race to cheapest.
- **Whop lanes:** copy the top-up-that-upgrades mechanic — overage/extra quota purchases ratchet the subscription up instead of one-off. Concrete: calculator-concierge or lane overage (extra audits, extra seats, extra sends) offered at exhaustion point as "add to plan" (stays DRAFT until Jeremy prices it).
- **Guard:** no price/publish change live without Jeremy yes (Whop Gate B per partner spec). ARPU +30% claim stays planning-only, never in copy.

## 5. Channel plan (house-mapped)

| Channel | Dulait result (author claim) | House mapping | Priority |
|---|---|---|---|
| LinkedIn (playbooks + lead-magnets, Rule-3-safe) | Core payer driver; 1.5k→23k | Jeremy cadence: teardown/audit posts → waitlist link; NO comment-X-DM | P1 |
| YouTube (Machine Room) | Early carrier + AI-citation asset (AI Overviews/LLMs cite video; un-fakeable) | Machine Room = citation asset: product teardowns, calculator builds, pilot audits; every video → waitlist + newsletter | P1 |
| WOM / share-link | Product does the selling (prospect lands in THEIR analysis) | Every outbound/pilot touch carries a personalized proof-link (their numbers, their mock) — §6 | P1 |
| Own-site SEO (2 pages/wk, bottom/mid-funnel only) | "Close to #1 source" incl. AI citations | 2 pages/wk bottom/mid intent only for calculator + CONNECT pages; track Google + AI-citation separately | P2 |
| Reddit | 1M views, ~no payers | Awareness-only IF cheap; expect impressions, never revenue; deprioritize vs P1s | P3 |
| Cold outbound | 60/day, ~25% reply (author claim) | DRAFT ONLY, Jeremy-gated per send; Shields infra gates apply — §6 | Gated |

## 6. Outbound loop — DRAFT ONLY, NO SENDS

Gate: every draft needs Jeremy yes per send. 60/day auto-send is NOT authorized — drafts + Sheets queue only. Shields gates (5 sending domains separate from primary, SPF/DKIM/DMARC, suppression list, verified addresses, ≤50 BCC batches via Thunderbird, no new sequencer until pilot proves) must pass before any send step. Income claims never in messages.

**Loop (house adaptation of Dulait's 6 steps):**
1. Extract: LinkedIn-post engagers / niche list (LeadGravity/PhantomBuster-class; honor ToS; re-engagement + warm first per Shields order).
2. Enrich: website + contact (PhantomBuster-class → Sheets queue with name/contact/next columns).
3. Audit: ONE finding per prospect from a house asset (calculator sizing gap, fee/friction math, missing quote path — evidence required, screenshots where applicable).
4. Craft: Claude-drafted message around that ONE finding + personalized proof-link (their mock / their numbers — the share-link trick).
5. Queue: Sheets staging; human review every row.
6. Send (GATED): only on Jeremy yes, Shields infra passing.

**Draft O1 — cold opener (1 finding + proof-link):**
> Subject: [one specific finding] on [their site/offer]
> Hi [Name] — [one concrete finding with number, e.g. sizing visitors with no installer path / checkout friction]. I mocked [their offer] with [their pricing] here: [proof-link]. Want it? — [Sender]
> [DRAFT ONLY — Jeremy yes required before any send. No income claims.]

**Draft O2 — bump (3–5 days, once):**
> Bumping once — the mock with YOUR [pricing/offers] is done: [proof-link]. 10-min walkthrough or just the link, either fine. — [Sender]
> [DRAFT ONLY — Jeremy yes required. One ping max, then park.]

**Draft O3 — pilot close (post-reply):**
> Pilot = (1) DRAFT checkout/asset with your branding, you approve before anything live; (2) [traffic/lead path] routed to you; (3) you keep bank/payout control, we verify test payment + access together. If the math doesn't beat your stack, kill it. 15-min scope call? — [Sender]
> [DRAFT ONLY — Jeremy yes required. Owner handles bank details.]

## 7. Email sequences outline (not full copy)

Cadence: 2–3/wk value newsletter to full base (daily only as a time-boxed test with unsubscribe guard). Four lifecycle sequences, one per journey stage:

1. **Just signed up:** deliver the promised asset → one activation nudge toward the sticky action → proof-link/case (house proof only).
2. **Hit paywall, didn't convert:** what they lose at the decision moment → pause/plan-fit note → single CTA back (no discount spiral).
3. **Trial started:** day-by-day path to first win (activation-point checklist) → human help offer → expiry + what-happens-to-credits notice.
4. **Became customer:** first-win confirmation → expansion (middle-tier/top-up analog at exhaustion) → referral/WOM ask → pause-not-cancel education upfront.

Rebuild metric to beat: freemium-sequence clicks baseline → target lift measured in-house (their 7.5k→22k is reference only, not a promise).

## 8. Churn plays (house)

1. **100-call program:** churned + active calls, weekly cadence (author still does 3–4/wk); fix log per call; calls > templates. Start with Shields pilot + CONNECT churners.
2. **Pause-not-cancel:** 1–3mo pause for batch-cadence products (mirror SEO-sprint logic: generator/HVAC seasonal, agency project gaps). Every break shouldn't be a cancellation.
3. **Credits die on cancel + light cancel friction:** forfeiture notice at cancel; keep friction honest (no dark patterns) — state what is lost, offer pause first.
4. Track net vs logo churn separately; their ~10% net / ~16% logo is reference, not target-copy.

## 9. ICP hunt method (hidden-ICP discovery)

- Continue call program until a "spends most + easiest to close" cluster repeats (theirs: 1–5-person web designers upselling €500–1k/mo SEO retainers on one subscription).
- House hypotheses to test in calls (not assumptions): web designers/agencies reselling calculator/SEO retainers; generator/HVAC installers with maintenance contracts; Whop-lane operators wanting done-for-you storefronts.
- Once a cluster repeats 5+ times: retarget outbound (§6) at that title, rewrite landing headline for them, build their onboarding path. Never rewrite the pitch deck before the calls do.

## 10. Claim ledger (evidence discipline)

- UNVERIFIED author claims (planning reference only): $30K MRR trajectory, 630 payers, 20K signups, 400/48h, 1%→10%, ARPU $30→$40, 25% reply, churn 40→10%, 3M LinkedIn impressions, 1M Reddit views, 7.5k→22k clicks.
- TrustMRR-cited: $30K MRR "verified on TrustMRR" — third-party citation, not independent verification; label as such if referenced.
- Into copy/outreach: house proof only (Micron hours, Cargill/Horizon/Dawn, 19-of-20 recoveries, live pilot numbers). Income never in copy.

## 11. Top-3 moves (do first)

1. **Ship one Rule-3-safe validation page + dual-poster playbook** (CONNECT or generator-lane mock): headline + email field, two coordinated posts, 48h email count as go/no-go. Capped beta with usage caps from day one.
2. **Stand up the 4-sequence email skeleton + 2/wk newsletter** on the existing base before any new channel spend — cheapest revenue lever in the teardown.
3. **Queue (don't send) 20 rows of 1-finding outbound** with personalized proof-links in Sheets for Jeremy review — proves the loop mechanics without touching the 60/day gated send.
