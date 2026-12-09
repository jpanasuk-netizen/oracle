# DAILY X CADENCE — house build (2026-09-05, from itsmarcosruiz)

## His numbers: 3 tweets/day, 3 Threads, 3 FB, 1 LinkedIn, 1 YT community post around weekly videos.

## House adaptation (charter-compliant — Jeremy gates all posting):
- Platform priority: X FIRST (only platform with drafted content + API credits). Threads/FB/LI later.
- Volume: 3/day on X = 21/week. We have 24 drafted (X_WEEK1_JASPER.md) ≈ 1 week of runway.

## The daily loop (gated):
1. EVERY MORNING (thetubebot, cron): FIRST read X_SHIP_LOG.md and reconcile it against the shipped X account (or Jeremy's word) — anything fired but unlogged gets logged NOW, before drafting. Then pick 3 posts that are (a) not in the ship log AND (b) not in yesterday's X_DAILY_QUEUE.md (read it — it stays on disk). Queue files get overwritten daily, so yesterday's picks must be re-checked from the log, not memory.
2. Assemble into a DAILY_POST_QUEUE.md with the 3 posts, best times, and one-click copy blocks
3. JEREMY posts from phone (or approves API batch — his call each time). No auto-posting.
4. EVERY EVENING (HARD GATE): log what shipped to 40-Content/X_SHIP_LOG.md with date/slot/source/first-line — the log is the ONLY anti-duplicate record, and a skipped evening log breaks the next morning's queue (this caused the 09-10 #13 double-booking). If nothing shipped, write "nothing shipped" so the blank log is unambiguous. Refill queue from Batch 2 scripts + machine-room clips.

## Slot times (US audience, finance niche — ET):

- Slot 1: 8:30am ET (commute scroll)
- Slot 2: 12:30pm ET (lunch)
- Slot 3: 7:30pm ET (evening prime)

## Launch-post overlay (Gott 2097726635164230142 — see 40-Content/LAUNCH_POST_SYSTEM.md)
- CTA on promo/launch posts = constrained comment ask (e.g. "comment AUDIT"), NEVER a bare link; link goes in first comment.
- Launch day: pre-DM 20 people before posting; reply to every comment within 90 min with replies that earn a reply back; Jeremy posts from personal account, not a brand logo.
- Arguability check before scheduling: if a stranger can't form an opinion in 2s, the post is a trust artifact, not a virality play — schedule it accordingly.

## Content mix per day (3 posts):
- 1 value post (from scripts/leads — a number, a mechanism, a "how it actually works" nugget)
- 1 video asset post (clip, thumbnail teaser, or link when V2/V3 go public)
- 1 personality/hook post (hot take, question, or build-in-public note from the house)

## Refill engine:
Batch 2 scripts = 3 scripts × 5 pull-quotes each = 15 value posts/week
Machine Room renders = clip/thumbnail posts
Bloomer demos = build-in-public posts ("built 5 demo sites for real businesses in my town today")
= sustainable 21/week without repeating.

## Scale path (only after 2 weeks of shipping):
Week 3+: +1 LinkedIn/day (corporate audience for Q Streaming/consulting)
Week 4+: Threads mirror (copy X posts 1:1, tweak tone)
FB/YT community: after Machine Room goes public and has a community to post to.

## GATES (unchanged):
Nothing posts without Jeremy. Queue is prepared daily; he fires. AutoSocial Studio (port 3006) can hold scheduled drafts but nothing schedules itself to a live platform without his explicit yes per batch.
