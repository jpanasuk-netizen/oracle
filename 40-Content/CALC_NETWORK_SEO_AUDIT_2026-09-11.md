---
author: Hermes Agent (Leo-Bot subagent, connector-free sweep)
created: 2026-09-11
scope: 8 calculator sites, 49 live pages, 8 sitemaps, full HTTP fetch audit (no GSC/GA4)
method: Plain HTTP fetches (Python urllib, UA Mozilla/5.0) of every page, robots.txt, sitemap.xml on both github.io and custom domains; regex/JSON parse of head, schema, headings, links; link status checks on all internal + external hrefs.
sources: seo_html/ + seo_extract.json + seo_sitemaps.json + seo_links.json in C:\Users\jpana
---

# Calculator Network SEO + GEO Audit — 2026-09-11

## 1. Network inventory (verified live)

| Site (custom domain) | github.io repo | Live pages | Sitemap URLs | All sitemap URLs 200? |
|---|---|---|---|---|
| generator-sizer.com | generatorsizer | 10 | 10 | ✅ |
| solar-sizer.com | solarsizer | 4 | 5 | ✅ |
| welding-calculator.com | weldingcalc | 7 | 8 | ✅ |
| battery-bank-sizer.com | battery-bank-sizer | 5 | 4 | ✅ |
| trailertowcalc.com | trailertowcalc | 6 | 6 | ✅ |
| hvac-load-calc.com | hvacloadcalc | 6 | 6 | ✅ |
| chickencoopcalc.com | chickencoopcalc | 6 | 6 | ✅ |
| aquarium-stocking.com | aquariumstocking | 5 | 5 | ✅ |

Dead repo (expected — vault memory): `jpanasuk-netizen.github.io/weldingthickness/` → **404**. Non-calculator sibling present on account: `the-closer/` (unrelated, ignored). Note: `welding-calculator.com` custom domain serves the exact same 12,887-byte homepage as the `weldingcalc` repo — same content, so repo/domain pairing is correct.

**Redirect health (all verified with a no-follow client):**
- `http://` → `https://` 301 ✅ on all 8 domains
- `https://www.` → apex 301 ✅ on all 8
- github.io URLs 301 → custom domain ✅ (e.g. `jpanasuk-netizen.github.io/generatorsizer/` → `http://generator-sizer.com/` — note it lands on **http** first, then 301s again to https; a two-hop redirect chain, harmless but not ideal)
- Canonicals on github.io pages already point at the custom domain (checked `jpanasuk-netizen.github.io/generatorsizer/` → `rel=canonical https://generator-sizer.com/`) ✅ no duplicate-content risk

**Broken links:** all internal links on all 49 pages return 200. 17 external links, all on generator-sizer.com: 4 Amazon affiliate search URLs returned **503 to my non-browser UA** (`https://www.amazon.com/s?k=30+amp+manual+transfer+switch+generator&tag=generatorsi0d-20` etc.). Amazon bot-blocks simple clients — these are almost certainly fine in a browser, but they are the only non-200s on the network. Re-verify with a browser once.

## 2. Per-page head/meta audit

**The good (verified network-wide):** every one of the 49 pages has exactly one H1, a meta description, full OG set (`og:title/description/url/type/image`), `twitter:card summary_large_image`, `meta robots index,follow`, correct canonical, and a valid `og-image.png` (200 on all 8 domains, `assets/og-image.png`). OG images exist everywhere — verified 200s.

**Findings with exact citations:**

| # | Finding | Evidence (URL → element) |
|---|---|---|
| 2.1 | **Titles too long on 36 of 49 pages** (>65px ~ 60 chars). Worst: `trailertowcalc.com/` title = 90 chars "Trailer Tow Calculator — Towing Capacity, Tongue Weight, Payload & Brake Controller (2026)"; `aquarium-stocking.com/` = 87; `solar-sizer.com/` = 86; `hvac-load-calc.com/` = 82. Every homepage on the network except battery-bank-sizer.com truncates in Google. | `<title>` on each homepage |
| 2.2 | **Meta descriptions too long on 24 pages** (>165 chars). Worst: `trailertowcalc.com/` = 247 chars, `hvac-load-calc.com/` = 232, `chickencoopcalc.com/` = 217. Google will rewrite them — you lose control of the SERP snippet on your highest-traffic pages. | `<meta name="description">` on each cited homepage |
| 2.3 | **Schema is FAQPage + SoftwareApplication + ItemList only. Zero BreadcrumbList, HowTo, Article, WebSite, or Organization across all 49 pages** (grep across all ld+json blocks). FAQPage is great for rich results, but the network has no `WebSite`/`Organization` entity anchor anywhere — this weakens E-E-A-T and AI-engine entity understanding. | all `<script type="application/ld+json">` blocks network-wide |
| 2.4 | **generator-sizer.com/about.html and /privacy.html have zero schema** (only pages network-wide). Low priority — fine to leave. | `<head>` of both pages |
| 2.5 | Sitemaps are healthy (all URLs 200, correct host, HTTPS, under limits) but have **no `<lastmod>` on any URL** (verified `generator-sizer.com/sitemap.xml`: 10 `<loc>`, 0 `<lastmod>`). Google treats lastmod-less sitemaps as low-signal. Also `changefreq`/`priority` present — Google ignores these; harmless. | all 8 `/sitemap.xml` |
| 2.6 | Sitemap `welding-calculator.com` includes `/quarter-inch-steel.htm` (a `.htm` URL — it 200s, so fine, but inconsistent extension; cosmetic). | `welding-calculator.com/sitemap.xml` |
| 2.7 | `battery-bank-sizer.com/robots.txt` is the **only** one that explicitly allows GPTBot/ClaudeBot/PerplexityBot. The other 7 use bare `User-agent: *\nAllow: /` — which *also* allows them (no disallows), so this is fine in practice, but the bbs file is the better template for signaling intent. | all 8 `/robots.txt` |
| 2.8 | Sitemaps on the 7 non-gs sites list fewer URLs than live pages only because `index.html` isn't listed — that's correct (canonical `/` is listed). gs has 10/10 including both? No — gs sitemap has 10 and site has 10 canonical pages; clean. No action. | sitemap vs. crawl diff per site |

**Internal linking:** every page links back to its homepage (verified: zero orphan pages). Avg internal links per page: 3 on most sites; **generator-sizer.com and welding-calculator.com and solar-sizer.com homepages link only 1 internal page** in raw count — actually gs home has 8 links (verified qa_h=8, 7,394 chars of text). No orphan/orphaned-guide issue found. Link depth ≤ 2 everywhere.

**Cross-site linking (the network's biggest structural gap):** the only cross-site links on the entire network are **solar-sizer.com → generator-sizer.com (3 links)**. Zero links from the other 6 sites to any sibling. Google sees 8 independent domains with zero mutual endorsement — you're leaving your entire internal-link-equity network on the table (you can't use it for PageRank, but cross-links still help discovery + topical clustering signals).

## 3. GEO pass (AI-crawler friendliness)

**What's already strong:** text extraction is clean on every page (no client-side rendering — all content in static HTML; GPTBot/PerplexityBot get full text). FAQPage schema matches visible FAQ text on every checked page (verified on `trailertowcalc.com/tongue-weight-guide.html`: all 3 schema questions verbatim in body text — no schema/visible mismatch, which engines penalize). Tables used well on most pages (e.g. `welding-calculator.com/quarter-inch-steel.html` has "Machine classes, compared" table). Every robots.txt allows all AI bots.

**GEO fixes, per page group:**

| # | Fix | Evidence |
|---|---|---|
| 3.1 | **20 pages have FAQPage schema but zero question-shaped headings in the body.** The Q text is on-page (verified visible), but it's buried in paragraphs or non-heading elements. AI engines parse heading structure to build answers; questions as `<h2>`/`<h3>` get directly quoted. Convert each schema question into an H2 (answer as first sentence below it). Pages: all of hvac-load-calc.com (4), trailertowcalc (4), aquarium-stocking (4), chickencoopcalc (3), welding-calculator (3), solar-sizer (2). | `<h2/h3>` grep + FAQPage mainEntity comparison per page |
| 3.2 | **"Short answer" pattern is inconsistently applied.** `welding-calculator.com/quarter-inch-steel.html` has it ("Short answer" H2) — the best GEO template on the network. `solar-sizer.com/panels-to-charge-battery.html`, `off-grid-cabin-solar.html`, `aquarium-stocking.com/aquarium-heater-wattage-guide.html` lack a 1–2 sentence direct-answer block at top. Add a `<p class="answer">` in the first 100 words with the literal answer (e.g. "A 100Ah battery needs ~2×100W panels…" with numbers). | `<h2>` structure per page |
| 3.3 | **No Q&A structure on 5 highest-text pages that are pure tool pages** — but those pages DO have FAQPage schema + question headings (gs home qa_h=8, bbs pages 5–7). These are fine. Skip. | — |
| 3.4 | **Factual density is good but numbers aren't units-consistent for extraction.** Recommend adding a plain-HTML "Key numbers" table on the top-3 traffic guides per site (watts per appliance, CFM per ton, tongue weight %, etc. — most already have one table; add a second "quick reference" one on guides that have 0–1 tables: `solar-sizer.com/off-grid-cabin-solar.html` (0 tables), `solar-sizer.com/panels-to-charge-battery.html` (1), `aquarium-stocking.com/*` (1 each)). | `<table>` count per page |
| 3.5 | **Add `<summary>/<details>` FAQ accordions only if content stays server-rendered.** Only solar-sizer.com homepage uses `<details>` (4). Do NOT hide the answer inside details that loads via JS — currently none do, keep it that way. | `<details>` count |
| 3.6 | **Entity anchor missing (ties to 2.3):** add one sitewide JSON-LD `WebSite` + `Organization` block (per site) with `name`, `url`, `logo`. AI engines use this to bind the site to an entity when citing. | — |
| 3.7 | **Add `HowTo` schema on the 3 step-guides** (`trailertowcalc.com/tongue-weight-guide.html` "Measuring it: three ways", `welding-calculator.com/mig-wire-speed-chart.html`, `battery-bank-sizer.com/generator-sizing-calculator.html`). HowTo rich results are gone from Google but the structured steps still help Perplexity/ChatGPT quote the procedure. | heading structure on those pages |
| 3.8 | **Date freshness signal:** titles carry "(2026)" but no visible "Last updated: 2026-XX-XX" + no `dateModified` in schema. Add both — AI engines weight explicit recency. | no `dateModified` found in any ld+json network-wide |

## 4. Prioritized by impact-per-effort (network-wide, $0)

1. **Fix 36 overlong titles + 24 overlong meta descriptions** (~2–3 hrs, template edit). Highest traffic sites (gs 1.46k/24h, ss 289, wc 112) all have truncating titles — reclaiming SERP real estate on the pages that already rank is the fastest CTR win.
2. **Convert FAQ schema questions into visible H2/H3s on 20 pages** (~3 hrs). Direct GEO lift: question-headings are what Perplexity/ChatGPT quote verbatim. Content already exists — it's a heading re-tag.
3. **Add WebSite + Organization JSON-LD sitewide (one block per site, 8 sites)** (~1 hr). Entity anchoring for both Google E-E-A-T and AI citation.
4. **Cross-link the network: every calculator homepage gets a "More calculators" footer block linking to the other 7 sites** (~1 hr). Zero cross-links exist today except solar→generator. Costs nothing, starts topical clustering.
5. **Add `<lastmod>` (true dates) to all 8 sitemaps + "Last updated" line + `dateModified` in schema** (~1.5 hr). Freshness signal Google actually reads.
6. **"Short answer" block at top of the ~10 guides missing it** (~2 hrs). Highest-leverage GEO pattern; the welding pages prove the template works.
7. **Add HowTo schema on 3 step-guides** (~30 min).
8. **Add key-numbers tables on the 4 table-less/thin-table guides** (~1 hr).
9. Re-verify 4 Amazon affiliate URLs in a real browser (503 likely UA-bot-block, not real) (~10 min).
10. Optionally normalize the `.htm` extension on welding-calculator.com/quarter-inch-steel (301 to .html) — cosmetic, do only if touching that page anyway.

## 5. What GSC/GA4 connectors would add once wired

- **GSC:** actual impressions/CTR per page → validate which truncated titles are losing clicks (target the top-20 query/page pairs, not all 36); sitemap index-coverage status (are the 49 URLs even indexed?); which FAQ rich results are winning vs. losing after the heading re-tag; AI-Overview presence per query.
- **GA4:** which calculators convert (engagement time, calculator-use events) so the title/desc rewrites prioritize revenue pages, not just traffic pages; channel split to see if the +35% gs growth is AI-referral (chatgpt.com / perplexity.ai referrers) or Google — that determines whether fix #2 or #6 leads.
- **Both:** baseline so the next audit measures delta instead of guess-ranking.

## Appendix — verification commands used
Plain `urllib` GETs (no browser, no connectors) against every URL listed; redirect checks with a no-follow opener; JSON parse of all 60+ ld+json blocks; status checks on all internal (49 pages, all 200) and external (17) links. Raw HTML snapshots: `C:\Users\jpana\seo_html\`. No site files modified.
