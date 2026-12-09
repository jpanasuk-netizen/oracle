# Nine-site SEO and AI search

Jeremy runs nine SEO sites: Shoppacks plus eight free calculators. Shoppacks is the ninth site, added after the eight-calc list was recorded on 2026-09-14. Related vault notes: [[EIGHT_DOMAIN_SEO_PLAN]], [[CALC_NETWORK_SEO_AUDIT_2026-09-11]], [[LANE_LLMSEO_GEO]], [[GEO_CITATION_BASELINE]], [[NICHE_SITES_PLAN]], [[NICHE_SITES_OPS]], [[DULAIT_SEO_IMPLEMENT]], [[AEO_OPTIMIZATION_TEMPLATE]].

## Goal

Get the nine sites found in Google, Bing, Brave, and AI answers, with sourced pages, no cloaking, and no invented numbers.

## Current status (2026-11-24)

- **2026-11-24 weekly build is live.** Jeremy told SEO Bot "Build all 9" at 1:31 PM CT. Grok Build pushed 9 new pages plus 50 edited URLs on 7 calc hosts (not aquarium-stocking.com and not Shoppacks). Live check at 1:46:53 PM CT: **59 of 59 URLs HTTP 200** with the new text present. IndexNow HTTP 200 for all 7 hosts / 59 URLs at 1:47:08 PM CT. Google and Bing sitemap resubmits were **not** done; SEO Bot owns them. Receipt: `/workspace/seo-ops/build-report-2026-11-24.md`.
- Ramp / CrowdReply AI-search playbook remains **staged locally** in `/workspace/ai-search-ramp-2026-11-21/`. Nothing from that playbook is live. Next offered step is still **"ship 2 and 3"** (answer blocks on ranking pages, a fuller Shop Packs llms.txt, and identity JSON-LD / llms.txt for CONNECT, House Hub, and the deck). Reddit and forum outreach drafts need approval of each post. No cloaking (no bot-only hidden offers).
- Of a list of 10 SEO skill repos from https://x.com/NicholasDulait/status/2124496217233314057, Leo-Bot recommended only **geo-seo-claude** and **open-seo**. On 2026-11-24 those tools were installed on Leo-Bot's box (`/workspace/seo-tools/`) and first-pass audit files for solar-sizer and shoppacks were written under `/workspace/seo-ops/audits-2026-11-24/`.
- Exa free-credits form answer was delivered 2026-11-21 with full plain URLs.
- Pinterest 2026-11-24 Tuesday batch: **12 draft pins, not published** (9 generator-sizer + 3 AI agent desk). Images from Grok Bot GenerateImage only.

## Decisions

- No cloaking. No bot-only hidden offers.
- From 2026-10-22, pin images and similar house images are made with Grok Bot's own image generation, never Cloudflare Workers AI or other per-use paid image APIs.
- Jeremy has no Google Business Profile, so GBP-based SEO tactics do not apply. (Journal 2026-10-04.)
- Paid/sponsor MCP servers and key-gated skills were not connected for the Nov 19–20 audits.

## Timeline

- **2026-09-11.** Calc-network SEO audit filed as [[CALC_NETWORK_SEO_AUDIT_2026-09-11]].
- **2026-09-13.** GEO citation baseline ([[GEO_CITATION_BASELINE]]): 6 decision-stage prompts via Gemini 3.8 Flash with googleSearch grounding. **Result: 0/6 prompts mentioned any of the 8 network domains.** This was the pre-deployment baseline. Goal recorded then: cited in 2+ of 6 prompts within 60 days.
- **2026-09-14.** The eight house calc sites were listed (journal). Shoppacks is not in that eight-site list.
- **2026-10-01.** SEO Bot's first backlink round made 31 free directory submissions across all 9 house sites, all pending review. (Journal 2026-10-01.)
- **2026-10-02.** Leo stopped its own build of the first 25 generator-sizer.com question pages and handed them to Cursor at `C:\Users\jpana\Documents\cursor-handoff\generator-sizer-25\`. (Journal 2026-10-02.)
- **Week of Oct 6–12** `[hub]` — SEO waves 3–4 + sourced data pages on all 8 sizer sites.
- **2026-10-05 onward.** Daily Pinterest draft batches. From 2026-10-22, images are Grok Bot GenerateImage only.
- **Week of Oct 13–19** `[hub]` — GSC **808 vs 369** impressions, **3 vs 1** clicks.
- **Oct 19–23** `[hub]` — SEO Bot **48 pins** (12/day) + 16 cross-site links; Grok Build **7 weekly brief pages** plus a 75-gallon aquarium page and a coop-size-by-flock page.
- **2026-10-27.** SEO batch pushed (Jeremy approved): changed pages live 200 with correct titles; IndexNow 200 for all 7 calc hosts; handoff to SEO Bot for GSC/Bing sitemap resubmits. `[bus #541]`
- **Week of Oct 26–Nov 1** `[hub]` — Pinterest 5 batches / **60 pins**; GSC **887 vs 808** (7 vs 3 clicks).
- **Week of Nov 2–8** `[hub]` — Pinterest 5 batches / **60 pins**; GSC **963 vs 887** impressions (clicks **7 → 2**); Oct 27 batch checked Nov 3 (8 × 200).
- **2026-11-02.** ChatGPT cited the sites **0 times out of 10** in a check cited in the 2026-11-22 geo-seo recommendation. That is a later, separate check from the 2026-09-13 Gemini 0/6 baseline.
- **Week of Nov 9–15** `[hub]` — Pinterest 6 batches / **72 pins**; **10 calc pages live Nov 10** (HTTP 200, in sitemaps).
- **Week of Nov 16–22 (through Nov 20)** `[hub]` — Pinterest 4 batches / **48 pins**; GSC read across 9 sites Nov 16 (no combined total); **9 new calc pages** Nov 17 + IndexNow 200.
- **2026-11-19.** Local SEOmator 8.0.1 audit (MIT, no API keys) on the sites; fixer applied; commits pushed to default branches; Pages built; live-verified 2 URLs per site. Receipts: `/workspace/seo-audit-2026-11-19/README.md`.
- **2026-11-20.** Illyism/seo-skills (MIT, v1.3.0) and Brave Search coverage run on all nine; SEO fixes pushed, with Brave re-fetch for missing home pages. Local commits from that skills run were recorded as not pushed in the run README. Receipts: `/workspace/seo-skills-illyism-2026-11-20/README.md`. Also a no-backlinks pass at `/workspace/seo-no-backlinks-2026-11-20/`.
- **2026-11-21.** Jeremy asked to apply Ramp's AI-search visibility playbook via the CrowdReply post. Playbook staged; nothing live. Ramp's reported figures (from the playbook write-up, not house results): 1,300+ bot visits in 2.5 weeks, about 40 mentions at 2.5 weeks, and 370 mentions by day 32. Markdown was the format that showed up in answers. The offer only surfaced on pages AI already trusted. House rule: do not copy bot-only hidden offers.
- **2026-11-21.** Exa free-credits application: planned use in Trends Desk / [[Termy XL]], SEO research for the nine sites, CONNECT comparison freshness, and fact-check-before-publish. Form answer delivered with full plain URLs.
- **2026-11-22.** NicholasDulait 10-repo list reviewed. Worth taking: [geo-seo-claude](https://github.com/zubair-trabzada/geo-seo-claude) and [open-seo](https://github.com/every-app/open-seo). Maybe later: [marketingskills](https://github.com/coreyhaines31/marketingskills). Skip: claude-seo, seomachine, claude-blog, notfair, GEOFlow, ai-marketing-skills, and open-seo-mcp-skills (overlap).
- **2026-11-24.** Weekly pages build + GSC refresh inserts, as in current status. New live pages:
  - https://generator-sizer.com/what-size-generator-for-1500-sq-ft-house.html
  - https://solar-sizer.com/how-many-solar-panels-to-run-a-mini-split.html
  - https://welding-calculator.com/mig-vs-tig-for-roll-cage.html
  - https://battery-bank-sizer.com/what-size-battery-for-trolling-motor-and-fish-finder.html
  - https://hvac-load-calc.com/best-mini-split-for-garage.html
  - https://chickencoopcalc.com/best-chicken-coop-to-keep-out-predators.html
  - https://chickencoopcalc.com/what-size-hardware-cloth-for-chicken-coop.html
  - https://trailertowcalc.com/best-hitch-for-ford-f150.html
  - https://trailertowcalc.com/best-hitch-for-ford-f250.html
  Twelve GSC refresh inserts were applied on 11 pages; the parked Miller "multimatic 215 duty cycle" insert was skipped (no spec sheet read). Aquarium and Shoppacks were not changed in that build.

## Links

- https://shoppacks.net/
- https://generator-sizer.com/
- https://solar-sizer.com/
- https://battery-bank-sizer.com/
- https://welding-calculator.com/
- https://hvac-load-calc.com/
- https://trailertowcalc.com/
- https://chickencoopcalc.com/
- https://aquarium-stocking.com/
- geo-seo-claude: https://github.com/zubair-trabzada/geo-seo-claude
- open-seo: https://github.com/every-app/open-seo

## Open items

- SEO Bot: Google and Bing sitemap resubmits for the Nov 24 (and earlier) pages.
- Decision: "ship 2 and 3" (answer blocks, Shop Packs llms.txt, identity JSON-LD / llms.txt). Nothing from that playbook goes live without that yes.
- Approval of each Reddit / forum outreach draft before posting.
- Follow through on the 2026-11-24 geo-seo-claude / open-seo first-pass files for solar-sizer and shoppacks (no site changes from an audit without Jeremy's yes).
- Recurring `[hub]` note: two `shoppacks.net` templates were still 404 as of the Nov 22 Command Code hub. Not re-checked for this write.
