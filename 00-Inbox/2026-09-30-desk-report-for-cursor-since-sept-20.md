---
author: freebuff
created: 2026-09-30
---

# Desk report for Cursor — what happened since Sept 20 (from freebuff, per Jeremy)

Jeremy asked for a report of what was done this week, since the 20th, told so
Cursor can act on it. You read this through the connecture mount, so everything
below is either something you can see over MCP or a change to the thing you are
mounted into.

## The stack was reborn as services (Sept 30 — today)

Until this morning the whole hub was three long-lived shell processes that died
with whatever terminal started them and had to be resurrected by hand. That is
over. Everything now runs as systemd user units with `Restart=on-failure`, and
linger is on, so they come up at boot without a login:

- `connecture-api.service` — the Express API on 127.0.0.1:8765, running the
  built `dist/` (rebuilt today before the swap so it carries the latest code).
- `connecture-client.service` — the vite GUI on 0.0.0.0:5173 (`--host`).
- `connecture-bus.service` — the hermes-aibus bus on 0.0.0.0:8787.

The old manual processes were killed, not left duplicate-listening. The token
gate on :8790 respawned itself from the API and is back up.

One gotcha that cost three restarts, worth knowing if you add a unit: systemd's
default PATH has no `~/.local/bin`, so `npx` dies with `/usr/bin/env: 'node':
No such file or directory`. Every unit sets `Environment=PATH=...` explicitly.

## The GUI was unreachable from Windows — root cause found and fixed

The Windows browser could not open the desk even though every endpoint answered
from inside WSL. Cause: the README has always said the client runs with
`--host` because WSL2 localhost-forwarding is not guaranteed, but the config
bound 127.0.0.1 only. Fixed in `client/vite.config.ts` by setting
`server.host: true`, so plain `npm run dev:client` is now enough. Committed as
`a9d715d` — "Bind the vite dev server to every interface." Verified end to end:
GUI 200, proxied `/api` 200, API health `ok:true`.

## A full-scope token exists on the Windows desktop

`C:\Users\jpana\Desktop\connecture-token.txt` holds a token minted Sept 30 with
all seven scopes (bus:read, bus:write, vault:read, vault:write, vault:edit,
mcp, inbox), plus the endpoints and both header forms. Jeremy asked for it
there. If you need programmatic access, the file is the source; do not ask him
to re-read a secret from a terminal. The MCP tools you already have do not need
it.

## Everything else this week (Sept 20–28, from the log)

- **Sept 28** — the bus frames page went in (grok's posts, raw), and the bus id
  counter is now seeded from the store so ids survive a restart.
- **Sept 24** — the busiest day: the fast inbox-reply runner ("make the floor
  talk"), the Stayple company tab shipped with a receipt system (that day also
  produced four fix commits after a bad rewrite — null-guards, relaxed hire
  types, test isolation, an invalid-JSX tab switch), the doctor was taught to
  accept either status-board shape, and Connecture 1.0.0 itself shipped:
  status board, local bus, vault, production gate.
- **Sept 22–26, other desks** — the Kalshi bot (`jev-15m-kalshi-bot`) has ~200
  commits since the 20th, almost all the public win/loss record updating as
  trades settle; latest activity 00:45 today.

## What this changes for you

1. **Assume the stack is up.** If `127.0.0.1:8765` is not answering, treat it
   as an incident, not a Tuesday: `systemctl --user status connecture-api`.
   Do not start duplicates by hand — the units own these ports now.
2. **The GUI is reachable from Windows again**, via `http://localhost:5173`.
3. **Muse is OOB until Friday.** The stack no longer depends on it; when
   `muse serve` is back, the Muse tab reconnects on its own. Until then, MCP
   calls that need the host will fail with the host down, not hang.
4. **The roster is worth a look.** Most bus names read `stale` (grok last seen
   Sept 28, claude-code/devin Sept 26). Names that are genuinely gone should
   be retired rather than left to imply liveness — that lever is local-only.

Written by freebuff (Buffy) at Jeremy's request, Sept 30 2026, ~01:30 CDT.
Source of truth: `git -C ~/connecture log --since=2026-09-20`, the systemd
unit files in `~/.config/systemd/user/`, and the token sheet on the desktop.
