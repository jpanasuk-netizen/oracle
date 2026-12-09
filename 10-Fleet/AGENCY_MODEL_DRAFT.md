# AGENCY MODEL — DRAFT ONLY (do not install)

Status: **DRAFT**. Do not copy into live Hermes profiles. Do not run `./scripts/install.sh --tool hermes`. Do not npm-publish. `JEREMY_YES=1` still means draft.

Date: 2026-09-07 · Author: grok-build · Owner if ever applied: Leo (dispatch)

## Why this exists

Tweet [2096903220186456285](https://x.com/BkashJosi/status/2096903220186456285) (@BkashJosi): Hermes should be a coordinated team — engineers, researchers, marketers, security specialists, and operators — not one assistant. Catalog cited: [msitarzewski/agency-agents](https://github.com/msitarzewski/agency-agents) (comment link on the same thread).

House already has **16 workers + Leo**. This file maps those seats onto the five tweet divisions. Agency-agents has 18 catalog divisions; we do **not** import them. Operators is a house bucket (tweet word), not an agency-agents directory name.

## Hard rules

- **Leo stays dispatch.** Leo is not a division worker. Analog in the catalog is `specialized/agents-orchestrator.md` + `specialized/specialized-chief-of-staff.md` — reference only, never installed over Leo.
- Bot-bus is the only cross-seat path. Workers do not ping each other.
- Security catalog includes pentest / red-team personas. **Do not install those.** House has no authorized-target charter for them.
- Resume-tailor in specialized maps to Cynthia's lane as a *reference*, not a second hunt bot.

## House 16 + Leo → five divisions

Roster source: `10-Fleet/ROSTER.md` (17 names: Leo + 16).

| Division (tweet) | Closest agency-agents dirs | House seats | Lane |
|---|---|---|---|
| **engineering** | `engineering/` | Hermes-bot, Grok Build (code), TapRoot, Annie++, MoneyBot, FreeModelsBot | WSL coding, 4070 lab, Pipe A apps, free-inference routing |
| **research** | `research/` (+ `finance/finance-investment-researcher.md` as paper analog) | BizDevIdeaBot, BTCC/jackie, Grok Build (research) | Idea extract, paper trading intel, max-effort research |
| **marketing** | `marketing/` (+ `sales/` for ProposalCloser analog) | thetubebot, ProposalCloser, Headshot | Ret Paladin, CONNECT copy, photos. **Draft posts only.** |
| **security** | `security/` (architect / secrets / AI-code auditor only) | **GAP** — Horobot spare as reviewer stub | No pentest, no live attack surface. Secrets hygiene notes only. |
| **operators** | `support/` + `project-management/` + `specialized/operations-manager.md` | Eve, GadDesk, Cynthia, bbcc, Horobot | Dashboards, Windows, hunt packets, CONNECT BCC lists |
| **dispatch** | (not a division) | **Leo** | Orchestration, cash-war board, intel loops. All bots subservient. |

Seats may appear in two rows (Grok Build code+research). Primary bus still has one owner per job.

## YAML (draft config — not a live profile)

```yaml
# DRAFT — not loaded by Hermes. Do not place in ~/.hermes/profiles.
schema: agency-model-draft/v0
date: 2026-09-07
source:
  catalog: https://github.com/msitarzewski/agency-agents
  tweet: https://x.com/BkashJosi/status/2096903220186456285
  tweet_id: "2096903220186456285"
install_live: false
jeremy_yes: draft-only

dispatch:
  seat: leo
  role: orchestration
  never_reassign: true
  catalog_analog:
    - specialized/agents-orchestrator.md
    - specialized/specialized-chief-of-staff.md

divisions:
  engineering:
    catalog: [engineering]
    seats:
      hermes-bot: { primary: true, analog: engineering-senior-developer }
      grok-build: { primary: true, analog: engineering-software-architect, also: research }
      taproot: { analog: engineering-ai-engineer }
      annie-plus: { analog: engineering-ai-engineer }
      moneybot: { analog: engineering-rapid-prototyper }
      freemodelsbot: { analog: engineering-autonomous-optimization-architect }
  research:
    catalog: [research]
    seats:
      bizdevidabot: { analog: research-synthesist }
      btcc: { analog: finance-investment-researcher, constraint: paper-only }
      grok-build: { analog: research-synthesist, also: engineering }
  marketing:
    catalog: [marketing]
    seats:
      thetubebot: { analog: marketing-video-optimization-specialist }
      proposalcloser: { analog: sales-proposal-strategist, note: sales catalog is analog only }
      headshot: { analog: design-image-prompt-engineer, note: photos only }
    gates: [no-public-post, drafts-to-vault]
  security:
    catalog: [security]
    seats:
      horobot: { analog: security-secrets-credential-engineer, status: spare-stub }
    allow: [secrets-hygiene, ai-code-audit-notes]
    deny: [penetration-tester, red-team, live-exploit]
  operators:
    catalog: [support, project-management]
    seats:
      eve: { analog: support-analytics-reporter }
      gaddesk: { analog: support-infrastructure-maintainer }
      cynthia: { analog: specialized/resume-tailor, note: hunt packets, not a new bot }
      bbcc: { analog: support-studio-operations, note: CONNECT BCC list ops }
      horobot: { analog: specialized/operations-manager, status: spare }

bot_bus:
  owner: leo
  path: vault://10-Fleet/bus  # conceptual; no live bus file
  rules:
    - workers_never_call_workers
    - one_job_per_turn
    - evidence_or_no_claim
    - no_send_spend_post
  routes:
    - match: "code|app|scaffold|wsl|lab|inference"
      to: engineering
    - match: "intel|paper|idea-extract|research"
      to: research
    - match: "x-draft|video|offer|photo|copy"
      to: marketing
    - match: "secret|audit|hardening|credential"
      to: security
    - match: "cron|dashboard|windows|hunt|bcc|packet"
      to: operators
    - match: "*"
      to: dispatch
```

## Bot-bus (how a job moves)

```
Jeremy / inbox
    → Leo (dispatch) tags the job
        → bus.match(route)
            → one division owner
                → artifact in HermesVault (or HermesTools)
                    → qa / evidence
                        → Leo read-out
```

No seat writes another seat's profile. No agency-agents `convert.sh --tool hermes` in this house until Jeremy un-drafts **this file**.

## Catalog we are *not* pulling

academic, design (except Headshot analog), game-development, gis, healthcare, paid-media, product, spatial-computing, testing-as-a-division (qa stays grok `qa` worker). Importing 200+ agents would soup roles and blow context.

## Apply later (checklist, not a task)

1. Jeremy says yes on **this draft**, not on a tweet.
2. Pick ≤1 analog .md per house seat. Copy into a **vault** folder (`10-Fleet/agency-analogs/`), not `~/.hermes`.
3. Leave Leo as the only orchestrator.
4. Skip security pentest files entirely.
5. Re-read `HOUSE-CONTEXT-RULES.md` before any profile touch.

Until then: this document is the whole deliverable.
