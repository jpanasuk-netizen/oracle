# V1 FIX STATUS — subtitles unblock (2026-09-05)

Owner: Hermes (Leo cron run) · Spend: $0 · No publishing, no visibility changes.

## What was built
- **`machine-room/V1_archegos_fixed.srt`** — 132 cues, ~9.3 min narration runtime (matches the ~9–10 min spec).
- Generated from `V1_archegos_script.md` narration only (metadata/SOURCES/NOTE lines excluded).
- Timing source: edge-TTS `en-US-GuyNeural` (rate −4%) per-paragraph renders with ffprobe-measured durations; cue boundaries distributed proportionally within each paragraph. Chunked at ~9–12 words per cue, sentence-aware.
- Intermediate per-paragraph TTS + offsets: `machine-room/work/v1_fix/` (offsets.json has per-paragraph start/dur for re-sync).

## Date verification (per Leo's instruction)
- **Conviction May 2024** — script body says "In 2024, he was convicted on multiple counts" ✓ consistent.
- **Sentencing Nov 20 2024** — script body does NOT date the sentencing ("he was ultimately sentenced to years in federal prison") ✓ no conflict.
- ⚠️ The script's own SOURCES footer still reads "Nov 2025 sentencing (18 years) — verify sentencing date before upload." That contradicts Leo's Nov 20 2024 figure and conflicts internally with the body. **Flagged for Jeremy** — the footer is not narrated, so it does not affect the render, but it should be corrected before upload.

## Burn command for Grok Build (MPT :8089 is DOWN — not used)
MPT port 8089 refused connection on this run, so the $0 fallback is ffmpeg directly (same $0 path):

```
ffmpeg -i V1_final.mp4 -vf "subtitles=V1_archegos_fixed.srt:force_style='FontName=Arial,FontSize=26,PrimaryColour=&H00FFFFFF,OutlineColour=&H00000000,BorderStyle=1,Outline=2,Shadow=0,MarginV=40'" -c:v libx264 -preset medium -crf 18 -c:a copy V1_fixed_subbed.mp4
```

Notes for Grok Build:
- If the render uses a different narration take than this edge-TTS pass, re-run `work/make_v1_srt.py` against the real audio instead (word-boundary timings will differ slightly).
- Deliverable video name: `V1_fixed_subbed.mp4`, then re-QC frames for legibility.

## Status
- [x] SRT produced and verified (opening cues read correctly, starts on the hook line, no metadata bleed).
- [ ] Grok Build executes burn on `V1_final.mp4` → `V1_fixed_subbed.mp4`.
- [ ] QC + upload remains Jeremy-gated.
