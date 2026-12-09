# MCP Round — 2026-09-10 (Leo)

Refs: DivyanshT91162 top-10 roundup (modelcontextprotocol/servers, typescript-sdk,
python-sdk, inspector, jlowin/fastmcp, mcp-use/mcp-use, punkpeye/awesome-mcp-servers,
agentgateway/agentgateway, MCPJam/mcp-sdk, adaptors).
House state: Hermes MCP client live, `obsidian` enabled + green (15 tools, `hermes mcp test obsidian` OK).
WSL exec from Leo shells currently wedged — no WSL-dependent servers attempted.
Rules applied: $0 only; tooling OK; SERVERS install only on demonstrated house gap
(named lane + job); no credentialed servers without Jeremy yes; no gateway restarts.

## Tooling installed ($0)

| Tool | Version | Evidence |
|---|---|---|
| fastmcp (pip) | 4.0.3 | `python -c "import fastmcp"` → fastmcp 4.0.3 |
| @modelcontextprotocol/inspector (npm -g) | 2.6.0 | `mcp-inspector` bin present, package.json version 2.6.0 |

Note: first inspector install hit Windows ENOTEMPTY/EPERM on a partial dir
(earlier timed-out attempt); cleared the partial dir and reinstalled clean (+194 pkgs).

## Servers: installed

| Server | Lane + job | Evidence |
|---|---|---|
| *none* | — | No candidate cleared the demonstrated-gap bar (see parked). |

## Servers: parked

| # | Candidate | Source | Verdict | Reason |
|---|---|---|---|---|
| 1 | server-filesystem (`@modelcontextprotocol/server-filesystem`) | modelcontextprotocol/servers; awesome File Systems | PARK | No gap: Hermes already has read_file/write_file/patch/search_files natively. Adds attack surface (path allowlist) for zero new capability. |
| 2 | server-fetch (`@modelcontextprotocol/server-fetch`) | modelcontextprotocol/servers; awesome Search & Data Extraction | PARK | No gap: web_extract + browser tool already cover page fetch/extract. Redundant. |
| 3 | server-sqlite (`mcp-server-sqlite` / modelcontextprotocol/server-sqlite) | modelcontextprotocol/servers; awesome Databases | PARK | Speculative fit only: no lane currently runs a SQL-backed job (cash tracking is markdown; obsidian covers knowledge). Revisit with a named lane+job (e.g. local ledger DB) and Jeremy nod. |

Parked as a class: everything credentialed in the Nous catalog and awesome list
(github PAT, linear/oauth, airtable, notion, stripe, etc.) — needs Jeremy yes per rules,
not requested this round. Gateway items (agentgateway) untouched — Jeremy-gated restarts.

## Net

- Installed: fastmcp 4.0.3, inspector 2.6.0 (both $0 tooling, verified).
- Servers installed: 0. Parked: 3 with per-item reasons above.
- Next round: propose sqlite only if a lane (e.g. cash-war ledger) commits to a SQL job.
