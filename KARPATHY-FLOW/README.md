# KARPATHY-FLOW — Second-Brain Memory Flow

> Canonical memory pipeline for HermesVault. Additive only: this folder adds conventions; it never moves existing files.
> Vault: `C:/Users/jpana/Documents/HermesVault/` (canonical; stale root `HermesVault-STALE-20260910/` is quarantined — do not write there).
> Status: LIVE convention as of 2026-09-10. Owner: Leo (dispatch lead).

## The flow

```text
raw/ → wiki/ → ctx/ → mem/ → output/      (+ identity/ as pointers, never copies)
drop → distill → package → persist → publish
```

| Stage | Folder | One-line job |
|---|---|---|
| 1. raw | [[raw/README\|raw/]] | Verbatim drops land here, untouched |
| 2. wiki | [[wiki/README\|wiki/]] | Distilled evergreen notes, one concept per file |
| 3. ctx | [[ctx/README\|ctx/]] | Assembled context packets for a task/session |
| 4. mem | [[mem/README\|mem/]] | Durable decisions, lessons, standing rules |
| 5. output | [[output/README\|output/]] | Published artifacts shipped out of the vault |
| sidecar | [[identity/README\|identity/]] | Pointers to who Jeremy is — never copies |

## Rules (binding)

1. **Additive only.** No moving or renaming existing vault files to fit this flow. New work follows the flow; old work gets linked, not relocated.
2. **Link format:** Obsidian `[[path-or-note]]` everywhere. Cross-layer links required: every wiki/ctx/mem/output file links back to its source (`[[raw/...]]` or [[wiki/...]]).
3. **Identity = pointers, not copies.** identity/ contains links to `10-Fleet/BRAIN_PROFILE_DRAFT.md`, profile `MEMORY.md`/`SOUL.md`, bus evidence — never duplicated prose.
4. **Session-close packaging rule:** every session ends by running [[SESSION_CLOSE_CHECKLIST]] — raw drops filed, wiki distilled, ctx archived or deleted, mem updated, outputs indexed.
5. **Evidence rule:** no source → no claim. Full spec: [[FLOW_SPEC]].

## Project-folder mapping

Existing project convention (`Inputs/Process/Outputs/Feedback`, e.g. `10-Fleet/HUNT-Packets/`, `10-Fleet/LAB-Unified/`, `30-CashWar/WHOP-Agent-Lane/`) maps onto the flow:

| Project folder | Flow equivalent |
|---|---|
| Inputs/ | raw/ (drops) |
| Process/ | wiki/ + ctx/ (distill + assemble) |
| Outputs/ | output/ (ship) |
| Feedback/ | mem/ (lessons back into memory) |

## Intel-ingest hookup

`intel-ingest` mirrors drops to `raw/` verbatim (tweet text, transcripts, pastes). Distillation to wiki/ happens after, never inline in raw/.

## Files here

- [[FLOW_SPEC]] — normative stage contracts, link grammar, promotion rules.
- [[SESSION_CLOSE_CHECKLIST]] — copy-paste checklist run at every session close.
- [[raw/README]], [[wiki/README]], [[ctx/README]], [[mem/README]], [[output/README]], [[identity/README]] — per-layer conventions.
