
# Carnagee 11-step Grok Bot workflow — house gap check (2026-09-05)

Verdict up front: the house already runs 8 of 11 — some BETTER than his examples. Three real gaps + one upgrade.

## Already covered (no action)
1. Steal the roster ✅ — our 17 profiles are narrow-by-design (min-bot rule)
2. Four limits ✅ — charter gates are stricter (send/spend/publish + evidence rule)
3. Bot is a file ✅ — SOUL.md + MEMORY.md per profile; MemCore adds the shared layer
4. Skills chains ✅ — 60+ skills; bot-improver IS his step-5 dreaming loop
6. Watch-bots ✅ — Eve 8am, watcher diff-only, [SILENT] pattern is literally his "nothing today" rule
7. Bot-to-bot handoff ✅ — Leo dispatch + bot-chat delivery; context_from chaining
8. Ugly internal tools ✅ — AutoSocial, HyperFrames, MPT all custom
9. Errands ✅ — house health check is the low-stakes training surface
10. Stop checking ✅ — charter "no Done without evidence" inverted the trust ramp correctly
11. Rules as contract ✅ — charter in SOUL.md; two-lists pattern already in place

## GAP 1 — Evidence as "the tape" (step 4 upgrade)
His bar: screen recordings, source-linked numbers, guesses listed separately, skips explained.
Our jobs return text claims + file paths but NOT recordings/screenshot evidence for web actions.
FIX: qa worker rule addition — "web-action jobs attach screenshot paths; numbers cite source URL; unknowns listed separately." Cheap, big.

## GAP 2 — Fast-lane/slow-lane trigger design (step 6 refinement)
We have fast (sopilot RSS reply drafts) and slow (Monday scan) but no stated DECAY rule for which lane a signal goes in.
FIX: one line in thetubebot's daily queue prompt: "things that decay in an hour = fast lane (today's queue); things that decay in a week = Monday scan."

## GAP 3 — Standing interruption rule per profile (step 10)
His standing rule ("interrupt only for approval, missing data, out-of-scope; otherwise finish and show me") isn't in every profile's SOUL.md.
FIX: append the standing rule line to the 6 working profiles' SOUL.md.

## GAP 4 (upgrade) — Bot-to-bot @-handoff syntax
His @repro → @debug ownership transfer is cleaner than our Leo-relay for SOME flows.
FIX: for build→verify flows, builder/qa already pair; document the pattern in hermes-8-workflows. No infra needed.
