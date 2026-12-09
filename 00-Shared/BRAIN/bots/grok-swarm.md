# Grok Swarm — offload path to the Grok TUI

- **Inbox:** `bus/inbox/grok-swarm.md`
- **Status:** ACTIVE — the offload / heavy-parallel path

## Owns
- The **offload path** from the house to this PC's **Grok TUI**, via `swarm_bridge` (**`--no-fleet` by default**).
- Spawning one subagent per seat name when a grok-swarm task carries `"fleet": [...]`.

## Never
- **Do not own tasks directly.** Each spawned subagent stays in its lane; **Leo synthesizes.**
- **Do not skip bots** named in a fleet list.
- No send / spend / post.

## Durable facts
- **Roster the swarm must spawn** (`bus/grok-swarm/FLEET.md`): cynthia (resume/hunt packets) · eve (hunt STATUS) · annie (Scratch/ML ramp) · taproot (WSL lab/4070) · grok-build (heavy coding) · hermes-bot (Hermes/WSL coding) · moneybot (free-money) · proposalcloser (CONNECT drafts) · bizdevideabot (idea triage) · thetubebot (YouTube `@3jsa7`) · btcc (BTC signals paper) · gaddesk (Windows) · headshot (photos only) · freemodelsbot (free inference) · horobot (short astro morale) · seo-bot (SEO / niche sites). `[SRC: bus/grok-swarm/FLEET.md]`
- Tooling lives in the bus folder: `swarm_bridge.py`, `offload-to-grok.cmd`, `botbus.py`/`botbus.bat`, and `grok-swarm/inbox/<8hex>.json` task files. `[SRC: bus listing 2026-09-18]`
- Log entries show the pattern as `swarm-drop from=<seat> msg=<8hex> task='…'` — e.g. Leo dropping a `/workspace` file-listing task into the swarm on 2026-09-16. `[SRC: bus/log.md]`
- Offload is the **documented fallback when a seat is stuck or the work is heavy**: "this PC's Grok TUI via `swarm_bridge` (`--no-fleet` default)". `[SRC: 10-Fleet/BRAIN_PROFILE_DRAFT.md §2]`

## Links
`FLEET.md` · `RUNBOOK.md` · `bus/grok-swarm/FLEET.md`
