# hermes-bot — swarm 2026-09-07

Lane: Hermes/WSL coding. xAI-only. Draft only (gate: jeremy-yes). No send/spend/post. No live profile mutation. No config applied.

Sources: `bus/grok-swarm/FLEET.md` (16 workers), `HermesVault/10-Fleet/ROSTER.md` (17 incl. Leo), `bus/REGISTRY.md`, `bus/swarm_bridge.py`, `bus/botbus.py`, tweet 2096903220186456285, https://github.com/msitarzewski/agency-agents.

---

## PRIMARY

### 02386be3 / eabbba51 — agency roles on the existing bot-bus

**Ask:** BkashJosi (@BkashJosi, 2096903220186456285) — “one assistant becomes a coordinated team: engineers, researchers, marketers, security, operators.” Repo: `msitarzewski/agency-agents` (273 specialists, Hermes plugin `agency-agents-router`). Map our fleet. Leo stays dispatch lead. Config = PATCH PREVIEW only.

**Do not install.** House already has the agency. Installing the GitHub roster would spawn hundreds of skills / a plugin with `agency_agents_delegate`. That violates “Do not spawn the 18-bot roster,” Jeremy’s min-bot load, and cash-war “no new bots.” Use **bot-bus desks**, not 273 personas.

#### How routing works today (evidence)

1. Jeremy / specialist → Leo (dispatch).
2. Leo `botbus send <bot> "<task>" --gate jeremy-yes|evidence|none` → `bus/inbox/<bot>.md` + `log.md`.
3. Heavy / stuck → `swarm_bridge.py drop --from leo --task "..." --ctx "..."` (default: this Grok TUI only; `--fleet` is Jeremy-opt-in).
4. Worker stays in lane; returns evidence to Leo.
5. Grok TUI `swarm_bridge.py complete --id <msg> --result "..." --evidence "<path>" --reply-to leo` → `bus/inbox/leo.md` + `profiles/leo/workspace/SWARM-RETURNS.md`.

`--fleet` fans OPEN tasks to all 16 `FLEET_LANES`. That is the anti-pattern the agency tweet is *not*. Agency model = **Leo picks a desk, one (or few) bots**, not blast.

#### Leo = dispatch lead (not a FLEET.md worker)

Leo is the agency’s Agents Orchestrator / Chief of Staff. Jeremy is human gate, not a worker. ROSTER.md “17 agents” = Leo + 16. FLEET.md is the 16 workers. ROSTER still lists `bbcc`; FLEET lists `seo-bot`. **seo-bot is the live worker** (has `inbox/seo-bot.md`). Do not add bbcc.

#### Map: 16 FLEET.md bots → 5 desks

Primary desk first. Dual-hat is allowed; Leo still sends to **one inbox**.

| Bot | Desk | Lane (FLEET.md) | Routes when | Never |
|---|---|---|---|---|
| **grok-build** | engineers | heavy coding | apps, generate.js, deep research, max-effort diffs | send/spend/post; live Hermes profile edits |
| **hermes-bot** | engineers | Hermes/WSL coding | bus glue, WSL/Hermes CLI, repo/HTML, this report | bounce llama; mutate live profile instructions |
| **annie** | engineers | Scratch / ML ramp | `~/annie-scratch` only | lab repo, hunt packets |
| **taproot** | operators | WSL lab / 4070 | compose, VRAM, llama hold, GPU jobs | mix Tabby↔Taproot; bounce :1234 |
| **cynthia** | marketers | resume/hunt packets | packets, full-kit bullets, hunt pages | invent $; apply for Jeremy |
| **proposalcloser** | marketers | CONNECT drafts | $99.99 proposal + send *draft* | send without jeremy-yes |
| **thetubebot** | marketers | YouTube @3jsa7 | titles/scripts/thumbs; Machine Room + Ret Paladin | post/upload without jeremy-yes |
| **seo-bot** | marketers | SEO / niche sites | SERP, parasite audit, seed keywords, calculators | fabricate contacts |
| **headshot** | marketers | photos only | HIS face, crop/wardrobe | new identity; hunt/lab |
| **bizdevideabot** | researchers | idea triage | scam / long-game / this-week cash | invent revenue; wallet/DM farms |
| **eve** | researchers | hunt STATUS board | APPLICATIONS.xlsx → the-status / the-dashboard | mark Applied without ID |
| **freemodelsbot** | researchers | free inference | rank legal free keys; xAI-only house default | gray-market relays; card signup |
| **btcc** | researchers | BTC signals paper | paper TA, prompt cards, journal | live 500x; bus never contains live exchange actions |
| **gaddesk** | operators | Windows | desktop, browsers, local mess | send mail; Thunderbird unless asked |
| **moneybot** | operators | free-money | pipe A: verified $ only | invent amounts; spend |
| **horobot** | operators | short astro morale | morale ping | medical/legal; cash-war work |

**Security desk (no dedicated FLEET bot — do not create one):**

| Seat | Security slice |
|---|---|
| **hermes-bot** (lead) | secrets/config hygiene, Hermes plugin surface, no hostnames/creds on public copy, skip Anthropic cyber pack unless Jeremy yes |
| **grok-build** | code review of AI diffs before ship (no exploit PoCs) |
| **gaddesk** | Windows / browser / local-mess hygiene |
| **taproot** | lab isolation, VRAM, do-not-bounce llama |
| **Leo** | gate: no live keys in bus bodies; escalate missing evidence to Jeremy |

Desk cheat for Leo (handler words already in REGISTRY.md):

| Desk | Default bot | Backup | Swarm? |
|---|---|---|---|
| engineers | grok-build (heavy) or hermes-bot (WSL/bus) | annie if Scratch | drop to grok-tui, no `--fleet` |
| researchers | bizdevideabot | eve / freemodelsbot / btcc by subject | only if stuck |
| marketers | cynthia (hunt) / thetubebot (YT) / seo-bot (sites) / proposalcloser (CONNECT) | headshot if photo | drafts only |
| security | hermes-bot | grok-build + gaddesk | never pentest live systems |
| operators | taproot (WSL) / gaddesk (Windows) / moneybot (cash) | horobot morale | no spend |

#### Who routes what

```
Jeremy
  → Leo (always). Leo does not do the specialist work.
     → botbus send <bot>           # in-lane, same PC
     → swarm_bridge drop           # heavy / idle specialist → this Grok TUI
     → swarm_bridge complete       # return to leo (+ optional --reply-to)
Jeremy-yes gates: send, spend, post, paid signup, --fleet, new bot, agency-agents install.
```

Idle-forward already exists (`swarm_bridge.py forward-idle`): parked OPEN specialist tasks land on grok-tui **without** fan-out. Keep that. Agency desks only change **which specialist Leo names**, not the transport.

#### Do not (eabbba51 “implement”)

- Do not `./scripts/install.sh --tool hermes` / `agency-agents-router`.
- Do not copy 273 `.md` agents into `~/.hermes` or `skills.external_dirs`.
- Do not spawn new profiles to match Engineering/Marketing/Security divisions.
- Do not enable `--fleet` by default.
- Do not mutate `profiles/*/SOUL.md`, `config.yaml`, or live instruction files.

If Jeremy later wants the GitHub plugin: lazy-router only (`agency_agents_search` → load one slug), **mapped onto existing 16**, never as extra profiles. Gate: jeremy-yes.

---

### PATCH PREVIEW (not applied)

Files that *would* change after Jeremy yes. Diffs are preview only.

#### 1) `bus/REGISTRY.md` — add desks under routing table

```diff
 ## Routing table (Jeremy's handler words)
 ... existing rows unchanged ...

+## Agency desks (Leo routes here; one inbox per send)
+| Desk | Bots (primary first) |
+|---|---|
+| engineers | grok-build, hermes-bot, annie |
+| researchers | bizdevideabot, eve, freemodelsbot, btcc |
+| marketers | cynthia, proposalcloser, thetubebot, seo-bot, headshot |
+| security | hermes-bot, grok-build, gaddesk, taproot |
+| operators | taproot, gaddesk, moneybot, horobot, eve |
+| dispatch | leo (not a FLEET worker) |
+| human | jeremy |
+
+Leo send rule: pick desk → pick one bot → `botbus send <bot>`.
+Do not `--fleet` unless Jeremy asks. Do not install agency-agents.
```

#### 2) `bus/grok-swarm/FLEET.md` — add Desk column

```diff
 | Bot | Lane |
 |---|---|
-| cynthia | resume/hunt packets |
+| cynthia | marketers — resume/hunt packets |
+| eve | researchers — hunt STATUS board |
+| annie | engineers — Scratch / ML ramp |
+| taproot | operators — WSL lab / 4070 |
+| grok-build | engineers — heavy coding |
+| hermes-bot | engineers — Hermes/WSL coding (security lead) |
+| moneybot | operators — free-money |
+| proposalcloser | marketers — CONNECT drafts |
+| bizdevideabot | researchers — idea triage |
+| thetubebot | marketers — YouTube @3jsa7 |
+| btcc | researchers — BTC signals paper |
+| gaddesk | operators — Windows |
+| headshot | marketers — photos only |
+| freemodelsbot | researchers — free inference |
+| horobot | operators — short astro morale |
+| seo-bot | marketers — SEO / niche sites |
```

#### 3) `bus/swarm_bridge.py` — desk map + optional `--desk` (still no default fleet)

```diff
 FLEET_LANES = { ... existing 16 ... }

+AGENCY_DESKS = {
+    "engineers": ["grok-build", "hermes-bot", "annie"],
+    "researchers": ["bizdevideabot", "eve", "freemodelsbot", "btcc"],
+    "marketers": ["cynthia", "proposalcloser", "thetubebot", "seo-bot", "headshot"],
+    "security": ["hermes-bot", "grok-build", "gaddesk", "taproot"],
+    "operators": ["taproot", "gaddesk", "moneybot", "horobot", "eve"],
+}
+
+# drop(..., desk=None): if desk set, extra= lane + "Agency desk: {desk}."
+# Do not expand targets to the whole desk. Leo still names one --from / one complete.
+# argparse: --desk {engineers,researchers,marketers,security,operators}
+# --fleet remains opt-in and mutually exclusive with --desk.
```

#### 4) `bus/botbus.py` — `route` helper (preview)

```diff
+# botbus route <desk> <task>  → prints recommended bot, does NOT send
+#   engineers  → grok-build (heavy) | hermes-bot if task mentions WSL/bus/Hermes
+#   researchers → bizdevideabot
+#   marketers   → cynthia unless youtube/seo/connect/photo keywords
+#   security    → hermes-bot
+#   operators   → taproot unless windows/money/morale
+# botbus send stays unchanged. route never bypasses Leo.
```

#### 5) Explicit non-patches

- Not `profiles/leo/SOUL.md` / any live instruction file.
- Not `~/.hermes/config.yaml` plugins.enabled.
- Not cloning `agency-agents`.
- Not adding a 17th worker.

Apply path after jeremy-yes: hermes-bot (this lane) edits bus files only; Leo announces desks in nightly wrap; no plugin install.

---

### 399dd57c — startup-ideas-scaffold Hermes lane wiring

**Ask (this lane only):** how Leo drops to grok-build and how the return hits `swarm_bridge complete`. Not generate.js, not X-post send. grok-build owns code. hermes-bot owns the bus glue.

**Skeleton (verified):** `C:\Users\jpana\Documents\HermesTools\startup-ideas-scaffold`

| File | Now |
|---|---|
| `package.json` | `startup-ideas` 0.1.0, `openai` ^4.0.0, `npm start` → `index.js` |
| `index.js` | comment only |
| `README.md` | “uses OpenAI to generate startup ideas” |
| generate.js | missing |
| X-post | missing |

House conflict: README says OpenAI; standing order is **xAI-only**. grok-build must not add an OpenAI key path. Generator target = xAI Grok (or freemodelsbot-ranked free legal endpoint). X-post = **draft file**, never API post.

**Proven drop path** (handoff-check `23b5e0f2` DONE 2026-09-07 22:53 CT: “Bus live. Hermes drop reached this Grok TUI. No fleet fan-out.”).

#### Drop (Leo → grok-build via this TUI)

Do **not** `--fleet`. Sender `leo` so complete returns to Leo.

```
python C:\Users\jpana\AppData\Local\hermes\shared\grokbot-continuity\bus\swarm_bridge.py drop --from leo --task "Flesh out startup-ideas-scaffold: generate.js (xAI-only, no OpenAI), Hermes lane wiring, X-post DRAFT only" --ctx "C:\Users\jpana\Documents\HermesTools\startup-ideas-scaffold — orig:msg-1ce736ab / swarm:399dd57c. Gate jeremy-yes. No send/spend/post." --gate jeremy-yes
```

Windows wrapper (same, no fleet):

```
offload-to-grok.cmd leo "Flesh out startup-ideas-scaffold" "C:\Users\jpana\Documents\HermesTools\startup-ideas-scaffold"
```

Optional specialist ping (does not replace drop):

```
python ...\bus\botbus.py send grok-build "Flesh out startup-ideas-scaffold" --from leo --gate jeremy-yes --ctx "xAI-only generate.js; X-post draft; return via swarm_bridge complete --id 399dd57c"
```

Idle-forward already created swarm id **399dd57c** from orig `msg-1ce736ab`. New drop only if that JSON is DONE/lost. Prefer complete on **399dd57c**.

#### Return (Grok TUI / grok-build → Leo)

```
python C:\Users\jpana\AppData\Local\hermes\shared\grokbot-continuity\bus\swarm_bridge.py complete --id 399dd57c --result "<what landed: generate.js path, xAI endpoint, draft-post path, what is still OPEN>" --evidence "C:\Users\jpana\Documents\HermesTools\startup-ideas-scaffold" --reply-to leo
```

`--reply-to leo` is default when `--from` was leo; pass it anyway. complete() also copies to Leo if reply-to is another bot.

Lands in:

| Path | What |
|---|---|
| `bus/grok-swarm/inbox/399dd57c.json` | status DONE + result + evidence |
| `bus/grok-swarm/outbox/399dd57c.json` | same |
| `bus/inbox/leo.md` | RETURN block, `in_reply_to: msg-399dd57c` |
| `bus/inbox/grok-build.md` | original OPEN → DONE (marker replace) |
| `profiles/leo/workspace/SWARM-RETURNS.md` | append |

Desktop bus twin (`hermes\desktop\grokbot-continuity\bus`) is written in the same complete() loop.

#### Hermes-bot seat on this app (after grok-build codes)

Per `10-Fleet/APP_BUILD_PLAYBOOK.md`: Leo orchestrates; grok-build builds; hermes-bot = continuity + WSL coding + GitHub (jpanasuk-netizen) **after** jeremy-yes. Sequence:

1. grok-build writes generate.js + xAI client + draft-post module (no network post).
2. hermes-bot (this lane) wires invoke from Hermes/WSL if needed: env var name only, no keys in git, README house-rules (xAI-only, jeremy-yes, no OpenAI).
3. bizdevideabot triages outputs into scam / long-game / this-week cash (`BIZDEV_ARCHIVE.md` already points at this scaffold).
4. X drafts stay in-repo or `40-Content/DISTRIBUTION/` — poster/thetubebot do not publish.

Not in this report: generate.js source, tweet copy, `npm` install, git push.

---

## SKIPPED

| id | Why (not this lane) |
|---|---|
| **6002a606** | Parasite SEO SERP audit — seo-bot + grok-build live SERP. Not Hermes/WSL coding. |
| **7cfbda12** | BTCC Top-10 strategy card — btcc paper lane. |
| **8e7ec6df** | leopardracer article + X drafts — bizdevideabot / grok-build extract. No post from here. |
| **a004e18b** | YouTube CMS transcription (GPU/chunk) — thetubebot + taproot 4070. hermes-bot does not bounce llama for whisper. |
| **ce73d0f1** | Free-tier LLM API pick — freemodelsbot. hermes-bot installs only after ranked pick + jeremy-yes. |
| **de7849e9** | SEO seed keywords from sites — cynthia asked, seo-bot owns. |
| **ed9d56b5** | RitOnchain tweet text → BTCC journal — btcc + evidence fetch. |
| **f2fc0c53** | Machine Room Shorts upload retry — thetubebot. Upload = post; blocked without jeremy-yes. Quota/API is not WSL coding. |

**eabbba51** covered with 02386be3 as routing draft. “Implement / install agency model” is **not done** (would be the 273-agent install). That stays gated.

---

## Evidence

- FLEET.md 16 names + lanes (read).
- ROSTER.md Leo + 16; bbcc stale vs seo-bot inbox.
- REGISTRY.md protocol + handler words + gates.
- swarm_bridge.py drop/complete/forward-idle; FLEET_LANES; LEO_WORKSPACE; `--fleet` default false.
- botbus.py send/read/ack; no desk map today.
- Tweet 2096903220186456285 + repo comment `github.com/msitarzewski/agency-agents`; Hermes integration is a lazy 4-tool plugin, not our 16 profiles.
- Scaffold: package.json / index.js / README.md only; OpenAI dep conflicts xAI-only.
- Live drop proof: outbox `23b5e0f2.json`.
- orig hermes-bot bus msg `b2ad62ac` → swarm `02386be3`.

**Status:** 02386be3 + 399dd57c DRAFT DONE (this file). Config not applied. eabbba51 install SKIPPED pending jeremy-yes.

**Next (Leo):** (1) jeremy-yes on REGISTRY/FLEET/swarm_bridge desk patches; (2) grok-build complete 399dd57c with xAI generate.js + draft-post; (3) do not install agency-agents.
