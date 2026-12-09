
# TRANSCRIPTION QUEUE (staggered — long videos, don't run concurrently)
Added 2026-09-06; blake bumped 2026-09-07 (thetubebot a004e18b).

0. **NEXT (on disk, no transcript yet):** blakefakhoury "how to get a YouTube cms" — https://x.com/blakefakhoury/status/2096754276882333840
   video: `C:\Users\jpana\Documents\HermesVault\transcripts\blakefakhoury_youtube_cms.mp4` (33,070,758 bytes, 503.06s)
   CPU faster-whisper timed out (~120s wall). Queue: GPU (hermes venv, ctranslate2 cuda_device_count=1, RTX 4070) or 60–90s ffmpeg chunks. Do not claim a transcript until `transcripts/blakefakhoury_youtube_cms.md` exists.
   Do not use `transcripts/transcribe_blake.py` as-is (`video_path` undefined, `base`/CPU).
1. eddieeizner 2h YouTube Automation course — https://x.com/eddieeizner/status/2062761215903096966
   video: Temp/eddieeizner_course.mp4 (19,207s) — NOT YET DOWNLOADED
2. twetsfyp 4h Claude course — https://x.com/twetsfyp/status/2096445519060926667
   video: Temp/twetsfyp_course.mp4 (15,042s) — NOT YET DOWNLOADED

RULES: one at a time, overnight only (Jeremy sleeps), output to transcripts/. Blake: GPU small/float16 first; CPU small/int8 only as chunked fallback. Long courses still small/int8 after download.
Priority order: blake (ready, 8:23, CMS lane) → eddieeizner (YouTube-automation, not downloaded) → twetsfyp.
