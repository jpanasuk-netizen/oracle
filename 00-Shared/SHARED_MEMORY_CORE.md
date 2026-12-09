# SHARED MEMORY CORE — house build (from NO1ennn's 6-seat model, 2026-09-05)

The model: every agent seat draws from ONE shared memory store. Facts/sources/corrections/preferences/skills/artifacts belong to the seat and persist across conversations. Research saves a source → Review records a correction → Content picks up both without re-explaining.

## House mapping (we have 80% of the parts)
| NO1ennn seat | House seat |
|---|---|
| INBOX | Leo (dispatch — Jeremy's asks route here) |
| RESEARCH | btcc + scout workers + Cynthia |
| CONTENT | thetubebot + poster + Machine Room |
| OPS | Eve + house health + mission-control |
| ENG | Pipe D/E/F outreach lanes (bizdev, poster) |
| REVIEW | bot-improver + qa workers (corrections) |

Shared core candidates already live:
1. **HermesVault** = the primary core (files are the memory)
2. **grokbot-continuity pack** = the cross-fleet mirror (AGENTS/STANDING/vault-mirror → WSL)
3. **Obsidian vault** = the compounding wiki layer (Trinity)
4. **mission-control :3007** = the agent registry

## The gaps (this build closes them)
1. **WRITE-BACK:** seats don't write shared facts. Every bot job that produces a DURABLE fact (verified platform, pricing, correction, contact) must append to `00-Shared/MEMCORE.md` — one line, dated, tagged with the seat.
2. **CORRECTION PROPAGATION:** when REVIEW (bot-improver/qa/Grok) fixes something, the correction goes to MEMCORE.md with `[CORRECTION]` tag — and the daily grok sync carries it to all surfaces.
3. **ARTIFACT REGISTRY:** `00-Shared/ARTIFACTS.md` — one line per artifact: path, what question it answers, which seat owns it.
4. **READ-HEAT (later):** log which MEMCORE lines get cited in job outputs; prune cold lines monthly. Manual at first.

## Rules
- MEMCORE lines are FACTS with dates + tags, never instructions. One line each.
- Jeremy-gates nothing here (memory is internal), but no invented facts — evidence or source path required.
- Seats write, Leo prunes. The 8-seat house map above is the index.
