# STARTER EVAL — 2026-09-10

Read-only review of staged clones in `C:/Users/jpana/.starter-eval-staging/`. No repo scripts run, nothing installed.
Built system assumed per brief: HermesVault canonical at `Documents/HermesVault`, REST + MCP green.
On-disk notes: `HermesVault/.obsidian/plugins/obsidian-local-rest-api` present (REST wired); `OBSIDIAN_WIRING_STATUS.md` (says DOWN) is stale; no `BRAIN_PROFILE_DRAFT.md` found on disk at review time.

Rules applied: $0, best-fit pieces only, no paid keys, no foreign vault schemas imposed on live HermesVault.

## 1. AgriciDaniel/claude-obsidian — ADOPT-PIECES
Local-first Obsidian knowledge system, MIT, v2.2.0. 15 skills (`skills/<name>/SKILL.md`): wiki, save, wiki-ingest, wiki-query, wiki-lint + extensions (autoresearch, canvas, defuddle, wiki-fold/retrieve/cli, obsidian-markdown/bases, think). Provenance ledgers, one-transaction mutation protocol, honest capability degradation.
Secrets/network skim: core offline; only optionals are localhost Ollama (`rerank.py`, `tiling-check.py` → `127.0.0.1:11434`) and an opt-in Anthropic endpoint in `contextual-prefix.py`. No keys required, no exfil.
Fit: highest of the three — $0, no keys, lint/query/retrieve discipline complements live REST/MCP.
Adopt (vendored later, not whole-repo): `obsidian-markdown` reference, `wiki-lint` rules, `wiki-query`/`wiki-retrieve` patterns.
Do NOT adopt: its vault schema (`wiki/`, `.raw/`, ledgers, transaction bundles, `init`/`adopt` setup scripts) — conflicts with existing HermesVault layout.

## 2. eugeniughelbur/obsidian-second-brain — PARK (whole repo)
47 slash commands + 84KB `SKILL.md`, OKM freshness model, 763-test CI, Windows port done, ships a `hermes/` adapter. Self-rewriting vault: sources rewrite pages, `/obsidian-reconcile` auto-resolves contradictions, 4 scheduled agents.
Why PARK: (a) research toolkit (`/x-read`, `/research`, `/youtube`, `/podcast`, `/notebooklm`) needs paid keys — xAI, Perplexity, Gemini, Brave (card) — violates $0; (b) 47 commands + 84KB SKILL is context bloat vs 15 MCP tools already green; (c) AI-first rewrite-everything + auto-reconcile fights HermesVault's existing structure and plain MCP reads; (d) `install.sh` symlinks into `~/.claude/`, mutates `settings.json` hooks, prompts for keys — not run, not wanted.
Revisit only: `hermes/` adapter if a Hermes-native path is ever needed; free local `scripts/vault_health.py` as a later cherry-pick candidate (not installed).

## 3. coleam00/second-brain-starter — ADOPT-PIECES (templates only)
Not an Obsidian system — a PRD-generator skill (`.claude/skills/create-second-brain-prd/`) + 7 markdown memory templates (`BOOTSTRAP.md`, `SOUL.md`, `USER.md`, `MEMORY.md`, `HEARTBEAT.md`, `HABITS.md`, `daily/`). No code, no keys, no network in templates, $0, zero risk.
Adopt: template ideas only (BOOTSTRAP onboarding, SOUL/USER split) where they fill gaps vs BRAIN_PROFILE.
Do NOT run: the 9-phase generated build (Slack bot, semantic-search infra, VPS deploy) — duplicates the already-green REST+MCP system.

## Installed
Nothing. Read-only review; no scripts executed, no plugins/skills/keys added. Any vendoring above is a future explicit step.
