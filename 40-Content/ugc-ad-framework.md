# UGC Ad System — Framework Notes (stolen from twoclipping, $0)

> **PAID-PLACEMENT-ONLY WARNING (ColinMadden 2097723791220899940, 2026-09-09):** AI UGC survives ONLY inside paid ads where distribution is bought and the viewer never visits our brand account. Never run these under an organic brand presence: perceived-AI content taxes EVERYTHING adjacent to it (study: -17% premium perception, -11% trust, -14% purchase consideration on ads merely NEXT TO perceived-AI content) and organic feeds punish it because avatars generate no shares/saves/comment threads. AI's correct role: invisible labor only (variant drafting, fatigue detection across the post roster, trending-sound mapping, cutting organic winners into paid cuts). Face on camera stays human for anything organic.
Source: ad-system.twoclipping.workers.dev/fable-ugc-ad-system.md (full copy: `ugc-ad-framework-full-fable.md`, same dir).
Status 2026-09-05: NOT installed. Landing page is affiliate-gated; Seedance 2.5 video gen is PAID (never run without Jeremy quote+yes). Concept risk: only ever rebuild OUR OWN ads / original concepts — never clone competitor creative verbatim (ToS/IP).
Value: the prompt-doctrine is excellent and model-agnostic. What follows is the stolen structure.

## The pipeline (8 stages)
0. **Scan reference ad → "bones sheet"** (only from our own ads or original concepts): format+mechanism w/ confidence, hook, beat map (0-2s/2-4s…, product first appearance timestamped), camera, creator, product, environment/light, overlay timing, sound. Keep bones (format/beat map/camera/hook shape), swap parts.
1. **Pick format by product core loop, not category** — 8 proven formats: shocked reaction+demo, product-as-gameplay overlay, notification-as-punchline, mascot engine, "what worked for me" note, spot-the-AI split screen, accidental discovery, trend-template cloning at volume. Post that flexes does numbers; post that pitches doesn't.
2. **Cast creator (reference image, 5 layers)**: strip AI-coded language (also "candid"/"realistic" — they backfire); name 6-8 flaws BY LOCATION; lived-in room; phone-camera language ("iPhone front-facing, HEIC-style, chromatic aberration, grain"); load-bearing negative "no AI-aesthetic styling". Grey-backdrop rule: genre instruction ("casting file, plainly lit, unflattered") beats negatives. Expression sheet: 6 frames incl. a real laugh that creases the eyes.
3. **Lock everything that drifts**: CHARACTER lock (restate named flaws — video models smooth them out), VOICE lock (physical description, "modeled after [real person] doing [specific thing]", defend with accent negatives; paste verbatim every gen), PRODUCT lock (separate clean product ref if any visible text — models can't invent readable type), start-frame rule (every speaker visible in frame 1).
4. **Video prompt = 11 blocks in order** (style, CHARACTER, ENV, VOICE, TIMELINE, LIP SYNC, PHYSICS, CAMERA, LIGHTING, STYLE+negatives, SOUND). Syntax: ( ) music, < > SFX, { } dialogue, 【 】subs. **8-beat 15s timeline**: hook 0-2 → product reveal 2-4 → setup 4-6 → demo/hero 6-8 (the beat that sells) → proof 8-10 → second use 10-12 → beauty cuts 12-14 → soft CTA 14-15. Alternate on-camera/VO; on-camera needs 3 anchors (chest-height phone pose, direct lens contact w/ mouth shapes, face in frame entire time). Negative powerhouse + PHYSICS block (broken physics = the AI look).
5. **Refs**: ref carries identity, prompt carries the scene — never re-describe identity. Multi-gen consistency requires image-to-image chaining, not parallel generations.
6. **13-point pre-spend checklist** (see full doc Stage 6) before any paid generation.
7. **Versions = matrix**: 5 creators × 5 hooks × 2 angles = 50. One variable per swap. Locks copied not rewritten. File names `c02-p01-a1-h3`. Gen order: product refs → creator frames → ref sheets (i2i) → start frames → videos.

## Machine Room relevance
House match: the "diagram-when-named" / beat-mapped retention discipline is the same doctrine as V1's beat plan; the negative-powerhouse idea (grow the list from every failed gen) applies to our image-gen backdrops. Actual UGC ad production stays parked until a paid campaign exists.


## DIEGO METHOD (Diego.exits, 2026-09-05, verified transcript in HermesVault/transcripts/diego_exits_ugc.md)
Start-frame chain, ~10 min per multi-clip UGC set:
1. Pinterest setting still (search the SCENE, e.g. "woman in cars")
2. Prompt generator → recreate an ORIGINAL AI avatar from the reference (never use a real internet person's face for ads/organic — his explicit warning)
3. Omni model + avatar ref → prompt = camera movement + voice line + behavior → generate
4. While clip 1 renders: Nano Banana Pro 2K start frame #2 = character ref + product-in-hand ref, 4 variations
5. Download best still → it becomes the next reference. Repeat with product talk. Chain as long as needed.
Uses: organic, paid ads, VSLs. "The start frame either makes or breaks your UGC clips."

HOUSE PLUG (Machine Room / thetubebot): parked UGC-ad/VSL lane — does NOT replace V1-V3 (PIL + edge-TTS).
Character lock = ONE AI avatar + downloaded start frames (same i2i chain). Product lock = second still, not invented type.
Quote-first: get PolarisUGC pricing before any spend (Jeremy gate).


## Eclipse 5-step UGC workflow (2026-09-06, 30-60 min per ad)
1. Script: product image → Claude → 10 ad angles → pick one → AIDA script + social proof line
2. Influencer: Pinterest "girl selfie" → AI tool tweak ~20% likeness → same face every clip (matches Diego original-avatar rule)
3. Clips: prompt → 5 video prompts w/ durations → Kling 3.0 turbo, 5 tabs parallel, 2s buffer
4. B-roll: product footage while clips generate (TikTok/b-roll sources)
5. Edit: CapCut desktop, track magnet OFF, scene change ~every sentence ("she says 'rub it on', show rubbing"), auto captions
Cadence philosophy: 5-10 ads/day beats perfectionist. Paid tools (Kling, CapCut) vs house $0: MPT+ffmpeg assembles, edge-TTS voices — the STRUCTURE transfers (scene change per sentence is the key edit rule).
