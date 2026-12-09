# SUPERMEMORY Gap Eval — Hermes Memory (2026-09-08)

**Verdict: GAP (functional) / NO-INSTALL (auth gate)**
**Benchmark status: ALL UNVERIFIED** — no benchmark sources found in repo README, MCP README, or docs.

## 1. Source claims (do NOT repeat as fact)

Per X source (0xMarioNawfal amplifying @RoundtableSpace): "1st every major memory
benchmark, 95% recall, 99.4% context reduction, 50ms" + skeptic reply on file.
**None of these appear in the repos or docs checked.** Treat as marketing until sourced.

## 2. Repo README findings

### supermemoryai/supermemory (29,362★ / 2,568 forks / MIT)
- Self-desc: "Memory and context engine + app… can be run fully locally. The Memory API for the AI era."
- Memory features (README table): extracts facts from conversations; **handles temporal
  changes, contradictions, automatic forgetting**; connectors (Drive/Gmail/Notion/OneDrive/GitHub
  with webhooks); multi-modal extractors (PDF, OCR, video transcription, AST-aware code chunking).
- Ships plugins for Claude Code, Cursor, Codex, OpenCode, OpenClaw, **and Hermes**
  (Hermes memory provider via NousResearch/hermes-agent).
- Build-with path = hosted API (api.supermemory.ai) + connectors + file processing.
- Local run = full monorepo (`bun install`, apps/workers); resource needs **not stated
  in README** — expect Node/bun + vector store + LLM keys for extraction. NOT $0-frictionless
  to self-host; "runs fully locally" is the repo tagline, unverified here.

### supermemoryai/supermemory-mcp (1,713★ / MIT) — v1 DEPRECATED
- README warns: MCP v1 deprecated; maintained code moved to monorepo `apps/mcp`.
- Current MCP = **remote hosted server**: `https://mcp.supermemory.ai/mcp`
- Auth = **OAuth browser flow** (sign in / create account at app.supermemory.ai, pick spaces).
  No API key required for MCP use — but an **account + Jeremy browser sign-in IS required**.
- Self-host path needs `SUPERMEMORY_API_KEY` from console.supermemory.ai → **key gate**.
- Tools: `search_memory`, `add_memory` (save/forget), `listDocuments`, `getDocument`,
  `listMemories`, `listSpaces`, `whoAmI` + MCP Apps (`select-space`, `guided-save`,
  `upload-file`, `memory-graph`); resources `supermemory://profile`, `supermemory://spaces`;
  prompt `context`. Spaces = per-project/team scoping.

### MCP config (for reference only — NOT installed)
```json
{ "mcpServers": { "supermemory": { "url": "https://mcp.supermemory.ai/mcp" } } }
```
Hermes CLI equivalent: `hermes mcp add supermemory --url https://mcp.supermemory.ai/mcp`
Current state verified: `hermes mcp list` → **no MCP servers configured**.

## 3. Benchmark audit

| Claimed | Found in repo/docs? |
|---|---|
| 1st every major memory benchmark | NO — UNVERIFIED |
| 95% recall | NO — UNVERIFIED |
| 99.4% context reduction | NO — UNVERIFIED |
| 50ms latency | NO — UNVERIFIED |

No benchmark names (LongMemEval, LoCoMo, MemBench, etc.), no tables, no eval scripts
surfaced in README/MCP README/docs overview. Mark **UNVERIFIED** until sourced.

## 4. Gap verdict vs Hermes memory

Hermes today (verified): file memory (`profiles/leo/memories/MEMORY.md` + `USER.md`),
skills, curator, session transcripts. No MCP servers configured.
What Hermes lacks that Supermemory has:
1. **Semantic cross-session recall** (`search_memory`) — Hermes MEMORY.md is manual
   append-only text; no vector/semantic retrieval layer.
2. **Contradiction/temporal handling** — Supermemory versions facts, forgets outdated
   ones; Hermes has no `forget`/supersede mechanism.
3. **Auto-extraction + profile injection** (`add_memory`, `context` prompt,
   `supermemory://profile`) — Hermes relies on hand-written standing orders.
4. **Scoped spaces + connectors** — Drive/Gmail/GitHub auto-sync has no Hermes equivalent.
Functional **GAP confirmed** on recall/contradiction/injection.

## 5. Install decision: NO-INSTALL (auth gate, needs Jeremy)

- Gap = yes, but $0 path blocked: remote MCP needs **Jeremy OAuth sign-in** (account +
  browser flow, space authorization); self-host needs a **console API key**.
  Per rules: API keys/auth need Jeremy yes — never invent. No smoke test possible
  without his auth (any `search_memory` call returns auth error).
- To respect "no unauthenticated remote MCP polluting Hermes context," nothing was added.
  `hermes mcp list` still empty; no config touched; no docker touched (:1234 safe).

### Unblock (one Jeremy yes)
1. Jeremy signs in once at https://app.supermemory.ai (free tier).
2. Run: `hermes mcp add supermemory --url https://mcp.supermemory.ai/mcp`
3. Complete OAuth in browser when prompted; scope a **test space** (not default).
4. Smoke test: `add_memory "Hermes eval probe <date>"` → `search_memory "Hermes eval probe"`
   → expect recall hit; then `forget` it.
5. Optional: evaluate the Hermes memory-provider plugin path
   (NousResearch/hermes-agent) as alternative to raw MCP.

## 6. Bottom line
- **GAP** on semantic recall, contradiction/forgetting, auto-injection — real, documented
  in README (not benchmark-dependent).
- **Benchmarks: ALL UNVERIFIED.** Do not cite 95% / 99.4% / 50ms / "#1" as fact.
- **No install, no keys created, verdict file only.** Awaiting Jeremy auth decision.
