# OBSIDIAN WIRING STATUS — Recon 2026-09-10

Read-only recon. No installs, no keys touched. Evidence-backed.

## 1. EXISTS (verified live)

| Item | State | Evidence |
|---|---|---|
| Obsidian app installed | ✅ YES, v1.13.7, RUNNING | `C:/Users/jpana/AppData/Local/Programs/Obsidian/Obsidian.exe` exists; 4x `Obsidian.exe` in tasklist; `obsidian.log` shows hourly update check "App is up to date / Latest version is 1.13.7" (2026-09-10 22:01:51); Start Menu `Obsidian.lnk` present |
| Obsidian vault (noire) | ✅ YES, open | `obsidian.json`: `{"vaults":{"34eb70ecf057968d":{"path":"D:\\noirevalut\\noire","ts":1788656940045,"open":true}}}` |
| `D:/noirevalut/` path | ✅ YES | Contains `noire/` subdir |
| `D:/noirevalut/noire/raw/` (intel-ingest mirror) | ✅ YES, 5 files | `2026-09-05-youtube-intel-batch.md`, `cyrilxbt-trinity.md`, `diego-ugc-method.md`, `everestchris-whop-blueprints.md`, `threads-in-motion.md` |
| Vault content | ✅ YES | `D:/noirevalut/noire/` has MOCs (Agents, Guide, Skills, Trinity, UGC, Whop, YouTube), `00 Home.md`, `GROK.md`, `grok-export/`, `insights/`, `wiki/`, `Threads in Motion.canvas` |
| HermesVault (live/second-brain) | ✅ YES | `C:/Users/jpana/Documents/HermesVault/` — full tree: 00-Inbox, 00-Shared, 10-Fleet, 20-Hunt, 30-CashWar, 40-Content, 40-Lab, 50-YouTube, 60-Trading, 70-Finance, 90-Archive, INDEX.md, JOURNAL.md |

## 2. MISSING / NOT YET WIRED

| Item | State | Evidence |
|---|---|---|
| Local REST API plugin | ❌ NOT INSTALLED | `D:/noirevalut/noire/.obsidian/` contains only `app.json, appearance.json, core-plugins.json, graph.json, workspace.json` — **no `plugins/` dir, no `community-plugins.json`**. Community plugins never enabled on this vault |
| REST API listening | ❌ DOWN (expected) | `netstat` shows nothing on 2712x; `curl 127.0.0.1:27123` → `000` (connection refused); `curl -k https://127.0.0.1:27124/` → `000` |
| HermesVault as Obsidian vault | ❌ NOT REGISTERED | `obsidian.json` lists exactly ONE vault (`D:\noirevalut\noire`). Neither `C:/Users/jpana/Documents/HermesVault/` nor `C:/Users/jpana/HermesVault/` is opened in Obsidian |
| Hermes→Obsidian MCP link | ❌ NOT CONFIGURED | No API key exists to configure (plugin absent); nothing to wire yet |
| HermesVault path drift | ⚠️ DRIFT — two copies | Live/full: `C:/Users/jpana/Documents/HermesVault/` (11 subdirs). Stale/partial: `C:/Users/jpana/HermesVault/` (only `10-Fleet/`, `30-CashWar/`, 2026-09-08). Confirm Documents copy is canonical; archive or delete the root copy to kill confusion |

## 3. EXACT UNBLOCK STEPS (needs Jeremy yes — $0, no Claude Pro)

Karpathy LLM Wiki steps 1–4 order. Do NOT do these without Jeremy's go-ahead (installs + key handling):

1. **Pick canonical HermesVault** (Jeremy, 1 min): confirm `C:/Users/jpana/Documents/HermesVault/` is canonical; decide fate of `C:/Users/jpana/HermesVault/` (delete or leave).
2. **Open HermesVault in Obsidian** (Jeremy, 2 min): Obsidian → Open folder as vault → select canonical path. (Optional: also keeps `D:\noirevalut\noire` open side-by-side.)
3. **Install Local REST API plugin** (Jeremy, 5 min): Settings → Community plugins → Turn on → Browse → search "Local REST API" (by coddingtonbear) → Install → Enable. $0, free.
4. **Issue API key** (Jeremy, 2 min): plugin settings → generate key → paste to Hermes operator only (never into repo files). Hermes stores it in its own config, not in the vault.
5. **Hermes verify + MCP link** (agent, after 1–4): `curl` the API port with key, confirm vault file list returns, then wire MCP/read-write and report back. Karpathy wiki steps resume after this.

## 4. WHAT WAS NOT DONE (by design)

- No plugin installed, no settings changed, no Obsidian restarted.
- No API keys generated, requested, or stored.
- No files written inside `D:/noirevalut/noire/` (vault untouched).
- Only new file: this status doc.

---
Recon: 2026-09-10 ~17:05 CDT. Verifier: Hermes subagent (read-only).
