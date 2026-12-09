# ctx/ — Assembled Context Packets (Stage 3)

> What lands here: task- or session-scoped context assemblies — the exact bundle of links + brief a bot needs to execute one job (briefs, campaign packets, session primers, handoff bundles). Ephemeral by design.
> What NEVER lands here: verbatim sources (stay in [[../raw/README|raw/]]), evergreen knowledge (belongs in [[../wiki/README|wiki/]]), durable memory (belongs in [[../mem/README|mem/]]).

## Convention

- One packet per task: `YYYY-MM-DD-<task-slug>-ctx.md` (mirrors the `briefs/` pattern in `10-Fleet/BIZDEV-CHARLIE/briefs/`).
- Required structure:
  ```md
  # <task> — ctx packet (YYYY-MM-DD)
  > GOAL: <one line — what this packet enables>
  > SOURCES: [[raw/...]] · [[wiki/...]] · [[identity/...]] pointers as needed
  > TTL: <session | YYYY-MM-DD — when this packet expires>
  > OUTPUT TARGET: [[../output/README|output/]]/<planned-artifact> or project Outputs/
  ## Must-read (ordered)
  1. [[...]] — why (one line each)
  ## Constraints / gates
  - ...
  ## Working notes (during session only)
  ```
- Keep it lean: links + one-line whys, not pasted prose. If a fact is missing upstream, distill it in wiki/ first, then link.

## Link format

- IN: `[[raw/...]]` drops + `[[wiki/...]]` notes + `[[identity/...]]` pointers. Identity facts enter ONLY as identity/ links.
- OUT: exactly one `OUTPUT TARGET` — the output/ artifact or project `Outputs/` file this packet exists to produce.

## Session-close packaging rule

1. On session end each ctx/ packet is CLOSED: `TTL` honored — completed packets get `STATUS: consumed → [[output/...]]` footer; still-live ones get a refreshed `TTL` + one-line carryover note.
2. Working-notes section is scrubbed: anything durable moves to [[../mem/README|mem/]] (lesson/decision) or [[../wiki/README|wiki/]] (concept).
3. Zero open-ended packets left without a TTL. Checklist: [[../SESSION_CLOSE_CHECKLIST|SESSION_CLOSE_CHECKLIST]].
