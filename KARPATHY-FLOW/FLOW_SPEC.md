# FLOW_SPEC — Karpathy-Flow Normative Spec (v1.0 · 2026-09-10)

> Normative contracts for `KARPATHY-FLOW/`. README files are the human summary; THIS file decides disputes. Additive-only ordering: raw → wiki → ctx → mem → output, identity as sidecar pointers.

## 1. Stage contracts

| # | Stage | Dir | Input | Output | Invariant |
|---|---|---|---|---|---|
| 1 | Capture | raw/ | any drop (intel-ingest mirror, paste, transcript, bot return) | headered verbatim file | Body byte-identical to source; only header added |
| 2 | Distill | wiki/ | ≥1 raw/ file | evergreen note or update | ≥1 `[[raw/...]]` source link; one concept per file |
| 3 | Assemble | ctx/ | raw/ + wiki/ + identity/ pointers | TTL-bound packet | Exactly one OUTPUT TARGET; links not pasted prose |
| 4 | Persist | mem/ | session evidence (ctx packet, outputs, feedback) | decision / lesson file | EVIDENCE link required; supersede-don't-rewrite |
| 5 | Publish | output/ | ctx/ packet + wiki/ + raw/ chain | frozen artifact | Complete BUILT FROM chain; consumer link verified |
| — | Identify | identity/ | canon (BRAIN_PROFILE_DRAFT, MEMORY/SOUL, roster, lanes) | pointer file | Zero authored claims; links only |

## 2. Link grammar (Obsidian `[[...]]`)

- Every non-raw file carries explicit source links. Direction: output → ctx → wiki → raw. Any break = invalid file.
- Identity facts appear anywhere ONLY as `[[identity/...]]` pointers.
- Project folders (`Inputs/Process/Outputs/Feedback`) interoperate by link: Inputs↔raw, Process↔wiki/ctx, Outputs↔output, Feedback↔mem.

## 3. Promotion rules

- raw → wiki: allowed when header has SOURCE + STATUS; flip raw header to `distilled → [[wiki/...]]`.
- wiki → ctx: free (link any stable/seedling note; disputed notes flagged in packet).
- ctx → mem: only evidence-backed decisions/lessons; scrub working notes.
- ctx → output: only via stated OUTPUT TARGET; artifact frozen on ship, revisions are new dated versions.
- mem → identity: NEVER automatic. Identity changes require Jeremy's explicit yes (BRAIN_PROFILE_DRAFT draft rule).

## 4. Naming

- raw: `YYYY-MM-DD-<slug>-raw.md` · ctx: `YYYY-MM-DD-<task>-ctx.md` · mem: `decisions|lessons/YYYY-MM-DD-<slug>.md` · wiki: `<concept>.md` (evergreen, no date) · output: `YYYY-MM-DD-<slug>[.md|/]` · identity: fixed pointer filenames.

## 5. Session-close (normative)

Session is NOT closed until [[SESSION_CLOSE_CHECKLIST]] is fully ticked: raw filed+headered, wiki distilled-or-touched, ctx consumed-or-retTL'd + scrubbed, mem written per durable item, outputs frozen+indexed, identity link-rot repaired, no UNCONFIRMED acted on. Accordions to lane gates (charter: no send/spend/post without Jeremy; no Done without evidence).

## 6. Non-goals / prohibitions

- No moving existing vault files. No editing raw/ bodies. No copying identity prose. No draft artifacts in output/. No sourceless mem/ claims. No ctx/ packets without TTL.
