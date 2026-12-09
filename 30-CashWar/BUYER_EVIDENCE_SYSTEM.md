# Buyer Evidence System (KNOX 2097369013105971249)
*Source: KNOXTWTS_2097369013105971249.md. The three genuinely-new mechanisms from the Knox Astra/Meta-ads article, applied to our assets.*

## Rule 1 — Quote ≠ Interpretation (evidence discipline)

Every buyer claim that drives creative or copy carries TWO fields, and agents may never merge them:

```
| QUOTE (verbatim + source) | INTERPRETATION (agent's read, flagged as ours) |
| "I didn't pull the trigger because I couldn't tell who'd actually show up" — DM, 2026-09-04 | Fear: contractor reliability, not price. Test with proof-of-process creative. |
```

Procedures:
- **Never let an agent rewrite a quote** — paraphrase happens only in the interpretation column.
- **Before any quote feeds a script, ad, or offer, it gets explicit review** (which claims we accept, which we reject).
- Competitor reviews / public research = questions to investigate, never testimony about OUR product. Marked `[PUBLIC-HEARSAY]`.
- Keep contradictions: "wants hand-holding" and "hates being called" can both be true of different buyers — separate messages, no averaging into one pleasant persona.

**Applied — LocalBiz offer stack:**
- Add `inputs/buyer-evidence.md` to every LocalBiz2Pitch demo build. For each target town/business type: recorded sales calls, DM objections, and (critical) the businesses that said no.
- Ads-Foundation-Audit gains a **Lost-Sale Mining step**: pull the client's last 20 lost conversations (calls, emails, form replies) and read them BEFORE the reviews/testimonials. The lost-sale answers name the ad question; testimonials only provide the proof.
- Machine Room scripts: every factual claim in a script gets a source line (quote/statistic + where it came from). Un-sourced claims get flagged `[UNSOURCED]` in the draft and either sourced or cut before production — this slots into the Layer-4 conversion check as a fifth checkbox: `[ ] EVIDENCE — every claim carries a source line` (CONTENT_PSYCHOLOGY_DOCTRINE script template).

## Rule 2 — The Rejected-Tests Ledger

`tests.md` pattern: every proposed idea that doesn't get built is recorded WITH the rejection reason.

```
## REJECTED
- [2026-09-08] "AI replaces your web guy" angle for LocalBiz launch — rejected: pure negativity toward our own buyers (freelance web guys are a referral source); revisit only as "web guy uses this" partnership angle.
- [2026-09-07] V3 hook "10 signs your booking system leaks money" — rejected: overlaps V2's hidden-warning-signs frame; would test the same appeal twice.
```

Why it compounds: without the reason, a rejected idea returns in a new outfit and gets re-tested, burning a test slot on something we already know fails.

**Applied — X cadence:** the weekly content loop ends with a 5-minute ledger pass — anything proposed and not posted that week goes into `30-CashWar/Content/rejected_tests.md` with one reason line. Drafts folder = `Drafts/` + `rejected_tests.md` as its shadow file.

**Applied — Machine Room:** each video concept that loses the Demand-layer check (100k/<20k test fails) gets one ledger line instead of vanishing. Repeated failed pivots become visible.

## Rule 3 — CAC Honesty (cohort math or "unavailable")

Written rules for any acquisition-math claim in our reports, offers, or client audits:

1. **Acquisition dates ≠ payment dates.** Never divide this week's spend by everyone who paid this week. Follow the acquisition cohort through its full conversion + refund window first.
2. **Check the match rate.** Any "CAC" report states: records mapped / records eligible / unmatched. If matching is partial, the number is labeled a *partial-account diagnostic*, not CAC.
3. **Average rates from totals, never from averages.** Recompute from total counts; a zero denominator → "unavailable," never zero.
4. **Click-based rates stay diagnostic.** Purchases ÷ clicks from ad-platform attribution is an "attributed diagnostic ratio" until first-party click+purchase records are linked for the same group.
5. **The honesty clause:** "We don't have the customer records to answer that yet" + which file would fix it is a complete answer. A made-up return is never a complete answer.

**Applied — LocalBiz Ads-Foundation-Audit:** the audit's metrics section now outputs CAC in this shape or explicitly `CAC: unavailable — need [specific export]`. Also becomes a client-facing differentiator: we show clients the match-rate caveats that other audits skip.

**Applied — LocalBiz pricing/offers:** before promising "lower CAC" in any proposal, the mechanism must name which cohort window and match rate would prove it. No implied income claims we can't compute honestly.

## Standing question (opens every creative cycle)

**"Which buying concern do our current ads/Posts leave unanswered?"** — answer it from the evidence file before generating new hooks. A louder version of the same headline doesn't answer an unanswered concern.

## Jeremy gates
- Confirm the lost-sale source per LocalBiz client (whose DMs/call logs we may read) before running Lost-Sale Mining on any real account.
- Confirm X cadence owner for the weekly rejected-tests pass (fleet bot vs Jeremy's account).
- Metric reports switch to the cohort/unavailable format next cycle — flag any client deliverable already promised with plain "CAC" numbers.
