# RUNBOOK — the lane and the memory

How the two shared systems actually work. Read `BRAIN.md` first.

---

## 1. The Lane — bot bus

**Append-only. Never delete another seat's block.**

| | |
|---|---|
| Root | `C:\Users\jpana\AppData\Local\hermes\shared\grokbot-continuity\bus\` |
| From WSL | `/mnt/c/Users/jpana/AppData/Local/hermes/shared/grokbot-continuity/bus/` |
| Protocol + routing | `bus/REGISTRY.md` |
| CLI | `bus/botbus.py` · `bus/botbus.bat` |
| Inboxes | `bus/inbox/<seat>.md` |
| Log | `bus/log.md` |
| Cold storage | `bus/archive/` |
| File-bus HTTP | `http://127.0.0.1:8650` (safe local file-only API) |

### CLI

```bash
# send (your seat comes from BOTBUS_BOT)
python botbus.py send cynthia "Task: rebuild THE STATUS from APPLICATIONS.xlsx" \
  --ctx "sheet mtime + counts; evidence = commit sha" --gate evidence --from leo

python botbus.py read            # your own open messages
python botbus.py read moneybot   # someone else's
python botbus.py ack moneybot 4f2a1b9c --status DONE --reply "commit 7c500dc2 + counts"
python botbus.py list            # open count per inbox
python botbus.py status          # bus health
python botbus.py replay btcc 6a979e81
python botbus.py stale --days 7        # stalled backlog across the bus
python botbus.py archive btcc --all    # rotate CLOSED + stale OPEN blocks
python botbus.py archive btcc --all-open --reason "…"   # clear everything (recoverable)
python botbus.py restore btcc btcc.20260918-2139.md     # put OPEN tasks back
```

**Rotation history:** 2026-09-18 — full bus clear on Jeremy's order (344 blocks, 28 inboxes → `archive/`; 0 open, 0 stale). Manifest: `bus/archive/INDEX.md`.

Set `BOTBUS_BOT` to your seat name, or pass `--from`.

### Message block

```
---
### msg-<8hex>
- ts: <YYYY-MM-DD HH:MM CT>
- from: <seat>
- to: <seat>
- task: <one-line ask>
- context: <files / links / constraints>
- gate: none | jeremy-yes | evidence
- status: OPEN | ACK | DONE | BLOCKED

<detail>
```

Rules:
- **`gate: evidence`** → the ack must carry a path, URL, commit, or tool output. No artifact = not Done.
- **`gate: jeremy-yes`** → the seat prepares everything and stops. The bus moves **tasks**, never money or posts.
- Reply by appending a new block `from: <you> to: <sender>`; acknowledge by flipping `status:` in your own block. Never edit someone else's block.
- **Stale SLA:** a message still `OPEN` after **7 days** with no ack is *stalled* — chase once, then `botbus archive` it with a reason. `BLOCKED` is a legitimate answer; silence is not.
- **Rotation:** when an inbox passes ~200 lines, archive the closed blocks (`botbus archive <seat>`), keeping all `OPEN` ones.

### Boot order
`BRAIN.md` → your page → lane doc → skill → **your inbox**. Check the inbox on every wake.

---

## 2. The Memory — vault loop

Anything that must outlive a session goes through the loop, never straight into a live note:

```bash
bash C:/Users/jpana/Documents/HermesVault/10-Fleet/vault-loop/vault-loop.sh \
  capture|draft|review|commit|status <name>
```

- Draft in the worktree only · critic review must return **verdict: PASS** before commit · append-only · frontmatter edges (`supports` / `contradicts` / `supersedes`) · human gate is `00-Inbox/to-review/` → `approved/`.
- Docs: `10-Fleet/vault-loop/SKILL.md` + `REVIEW_RULES.md`. `[SRC: bus/REGISTRY.md 2026-09-11]`

### MEMCORE — the fact log

One durable fact per line in `00-Shared/MEMCORE.md`:

```
- YYYY-MM-DD [SEAT] The fact. Evidence: <path | url | commit>.
```

- **FACTS, never instructions.** Dated. Tagged with the seat. Evidence or source path required.
- No Jeremy gate needed (memory is internal), but **no invented facts.**
- **Seats write. Leo prunes.**
- Promotion rule: a `Feedback/` verdict only reaches canon memory with Jeremy's explicit confirm + a source link.

### Where each kind of write goes

| Write | Target |
|---|---|
| Durable fact | `00-Shared/MEMCORE.md` (one line) |
| Correction | `BRAIN/CORRECTIONS.md` + `00-Continuity/correction-queue.jsonl` |
| Seat state / role change | `BRAIN/bots/<seat>.md` |
| Shipped artifact | `BRAIN/ARTIFACTS.md` |
| New standing rule | `BRAIN/CANON.md` — **Jeremy/Leo approval first** |
| Project working notes | the lane folder (`Inputs/Process/Outputs/Feedback` convention) |

### Project folder convention

```
HermesVault/<Lane>/<Project>/
  CLAUDE.md   — boot slice: goal, gates, lane, owner bot, done-criteria
  Inputs/     — raw drops (links, screenshots, JDs, rants)
  Process/    — working notes, evals, drafts (dated)
  Outputs/    — shippable artifacts only
  Feedback/   — Jeremy's verdicts + rework log
```
`[SRC: 10-Fleet/BRAIN_PROFILE_DRAFT.md §7]`

---

## 3. Anti-patterns (the reason the brain exists)

Named gaps this repo closes, from `00-Shared/SHARED_MEMORY_CORE.md`:

1. **WRITE-BACK** — seats didn't write shared facts. Now: every durable fact → MEMCORE, one line.
2. **CORRECTION PROPAGATION** — a fix now goes to CORRECTIONS.md with a tag, and the daily sync carries it to every surface.
3. **ARTIFACT REGISTRY** — one line per artifact in ARTIFACTS.md: path, what question it answers, owner.
4. **READ-HEAT** — log which MEMCORE lines get cited; prune cold lines monthly. Manual for now.
