# Machine Room always-on publish

> TYPE: decision
> EVIDENCE: [[../../50-YouTube/machine-room/work/PUBLISH_CLOCKWORK.md]] / AutoSocial `http://127.0.0.1:3006` `/api/session-keeper/status` / `C:\Users\jpana\AppData\Local\hermes\skills\machine-room-publish\SKILL.md`
> STATUS: standing   REVIEW: 2026-09-25

Jeremy lock 2026-09-11: always logged in on Instagram and YouTube as The Machine Room, and always publishing on time.

- Identities: IG `@the_machine_room_now`, YT `@themachineroomtoday`, AutoSocial account `the-machine-room`.
- Slots (CT): IG 11:00 / 17:00, YT 18:00. One item per slot. Instant-post off.
- Primary seats: Grok / Grok bot / MiMo when they have the work.
- Fallback: AutoSocial daemons + Hermes thetubebot cron `machine-room-publish-watchdog`.
- Session keeper holds Playwright profiles open and re-checks identity every 15 minutes.
