# MR SVB status — 2026-09-16 ~1:15 PM CT

## Locked titles
- LONG: How Silicon Valley Bank Actually Died in 48 Hours
- SHORT: One Day. $42 Billion. The Fastest Bank Run Ever.

## LONG — DONE (MiMo)
- File: `B2_SVB_final_subbed.mp4`
- Duration: 7:24 (444.67s), 1920x1080, h264+aac, ~27.7 MB
- Drops:
  - Master: `D:\HermesVideosPull\machine-room-renders\B2_SVB_final_subbed.mp4`
  - Queue: `C:\Users\jpana\Documents\HermesTools\autosocial\queue\the-machine-room\youtube\pending\B2_SVB_final_subbed.mp4` (+ `.json` sidecar)
- QC: audio mean -20dB / max -2dB; first 0.5s non-silent; burned subs legible; top-right watermark; hook/mid/end frames checked
- Stack: edge-tts + PIL navy/gold cards + ffmpeg zoompan + burned srt
- Notes: slightly under 8–10 min target (7:24); captions clear of body (lower-third reserved)

## SHORT — NOT YET
- Target: `mr-svb-42b-run.mp4` 9:16 45–75s, same drop dirs

## Publish blockers (as of check)
- AutoSocial YT session: loggedIn=true, **identityOk=false** ("signed in, but not as themachineroomtoday")
- Do **not** `POST /api/youtube/run-once` until identityOk=true
- Queue was empty before this drop; scheduler still 18:00 CT, instant-post OFF
- IG parked — do not touch

## Next actions
1. Fix YT Studio identity to @themachineroomtoday in the AutoSocial Chromium window
2. Produce the SVB Short
3. Then let 18:00 CT scheduler (or run-once after identityOk) post the long
