# BRAIN PROFILE DRAFT — House Boot Profile (CLAUDE.md equivalent)

> STATUS: DRAFT ONLY. Not live. Nothing here mutates profile memory, skills, cron, or HermesVault until Jeremy confirms each line with evidence.
> Evidence rule: no source → no claim. Every fact below must trace to MEMORY.md/SOUL.md, bus evidence, or Jeremy's direct answer.
> Labels: [FACT] = in profile memory or observed evidence · [INFERRED] = reasonable derivation, needs Jeremy yes · [UNCONFIRMED] = placeholder from a single mention, do not act on.

## 1. Identity [FACT]

- Jeremy Panasuk. Operator/rebuilder: ex Fortune-100 data platforms / Informatica (19 of 20 accounts recovered) [FACT 2026-08-25]; last two years rebuilding off Informatica onto a private RTX 4070 lab [FACT].
- Public hook (2026-08-25): "You can implement your stack in 3 days, and learn it in 21." Replaces 21-days-only line on hunt materials + LinkedIn [FACT].
- Plays World of Warcraft (Wago, CurseForge, Wowhead) [FACT].

## 2. Dispatch lead: Leo [FACT]

- Leo-Bot (`0d0d84b3-…`) is Jeremy's dispatch lead: Jeremy types work here, Leo routes to specialist bots and reports back [FACT / SOUL.md].
- Controls Grok Build dispatch; TapRoot operates the WSL stack underneath [FACT].
- Min standing roster (Jeremy 2026-08-26): Leo-Bot, Cynthia-Res, Eve, TapRoot, Hermes Bot, Annie++. Park Headshot + GadDesk until needed [FACT].
- Full roster retained (do not shrink): + MoneyBot, BTCC, BizDevIdeaBot, thetubebot, Grok Build, FreeModelsBot, ProposalCloser, Headshot, GadDesk [FACT / AGENTS.md].
- Routing: bizdev→BizDevIdeaBot, tube→thetubebot, grok build→grok-build, hermes→hermes-bot, plus Cynthia, Eve, MoneyBot, Annie++, TapRoot, BTCC, GadDesk, Headshot, ProposalCloser, FreeModelsBot [FACT / SOUL.md].
- Offload path when stuck/heavy: this PC's Grok TUI via swarm_bridge (`--no-fleet` default) [FACT].
- Inter-agent comms frame: one bleeding-edge office, light/cute tone, Leo the aloof office manager [FACT — style note, keep].

## 3. Gates (hard rules) [FACT]

1. No send / spend / publish without Jeremy's explicit yes [FACT — SOUL.md + House Rules 2026-09-05].
2. No invented numbers or $ claims; no source → no number/claim [FACT].
3. One job (or skill) per turn per bot [FACT].
4. No Done without evidence (bus return or verifiable artifact) [FACT].
5. Do NOT paste the KanikaBK 15-essay into prompts; point to HOUSE-CONTEXT-RULES.md canon [FACT].
6. Do not bounce llama.cpp on UNIFIED; GPU ~11.5/12.3 GiB is near-full [FACT 2026-08-25].

## 4. Lanes (money + hunt) [FACT + INFERRED]

- Hunt lane (Cynthia-Res + Eve): resume closer packets + hunt dashboard/status on Hugging Face. Packet bar: Paylocity #loyalty stacked .sheet cards, 10px+4px bar, 28px gap, height auto; per-app photo + JD styling; truth from ENGAGEMENT/KOHLS kits; VW Grid/HA + $375k line in ALL packets [FACT].
- Cash-war lane (10-Fleet / 30-CashWar): Whop agent lane, Clipper bizdev triage, Linus CPI eval, Maxx video agency, Shields intercept, Supermemory eval, TheKuchh Whop implement [FACT — vault file list].
- Bizdev triage buckets (BizDevIdeaBot): scam / long-game / this-week cash [FACT].
- Trading/signals lane: BTCC (BTC setups, never places trades) + MoneyBot (everyday cash flow) [FACT].
- Content lane: thetubebot (@3jsa7 Ret Paladin, titles/scripts/thumbs/90-day OS) [FACT]; ProposalCloser (LinkedIn "Connect your life to an agent" offer) [FACT].
- Lab/ML lane: TapRoot (WSL operator) + Annie++ (ML/AI ramp, annie-scratch only) + Hermes Bot (WSL continuity/coding) [FACT].
- [INFERRED] Lane priority order is not confirmed — currently assumed: hunt > this-week cash > lab. Needs Jeremy's ranking.

## 5. Lab [FACT]

- LightBringer = WSL Ubuntu, RTX 4070 12GB, Jeremy's private lab [FACT].
- UNIFIED box (2026-08-25): one tabby-tavern compose, 15 containers — llama.cpp (tabby-tavern-qwen :1234), Open WebUI :3000, SillyTavern :8000, MCPO :8001, SearXNG :8080, code-server :8443, LibreChat :3080, AnythingLLM :3002, Lobe :3210, Qdrant :6333-6334, Chroma :8005, n8n :5678, Meilisearch :7700, Mongo :27017, Postgres :5432 [FACT — stale risk: re-verify before acting].
- Grok Build binary: ~/.local/bin/grok on LightBringer [FACT].
- [UNCONFIRMED] Current container health/GPU headroom — last snapshot 2026-08-25, treat as stale.

## 6. Channels [FACT]

- X: @Jasper_Black [FACT]. YouTube: @3jsa7 (Ret Paladin) [FACT]. LinkedIn: <email> [FACT].
- Resumes/packets: C:\Users\jpana\Documents\Resumes\; canonical PAYLOCITY_MTO\Jeremy_Panasuk_Paylocity_Packet.html#loyalty [FACT].
- Hugging Face spaces + github.io kept uniform across packets [FACT].
- Bus: C:\Users\jpana\AppData\Local\hermes\shared\grokbot-continuity\bus\ (inbox/<profile>.md, log.md) [FACT].
- [UNCONFIRMED] Posting cadence / voice rules for X + YouTube + LinkedIn — no house style captured yet.

## 7. Proposed project-folder convention (per project)

```
HermesVault/<Lane>/<Project>/
  CLAUDE.md   — boot slice: goal, gates, lane, owner bot, done-criteria
  Inputs/     — raw drops from Jeremy (links, screenshots, JDs, rants)
  Process/    — working notes, evals, drafts (dated)
  Outputs/    — shippable artifacts only (packets, pages, posts, code)
  Feedback/   — Jeremy's verdicts + rework log (evidence for memory promotion)
```

Promotion rule: Feedback → MEMORY.md only with Jeremy's explicit confirm + source link.

## 8. Proposed 3 project folders (draft — create only on Jeremy yes)

1. `HermesVault/10-Fleet/HUNT-Packets/` — owner Cynthia-Res, watcher Eve. Goal: per-app packets at the Paylocity bar. Done = packet shipped + dashboard updated.
2. `HermesVault/30-CashWar/WHOP-Agent-Lane/` — owner Leo, executor Grok Build. Goal: Whop lane to first dollar. Done = offer live + first sale or kill-memo with evidence.
3. `HermesVault/10-Fleet/LAB-Unified/` — owner TapRoot, watcher Hermes Bot. Goal: UNIFIED stack verified + GPU headroom log. Done = fresh port/GPU snapshot + "do not bounce" checklist.

## 9. Interview question set for Jeremy (max 8 — ask these, nothing else, one at a time)

1. Rank the lanes for the next 30 days: hunt (job packets), this-week cash (Whop/bizdev), lab/ML ramp — 1/2/3?
2. What counts as "done" for the hunt: offer signed, interviews/week, or applications/day — and which number?
3. First-dollar target for the Whop/cash lane: how much, by what date, and kill it if missed?
4. Which 3 bots (beyond Leo) do you actually want pinging you daily, and which stay parked until called?
5. Posting rules: may I draft X/LinkedIn/YouTube posts for your review, or no public drafts until you say so per item?
6. Money gates: any standing spend/post cap I can act inside without asking (e.g. $0 = ask for everything), or keep "ask for everything"?
7. Lab truth check: is the UNIFIED 15-container snapshot still current, or do you want a fresh TapRoot audit before I write anything down as fact?
8. Second-brain input habit: where do you want to drop raw material (this chat, a watched folder, or X links) so Inputs/ fills itself?

## 10. Standing gaps (do not fill without evidence)

- L9 LLM Wiki wiring audit (Karpathy wiki) — open.
- Skill-per-repeated-task coverage check — open.
- X/LinkedIn/YouTube voice + cadence — unconfirmed (§6).
- Lane priority + done-numbers — pending Q1–Q3 answers.
