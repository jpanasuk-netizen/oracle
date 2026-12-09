# Niche Site Ops Playbook — operating procedures
Source: affiliatenichesites.com ($4M+ referred revenue). Created 2026-09-04. Companion to NICHE_SITES_PLAN.md (which sites) — this is HOW we run each one.

## STAGE 0 — VALIDATE (before domain/build, $0, 1-2 hrs)
Checklist (ALL FOUR must pass, any fail = park the niche):
- [ ] SEARCH INTENT: ≥3 buying-intent keyword patterns (reviews/comparisons/alternatives/best-of/guides) with volume. Tool check: Treg keywords.volume (token refresh needed) or manual Google check.
- [ ] AUDIENCE CARE: ≥3 recent complaint threads in the niche's subreddit/forums about the exact problem our tool solves. Log links.
- [ ] MONETIZATION: named affiliate program with ≥10% or ≥$25 payout, OR Amazon products ≥$50 in the niche. Confirm program is open to new affiliates.
- [ ] DISTRIBUTION: named communities (subreddits/forums with active threads in last 7 days) where the audience gathers. No community = no distribution = park it.
Output: VALIDATION_<niche>.md in sites/<niche>/ with evidence links.

## STAGE 1 — BUILD (Cynthia's pipeline, 1-2 days)
- Calculator/tool first (ai-web-build quality bar), 3 BOFU articles, SEO skeleton (sitemap/robots/llms.txt/schema), git init.
- Wattage/spec values: published manufacturer data only. No invented numbers (charter).
- Affiliate slots as placeholders until program approval — never ship links pre-approval.

## STAGE 2 — LAUNCH (Jeremy gates; checklist per site)
- [ ] Jeremy approves publish
- [ ] GitHub Pages + HF Space twin (packet-twin pattern)
- [ ] Domain decision: .com via Porkbun/Namecheap or github.io first (Jeremy's call per site)
- [ ] Search Console verify + sitemap submit + request indexing all pages
- [ ] Bing Webmaster import (week 2)

## STAGE 3 — INTELLIGENCE LOOP (the two-engine, weekly, 30 min)
- Reddit/forum scan: 3 newest complaint threads. Answer 2-3 GENUINELY (no links unless truly the right tool). Log: problem language (verbatim phrases = our copy), recurring questions → new calculator/article ideas.
- Monthly: affiliate program performance check; kill/pivot decision per 14-day rule (no clicks after real distribution = rebuild or drop).

## STAGE 4 — COMPOUND
- Every validated niche feeds the next: hub expansion (GeneratorSizer ← Battery Bank Sizer model), internal links between network sites where genuinely relevant, shared llms.txt mentions.
- Content roadmap: BOFU pages mapped per site (reviews/comparisons/alternatives/best-of/guides/resources — the six page types).
- Performance review per site monthly: queries, clicks, affiliate clicks, $ → feed PIPES.md and 70-Finance/KPI_SCORECARD.md.

## Cadence (network)
- 1 new site per 2-3 days while Tier 1+2 last. Weekly: intelligence loop per live site. Monthly: kill/pivot review.


## AI-SEO publishing loop (Nicholas Dulait, 0→1,550 clicks/3mo via Claude — x.com/NicholasDulait/status/2096137263897780437)
Verified case: 1,550 non-branded clicks, 1.36M impressions, avg pos 20.8, first click ~2-3 months after launch. Survived Aug 2026 spam update with AI-created pages — "the process matters more than who typed the HTML."

The loop (each step feeds the next):
1. **Connect the builder to the site** — Claude Code finds the CMS, walks through API keys (no technical background needed; the skill is not giving up).
2. **Business-intent keywords** — "find all money-making keywords my business can realistically rank on" → the MUST-target list.
3. **ONE page template, most time here** — every future page inherits it. Shortcut: view-source a page you admire → paste to Claude → "I want this" → iterate until yours.
4. **Per keyword: create or optimize?** — check sitemap: existing page → optimization plan; none → creation plan matching current SERP best practices. (Templateable/lookalike keywords = one page duplicated many times.)
5. **Publish SLOW, deliberately** — 3 pages/day on a barely-crawled site = 90% unindexed = spam signal. Look like a brand worth crawling: about page, legal pages, named authors, real opinions. Earn cadence.

The honest caveat: "15 min/week" is a dividend of ~6 months of stabilization (half a year of garbage first, even with an SEO consultant). One site, one niche — anecdote not study. Final loop: approve → publish → request indexing in GSC. **"Steal the template. The moat was never the tool."**

HOUSE MAPPING: our network already has the Vault INDEX + llms.txt pattern (brand-trust signals), calculators = templateable pages (duplicatable per keyword — exactly step 4's "lookalike keywords" play), and Cynthia's build pipeline = step 3. Apply: (a) publish cadence SLOW — max 1-2 pages/day/site until indexed; (b) per-keyword create-vs-optimize check against each site's sitemap; (c) one polished page template per site, inherited by all future pages; (d) named-author/About/legal pages on every site BEFORE mass pages.

## Google Docs SEO hack (hridoyreh, x.com/hridoyreh/status/2095104922601902334)
1. Find low-competition keyword. 2. Create a PUBLIC Google Doc targeting it. 3. Optimize (title, headings, body). 4. Publish/share publicly. 5. Share on social. The doc can rank page 1 (Google loves its own properties) → free link + traffic to your site.

Assessment: REAL but limited. Works for genuinely low-comp long-tails; docs rank fast but rarely STICK vs real sites, and conversion is weak (a Doc can't hold calculators/affiliates).
HOUSE USE: not a core strategy — a distribution tactic. Use for: (a) launch-day juice per niche site — a public "companion doc" (e.g., "Generator Wattage Reference Chart 2026 — free, printable") targeting the keyword + linking the calculator; (b) extra SERP real estate (own 2 results for one keyword); (c) zero cost, 10 min per doc.
Rules: real content only (no thin spam — Dulait's spam-signal lesson applies), one doc per site max, link naturally.


## Local SEO / GBP system (Sarvesh, 14yr home-services SEO — x.com/bloggersarvesh/status/2096231419874005474)
20-prompt ChatGPT-Astra system, 14 yrs of local SEO (plumbers/HVAC/lawyers). Full prompt set in quoted article (x.com/i/article/2095839932980043776). Deploy order: W1 GBP categories+attributes · W2 reviews+GBP posts · W3 services/description/photos · W4 keyword gap + GSC analysis · W5-6 city pages + review sentiment.

**House relevance: B2B lead-gen upgrade for the calculator network.**
Our Tier-1/2 calculator sites target homeowners AND the service operators (boringmarketer 21-list: generator service, HVAC, drain, etc.). Those operators LIVE on GBP. Two plays:
1. **Sell local-SEO-as-a-service to the operators** (Q Streaming extension): run this exact 20-prompt system for generator techs, HVAC companies, welders — $500-1500/mo per operator. We already have the traffic (our calculators) + the system (these prompts) + the agents (fleet).

KEY OPERATIONAL PIECES (steal verbatim):
- GBP category mapping vs map-pack competitors (fastest local win — one secondary category = new search set)
- Review VELOCITY over count (15/mo beats 200 stale) — review strategy = asking happy customers to mention service+city in their own words
- GBP posts expire in 7 days; consistent posting = active signal competitors ignore ("nobody's posting")
- Services section = only fully-controlled text on GBP; keyword-rich descriptions
- City pages: one page per service per city, built in one session
- GSC "page 2 goldmine": keywords ranking 11-20 = nearest revenue
- Photos: 3-5 quality/week beats 50-then-nothing; geotagged, named


## Backlink doctrine (floriandarroman video, 2026-09-05 — transcripts/florian_backlinks.md)
His test for a GOOD backlink: **dofollow + topically relevant + close to the linking site's homepage**. DR is not the filter — a DR-10 topical site beats a DR-60 generalist. You need BOTH:
1. **Powerful links** (pass his 3 tests) — these RANK you
2. **Authority links** (Forbes-tier, big forums) — these bring TRUST

Applied to the calculator network:
- Sister-site footers (generatorsizer↔solarsizer) do NOT count as backlinks — internal cross-links only
- Reddit comments = nofollow, weak; use Reddit for research not link equity
- Skip generic "100 free calculators" roundup dumps — low value
- Pitch the MATCHING URL, not the github.io root: well-pump sizing content links to the well-pump page, cabin-solar blogs to solarsizer's cabin page, 1/4" steel weld articles to weldingcalc's thickness chart
- Target list: energy blogs, DIY/woodworking forums with dofollow profiles, trade-school resource pages, tool-roundup sites WITH topical match



# EMD SEO — implementation for the calculator network (hridoyreh thread, 2026-09-06)

His results: new site, 8,900 traffic / 27,300 impressions / 32.7% CTR using Exact Match Domain strategy.
Context from prior threads (2095467118846497074, 2076965431743779207): Google Sites + GSC social-channel indexing tricks.

## The method
1. Pick low-competition keyword with commercial intent
2. Register the EXACT MATCH DOMAIN (e.g. "weldingthicknesschart.com")
3. Tight focused cluster (15ish pages), not a 100-page monster
4. Target "soft targets" in the top 10: Yelp/YellowPages listings, Reddit/Quora threads, outdated directories — pages ranking only because Google has no better option
5. Optimize + publish + share on social (GSC social-channel indexing accelerates it)
6. Build like the EMD gives no ranking benefit (honest-content doctrine)

## House application — this VALIDATES the domain decision we parked
Current sites live on github.io subpaths. EMD doctrine says: buy the domain per site (~$11/yr each, already in the plan gated on traction):
- generatorsizer.com / solarsizer.com / weldingcalc.com — pure EMDs for our core keywords
- Next builds (hvacloadcalc etc.): register the EMD AT BUILD TIME, not after traction
- Soft targets for our keywords: Yahoo Answers remnants, Quora threads, forum posts from 2015, eHow-style directories → these are who we displace
- 32.7% CTR is EMD-typical: brand query in the URL = the address bar + autocomplete + SERP confidence lift

## Action
1. CYnthia: when hvacloadcalc build completes, register hvacloadcalc.com ($11, Jeremy-gated) and point Pages at it
2. Existing 3 sites: domain purchase moves from "after traction" to "now" — $33 total for 3 EMDs, keyword-matched
3. Companion Google Doc trick (already in OPS) pairs with GSC social-channel indexing for fast indexing
4. Publish-slow rule stays (Dulait) — EMD accelerates ranking of GOOD content, doesn't replace it



# mikestrives — 3 stages of SEO → SEO lane doctrine check (2026-09-06)

Source: x.com/mikestrives/status/2096649135487172655

## The three stages
1. **Baby SEO** — answer a question, make it findable, shareable
2. **Overthinking SEO** — word counts, keyword density, 400-point audits, DR-60 link buying, weekly rank panic
3. **Grown-up SEO** — pages people search for + something competitors DON'T have (your data, opinion, experience, or a useful tool) + crawlable + fast + linkable + watch whether it MAKES MONEY, not rankings

## House position: we're at stage 3 by design
- **"A useful tool" is literally our edge** — the calculators are the thing competitors don't have. Comment section nailed it: StackCensus flipped the question on the same data; we flipped "article about generator sizing" into "tool that computes it."
- **Our data moat**: the calculator outputs + Fireworks Forever story + Bloomer demos = first-party data/experience competitors can't copy
- **Stage 2 traps we explicitly avoid** (validated): no word-count obsession (Dulait: content quality over length), no link buying (notfair audit + florian doctrine = EARN links), no weekly rank panic (Friday roll-up watches money metrics instead)
- **"Watch whether it makes money"** = exactly the Friday metrics roll-up: rankings are a vanity metric; calls captured / quotes sent are the KPIs

## Action
None needed — doctrine confirmed. File as reference. One addition: his "AI helps with the right strategy" = notfair + keyword-autoresearch pipeline already covers.
