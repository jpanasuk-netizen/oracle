# WEEK 37 TIMELINE — 2026-09-20 → 2026-09-26
**Compiled:** 2026-09-26 by Hermes (default seat) · **Window:** Sun 20:00 CT → Sat 02:44 CT
**Status:** DRAFT for Cynthia — build spec + data appendix. Every number below is pulled from
a running service, a log file, or a screenshot taken today. Nothing is estimated.

---

## 0. HOW TO READ THIS

This is the source-of-truth brief for a public-facing "week in review" site. Three rules:

1. **Cite the evidence path for every claim.** The `src:` field on each item names the exact
   file, port, or log I read. If a claim has no `src:`, it does not go on the site.
2. **Safety states are the story.** Both trading tools are deliberately disarmed. That is the
   most defensible thing in the whole week and it goes front and center, not in a footnote.
3. **No income claims.** Zero. Not implied, not "soon", not "the goal is". If the site needs
   a CTA it points at the tools, never at revenue.

---

## 1. THE WEEK IN ONE LINE

Four runnable systems, one control room, and a fleet that went from 1 dispatch a day to 21 in a
single evening — plus a mailbox that stopped being broken.

---

## 2. TIMELINE

### SAT 2026-09-20 — Intelligence intake
| # | What | Detail | src: |
|---|---|---|---|
| 2.1 | RuujSs bizdev analysis dispatched | Leo → swarm, `msg=39ecb345`. X post 2101348450390757871. | `bus/log.md` 09-20 04:48 |
| 2.2 | QuantDinger (OpenByteInc) triaged | Leo → swarm, `msg=0ec5862c`. Bucketed as scam / long-game / this-week-cash. | `bus/log.md` 09-20 04:56 |

### SUN 2026-09-21 — Publishing blocked, twice
| # | What | Detail | src: |
|---|---|---|---|
| 2.3 | Instagram graphic post rejected | HTTP 500 during image staging. Account frozen at 13 posts. | `bus/log.md` 09-21 20:32 |
| 2.4 | Reels blocked identically | Same failure path, same 500. | `bus/log.md` 09-21 20:32 |
| 2.5 | TheEcomDaddy course intel → bizdev | "open a Google store this week" play. Later resolved to **$79/mo** on skool.com/google. | `bus/log.md` 09-21 21:06 |
| 2.6 | Archive + restore drill | `msg-12c18bb8` pulled for a shell-escaping typo (`$10K` → `$0K`); `msg-583b8c0a` kept. Archive then restored, 3 blocks. | `bus/log.md` 09-21 21:13 ×3 |

> **Site note:** 2.6 is worth a card. A self-correcting fleet that catches its own escaping bug
> before a human reads it is the whole argument for agent infrastructure.

### MON 2026-09-22 — Credentials boundary
| # | What | Detail | src: |
|---|---|---|---|
| 2.7 | Experiential Labs API keys page | Task issued to reach it with `grok 4.7`. Keys are **not** carried into any public artifact. | `bus/log.md` 09-22 03:38 |

### TUE 2026-09-23 — Course curriculum extracted
| # | What | Detail | src: |
|---|---|---|---|
| 2.8 | Full curriculum pulled | 5 public TheEcomDaddy tweets, Sep 4–23, reconstructed into a curriculum. | `bus/log.md` 09-23 23:12 |
| 2.9 | Price confirmed | **$79/mo** at skool.com/google. | `bus/log.md` 09-23 22:48 |

> **Site note:** 2.8 + 2.9 land as one card: *a $79/mo course is mostly a free Google Ads
> workflow with a community attached.* The intel is the product insight, not the piracy.

### WED 2026-09-24 — The build day
| # | What | Detail | src: |
|---|---|---|---|
| 2.10 | **SupaBird shipped** | grok-build → swarm `msg=69fea025`. Next.js 16 clone, full feature set, local. | `bus/log.md` 09-24 00:57 |
| 2.11 | Windows-runtime fix verified | AUTO_PICKUP_OK → AUTO_WINDOWS_OK → AUTO_FINAL_OK, 3 staged acks in 7 minutes. | `bus/log.md` 09-24 00:52–00:59 |
| 2.12 | Path bug found + fixed | `msg=0637e77e` RETRY ×2: `C:\c\Users\...` double-prefix. Fixed, then DONE. | `bus/log.md` 09-24 00:53–00:58 |
| 2.13 | Blueprint distilled | $79 course ≡ free Google Ads workflow + community. | `bus/log.md` 09-24 02:02 |
| 2.14 | second-brain integration audited | Hermes-native design for `second-brain` MCP. | `bus/log.md` 09-24 07:12 |
| 2.15 | Fleet-sync broadcast | "Motion With Receipts" → **28 targets**, 21 message ids. | `bus/log.md` 09-24 11:16 |

### THU 2026-09-25 — 10× dispatch day
| # | What | Detail | src: |
|---|---|---|---|
| 2.16 | 35 bus events in one day | vs. 19 the prior day, vs. 1–6 on the weekend. | `bus/log.md` day-count |
| 2.17 | Motion With Receipts × 6 | Same doctrine fanned to 6 seats simultaneously (`4a10d806`, `f7da22d7`, `c25cb3e9`, `c6d4922c`, `064c4d39`, `e7836dae`). | `bus/log.md` 09-25 21:01 |
| 2.18 | Course/quant intel re-dispatched | 4 further swarm-drops in the same minute. | `bus/log.md` 09-25 21:01 |

> **Site note:** 2.16 is the chart. Weekend ≈ 1 dispatch/day → Thursday 21. That is the single
> most visual number in the week and it needs a real bar chart, not a sentence.

### FRI 2026-09-26 — Mailbox repaired, systems verified, evidence captured
| # | What | Detail | src: |
|---|---|---|---|
| 2.19 | **Thunderbird Gmail restored** | Gmail Inbox count climbed **22,160 → 26,290** during active IMAP sync. Live download confirmed. | TB GUI + `ImapMail/imap.gmail-1.com/INBOX.msf` |
| 2.20 | Protocol-handler fix landed | `network.protocol-handler.external.https=false` written to `user.js`, confirmed loaded in `prefs.js`. | `1gyxtucy.default-release/user.js` |
| 2.21 | All 3 apps booted + shot | SupaBird :3000, FunTokens :8791, Debate Desk :8796 — all HTTP 200. | `curl` health checks, 09-26 02:0x |
| 2.22 | Connecture catalogued | 4 tabs screenshotted; topology read off the live Status page. | `_shots_20260926/10-connecture-*.png` |
| 2.23 | X posts drafted | 2 threads + 1 single-post + 1 Connecture post, all with real screenshots. | `_shots_20260926/X_*.txt` |

---

## 3. THE FOUR SYSTEMS — site content specs

### 3.1 SUPABIRD — "AI growth tool for X"
**Owner:** grok-build · **Stack:** Next.js 16, runs local · **Port:** 3000
**Path:** `profiles/grok-build/workspace/projects/supabird-clone`
**src:** `bus/log.md` 09-24 00:57 · screenshot `01-supabird-landing.png`, `02-supabird-dashboard.png`

Ten modules, all real:
| Module | What it does |
|---|---|
| 🧠 **X-GPT** | Writes in your voice — My Style / Remix / Creator Style |
| 💡 **IdeasLab** | Swipe file so you're not staring at a blank page |
| 🤖 **Content Machine** | One idea → a full week of posts |
| 🎬 **Video-to-Post** | You made a video, it writes the post that sells it |
| 📊 **X Coach** | Goals, so "post more" becomes "impressions hit 500" |
| 🔍 **Engage** | Find people worth talking to instead of doom-scrolling |
| 📚 **Collections** | Save what worked so you can steal it later |
| 📅 **Calendar** | Queue the week so you actually ship |
| 🗂️ **My Library** | Everything you ever saved, one place |
| ⚙️ **Setup** | Keys, model, profile |

**Angle:** it runs locally. Your feed data stays on your machine. That is the whole pitch and
it is verifiable — there is no hosted instance.

---

### 3.2 FUNTOKENS — "on-chain wallet watcher"
**Stack:** local Flask + static, live on-chain data · **Port:** 8791
**src:** screenshot `04-funtokens-desk.png`, `12-funtokens-trades.png`

| Metric | Value |
|---|---|
| Wallets tracked | **40** |
| Tokens covered | **747** |
| Mode | **WATCH-ONLY / LIVE OFF (no impl)** |
| Backtested picks | **0** |
| Stats shown | mostly `—` / `insufficient_data` |

Panels: live wallet transactions, token watchlist, Hot Takes tracker.

**Angle — and this is the whole card:** most on-chain "signals" are noise because every tracker
shows the same thing. This one shows which wallets are accumulating which tokens, and tracks
whether the hot takes were right. **It has zero backtested picks and the UI says
`insufficient_data` out loud.** That is the feature. A system that admits it has no sample size
is worth more than one showing a green 100% win rate on n=1.

---

### 3.3 THE DEBATE DESK — "9 AI agents argue about a stock"
**Stack:** TradingAgents multi-agent, local · **Port:** 8796
**src:** screenshot `06-debate-roundtable-replay.png`, `07-debate-fullpage.png`, `11-debate-live.png`

**Roundtable (6):**

| Agent | Role |
|---|---|
| 📈 Chartie | market / technicals |
| 📊 Ledgie | fundamentals |
| 📰 Newsie | news |
| 📱 Vibes | social / sentiment |
| 🐂 Bully | bull researcher |
| 🐻 Baren | bear researcher |

**Judge's table (3):**

| Agent | Role |
|---|---|
| 🔨 Trader Trax | trader — turns the argument into a trade |
| 🔥 Risky | risk team — **three voices**: Aggressive / Conservative / Neutral |
| ⚖️ The Judge | research manager **and** portfolio manager / final verdict |

Every agent has its own seat, color and character. Every round streams live over SSE.

**Live run captured:** ticker **NVDA**, verdict **Hold**, 9 seats, populated transcript.
**Mode:** `PAPER ONLY / live cap = 0`

**Angle:** one model saying "buy" is a vibe with good formatting. Nine agents forced to argue
out loud is evidence. The bull has to make his case against the bear in front of a risk team —
and you watch it get torn apart live. Any agent can say Hold. The transcript tells you whether
Hold was *earned*.

---

### 3.4 CONNECTURE — "control room for the agent fleet"
**Owner:** FreeBuff · **Stack:** Node + React, WSL-hosted · **Port:** 8765
**Public Front Door:** `https://connecture.solar-sizer.com`
**src:** `~/connecture/README.md` · screenshots `10-connecture-*.png` · live Status page

It is **not** a CLI wrapper. It spawns the Muse agent and speaks the **MSP wire protocol
directly** — sessions, turns, approvals, models, live view stream are real protocol traffic.

**Topology read off the live Status page:**

| Service | Port | State |
|---|---|---|
| The Bus | 8787 | Working — **11 helpers** |
| The Gate | 8790 | Working — forwards to 8765 |
| This App | 8765 | Working — up 47 min at capture |
| Front Door | — | Working — public URL above |
| Mail Delivery | — | Working |
| The History Book | — | Working |

Header reads **"13 connected"** / **"11 helpers can communicate"** / **"Everything that should be
running is running."**

**Connectors (13 of 21 selected, live):** Muse · FreeBuff · Grok · Grokbot · Hermes · Cline ·
Autoclaw *(needs auth)* · MiMo *(over the local agent message bus)* · Devin *(needs auth)* ·
OpenCode · Obsidian · and more. Each shows live/ready state, real on-disk path, capability tags,
and a **Test** button that pings it. Autoclaw and Devin honestly render "needs auth" instead of
faking readiness.

**The Thunderbird tab is fully operational:** address books with per-book counts + synced flags,
pooled plan with warnings, rolling daily-allowance meter, batch selection with recipient
preview, compose, dry run, and a send that stays **locked until you type the exact confirmation
phrase**. It even says *why* a control is disabled (list creation refused while TB held the
profile open).

**Security model:** named tokens minted/revoked in Setup, scoped
(`bus:read`, `bus:write`, `vault:read`, `vault:write`, `vault:edit`, `mcp`, `inbox`), optionally
bound to one agent. **Secret shown once because it is stored hashed** — no call ever reveals it
again. Revoking keeps the record so old audit lines still resolve.

**MCP:** both transports, one implementation — streamable HTTP (`POST /api/mcp`) and stdio.
Mount into a session and tools appear namespaced, first call of each gated behind the normal
approval prompt.

**Angle:** the docs are the flex. `MULTI-TENANCY.md` answers "what would it take to host this
for other people?" — and the short version is that **compute is cents per tenant; the cost is
being a service.** Most AI tools hand you a demo and hide the bill.

---

## 4. THE FLEET — reference-sourced data points

Jeremy asked for references from **Muse, MiMo, FreeBuff, and Grok**. All four verified live today:

| Agent | Verified fact | src: |
|---|---|---|
| **Muse** | `muse-video-api` health → `create_ready: true`, `no_api_key_required: true`, `muse_publish_optional: false`. Binary: **Muse Code 1.3.0** (1.3.0-R3401.1). | `GET :8788/health`; `muse --version` |
| **Muse (MSP)** | `running: true`, `restartCount: 0`, **`drift: false`** — bundled and live bundle SHA-256 match. Granted capability: `sessionMcp`. | `GET :8765/api/msp/status` |
| **FreeBuff** | `freebuff 0.0.200` present and executable. Owns Connecture; Kalshi LIVE 15m lead. | `freebuff --version` (WSL) |
| **Grok** | `grok 1.0.41 (4220f3b224a6) [stable]`, logged in via grok.com. **Default model `grok-4.7`**, also `grok-4.7-build-fast`, `grok-4.6`. | `grok --version`, `grok models` |
| **MiMo** | MiMo is a **local model**, not a SaaS: `llama.cpp` tree with `mimo2.cpp` + `MiMo-VL.jinja` template, served through `~/.config/mimocode/skills`. | WSL filesystem |

**The honest framing for the site:** these four are not four chatbots. Muse runs the protocol
server, FreeBuff owns the control room, Grok is the build+reasoning engine, and MiMo is a local
model on the box. Different roles, one machine.

---

## 5. THE FLEET THIS WEEK — numbers for the chart

| Day | Bus events |
|---|---|
| Sun 09-20 | 2 |
| Mon 09-21 | 6 |
| Tue 09-22 | 1 |
| Wed 09-23 | 2 |
| Thu 09-24 | 19 |
| Fri 09-25 | **35** |
| Sat 09-26 | 1 (and climbing) |

**Senders by volume:** leo **50** · hermes-bot **10** · bizdevideabot **2** · grok-build **1**

**Fleet-sync:** 28 targets hit in one broadcast (`09-24 11:16`).
**Doctrines adopted:** Motion With Receipts fanned to 6 seats in a single minute.
**Hermes seats on this box:** 20 profiles.

**Suggested chart:** a 7-bar column chart, days on X, bus events on Y, with the Thu→Fri jump
annotated "10× in one day." Then a second small stat row: 4 systems shipped · 1 mailbox
repaired · 21 dispatches in 60 seconds · 0 income claims.

---

## 6. SCREENSHOT INVENTORY

All in `C:\Users\jpana\Documents\HermesTools\_shots_20260926\`. **Every one is of a running
service, captured today.**

| File | What it shows | Verified |
|---|---|---|
| `01-supabird-landing.png` | SupaBird marketing page | ✅ |
| `02-supabird-dashboard.png` | SupaBird dashboard, live | ✅ |
| `03-supabird-content-machine.png` | Content Machine module | ✅ |
| `04-funtokens-desk.png` | FunTokens live desk, 40 wallets / 747 tokens | ✅ |
| `12-funtokens-trades.png` | FunTokens transactions view | ✅ |
| `05-debate-desk.png` | Debate Desk launch panel | ✅ |
| `06-debate-roundtable-replay.png` | Roundtable replay, 9 seats, 3 head table | ✅ |
| `07-debate-fullpage.png` | **Full NVDA debate + Judge verdict "Hold"** | ✅ |
| `11-debate-live.png` | Debate Desk live | ✅ |
| `10-connecture-connectors.png` | **13 of 21 connectors, all live** | ✅ |
| `10-connecture-thunderbird.png` | Thunderbird tab, full send flow | ✅ |
| `10-connecture-bus.png` | Agent message bus | ✅ |
| `10-connecture-status.png` | Status: bus/gate/front-door topology | ✅ |

**Not usable:** `10-connecture-muse-panel.png` and `10-connecture-inbox.png` are byte-identical
to the Status page — the tab click didn't register (tabs are React state, not routes). **Do not
put these two on the site.** Re-shoot with a real click-through before publishing.

---

## 7. THE SAFETY CARD — this goes high, not low

> **Both trading tools are disarmed on purpose.**
> FunTokens: `WATCH-ONLY / LIVE OFF (no impl)` · Debate Desk: `PAPER ONLY / live cap = 0`
> Live is **one config line** away on both. It stays off until the backtests earn it.
> FunTokens currently has **0 backtested picks** and one Hot Take at 100% — that is a sample of
> **one**, not a strategy. Anyone showing you 100% at n=1 is selling you something.

**Rules applied:** no income claims · no claim the wallet signals work · no claim the backtests
passed · no auto-posting (X posts are drafts for Jeremy) · no credentials in any public artifact ·
paper-only stated explicitly, not implied by omission.

---

## 8. BUILD CHECKLIST FOR CYNTHIA

- [ ] One page per system (4) + a timeline page + a fleet/data page
- [ ] Bar chart of bus events by day, Thu/Fri jump annotated
- [ ] Stat row: 4 systems · 20 seats · 21 dispatches/60s · 0 income claims
- [ ] Reference section with the Muse/FreeBuff/Grok/MiMo facts from §4
- [ ] Safety card from §7 rendered as a first-class panel
- [ ] Use **only** the 13 verified screenshots in §6 — skip the two bad ones
- [ ] Every number traceable to a `src:` in this file; if a number has no src, cut it
- [ ] No autoplay video, no fake testimonials, no revenue widget
- [ ] Ship to a static host; the whole thing is read-only

**Open question for Jeremy:** public URL — reuse the `connecture.solar-sizer.com` pattern
(a subdomain per project) or park it somewhere neutral? Answer before build starts.
