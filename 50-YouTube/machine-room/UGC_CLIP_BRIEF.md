# Machine Room — UGC Test Clip Brief (1 clip, $0-first)
Created 2026-09-05 · Sources: `transcripts/diego_exits_ugc.md` (Diego method, verified ASR) + `40-Content/ugc-ad-framework.md` (prompt doctrine) + `V1_VISUAL_PLAN.md` (house stack).
Status: TEST CLIP — not tied to a paid campaign. This is a single-clip pipeline shakedown, not the parked UGC-ad lane.

## What this test is
One ~15s UGC-style clip promoting **V3 — "The $60 Video That Makes $700 While You Sleep"** (youtu.be/RQoBSf_Ol8Q, unlisted). V3 is the right test subject: first-person money story, product is the video itself (no external product lock needed beyond a phone/laptop prop), and a UGC bumper is a plausible public-launch asset once V3 goes live.

Long-form V1–V3 production stays faceless (PIL + Pexels + edge-TTS). This clip is a **new lane test only** — it does not replace anything.

---

## THE CLIP (one spec, two execution tiers)

**Format:** "what worked for me" note (framework format #5) — casual talking-to-lens, phone-camera energy.
**Runtime:** 15s, 8-beat map compressed to 4 beats for the test:

| Beat | Time | On screen | Line |
|---|---|---|---|
| 1 Hook | 0–2s | Creator chest-up, direct to lens | "This video cost me sixty dollars to make." |
| 2 Setup | 2–6s | Creator, slight lean-in | "It's made seven hundred while I slept — and the math is not magic." |
| 3 Demo | 6–12s | Glance down at phone in hand, back to lens (hold phone screen OFF-frame) | "One script, free tools, one render overnight." |
| 4 CTA | 12–15s | Back to lens, soft | "Full breakdown's on the channel — Machine Room." |

**Voice line (verbatim, one take per gen):**
> "This video cost me sixty dollars to make. It's made seven hundred while I slept — and the math is not magic. One script, free tools, one render overnight. Full breakdown's on the channel — Machine Room."

No readable on-screen text is generated (house rule: models garble proper nouns). Captions/CTA card are added in the edit, not in-gen.

**Camera direction (the 3 on-camera anchors, per framework):**
- Chest-height phone pose, front-facing iPhone look — grain, slight chromatic aberration, handheld micro-shake.
- Direct lens contact with real mouth shapes for the full line; face in frame the entire 15s.
- One move total: beat 3 glance-down-to-phone and back. No cuts inside a gen; cuts only between chained shots.

---

## TIER A — $0 BASELINE (run now, tonight)

Ship the same 15s spec with zero spend, zero new tools:

1. **Voice:** edge-TTS renders the voice line (casual-conversational voice setting; one clean take, saved as WAV).
2. **"UGC frame" without an avatar:** PIL-built 9:16 phone-frame mock — navy #0d1b2a / gold #d4af37 house palette — a chest-up silhouette/empty-room still (Pexels, label-free) behind a caption overlay that lands each beat's line as styled captions ("This video cost me $60 to make." → tick up per beat). This is a captions-first UGC pastiche: text-on-phone-video style, no face needed.
3. **Assemble in MPT :8089** (already alive, /api/v1/video_materials): 4 PIL beat cards + edge-TTS audio + handheld-motion preset (MPT zoom-pan), 2s crossfades, captions cut on beat boundaries.
4. **Output:** `V3_UGC_TIER_A.mp4` — compare its hook retention/feel against V3's own intro as the control.

What Tier A proves: the beat map, the voice line, and the CTA — the copy layer — independent of any avatar spend.

## TIER B — DIEGO CHAIN UPGRADE (gated: Jeremy quote first)

Same spec, real on-camera avatar. This is the transcript's method, house-locked. **No spend until Jeremy quotes and approves PolarisUGC/Omni/Nano Banana Pro pricing** (Diego is a co-founder of the tool he links — treat as affiliate-stack, not a free default).

1. **Avatar (original AI person, never a scraped face):** PolarisUGC Generator tab → prompt generator. Prompt layers per framework — no AI-coded language (no "realistic," "candid," "UGC style"); name 6–8 flaws by location (e.g. faint acne scarring on cheeks, one slightly hooded eyelid, chipped nail polish on thumb, jawline stubble uneven at the chin, teeth slightly overlapped on the left); lived-in bedroom/desk room, warm lamp + monitor glow; phone-camera language ("shot on front-facing iPhone, grainy, HEIC look"); grey-backdrop genre instruction ("casting-file framing, plainly lit, unflattered"); load-bearing negative: "no AI-aesthetic styling, no studio lighting, no retouched skin."
2. **Start frame 1 (make-or-break):** most realistic still of the avatar chest-up, direct to lens, mouth mid-word. Download it. This still is the identity source for everything after.
3. **Omni clip 1:** attach avatar still → prompt = camera movement + voice line + behavior only ("handheld front-facing phone, she talks straight to lens and leans in on 'seven hundred', glances down at the phone in her hand on 'render', back to lens"). Generate. Judge: usable or iterate — one variable per retry.
4. **Chain (do not recast):** Nano Banana Pro 2K for any second shot — attach the DOWNLOADED start frame as ref + a separate prop still (phone-in-hand; screen off-frame so no readable type is generated). Four variations, pick one, download → it becomes the next reference. Identity rides the image, never a rewritten description.
5. **Edit:** stitch to the 4-beat map, add PIL caption overlay (same cards as Tier A), edge-TTS only as scratch-track reference — final VO should be the on-camera gen's own lip-synced line if usable, else Tier A's edge-TTS mix.

## Hard rules (both tiers)
- Original AI avatar only for anything public/organic — never a real internet person's face (Diego's explicit warning).
- Image-gen never renders readable text or proper nouns; all labels/captions are PIL.
- Competitor-creative cloning is off-limits; our own concepts only.
- Tier B spend is quote-first through Jeremy, same gate as Seedance.

## Success criteria for the test

## TIER A RESULT (2026-09-05, Hermes cron run) — ✅ SHIPPED
- **Deliverable:** `machine-room/V3_UGC_TIER_A.mp4` — 15.00s, 1080x1920 9:16, h264+aac, ~1.8 MB, $0 spend.
- **Pipeline deviation:** MPT :8089 was DOWN (connection refused) on this run → ffmpeg fallback (same $0 path): 4 PIL beat cards (navy #0d1b2a / gold #d4af37, phone-frame gold bars) + edge-TTS `en-US-JennyNeural` (+8%) verbatim voice line (13.94s, 0.4s lead-in, fade-out) + zoompan handheld micro-motion + crossfades.
- **Crossfade deviation from spec:** brief called for 2s crossfades; at 15s runtime that left most frames mid-fade (QC frame at 3s was garbled double-exposure). Shipped 0.5s xfades, card timings 3.5/4.5/5.5/3.0 = 15.0s exact. Flag if the 2s spec matters more than legibility.
- **QC:** frames extracted at 1.5s and 9s — text crisp, single layer, no clipping (vision-checked). Beat cards: hook / setup / demo / CTA copy verbatim from the beat map.
- **Not done (out of scope):** no avatar (Tier B Jeremy-gated), no upload, no Polaris spend. Copy layer only. Next step if Jeremy approves: Tier B pricing quote, or A/B this hook against V3's own intro as control.
Tier A ships at $0 and is watchable end-to-end. If the copy layer lands, Tier B gets priced and quoted — one avatar frozen, start-frame pack built (talking-to-lens / phone-in-hand / desk), reused for every future short bumper. If Tier A alone carries the hook, Tier B stays parked until a paid campaign exists — matching the framework's standing rule.
> **Suspicion risk (ColinMadden 2097723791220899940):** viewers don't need to PROVE a clip is AI — suspicion alone contaminates everything else on the account. This clip is acceptable because it promotes Machine Room itself with a soft channel CTA (no product sale, no brand trust at stake beyond the channel). Do NOT scale AI-avatar clips onto any client brand account or organic product funnel — paid placements only.
