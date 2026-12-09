---
title: Ingest - Justin Brooke and kunalvg
owner: Leo-Bot
created: 2026-11-28
updated: 2026-11-28
status: delivered; Museum cards staged locally, not pushed
tags: [house, ingest, museum, learn]
supports: ["[[Nine-site SEO and AI search]]", "[[X growth]]"]
sources:
  - /workspace/ingest/justin-brooke-2126486407837335740/SOURCE.md
  - /workspace/ingest/kunalvg-2126190231196234154/SOURCE.md
  - /workspace/w27/house-hub-museum (git log)
---

# Ingest - Justin Brooke and kunalvg

Rule: every link Jeremy sends gets a Museum of Stolen Fire card (what was stolen, where it was applied). Pushing a card live needs his go ([[House - Standing Rules]]). Both ingests are reading and extraction only: nothing posted, sent, installed or published.

## 1. Justin Brooke video

- Request (night of 2026-11-27 to 2026-11-28): "ingest this https://x.com/IMJustinBrooke/status/2126486407837335740/video/1" and "tell me how to apply it to us." Delivered.
- Post: https://x.com/IMJustinBrooke/status/2126486407837335740, posted 2026-11-27 7:20 PM CT. Author Justin Brooke, @IMJustinBrooke.
- Video: 26:30, 1280x720. The house Cobalt downloader was not running on the box, so the official variant URL from the free X tools was used.
- Work done: 18 keyframes (one every 90 seconds), transcript by faster-whisper `small` on the box CPU (**$0 Treg**), two trap sections recovered with a no-VAD pass.
- Public metrics at fetch (not house numbers): 49 likes, 71 bookmarks, 3 reposts, 5 replies, 1,594 impressions, 630 video views. The 5 replies were thanks only.
- His agenda: the close asks viewers to scan a code and join an email list ("Build Notes with Justin Brooke", twice weekly); his profile sells "Division 6" (six Hermes marketing agents), and its checkout was a placeholder with no payment collected when fetched. **Dollar claims in the video are his, unverified, and not house proof.**
- Take-away used by the house: **systems over goals; the owned email list is distribution.** This became plan item **L88**, the generator-sizer opt-in plus a 3-email follow-up.
- Museum card: **L88** (commit `8454399`) staged on branch `museum-l88-justin-brooke`.
- Files: `/workspace/ingest/justin-brooke-2126486407837335740/` (mp4, audio.wav, transcript.txt / .srt, frames).

## 2. kunalvg carousel: "11 marketing frameworks"

- Request: "https://x.com/kunalvg/status/2126190231196234154 how can we use this." Delivered.
- Post by Kunal Gandhi (@kunalvg), 2026-11-26 11:43 PM CT. Titled "The 11 marketing frameworks I'd teach every founder before they hire a marketer," but **only 10 images** were attached; no 11th slide was found.
- Metrics at fetch (~11:02 PM CT 27 Nov, not house numbers): 398 likes, 634 bookmarks, 31 reposts, 9 replies, 4 quotes, 17,372 impressions.
- The 10 slides: Positioning (April Dunford), StoryBrand (Donald Miller), Before-After-Bridge, Circles of Marketing (Seth Godin), Golden Circle (Simon Sinek), GACC brief (Emily Kramer / MKT1), Growth Loops (Reforge), North Star Metric, Ansoff Matrix, How Brands Grow (Byron Sharp).
- Kunal's own zero-budget start, given in a reply: **Circles of Marketing and GACC.**
- Triage: Learn, long-game process, with a this-week cash plug (the opt-in). Do not hire a marketer, do not spend on ads, do not subscribe to a paid email tool until Jeremy says yes, do not mass-post the frameworks from @Jasper_Black (spam-flag caution), CONNECT stays drafts-only, never touch Comfort Hemp.
- **Apply to us, ranked:**
  1. GACC + Circles on the generator-sizer opt-in: four GACC lines and one Before-After-Bridge opt-in sentence (time only).
  2. Dunford + StoryBrand one-pager for SIZE IT RIGHT! and generator-sizer (fill the five positioning boxes).
  3. North Star + stay in Ansoff's top-left: name one metric (owned emails from completed sizings once the opt-in exists; until then, completed sizings), no invented targets.
  4. How Brands Grow via free availability: audit generator-sizer for a consistent SIZE IT RIGHT! name, book link and opt-in spot. No ads.
- Recommended option A: draft, do not publish, the GACC brief and the opt-in line that feeds the L88 3-email follow-up.
- Museum card: **L89** (commit `806dc94`) staged on branch `museum-l89-kunalvg`, **not pushed**.
- Files: `/workspace/ingest/kunalvg-2126190231196234154/` (SOURCE.md plus slide-01 to slide-10).

## Museum card state (as of 2026-11-28, box git)

- Pushed live earlier with Jeremy's go: L75, L76-L85, L86, and L87 (Cloudflare Search for Agents, see [[Search for Agents Rollout]]).
- **L88 and L89 are local commits only; not pushed.** Pushing needs Jeremy's go.

Related: [[House - Timeline]] · [[House - Standing Rules]]
