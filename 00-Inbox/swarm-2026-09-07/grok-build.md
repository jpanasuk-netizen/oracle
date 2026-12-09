# grok-build — 2026-09-07

Lane: heavy coding. xAI-only. No send, spend, or public post. No API keys. JEREMY_YES = draft only. No live Hermes profile install. No npm-publish. No X post.

## grok-build

### Files changed

**399dd57c — startup-ideas-scaffold**

- `C:\Users\jpana\Documents\HermesTools\startup-ideas-scaffold\generate.js` **(new)**
- `C:\Users\jpana\Documents\HermesTools\startup-ideas-scaffold\index.js` (rewritten; CLI → generate)
- `C:\Users\jpana\Documents\HermesTools\startup-ideas-scaffold\package.json` (scripts `start` + `generate`; **removed** `openai` dep)
- `C:\Users\jpana\Documents\HermesTools\startup-ideas-scaffold\README.md` (Hermes swarm_bridge + X draft-only)
- `C:\Users\jpana\Documents\HermesTools\startup-ideas-scaffold\.gitignore` (`node_modules/`, `out/`, `.env`)

Runtime artifacts (gitignored, not for commit): `./out/ideas/`, `./out/drafts/`, `./out/swarm-drop/`.

**02386be3 + eabbba51 — agency mapping DRAFT**

- `C:\Users\jpana\Documents\HermesVault\10-Fleet\AGENCY_MODEL_DRAFT.md` **(new)** — YAML+MD. Not installed into live Hermes profiles.

**7cfbda12 — BTCC prompt card**

- `C:\Users\jpana\Documents\HermesVault\60-Trading\BTCC_STRATEGY_PROMPTS.md` — appended grok-build regime-selector prompt card + mermaid (paper-only). Did not touch the existing Top-10 card already in the file.

**This report**

- `C:\Users\jpana\Documents\HermesVault\00-Inbox\swarm-2026-09-07\grok-build.md`

### 1) 399dd57c — generate.js (done)

- Niche from argv or `NICHE`.
- FREE-only: xAI (`XAI_API_KEY` / `GROK_API_KEY`) → OpenRouter **`:free` only** → local stub. Paid OpenAI never used; `OPENAI_API_KEY` is ignored.
- No key → 5 deterministic template ideas. `node generate.js "welding"` works offline (verified, exit 0).
- Scripts: `"start": "node index.js"`, `"generate": "node generate.js"`. Zero npm dependencies.
- swarm_bridge drop: `./out/swarm-drop/` (override `HERMES_SWARM_DROP`). Packet tagged `via: swarm_bridge`, `lane: grok-build`, `posted: false`, `spend: false`.
- X: `wouldPostToX()` writes `./out/drafts/`. Default dry-run. `JEREMY_YES=1` → `action: draft-held`, **still `posted: false`**, no X API.

Proof:
- Provider with dummy `OPENAI_API_KEY`: `stub` / ignored.
- `wouldPostToX` under `JEREMY_YES=1`: `{ posted: false, action: "draft-held" }`.

### 2) 02386be3 + eabbba51 — agency mapping DRAFT (done, not live)

Maps house **16 + Leo** onto tweet divisions (engineering / research / marketing / security / operators). **Leo stays dispatch.**

Cited:
- https://github.com/msitarzewski/agency-agents
- https://x.com/BkashJosi/status/2096903220186456285 (id 2096903220186456285)

Bot-bus routes in the YAML. Security is a **GAP** (Horobot spare stub). Pentest/red-team catalog files are denied. Do not run `install.sh --tool hermes`.

### 3) 7cfbda12 — BTCC selector card (done, paper-only)

Appended **Regime selector prompt card (grok-build)** after the existing Top-10 draft:

- Paper-only. Do not live-trade.
- Risk 0.2–0.5% of paper NAV (Qullamaggie, not 1% / not RitOnchain 2%).
- TREND: ADX>25 **and** H>0.5. RANGE: ADX<20 **and** H<0.5. Else STAND.
- 3-bar confirm. Mermaid flowchart included.

### 4) Support others

Code notes only if asked. No other lane requested implementation from grok-build this turn.

### SKIP / brief note

| id | lane | note |
|---|---|---|
| 6002a606 | seo | skip |
| 8e7ec6df | bizdev | skip |
| a004e18b | tube | skip |
| ce73d0f1 | freemodels | skip |
| de7849e9 | cynthia | skip |
| ed9d56b5 | btcc archive | skip — tweet archive already on `BTCC_STRATEGY_PROMPTS.md`; grok-build appended selector only |
| f2fc0c53 | tube | skip |

### Gates held

No send. No spend. No public post. No API keys in repo. No live Hermes profile write. No npm-publish.
