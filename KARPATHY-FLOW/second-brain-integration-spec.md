# Second Brain OS → HermesVault Integration

**Status:** Installed and verified (additive mode)  
**Upstream:** `undefined-ui/second-brain-os` at commit `347feee87b305b291f7264890e5024db422e3467`  
**Canonical vault:** `C:\Users\jpana\Documents\HermesVault`  
**Hermes profile:** `C:\Users\jpana\AppData\Local\hermes`  
**MCP endpoint:** `https://127.0.0.1:4509/mcp/`

## What was installed

1. The upstream repository is pinned in `C:\Users\jpana\AppData\Local\hermes\third-party\second-brain-os`.
2. Hermes-native skills are installed under the active profile's `skills/` directory. The useful operating concepts—capture, distill, connect, query, ingest, write, graph, lint, privacy, review, project, metrics, merge, health, and agent safety—are adapted rather than copied as Claude-only files.
3. Deterministic local tools are installed under `KARPATHY-FLOW/scripts/`:
   - `vault_health.py` — structure, frontmatter, and link health.
   - `build_brain_index.py` — generated catalog of vault Markdown.
   - `graph_manifest.py` — explicit Obsidian-link graph with resolution status.
   - `privacy_scan.py` — credential-shaped finding locations only; never values.
   - `brain_query.py` — fast read-only search with path citations.
4. Generated reports are written under ignored paths:
   - `KARPATHY-FLOW/INDEX.md`
   - `KARPATHY-FLOW/GRAPH/graph.json`
   - `KARPATHY-FLOW/GRAPH/GRAPH_REPORT.md`
   - `KARPATHY-FLOW/HEALTH/vault-health.json`
   - `KARPATHY-FLOW/HEALTH/privacy-scan.json`
5. The integration spec, adapter notes, smoke tests, and operational skills are versioned with the vault.
6. The existing Obsidian Local REST API plugin is configured for **port 4509**. Hermes is registered as the `obsidian` MCP server and uses the plugin bearer token plus its self-signed CA. `hermes mcp test obsidian` discovers 16 tools.

## What was deliberately not done

- No page was moved, renamed, merged, archived, or deleted.
- No parallel `raw/wiki/ctx/mem/output` tree was created over the existing vault.
- No upstream agent was given unattended write access.
- No generated health or graph report is committed; those paths are ignored.
- No private-key or credential value is printed by the adapter.

## Verified baseline

- 2,436 Markdown files, 21,323,130 bytes.
- Required paths: OK.
- Index: current.
- Graph: 2,436 nodes, 2,527 extracted explicit-link edges; JSON and report current.
- Adapter tests: 3 passed.
- Obsidian MCP: connected at port 4509; 16 tools discovered; `vault_read` successfully read `00-Shared/BRAIN/BRAIN.md`.
- Link debt is recorded, not auto-fixed: 609 missing, 132 ambiguous, 123 unique-name, 1,663 exact.
- Privacy scan: 182 credential-shaped findings across the existing vault. This is a **finding**, not a clean bill of health. Review locations only, rotate anything live, and do not publish the report.

## Daily use

```text
# Search
python KARPATHY-FLOW/scripts/brain_query.py "search terms" --limit 10

# Full health
python KARPATHY-FLOW/scripts/vault_health.py --output KARPATHY-FLOW/HEALTH/vault-health.json
python KARPATHY-FLOW/scripts/build_brain_index.py --check
python KARPATHY-FLOW/scripts/graph_manifest.py --check
python -m unittest discover -s KARPATHY-FLOW/tests -p "test_*.py"
hermes mcp test obsidian
```

The upstream repository is MIT licensed. The adapter is an integration layer; retain the upstream license and attribution when copying upstream code into another project.
