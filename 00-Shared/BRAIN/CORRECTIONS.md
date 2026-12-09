# CORRECTIONS — kill-list and superseded claims

**Read this before repeating any number, dollar figure, or claim.** A correction here outranks any memory dump, packet, or old note.
Mirror: `00-Continuity/correction-queue.jsonl` (machine-readable).
Seats must append here (and to the jsonl) the moment a false or superseded claim is found.

Last updated: 2026-12-08

---

## Career / resume claims — DO NOT REPEAT

| ❌ Do not say / write | ✅ Correct version | Source |
|---|---|---|
| JPMC "**$10M**" as a win | JPMC Grid/HA + EDW work **reached the final two proposals and never closed.** Never put $10M on a resume. | gaddesk dump 2026-08-24 |
| Micron "**3,000 → 7,000 hours**" | Micron was **2,080 → 7,000** billed Informatica PS hours. The **3,000-hour** figure is **Navy Federal's V1 plan**, not Micron. | leo-bot dump 2026-08-27 |
| Micron hours as a "productivity miracle" / CDC job runtime | They are **billed Informatica PS hours** (Financial Force resourcing/billing) on the engagement. | cynthia-res dump 2026-08-27 |
| Micron "**zero downtime**" as a on-camera punchline | Valid as later packet copy only. **Not** an 811-Full or camera line. | cynthia-res dump 2026-08-27 |
| Jeremy "built a Run ontology at Micron" | He did **not**. "One canonical view of the total run" is the **Palantir ATF** framing (Canonical Run capstone). | leo-bot dump 2026-08-27 |
| Micron work = CDC/generic | Real Micron work: PowerExchange CDC off SQL Server, Fast Clone, PowerCenter Grid/HA, Big Data Edition into Teradata/Hadoop EDW across fabs. | leo-bot dump 2026-08-27 |

## Identity / handle corrections

| ❌ | ✅ | Source |
|---|---|---|
| `@Jasper_Blac` | The X handle is **`@Jasper_Black`**. `2092140305705246720` is his **X developer-console account ID**, not an X post ID. | moneybot dump 2026-09-03 |
| Two different Leos / two different Moneys | Leo is **one seat** that names itself per platform (`leo-grok`, `leo-hermes`, `leo-mimo`). See `FLEET.md`. | house convention |
| A bot exists called "**AstroBot**" | **No seat by that name exists** (searched the full house 2026-09-18). The closest real thing is **`horobot`** — lane *"short astro morale"*, standby, **NO post**, astrology/morale only. Other `astro` hits are unrelated: `astroturf` in `APP_BUILD_PLAYBOOK.md`, `astro.config.mjs` in `ui-skills`, a `references/astro.md` skill file. | this repo, 2026-09-18 |

## System / state corrections

| ❌ | ✅ | Source |
|---|---|---|
| "Tabby Tavern and Taproot are one merged running stack" | **Live = Taproot** (llama.cpp + Qwen). Tabby Tavern is a **separate, shipped/stopped** stack — never rebranded into Taproot. | taproot dump 2026-08-25 |
| "UNIFIED is the canon running box" vs "Taproot only is running" | **These two claims contradict each other inside the Aug 25 dumps** (Taproot-only ~1:31 AM, then UNIFIED 15-container ~3:32 AM). **Unresolved.** `docker ps` + `nvidia-smi` is the only truth — run a TapRoot audit before writing any port as fact. | taproot + leo-bot dumps, flagged 2026-09-18 |
| AnythingLLM on `:3001` | AnythingLLM is host **`:3002`**. `:3001` was `taproot-webui`. | leo-bot dump, taproot dump |
| "Carex FDE is on the hunt board" | Carex FDE is **not on `APPLICATIONS.xlsx`** — it is an off-hunt duplicate. | eve dump 2026-08-26 |
| Cursor cloud agents for Jeremy's coding | **Do not** unless he explicitly asks. Hermes Bot is the coding partner. | leo-bot dump 2026-09-03 |
| `~/.hermes/desktop/grokbot-continuity/` is the live continuity pack | It is a **stale copy (Sep 5)**. The **live** pack is `%LOCALAPPDATA%\hermes\desktop\grokbot-continuity\` (updated Sep 17). | verified 2026-09-18 |
| Grok Build may be run with a pinned model or `--no-auto-update` | **Never pin a model. Never pass `--no-auto-update`.** `grok update` before every job; `--effort xhigh`. | grok-build dump 2026-09-01 |
| Live USDT-M orders are possible on BTCC with the saved key | The create-key screen only offers **Spot Read, Spot Trade, Futures Read** — **no Futures Trade**. Live USDT-M is impossible with the current keys. BTCC's live trade API (`api1.btloginc.com:9081`) times out; the site works. | grok-build dump 2026-09-01 |

## Muse / muse.ai — settled, do not repeat

| ❌ | ✅ | Source |
|---|---|---|
| "muse.ai is a video hosting API — set `MUSE_API_KEY` from muse.ai Settings → API" | **There is no such thing.** `muse.ai/api` 307s to `muse.ai/` → `auth.muse.ai` → 400; `POST /api/files/upload` returns **403**. **`MUSE_API_KEY` is not set anywhere in the house** (0 hits in `profiles/muse/.env`, 35 other keys). Use **Cloudflare R2** (creds already present) for hosting. | verified 2026-09-18, curl + env audit |
| "muse.ai is Meta's Muse agent, so the local muse seat is a Meta integration" | **Two different things share the name.** The local `muse` profile is the house's **local video gateway** on `:8788` — generation actually runs on **xAI / Grok Imagine**. Meta's Muse is a consumer agent in the cloud. Keep them separate — conflating them produced the dead integration above. | `plugins/video_gen/muse/server.py`, `MUSE-LANE.md` |
| "The old tunnel setup can just be re-enabled" | **Retired on purpose.** `its-codes-delivers-controversy.trycloudflare.com` (quick tunnel) and `lightbringer.generator-sizer.com` (named tunnel) were shut down — the public bus API let a URL **spawn Hermes sessions and burn credits**. House rule: bind `127.0.0.1` only, **no trycloudflare, no public DNS**. | `muse-api-server-connection.txt` |
| "Muse Code, Muse Spark and Muse are interchangeable" | **Three products, one name:** Muse = the personal agent · Muse Code = Meta's terminal coding agent (`muse` binary, speaks MCP) · Muse Spark = the model family (`muse-spark-1.2`/`1.3`). | `dev.meta.ai/docs/muse-code`, `MUSE-LANE.md` |

## Seat / roster corrections (2026-12-08)

| ❌ Do not say / write | ✅ Correct version | Source |
|---|---|---|
| "The FLEET roster is complete" | **MemeBot was missing.** Live profile `memebot` and lane doc `60-Trading/MEMEBOT.md` existed since 2026-09-26 with no FLEET row and no bot page. Added both 2026-12-08. | `%LOCALAPPDATA%\hermes\profiles` listing vs `BRAIN/FLEET.md` |
| "`seo-bot` is the seat's id" | **One seat, two spellings.** Live profile dir is `seobot`; FLEET and the page say `seo-bot`; the bus carries **both** `seo-bot.md` and `seobot.md`. A bot checking the wrong file concludes SEO Bot is missing — it is not. | `bus/inbox/` + `profiles/` listings, 2026-12-08 |
| "`e` and `eve` are two bots" | **One seat.** `profiles/e/` is a second Eve directory (holds `eve_verify.py`); `profiles/eve/` is the seat. | `profiles/` listing, 2026-12-08 |
| "A fresh `VAULT_INSIGHTS_*` file is a reasoning pass" | **Was false until 2026-12-08.** 14 files were 297-byte 402 error stubs and the loop exited 0. Failures now go to `VAULT_INSIGHTS_FAILED/` and exit 2; `00-Shared/VAULT_INSIGHTS_<date>.md` only exists after a real pass. | `90-Archive/nightly_reason.py`, `VAULT_INSIGHTS_FAILED/` |
| "The 325 agency-agents personas are the house specialists" | **The house has 24 specialist briefs, one per existing seat**, in `10-Fleet/agency-analogs/` (MIT, attributed). The rest of the library is unadopted reference; no persona became a seat. | `BRAIN/SPECIALISTS.md`, `10-Fleet/agency-analogs/NOTICE.md` |

## Money / scam filters — settled, closed

| Item | Verdict | Source |
|---|---|---|
| Follow/like/comment + post-your-wallet giveaways on X | **Do not pay.** Publicly posting addresses invites dusting/phishing/drainers. | moneybot dump 2026-09-03 |
| Magic Madhouse giveaway | **UK only.** Skip. | moneybot dump 2026-09-03 |
| Ourbit ($500) | Requires their ad in your bio. Skip. | moneybot dump 2026-09-03 |
| MetaWin ($1M) | Deposit-gated casino promo. Skip. | moneybot dump 2026-09-03 |
| Robinhood signup bonus | **Blocked** — the post office does not deliver to his residence. **Never suggest a fake address.** | bizdevideabot dump 2026-09-04 |
| Christopher J.B. "Microsoft AI Systems Engineer / Agent Architect" ($180–300k) | **Keyword-scrape bait.** `careers.microsoft.com` has no such title. No resume until a real Microsoft URL + req ID. | cynthia-res dump 2026-08-23 |
| "Flo" on the MoneyBot board | **Dead** — Jeremy cannot claim it (not female). | leo-bot dump 2026-09-04 |
| Second faceless YouTube channel | **Do not execute** — one channel only. | bizdevideabot dump |
| Trading/Kalshi/memecoins as company work | **Killed.** Paper-only. Kalshi is not oxygen. | Leo charter, LEO continuity doc |

## Publish / ops holds

- **Ret Paladin / YouTube NEVER appears in CONNECT offer copy.** Hard rule. `[SRC: HermesVault/INDEX.md]`
- **Do not run `PALANTIR_FDSE_WARP` publish.** `[SRC: leo-bot dump]`
- **Do not overwrite:** `jpanasuk/for-edisyl`, `jpanasuk/for-carex-fde`, `jpanasuk/for-carex-fde-archive`; `C:\resumes\build\for-american-tech\suit\appv2.js`; `ATF_VIDEO_SCRIPT.txt`; `ATF_PRESENTATION.html`. `[SRC: eve, taproot, hermes-bot dumps]`
- **Do not bump** Catherine Rolland or Jim Myers. `[SRC: cynthia-res dump 2026-09-03]`
- **YouTube Studio:** do not blast it. One keeper CTA or one Short at a time, with pauses; stop if the box strains. `[SRC: thetubebot dump 2026-09-04]`
- **Kalshi LIVE (ORDER 2026-09-16): Leo owns LIVE.** Hermes does not place Kalshi orders while STOP. TypeSafe only; skip side-prob < 0.70; skip buy > 0.80; ~$4/spin; no double book with Leo. `[SRC: STANDING.md]`
- **Thunderbird:** hands off unless Jeremy explicitly asks. Keep OAuth inside Thunderbird; Proton needs Mail Bridge `127.0.0.1:1143` / `1025`. `[SRC: gaddesk dump]`
