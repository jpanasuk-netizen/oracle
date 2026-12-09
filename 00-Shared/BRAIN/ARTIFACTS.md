# ARTIFACTS — registry

One line per artifact: **what question it answers**, and **who owns it**. Add a line when something ships.
Convention: `path — what it answers — owner — date`.

Last updated: 2026-09-18

---

## The brain + the lane (this build)

| Artifact | Answers | Owner |
|---|---|---|
| `HermesVault/00-Shared/BRAIN/BRAIN.md` | Where is the house truth and what are the gates? | Leo |
| `BRAIN/CANON.md` | Identity, doctrine, gates, lab, channels, paths | Leo |
| `BRAIN/FLEET.md` | Who exists, what they own, what they must never do | Leo |
| `BRAIN/RUNBOOK.md` | How do the bus and the vault loop work? | Leo |
| `BRAIN/CORRECTIONS.md` | What must never be repeated? | all seats (Leo prunes) |
| `BRAIN/ARTIFACTS.md` | What exists, where, and who owns it? | Leo |
| `BRAIN/bots/<seat>.md` | This seat's role, owns, never, state | that seat |
| `00-Shared/MEMCORE.md` | The append-only shared fact log | all seats write, Leo prunes |
| `AppData\Local\hermes\shared\grokbot-continuity\bus\botbus.py` | Send/read/ack/archive bot messages | Leo |
| `bus/REGISTRY.md` | Bus protocol + routing table | Leo |
| `bus/log.md` | Append-only history of every message | append-only |
| `10-Fleet/vault-loop/vault-loop.sh` | capture→draft→review→commit for durable notes | Leo |

## Hunt (Cynthia-Res + Eve)

| Artifact | Answers | Owner |
|---|---|---|
| `C:\Users\jpana\Documents\Resumes\THE_CLOSER_CAMPAIGN\APPLICATIONS.xlsx` | Every application + status (hunt source of truth) | Cynthia-Res |
| `huggingface.co/spaces/jpanasuk/the-status` + `the-dashboard` | Live hunt board + packet stills/graph | Eve |
| GH+HF packet twins: `for-paylocity`, `for-cresta`, `for-edisyl`, `for-american-tech`, `for-warp-speed`, `for-carex-fde`, `for-carex-fde-role`, `for-toloka`, `the-closer` | The per-application packet | Cynthia-Res (+ GadDesk on GH) |
| `Documents\Resumes\The_Closer_V3\Jeremy_Panasuk_The_Closer_V3.pdf` | The sendable two-page resume | Cynthia-Res |
| `Documents\Resumes\Jeremy_Panasuk_Vibe_Resume.pdf` | Funky screen version, two-page print | Hermes Bot |
| `JEREMY_PANASUK_CAREX_FDE_PLAYBOOK.pdf` | Carex FDE playbook (SOW superstar box, p7) | Cynthia-Res |
| `Documents\Resumes\ENGAGEMENT_FULL_KIT.md` + `KOHLS_FULL_KIT.md` | The only sanctioned source for resume claims | GadDesk / kit |
| `github.io/the-closer/CONNECT_YOUR_LIFE.html` (+ `.pdf`) | The $99.99 agent offer landing | ProposalCloser |

## Cash war (A / B / C)

| Artifact | Answers | Owner |
|---|---|---|
| `30-CashWar/PIPES.md` | Cash war state (source of truth) | Leo |
| `70-Finance/` dashboard + `CASHFLOW_TRACKER` | Money truth ($) | MoneyBot |
| `github.io/the-closer/CONNECT_YOUR_LIFE.html` | Pipe B landing | ProposalCloser |
| `50-YouTube/machine-room/work/PUBLISH_CLOCKWORK.md` | What publishes when (YT 18:00, IG 11:00/17:00 CT) | thetubebot |
| `D:\HermesVideosPull\machine-room-renders\` | Render drop folder for Tube | MiMo / Muse |
| `Documents\HermesTools\autosocial\queue\the-machine-room\youtube\pending\` | Queued AutoSocial posts | thetubebot |
| `60-Trading/BTCC_STRATEGY_PROMPTS.md` | Top-10 strategy card + selector (paper-only) | BTCC |
| `/workspace/paper-scanner/scan_complete_set.py` | Overnight paper complete-set scanner | BTCC |
| `Documents\HermesTools\kalshi-15m-live\` | Kalshi 15m LIVE bot (`live_once.py`, `typesafe_pick.py`, `entry_gate.py`, `scoreboard.json`, `live_ledger.jsonl`) | **Leo owns LIVE** |
| `Documents\HermesTools\jackie-trader\` (`journal.md`, `curriculum.md`) | Paper-trading rig | BTCC |

## Lab + tools

| Artifact | Answers | Owner |
|---|---|---|
| `Documents\HermesTools\INDEX.md` | The tool map — what each tool is + owner | GadDesk |
| `taproot-vs-tabby-tavern-grok-report.md` | Which stack is live vs shipped/stopped | TapRoot |
| `hermes/house-handoff/` (`AGENTS.md`, `STANDING.md`, `SYNC_LOG.md`, `doctrine/`) | Grok Build handoff + doctrine | Hermes Bot |
| `Documents\HermesTools\{COBALT,GEMINI,OPENSEA,SEEKAI}-LANE.md`, `SKILL.md`, `FreeModelsBot-Hermes.md` | Per-lane read-before-you-touch docs | per-lane |
| `freellm.sh` + `free-coding-models` (`/workspace/…` and `Documents\HermesTools\…`) | Which free coding model to use | FreeModelsBot |
| `itsfree.ai` snapshot + `free-models-refs/itsfree-ai.md` | Free provider tiers | FreeModelsBot |
| `Documents\HermesTools\{gitingest,seleniumbase,cobalt,MoneyPrinterTurbo}\` | Sub-tooling (repo→text, browser automation, media DL, short-video) | per INDEX.md |
| `~/.hermes/` (config, skills ×52, kanban/state DBs, cron) | The operational spine | Hermes Bot / TapRoot |
| `annie-scratch/` (`day1.py`, `run.sh`, `runs/`) | The Scratch Python sprint | Annie++ |
| `00-Continuity/LEO-TO-HERMES-FULL-CONTINUITY-2026-09-17.md` | The full knowledge dump for the Treg+Hermes transition | Leo → Hermes Bot |

## Content

| Artifact | Answers | Owner |
|---|---|---|
| `50-YouTube/OS.md` | Ret Paladin 90-day OS | thetubebot |
| `40-Lab/faceless-video-engine` skill | How a video gets made | thetubebot |
| `00-Shared/SHORTHAND_PROTOCOL_PUBLIC.md` | The 7-step "tweet → working system" checklist | public doc |
| `40-Content/NICHE_SITES_PLAN` + `NICHE_SITES_OPS` | Which affiliate/calculator sites, how they're run | SEO Bot |

## 2026-12-07 additions

| Artifact | Answers | Owner |
|---|---|---|
| `10-Fleet/REPO-INTAKE-2026-12-07-OpenMontage-and-agency-agents.md` | What are the two vendored repos, what is usable, what is licensed how? | Buffy |
| `https://jpanasuk-netizen.github.io/house-hub/updates/` | What shipped Nov 17 – Dec 7 2026, and what did not? | Buffy |
| `D:\HermesTools\house-hub\updates\index.html` | Source of the updates page | Buffy |
| `00-Shared/BRAIN/bots/buffy.md` | Who is Buffy, what does it own, what may it never do? | Buffy |
| `00-Shared/BRAIN/CANON.md` §9 (nightly-insight 402 entry) | Why the nightly insights stopped, and which file is real | Buffy |

## 2026-12-08 additions

| Artifact | Answers | Owner |
|---|---|---|
| `00-Shared/BRAIN/SPECIALISTS.md` | Which specialist brief does each seat use, which seats are live, which are bus-only? | Buffy |
| `10-Fleet/agency-analogs/` (24 briefs + `NOTICE.md` + MIT license) | The specialist layer itself, one brief per seat | Buffy |
| `00-Shared/BRAIN/bots/memebot.md` | The seat that existed on disk but not in the brain | Buffy |
| `90-Archive/nightly_reason.py` | The nightly loop, rewritten to fail closed (exit 2, `_failed/` only) | Buffy |
| `00-Shared/VAULT_INSIGHTS_FAILED/` | The 14 quarantined 402 stubs — kept as evidence, not analysis | Buffy |
