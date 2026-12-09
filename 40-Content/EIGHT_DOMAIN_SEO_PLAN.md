# EIGHT_DOMAIN_SEO_PLAN.md — Full-network optimization audit
Created: 2026-09-11 · Owner: Leo lane · Status: DRAFT — every build item gated [Jeremy's yes]. No repo changes made.
Framework: seo-agent 8-task loop (Prompt Hunter → Citation Tracker → Content Researcher → Page Writer → Publisher → Optimizer → Backlink loop → Intel feedback).
Sources audited: local clones `%LOCALAPPDATA%/Temp/{gs,ss,wc,bbs,cc,aq,tt,hv}` (title/H1/schema/canonical/word-count/internal-link crawl, 2026-09-11), CALC_NETWORK_SERP_PLAN.md, NICHE_SITES_OPS.md, KEYWORD_AUTORESEARCH_PLAN.md, live SERP spot-checks.
⚠ Treg volume layer was NOT reachable from this session — every keyword below carries a TREG-VOLUME-CHECK flag before build.

## Network-wide crawl findings (task 6 Optimizer pass)
- **Schema**: every content page on gs/ss/wc/cc/aq/tt has JSON-LD; **bbs has zero schema on all 3 pages and no canonical tags anywhere** — worst technical state on the network.
- **Canonicals**: bbs missing entirely; all other sites clean.
- **Internal-link density**: bbs index has 0 internal links; hv/duct-cfm (4), wc/mig-wire-speed-chart (4) and wc/tig-amps (5) are thin; gs/ss are healthy (5–16/page).
- **Word counts vs top-3 SERP**: gs pages (661–1,404 words) match/beat SERP leaders; the thin spots are wc/mig-wire-speed-chart (181 words — SERP leaders are 800+ chart pages), wc/tig-amps (211), ss/panels-to-charge-battery (337), ss/off-grid-cabin (448), aq pages (370–428), cc/feed-cost (369).
- **Title ↔ query match**: gs/ss/wc/cc/tt/hv titles are exact-query aligned. bbs titles are branded/generic, not query-matched.

---

# RANKED BY ROI

## #1 — battery-bank-sizer.com (highest ROI: worst technical state + sits on the "battery bank" money cluster)
On-page state: 3 pages; no schema, no canonicals, index = directory page with 0 internal links; titles don't match queries ("Battery Bank Sizer — Off-Grid Battery Bank Directory (2026)"; "Generator Sizing Calculator — What Size Generator Do I Need?").
ONE buyer-intent keyword (no dedicated page): **"how many batteries do I need for off-grid"** — SERP check 2026-09-11 shows calculators + dated forum threads ranking (soft targets per EMD doctrine); our calculator IS the answer, it just has no content page targeting the query. TREG-VOLUME-CHECK required.
Quick-wins:
- Add JSON-LD (WebApplication + FAQ) + rel=canonical to all 3 pages. [Jeremy's yes]
- Internal-link pass: index → generator-sizing-calculator and → sister sites (gs "generator side of backup power", ss "solar panel side"); calculator page → index. Currently 0–2 links/page. [Jeremy's yes]
- Rewrite index title to match query cluster: "Battery Bank Size Calculator — How Many Batteries Do You Need? (2026)". [Jeremy's yes]
- Content refresh: index 379 words → 900+ with load-list table (published-spec data only). [Jeremy's yes]
This week: schema/canonical/internal-link/title fixes (pure edits). Next week: dedicated "how many batteries for off-grid" guide page [Jeremy's yes] + Treg volume check first.

## #2 — welding-calculator.com (fastest content wins: two pages are 181/211 words against 800+ SERP leaders)
On-page state: 8 pages, schema+canonical clean, titles query-aligned; mig-wire-speed-chart.html = 181 words (top-3 SERP pages are full charts, 800+), tig-amps-thickness.html = 211; internal links 4–5 on those two pages vs 8–12 elsewhere.
ONE buyer-intent keyword (no dedicated page): **"what amps to weld 1/4 inch steel (MIG)"** — already named in SERP plan §1 but quarter-inch-steel.html targets "what size welder" (a different query). Dedicated MIG-amps-per-thickness chart page (calculator data = unique chart, Borja step 2). TREG-VOLUME-CHECK required.
Quick-wins:
- Refresh mig-wire-speed-chart.html 181 → 800+ words (chart table + ipm-by-wire-diameter rows from calculator data; no invented specs). [Jeremy's yes]
- Refresh tig-amps-thickness.html 211 → 600+ words; add 3 internal links from duty-cycle + quarter-inch pages. [Jeremy's yes]
- Internal-link additions: quarter-inch-steel → mig-wire-speed-chart ("matching wire speed for 1/4\" steel"); weld-cost-calculator → best-beginner-welder ("what the annual filler cost buys"). [Jeremy's yes]
This week: the two content refreshes + links. Next week: MIG-amps chart page [Jeremy's yes]; backlink pitch (task 7) — 1/4"-steel articles → match-URL the thickness/chart pages, draft-only outreach.

## #3 — solar-sizer.com (thin pages on a proven keyword cluster; SERP plan keywords exist but pages under-run them)
On-page state: 5 content pages, schema+canonical clean, titles query-aligned. off-grid-cabin-solar.html = 448 words (SERP plan's named flagship keyword "what size solar system for off grid cabin" — top results run 1,500+); panels-to-charge-battery.html = 337; internal links 5/page vs gs's 10+.
ONE buyer-intent keyword (no dedicated page): **"solar panel sizing calculator for rv/camper van"** (SERP plan §1, already validated as weak-competition displacement play). No page exists. TREG-VOLUME-CHECK required.
Quick-wins:
- Refresh off-grid-cabin-solar.html 448 → 1,200+ (match top-3 length + system-size table; published data only). [Jeremy's yes]
- Refresh panels-to-charge-battery.html 337 → 700+. [Jeremy's yes]
- Internal-link additions: index → off-grid-cabin anchor "off-grid cabin solar sizing"; how-many-solar-panels → panels-to-charge-battery; add cross-site footer link to bbs ("battery bank side"). [Jeremy's yes]
This week: both refreshes + links. Next week: RV/van sizing page [Jeremy's yes]; cabin-blog backlink pitches (match-URL, draft-only).

## #4 — hvac-load-calc.com (priority site per KEYWORD_AUTORESEARCH_PLAN; healthy base, biggest commercial upside)
On-page state: 4 pages, schema+canonical clean, titles query-aligned, index 837 words. Thin internal links on duct-cfm (4).
ONE buyer-intent keyword (no dedicated page): **"what size AC unit for a 2,000 sq ft house"** — SERP check 2026-09-11: Carrier/American Standard/energy-company pages, mostly rule-of-thumb; our calculator + Manual-J framing is the differentiator (mikestrives stage-3 edge). TREG-VOLUME-CHECK required.
Quick-wins:
- Internal-link additions: index → duct-cfm-chart ("already know the tonnage? get the duct CFM"), index → mini-split-room-size, index → electric-baseboard-watts (hub currently links 8 — verify all three spokes link back). [Jeremy's yes]
- Schema check: add FAQPage to index and mini-split pages if absent. [Jeremy's yes]
- Content refresh target: mini-split-room-size.html 555 → 900+ (room-by-room BTU table). [Jeremy's yes]
This week: internal links + schema. Next week: "AC size for 2,000 sq ft" page [Jeremy's yes] + About/E-E-A-T page if missing (Dulait trust signals). TREG volume check before build.

## #5 — generator-sizer.com (flagship — healthiest site; execute the existing SERP plan §4 items)
On-page state: 9 content pages, schema+canonical clean, 661–1,404 words (matches top-3 SERP lengths), internal links 9–16/page. Titles exact-query. Nothing broken — this site is pure execution.
ONE buyer-intent keyword (no dedicated page): **"what size generator for a 2,000 sq ft house"** (SERP plan §1 #1, never built). Also note whole-house-generator-sizing.html covers central-AC angle — check create-vs-optimize before adding. TREG-VOLUME-CHECK required.
Quick-wins (already gated in SERP plan §4 — carried forward):
- Tighten internal-link anchors per SERP plan §3 on the 6 live pages. [Jeremy's yes]
- Publish flagship guide "What Size Generator Do I Need?" with self-canonical. [Jeremy's yes]
- Optimize /best-portable-generators against "best portable generator for home backup power". [Jeremy's yes]
This week: all three SERP-plan §4 items. Next week: repurposing chain steps 2–7 (one/day max) + the 2,000-sq-ft page [Jeremy's yes].

## #6 — chickencoopcalc.com (small site, healthy structure, needs BOFU expansion)
On-page state: 4 pages, schema+canonical clean, titles query-aligned. feed-cost guide 369 words is thin vs SERP (homeguide ~1,500+ with full cost tables).
ONE buyer-intent keyword (no dedicated page): **"chicken coop cost calculator / cost to build a chicken coop"** — SERP check 2026-09-11 shows dedicated cost calculators ranking (backyardchickenshub, chickencoopsizecalculator); a calculator page is our exact format. TREG-VOLUME-CHECK required.
Quick-wins:
- Refresh chicken-feed-cost-guide.html 369 → 900+ (per-flock-size cost table from calculator math). [Jeremy's yes]
- Internal-link additions: best-coops-6-hens → feed-cost ("what 6 hens cost per month"); winter-heat-lamp → best-coops ("coops that handle winter without heat"). [Jeremy's yes]
- Schema: verify Product/ItemList on best-coops page has offers data. [Jeremy's yes]
This week: feed-cost refresh + links. Next week: coop-cost calculator page [Jeremy's yes].

## #7 — aquarium-stocking.com (smallest page count; solid titles, thin depth)
On-page state: 3 pages, schema+canonical clean. Both guides 370–428 words vs SERP leaders 1,000+ (fishlore/seriousshrimp-style depth). Internal links 5–6/page.
ONE buyer-intent keyword (no dedicated page): **"best filter for a 20 gallon tank"** — SERP check 2026-09-11: Reddit/Amazon/forum threads dominate, no clean dedicated guide page — classic soft-target displacement. Buyer adjacency: filters are purchased same-day as stocking decisions. TREG-VOLUME-CHECK required.
Quick-wins:
- Refresh how-many-fish-per-gallon.html 428 → 900+ (gallon-rule table by common species, calculator data). [Jeremy's yes]
- Refresh aquarium-heater-wattage-guide.html 370 → 700+ (watts-per-gallon table by tank size). [Jeremy's yes]
- Internal-link additions: index → both guides with exact-query anchors; add llms.txt cross-mention of sister sites. [Jeremy's yes]
This week: both refreshes + links. Next week: 20-gallon filter guide [Jeremy's yes].

## #8 — trailertowcalc.com (healthy 4-page site; least urgent — rank lowest only because nothing is broken)
On-page state: 4 pages, schema+canonical clean, titles query-aligned, 482–678 words (acceptable vs SERP but below the 1,000+ leaders).
ONE buyer-intent keyword (no dedicated page): **"what size truck do I need to tow a travel trailer"** — SERP check 2026-09-11: calculators + blog guides mixed, ours is the only one combining GCWR/payload/tongue-weight math. TREG-VOLUME-CHECK required.
Quick-wins:
- Refresh towing-capacity-explained.html 482 → 1,000+ (match top-3 length; worked-example table). [Jeremy's yes]
- Internal-link additions: index → all three spokes with exact-query anchors; best-hitches → tongue-weight-guide ("hitch rated for your tongue weight"). [Jeremy's yes]
- Schema: add Vehicle/HowTo where applicable on guide pages. [Jeremy's yes]
This week: internal links + schema. Next week: truck-size page [Jeremy's yes]; refresh the other two guides.

---

## seo-agent 8-task mapping (this cycle)
1. Prompt Hunter: 8 keywords above, all TREG-VOLUME-CHECK pending.
2. Citation Tracker: unverified URL rule — no roundup lists claimed; survey required before outreach (draft-only).
3. Content Researcher: top-3 lengths captured per thin page (wc/ss/aq/cc/tt).
4. Page Writer: all build items [Jeremy's yes]; no invented specs — calculator/published data only.
5. Publisher: nothing publishes without the gate (draft only this cycle).
6. Optimizer: crawl findings in header table = this week's refresh list.
7. Backlink loop: match-URL pitches (wc chart, ss cabin) — draft-only, no exchanges.
8. Intel feedback: file a row in marketing-intel-log.md after this audit ships.

## This week (pure edits — no new pages, gated)
1. bbs: schema + canonicals + internal links + title rewrite [Jeremy's yes]
2. wc: mig-wire-speed-chart + tig-amps refreshes + 3 internal links [Jeremy's yes]
3. gs: SERP plan §4 items 1–3 (anchors, flagship guide, money-page optimize) [Jeremy's yes]
4. Network-wide: internal-link additions listed per site [Jeremy's yes]

## Next week (new pages — each gated, one per day max per site, publish-slow rule)
5. ss: cabin + battery-page refreshes ship, then RV/van page [Jeremy's yes]
6. hv: AC-size-2000-sq-ft page + mini-split refresh [Jeremy's yes]
7. cc: coop-cost calculator page [Jeremy's yes]
8. aq: 20-gallon filter guide [Jeremy's yes]
9. tt: truck-size page [Jeremy's yes]
10. bbs: how-many-batteries guide [Jeremy's yes]
11. Treg volume checks for all 8 gap keywords before any of 5–10 builds.
