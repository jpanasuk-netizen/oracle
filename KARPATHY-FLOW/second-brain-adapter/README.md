# Second Brain OS → HermesVault Integration

**Status:** Installed and verified (additive mode)  
**Upstream:** `undefined-ui/second-brain-os` at commit `347feee87b305b291f7264890e5024db422e3467`  
**Canonical vault:** `C:\Users\jpana\Documents\HermesVault`  
**Hermes profile:** `C:\Users\jpana\AppData\Local\hermes`  
**MCP endpoint:** `https://127.0.0.1:4509/mcp/`

## Installed

- Upstream checkout pinned at `C:\Users\jpana\AppData\Local\hermes\third-party\second-brain-os`.
- Hermes-native adapted skills under the active profile's `skills/` directory.
- Deterministic read-only tools under `KARPATHY-FLOW/scripts/`.
- Versioned integration spec, adapter notes, and smoke tests.
- Obsidian Local REST API configured for **port 4509**; Hermes MCP server `obsidian` connects using the plugin bearer token and CA.

## Not done

- No existing vault pages were moved, renamed, merged, archived, or deleted.
- No parallel Claude-style memory tree was imposed on the live vault.
- No unattended write agent was enabled.
- No credential values are printed or committed.

## Verified

- 2,436 Markdown files / 21,323,130 bytes.
- Required paths OK.
- Index and graph checks current.
- Graph: 2,436 nodes, 2,527 explicit-link edges.
- Adapter tests: 3 passed.
- MCP on port 4509: connected; 16 tools discovered; `vault_read` read the canonical BRAIN page.
- Link debt is recorded, not auto-fixed: 609 missing, 132 ambiguous, 123 unique-name, 1,663 exact.
- Privacy scan found 182 credential-shaped findings in pre-existing vault material. This is unresolved security debt; review locations only, rotate live secrets, and never publish the report.

## Reproduce

```text
python KARPATHY-FLOW/scripts/vault_health.py --output KARPATHY-FLOW/HEALTH/vault-health.json
python KARPATHY-FLOW/scripts/build_brain_index.py --check
python KARPATHY-FLOW/scripts/graph_manifest.py --check
python -m unittest discover -s KARPATHY-FLOW/tests -p "test_*.py"
hermes mcp test obsidian
```

The upstream repository is MIT licensed. Retain its license and attribution when copying upstream code elsewhere.
