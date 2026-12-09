# Batch renders: volumedetect every render

Trigger: batch video/audio renders (faceless video, slideshow, TTS muxing).
Action: after every render, run ffmpeg `-af volumedetect` (or check mean/max volume) before shipping. Reject silent tracks.
Why: silent audio tracks happened in batch renders this week and were caught only late — check at render time, not after upload.
