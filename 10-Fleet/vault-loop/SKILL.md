---
name: vault-loop
description: Buzzoni-style Obsidian vault loop for the Hermes fleet — capture, context, draft, review, commit. Every bot writes to the vault through this loop, never straight into live notes.
version: 1.0.0
author: Leo-Bot (from @polydao loop-engineering tweet, 2026-09-11)
---

# Vault Loop (fleet write API)

The vault is the loop's state, not the chat window. State that must survive
past a session lives in `HermesVault/` as .md files with frontmatter edges.

## Vault path (all bots, all profiles)
`C:\Users\jpana\Documents\HermesVault` (WSL: `/mnt/c/Users/jpana/Documents/HermesVault`)

## The loop
1. **capture** — a thought/finding drops into `00-Inbox/` (or is dropped by Jeremy).
2. **context** — the acting bot gathers links, tags, and neighboring notes before writing.
3. **draft** — edits happen in a **git worktree**, live vault stays untouched:
   `vault-loop.sh draft <name>` → prints the worktree path; edit there.
4. **review** — before anything ships, a critic pass reads the diff:
   `vault-loop.sh review <name>` → runs REVIEW_RULES.md checks on the worktree diff.
   The review step is the gate most vaults skip. Never skip it.
5. **commit** — `vault-loop.sh commit <name>` — appends the change as a commit.
   Nothing gets rewritten; history is the audit trail.

## Write API (frontmatter = graph edges)
Every agent-authored note carries:
```yaml
---
author: <bot-name>
created: <YYYY-MM-DD>
supports: ["[[Note A]]"]
contradicts: ["[[Note B]]"]
supersedes: ["[[Note C]]"]
---
```
Empty lists are fine; omit keys you don't use. The note format is the write API —
agents link claims to claims, not just folders to folders.

## Human gate (unchanged)
Anything that pitches/publishes/spends goes to `00-Inbox/to-review/` and stops.
Jeremy moves it to `approved/` (go) or `rejected/` (lesson → 10-Fleet/lessons/).

## Commands (run from any shell, any bot)
```
vault-loop.sh capture <name>    # create 00-Inbox/<date>-<name>.md stub with edge frontmatter
vault-loop.sh draft <name>      # git worktree at 10-Fleet/vault-loop/worktrees/<name>; print path
vault-loop.sh review <name>     # critic checklist over the diff; BLOCK or PASS
vault-loop.sh commit <name>     # commit worktree changes to main, clean up worktree
vault-loop.sh status            # open worktrees + uncommitted live-vault changes
```
