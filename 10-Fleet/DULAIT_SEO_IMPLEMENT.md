# DULAIT SEO IMPLEMENT — Calculator Network

Source: Dulait ChatSEO breakdown ($30K MRR, 9mo) — `C:/Users/jpana/AppData/Local/Temp/dulait.txt`
Applies to: calculator network (`Documents/HermesVault/40-Content/sites/`): generatorsizer (live), hvacloadcalc, solarsizer, trailertowcalc, weldingcalc-aws, weldingthickness, aquariumstocking, chickencoopcalc
Rules: $0 (no tool subs) · drafts only, no publish without Jeremy yes · bottom-funnel business-intent ONLY · every claim needs evidence (GSC/MCP or SERP screenshot)

## 1. Keyword gap method (Dulait rule: bottom/mid-funnel ONLY)

Per-site, $0, 30 min:
1. GSC (own product dogfood — use seo-bot/GSC+MCP loop): export queries where position 4–30 + impressions >50. These are near-miss bottom-funnel pages to expand, not new topics.
2. Competitor gap, no subs: Google `site:<competitor> <trade> calculator` + People-Also-Ask + AI Overview cited sources. Competitors: generac/cummins dealer sizing guides, energysage (solar), coolcalc/loadcalc (HVAC), etrailer/curt (towing), miller/lincoln charts (welding), bulkreefsupply/aqadvisor (aquarium), omlet/mypetchicken (coop). Take ONLY keywords with a buyer/renter/quote verb or spec number.
3. Filter — must contain one of: size, sizing, cost, price, quote, buy, rent, hire, near me, how many/much, what size, load calc, wire size, breaker size, tongue weight, stocking, heater size. If it doesn't, it's top-funnel — reject.
4. Validate: exact-match Google check (weak SERP = forums, thin affiliates, no calculator) + CPC exists (Dulait outbound trick: low-difficulty + real CPC = winnable cluster). Record SERP winner + weakness in one line per keyword.
5. Output per keyword: `keyword | site page (new/existing) | SERP weakness | buyer intent (1 line)`.

## 2. Bottom-funnel keyword list (v1 — draft, 24)

Generatorsizer:
1. what size generator do i need (house)
2. whole house generator size calculator
3. generator sizing calculator kw
4. 200 amp service generator size
5. standby generator cost installed
6. generator rental near me (contractor intent)

SolarSizer:
7. how many solar panels do i need calculator
8. solar system size calculator kwh
9. solar battery size calculator

HVACLoadCalc:
10. what size mini split do i need calculator
11. hvac load calculation cost (pro hire intent)
12. what size furnace do i need calculator

TrailerTowCalc:
13. towing capacity calculator by vin
14. tongue weight calculator trailer
15. what can my truck tow calculator

Welding (weldingcalc-aws + weldingthickness):
16. mig wire speed and voltage chart
17. tig amps per thickness chart
18. what size welder do i need

AquariumStocking:
19. aquarium stocking calculator freshwater
20. what size heater for X gallon tank

ChickenCoopCalc:
21. how many chickens per coop size calculator
22. chicken coop size calculator

Cross-network (linkable share-link style assets, cf. Dulait outbound share links):
23. [trade] cost calculator (price-intent hub per site)
24. [trade] sizing mistakes that cost money (comparison/citation page per top-3 sites first)

## 3. 2/week cadence plan (Paul ships 2 pages/week)

- Slot A (Tue): one bottom-funnel calculator or spec page from list above.
- Slot B (Fri): one citation asset (comparison, cost breakdown, or share-link analysis page — §4).
- Rotation: generatorsizer → solarsizer → hvacloadcalc → trailertowcalc → welding → aquarium/coop, repeat. Never two weeks same site unless GSC shows a strike.
- Definition of done per page: draft HTML in site folder + llms.txt entry + 1-line GSC baseline (target query, current position or "new") + Jeremy review flag. NO publish without Jeremy yes.
- Weekly cap is a ceiling, not a floor: 1 great bottom-funnel page beats 2 thin ones.

## 4. Citation-asset spec (AI Overviews + LLM citations = primary; YT = citation asset, AI-proof format)

Why: Dulait — AI Overviews/LLMs cite YT heavily; video is what AI slop can't fake. Every calc page ships with a citation pair: page + 3–8 min Machine Room demo.
- Page format (AI-proof): real calculator output above fold, spec table (numbers, sizes, amps, BTUs), 3–5 FAQ lines phrased as direct answers (quotable by AI), one original photo/measurement or calc screenshot, `llms.txt` stanza, schema.org HowTo/FAQ where trivially addable by hand.
- YT format (Machine Room): screen-record the calculator solving the exact keyword question, state the numbers aloud (transcript = citation text), title = keyword verbatim, description links the calc page. One video per Slot B asset, batch-filmed.
- Share-link analyses as linkables (Dulait outbound loop adapted): publish 1 worked sizing breakdown per month per top site ("we sized X for Y house — full numbers"), formatted so prospects link it the way Dulait's share links sell. These double as Bloomer demo props.
- Never: AI-written filler articles, top-funnel listicles, anything without a number in it.

## 5. GSC loop (dogfood own product, ChatSEO-style)

Weekly (15 min, $0 — GSC + manual SERP, seo-bot GEO playbook where it exists):
1. Pull GSC: queries gained impressions, avg position moved ±3, any AI-Overview/citation referral signal.
2. Decide: position 4–15 + rising = expand page (add FAQ/table/video) · 15–30 = internal link from strongest sibling + title tweak · <30 after 60 days = rewrite intent match or kill draft.
3. Log one line per shipped page in `40-Content/sites/VALIDATION_QUEUE.json` (query, date, position before/after).
4. Feed winners back into §2: every page that hits top 10 spawns one sibling keyword next cycle. Losers don't get siblings.
5. Monthly: report top-10 count, citation sightings (AI Overview/LLM mention screenshots), and next 8 queued keywords. Evidence or it didn't happen.
