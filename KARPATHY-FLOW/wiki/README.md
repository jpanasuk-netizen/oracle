# wiki/ — Distilled Evergreen Notes (Stage 2)

> What lands here: one-concept-per-file distilled notes, rewritten in house words, stable over time (people, systems, doctrines, how-tos). Promotion source is always a [[../raw/README|raw/]] drop.
> What NEVER lands here: verbatim dumps (stay in raw/), session-specific packets (go to [[../ctx/README|ctx/]]), durable decisions/lessons (go to [[../mem/README|mem/]]), shipped artifacts (go to [[../output/README|output/]]).

## Convention

- One concept per file: `<concept-slug>.md` (no dates — evergreen; history lives in git/bus, not filenames).
- Required header:
  ```md
  > SOURCES: [[raw/YYYY-MM-DD-<slug>-raw]] (+ further sources)
  > STATUS: seedling | stable | disputed
  > UPDATED: YYYY-MM-DD
  ```
- Body: claim-first, terse, house voice. Every non-obvious claim traces to a `[[raw/...]]` or existing [[wiki/...]] link.
- Disagreements fork to a new file with `STATUS: disputed`, never edit-war inline.

## Link format

- IN (required): at least one `[[raw/...]]` source link per file.
- OUT: `[[wiki/<related-concept>]]` to neighboring notes; promoted decisions link forward `[[mem/...]]`.
- Identity-adjacent facts (who Jeremy is, roster, gates) do NOT get copied here — link `[[identity/...]]` pointers instead.

## Session-close packaging rule

1. Each newly processed raw/ drop yields either a new wiki/ note or an `UPDATED:` touch on an existing one (with source appended).
2. Flip the raw/ header to `STATUS: distilled → [[wiki/<note>]]`.
3. No orphan wiki/ notes: every file has ≥1 source link and ≥1 inbound or outbound concept link. Checklist: [[../SESSION_CLOSE_CHECKLIST|SESSION_CLOSE_CHECKLIST]].
