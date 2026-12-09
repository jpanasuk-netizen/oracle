# Machine Room — Batch 1 render status (thetubebot, Sep 5, 2026)

All renders on MPT $0 path (Pexels + edge-TTS en-US-ChristopherNeural, 16:9). NO UPLOADS — publish gate = Jeremy's yes.

## Results
| Video | Title | Duration | Size | Task ID | Status |
|---|---|---|---|---|---|
| V1 | The Man Who Lost $10 Billion Overnight — And Nobody Went to Jail | 9:15 | 213 MB | 507d1623-0c82-4616-9035-16247234d487 | RENDERED — QC FAIL: no subtitles burned in (2 attempts, both silently skipped srt gen; suspected whisper timeout on 9-min audio) |
| V2 | Why 90% of New Businesses Fail in Year One (The Real Numbers) | 6:05 | 168 MB | d6006ca8-4662-4e9a-b337-ae08160fbdb3 | RENDERED + QC PASSED (subtitles verified on frames, business footage on-theme) |
| V3 | The $60 Video That Makes $700 While You Sleep (Faceless YouTube Math) | 6:20 | 106 MB | 2eecc487-a55e-4dcb-8f0c-5a6e03de5324 | RENDERED + QC PASSED (subtitles verified on frames, workspace footage on-theme) |

File locations: `C:/Users/jpana/Documents/HermesTools/MoneyPrinterTurbo/storage/tasks/<task_id>/final-1.mp4`
Scripts: `Documents/HermesVault/50-YouTube/machine-room/scripts/` (V1, V2, V3 — all written, hook variants in MACHINE_ROOM_BATCH1.json)

## QC notes
- V2/V3: legible bottom subtitles, no watermarks, no glitch frames (V3 opens on an intentional black title card — fine).
- V1 fix options (Jeremy's pick): (a) manual subtitle pass in CapCut using a generated SRT, (b) trim V1 script to ~7 min and re-render, (c) ship without subs (NOT recommended — muted-feed rule).

## Lesson logged
- MPT renders must run SEQUENTIALLY — the first V2 attempt died to a Windows temp-file collision when 3 renders ran concurrently (skill said sequential only; cost: one retry).
- MPT progress API lags disk state; trust `storage/tasks/<id>/` file growth over the API %.
