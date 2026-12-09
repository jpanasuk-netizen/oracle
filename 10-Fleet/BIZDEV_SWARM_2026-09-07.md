# BIZDEV SWARM — 2026-09-07

Seat: BizDevIdeaBot (idea triage)  
Dispatch: Leo  
Charter: xAI-only · no send / spend / post · jeremy-yes = draft only · no invented numbers  
Inbox twin: `00-Inbox/swarm-2026-09-07/bizdevideabot.md`  
Skipped: coding, SEO, trading, YouTube production, transcription.

This file is the durable archive. The inbox file is the working triage.

---

## Sources fetched this pass

| ID | Author | URL | Fetched |
|---|---|---|---|
| 2095800649870897216 | @leopardracer | https://x.com/leopardracer/status/2095800649870897216 | 2026-09-07 (thread fetch) |
| 2096984763257303250 | @termsheetinator | https://x.com/termsheetinator/status/2096984763257303250 | 2026-09-07 (thread fetch) |
| 2097077835974537640 | @LinoLeighton | https://x.com/LinoLeighton/status/2097077835974537640 | 2026-09-07 (thread fetch) |
| 2097073557868056925 | @adamtwtz (quoted) | https://x.com/adamtwtz/status/2097073557868056925 | 2026-09-07 (thread fetch) |
| agency-agents | msitarzewski | https://github.com/msitarzewski/agency-agents | 2026-09-07 (README + tree) |
| Grok Bot design | xAI | https://x.ai/news/designing-grok-bot | 2026-09-03 essay, fetched 2026-09-07 |
| House roster | Leo | `10-Fleet/ROSTER.md` (2026-09-04, 17 agents) | — |

Kimi K3 size/context corroboration (press, not house benchmarks): OfficeChai 2026-07-16; MarkTechPost 2026-07-16; Tom's Hardware 2026-07-17 — 2.8T open-weight MoE, ~1M-token context.

---

## A) 8e7ec6df — leopardracer: Grok Bot + Kimi K3

### Tweet (not the "$00K" paraphrase)

Posted 2026-09-04 09:06 GMT. 100 likes · 7 reposts · 10 quotes · 16 replies · 223 bookmarks · 84,927 views at fetch.

Opening line: "Most founders are still paying people to do work that AI can already run for them. I ran the numbers on Grok Bot + Kimi K3. The $100K/month math is a lot more interesting than I expected."

**$100K/month is the author's frame.** Not a house result. Not a customer count we have.

### Extract — claims and labels

**Grok Bot (author + xAI).** Author: "instead of just answering a prompt, it gives an AI its own computer, its own tools and its own memory." xAI design essay (2026-09-03): Bots are "persistent agents with their own identity, memory, runtime, and tools"; "It has its own computer and tools"; "Each Bot has its own computer, which it can use to browse the web, work with files, and run software." Tools/Skills at account level; Memory/Routines on the Bot. Approvals / human takeover are in the product shape (status → preview → takeover).

**Kimi K3 (author + press).** Author: "real 2.8-trillion-parameter open-weight model with a million-token context window." Press in July 2026 reports the same order of magnitude (2.8T MoE, 1,048,576-token window, open weights). House has not independently benchmarked it.

**Stack (author's assembly):** Kimi K3 (brain) · Kimi Code (hands: files, commands, browse) · Skills (how this company does the job) · MCP (CRM, inbox, GitHub, DB) · AgentSwarm (split work across parallel workers) · approval layer (human signs off before expensive/irreversible). Author's "Company OS" (source of truth, heartbeat, cockpit, approval gate) is described as a *builder pattern*, "none of this ships as an official Moonshot product."

**Assistant vs employee (author):**  
Old: Software → Human → Decision → Action.  
New: Founder → Objective → AI Employee → Plan → Tools → Research → Actions → Finished Work.

**Illustrative commercial math (AUTHOR ONLY — do not cite as ours):**

- Real-estate research: €499–€999 / month  
- Legal research: €1,500–€3,000 / month  
- E-commerce operations: €299–€599 / month  
- Author: "These numbers are illustrative starting points, not a guarantee."  
- Author: `50 customers × €1,500/month = €75,000/month`  
- Author profit identity: Revenue − AI costs − infrastructure − human oversight  

**Moat (author, keep):** "we use Kimi K3" is not a moat. Product = Model + Expertise + Workflow + Tools + Memory + Governance.

**Week-one sequence (author, not a house SLA):**  
Day 1 pick one expensive job (sales research / screening / contract review) → Day 2 run it with Kimi Code, note stumbles → Day 3 write the Skill → Day 4 MCP → Day 5 Agent SDK + approvals → Day 6 one real customer → Day 7 charge (payment is the test).

### House reading

We already run a named roster, vault memory, and Jeremy-gated send/spend/post. That *is* Skills + governance. We do not run a billed AI-employee retainer, do not have 50 customers, and must not reprint €75k or $100K as results.

**Decision: KEEP** as a teaching asset and lead-magnet outline (Pipe G adjacent). Draft thread in the inbox file. Landing page = outline only. No build, no publish, no charge this pass.

---

## B) termsheetinator — 10 license-walled markets

Tweet 2096984763257303250 · 2026-09-07 15:31 GMT · 28 likes · 1 repost · 1 quote · 6 replies · 54 bookmarks · 3,704 views.

**Thesis:** if you can build lists, run cold email, and create qualified conversations, go to a boring industry where a license keeps casual operators off the *transaction* and incumbents have weak distribution. "dont pretend ur licensed."

### The ten (author)

1. **Commercial P&C** — renewal or real risk change. Signals: producer CRM/expiration list, SoS entity search, building permits, FMCSA SAFER, SAM, OSHA establishment search. Deliver: account, trigger, source record, likely coverage implication, decision maker. Do not guess renewal dates from public data.
2. **Freight brokerage** — shippers opening facilities / lanes / imports / supply-chain hires. Signals: ImportYeti or Panjiva, permits, LinkedIn jobs, press, FMCSA SAFER. Licensed broker quotes and moves it.
3. **CRE landlord-rep** — start from a live vacancy; 25 companies that fit location, sqft, use, rent, timing. Signals: rent roll/vacancy schedule, CoStar, Crexi, LoopNet, permits, LinkedIn jobs. Broker does tours/terms/rep.
4. **Commercial pest** — food plants, warehouses, apartments, hotels, hospitals in a buying window (opening / inspection / renewal). Signals: county restaurant inspections, state food-establishment licenses, permits, SAM, FDA inspection dashboard. Certified operator only.
5. **Property tax appeals** — assessment vs vacancy/income/value mismatch, ranked before deadline. Signals: assessor + appeal calendar, recorder, parcel GIS, sales, rent roll. Do not present an estimate as an appraisal. Licensed consultant/appraiser/lawyer files.
6. **Customs brokerage** — importers adding product/country/supplier/lane. Signals: ImportYeti / Panjiva / Descartes Datamyne, CBP CROSS, ACE/CSMS. Broker does classification and entry.
7. **Ocean freight forwarding** — volume/port/supplier mix changing. Verify FMC licensed + bonded OTI list. Forwarder/NVOCC quotes and contracts.
8. **Private security** — construction, warehouse, hospital, apartment, retail opening or replacing a guard contract. Signals: permits, COs, police open data, property-manager sites, SAM / local procurement. Licensed agency only.
9. **Produce brokerage** — harvest windows, shortages, recurring demand. USDA AMS Market News + ePACA license search. PACA broker negotiates the trade.
10. **Specialty contractors** — one trade (roofing, HVAC, electrical, fire protection, …). Permits, inspections, property age, equipment life *before* the public bid. Contractor scopes, prices, performs.

**Repeatable machine (author):** 1 expensive transaction → 1 visible trigger → evidence-backed list → approved outreach → domains/CRM/routing/follow-up → handoff to the licensed person **before** advice, quoting, or negotiation. Clear the activity and fee structure for that state. A retainer does not un-regulate the work. Later: stay infrastructure / partner / hire qualifier / get the license.

Author follow-ups on the same thread pitch Infrasuite cold-email infra and Advisory Incubator. **Do not affiliate-send those. No spend.**

### House gap (binding)

We hold **none** of those licenses. Allowed: draft public-record lists and evidence packets. Forbidden: quote, advise, classify, appraise, negotiate, represent. **No send.** Do not fold this into CONNECT (Pipe B, already sent, different offer). Do not mix Ret Paladin / YouTube into any of this (standing hard rule).

**Decision: ARCHIVE.** Pattern library only. If Jeremy ever picks a vertical, name the licensed partner first.

---

## C) LinoLeighton — clipping as app marketing; 4th-slide CTA

Tweet 2097077835974537640 · 2026-09-07 21:41 GMT · quote of Adam @adamtwtz 2097073557868056925.  
Lino: 141 likes · 7 reposts · 4 replies · 293 bookmarks · 12,669 views.  
Adam: 48 likes · 3 reposts · 9 quotes · 196 bookmarks · 31,541 views.

### Lino (verbatim points)

- "Clipping is the new marketing for apps."
- Implementing that strategy on "our new campaign" (his, not ours).
- Slideshows: "always put the CTA on the 4th slide."
- Subtle: "I've been using this app to help me…"
- "It performs 10X better." → **author claim. Not a house metric. No house A/B exists.**

Secondary operator (@g_buildz_apps, reply): does not say "app," "download," or the product name; "works differently for every niche." Caution, not a counter-number.

### Adam's campaign figures (quoted article — not ours)

Author reports a GLP-1 tracking app on Content Rewards: $21,418 spend, 23.1M views, $2k → $25k MRR in ~4 months, faceless AI slideshows on TikTok only, effective CPM $0.91, $1 RPM / $400 cap / 1,000 MVR, 40% tier-1 audience required, 139 creators, 2,945 submissions, 10 creators = 21M of 23.1M views, 60/139 had ≥1 approved post. Funded by staged top-ups starting at $4k, not a single $30k dump. **Do not reuse as house proof.**

### 4th-slide CTA vs Machine Room / Shorts

Slideshows have an index. Shorts do not.

| Format | Native unit | Rule that survives | House asset |
|---|---|---|---|
| TikTok/IG slideshow | Slide 4 of N | Soft in-use CTA, not "download." Test placement; do not claim 10X. | 7 Sins slideshow built (`40-Content/sins_slides/`). Posting = Jeremy. If it goes out as a carousel, CTA-on-4 is the test to run. |
| YouTube Shorts / payoff clip | Linear time | CTA after hook+setup+demo (payoff beat), same *soft* line. Not "slide 4." | UGC test clip already maps 4 beats with CTA last (`50-YouTube/machine-room/UGC_CLIP_BRIEF.md`, beat 4: "Full breakdown's on the channel — Machine Room."). That is the analog. |
| Long-form Machine Room | Chapters / end screen | Clipping long-form *into* Shorts is a distribution tactic, not a slideshow CTA. | Pipe C. No production this pass. |
| House apps (calculators, localbiz) | Could clip later | We are not on Content Rewards; no app MRR campaign. | Pattern only. No spend. |

**Decision: ARCHIVE.** Keep the *soft in-use CTA* and the *payoff-beat* analog. Reject 10X as ours. Reject paid clipping marketplace spend.

---

## D) 02386be3 / eabbba51 — agency-agents vs the house roster

Repo: https://github.com/msitarzewski/agency-agents (MIT). Companion installer: https://agencyagents.app. README fetched 2026-09-07; 413 commits; install targets include Claude Code, Cursor, Codex, Gemini, Kimi Code, Hermes, OpenCode, others.

**What it is:** a large library of personality-heavy specialist markdown files ("identity, workflows, deliverables") grouped by division. Divisions on disk include academic, design, engineering, finance, game-development, gis, healthcare, integrations, marketing, paid-media, product, project-management, research, sales, security, spatial-computing, specialized, strategy, support, testing.

**Scale problem (repo's own note):** OpenCode "currently registers only ~119 agents and silently drops the rest" ([anomalyco/opencode#27988](https://github.com/anomalyco/opencode/issues/27988)). A full install is **100+ foreign agents**. Engineering alone includes roles the house will never staff (WeChat Mini Programs, Drupal/WP carts, GaussDB, USWDS, Filament PHP, etc.).

### Decision

**Do not clone the repo into production. Do not `install.sh` the roster into Hermes.**  
Steal the *shape* (named jobs, deliverable-focused) and map **our existing 16 bots** onto **5 agency roles**. Leo stays dispatch.

Roster (`10-Fleet/ROSTER.md`, 2026-09-04): 17 named agents including Leo. The 16 operational seats:

Leo · Cynthia · Eve · TapRoot · Hermes-bot · Annie++ · GadDesk · Headshot · MoneyBot · BTCC/jackie · thetubebot · BizDevIdeaBot · ProposalCloser · FreeModelsBot · Grok Build · Horobot · bbcc.

### 16 bots → 5 agency roles

Leo is dispatch (account lead), not a 17th clone. The 16 operational seats fill the other four roles plus sit with Leo on role 1 as the only human-facing router.

| # | Agency role | Job | Seats |
|---|---|---|---|
| 1 | Dispatch / Strategy | Route, cash-war, Jeremy gates, sources of truth | **Leo** |
| 2 | Research / Intel | Idea triage, model intel, paper-trading notes, free inference | BizDevIdeaBot, Annie++, FreeModelsBot, BTCC/jackie |
| 3 | Build / Lab | Code, WSL continuity, Windows, 4070 lab | Hermes-bot, Grok Build, TapRoot, GadDesk |
| 4 | Demand / Hunt | Pipes A/B/D/G, packets, hunt dashboards, photos, spare closer | MoneyBot, ProposalCloser, Cynthia, Eve, Headshot, Horobot |
| 5 | Content / Distro | Faceless video, X cadence, spare content | thetubebot, bbcc |

Count: 1 + 4 + 4 + 6 + 2 = 17 (Leo + 16). No empty seats. No reason to import 100+ foreign personalities.

**Do not import:** paid-media division (paid ads parked per `30-CashWar/PIPES.md`), China-platform marketers, Solidity, healthcare, GIS, "Whimsy Injector," Reddit ninja, etc.

**If a real job is missing later:** write one house skill in HermesVault (sourced, one job). Do not absorb The Agency.

---

## Decisions log

| Item | Decision | Forbidden | Next (Jeremy-gated) |
|---|---|---|---|
| leopardracer / Grok+K3 | KEEP teaching + lead-magnet outline | Claiming $100K, €75k, 50 customers, "nobody on payroll" as ours | Post draft thread? Build landing? Both default **no**. |
| License-walled 10 | ARCHIVE | Quote, advise, send, CONNECT mix-in | None unless a licensed partner is named first. |
| Clipping / 4th-slide CTA | ARCHIVE | 10X as house metric; Content Rewards spend | Optional: CTA-on-4 test if 7 Sins carousel posts; Shorts keep payoff-beat CTA. |
| agency-agents | MAP 16→5; do not clone | Full repo install into production | None unless Jeremy names a missing *job*. |

**Not claimed:** any revenue, any license, any 10X, any new agent count beyond the 2026-09-04 roster.
