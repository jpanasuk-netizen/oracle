# WF-01 — Research → Brief
Input: task Jeremy already does (e.g. "research 20 launches in our niche, develop our campaign").
Output: `verticals/content/campaigns/<name>/{research.md, brief.md, angles.md}` + GATE-1 approval.

## Reads
`shared/offer.md`, `shared/audience.md`, `shared/results.md` (+ customer inbox section).

## Steps
1. **Plan (5–10 min with Jeremy).** Goal, context, what's been tried, open questions. Set relevance criteria: which companies count, what to investigate. Write criteria into `research.md` header.
2. **Research (parallel OK).** External (posts, offers, landing pages, available performance data; conversation scan where available) + internal (customer inbox, past results). Save ONCE to `research.md`: sources + dates, **evidence separated from assumptions**, assumptions labeled `[ASSUMPTION]`.
3. **BizDev angles.** BizDevIdeaBot proposes campaign angles from research + offer + audience; each angle cites what informed it. Save to `angles.md` as `proposed`.
4. **Brief.** Combine: objective, offer/audience refs, deliverables (→ tickets per `_ticket.md`), constraints, done-looks-like. Save `brief.md`.

## GATE 1 — Jeremy reviews direction (blocking; WF-02 forbidden before pass)
- Review: research relevance, angle quality, brief completeness.
- If angles are generic → debug inputs before proceeding (research too broad? customer context missing? constraint omitted?). Fix inputs, re-run.
- Pass = Jeremy marks ≥1 angle `approved` + brief locked (versioned). Record feedback reasoning in `learnings.md` — it becomes next run's instructions.
