# CONTENT RESEARCH LOOP — Operating Doc

Adapted from @EXM7777's automated content pipeline to our $0 Hermes stack. Nothing publishes itself — human gate on every post. House rule: no invented numbers, receipts required.

## The 8 Steps → Our Tools

| # | Step | EXM's tool | OUR tool | Status |
|---|------|-----------|----------|--------|
| 1 | DISCOVERY — what's working now on X/YT/TikTok | Last30Days skill | `x_search` (X posts/threads), `web_search`, `web_extract` | ✅ runs today |
| 2 | EXPANSION — scrape winning profiles into structured evidence | paid scraper | `x_search` + `web_extract` on profile/post URLs; dump raw text to `evidence/` | ✅ runs today (text-first; no paid scrapers, skip Viktor entirely) |
| 3 | TRANSCRIPTS — captions first, Whisper last | yt-dlp layer | `omniget-cli` (WSL `~/.local/bin`) → subtitles/captions; **Whisper fallback NOT installed** (see below) | ⚠️ captions-only until Whisper installed |
| 4 | VIDEO ANALYSIS — hook/pacing/proof/CTA w/ timestamps | Gemini vision | Qwen at `localhost:1234` — **probe first each run** (`GET /v1/models`); if no vision model loaded, mark video-analysis BEST-EFFORT via transcript + metadata (title, views, description, comment pulls) | ⚠️ best-effort |
| 5 | BUSINESS CONTEXT — KB read every run | n/a | `HermesVault/40-Content/CONTENT_CONTEXT.md` — offer, audience, voice, approved/rejected/corrections | ✅ runs today |
| 6 | WEEKLY BATCH — cluster evidence → patterns → match to offer → draft WITH RECEIPTS | n/a | weekly runbook `workspace/content-loop/weekly-research.sh` (WSL) + Hermes drafting session | ✅ runs today |
| 7 | HUMAN APPROVAL | n/a | nothing publishes itself; drafts land in queue, Jeremy gates | ✅ standing rule |
| 8 | LOOP — corrections become rules | n/a | correction-rule format below, appended to CONTENT_CONTEXT.md | ✅ runs today |

## Receipts Rule (binding)

Every draft claim must carry a receipt: source post URL, transcript line, or timestamp. **A draft without a receipt = invented = reject.** Numbers (views, revenue, stats) must be quoted verbatim from a linked source or omitted. Store receipts in `evidence/receipts.md` alongside every batch.

## Correction-Rule Format (append to CONTENT_CONTEXT.md → Corrections)

```
- [YYYY-MM-DD] RULE: <one imperative sentence>. WHY: <what was wrong, with receipt link>. SOURCE: <post/draft it came from>.
```

Rules are permanent. Never delete; supersede with a newer rule referencing the old one.

## Whisper / vision availability (checked 2026-09-11)

- `faster-whisper`, `whisper`, `whisper.cpp`: **NOT installed** in WSL. Do not install without noting it here first.
- LM Studio `localhost:1234`: **unreachable from WSL** (no response on localhost or host-gateway IP) — LM Studio may not be running or not listening on the WSL interface. Probe again each run; if up and a vision model is loaded, enable step 4 vision.
- `omniget-cli`: ✅ installed at `~/.local/bin/omniget-cli`.

## Cron schedule (proposed)

- Weekly research batch: **Mon 6:00am** (before Leo's 9am marketing intel scan so evidence is fresh)
- Corrections/context review: after each human approval session, same day
