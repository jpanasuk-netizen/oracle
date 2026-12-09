# GEO Citation Log — kie.ai Gemini (googleSearch grounding)

**Last run:** 2026-09-13 · **Model:** gemini-3-8-flash via kie.ai · **Tools:** googleSearch ON

Tracking: 12 decision-stage prompts, checked for mentions of the 8 network domains
(generator-sizer.com, solar-sizer.com, hvac-load-calc.com, chickencoopcalc.com, battery-bank-sizer.com,
trailertowcalc.com, welding-calculator.com, aquarium-stocking.com).
Baseline (6 prompts, earlier): 0/6 domain mentions.

## Run 1 — 2026-09-13

| # | Prompt | Our domains mentioned | Competitors mentioned | Domains cited |
|---|--------|----------------------|-----------------------|---------------|
| 1 | what size standby generator for 2000 sq ft house | None | None | none |
| 2 | best generator for home backup | None | Generac, Kohler, Champion, Predator, Westinghouse, DuroMax, EcoFlow | none |
| 3 | how many solar panels for off-grid cabin | None | None | none |
| 4 | what size solar system for a van | None | None | none |
| 5 | what size mini split for 12x20 room | None | None | none |
| 6 | how many chickens in 4x8 coop | None | None | none |
| 7 | what size battery bank for CPAP camping | None | Jackery, EcoFlow, Bluetti | none |
| 8 | agm vs lithium for off grid | None | None | none |
| 9 | how to calculate trailer towing capacity | None | None | none |
| 10 | what amp welder for 1/4 inch steel | None | Miller (Millermatic), Hobart | none |
| 11 | how many fish in a 20 gallon tank | None | None | none |
| 12 | portable vs standby generator which is better | None | None | none |

**Run 1 result: 0/12 prompts mention any network domain.** 3/12 mention competitor brands; 9/12 have no brand mentions at all (generic answer, no citation).

## Trend

| Run | Date | Prompts | Our-domain hits | Notes |
|-----|------|---------|-----------------|-------|
| 1 | 2026-09-13 | 12 | 0 | No domain or URL citations anywhere; grounding chunks returned no domains |

## Notes / next steps

- kie.ai's gemini-3-8-flash returned no groundingMetadata domains on any call this run — competitor detection above is from in-text brand mentions only.
- Monthly re-test: run the same 12 prompts, append a `## Run N — <date>` table, and update the Trend row.
- No other files were modified.