# mem/ — Durable Memory (Stage 4)

> What lands here: decisions made, lessons learned, standing rules, verified state (lane dashboards, eval verdicts). Small, high-signal, append-mostly. This is the layer future sessions load first.
> What NEVER lands here: verbatim drops ([[../raw/README|raw/]]), explorations ([[../wiki/README|wiki/]]), ephemeral packets ([[../ctx/README|ctx/]]), shipped artifacts ([[../output/README|output/]]).

## Convention

- Two kinds only:
  - `decisions/YYYY-MM-DD-<slug>.md` — a decision + its evidence + expiry/review date.
  - `lessons/YYYY-MM-DD-<slug>.md` — a lesson (matches existing `10-Fleet/lessons/YYYY-MM-DD-<slug>.md` pattern; link there rather than duplicating) + what changes because of it.
- Required header:
  ```md
  > TYPE: decision | lesson
  > EVIDENCE: [[raw/...]] / [[wiki/...]] / bus path / vault file
  > STATUS: standing | superseded (→ link)   REVIEW: YYYY-MM-DD or never
  ```
- Evidence rule (binding): no source → no claim. A mem/ file without an EVIDENCE link is invalid.
- Supersede, don't rewrite: old file gets `STATUS: superseded → [[mem/...]]`; new file restates + links back.

## Link format

- IN (required): `EVIDENCE:` links to `[[raw/...]]`, `[[wiki/...]]`, `[[../ctx/README|ctx/]]` packet, or vault/bus evidence path.
- OUT: standing rules get linked FROM [[../identity/README|identity/]] or lane indexes (e.g. `30-CashWar/PIPES.md`, `70-Finance/` trackers) — mem/ is source of truth for *why*, lanes hold *what*.
- Feedback-loop mapping: project `Feedback/` folders (HUNT-Packets, LAB-Unified, WHOP-Agent-Lane) feed lessons HERE via link, not copy.

## Session-close packaging rule

1. Every session that made a decision or learned something writes (or links) exactly one mem/ file per item — nothing durable lives only in chat.
2. Each new mem/ file back-links its evidence and forward-links any standing doc it changes.
3. Review dates set; expired reviews show up next session-close. Checklist: [[../SESSION_CLOSE_CHECKLIST|SESSION_CLOSE_CHECKLIST]].
