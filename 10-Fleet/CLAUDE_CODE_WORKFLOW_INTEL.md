# Claude Code workflow intel — Sid Bidasaria (Code with Claude)

Source: 20:50 talk on the Claude Code SDK + GitHub Action (announced same day). Full transcript: `C:\Users\jpana\Documents\HermesVault\transcripts\claude_code_workflow.md`. Audio: `C:\Users\jpana\AppData\Local\Temp\claude_code_workflow.wav`. Transcribed 2026-09-06 (faster-whisper small).

**Not in this talk:** hooks, `CLAUDE.md`, skills, subagents, settings.json, or slash-command authoring. Those patterns are absent. This is headless SDK + GitHub Action only.

Speaker: Sid Bidasaria, Claude Code team. Event: Code with Claude (SF).

---

## Core primitive

`claude -p` = programmatic / headless Claude Code. UNIX-pipeable. Default: **no edit or destructive tools** (safe, useless for real work until you allow-list).

Treat it as a building block for: shell pipelines, CI review/lint, custom chatbots, remote/code-in-a-sandbox apps. GitHub Action is just one consumer of the same SDK.

Python / TypeScript SDK bindings were "coming soon" at talk time (now: Claude Agent SDK).

---

## Commands (as spoken)

```bash
# Headless prompt. Allow Write so it can touch the filesystem.
claude -p "write me a Fibonacci sequence generator" --allowedTools Write

# Pipe logs / command output in (UNIX tool philosophy)
cat app.log | claude -p "summarize the failures"
ifconfig | claude -p "explain this"

# JSON for machines (one blob at end)
claude -p "..." --output-format json

# JSON as messages arrive (what the GitHub Action logs show)
claude -p "..." --output-format stream-json

# Self-verify loop: let it build + test itself, then keep writing
claude -p "..." --allowedTools "Bash(npm run build)" "Bash(npm test)" Write

# Allow-list MCP tools the same way as local tools
claude -p "..." --allowedTools <mcp-tool-names>

# System prompt override
claude -p "..." --system-prompt "talk like a pirate"

# Don't pre-guess tools: hand permission prompts to an MCP server
claude -p "..." --permission-prompt-tool <mcp-permission-tool>
```

Session resume (interactive apps): JSON/`stream-json` returns a **session ID**. Pass it back to resume the same context so a user can give follow-up feedback. Track IDs yourself.

Install the GitHub Action from an interactive Claude session **in the target repo**:

```text
/install-github-action
```

Walks you through config, emits a YAML workflow PR. Merge it, set API keys, then `@claude` on issues/PRs. (Current Anthropic docs renamed this to `/install-github-app`. Use whatever the live CLI offers.)

Bedrock / Vertex: skip the slash flow; follow the cloud-provider docs (more manual). Direct Anthropic API is the happy path.

---

## GitHub Action workflow (the demo)

1. Install action on the repo (slash command → YAML PR → merge + API key).
2. Comment `@claude please implement this feature` on an issue (sparse wishlist is enough).
3. Claude replies in ~4–5s with a "working" comment + link to the Actions run.
4. Job logs dump SDK JSON; Claude posts a **to-do list** and works it.
5. When done, open the linked PR. Optionally `git fetch` + check out the branch and run the app.
6. Same `@claude` on an **existing PR** can add commits (demo: change background blue → green; it patched all three color sites).
7. Also valid: `@claude` for Q&A only (no code change) and for code review.

Capabilities recap: read code, issue → PR, comment → commit on existing PR/branch, answer questions, review. Infra is **existing GitHub runners** — no extra box.

Architecture (three layers, both actions OSS at talk time):

| Layer | Job |
| --- | --- |
| Claude Code SDK (`claude -p`) | Headless agent |
| Base action | Thin wrapper: talk to Claude Code, return the response |
| PR action | Comments, to-do rendering, PR links, GitHub UX |

Use the OSS actions as the reference implementation of the SDK, not only as a product.

Trigger model: mention `@claude` on issues / PRs. Demo issues: power-ups (50/50 + skip) and per-question timer on a small quiz app (`npm start`).

---

## Settings / permission model

- **Default `claude -p`:** no Write, no destructive Bash. Opt in per call via `--allowedTools`.
- **Good default allow-list for a coding job:** Write + `Bash(npm run build)` + `Bash(npm test)` so it can self-verify.
- **MCP:** allow-list MCP tool names the same way.
- **Unknown future tools:** `--permission-prompt-tool` → MCP server asks the user accept/reject in real time. New at talk time; they wanted feedback.
- **Output:** `--output-format json` (batch) vs `stream-json` (live). Parse JSON; don't read it by eye.
- **System prompt:** `--system-prompt`.
- **Secrets for GHA:** API keys after the install PR. Bedrock/Vertex documented separately.

---

## Hooks / CLAUDE.md

None mentioned. Do not infer house CLAUDE.md or hook recipes from this talk.

If you want those, pull a later Claude Code talk (Boris Cherny / Cat Wu style) or current docs: `CLAUDE.md` memory, `.claude/settings.json`, PreToolUse/PostToolUse/Stop hooks.

---

## Steal for the house

1. Headless `claude -p` in CI with `--output-format json` and a tight `--allowedTools` (build + test + Write). That's the lint/review/eval loop.
2. `@claude` on GitHub issues as the human trigger — no local session required; runners already exist.
3. Always allow-list a verify command (`npm test` / `pytest` / equivalent) so the agent self-checks instead of dumping untested diffs.
4. Persist session IDs if you wrap this in a chat UI.
5. Don't pre-allow every tool; use `--permission-prompt-tool` (or a human gate) when the tool set is unknown.
6. File SDK/GHA bugs on the public `anthropics/claude-code` GitHub repo.

Repos to open: `anthropics/claude-code-action` (unified successor of the base + PR actions) and `anthropics/claude-code`.
