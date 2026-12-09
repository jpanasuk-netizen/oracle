---
title: SPECIALISTS — one brief per seat
owner: Buffy
created: 2026-12-08
status: live
tags: [fleet, specialists, brain]
supports: ["[[BRAIN]]", "[[FLEET]]", "[[ARTIFACTS]]"]
---

# SPECIALISTS — one brief per seat

Every seat in `FLEET.md` now has exactly one specialist brief in `10-Fleet/agency-analogs/`.
This is the slice of the 325-file `agency-agents` library the house actually uses: **24
hand-picked role briefs, one per seat**, MIT-licensed, copied with attribution.

**A brief is not a seat.** Nothing here creates a bot. BRAIN rule #4 (one job per turn) still
governs, and `FLEET.md` still says what each seat owns and what it may never do. The brief
teaches a discipline; the seat page keeps the gate.

- **Source:** `msitarzewski/agency-agents` @ `053ddbb` (2026-09-21), MIT — license copied to `10-Fleet/agency-analogs/LICENSE-agency-agents.txt`.
- **Not copied, on purpose:** the other ~301 files. Game development, GIS, healthcare, China-platform marketing, paid media and the pentest/red-team set have no house lane. Importing them is role soup and, for pentest briefs, no authorized-target charter.
- **Installers never run.** `scripts/install.sh` / `convert.sh` install into Hermes profiles. The house copies files; it does not install a roster.

## The set

| Seat | Brief (in `10-Fleet/agency-analogs/`) | Why this one |
|---|---|---|
| **Leo** | `leo--agents-orchestrator.md` | Dispatch, routing, one owner per job |
| **Cynthia-Res** | `cynthia--resume-tailor.md` | Packets and resumes, no unsourced numbers |
| **Eve** | `eve--support-analytics-reporter.md` | THE STATUS / THE DASHBOARD reporting |
| **TapRoot** | `taproot--engineering-ai-engineer.md` | 4070 lab, local model operation |
| **Hermes Bot** | `hermes-bot--engineering-minimal-change-engineer.md` | Smallest safe diff on a live stack |
| **Annie++** | `annie--engineering-llm-post-training-engineer.md` | ML ramp on `annie-scratch` only |
| **MoneyBot** | `moneybot--accounts-payable-agent.md` | Pipe A cash in / cash out discipline |
| **ProposalCloser** | `proposalcloser--sales-proposal-strategist.md` | CONNECT proposals, drafts only |
| **thetubebot** | `thetubebot--marketing-video-optimization-specialist.md` | Ret Paladin titles, thumbs, retention |
| **BTCC** | `btcc--finance-investment-researcher.md` | Signals under a paper-only constraint |
| **BizDevIdeaBot** | `bizdevideabot--business-strategist.md` | Scam / long-game / this-week-cash triage |
| **FreeModelsBot** | `freemodelsbot--engineering-finops-engineer.md` | Free-tier routing, no invented savings |
| **Headshot** | `headshot--design-image-prompt-engineer.md` | One job: profile photos |
| **GadDesk** | `gaddesk--support-infrastructure-maintainer.md` | Windows, mail, desktop apps |
| **Grok Build** | `grok-build--engineering-multi-agent-systems-architect.md` | Apps, repos, harness design |
| **Grok Swarm** | `grok-swarm--engineering-autonomous-optimization-architect.md` | Offload path, `--no-fleet` default |
| **SEO Bot** | `seo-bot--marketing-agentic-search-optimizer.md` | AEO / `llms.txt` / agentic search |
| **CorrectionBot** | `correctionbot--research-synthesist.md` | Claim checking before a correction is drafted |
| **MiMo** | `mimo--design-visual-storyteller.md` | Render masters that Tube waits on |
| **Muse** | `muse--engineering-api-platform-engineer.md` | Local video API on `:8788` |
| **Gemini Spark** | `gemini-spark--engineering-code-reviewer.md` | Backup inference lane, review duty |
| **Horobot** | `horobot--operations-manager.md` | Standby seat with a real operations brief |
| **MemeBot** | `memebot--security-blockchain-security-auditor.md` | Read-only on-chain pre-screen |
| **Buffy** | `buffy--zk-steward.md` | Vault upkeep, one fact per line, no orphan notes |

## Live seat state — verified 2026-12-08

Checked against `%LOCALAPPDATA%\hermes\profiles\` on this PC, not assumed.

**Profile directories present (22):** `annie · bizdevideabot · btcc · cynthia · default · e · eve · freemodelsbot · gaddesk · grok-build · headshot · hermes-bot · horobot · jeremy · leo · memebot · moneybot · muse · proposalcloser · seobot · taproot · thetubebot`

**Seats with a page but no live profile dir:** `grok-swarm`, `mimo`, `gemini-spark`, `correctionbot` — bus seats, reachable through `botbus`, not a local agent chat. `buffy` has no profile by design (Freebuff Desktop, not a bus seat).

**One seat, two spellings:** the live profile is `seobot`, the FLEET row and inbox say `seo-bot`, and the bus carries **both** `seo-bot.md` and `seobot.md`. `e` and `eve` are also two directories for one seat (`e` holds `eve_verify.py`). A bot that trusts the wrong spelling thinks the seat is missing.

**Restoring a missing live profile is an app action, not a file action.** It needs the Hermes desktop (new agent → import the seat page as its soul) and Jeremy's yes. Creating a directory by hand is not evidence the seat exists.

## Hard limits

1. **No new seats from this list.** 325 personas is a library; the fleet is 24 seats.
2. **One brief per seat, one job per turn.** A seat quoting two briefs is role soup.
3. **Excluded on purpose:** `security-penetration-tester`, red-team and live-exploit briefs (no authorized-target charter), and every division with no lane.
4. **Attribution stays.** MIT notice ships with the copies; the vault keeps the license file next to them.
5. **Jeremy edits a brief, not a charter.** If a seat's specialist brief reads wrong, change the copy in `10-Fleet/agency-analogs/`; `FLEET.md` and `BRAIN.md` still hold the gate.
