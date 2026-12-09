# output/ — Published Artifacts (Stage 5)

> What lands here: finished artifacts shipped OUT of the thinking pipeline — briefs handed to bots, decks, packets, posts, shipped code/configs, reports. Indexed, frozen, attributable.
> What NEVER lands here: drafts-in-progress (live in [[../ctx/README|ctx/]] packets or project `Process/`), source material ([[../raw/README|raw/]]), memory ([[../mem/README|mem/]]).

## Convention

- One artifact per file (or per folder for multi-file artifacts): `YYYY-MM-DD-<slug>/` or `YYYY-MM-DD-<slug>.md`.
- Required footer on every artifact:
  ```md
  ---
  > BUILT FROM: [[ctx/YYYY-MM-DD-<task>-ctx]] · [[wiki/...]] · [[raw/...]]
  > PRODUCED: YYYY-MM-DD by <bot/profile>   CONSUMER: <who/what uses this>
  > STATUS: shipped | draft (drafts live in ctx/ or project Process/ — not here)
  ```
- Frozen on ship: post-ship fixes = new dated version linking back, never silent edits (mirrors packet discipline: per-app photo + JD styling bar rules stay intact).
- Maps to project `Outputs/` (HUNT-Packets/Outputs, LAB-Unified/Outputs, WHOP-Agent-Lane/Outputs): artifact lives in ONE place, the other side holds a `[[...]]` link.

## Link format

- IN (required): `BUILT FROM:` chain — ctx/ packet → wiki/ notes → raw/ drops. Unlinked artifacts are invalid.
- OUT: link forward to consumer (lane file, bus outbox path, published URL) and backward-compatible `supersedes [[output/...]]` line for revisions.

## Session-close packaging rule

1. Every shipped artifact is filed here (or project Outputs/) with a complete `BUILT FROM` chain before the session is declared done.
2. Anything not yet shippable is moved back to a ctx/ packet with a TTL — it does not sit here as `draft`.
3. Consumer link verified (file exists / URL resolves / bus return logged). No Done without evidence. Checklist: [[../SESSION_CLOSE_CHECKLIST|SESSION_CLOSE_CHECKLIST]].
