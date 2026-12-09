# WF-02 — Brief → Drafts (gated production)
Requires: GATE-1 passed (approved angle + locked brief version). Forbidden otherwise.
Output: drafts in `verticals/content/drafts/` → GATE-2 approval → `outputs/`. Drafts only; nothing sends/schedules.

## Reads
Locked `brief.md` + approved `angles.md` + `research.md` + `shared/voice.md` + `verticals/content/voice-guide.md`.

## Steps
1. **Ticket per deliverable** (see `_ticket.md`): deliverable, context refs, checks, dependencies, owner, output link. Ready tickets (deps met) can run in parallel.
2. **Produce.** One ticket = one workflow run. Draft header: campaign, brief version, date, `status: draft`. Save to `drafts/`, link from ticket.
3. **Self-check loop (bounded).** Check against brief + voice red lines + consistency (offer/price/CTA/links match `shared/offer.md`; assets agree with each other — ad must promise what the lander delivers). Failures return with specific feedback; revise + recheck. Limits: ≤3 revision rounds per draft, then escalate to Jeremy with the blocking question. Passing checks ≠ Jeremy will like it — taste is GATE-2.
4. **Ticket update.** Output link + check results + open questions. Mark `ready-for-review`.

## GATE 2 — Jeremy reviews drafts (blocking; nothing publishes before pass)
- Approve / reject-with-reasoning / request-variant. Save the *reasoning* ("this promises X our product doesn't deliver") into `learnings.md` — it becomes a check for the next run.
- Approved assets move to `outputs/`. Rejected drafts stay in `drafts/` with reason; affected tickets re-open.
- Cross-asset review: dates, links, claims, offer consistent across the set, not just per-asset.
- **Publish/send/schedule = separate Jeremy-yes each time.** Approval of a draft is NOT approval to publish.
