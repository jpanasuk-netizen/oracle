# Sep 20–22: X Automation Debug + Fixes

## Problem
Three cron jobs were failing for 6+ days:
- `e9c75f094f4c` (leo profile) — daily X queue assembly
- `7531296d4a56`, `501d009eea58`, `cc79ae603264` (thetubebot profile) — daily X slot posting (7:30a/11:30a/6:30p CT)

## Root Causes (3 layers)

### 1. Unpinned cron → deprecated model (GEMINI 404)
All 4 cron jobs were unpinned (`provider: null, model: null`) with stale snapshots
(`provider_snapshot: "nous", model_snapshot: "z-ai/glm-5.3-flash"`). When Hermes drifted
global config to nvidia/claude, the jobs followed and eventually tried `models/gemini-2.5-flash`
which Google deprecated → HTTP 404 on every run.

**Fix:** Pinned all 4 jobs to `vyce`/`deepseek-v4.1` (profile default). Cleared failure_streak,
last_error, last_run_at on all jobs.

### 2. Queue format mismatch (code fences vs blockquotes)
`x_fire_slot.py` reads post text from `&gt; ` blockquote lines only. The queue file used
triple-backtick code fences → `AssertionError: no post text found in SLOT N` on every slot job.

**Fix:** Rewrote X_DAILY_QUEUE.md with `&gt; ` blockquote format. Verified all 3 slots extract
correctly (249/251/241 chars).

### 3. Missing OAuth credentials (401/403)
- upload-post API key in MoneyPrinterTurbo/config.toml = masked placeholder → HTTP 401
- x_api.json had consumer_key/secret but NO access_token/access_secret → KeyError

**Fix (Sep 22):** 
- Ran OAuth 1.0a request token flow → got authorization URL
- PIN 9100917 exchanged for access_token (291497074) + access_secret
- Saved both to x_api.json
- Fixed x_api_post.py to handle 403 gracefully with actionable message
- Remaining: X Developer Portal app needs "Read and Write" permissions toggled

## Files Modified
- `profiles/leo/cron/jobs.json` — pinned e9c75f094f4c
- `profiles/thetubebot/cron/jobs.json` — pinned all 3 slot jobs
- `40-Content/X_DAILY_QUEUE.md` — blockquote format, Sep 22 queue
- `profiles/thetubebot/scripts/x_fire_slot.py` — no changes needed (already had fallback logic)
- `profiles/thetubebot/scripts/x_api_post.py` — added HTTPError handling for 403
- `.hermes/secrets/x_api.json` — added access_token + access_secret (OAuth 1.0a)

## Current State
- ✅ Cron jobs pinned to working provider — all run `ok`
- ✅ Queue file in correct blockquote format — extraction verified
- ✅ OAuth access tokens saved — keys valid for @Jasper_Black (user_id 291497074)
- ⏳ One portal toggle remaining: X Dev Portal → App Settings → OAuth 1.0a → enable "Read and Write"
- ⚠ Ship log still empty since 09-06 — Jeremy/Leo must write "nothing shipped" backlog

## Pool Status (Sep 22)
- Week 2 fresh: 4 (#28, #30, #32, #38)
- Week 1 fresh: 5 (#1, #3, #5, #8, #18)
- Combined: 9 (above 8-floor)
- Evergreens: #2, #11, #17, #24 (reserved)
