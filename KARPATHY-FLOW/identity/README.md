# identity/ — Who Jeremy Is (Pointers, Never Copies)

> What lands here: POINTER files only — links to the canonical sources of identity, profile, gates, and voice. Nothing substantive about Jeremy is authored here; if it isn't traceable to a source below, it doesn't exist.
> Canonical sources: `10-Fleet/BRAIN_PROFILE_DRAFT.md` (Identity seed — DRAFT until Jeremy confirms each line), profile `MEMORY.md` / `SOUL.md`, bus evidence, `10-Fleet/ROSTER.md`, lane sources of truth (`INDEX.md` table).

## Convention

- Fixed pointer files (create once, keep current):
  - `who-jeremy-is.md` → points to BRAIN_PROFILE_DRAFT §1 + backing evidence.
  - `dispatch-and-roster.md` → points to BRAIN_PROFILE_DRAFT §2 + `10-Fleet/ROSTER.md`.
  - `gates.md` → points to BRAIN_PROFILE_DRAFT §3 (no send/spend/publish without Jeremy; no invented numbers; one job per turn per bot; no Done without evidence).
  - `lanes.md` → points to BRAIN_PROFILE_DRAFT §4 + lane indexes (`20-Hunt/STATUS.md`, `30-CashWar/PIPES.md`, `70-Finance/` trackers).
  - `lab-and-channels.md` → points to BRAIN_PROFILE_DRAFT §5–6.
- Each pointer file format:
  ```md
  # <topic> (pointer — canonical text lives elsewhere)
  > CANON: [[../../10-Fleet/BRAIN_PROFILE_DRAFT]] §N + <MEMORY.md | SOUL.md | bus path>
  > STATUS: draft | confirmed (only Jeremy confirms — bots never flip this)
  - One-line paraphrase max per bullet, then the link. No essays.
  ```
- Labels inherited from BRAIN_PROFILE_DRAFT: `[FACT]` / `[INFERRED]` / `[UNCONFIRMED]` — UNCONFIRMED entries are never acted on.

## Link format

- OUT only: every bullet ends in a link to canon (`[[../../10-Fleet/BRAIN_PROFILE_DRAFT]]`, `[[../../10-Fleet/ROSTER]]`, lane files, bus paths). Inbound links welcome from ctx/ packets and wiki/ notes.
- NEVER copy prose from canon into identity/ or anywhere else (no KanikaBK-style paste rule generalized: point, don't paste).

## Session-close packaging rule

1. No session edits canon-by-side-effect: identity/ gets link-rot repair only (dead links fixed, new canon sections pointed at).
2. Anything learned about Jeremy in-session is proposed as a candidate line (with evidence link) — flagged `STATUS: draft`, confirmed only by Jeremy.
3. Nothing here mutates profile memory, skills, cron, or vault behavior until confirmed. Checklist: [[../SESSION_CLOSE_CHECKLIST|SESSION_CLOSE_CHECKLIST]].
