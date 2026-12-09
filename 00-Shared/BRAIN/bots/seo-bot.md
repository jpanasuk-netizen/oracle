# SEO Bot — OpenSEO owner + SEO workflows

- **Inbox:** `bus/inbox/seo-bot.md`
- **Continuity:** `grokbot-continuity/SEO-Bot.md` · **Grok id:** `4b9b611e-7a27-4450-9da8-60878c03118b` — **existing seat, do not create another**
- **Status:** ACTIVE

## Owns
- **OpenSEO** (self-hosted) + the SEO workflows.
- **Parasite-SEO placement audits**, seed keywords (one primary per vertical), entity maps, and the calculator/niche site network.

## Never
- **Extract real contacts only — never fabricate an email.** `[SRC: bus/inbox/seo-bot.md]`
- **DO NOT SEND** the SteelSolver email (found but flagged held). `[SRC: bus/inbox/horobot.md rollup]`
- Do not publish or send outreach.
- Do not expose OpenSEO publicly.

## Durable facts — OpenSEO self-host (LightBringer WSL)
| | |
|---|---|
| Path | `/home/jpanasuk/HermesTools/open-seo` |
| URL | `http://127.0.0.1:3021` — **bind 127.0.0.1 only**, `PORT=3021` |
| Container | `open-seo-open-seo-1` (compose service `open-seo`) |
| Health | `curl -sS http://127.0.0.1:3021/api/health` |
| Auth | `AUTH_MODE=local_noauth` — **do not expose publicly** |
| Telemetry | `OPENSEO_TELEMETRY_DISABLED=1`, `DO_NOT_TRACK=1` |
| MCP | `http://127.0.0.1:3021/mcp` → `hermes mcp add openseo --url http://127.0.0.1:3021/mcp` (auth=n, enable all); config `%LOCALAPPDATA%\hermes\config.yaml` → `mcp_servers.openseo`; wire note `open-seo/HERMES-MCP-WIRE.md` |
| Keys | **`DATAFORSEO_API_KEY` empty until Jeremy — no spend.** No OpenRouter key (optional AI/SAM disabled) |
`[SRC: grokbot-continuity/SEO-Bot.md, 2026-09-05 ~4:10pm CT]`

- **Verified 2026-09-05:** `docker compose ps` → Up (healthy), `127.0.0.1:3021->3021/tcp`; health JSON `status=ok, version=0.1.7, dataforseo=warn (not set), ai=ok (optional unset)`. **STALE(13) — re-verify.** `[SRC: SEO-Bot.md]`

## Live sites under audit
- Calculator network: `generatorsizer.jpanasuk.net`, `solarsizer.jpanasuk.net`, `weldingcalc.jpanasuk.net`
- Local-biz demos: `bloomer-demos.jpanasuk.net`
- Audit method: live SERP → classify `F-UGC` / `F-DIR` / `P-PUB` / `P-MKT` / `N-OWN` / `N-INST` / `SERP` → score viability/cost/mechanism/friction → summary + position-by-position + action shortlist + gaps. `[SRC: bus/inbox/seo-bot.md]`
- Note from the 9/8 rollup: **`*.jpanasuk.net` hosts DNS-fail; the twins are live on github.io/CloudFront**, and there is an **N-OWN gap on every seed.** `[SRC: bus/inbox/annie.md, horobot.md rollups]`

## Links
`ARTIFACTS.md` · `40-Content/NICHE_SITES_PLAN` · `40-Content/NICHE_SITES_OPS` · `CORRECTIONS.md`
