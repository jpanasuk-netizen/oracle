# raw/ — Verbatim Drops (Stage 1)

> What lands here: untouched source material. intel-ingest mirrors, tweet full-text drops (e.g. the 264-token Karpathy tweet in hand), transcripts, pastes, screenshots, forwarded bot returns, inbox spillover. Verbatim = no edits except a source header.
> What NEVER lands here: summaries, distilled notes, opinions, rewritten versions. Distillation happens in [[../wiki/README|wiki/]].

## Convention

- One file per drop: `YYYY-MM-DD-<slug>-raw.md` (e.g. `2026-09-10-karpathy-memory-tweet-raw.md`).
- Header block (only allowed edit) at top of every file:
  ```md
  > SOURCE: <url | bot-bus path | who pasted + date>
  > MIRROR: intel-ingest | manual | bot-return
  > TOKENS: <approx, if known>  STATUS: unprocessed
  ```
- Never edit body after landing. Corrections = new file linking back.
- Maps to project `Inputs/` (e.g. `10-Fleet/HUNT-Packets/Inputs/`): either symlink-by-link (`[[...]]`) or drop here and link from Inputs/.

## Link format

- raw/ files link OUT only to provenance: source URL, bus path (`C:/Users/jpana/AppData/Local/hermes/shared/grokbot-continuinuty/bus/...`), or the Inbox file they came from.
- Later stages link BACK here: wiki/ctx/mem/output files must cite `[[raw/YYYY-MM-DD-<slug>-raw]]`. No source → no claim.

## Session-close packaging rule

1. Every loose drop (Inbox, chat paste, transcript) is filed here with header + `STATUS: unprocessed`, OR
2. It is already promoted (wiki/ file exists linking back) and header flipped to `STATUS: distilled → [[wiki/<note>]]`.
3. Zero unheadered files. Zero edited-in-place bodies. Checklist: [[../SESSION_CLOSE_CHECKLIST|SESSION_CLOSE_CHECKLIST]].
