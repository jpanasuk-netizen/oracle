# Machina (EXM7777) — "How to automate content creation (Full Course)"

Source: https://x.com/EXM7777/status/2098414759234457878 (article 2098414752120913920, 2026-09-11)
Scam check: EDUCATIONAL with SPONSOR FLAG — core pipeline content is real and detailed; the "Viktor in Slack" fast-track is the sponsor's product (viktor.com, free credits). Use the architecture, skip the upsell. Author openly discloses sponsorship.

## Core thesis
A content agent is just a research pipeline with a writing step bolted on. The universal mistake: building the writing step first. Invert it — collect current evidence of what works, then draft from evidence. Agent ranks attention; human owns truth and approval.

## The pipeline (7 steps, in order)
1. **Discovery** — Last30Days skill (Codex): X, IG Reels, TikTok, YouTube (+Reddit/web), pulls posts, engagement, transcripts of what's winning NOW. Treat as best-effort; re-run failures.
2. **Profile expansion** — platform scrapers (Apify or any structured-data scraper): who the account is, what they posted, engagement per post, the media itself.
3. **Transcripts** — captions FIRST, generation last. Chain: manual captions → auto-captions → Whisper on yt-dlp audio. Residential IP decides success (benchmark: all transcripts from residential, most failed from datacenter).
4. **Video analysis** — Gemini: hook, pacing, cuts, proof moments, CTA with timestamps. Static mode = 1fps single pass; agentic mode (newer Flash) rewatches key parts, cheaper on long-form. Ceiling: 8h/day uploads free tier, public videos only.
5. **Business context KB** — offer (1 paragraph + price + promise), audience, voice (real posts marked good/bad), approved/rejected examples, permanent corrections. This is the difference between drafting for YOUR business vs the category.
6. **Weekly batch** — agent clusters research into patterns, matches patterns to offer, drafts with RECEIPTS (source posts, transcript lines). No receipt = invented line = kill signal. Nothing publishes without human approval.
7. **Compounding loop** — refresh research on schedule, compare vs library, save every correction as a rule. Each cycle starts closer to publishable.

## Limits (author's honest list)
- X coverage partial (ranked feed, not archive); IG private profiles unscrapable, logged-out metrics; TikTok comments incomplete; YT subtitle extraction has failure modes — test target channels first; Gemini 1fps misses fast motion, on-screen text unreliable (screenshots work better); scraper pagination/caps/pricing change without notice — re-verify quarterly.
- Standing rule: publishing stays behind human approval.

## Build sheet (one line)
Last30Days discovery → platform scrapers → captions-then-Whisper → Gemini timestamped analysis → agent clusters/drafts with receipts → human approval.

## OUR STACK MAPPING (house notes)
- We already OWN most of this: x_search/fxtwitter for X, yt-dlp stack for YouTube, transcriptapi + faster-whisper, residental Windows home IP (the benchmark's winning condition!), Gemini access, machine-room doctrine files as KB.
- Gaps: no Apify account (scrapers), Last30Days is Codex-specific (we're Hermes/Grok Build), no scheduled research-refresh loop.
- Direct application: Machine Room (trend-attach rule already installed), thetubebot weekly research runs, X daily cadence drafts with receipts.
- Fits doctrine: CONTENT_PSYCHOLOGY_DOCTRINE + SPEED MOAT. "Agent ranks attention, human owns truth" = house human-gate rule verbatim.

---

## MIMO REVIEW (2026-09-11)

**Overlap/conflict verdict vs CONTENT_PSYCHOLOGY_DOCTRINE + SPEED MOAT + TREND-ATTACH:** pipeline and doctrine agree on the spine — evidence-first drafting, human owns publish. Full write-up lives in CONTENT_PSYCHOLOGY_DOCTRINE.md §6. Key points:
- Steps 1/4/6 map directly to Layers 1/2/4 of the 4-layer checklist; the RECEIPTS RULE (now doctrine §5) formalizes step 6's receipt requirement house-wide.
- One real conflict resolved: pipeline batches research weekly, doctrine kills per-piece. Batch the research, never the layer gates. Speed Moat comes from research reuse, not skipped checks.
- TREND-ATTACH gains a radar: step 1 rolling discovery + step 7 weekly refresh keep angles inside the 2-3 day window.

**Runnable this week (owned tools — x_search, yt-dlp, whisper, Gemini, residential IP):**
1. Discovery via x_search (X only; partial coverage accepted).
2. yt-dlp → whisper transcripts on residential IP (the benchmark's winning condition); test target channels first.
3. Gemini timestamped video analysis (hooks, proof moments, CTA).
4. Agent drafts-with-receipts for Machine Room / thetubebot / X cadence → human gate.
5. Doctrine files double as the step-5 business-context KB; add good/bad draft markers.

**Needs new accounts/tools:** Apify or similar structured scrapers (step 2 profile expansion), multi-platform discovery beyond X (Last30Days/TikTok/IG), scheduled research-refresh loop (step 7).
