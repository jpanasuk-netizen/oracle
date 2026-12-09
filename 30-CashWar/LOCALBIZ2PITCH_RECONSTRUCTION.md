# LOCALBIZ2PITCH — Reconstruction

Created: 2026-09-06 · Sources: Grok Bot session stores (Windows `C:\Users\jpana\.grok\sessions\` — 1,357 files scanned; WSL Ubuntu `/home/jpanasuk/.grok/sessions/` — 4 cwd trees + sqlite), HermesVault `30-CashWar/`

## Verdict: no such project ever existed

The string `localbiz2pitch` appears **nowhere** in either Grok session store except in the search tasks themselves. Every hit traces to:

- **Session `01a07411-8c3e-77d3-9ad8-11daa03dea55`** (2026-09-06, "swarm-6 scout") — a *previous* scout task with this exact same brief. Its own conclusion: NO EVIDENCE FOUND.
- `prompt_history.jsonl` (that scout's prompt), its `updates.jsonl`/`summary.json`, and the `session_search.sqlite` FTS index of that prompt — all self-referential.
- Zero hits in the WSL store (`%2Fhome%2Fjpanasuk`, `%2Fhome%2Fjpanasuk%2Fhouse-handoff`, `%2Ftmp` trees). WSL sessions are: Tabby Tavern local-stack setup, Kalshi/Coinbase trading experiments, Machine Room video uploads — no local-business pitch work.
- Zero files named `*localbiz*` anywhere under `C:\Users\jpana\.grok` or `Documents\HermesVault`.
- Zero "local" segments/annotations in `CONNECT_BCC_LIST.json` or `CONNECT_BCC_WAVES.json`.

**Conclusion:** `localbiz2pitch` is a name without a project behind it. There is nothing to reconstruct. The rebuild spec below is therefore a *forward* design: what this project should be if built, anchored to the only real, live offer in this lane.

## Closest real assets found (all verified 2026-09-06)

| Asset | Location | What it actually is |
|---|---|---|
| **CONNECT $99.99 campaign** (Pipe B, SENT 2026-09-04) | `Documents\HermesVault\30-CashWar\` — `CONNECT_BCC_EMAIL_DRAFT.md`, `CONNECT_SEND_PACKAGE.html`, `CONNECT_BCC_LIST.json`, `CONNECT_BCC_WAVES.json`, `CONNECT_BCC_W1/W2_*` paste files, `PIPES.md`, `METRICS_DASHBOARD.md` | The real local/peer outreach campaign: 1,963 addresses (150 warm + 1,813 wave-2), sent manually by Jeremy from Gmail, one follow-up max. **This is the offer the rebuild spec must be consistent with.** |
| **CONNECT landing page** (live) | https://jpanasuk-netizen.github.io/the-closer/CONNECT_YOUR_LIFE.html — HTTP 200, ~17 KB | "Jeremy Panasuk · Connect Your Life to the Agents" |
| **`local_business_pitch_deck.js` pptx template** (bundled, unused) | `C:\Users\jpana\.grok\bundled\skills\pptx\templates\` + taxonomy entry: 10 pages, "modern startup with a friendly, community-focused neighborhood feel", pastel/cream scheme | A Grok *product* template, never used by any session. The only artifact literally matching "local business pitch." |
| **THE CLOSER / Local Grid Suite** | Grok sessions `01a02d98`, `01a02db2` | Earlier "next-build options" — resume/outreach kit lineage the CONNECT offer grew out of. |
| **Q Streaming 2-offer ladder** | `30-CashWar\Q_STREAMING_LADDER.md` | Ganim-validated ladder ($999 AI Assessment → $1,500-2,000/mo AI Concierge retainer) — the pricing logic a pitch product would follow. |
| **Calculator sites** | `jpanasuk-netizen.github.io` (generatorsizer, solarsizer, weldingcalc, battery-bank-sizer LIVE) | Proof Jeremy ships local/utility web properties. |
| **Fireworks Forever** | Grok session `01a03431` (PALANTIR_FDSE_WARP) | The real local-business story (inventory manager, St. Croix Falls WI) usable as credibility copy. |

## The CONNECT $99.99 offer (verbatim source of truth — do not alter)

> For a flat **$99.99 to start**, I connect your life to an AI agent. Every connection included. After that, any new connection is **$1**. That's it. That's the whole price.
>
> Three stacks: **Grok Bot at your desk** (research, writing, day-to-day work) · **Hermes in the house** (the always-on agent — errands, inboxes, boring work) · **OpenClaw on the wire** (WhatsApp/Messaging, text your agent like a person).
>

**HARD RULE (from `PIPES.md`, standing):** Ret Paladin / YouTube / the 3jsa7 channel NEVER appears in CONNECT offer copy or any offer copy. This reconstruction honors that rule throughout.

## Rebuild spec: `localbiz2pitch` (forward design)


**Offer copy (consistent with CONNECT, no Ret Paladin):**
- Price: $99.99 to start, all connections included, $1 per future connection — identical to CONNECT standard. Never re-price it; the anchor only works one way.
- Pitch frame for owners: "Your business, connected. Answer texts after hours, chase invoices, keep your books moving — your agent does the boring work for $99.99 to start and $1 a connection after that."
- Proof pillars (all real, no invented claims): 20 years Fortune-100 data platforms; 19-of-20 accounts recovered; Fireworks Forever inventory story ($800K+ turnover, 4 FT sales, profit up 6 years); the live landing page.

**Deliverables to build.**
1. **Pitch deck per prospect** — generate with Grok's bundled `local_business_pitch_deck.js` template (10 pages, community-neighborhood mood): cover → the boring-work problem → "your business, connected" → the three stacks translated to shop-floor terms → what $99.99 includes → $1-per-connection model → proof (Fortune-100 + Fireworks Forever + live lab) → what setup looks like → easy out → contact.
2. **One-page offer sheet** (print/PDF for walk-ins + email attachment) — same copy skeleton as `CONNECT_BCC_EMAIL_DRAFT.md`, localized: named towns, owner-first language, text/phone CTA (<phone>).
3. **Prospect micro-list** — 25–50 local businesses; mirrors the CONNECT wave mechanics (personal first, spaced sends, one follow-up, then stop).
4. **Fulfillment = the CONNECT stacks.** Grok Bot (desk work), Hermes (always-on), OpenClaw (WhatsApp/text line). No new infrastructure; each sale is a CONNECT connection with a storefront face.

**Standing rules carried over (30-CashWar):** No send/spend/post without Jeremy. No Done without evidence. Reply monitoring via Gmail ("I built something" subject thread). Finance rows log to `METRICS_DASHBOARD.md` (Pipe B: sent / replies / replies→sales at $99.99).

**Security note (found during this scan, flagged separately):** live API keys and a Discord token are pasted in plaintext in the WSL Grok prompt history (`/home/jpanasuk/.grok/sessions/%2Fhome%2Fjpanasuk/prompt_history.jsonl`). Rotate them and avoid pasting secrets into chat agents.
