# HeliosGen End-to-End Video Production Pipeline
Built 2026-09-13. App verified working (image gen confirmed; falcon test rendered).
kie.ai key installed in app settings. Models confirmed available in our build:
Images: nano-banana, nano-banana-2/pro, seedream-5, gpt-image-2/2.5, grok-imagine
Video: veo3/veo3_fast/veo3_lite (frames or references mode), gemini-omni-video (4-10s),
kling-3.0(+turbo/motion), seedance-2/2.5, minimax-h3, grok-imagine video

## THE E2E CHAIN (node canvas)

```
[Prompt Node] ──→ [Image Generator Node] ──→ [Video Generator Node] ──→ (repeat for
  (script beat)     nano-banana-pro            veo3_fast, frames mode       each beat)
                    16:9 or 9:16               startFrame = the render      ↓
                                               endFrame = next beat   [Video Input Node]
                                                                        stitch via editor
```

### Beat structure (5-beat 30s — Ky Markets structure + our proof beat)
| Beat | Seconds | Content | Model chain |
|---|---|---|---|
| 1. HOOK | 0-3s | pattern interrupt frame | nano-banana-pro → veo3_fast |
| 2. AGITATE | 4-10s | the problem, specific | nano-banana-pro → veo3_fast |
| 3. REVEAL | 11-20s | the solution concept | nano-banana-pro → veo3_fast |
| 4. PROOF | 20-25s | one number, one result | still image + text overlay |
| 5. CTA | 25-30s | "full breakdown in bio" | end card (static) |

### Per-beat prompts (property-render funnel example, generator vertical)
- B1 frame: "photorealistic suburban house at dusk, rain starting, camera low angle,
  dramatic sky" → video: "slow push-in on the house, lights flicker and go out, rain
  intensifies, moody"
- B2 frame: "same house exterior, family visible through window with flashlights,
  cold blue tones" → video: "static hold, subtle handheld shake, flashlights sweeping"
- B3 frame: "same house, standby generator installed on concrete pad beside house,
  clean conduit, warm window light restored" → video: "slow reveal pan across the
  generator pad, lights come back on window by window"
- B4: calculator result card (sized kW, runtime) — static overlay
- B5: end card, soft CTA text — static

### Ops rules
- veo3_fast for drafts (cheap), veo3 quality only for the final winner
- 9:16 for TikTok/Shorts, 16:9 for Machine Room
- Save every intermediate frame — the image renders are reusable as thumbnails/OG
- Kill any beat that doesn't land in the 24h test, re-cut variations of winners
- Cost discipline: image beats ~$0.02-0.04 each, veo3_fast ~$0.20-0.40/clip

## Where output goes
1. Download renders from the app (generated/images, generated/videos)
2. Stitch + text overlays: OpenMontage/HyperFrames ($0 stack) or CapCut
3. Publish queue: Machine Room (11am/5pm IG, 6pm YT) via thetubebot; @3jsa7 TikTok lane
4. Track: per-beat retention on first 20 posts; scale winning hook variations
