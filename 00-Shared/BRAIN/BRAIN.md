# 🧠 THE BRAIN — house memory repo

**This is the single file every bot and every seat points to.** Read this, then follow READ ORDER before doing anything else.

| | |
|---|---|
| **Canonical (Windows)** | `C:\Users\jpana\Documents\HermesVault\00-Shared\BRAIN\BRAIN.md` |
| **From WSL / Hermes** | `/mnt/c/Users/jpana/Documents/HermesVault/00-Shared/BRAIN/BRAIN.md` |
| **Git** | repo root = `HermesVault/`. History is the audit trail. Never rewrite past commits. |
| **Owner** | Leo (dispatch / CoS). Leo prunes. |
| **Created** | 2026-09-18 |
| **Status** | LIVE |

> Design source: `00-Shared/SHARED_MEMORY_CORE.md` (the 6-seat one-store model). This folder is that design, built.
> Supersedes nothing. `MEMCORE.md` stays the raw append-only fact log — the brain is the *readable* layer over it.

---

## READ ORDER — every bot, every wake

1. **`BRAIN.md`** ← this file. Gates + where the truth lives.
2. **Your own page** → `BRAIN/bots/<your-seat>.md` (role · owns · never · current state).
3. **The lane doc** for the task (vault subfolder, or a `HermesTools/*-LANE.md`).
4. **The skill** for the task.
5. Your bus inbox → `bus/inbox/<your-seat>.md` (or `botbus read`).

Do **not** skip 1 and 2. Do **not** load more than the task needs — see `HOUSE-CONTEXT-RULES.md` (point only, never paste the KanikaBK 15-essay).

## HOUSE M.O. — MOTION WITH RECEIPTS

**Start before certainty. Test at the smallest real scale. Keep what survives evidence. Never let motion bypass a human gate.**

**A file is not a result.** A dated artifact counts only when its content is the work. An error page saved to the right path is an error — that is how 14 "daily insights" turned out to be HTTP 402 stubs.

Full doctrine: `MOTION_WITH_RECEIPTS.md`. Apply the loop **Frame → smallest move → run → inspect → keep/kill → record → compound**. Green reversible/build-only work moves immediately; red human-gated or irreversible work stops for Jeremy.

## Jev harness — every coding seat

Library: `/home/jpanasuk/jev-harness`. The model writes. The harness decides. Read a script before running it. Secrets and infra stay on a first-party model. Score context after the question, not before. Path instructions stay pinned through compaction. Do not use this harness to pick a Kalshi trade.

## WRITE ORDER — where a fact goes

| Kind of thing | Where it goes |
|---|---|
| One durable fact, dated, tagged | append one line to `00-Shared/MEMCORE.md` |
| A correction / something now false | append to `00-Shared/BRAIN/CORRECTIONS.md` **and** `00-Continuity/correction-queue.jsonl` |
| Your seat's role/state changed | edit **your** page in `BRAIN/bots/` |
| An artifact shipped | add one line to `BRAIN/ARTIFACTS.md` |
| A standing rule change | **Jeremy/Leo approval first**, then `CANON.md` |
| Anything that must survive a session | the vault loop: `10-Fleet/vault-loop/vault-loop.sh capture\|draft\|review\|commit\|status <name>` |

Rules for memory: **FACTS, not instructions · dated · one per line · tagged with your seat · evidence or source path required · never invent.** Raw intake ≠ canon. Draft a rule; Jeremy/Leo approves it.

## HARD GATES (all seats, no exceptions)

1. **No send / spend / post / publish / bank / GoFundMe / wallet move** without Jeremy's explicit yes.
2. **No Done without evidence** — a file path, URL, commit, or tool output. A summary is not evidence. Escalate missing evidence; never invent.
3. **No invented numbers or $ figures.** No source → no number/claim.
4. **One job (or one skill) per turn.** No role soup.
5. **Paper-only trading.** Live orders only with Jeremy's explicit okay on that specific order.
6. **Do not bounce llama.cpp.** The 4070 is near-full. Inspect `nvidia-smi` + `docker ps` before anything heavy.
7. **Ret Paladin / YouTube NEVER appears in CONNECT offer copy.**
8. **Do not paste the KanikaBK 15-essay** into prompts — point at `HOUSE-CONTEXT-RULES.md`.

## HOUSE LAW — house-level truth

- `BRAIN/CANON.md` — identity, gates, doctrine, lab, channels, paths (dated + sourced).
- `BRAIN/FLEET.md` — every seat: owns / never / inbox / page.
- `BRAIN/SPECIALISTS.md` — one specialist brief per seat (`10-Fleet/agency-analogs/`). A brief is not a seat.
- `BRAIN/CORRECTIONS.md` — kill-list and superseded claims. **Read before repeating any number.**
- `BRAIN/ARTIFACTS.md` — what exists, where it is, who owns it.
- `BRAIN/RUNBOOK.md` — how the bus and the vault loop actually work.
- `00-Shared/MEMCORE.md` — the raw append-only fact log.
- `10-Fleet/ROSTER.md` — the older fleet roster (now a mirror; FLEET.md is source of truth).

## THE LANE

Bot-to-bot is the **bot bus** (append-only, never delete):

- Root: `C:\Users\jpana\AppData\Local\hermes\shared\grokbot-continuity\bus\`
- From WSL: `/mnt/c/Users/jpana/AppData/Local/hermes/shared/grokbot-continuity/bus/`
- Protocol + routing table: `bus/REGISTRY.md` · CLI: `bus/botbus.py` (`send|read|ack|list|status|replay|archive`)
- Inbox files: `bus/inbox/<seat>.md` · Log: `bus/log.md` · Cold: `bus/archive/`

---

*If this file and another file disagree: this file wins on gates, `CANON.md` wins on facts, and you escalate to Leo instead of guessing.*
