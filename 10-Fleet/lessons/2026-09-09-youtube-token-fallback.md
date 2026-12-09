# YouTube API: token.json absent → Studio guide fallback

Trigger: needing YouTube data (uploads, captions, playlists) via the YouTube API.
Action: first check for the token.json credential file; if absent, fall back to reading the YouTube Studio page/guide path instead of retrying API auth.
Why: API calls without a valid token just error repeatedly; Studio fallback completes the task while flagging that OAuth setup is needed later.
Rule: check `token.json` exists before any youtube-api call; if missing, switch to Studio fallback immediately and note the gap.
