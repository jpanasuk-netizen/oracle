# CANON — house truth

Durable, dated, sourced. **Nothing here without provenance.** `[SRC: …]` = where it came from.
Freshness convention: `LIVE` = verified recently · `STALE(n)` = last verified n days ago, re-check before acting · `UNCONFIRMED` = single mention, do not act on.

Last updated: 2026-12-08 — seat roster, specialist layer and nightly-loop state re-verified; every other line keeps its own dated `[SRC: …]`.

---

## 1. The human

- Email `<email>` (primary/LinkedIn) · `<email>` (Drive + apps) · phone `<phone>`. `[SRC: STANDING.md]`
- X **@Jasper_Black** · GitHub **jpanasuk-netizen** · Hugging Face **jpanasuk** · YouTube **@3jsa7** ("Big J Ret") · TikTok **@3jsa7** (calculator network) + **@jpanasuk0** · Twitch **twitch.tv/3jsa7**. `[SRC: STANDING.md, thetubebot dump, MEMCORE.md]`
- Dad: `<email>`. `[SRC: leo-bot dump 2026-09-03]`
- Career: ~20 years enterprise data platforms — Informatica 2008–2019 (Consulting Manager / SDM / Grid-HA specialist), TCS Informatica Specialist 2020–2023, MOBE Talend 2023–2024, then an independent local-AI lab year from Aug 2024. B.B.A. MIS, UW-Eau Claire, 2004. **Recovered 19 of 20 troubled accounts.** `[SRC: cynthia-res dump 2026-08-18, leo-bot dump 2026-08-25]`
- Public hook (locked 2026-08-25): **"You can implement your stack in 3 days, and learn it in 21."** Replaces the 21-days-only line on hunt materials + LinkedIn. `[SRC: leo-bot dump]`
- Plays World of Warcraft (Wago, CurseForge, Wowhead). Addon: Molten Lava Holy Power (CurseForge). `[SRC: leo-bot dump, thetubebot dump]`

## 2. Doctrine

- **Harness over model.** "The model is the engine. The harness is the product."
- **Sulfur / verify-before-report.** No source → no number/claim. Summarize tool results before the next action.
- **Raw ≠ canon.** Separate intake from policy. Date or drop stale facts. Dead paths out.
- **One source of truth per domain** — see §7.
- **One workflow at a time.** Cash bridge (A/B) before new side hustles.
- **Charter:** agents may refuse/escalate; humans hold the gates; no reply-for-DM engagement farms; Ret Paladin niche/format before script. `[SRC: leo-bot dump 2026-09-04, bizdevideabot dump]`
- **Evidence ladder:** artifact path → URL → commit → tool output → *never* "I did it."
- **A file is not a result.** The artifact has to contain the work. An error page written to the right path is an error, not output — 14 nightly "insights" were 297-byte HTTP 402 stubs that a directory listing read as synthesis. `[SRC: 00-Shared/VAULT_INSIGHTS_FAILED/ (14 files, 2026-09-11…2026-12-08); measured 2026-12-08]`
- **Motion With Receipts (house M.O.):** start before certainty; test at the smallest real scale; keep what survives evidence; never bypass a human gate. Full loop and source note: `MOTION_WITH_RECEIPTS.md`.

## 3. Gates (canonical list — see BRAIN.md for the enforcement copy)

1. Jeremy gate on **send / spend / post / publish / bank / GoFundMe / wallet**.
2. **No Done without evidence** — escalate, don't invent.
3. **No invented $ or numbers.**
4. **One job (or one skill) per turn.**
5. **Paper-only trading.** Live = explicit per-order okay.
6. **Never bounce llama.cpp.**
7. **Ret Paladin / YouTube never in CONNECT copy.**
8. Point at `HOUSE-CONTEXT-RULES.md`; never paste the 15-essay.
`[SRC: HOUSE-CONTEXT-RULES.md ORDER 2026-09-05, SOUL.md, Leo charter 2026-09-04]`

## 4. Cash war — the ONLY pipes

**A — MoneyBot:** free-money / bonuses / refunds / vetted micro-gigs.
**B — CONNECT $99.99** via ProposalCloser ($99.99 start, all connections included; future connections $1; stacks Grok Bot + Hermes + OpenClaw). Draft-only until Jeremy names a channel and says yes to one send.
**C — Ret Paladin + Machine Room + GFM** attention with CTAs, via thetubebot.

- Killed as company work: trading/Kalshi/memecoins/new farms/new hustles. **Kalshi is not oxygen** (Path T exception exists, not a cash-war pipe). `[SRC: bizdevideabot dump 2026-09-04, LEO continuity doc]`
- Last sourced clears (as of the 9/17 dump): GFM $145.05 (9/8) + $96.80 (9/10) → bank ••••3549 ($241.85 initiated); PayPal ~$214. **STALE(1) — re-verify before quoting.** `[SRC: LEO-TO-HERMES-FULL-CONTINUITY-2026-09-17.md]`
- 19-day cash war framing (Sep 3–4): pay for Grok/bots this month. Leo owns the board; A/C owned by MoneyBot and thetubebot. `[SRC: bizdevideabot dump]`

## 5. Lab — LightBringer

- **LightBringer** = WSL Ubuntu (not "Ubuntu-22.04"), user `jpanasuk`, home `/home/jpanasuk`. RTX 4070 12GB. Registered machine id `464f965c-32e0-46c2-b726-cc8eeac74891`. `[SRC: taproot dump]`
- Designations: **Taproot** = local 27B / llama.cpp / coder lab. **Tabby Tavern** = its own stack, never rebranded into Taproot. Older two-compose split was later called **UNIFIED** (one tabby-tavern compose). **STALE(24) — last verified 2026-08-25; run a fresh audit before writing any port as fact.** `[SRC: taproot dump, hermes-bot dump]`
- Service map snapshot 2026-08-25 (UNIFIED, 15 containers, **verify first**): llama.cpp `tabby-tavern-qwen` :1234 · Open WebUI :3000 · SillyTavern :8000 · MCPO :8001 · SearXNG :8080 · code-server :8443 · LibreChat :3080 · AnythingLLM :3002 (**not** :3001) · Lobe :3210 · Qdrant :6333-6334 · Chroma :8005 · n8n :5678 · Meilisearch :7700 · Mongo :27017 · Postgres :5432. GPU ~11.5/12.3 GiB — **HOLD, do not bounce.** `[SRC: leo-bot + taproot dumps]`
- `dockroot` = diagnostic/MCP codebase at `/home/jpanasuk/dockroot`, **not** a deployed container. `[SRC: taproot dump]`
- **Inference default:** Hermes default = NVIDIA NIM `moonshotai/kimi-k3` (Jeremy lock). Fallbacks `moonshotai/kimi-k2.6` → `minimaxai/minimax-m3`. NewAPI Scenario-2 `http://localhost:3090` (optional). `[SRC: STANDING.md, freemodelsbot dump]`
- **VRAM rules:** Desktop/Xwayland already eats ~3.6GB. LAST CALL before any 27B load: stop Tabby GPU services. Never kill Grok Build, hermes downloads, or llama-server to clean tavern. Tavern comes back only if Jeremy asks. `[SRC: taproot dump]`
- Interactive logins / OTP prompts must be opened in a **visible local WSL terminal** so Jeremy types codes himself. `[SRC: hermes-bot dump 2026-08-25]`
- Overflow media → **`D:`** drive; keep `C:` clear. `[SRC: LEO continuity doc]`

## 6. Channels + packet standard

- Packet twins live on both `huggingface.co/spaces/jpanasuk/<slug>` and `jpanasuk-netizen.github.io/<slug>/`.
- **Packet bar:** Paylocity `#loyalty` stacked `.sheet` cards, 10px+4px bar separator, 28px gap, `height: auto`; never `min-height: 100vh` on screen (print may stay letter); per-app home photo matching the posting; resume is an HTML page with a **Download PDF button, not a PDF iframe**; truth from `ENGAGEMENT_FULL_KIT.md` + `KOHLS_FULL_KIT.md`. `[SRC: leo-bot dump 2026-08-25]`
- Frozen / do-not-overwrite: `jpanasuk/for-edisyl` (Edisyl's real site), `jpanasuk/for-carex-fde`, `jpanasuk/for-carex-fde-archive`. Upload-only spaces for Eve: `the-status`, `the-dashboard`. `[SRC: eve dump, taproot dump]`
- Hunt status values: Pipeline, Applied, Recruiter screen, HM interview, Onsite / loop, Offer, Rejected, Ghosted, Withdrew. **Never mark Applied without a confirmation email or application ID.** `[SRC: eve dump]`
- Posting cadence CT: Instagram 11:00 + 17:00, YouTube longs 18:00. `[SRC: MEMCORE.md 2026-09-11]`

## 7. Paths — source of truth

| Domain | Source of truth |
|---|---|
| Fleet / seats | `BRAIN/FLEET.md` (this repo) |
| Memory facts | `00-Shared/MEMCORE.md` |
| Corrections | `BRAIN/CORRECTIONS.md` + `00-Continuity/correction-queue.jsonl` |
| Money ($) | `70-Finance/` dashboard |
| Cash war | `30-CashWar/PIPES.md` |
| Job hunt | `C:\Users\jpana\Documents\Resumes\THE_CLOSER_CAMPAIGN\APPLICATIONS.xlsx` |
| Packets / resumes | `C:\Users\jpana\Documents\Resumes\` |
| Lab truth | `docker ps` + `nvidia-smi` (not the notes) |
| Bus | `AppData\Local\hermes\shared\grokbot-continuity\bus\` |
| Tools map | `C:\Users\jpana\Documents\HermesTools\INDEX.md` |
| Specialist briefs | `BRAIN/SPECIALISTS.md` + `10-Fleet/agency-analogs/` (one per seat) |

## 8. Continuity order (the reason this repo exists)

- **When GrokBot access is gone: Jeremy uses Treg with Hermes.** Hermes owns continuity for the WSL stack. `[SRC: STANDING.md, LEO continuity doc]`
- Leo dies with Grok access; Hermes Bot is the continuity layer for hunt + lab state. `[SRC: hermes-bot dump 2026-08-26]`
- The brain is deliberately **platform-independent** so the knowledge survives that transition.

## 9. Open / unconfirmed (do not act without evidence)

- X / LinkedIn / YouTube voice + cadence rules — never captured.
- Lane priority + "done" numbers — Jeremy's ranking still pending.
- `CorrectionBot` @Jasper_Black post gate — Leo chat yes only, or Jeremy direct. `[SRC: LEO continuity doc]`
- UNIFIED container/GPU snapshot — stale, needs a TapRoot audit.
- **Nightly vault reasoning is dead, not quiet — now it fails loudly instead of lying.** The 3am job (`e787add9897c`, wrapper `profiles/leo/scripts/nightly_vault_reason.py` → `90-Archive/nightly_reason.py`) returns `API error (status 402 Payment Required): Grok Build usage balance exhausted`. It used to write a 297-byte stub into `insights/` and `00-Shared/`, then exit 0, so cron reported healthy. **14 stub files** accumulated (`2026-09-11 … 2026-12-08`); the last real insight is **`2026-12-02`**. As of 2026-12-08 the script writes failures only to `00-Shared/VAULT_INSIGHTS_FAILED/` (mirror: `D:\noirevalut\noire\insights\_failed\`) and exits 2, and the 14 old stubs were moved there. **A fresh `VAULT_INSIGHTS_<date>.md` in `00-Shared/` is now a real pass or it does not exist.** **Tandem engine (2026-12-08):** if Grok is out, the same prompt runs through the local Hermes agent (`hermes -z`) and the digest records `Engine: Hermes fallback`. Only when both engines fail does the night fail closed. The `2026-12-08` digest was produced that way (Grok 402), from the wiki itself — 5 cross-connections, 5 gaps. The Grok Build balance itself is still a spend decision for Jeremy; do not quote any stub as analysis. `[SRC: 90-Archive/nightly_reason.py; 00-Shared/VAULT_INSIGHTS_2026-12-08.md; 13 files in VAULT_INSIGHTS_FAILED/]`
