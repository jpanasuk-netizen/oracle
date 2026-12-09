# V1 (Archegos) Visual Plan — Map/Timeline Layer, $0
Status: TESTED 2026-09-05 · Cost: $0 · Approved path: PIL diagrams + Pexels + edge-TTS

## VERDICT (Q1/Q2)
**YES — maps/timeline layer is doable at $0, but with one rule:**

| Tool | Renders | Text | Cost | Use for |
|---|---|---|---|---|
| image-gen (fal) | rich imagery/maps | ❌ GARBLES ("Mogan Stanley", "ian ails behie" — tested) | ~$0-0.75, quote-first | **label-free backdrops only** (Midtown aerials, trading-floor atmosphere) |
| **PIL renderer (local, proven)** | boxes/arrows/timelines/tallies | ✅ 100% text-perfect (tested: `assets/V1_TRS_pil_test.png`) | **$0** | ALL labeled diagrams, timelines, maps-with-labels |
| MPT :8089 (up, /ping OK) | assemble 9:16 1080p | — | $0 | final render, stills as materials, zoom/cut motion |

Rule: **never let image-gen render a proper noun.** Maps = PIL-drawn (navy #0d1b2a + gold #d4af37 house palette, matches TRS test frame) or image-gen background + PIL label overlay.

## V1 BEAT-BY-BEAT (V1_archegos_script.md)
| # | Beat | Visual | Tool |
|---|---|---|---|
| 1 | Hook: $20B in 36h | Aerial Manhattan, gold countdown ticker (36:00:00 → 00:00:00) | image-gen bg (no labels) + PIL ticker |
| 2 | Family-office loophole | One-liner card: "FAMILY OFFICE → no SEC registration" | PIL |
| 3 | Total return swap | **BUILT & VERIFIED** — assets/V1_TRS_pil_test.png | PIL |
| 4 | "Each bank saw one brick" | Building split into bricks; 4 bank logos each holding one; none see the whole | PIL |
| 5 | Viacom $3B offering | Descending chart line, $3B callout, week-of-March labels | PIL |
| 6 | March 2021 domino timeline | Horizontal timeline: Mar 22 offering → Mar 24 margin call → Mar 25 night meeting → Mar 26 block sales; domino icons fall as VO hits each date | PIL |
| 7 | Bank losses tally | Scoreboard: Credit Suisse $5.5B / Nomura $2.9B / counterparty total; red counter flips | PIL |
| 8 | "Nobody went to jail" → 2024 conviction, 18y sentence (verify sentencing date pre-upload) | Verdict card, gavel icon, dates | PIL |
| — | B-roll filler | Pexels trading floors/newsrooms (existing stack) | MPT |

Motion: PIL frames get MPT's built-in zoom-pan per clip; ~2s crossfades; diagrams land exactly on VO lines (diagram-when-named = the Operations Room retention trick).

## VERIFIED TESTS (2026-09-05)
- image-gen TRS diagram: structure good, **labels garbled → rejected** (assets/V1_TRS_imagegen_test.png kept as counter-example)
- PIL TRS diagram: all labels legible+correct (assets/V1_TRS_pil_test.png, assets/test_diagram.py is the template)
- MPT :8089 alive; /api/v1/video_materials accepts local file uploads

## Q3 — Military/history channel: PARKED
High RPM (Operations Room, Atrum, History Mapped Out proof) but high production cost and Machine Room is finance/business/AI only (one-niche-per-channel rule). Same PIL diagram pipeline would serve it later. Revisit only after V1-V3 prove the pipeline + impression test.

## NEXT (needs go): build diagrams 1-8 as a batch script → feed MPT → render V1 ($0).
