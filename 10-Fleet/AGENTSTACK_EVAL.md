# Agentic-Stack-Desktop Gap Eval — Hermes Memory (2026-09-10)

**Verdict: NO-FIT (macOS-only) / PARK — DO NOT INSTALL on Tabby (Windows 11)**
**Repo:** https://github.com/codejunkie99/agentic-stack-desktop — **50★ / 8 forks / Apache-2.0** (GitHub API, 2026-09-10)
**Rule applied:** Windows support verified FIRST. It failed. No install attempted, per eval rules.

## 1. Source claims (article, do NOT repeat as fact)

Article: "AI Agent Memory Stack Builder's Guide" (full text: `C:/Users/jpana/AppData/Local/Temp/agentstack.txt`).
Claims: native macOS workspace, searchable selected history from Claude Code/Codex/OpenCode/Cursor,
official-CLI execution (Claude Code + Codex; Cursor/OpenCode context-only), briefs /
investigate-vs-implement workflow, retrieval layer (SQLite FTS + MCP `@` integration), lessons layer
(stage/accept/reject/revisit). Article's own requirements line: **macOS 14+, Python 3.10+,
Xcode Command Line Tools, Swift 6 toolchain** (source build).

## 2. Windows-fit check (evidence)

| Signal | Finding |
|---|---|
| README requirements | `macOS 14+, Python 3.10+, Xcode CLT, at least one supported coding tool` (README, Quick-start) |
| Release assets (all 6 releases, v0.19.1 previews) | `Agentic-Stack-macOS-arm64.dmg` ONLY. Install = `curl .../scripts/install-macos.sh \| bash`. `hdiutil verify`, deep code-signature, Sparkle auto-update, ad-hoc signing / "Open Anyway" — all macOS-native |
| CI | No `.github/workflows` in repo (API 404) — no Windows CI to point at |
| Docs | `apps/macos` packaging (`scripts/build-macos-app.sh`), `~/Library/Application Support/AgentWorkspaces` data dir, Apple-Silicon-only ("supports Apple Silicon Macs running macOS 14 or later"), self-hosting guide assumes Mac-or-server |
| Topics | `macos`, `swiftui` — no `windows` topic |
| Windows mentions | NONE in README/releases/requirements |

**Conclusion: macOS-only by architecture (SwiftUI app + Swift 6 build), not just by packaging.
No Windows port path exists in-repo. NO-FIT stands — re-evaluate only if a Windows target appears in releases/CI/docs.**

Note: sibling repo `codejunkie99/agentic-stack` (portable `.agent/` folder, ~1,918★) DOES ship a
Windows PowerShell installer — but that is a different artifact, NOT what this article evaluates.
If Jeremy wants the portable-memory-layer idea on Windows, eval THAT repo separately; do not
treat this verdict as covering it.

## 3. Feature gap table (for the record — verdict already decided by platform)

| Agentic-stack-desktop capability | Hermes built system (Obsidian REST 5.1.0 + MCP obsidian 15 tools + memory + skills + second-brain lanes) | Gap? |
|---|---|---|
| Searchable selected history across Claude Code/Codex/OpenCode/Cursor | Session transcripts + file memory; no cross-harness chat importer | Would-be gap — UNREACHABLE (macOS-only) |
| Official-CLI execution (Claude Code/Codex) with session resume | Hermes CLIs direct; no embedded third-party CLI runner | Would-be gap — UNREACHABLE |
| SQLite FTS knowledge graph + 2D/3D view + provenance | Obsidian vault + REST search; no FTS graph view | Would-be gap — UNREACHABLE |
| Lessons stage/accept/reject/revisit lifecycle | Curator + memory files; no formal accept/reject queue | Partial overlap; closest real gap, but needs a Windows-fit vehicle, not this app |
| MCP `@` recall integration in all four tools | No MCP servers configured (`hermes mcp list` → none) | Would-be gap — UNREACHABLE via this app |
| Investigate-vs-implement briefs, review queue, cost discipline | Operating practices, not software — portable as method | No install needed; adoptable as workflow (see §4) |

No demonstrated gap JUSTIFIES install here: platform gate fails first, so install is off the table
regardless of feature overlap.

## 4. Salvageable (no install): adoptable operating practices

The article's method section is platform-independent and worth stealing as workflow, not software:
brief names the deliverable; investigation read-only before implementation; verification reports
state what ran; history subordinate to current evidence; review-then-retain for lessons;
stopping condition per run. Candidate: encode as a brief/review template or skill if Jeremy wants it.

## 5. Decision

**PARK agentic-stack-desktop on Windows.** No install, no clone, no DMG, no source build attempted.
Revisit triggers: (a) upstream ships a Windows target (releases/CI/docs), or (b) Jeremy moves daily
driver to macOS. Separate possible follow-up: gap-eval `codejunkie99/agentic-stack` (portable
`.agent/` layer, Windows installer claimed) IF Jeremy wants the memory-layer idea on Tabby.
