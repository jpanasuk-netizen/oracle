# LANE: LLM-SEO / GEO Playbook (stolen from @denohawari) — 2026-09-13
Applied to the 8-domain calculator network. His playbook → our implementation:

## 1. Map decision-stage prompts buyers ask LLMs
Test prompts (ask ChatGPT/Claude/Gemini, log who gets cited):
- "what size standby generator do I need for a 2000 sq ft house?"
- "best way to calculate solar panels for off-grid cabin"
- "how many amps does a welder need" / "what size mini split for a 12x20 room"
- "how many chickens in a 4x8 coop" / "is battery bank enough for CPAP camping"
- "best trailer weight calculator for towing safety"
Log which domains get recommended + which competitors appear. Repeat monthly.

## 2. Collapse positioning to one core problem per domain
Formula: [tool category] for [specific user] who need [specific outcome].
- generator-sizer.com → "generator sizing calculator for homeowners who need to know
  exactly what wattage keeps their home running during an outage"
- solar-sizer.com → "off-grid solar sizing calculator for cabin and van owners"
- welding-calculator.com → "welder settings calculator for hobbyists running MIG/TIG/stick"
- hvac-load-calc.com → "room-by-room HVAC sizing for DIY mini-split installs"
- chickencoopcalc.com → "coop sizing calculator for backyard flock owners"
- battery-bank-sizer.com → "battery bank sizing for off-grid power systems"
- aquarium-stocking.com → "stocking calculator for freshwater aquarium keepers"
- trailertowcalc.com → "towing capacity calculator for truck and trailer owners"
ACTION: this one-liner goes on the homepage H1-area, about page, and footer of every site,
identical wording. (Currently the homepages don't state it this crisply.)

## 3. Structure pages to be summarize-able (20-second rule)
Already strong: calculators + llms.txt exist. Fixes needed:
- Each guide page: lead with the ANSWER (one-line conclusion box) before the how-to.
- State tradeoffs directly ("portable vs standby: X wins when Y").
- Kill long intros on the WAVE-2 guides.

## 4. Build decision pages (the big gap)
Missing across network — high-impact additions:
- /best-generator-size-for-X.html per common scenario (well pump, sump, RV, job site)
- "[tool] vs [alternative]" pages: portable vs standby (gs), mini-split vs window (hvac),
  AGM vs lithium (battery) — some exist in WAVE-2, expand to explicit "vs" framing
- "alternatives" equivalents: "free calculator vs paid solar quote" angle
Each decision page = the exact reasoning an LLM needs to cite us.

## 5. Align language network-wide
Same category words on every page: "sizing calculator", "free", "no signup".
Audit for drift (e.g. "estimator" vs "calculator") — pick one, enforce in footer + llms.txt.

## 6. Cover the full decision journey
Sequence per vertical: what size do I need → how to calculate → what if X (edge guides, WAVE-2
covers this) → best pick for scenario (NEW decision pages) → next step (lead form / operator).
Map: WAVE-2 guides = stages 1-3. Decision pages = stage 4. Property-render funnel = stage 5.

## Implementation order (max gain first)
1. Positioning one-liner deployed to all 8 homepages + footers (fast, mechanical)
2. Answer-first restructure of the 10 buyer-intent + 7 WAVE-2 guide pages
3. Decision pages batch 1: generator + solar verticals (highest traffic: gs 1.46k/24h)
4. LLM citation test log (monthly, per domain, 3 engines)
5. Decision pages batch 2: hvac, battery, welding


## STATUS LOG
- 2026-09-13: Step 1 (positioning one-liners) DEPLOYED 8/8 homepages, verified live.
- 2026-09-13: Step 2 (answer boxes) DEPLOYED 39 guide pages across 8 repos, verified 200.
- 2026-09-13: Citation baseline captured: 0/6 decision prompts mention any network domain
  (Gemini 3.8 Flash + googleSearch via kie.ai). Full data: GEO_CITATION_BASELINE.json/.md.
- NEXT: Decision pages batch 1 (generator + solar), then monthly re-test.
