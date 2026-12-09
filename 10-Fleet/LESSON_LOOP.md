# LESSON_LOOP.md — 2-Loop Self-Improvement Protocol (Fleet)

> Based on gippp69's Grok-engineer pattern: run 2 loops concurrently.
> Loop 1 does the task. Loop 2 reviews the result, extracts the lesson, and
> stores it as a small reusable memory file. Not an ever-growing mega-prompt —
> one file per lesson, max 10 lines. One correction should help 10 future tasks.

## Status: GAP — this loop was installed but not running
- ECC `continuous-learning` / `continuous-learning-v2` cover the pattern in theory
  (hook observation → instinct extraction → small YAML files), but they are
  Claude Code hook machinery and were NOT firing on Hermes fleet tasks.
- `60-Trading/COACH.md` grades trading decisions (same shape, trading-scoped).
- Hermes native memory is global, not per-domain — too coarse for fleet lessons.
- Honest audit: ~25 links processed this week → 0 lesson files written. Loop was not running.

## The Protocol (runs after every task batch)

### Loop 2 review pass — after each batch, or at minimum daily
For the batch just completed, extract up to 3 lessons. A lesson qualifies only if:
1. **What failed** — a real error, wasted call, or wrong path taken.
2. **What changed** — the correction made mid-task or on retry.
3. **The fix that worked** — the concrete command/path/rule to reuse.

Skip: one-off typos, external flakiness with no fix, anything already in a skill.

### Storage — `10-Fleet/lessons/`
- One file per lesson. Name: `YYYY-MM-DD-short-slug.md`.
- Max 10 lines each. Format: trigger → action → why.
- Append the filename to the Index below. GRAID principle: never delete, only
  add or supersede (mark old lesson `SUPERSEDED BY: <file>`).

### Wiring — bot-improver daily cron (7:30am, leo profile)
The daily bot-improver run reviews ONE bot + the previous day's task batches.
Add to its checklist:
- [ ] Scan yesterday's task transcripts/batch summaries for Loop 2 candidates.
- [ ] Write qualifying lessons to `10-Fleet/lessons/` and update the Index.
- [ ] Before starting new tasks, read the lesson Index — apply, don't relearn.

### Rejection Note → Permanent Rule (new rule type)
When Jeremy rejects a deliverable (moves it to `00-Inbox/rejected/` with a note), the
rejection note becomes a permanent rule file in `10-Fleet/lessons/` — same format as any
lesson (one file, `YYYY-MM-DD-short-slug.md`, max 10 lines, trigger → action → why) and
appended to the Index. **Rejections are lessons with authority:** they are Jeremy's direct
correction, so they outrank inferred lessons and must change the sourcing/production rules
immediately (e.g. "rejected: enterprise, too big" → add an enterprise-exclusion rule).

### Reading rule (Loop 1 side)
Before any task batch, skim `10-Fleet/lessons/` filenames for relevance.
Lessons exist to change behavior; a lesson read after repeating the mistake is dead weight.

---

## Lesson Index
- 2026-09-09-x-fetch-via-fxtwitter.md
- 2026-09-09-python-use-py-314.md
- 2026-09-09-render-volumedetect.md
- 2026-09-09-ffmpeg-ass-path-colons.md
- 2026-09-09-wsl-home-expansion-leak.md
- 2026-09-09-docker-compose-project-name.md
- 2026-09-09-no-sed-in-containers.md
- 2026-09-09-youtube-auth-probe-first.md
- 2026-09-09-ffmpeg-relative-sub-path.md
- 2026-09-09-wsl-no-home-expansion.md
- 2026-09-09-no-sed-crlf-in-containers.md
- 2026-09-09-youtube-token-fallback.md
- 2026-09-28-x-unconfirmed-is-not-nothing-shipped.md
