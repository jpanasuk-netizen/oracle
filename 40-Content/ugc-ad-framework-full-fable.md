---
name: fable-ugc-ad-system
description: Run the full AI UGC ad pipeline with Seedance 2.5 on Fable 5.1 or any frontier model - scan a winning reference ad (frames or a video) into its bones, pick the proven ad format for a product, write a hyper-realistic character reference image prompt (named imperfections, lived-in room, phone-camera language, anti-AI negatives), lock the character, voice and product, write the 11-block Seedance 2.5 video prompt on the 8-beat 15 second UGC timeline with physics and negatives, then multiply one ad into up to 50 versions by swapping creators, products and angles. Use whenever the user wants an AI UGC ad, wants to rebuild a competitor's winning ad, needs a creator reference image, a Seedance or Kling video prompt for an ad, wants many versions of one ad, or has an output that looks AI, plastic, glossy, cinematic or posed when it should look like real phone footage.
---

# UGC Ad System

One pipeline. Scan a winning ad into its bones, pick the format, cast the creator, lock everything that drifts, write the Seedance 2.5 prompt, check it before you spend a generation, then multiply it into versions by swapping the creator, the product or the angle. Runs inside Fable 5.1 as a skill or pasted into any frontier model as instructions. It writes every reference prompt and video prompt; your image and video tools render them.

The model you are fighting has a built-in attractor: glowy skin, perfect symmetry, curated rooms, posed energy. Every stage below exists to pull the output off that attractor. Skip a stage and the model fills the gap with its default, which is the AI look.

For anything Seedance-specific beyond this file (reference binding, staged 30 second videos, editing, extension, blockouts, limits), route to the `seedance-2-5-prompts` skill. This file is the ad pipeline; that one is the spec.

---

## STAGE 0 - Scan the reference (when you start from a winning ad)

Most good ads are rebuilds. Start from an ad that already works in the niche and take its bones, not its footage.

**Get frames.** A video is read as frames. If a frame extractor or video-reading skill is available (for example `claude-video-vision`), pull the first frame plus one frame per second. Otherwise the user drops four to six freeze frames: the first frame, the product's first clear appearance, the hero beat, the last frame. The first frame matters most; the whole format hangs on it.

**Extract the bones, in this order, as short chips:**
1. Format and mechanism (from the Stage 1 table) with a confidence score, e.g. `"what worked for me" - 0.90`
2. Hook: the first spoken or written line and what it is doing (question, confession, correction, flex)
3. Beat map: what happens at 0-2s, 2-4s and so on, with the product's first appearance timestamped
4. Camera: front or rear, height, handheld or propped, framing, cuts per 15 seconds
5. Creator: age range, hair, skin, clothing, energy, accent or delivery. Described, never named
6. Product: what it is, what text is visible, how it is held and lit
7. Environment and light: room, props, light source, which side of the face is brighter
8. Overlay timing: on-screen text or captions and when they land
9. Sound: room tone, music, spoken language

**Keep the bones, swap the parts.** Keep: format, beat map, camera, hook shape. Swap: the human (Stage 2 casts your creator), the product (Stage 3 product lock), or both. Never copy the creator's face or the footage. The reference is a structural template, not an asset.

Output of this stage: the bones sheet. Every later stage reads from it.

---

## STAGE 1 - Pick the format (before writing a word)

Match the product's core loop to a format's mechanism, not its category. Eight proven formats:

| Format | Mechanism | Fits |
|---|---|---|
| Shocked reaction + demo | reaction plants a question, the demo answers it. Product is the punchline, never the pitch | almost any app with one impressive action |
| Product-as-gameplay overlay | the demo is entertainment; watch time is total | products with a visual or absurd core loop |
| Notification as the punchline | comedy dressed as embarrassment; shares reach non-users | apps with screenshot-worthy copy |
| Mascot / character engine | people skip ads, not characters; recognition compounds | brands willing to run a character, not a product |
| The "what worked for me" note | reads as a peer sharing; the app is item 2 or 3 in a list, never item 1 | fitness, habit, wellness |
| Spot-the-AI split screen | a question farms replies; "look again" farms dwell; no CTA caps reach | AI UGC itself, creator services |
| Accidental discovery | makes the viewer feel late; converts curiosity to a search | tools found mid-task ("8 years at Lidl and NOW I find this") |
| Trend-template cloning at volume | none of the ads is special, the volume is | anything that can run 100+ variations |

Output of this stage: the format, the hook line, and a beat plan. The post that flexes the product does numbers; the post that pitches it does not.

---

## STAGE 2 - Cast the creator (the reference image, five layers)

The reference image is the whole project. The video model inherits that face; it does not fix it. A slightly plastic ref gives a plastic video no matter which model runs it.

**Layer 1 - Strip AI-coded language.** Delete: off-duty model, ethereal, stunning, flawless, soft luxury, aesthetic, curated, glowy / dewy / porcelain skin, almond-shaped eyes, sharp cheekbones, secretive smile. Also delete "candid", "natural beauty" and "realistic" - the model already thinks its plastic default IS realistic, so asking for it gets you more of it.

**Layer 2 - Name six to eight flaws by location.** "Natural imperfections" renders nothing. Write:
```
visible pores on the nose and forehead
faint redness around the nostrils
a healing blemish near the left jawline
a dry patch at the corner of the mouth
undereye darkness
freckles scattered asymmetrically
one eyebrow slightly higher than the other
flyaways at the crown, one strand stuck to the cheek
```

**Layer 3 - Lived-in room.** Unmade bed, charging cable trailing, half-drunk glass, hoodie on a chair, one side of the face brighter than the other. Not styled. That is the point.

**Layer 4 - Phone-camera language.** Use: "iPhone front-facing camera, raw unedited HEIC-style photo, natural lens distortion, slight chromatic aberration around high-contrast edges, mild grain in shadow areas". Never: Hasselblad, 50mm, softbox. Pro-camera words produce editorial polish, which reads as AI in a candid context.

**Layer 5 - The load-bearing negative.** End every reference prompt with it, never omit "no AI-aesthetic styling":
```
no flash, no ring light, no studio lighting, no color grading, no skin smoothing,
no beauty filter, no airbrushing, no AI-aesthetic styling, no posed model energy,
no curated background, no commercial polish, no cinematic look. The photo should
look like an accidentally-taken phone selfie, not a polished content-creator selfie.
```

**Grey-backdrop rule.** A studio ref sheet strips layers 3 and 4, so layer 2 carries everything. Add a genre instruction, not more adjectives: "walked in off the street to be photographed for a casting file, plainly lit and unflattered". Genre beats negatives at pulling a studio setup off headshot polish.

**Expression sheet.** A ref built from neutral closed-mouth faces gives the video model nothing to interpolate toward when the creator talks. Make six frames of the same face: neutral, mid-sentence, a real laugh (eyes creased, nose scrunched), listening, surprised, looking away. If the laugh does not crease the eyes, the ref is lying and the video will inherit it.

Full fill-in template in Appendix A.

---

## STAGE 3 - Lock everything that drifts

**Character lock** (kills face drift between cuts):
```
CHARACTER: @creator_ref throughout all scenes - [hair], [skin + the named flaws],
[eyes], [build], [outfit], [energy]. Used as character reference only - do not
copy the reference framing or pose. Same exact look in every cut.
```
Restate the named flaws inside the lock; video models smooth them out otherwise. Feed 2k+ references; low-res refs give the model room to "improve" the face.

**Voice lock.** Describe the voice physically, not by personality, and name the character by what they look like, never by name - the model does not know who Mason is, it knows the man in the black hoodie:
```
VOICE FOR [what they look like]: spoken in a [specific regional accent], voice
modeled after [real person] doing [specific mode], [delivery] delivery,
[attitude] energy.
```
"Modeled after [real person] doing [specific thing]" carries more than any adjective. Then defend it in the negatives with every accent it could slide into: `no american accent, no australian accent, no canadian accent, no irish accent, no scottish accent, no neutral accent, no voice drift`. Once it works, paste it verbatim on every gen. Rewording it even slightly gives you a slightly different person.

**Product lock.** If the product has ANY visible text, render a separate clean product reference first and feed it as a locked element. Video models cannot invent readable type. Pair with: `no warped labels, no distorted packaging, no fake branding`.

**Start-frame rule (img2vid).** Every character who appears or speaks anywhere in the clip must be visible in the start frame. Characters who "enter" mid-clip get invented as random figures.

---

## STAGE 4 - Write the video prompt (Seedance 2.5)

**The 11-block structure.** Order matters; models weight early blocks:
1. Opening style paragraph (format, duration, aesthetic anchor)
2. CHARACTER (@ref + identity recap + "character reference only")
3. ENVIRONMENT
4. VOICE
5. TIMELINE (the main body)
6. LIP SYNC
7. PHYSICS
8. CAMERA
9. LIGHTING
10. STYLE + negatives
11. SOUND

**Seedance 2.5 syntax** (from the official spec): music in `( )`, sound effects in `< >`, dialogue in `{ }`, subtitles in `【 】`. Name the dialogue language before the line. Bind every reference individually - "@Image 1 is the creator, use only appearance, hairstyle and clothing, do not use the background" - never "images 1 to 4 define four characters respectively". Duration and ratio are set on the page, not in the prompt.

**The 8-beat 15 second timeline** (reliable only with a locked character):
```
[00:00-00:02 | Hook]           on-camera, three anchors: "[hook line]"
[00:02-00:04 | Product reveal] macro flat-lay. Voiceover: "[intro line]"
[00:04-00:06 | Setup]          close-up of first product action. On-camera: "[setup line]"
[00:06-00:08 | Demo / hero]    macro of the core function + specific physics. Voiceover: "[demo line]"
[00:08-00:10 | Proof]          result shot, face enters frame. On-camera: "[reaction line]"
[00:10-00:12 | Second use]     second angle. Voiceover: "[versatility line]"
[00:12-00:14 | Beauty cuts]    3-4 rapid close-ups. On-camera: "[payoff line]"
[00:14-00:15 | Soft CTA]       leaning casually, product visible. On-camera: "[soft CTA]"
```
Alternate on-camera and voiceover beats. The hero beat at 6-8 seconds is the one that sells.

**On-camera vs voiceover.** Ambiguous speaking beats default to voiceover. To force on-camera dialogue every speaking beat needs all three anchors: (1) "holds the phone at chest height in selfie position", (2) "looks directly into the lens with steady eye contact and speaks clearly to camera with visible natural mouth movement", (3) "face stays in frame the entire time, mouth shapes clearly form each word, lip-synced precisely". Action verbs come BEFORE the speaking moment, never during it.

**The negative powerhouse** (most of the realism lives here):
```
no CGI sheen, no plastic skin, no airbrushing, no beauty filter, no warped hands,
no extra fingers, no stiff movement, no robotic face, no bad lip sync, no jitter,
no flicker, no glossy commercial lighting, no studio lighting, no commercial color
grading, no slow motion, no posed model energy, no on-screen text, no captions, no logos
```
Every failed generation reveals a new negative to add. Keep the list growing.

**Physics block** (always skipped, always matters). Most "AI-looking" video is broken physics. Liquids: "no clipping, no floating drops, proper surface tension". Impact: "debris falls with believable mass, uneven, never floating". Lifestyle: "hair with subtle flyaways, fabric drapes realistically". Product demos: "weighted physics, water follows realistic ballistic arcs".

Full fill-in template in Appendix B.

---

## STAGE 5 - Using the references

With a reference attached, do NOT re-describe identity in the prompt. It fights the reference and causes drift. The prompt carries only: "the [person] from ref 1" + the new pose or framing + the photography style. The ref carries identity; the prompt carries the scene.

Four separate generations give you four different people. A turnaround and an expression sheet of "the same" character are two strangers unless the second is run image-to-image from the first.

---

## STAGE 6 - Check before you spend a generation

1. Is the format chosen from the product's core loop, not its category?
2. Does the ref prompt name six to eight flaws by location, with zero AI-coded words?
3. Does it end with the load-bearing negative, including "no AI-aesthetic styling"?
4. Zoom into the ref's face. Does it hold at macro - pores, lash irregularity, a real catchlight?
5. Are the named flaws restated inside the CHARACTER lock?
6. Is the voice block pasted verbatim from the last gen that worked?
7. Is every character named by appearance, never by name?
8. If the product has text, is there a separate product reference?
9. Is everyone who speaks visible in the start frame?
10. Does every on-camera beat carry all three anchors?
11. Is there a physics block matched to the content type?
12. Are the audio brackets right - ( ) music, < > SFX, { } dialogue?
13. Is every reference bound individually with an exclusion?

---

## STAGE 7 - Versions (one reference, fifty ads)

The system is a matrix, not a one-off. Once the bones sheet and the locks exist, versions are cheap because only one variable changes at a time.

**Three swap axes**
- **Creator swap.** Cast a new creator (Stage 2, Appendix A), generate their frame inside the reference's format, then run their turnaround and expression sheet image-to-image from that frame. Everything else stays: product ref, beat map, camera, hook shape. Five creators are five audiences for the same script.
- **Product swap.** Keep the creator and the format, change the PRODUCT LOCK and the product ref. Re-write the hook for the new product's pain; the beat map stays. One product ref serves every version of that product so the label never drifts.
- **Angle swap.** Same creator, same product, different bones: talking head, mirror selfie, over-the-shoulder on the phone, macro-led with voiceover, POV hands only. Each angle is a different Stage 1 format or a different camera line, not a different script.

**The 50-version matrix.** 5 creators x 5 hooks x 2 angles = 50. Or 2 creators x 5 products x 5 hooks. Write the matrix as a table before generating anything:

| # | creator | product | angle / format | hook line | start frame | status |
|---|---|---|---|---|---|---|

**Generation order, always:** product refs, then creator frames, then creator ref sheets (image-to-image from the frame), then start frames, then videos. Refs are shared: one product ref per product, one creator sheet per creator. Only start frames and videos are per version.

**Version rules**
- Locks are copied, not re-written. Restate the named flaws in every version's CHARACTER lock.
- The voice block is pasted verbatim inside one creator's versions and re-written only when the creator changes.
- A hook change is a one-line change. If a version needs more than the hook line and the start frame to change, it is a new angle, not a new hook.
- Run the Stage 6 checks per version, not per batch. Most batch failures are one version's start frame missing a speaker.
- Name files by the matrix: `c02-p01-a1-h3` reads as creator 2, product 1, angle 1, hook 3.

Output of this stage: a table of N versions, each with a start-frame prompt and a full Seedance 2.5 prompt, all sharing the refs above.

---

## Appendix A - Character reference template

```
Ultra-realistic vertical iPhone selfie photo of a [age]-year-old [gender], taken
at a slightly awkward casual angle as if they just opened the camera app.

HAIR: [length, color, texture, style], [specific flaw - flyaways, frizz, strand
stuck to cheek, oiliness at roots].

SKIN: [tone with undertone] with visible pores especially on [area], faint
redness [location], [specific blemish near a landmark], scattered [freckles or
moles in named locations], undereye darkness, [a dry patch, located].

EYEBROWS: [shape], slightly uneven, [quirk].
EYES: [color] with moisture catchlights, [lash flaw], subtle eye bags.
LIPS: bare and slightly chapped, [dry patch], lightly parted, asymmetrical.
OUTFIT: [lived-in clothing] with [wrinkles, a small stain, a fit imperfection].

Shot at chest height, phone held in the [right/left] hand visible at the bottom
edge of frame, slight motion blur on hair, mild front-camera lens distortion.

ENVIRONMENT: [unmade bed, charging cable, half-drunk drink], [light source and
which side of the face is brighter], the room is not styled.

Shot on iPhone front-facing camera, vertical 9:16, raw unedited HEIC-style
photo, natural lens distortion, slight chromatic aberration around high-contrast
edges, mild grain in shadow areas, soft natural daylight only, no flash, no ring
light, no studio lighting, no color grading, no skin smoothing, no beauty filter,
no airbrushing, no AI-aesthetic styling, no posed model energy, no curated
background, no commercial polish, no cinematic look. The photo should look like
an accidentally-taken phone selfie, not a polished content-creator selfie.
```

## Appendix B - Video ad template, 8-beat 15s

```
FORMAT: 9:16 | FPS: 30 | DURATION: ~15s

GLOBAL LOCKS
CHARACTER LOCK: [archetype], [age range], [build], [skin/hair + the named flaws],
  [energy], consistent identity matching @creator_ref, character reference only
OUTFIT LOCK: [every garment, color, fit, fabric, plus wrinkles, smudges, scuffs]
ENVIRONMENT LOCK: [setting, named props, light direction, time of day]
PRODUCT LOCK: [every visible element preserved from @product_ref]
STYLE: casual realistic UGC vlog, hyper-realistic iPhone aesthetic, candid
LIGHTING: [natural source, color temperature, what it highlights]
VOICE FOR [what they look like]: [the locked voice block, verbatim]
AUDIO: [ambient + product sounds. No music - added in post]
TEXT: none
CAMERA: handheld phone selfie throughout, slight micro-shake, quick vlog cuts

SHOT SEQUENCE
[the 8-beat timeline, every on-camera beat carrying all three anchors]

LIP SYNC: full natural mouth articulation when the face is in frame, voice
  continuity seamless across cuts, mouth closed when not speaking
PHYSICS: [domain-specific block]
NEGATIVE: [the full negative powerhouse] + [every accent the voice could drift
  to] + no voice drift + no warped labels, no distorted packaging, no fake branding
```

---

Assembled by @twoclipping. The skill writes the prompts. It does not generate the video.
