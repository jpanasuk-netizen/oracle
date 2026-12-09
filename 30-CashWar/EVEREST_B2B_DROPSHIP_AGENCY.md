# Everest Chris — "B2B dropship agency on autopilot (Hermes)" — full guide

Source: https://x.com/everestchris6/status/2098427470156558484 (article 2098427463361810432, 2026-09-11)
Scam check: Mixed. The guide itself is a detailed, real playbook (he built this pattern). Ends with a Telegram funnel ("join here for more value") — skip it. Built FOR Hermes, which is literally our stack. Heavy overlap with our Pipe D (Bloomer local-biz demos) — this is Pipe D with a physical product + monthly subscription instead of a $99.99 website demo.

## The model
Sell physical products to local businesses (sidewalk screens, lit signs, neon, menu boards, patio heaters). Cold pitch killer: the owner sees the product IN THEIR OWN SHOP via an AI render from their listing/Instagram photo — nothing to imagine.

**The loop:** find shops → render product into their photo → per-shop page → postcard mailed → order fires supplier (blind ship) → screen arrives pre-configured → monthly content subscription.

## The Hermes setup (exact house-stack match)
- **One table** (row per shop): name, address, owner, category, storefront photo, render URLs, page URL, postcard ID, order ID, tracking, status. Every step reads/writes it.
- **One skill per step**, each reads the table → does one function → writes back → hands off.
- **Three manual gates** (money or reputation): page before postcard mails, supplier order before placed, monthly creatives before push. Everything else runs.
- Tools: Google Places API (list w/ exterior-photo filter), an image EDIT model (not generate — keeps every pixel except the product), page template + deploy (one template, one route per shop), print+mail API (print.one/lob/postgrid/postalytics), blind-dropship supplier with API (CJ) or browser-filled checkout.
- Review-count filter: <15 = too new, >200 = chain/busy — drop both. Expect to lose ~⅓ of list.
- No-retry rule on supplier rejection: it's telling you something (stock, region).
- QR codes: never AI-generate (look right, don't scan) — use a real generator endpoint.
- Second product goes to the SAME shops (photos/page/address/order history already on file).
- Start: one city, one category, 30-50 listings. Look at every render yourself before first postcard.

## Economics
One-off sale (screen ~$300-500 unit) + monthly signage subscription (content pushed over wifi) = recurring. Monthly loop: Hermes drafts 3 creatives from owner's Instagram/menu → approve → push. Landing page becomes owner's control panel.

## HOUSE FIT (Leo assessment)
- **Direct Pipe D upgrade path**: Bloomer demos (Harms Way, Geissler Plumbing, etc.) already built the per-shop page pattern and the doorstep pitch. This adds: physical product, postcard (replaces doorstep), and MONTHLY RECURRING revenue.
- **What we already have**: Hermes fleet ✓, page template pattern ✓, per-shop demo pages ✓, local outreach skill (local-demo-outreach) ✓.
- **What's needed**: Google Places API key (have GCP project already), image-edit model (TapRoot's Qwen/GLM can do edits), print+mail account (~$1-2/postcard), CJ dropshipping account, Whop/payment for order form.
- **Cost to pilot**: ~$50-100 (postcards for 30 shops + one sample unit if ordering for self). Payback: one $99.99-499 screen sale covers pilot.
- **Risks**: postcard spam perception (gated by page-approval), supplier reliability, and the monthly content promise requires actual ongoing creative work (our ad-machine chain could produce it).
- **Verdict**: STRONG candidate to merge with Pipe D — same prospects, bigger ticket, recurring. Needs: Jeremy picks city+category, approves API accounts, orders one sample unit.

## PIPE D UPGRADE EVAL (Leo bizdev, 2026-09-11 — DRAFT, no spends, no outreach)

### 1. Model comparison
| | Bloomer demo (current Pipe D) | Everest model (upgrade) |
|---|---|---|
| Offer | $99.99 website demo, one-time | Physical product (sidewalk screen/sign ~$300-500) + AI render into their own storefront + postcard + monthly content subscription |
| Pitch mechanism | Doorstep, Jeremy's phone shows demo page | Postcard QR → per-shop page with THEIR shop in the render — cold-friendly, no doorstep required |
| Revenue shape | One-time $99.99 | One-time product sale + recurring monthly (content push over wifi) |
| Effort per close | High (in-person, one town at a time) | Automatable funnel per row of one table; doorstep pitch survives as warm close |
| Dependency | Jeremy's time on doorsteps | Supplier reliability, postcard cost, monthly creative production (we have the ad-machine chain) |

Everest keeps everything we built (per-shop pages, outreach skill, Hermes fleet) and swaps the $99.99 one-time for a bigger ticket + recurring. The doorstep pitch isn't discarded — it becomes the warm close after the postcard/render warms the prospect.

### 2. Recommendation: MERGE (into Pipe D), not parallel
- Same prospects: Bloomer/Eau Claire shops we already demo — the render + postcard is a second shot at the exact list, not a new market.
- The AI-Tier check (PIPES.md) already flags D's $99.99-only offer as underpowered; this adds the A1-style bigger-ticket tier without changing the prospect list.
- Parallel would split Leo/Grok swarm attention for zero new-asset benefit — every Everest asset (page template, table, render step) is a Pipe D asset.
- Sequencing: run Everest as the NEXT-TIER offer inside D on NEW prospects (review-count 15-200 filter), keep $99.99 demo as the low-rung fallback for shops that balk at hardware. B↔D non-contamination rule unaffected.

### 3. Minimal pilot plan (draft — requires Jeremy sign-off before ANY spend/outreach)
- City: Bloomer/Eau Claire WI (existing demo relationships + postcard is cheap locally).
- Category: ONE — restaurants/cafes (menu boards + sidewalk screens fit; Instagram/menu photos make renders and monthly creatives easy).
- List: 30-50 shops from Google Places with review-count filter 15-200; expect ~⅓ loss → ~20-33 qualified.
- Funnel: Places list → AI render into storefront photo → per-shop page → Jeremy eyeballs every render (gate 1) → postcard with QR → order fires CJ blind-ship (gate 2) → screen arrives pre-configured → monthly creatives (gate 3).

### 4. Cost estimate (line-by-line, DRAFT prices — verify before purchase)
| Line | Est. cost | Own / Buy |
|---|---|---|
| Postcards, 30-50 units, print+mail API (print.one/lob/postgrid/postalytics) | ~$1-2/card → **$30-100** | BUY (new account; Jeremy picks vendor) |
| Sample sidewalk screen unit, self-ordered to verify supplier chain | **$300-500** (skippable: start postcards-only and order on first customer paid) | BUY (only with Jeremy approval) |
| Google Places API key | ~$0 pilot volume ( Places $5/1k, well under free tier at 50 lookups) | Own-ish (GCP project exists; need key created) |
| Image-edit model (Qwen/GLM via TapRoot) | $0 incremental | OWN |
| Page template + deploy (GitHub Pages, existing bloomer-demos pattern) | $0 | OWN |
| QR generator endpoint | $0 | OWN (real generator API, never AI) |
| CJ dropshipping account | $0 to open | BUY (free; account creation = Jeremy) |
| Payment/order form (Whop or Stripe) | $0 setup + standard fees | Own (H blocked only on Whop login) |
| **Pilot cash exposure** | **~$30-100 postcards-only path** (recommended first step); ~$330-600 if sample unit included | |

### 5. Do-not-do
- No spends, no account signups, no postcards, no outreach without Jeremy's explicit OK.
- No invented prices in any Jeremy-facing pitch — all estimates above get re-verified at vendor signup.
- Keep B (CONNECT) offer copy out of anything sent to D prospects.

