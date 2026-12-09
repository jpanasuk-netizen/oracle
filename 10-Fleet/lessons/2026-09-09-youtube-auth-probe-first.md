# YouTube API token absent = Studio guide fallback
TRIGGER: Task assumes YouTube API/Studio auth is available and starts building API-first flows.
ACTION: Check for credentials first; if absent, fall back to public unauthenticated paths (yt-dlp, fxtwitter-style JSON endpoints, public Studio guide pages) and say so in the deliverable.
WHY: Assuming auth wastes a build cycle; the fallback path ships the same content value.
RULE: Never assume API auth — probe for the token before designing the flow, default to unauthenticated fallback.
SUPERSEDED BY: 2026-09-09-youtube-token-fallback.md
