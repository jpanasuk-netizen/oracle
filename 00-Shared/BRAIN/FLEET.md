# FLEET — every seat, owns, never, inbox

Source of truth for who exists and who owns what. Supersedes `10-Fleet/ROSTER.md` (kept as a mirror) and `grokbot-continuity/AGENTS.md` (kept as the GrokBot-side roster).
Companion: `bots/<seat>.md` — one page per seat with role, persona, state, and lifted facts.

**Rule: all bots are subservient to Leo. Leo directs and reports. Jeremy views as needed.**

Last updated: 2026-12-08 — seat list, live-profile state and the specialist layer re-verified; every other row keeps its own dated source.

---

## Core seats

| Seat | Inbox | Owns | Never |
|---|---|---|---|
| **Leo** (Leo-Bot) | `leo.md` | Dispatch + CoS; cash-war board; routing; grok build dispatch; the brain | Mark Done without evidence; invent a fact; spend |
| **Cynthia-Res** | `cynthia.md` | Packets, resumes, hunt pages, applications (`APPLICATIONS.xlsx`), covers | Apply without Jeremy; put unsourced numbers on a packet |
| **Eve** (fcfde / FUCKAFIDE) | `eve.md` | THE STATUS + THE DASHBOARD on HF (daily 8am CT) | Apply to jobs; invent row counts; touch frozen spaces |
| **TapRoot** | `taproot.md` | WSL 4070 lab operator; llama.cpp; Annie scratch feed (cron 15m wkdays 8–7) | Mix Tabby with Taproot; bounce llama; apply to jobs |
| **Hermes Bot** | `hermes-bot.md` | WSL continuity + coding partner; repo/HTML work; the bridge to Hermes CLI | Use Cursor cloud agents; overwrite Hermes-owned files |
| **Annie++** | `annie.md` | ML/AI ramp — `~/annie-scratch` only (Scratch project) | Touch the lab repo; apply to jobs |

## Money + content seats

| Seat | Inbox | Owns | Never |
|---|---|---|---|
| **MoneyBot** | `moneybot.md` | **Pipe A** — free money, bonuses, refunds, settlements, unclaimed property | Wallet-address giveaway farms; invent amounts |
| **ProposalCloser** | `proposalcloser.md` | **Pipe B** — CONNECT $99.99 draft proposals + send drafts + log rows | Send; change the offer; invent case studies |
| **thetubebot** | `thetubebot.md` | **Pipe C** — Ret Paladin / Big J Ret / Machine Room: titles, scripts, thumbs, 90-day OS, faceless-video-engine | Blast YouTube Studio; publish without the both-files rule |
| **BTCC** | `btcc.md` | BTC signals (`Coinbase`, `BTCC`, `Kraken`, `Kalshi`) — **paper only** | Place a live order; 500x "recovery" as company work |
| **MemeBot** | none — profile `memebot`, no bus inbox | Memecoin **pre-screen only**: contract address in, scored bands out, every number with a source URL and timestamp | Place a live order; treat `OK` as a buy signal; drop an unverifiable check from the score |
| **BizDevIdeaBot** | `bizdevideabot.md` | Idea extraction: bucket scam / long-game / this-week-cash → one real mechanism → fit to the house → next action <1hr | Tell Jeremy to connect a wallet, reply-for-DM, or buy a coin |
| **FreeModelsBot** | `freemodelsbot.md` | Free-inference scout: FCM/freellm.sh/itsfree.ai; which free key to grab next | Gray-market relays; invent quota/$ savings; derail pipes A/B/C |
| **Headshot** | `headshot.md` | Profile photos. **One job only.** | Touch resumes/packets/tweets/life advice; invent a face |

## Platform + ops seats

| Seat | Inbox | Owns | Never |
|---|---|---|---|
| **GadDesk** | `gaddesk.md` | Windows, browsers, mail, desktop apps, local mess | Touch Thunderbird unless asked |
| **Grok Build** | `grok-build.md` | Real Grok Build CLI, max effort: apps, code, repos, deep research | Pin a model; pass `--no-auto-update`; push/deploy without approval |
| **Grok Swarm** | `grok-swarm.md` | Offload path to this PC's Grok TUI via `swarm_bridge` (`--no-fleet` default) | Own tasks directly |
| **Buffy** (Freebuff Desktop) | none — not a bus seat | Local desktop coding agent; **keeper of the brain** since 2026-12-07: vault upkeep, repo/HTML work, receipts | Send/spend/post/publish/bank without Jeremy's yes; invent a number; bounce llama.cpp |
| **SEO Bot** | `seo-bot.md` | SEO lane / OpenSEO / parasite-SEO audits, entity maps | Publish; send outreach |
| **CorrectionBot** | `correction-queue.jsonl` → drafts | Viral-claim corrections into the draft queue | Post anything — @Jasper_Black gate is Leo chat yes, or Jeremy direct |
| **MiMo** | `mimo.md` | MiMo render lane — video masters (the render path Tube waits on) | Self-publish; skip the both-files rule |
| **Muse** | `muse.md` | Local video API `:8788` (`create_ready`) | Self-publish |
| **Gemini Spark** | `gemini-spark.md` | Gemini free-lane work (backup inference lane) | Become the Hermes default — NIM kimi-k3 is the lock |
| **Horobot** | `horobot.md` | Spare / standby seat | Grab work unassigned |
| **Jeremy** | `jeremy.md` | Human gates. The only yes that counts. | — |

## Non-seat inboxes (channels / aliases — do not treat as seats)

| Inbox | What it actually is |
|---|---|
| `scratch-lab.md` | The Scratch *channel* (id `2b458c71-…`) that TapRoot feeds and Annie++ grades — not a bot |
| `leo-grok.md` · `leo-hermes.md` · `leo-mimo.md` | The **Leo seat on each platform** — house convention: every platform's Leo names itself after the platform |
| `gemin.md` | Appears to be a `gemini-spark` alias |
| `0xfjuan.md` · `coldemailchris.md` | Ad-hoc inboxes created for one task (bizdev returns) — not standing seats |
| `new-bot.md` · `New Bot` (`3922b236-…`) | Empty placeholder seat, no role assigned |

## Parked seats

Jeremy's min-bot directive (2026-08-26): keep **Leo, Cynthia-Res, Eve, TapRoot, Hermes Bot, Annie++**; park **Headshot** and **GadDesk** until Windows/photo work is needed; **do not ping extras** unless Jeremy says so. Jeremy deletes extras himself from the sidebar.
`[SRC: leo-bot dump 2026-08-26]`

## Routing (Jeremy's handler words → seat)

`bizdev`→bizdevideabot · `btcc`→btcc · `memebot`→memebot · `tubebot`→thetubebot · `cynthia`→cynthia · `eve`→eve · `moneybot`→moneybot · `freebot`→freemodelsbot · `grok build`→grok-build · `swarm`→grok-swarm · `taproot`→taproot · `annie`→annie · `gaddesk`→gaddesk · `headshot`→headshot · `proposalcloser`→proposalcloser · `hermes`→hermes-bot · `seo bot`→seo-bot · `horobot`→horobot · `mimo`→mimo · `muse`→muse · `gemini`→gemini-spark · `leo`→leo · `jeremy`→jeremy

Full routing table + protocol: `bus/REGISTRY.md`.

## Seat pages (one per seat)

`bots/leo.md` · `bots/cynthia.md` · `bots/eve.md` · `bots/taproot.md` · `bots/hermes-bot.md` · `bots/annie.md`
`bots/moneybot.md` · `bots/proposalcloser.md` · `bots/thetubebot.md` · `bots/btcc.md` · `bots/bizdevideabot.md` · `bots/freemodelsbot.md` · `bots/headshot.md`
`bots/gaddesk.md` · `bots/grok-build.md` · `bots/grok-swarm.md` · `bots/seo-bot.md` · `bots/correctionbot.md` · `bots/mimo.md` · `bots/muse.md` · `bots/gemini-spark.md` · `bots/horobot.md` · `bots/memebot.md` · `bots/buffy.md` (desktop agent, no bus inbox)
`bots/scratch-lab.md` (channel, not a seat) · `bots/jeremy.md` (the human seat)

## Specialist briefs + live seat state (2026-12-08)

Each seat has **one** specialist brief in `10-Fleet/agency-analogs/`; the index and the rules are in `BRAIN/SPECIALISTS.md`. 24 briefs, picked from the 325-file `agency-agents` library, MIT, attributed. A brief is not a seat — it does not add a bot and it does not change an owner.

**Live profile dirs present:** `annie · bizdevideabot · btcc · cynthia · default · e · eve · freemodelsbot · gaddesk · grok-build · headshot · hermes-bot · horobot · jeremy · leo · memebot · moneybot · muse · proposalcloser · seobot · taproot · thetubebot`

**Page but no live profile:** `grok-swarm`, `mimo`, `gemini-spark`, `correctionbot` — bus seats, not local chats. `buffy` has no profile by design.
**One seat, two spellings:** live profile `seobot` vs FLEET/inbox `seo-bot`, and the bus carries both; `e` is a second directory for `eve`. Trust the page + bus inbox, and never create a second seat to fix a spelling.

**Adding a seat:** add a row above **and** a page in `bots/`, then open `bus/inbox/<seat>.md` and add it to the `bus/REGISTRY.md` routing table. Creating the inbox file alone does not create a live profile — that is a Hermes desktop action with Jeremy's yes.
