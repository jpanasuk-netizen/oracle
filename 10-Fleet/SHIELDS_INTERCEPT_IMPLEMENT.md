# SHIELDS INTERCEPT — Implementation Spec (house-gated, drafts only)

**Date:** 2026-09-08
**Source:** https://x.com/scaling_shields/status/2097227773022556617 / article 2097227558949412864 (123 blocks, fetched live via api.fxtwitter — full text in hand)
**Thesis (author):** intercept > attract — outbound captures existing demand instead of waiting for inbound.
**Status:** DRAFT ONLY. No live sends. No DM-COLD. Jeremy gates any send. All income/volume claims below marked AUTHOR-CLAIM (UNVERIFIED) unless labeled house pilot.
**Vault siblings:** `HermesVault/10-Fleet/BIZDEV_SWARM_2026-09-07.md` (if present), `BIZDEV_RESTORE_2026-09-08.md` (if present). Skill inputs: `demand-engine`, `cold-email`.
**Charter rule 3:** NEVER run or recommend keyword-DM funnels. Extract ideas only — no DM COLD engagement.

---

## 1. Offer spec (house version, mapped to Q Streaming / Whop lanes)

Author's offer formula: expensive problem + risk reversal (e.g. "30 calls in 30 days or work free").

House mapping — pick ONE lane per pilot, do not blend:

| House lane | Expensive problem (draft framing) | Risk-reversal draft (NOT live) |
|---|---|---|
| Q Streaming — client delivery (bars/venues, local ops) | "Empty weeknights / missed live events cost you $X/wk in cover + bar" | DRAFT: "First streamed event delivery free if we miss the agreed go-live checklist — you keep the setup." |
| Whop — agent-team lanes / boring-niche calculators | "Leads leaking from no follow-up / no quote tool on site" | DRAFT: "If the lane doesn't ship to spec in 14 days, you don't pay the build fee — you keep the spec doc." |
| Data/ops (Micron/Cargill-style proof) | "Ghost applicants / stalled pipelines burning staff hours" | DRAFT: "Pilot scoped to one report/workflow; if it doesn't save agreed hours in 30 days, pilot fee credited." |

Rules for offer copy:
- Income claims ($/mo, $/client) NEVER go into offer copy. Unverified author math stays in §5 for planning only.
- Deadlines must be REAL (demand-engine: no fake urgency).
- One ask, low friction (cold-email skill): interest-based CTA, not "book 30 min" on touch 1.
- Proof must be house proof only: Micron 2080→7000 hrs, Cargill/Horizon/Dawn, 19-of-20 recoveries. No borrowed screenshots.

---

## 2. Infra checklist with costs

Author's full-scale stack (AUTHOR-CLAIM): 60 domains (~$600/yr), 180 inboxes ($150–300/mo), warmup ($50–100/mo), sending tool ($100–200/mo) → ~$400–600/mo total. House does NOT build this day one.

| Item | Author scale (reference) | House-gated pilot (start here) | Est. cost |
|---|---|---|---|
| Domains | 60 (AUTHOR-CLAIM) | **5** separate sending domains (NOT primary domain) | ~$50–60/yr |
| Inboxes | 180, 3/domain (AUTHOR-CLAIM) | **15** (3 per domain × 5) | ~$15–30/mo if Google/MS; ~$0 if Thunderbird-only test |
| SPF/DKIM/DMARC | required | **REQUIRED before any send** — fail = KILL send step | $0 |
| Warmup | paid tool $50–100/mo (AUTHOR-CLAIM) | Manual warmup 2–4 wks, low volume, human replies only | $0 |
| Sending tool | $100–200/mo (AUTHOR-CLAIM) | **Thunderbird BCC batches ≤50** per demand-engine (no new sequencer until pilot proves) | $0 |
| Verification | implied | Verify every address before send; bounce >3% = pause | ~$0 (Treg/manual) |
| Opt-out + logging | implied | One-click/manual opt-out, suppression list, log date/lead/channel/status in 30-CashWar | $0 |
| CRM | HubSpot (theirs) | APPLICATIONS.xlsx + PIPES.md only — no parallel tracker | $0 |

Pilot infra gate: no send step without SPF+DKIM+DMARC passing + Jeremy explicit yes + suppression list live.

---

## 3. List-build sources

Author: 10k+ list via LinkedIn/Apollo/Maps scrape.

House order (demand-engine priority — re-engagement FIRST, cold LAST):

1. **Re-engagement (first):** ex-coworkers, Thunderbird contacts, prior leads, stale proposals with something genuinely new.
2. **Warm/intent:** packet, X, GFM engagers; commenters/repliers in own words (their language = copy).
3. **Lookalike via Treg ($0 stack):** `companies.news`, `apify.linkedin.search.jobs` (~$0.001), `google.serp.news`, `keywords.volume` (~$0.002/call). Cited research only.
4. **Maps/local (only where niche-legal):** businesses with public contact pages; honor robots/ToS; no purchased scraped lists from violating sources.
5. **Never:** purchased lists of unknown provenance, scraped DMs/emails in violation of ToS or law, adding people who opted out.

Hygiene: verify → de-dupe vs suppression → segment by ICP (personas × industries ranked by actual closes) → cap batch size.

---

## 4. Copy — 3 one-liner drafts (DRAFT ONLY, never sent without Jeremy yes)

Style: short / specific / proof, per author + cold-email skill (peer voice, their world first, one low-friction ask). Placeholders in [brackets] — each must be replaced with a real, recent signal before any use.

1. **Short:** `Subject: [venue/event] follow-up — saw [specific recent post/event]; worth a 1-line reply if [outcome] is on your list?`
2. **Specific:** `Subject: [their metric/problem] — noticed [concrete signal from their site/post]; we [did X for Y, house proof number] — worth exploring?`
3. **Proof:** `Subject: [outcome] without [pain] — [House proof: e.g. Micron 2080→7000 hrs / 19-of-20 recoveries]; open to a 2-line outline of how it'd map to [them]?`

Banned in copy: income promises ($54k/mo, $22/client), fake deadlines, "Re:/Fwd:" tricks, {{FirstName}}-only personalization, 30-min call demand on touch 1, any DM-COLD CTA ("comment LINKEDIN", "reply for DM funnel").

---

## 5. Volume math — AUTHOR-CLAIM vs house-gated pilot

### 5A. Author math (AUTHOR-CLAIM — UNVERIFIED, planning reference only)

| Step | Author numbers |
|---|---|
| Sends | 6,000 emails/day → 180,000/mo |
| Positive rate | 1% → 1,800 positives |
| Book rate | 10% of positives → 180 calls |
| Close rate | 15% → 27 clients |
| Revenue | 27 × $2,000 = **$54,000/mo (AUTHOR MATH UNVERIFIED)** |
| Cost | ~$400–600/mo → claimed **~$22/client (AUTHOR CLAIM UNVERIFIED)** |
| Timeline | M1 build / M2 iterate / M3 $15–30k / M6 $50k / M12 team (**ALL AUTHOR CLAIMS**) |

Do NOT quote, promise, or put any of the above into offer copy, proposals, or outreach.

### 5B. House-gated pilot (start here — NOT 60/180 day one)

| Step | Pilot spec |
|---|---|
| Domains / inboxes | **5 domains / 15 inboxes** (3 per domain), warmed 2–4 wks |
| Daily volume | **200–300/inbox/day MAX is author-scale; pilot caps at ≤50/batch Thunderbird BCC**, 1 segment at a time, 1 follow-up max |
| Sends (example) | 15 inboxes × 30/day × 20 days ≈ 9,000/mo ceiling — throttle to smallest test that yields signal (start 200–500 total) |
| Expected (house — NO promises) | Measure only: delivery %, bounce %, reply %, positive %, calls, closes. No pre-filled revenue. |
| Cost | ~$50–60/yr domains + ~$0–30/mo inboxes + $0 tooling = **<$100 to start** |
| Gate to scale | Only if: bounce <3%, spam complaints ~0, positive reply signal, Jeremy approves next batch. Otherwise KILL/iterate. |

---

## 6. 5-minute SLA paradox note (needs staffing)

Author: reply within 5 min → call → close (speed wins).

Paradox: a 5-min reply SLA at author-scale volume (6,000/day → even 1% = 60 positives/day) requires dedicated staffing — inbox triage, instant call availability, same-day proposals. House has none of that today.

House rule: **do not promise 5-min response** in copy or offers. Pilot SLA: high-intent replies (call/pricing ask) → Jeremy same day per demand-engine Layer 3; medium → ProposalCloser draft; low → log. Staffing (triage rotation / call calendar) must exist BEFORE any volume above pilot. Otherwise speed claims become breach-of-promise risk.

---

## 7. Timeline with kill metrics

| Phase | Work | Kill / pause metric |
|---|---|---|
| Wk 1–2 | Offer lock (1 lane), 5 domains + SPF/DKIM/DMARC, suppression list, verify flow | DNS fail → KILL sends until fixed |
| Wk 3–4 | Manual warmup + list Batch 1 (re-engagement/warm only, 200–500) | Bounce >3% or spam complaint → PAUSE, clean list |
| Wk 5–6 | Batch 1 sends (Thunderbird ≤50, Jeremy-gated each), reply scoring | Reply 0% + delivery <95% → KILL angle/list, rewrite before Batch 2 |
| Wk 7–8 | Batch 2 (one variable changed), Batch 1 follow-ups | Positive 0% across 2 batches → KILL lane, revisit ICP/offer |
| M3 gate | Only scale inboxes/batches if positives → calls exist | No calls after ~1,500 sends → KILL scale-up, stay manual |
| M6+ | Author claims $50k/mo + team (AUTHOR-CLAIM) — not a house target | Any scale needs: staffing for SLA + compliance review + Jeremy yes |

Global KILL triggers (any time): primary-domain use, missing opt-out, purchased/violation list, DM-COLD funnel request, Jeremy "no", income claims leaking into copy.

---

## 8. Compliance + KILL list

- [ ] **No DM-COLD engagement:** no "comment X for DM", no reply-blast farms, no keyword-DM funnels (charter rule 3). X/LinkedIn = manual, genuine, one-to-few.
- [ ] **No live sends:** every send needs Jeremy explicit yes + logged date/lead/channel/status. Drafts stay drafts.
- [ ] **No purchased scraping violations:** no lists of unknown provenance, no ToS/law-violating scrapes, honor opt-outs + robots, niche legality checked.
- [ ] **Auth:** SPF + DKIM + DMARC enforced; sending only from warmup'd secondary domains.
- [ ] **Honesty:** income/volume/timeline claims labeled AUTHOR-CLAIM/UNVERIFIED; never in outbound copy; proof = house results only.
- [ ] **Grok:** dead till 9/11 — no Grok-routed steps until then.

**KILL words:** DM COLD funnel request, live-send without approval, primary domain send, missing suppression/opt-out, unverified list blast, income promise in copy.
