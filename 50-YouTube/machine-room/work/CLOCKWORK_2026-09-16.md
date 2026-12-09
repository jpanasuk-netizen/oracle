# MR publish clockwork — 2026-09-16 ~5:55pm CT

## Verdict: BLOCKED (auth/Studio) — did not publish

### YT 6pm slot
- READY in pending: `B2_SVB_final_subbed.mp4` (7:24, 1920x1080, ~27.7MB) + JSON sidecar
- Title: How Silicon Valley Bank Actually Died in 48 Hours
- Settings in sidecar: privacy=public, containsSyntheticMedia=true, category=Education
- Master also at `D:\HermesVideosPull\machine-room-renders\B2_SVB_final_subbed.mp4`
- Channel scrape: SVB title not live yet
- BLOCKER: session-keeper youtube loggedIn=true identityOk=false — "signed in, but not as themachineroomtoday"
- Action taken: left file in pending; opened Studio login window (alreadyOpen); **stopped** YT scheduler so 18:00 would not auto-fail the pending long
- Do NOT run-once until identityOk=true

### Short
- `mr-svb-42b-run.mp4` still MISSING (MiMo)

### IG 5pm
- pending=0 (dry). Instant-post on; last run empty-skipped. GS parked. IG identityOk=false (browser closed) — irrelevant while empty.

### Batch2 classic order (FTX → Hollywood → CC)
- Still no MiMo mp4s (thumbs/scripts only). SVB long is the ready asset tonight.

### Next
1. Jeremy: in open AutoSocial YouTube Chromium, switch Studio channel to @themachineroomtoday until identityOk=true
2. Restart YT scheduler or POST /api/youtube/run-once (or Studio/upload-post)
3. Receipt = live URL
4. Short still waits MiMo
