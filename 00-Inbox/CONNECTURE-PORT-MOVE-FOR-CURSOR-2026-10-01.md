---
author: leo-bot
created: 2026-10-01
---
# Connecture bus moved 8787 -> 8789: app-code change list for Cursor (2026-10-01)

The bus moved for good from **8787 to 8789**, so 8787 is free for the Gmail OAuth callback.
(8788 was already taken: Windows Hermes python, `hermes-agent\venv\Scripts\python.exe`, on 127.0.0.1:8788. 8790 is mcp-gate, 8791 is in use on Windows.)

The live system already runs on 8789 with **no source edits**:
- `~/.config/systemd/user/connecture-bus.service` now sets `Environment=AIBUS_PORT=8789`
- the hub's stored MiMo credential `MIMO_BUS_URL` is `http://127.0.0.1:8789` (in `~/.connecture/state.json`, set through `PUT /api/connectors/mimo/credentials`)

The edits below only change the **defaults** in your source, so a fresh install or a missing `MIMO_BUS_URL` doesn't fall back to 8787. Paths are relative to `~/connecture` (WSL). The repo has uncommitted work, so these are line-level edits only.

## Code defaults (do these)
| File | Line | Old | New |
|---|---|---|---|
| server/src/services/aibus.ts | 15 | `const DEFAULT_URL = 'http://127.0.0.1:8787';` | `const DEFAULT_URL = 'http://127.0.0.1:8789';` |
| server/src/services/system.ts | 62 | `const DEFAULT_BUS_PORT = 8787;` | `const DEFAULT_BUS_PORT = 8789;` |
| server/src/services/connectors.ts | 534 | `creds['MIMO_BUS_URL'] \|\| 'http://127.0.0.1:8787'` | `creds['MIMO_BUS_URL'] \|\| 'http://127.0.0.1:8789'` |
| server/src/registry.ts | 159 | `placeholder: 'http://127.0.0.1:8787',` | `placeholder: 'http://127.0.0.1:8789',` |
| server/bus/bus_server.py | 63 | `PORT = int(os.environ.get("AIBUS_PORT", "8787"))` | `PORT = int(os.environ.get("AIBUS_PORT", "8789"))` |
| server/bus/bus_server.py | 35 | `AIBUS_PORT   port to bind. Default 8787, matching services/aibus.ts.` | `... Default 8789, matching services/aibus.ts.` |
| server/scripts/start-bus.sh | 12 | `#   AIBUS_PORT  port to bind (default 8787)` | `#   AIBUS_PORT  port to bind (default 8789)` |
| server/scripts/start-bus.sh | 19 | `port="${AIBUS_PORT:-8787}"` | `port="${AIBUS_PORT:-8789}"` |
| server/src/services/bus-docs.ts | 331 | `` {"ok":true,"bus":"...","port":8787} `` | `` {"ok":true,"bus":"...","port":8789} `` |
| .env.example | 15 | `AIBUS_URL=http://127.0.0.1:8787` | `AIBUS_URL=http://127.0.0.1:8789` |

Leave alone: `server/src/services/aibus.ts:90` mentions `D:\Freebuff\hermes-fix\start_aibus_8787.sh`. That is the script's real filename, which I kept; its contents now use 8789.

## Tests (required only for the asserted default)
| File | Line | Old | New |
|---|---|---|---|
| server/src/services/aibus.test.ts | 46 | `toBe('http://127.0.0.1:8787')` | `toBe('http://127.0.0.1:8789')` (required once DEFAULT_URL changes) |

Fixture-only, optional for consistency (they pass either way): `server/src/services/aibus.test.ts:134`, `server/src/services/system.test.ts:226,232`, `server/src/services/paste-import.test.ts:10,12,13,22,26,27` (change 10/12/13 and 22 together), `server/src/registry.test.ts:138,152`, `client/src/components/StatusPanel.test.tsx:40,46,114,119,137,159`. In every one, `8787` becomes `8789`.

## Docs
| File | Line | Change |
|---|---|---|
| docs/INSTALL.md | 15 | `127.0.0.1:8787` -> `127.0.0.1:8789` |
| docs/INSTALL.md | 58 | `# deploys to ~/aibus, port 8787` -> `port 8789` |
| README.md | 350 | `` on `:8787` `` -> `` on `:8789` `` |
| docs/MULTI-TENANCY.md | 35 | `defaults 127.0.0.1:8787` -> `defaults 127.0.0.1:8789` |

## After editing
- Rebuild the server (`dist/`), because the hub runs `dist/index.js`, then restart the hub when you're ready. Nothing breaks if you wait: the stored `MIMO_BUS_URL` already says 8789.
- `~/aibus/bus_server.py` is an older copy deployed by `start-bus.sh`, and it still defaults to 8787. systemd runs the copy in the checkout with `AIBUS_PORT=8789`, so the old copy only matters if you run it by hand. Re-run `start-bus.sh` after the edits to refresh it.