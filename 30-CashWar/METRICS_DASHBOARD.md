# Cash-War Metrics Dashboard (structured, single source)

Created: 2026-09-04 · Owner: Leo · Source: Bojan Radojicic "15 Ways to Use Claude in Finance" meta-pattern (X 2095874525632385198, post verdict: FARM funnel, list extracted, no engagement)

Why: replaces scattered notes with one structured file any bot can read/update/query. These are the finance patterns that port directly to the cash war.

## From the 15 → cash-war mapping (3 kept)

| # | Finance pattern | Cash-war translation |
|---|---|---|
| 4 | 13-week cash flow forecast | 19-day cash bridge: forward weeks of inflows (GFM, CONNECT converts, Q Streaming retainer) vs outflows, so "can we pay X" is answered before Jeremy asks |
| 7 + 15 | KPI dashboard + ad-hoc data Q&A | One table below (per-pipe weekly rows) — every status answer comes from reading it, not from memory |
| 1 + 13 | Variance analysis + report commentary | Weekly 5-line commentary: target vs actual per pipe + the one thing that moved the number |

## Weekly metric rows (append one row per pipe per week)

```
| week-ending | pipe | metric | target | actual | variance | one-line cause |
```

- A (MoneyBot): metric = verified $ value found / apps Jeremy tapped
- B (CONNECT): metric = sent / replies / replies→sales at $99.99 (follow-up 1 max, wk of 2026-09-11)
- C (Ret + GFM): metric = GFM $ total + donors / content shipped (posting = Jeremy gate)

## 13-week runway block (update when any $ lands or is committed)

```
| week | inflow expected | outflow committed | net | cash end |
```

Rules: only verified numbers enter this table (no Done without evidence); anything unverified goes in a NOTES line, never the numbers.

## Reusable prompts

**Weekly variance commentary** (paste this + the table rows above into any bot):
```
Read the cash-war metric rows for the week. For each pipe: state target vs
actual, the variance, and the single most likely cause using ONLY facts in
the rows (no speculation). End with: which pipe gets attention first next
week and why, in one sentence. Do not invent numbers; mark gaps as MISSING.
```

**Ad-hoc Q&A** (structured-file query):
```
Answer from 30-CashWar/METRICS_DASHBOARD.md and PIPES.md only: <question>.
If the file lacks the number, say MISSING — do not estimate from memory.
```
