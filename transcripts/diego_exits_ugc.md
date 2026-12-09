# the only proper way to do AI UGC in 2026

- Source: https://x.com/Diego_exits/status/2096361130511810736 — "the only proper way to do AI UGC in 2026"
- Speaker: Diego (@Diego_exits)
- Local video: `C:\Users\jpana\AppData\Local\Temp\diego_ugc.mp4`
- Local audio: `C:\Users\jpana\AppData\Local\Temp\diego_ugc.wav` (3:10 / 190.38s)
- ASR: faster-whisper `small`, device=`cpu`, compute_type=`int8`, language=`en` (prob=1.000), vad_filter=true, beam_size=5
- Transcribed: 2026-09-05
- Evidence rule: transcript body is ASR-only. No wording was invented or "cleaned." Spoken demo lines from generated clips are kept as heard.

## Transcript

[0.0s] What's up and today I'm going to explain to you how you can create ultra realistic UGC clips just
[5.2s] like these with literally zero effort. So let's jump right into it. So the very first thing you
[10.4s] will actually need is a reference image. So in this case I'm just going to hop on Pinterest
[14.8s] and I just searched for the setting I wanted to actually use. So it was like woman in cars.
[19.7s] So I'm just going to copy this image and bring it over to PolarisUGC.com. It's very
[24.0s] important if you actually use this for an ad or organic video that you go ahead and in the
[29.0s] generator tab go to prompt generator. Now you have to paste your image here and the reason for this is
[35.8s] you cannot just take a random person of the internet and use them as your UGC avatar.
[40.1s] You actually need to recreate an original person with only the prompt. So what we are going to do
[44.6s] here is we're going to pick the Omni model. We are going to press on this plus and we have
[48.5s] like a reference image here. So I'm just going to paste this in. You can see now it actually
[52.4s] has the avatar. So as you can see I just attached this person as a reference image here. In your
[57.4s] case please just use the AI avatar especially if it's for like a commercial purpose but just get it
[63.6s] as realistic as somehow possible because the start frame either makes or breaks your UGC clips.
[68.9s] So as you can see I just put in this very simple prompt basically explaining how the camera movement
[74.4s] should be and then also the voice line and how the character should behave and now we're just
[79.0s] going to hit generate and it will generate the whole entire thing for us. And while this is
[82.7s] generating I'm basically going to do another start frame for the next scene. So we're going
[86.7s] to pick nano banana pro in the 2k version. So as you guys can see I now attached the reference image
[92.9s] of the character and then also of a product I wanted to hold and I'm just going to generate
[98.0s] four variations of this and this is basically going to be the next start frame for the next
[103.1s] clip. So as you guys can see the clip now landed we're just going to look at it really quickly.
[107.6s] I couldn't believe that this would actually work. And okay in my opinion it's really really really
[112.7s] good so we're just going to wait until the start frames land and then we're going to have
[116.3s] a very short clip which is basically just an example but you can really make this as long as
[120.3s] you want. Use this for anything you can use it for organic videos, paid ads, you can use it for like
[125.8s] VSLs or anything you really can think of. So as you guys can see now the actual start frame landed
[132.2s] of how I wanted this to look like. So I actually really like this so I'm just going to download
[136.6s] this image and then we're going to use this as the next reference image. Okay so as you guys
[140.8s] can see now I basically have this other prompt where I just once again gave her the voice line
[146.1s] explained a bit of the movement and also the camera movement etc and yeah I just made a talk
[151.8s] about the product made to show off the product so we're going to see how it looks when it lands
[156.4s] and then we're going to iterate it or just leave it be. Okay guys so as you guys can see now the
[161.0s] clip landed we're just going to look at it together and then figure out if it's usable or not. So
[165.0s] let's see. Goalie might actually be the best thing ever. Okay so easy as that you literally get
[172.2s] perfect clips. This whole thing took me about like 10 minutes to make now. So yeah we're pretty much done
[178.0s] with this. If you guys have any more questions you can leave it in the comments below. The tool I'm
[182.0s] using here actually makes this so much easier so I also linked it below and yeah that's pretty much
[187.9s] it and let me know what you want to see next.

## LEARN

Diego did not read a full prompt out loud. What he taught is a **start-frame chain** on PolarisUGC, not a 11-block prompt doctrine. Ingredients he named for the video prompt: camera movement, voice line, character behavior; scene 2 also "talk about the product" / "show off the product." Do not invent prompt text beyond that.

### Exact method (as spoken)

**Tools named**

| Step | Tool | What he used it for |
|---|---|---|
| Mood / setting still | Pinterest | Search the *setting*, not a celebrity. Demo query: "woman in cars." Copy that still. |
| App | PolarisUGC.com | Whole pipeline lives here. He says the tool is linked below. |
| Face legalization | Generator tab → **prompt generator** | Paste the Pinterest still. Recreate an **original** person from prompt only. Do not use a random internet person as the commercial UGC avatar. |
| Clip 1 video | **Omni** model | `+` attach the (AI) avatar as reference → write the simple prompt → Generate. |
| Next-scene still | **nano banana pro**, **2k** | Attach (1) character ref + (2) product-to-hold ref → generate **four variations** → pick the next start frame. |

**Steps, in order**

1. Pull a setting reference still (Pinterest: "woman in cars").
2. Drop it into PolarisUGC.com.
3. If this is an ad **or** organic video: Generator tab → prompt generator → paste the image. Recreate an original person with only the prompt. Commercial rule: use that **AI avatar**, not the scraped face. Make the still as realistic as possible — **"the start frame either makes or breaks your UGC clips."**
4. Pick Omni. Press `+`, paste the avatar as the reference image.
5. Prompt (clip 1, described not dictated): camera movement + voice line + how the character should behave. Hit generate.
6. While clip 1 renders, build the next start frame in Nano Banana Pro 2K: character ref + product-in-hand ref, four variations.
7. Review clip 1. Spoken demo line from the generated clip (ASR): "I couldn't believe that this would actually work."
8. When the new start frame lands, **download it** and use it as the **next reference image** (chain, do not re-cast).
9. Prompt (clip 2, described not dictated): voice line + movement + camera movement; talk about the product; show off the product. Generate. Iterate or leave it.
10. Review clip 2. Spoken demo line from the generated clip (ASR, proper noun unverified): "Goalie might actually be the best thing ever."
11. Stitch. He says length is arbitrary: organic, paid ads, VSLs. Demo runtime ~10 minutes for two clips.

**Hard rules he actually stated**

- Do not take a random person off the internet as the UGC avatar.
- Recreate an original person with only the prompt.
- Commercial / ad / organic: use the AI avatar.
- Start frame quality is the make-or-break.
- Next scene = downloaded start frame as the new reference (identity rides on the image, not a rewritten description).
- Product appears as a **second attached still**, not as invented on-model type.
- Prompt stays short: camera + line + behavior (+ product talk on later beats).
- Judge each clip: usable or iterate.

### How this plugs into The Machine Room

Machine Room today is **faceless by design**: PIL labeled diagrams + Pexels + edge-TTS narrator (`V1_VISUAL_PLAN.md`). V1–V3 do not need an on-camera host. Diego's method does **not** replace that stack. It is the on-camera UGC / ads / VSL lane.

**Character consistency (the piece Machine Room does not have yet)**

Diego's lock is the same lock already written in `40-Content/ugc-ad-framework.md`, just with a named tool:

- Prompt generator → original AI avatar = **character lock** (do not steal a real face; do not re-describe identity every gen).
- Download start frame → attach as next ref = **image-to-image chaining**, not parallel gens. Framework line: "ref carries identity, prompt carries the scene."
- Speaker visible in frame 1 = **start-frame rule**. He says that frame makes or breaks the clip.
- Product still attached separately = **product lock**. Matches the house rule from V1: never let image-gen invent readable proper nouns / packaging type. Keep labels on PIL; let UGC hold a photographed product.

If Machine Room ever wants a recurring "creator" (ads, shorts bumper, VSL talking head), freeze **one** Polaris AI avatar + start-frame pack and chain every new shot off the last still. Do not recast from Pinterest each video.

**UGC ads (parked until a paid campaign)**

`ugc-ad-framework.md` already says actual UGC production stays parked until Jeremy quotes a paid run. When that happens, Diego is the operational path:

| Framework stage | Diego's move |
|---|---|
| Cast creator (ref image) | Pinterest setting still → prompt generator → AI avatar |
| Start-frame rule | Realistic still first; Omni video second |
| Product lock | Second image on the Nano Banana Pro 2K still |
| Multi-shot consistency | Download still → next ref; four variations, pick one |
| 15s beat map (hook → product → demo → CTA) | Two Omni clips already sketch hook-line then product-talk; stitch to the 8-beat sheet, don't dump the sheet |
| Version matrix | Same avatar, swap voice line / hook; one variable per gen |

Do **not** run this against competitor ads. House IP rule: only our own concepts.

**What stays off this pipeline**

- Long-form Machine Room videos (Archegos, fail-rate math, $60 video math): keep PIL + edge-TTS. Omni UGC is phone-camera, not a diagram channel.
- Any spend on Polaris / Omni / Nano Banana Pro: quote-first, same as Seedance. Diego is co-founder of the tool he is linking; treat it as affiliate-stack, not a free house default.
- Using the raw Pinterest person as the talent: he forbids it for ads/organic.

**Practical insert, if/when greenlit**

1. Lock one Machine Room AI creator (prompt-generator avatar, not a real face).
2. Build a start-frame pack: talking-to-lens, product-in-hand, car / desk / kitchen — Nano Banana Pro 2K, four takes each.
3. Omni clips for paid/organic shorts and VSLs only; long-form stays faceless.
4. Voice line + camera + behavior as the only prompt fields; paste the same character ref every time.
5. Stitch hook clip + product clip to the existing 8-beat UGC sheet.

Until a paid campaign exists, this transcript is doctrine, not a render job.
