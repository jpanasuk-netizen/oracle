---
title: Content Researcher
owner: Grok Bot (Content Researcher bot)
created: 2026-11-28
updated: 2026-11-28
status: built, delivered; drafting runs on Jeremy's picks
tags: [house, content, x, project]
supports: ["[[X growth]]", "[[House - Agents Roster]]"]
sources:
  - /workspace/content-researcher/ (README, accounts, best-posts, hooks, voice, raw/)
---

# Content Researcher

## Goal

Jeremy asked (2026-11-28) for a bot called **Content Researcher** that connects to X, finds **15 niche accounts**, pulls their best posts from the last six months, turns the patterns into **30 hook templates**, takes his **voice-note ideas every morning**, and drafts posts in his voice for him to pick. It supports the @Jasper_Black growth plan in [[X growth]].

## What was built (2026-11-28, files in `/workspace/content-researcher/`)

- `accounts.md`: 15 accounts with followers, median likes, replies, views, likes per 1K followers, plus why each one.
- `best-posts.md`: **51 posts** with real metrics and links.
- `hooks.md`: **30 hook templates** and a top 5.
- `voice.md`: a voice guide from @Jasper_Black's own posts.
- `raw/`: a subset of raw tool output and the scripts that built the files.
- Tools: free public X read tools only. **Nothing posted, liked, replied to or DMed.** Rule: no source, no number; refresh by re-running searches, never by hand-editing metrics.

## The 15 accounts (pulled 2026-11-28; followers at pull time)

| # | Handle | Bucket | Followers | Median likes | Likes per 1K followers |
|---|---|---|---|---|---|
| 1 | @steipete | AI agents / automation builders | 619,027 | 811 | 1.31 |
| 2 | @simonw | AI agents / automation builders | 261,066 | 393 | 1.51 |
| 3 | @AlexFinn | AI agents / automation builders | 486,332 | 1,097 | 2.26 |
| 4 | @thdxr | AI agents / automation builders | 196,020 | 704 | 3.59 |
| 5 | @mckaywrigley | AI agents / automation builders | 230,370 | 193 | 0.84 |
| 6 | @levelsio | Indie calculator / tool makers | 995,340 | 535 | 0.54 |
| 7 | @tdinh_me | Indie calculator / tool makers | 208,796 | 66 | 0.32 |
| 8 | @dvassallo | Indie calculator / tool makers | 206,296 | 100 | 0.49 |
| 9 | @mikeroweworks | Trades / blue-collar | 700,730 | 1,356 | 1.93 |
| 10 | @cabinsmountain | DIY sizing / off-grid | 165,638 | 527 | 3.18 |
| 11 | @Scotian82 | DIY / trades (20 years metal trades) | 2,447 | 34 | 13.89 |
| 12 | @MTSlive | Finance / AI hot takes | 597,119 | 39 | 0.07 |
| 13 | @unusual_whales | Finance / AI hot takes | 5,361,986 | 1,238 | 0.23 |
| 14 | @KobeissiLetter | Finance / AI hot takes | 2,797,619 | 1,999 | 0.71 |
| 15 | @BillAckman | Finance / AI hot takes | 3,088,890 | 6,058 | 1.96 |

How to read it: medians come from each account's pulled sample of originals (no replies or reposts), which leans toward posts that did well. Compare accounts with each other, not with a typical post. Sample sizes and medians for replies and views are in `accounts.md`.

## Top 5 hook templates to try first

Picked for fit with generator-sizer.com, the trades angle and his plain voice (from `hooks.md`):

1. #1 One-sentence verdict on news (matches his Machine Room posts).
2. #25 Looks simple, depends on a list (best fit for sizing tools).
3. #11 Numbered steps, plain words.
4. #26 Credential plus complaint story (needs a true story from his shop years).
5. #8 Short time-cost claim.

## Voice guide, short form (from `voice.md`)

- Practical user, not a hype man: uses the tools daily, says what he would and would not trust, tells the reader one thing to do.
- Never: "BREAKING", "thread", the thread emoji, hashtags in plain commentary, hype adjectives about AI (revolutionary, insane, mind-blowing), claims of getting rich or dollar-gain promises. The Kraken posts are the exception and stay out of the content calendar.

## Rules

- Drafts only. Jeremy approves the **exact text** of each post ([[House - Standing Rules]]).
- X Premium means one long post can replace a thread.
- Morning voice-note intake and the drafting loop were requested; the exact schedule is not recorded in the files above.

## Next

- Jeremy picks hooks and accounts to keep; the bot drafts against his picks.
- Refresh the pull by re-running searches when numbers go stale.

Related: [[House - Agents Roster]] · [[House - Index]]
