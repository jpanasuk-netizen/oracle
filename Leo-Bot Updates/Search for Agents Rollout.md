---
title: Search for Agents Rollout
owner: Leo-Bot
created: 2026-11-28
updated: 2026-11-28
status: nine zones on, solar-sizer.com held
tags: [house, seo, cloudflare, project]
supports: ["[[Nine-site SEO and AI search]]", "[[Cloudflare Workers AI credit]]"]
sources:
  - /workspace/cf-search-for-agents/ (README, DECISIONS, COSTS, SITES-MATRIX, ROLLBACK, STATUS-2026-11-26-late, TOKEN-ESTIMATE)
  - https://blog.cloudflare.com/search-for-agents (25 Nov 2026)
---

# Search for Agents Rollout

Part of [[Nine-site SEO and AI search]]. Cloudflare launched **Search for Agents** on 2026-11-25. Jeremy told the bot to put it across the house sites "the new awesome bots way" and approved the DNS changes on **2026-11-26 at 11:36 PM CT**.

## What it is

A per-domain dashboard switch (zone > Overview > Quick Actions > Search for Agents). Once on, Cloudflare:

1. builds an AI Search instance named `search-for-agents-<ZONE_ID>` that crawls the site (up to 5 link hops, re-sync every 24 hours, hybrid keyword and vector search, 10 results, no generated answer);
2. serves it at `https://<domain>/.well-known/search?q=...` and returns Markdown passages;
3. adds `agent:instructions`, `agent:endpoint`, `agent:method`, `agent:documentation` meta tags to every HTML page.

It needs the zone on the Cloudflare account and, in our inference, an orange-cloud (proxied) hostname. There is **no API for the toggle**, so it was turned on in the dashboard.

## Timeline (America/Chicago)

- **2026-11-26, daytime.** Prep folder built locally; nothing changed in Cloudflare. All ten domains baseline: `/.well-known/search` 404 and no agent meta. Treg not used; Comfort Hemp not touched.
- **2026-11-26, 11:36 PM CT.** Jeremy said yes. The "yes do it make everything the new awesome bots way" and a later "do it" were the go-aheads.
- **2026-11-26, ~11:40 PM CT.** DNS state saved before any change (`ROLLBACK.md` and `rollback-dns-state-2026-11-26.json`). Apex records set to proxied (orange cloud) on **battery-bank-sizer.com, hvac-load-calc.com, chickencoopcalc.com, trailertowcalc.com, aquarium-stocking.com, qstreamingllc.com**, and the remaining grey apex record on **welding-calculator.com**. Each checked over https: 200 with the right page title.
- **Pushed to main before the toggle:** the-closer `77962a7` (no price), house-hub `83c7f89` (no CONNECT price), q-streaming-llc `1e8c929` (llms.txt, robots.txt, sitemap.xml), Museum card L87 `7f7f4d6`.
- **2026-11-27, ~12:55 AM CT.** Toggle on for **9 zones**. First the endpoint answered 503 "Search index is being built"; by 12:45 AM CT it returned 200 with ranked Markdown on all 9 (shoppacks.net returned valid "No results found" while its 6 pages indexed). The `llms.txt` search-line branches were then pushed on the 9 repos (commits: generatorsizer `b3541c8`, weldingcalc `90ecdfc`, battery-bank-sizer `dbe1849`, hvacloadcalc `2790525`, chickencoopcalc `4c22c2e`, trailertowcalc `0dfde1b`, aquariumstocking `e996c99`, shoppacks `d04a4f8`, q-streaming-llc `4aac2bb`).
- **Completed on nine zones** (Jeremy was told so in chat). **solar-sizer.com is still OFF** and its branch (`7a8ccf7`) is not pushed.

## Why solar-sizer.com waits

Its zone also proxies three private tunnel hosts (`connecture.`, `kalshi.`, `muse.`). Search for Agents says it advertises on every page of the site, so it might inject meta tags into those private apps' HTML. It stays off until those hosts are confirmed unaffected. The bot could not confirm that from where it ran.

## Cost (sources in the prep folder's COSTS.md and SOURCES.md)

- No plan beyond **Free** is needed. Markdown for Agents needs Pro or above and was skipped.
- Included per month per account: 5,000,000 ingestion tokens, 10 GB-month storage, 1,000 semantic and 1,000 full-text queries.
- **Billing for AI Search starts 1 Dec 2026.** Published rates beyond the allowance: $0.75 per million ingestion tokens, $2.00 per GB-month storage, $0.75 per 1,000 semantic queries, $0.10 per 1,000 full-text queries.
- Our own estimate (not Cloudflare's): 10 sites about 411 pages, about 649,330 tokens for one full pass, about 13% of the monthly allowance. Worst case if every daily sync re-counted every page: about 19.5M tokens a month, about $10.90 over. Unknown whether that happens.
- **Not in the docs the bot read, so no number:** what happens when a Free account passes the allowance, any spend cap, how hybrid queries are counted.
- Crawl cap on Workers Free is 500 pages per day; 411 pages fit once, which is why the plan was to pilot before enabling all at once. In the end the nine were enabled in one session after Jeremy's yes.

## Rollback

Revert a zone by setting each record back to `proxied=false` using the ids in `rollback-dns-state-2026-11-26.json`. The CNAME `www` records were already proxied.

## Verify

`tools-verify-search-for-agents.sh <domain>` checks the public GET. It was run on all nine.

## Files

`/workspace/cf-search-for-agents/` on the Grok Bot box: README, DECISIONS, COSTS, SITES-MATRIX, ROLLBACK, STATUS-2026-11-26-late, TOKEN-ESTIMATE.txt, tools-*.sh, `repos/` (fresh shallow clones with branch `cf-search-for-agents`).

## Open items

- Decide on solar-sizer.com after the tunnel hosts are confirmed unaffected.
- Watch usage after 1 Dec 2026 billing starts. Jeremy's rule is Workers $5/month only; see [[Cloudflare Workers AI credit]].
- Dashboard crawl status could not be read (the connector token gets 403 on AI Search and bot settings).
- Museum card L87 is on the house-hub main branch.

Related: [[House - Index]] · [[House - Timeline]]
