# Scratch lab — the training channel (NOT a bot)

- **Inbox:** `bus/inbox/scratch-lab.md` (exists, but this is a **channel**, not a seat)
- **Channel id:** `2b458c71-3a25-4739-8642-6ac88fd5b2aa`
- **Status:** active when the Scratch sprint is running

## What it actually is
The channel where **TapRoot** dumps Jeremy's saved `.py` files plus `runs/logs/errors` from `~/annie-scratch`, and where **Annie++** grades them. It is the loop's plumbing, not a worker.

## Owning seats
| Seat | Role in the loop |
|---|---|
| **Annie++** | Owns the Scratch project and grading. `~/annie-scratch` only. |
| **TapRoot** | Owns the feed: saved `.py` + `runs/*.log` → this channel, via the student-folder-feed skill. |

## Feed scope (important)
- In scope: **top-level `*.py`** and **`runs/*.log`**.
- Out of scope: `run.sh` (494 bytes, mtime 2026-08-24 8:22:41 PM CT). `[SRC: taproot dump 2026-09-03]`
- Baseline as of 2026-09-03: `day1.py` **0 bytes**, `runs/` empty — nothing had been relayed. `[SRC: taproot dump]`

## Links
`bots/annie.md` · `bots/taproot.md` · `FLEET.md` (non-seat inboxes)
