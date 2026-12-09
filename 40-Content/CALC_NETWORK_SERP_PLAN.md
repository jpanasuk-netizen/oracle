# Calculator Network — SERP Domination Plan
Created: 2026-09-11 · Owner: Leo (bizdev lane) · Status: DRAFT — nothing ships without Leo + Jeremy gate
Applies: BORJA_SERP_DOMINATION.md playbook to generator-sizer.com (flagship, custom domain live), solarsizer + weldingcalc (github.io).
House rules: no invented wattage/spec numbers, no automated link exchanges (links earned via distribution pipe), publish-slow cadence, DRAFT only.

---

## 1. Buy-intent long-tail keywords (3 per site)

### generator-sizer.com (flagship)
| Keyword | Intent | Rationale |
|---|---|---|
| what size generator for 2000 sq ft house | Informational → transactional pull | Classic Borja example; homeowner at decision moment, calculator answers it interactively. Ties to home-backup-power cluster and /best-portable-generators for the product pick. |
| best portable generator for home backup power | Transactional | Money keyword — maps to existing /best-portable-generators page; optimize it per this target rather than create new. Calculator result page links into it. |
| generator sizing for well pump + fridge startup watts | Informational (mid-funnel, converter) | Compound query captures the two scariest loads people size for; we already own /well-pump-watts and /refrigerator-freezer — internal-link both into the calculator page. |

### solarsizer (github.io)
| Keyword | Intent | Rationale |
|---|---|---|
| what size solar system for off grid cabin | Informational → transactional | r/OffGridCabins + r/solar ask this constantly; cabin-solar blogs are our named backlink target (match-URL pitch). |
| best off grid solar kit for 12v battery bank | Transactional | Kit affiliates pay $50–200 (per PLAN); calculator output ("you need X panels/Y Ah") creates the kit-comparison moment. |
| solar panel sizing calculator for rv/camper van | Informational (tool-query = buyer) | RV/van users buy panels within days of sizing; weak generic competitor pages — soft-target displacement play per EMD doctrine. |

### weldingcalc (github.io)
| Keyword | Intent | Rationale |
|---|---|---|
| what amps to weld 1/4 inch steel (MIG) | Informational (high purchase adjacency) | Verbatim r/Welding language; someone asking amp settings is about to buy wire/welder or is setting one up — thickness chart is the match-URL backlink target. |
| best mig welder for beginners under $500 | Transactional | Amazon/Harbor Freight welder affiliates; pairs calculator output with product picks. |
| wire speed and gas settings chart for MIG (cfh) | Informational (tool-chart hybrid) | Our calculators ARE the chart (unique data, Borja step 2); low comp, weak 2015 forum threads are the soft targets. |

Per-keyword create-vs-optimize check (Dulait step 4) against each site's sitemap before any page is built — batched in a follow-up draft.

---

## 2. Canonical repurposing chain — flagship guide

**Flagship pick: "What Size Generator Do I Need? — the complete sizing guide" on generator-sizer.com** (tied to the flagship calculator; biggest SERP + repurpose surface).

| Step | Platform | Format | Canonical |
|---|---|---|---|
| 1 | generator-sizer.com guide page | Full guide + interactive calculator | **Self-canonical (rel=canonical to itself). This is the origin.** |
| 2 | GitHub Pages twin of the guide | Mirror of guide | `<link rel="canonical" href="https://generator-sizer.com/<guide-path>">` |
| 3 | Hugging Face Spaces mirror | Mirror | Same canonical tag → generator-sizer.com |
| 4 | X (thread) | 8–12 tweet walkthrough of the sizing math, one calculator link in final tweet | Noindex by nature; link is the pointer home (distribution pipe, not an exchange) |
| 5 | LinkedIn article | Condensed version, ~600 words, "full guide + free calculator" link | `rel=canonical` where platform allows (LinkedIn article supports canonical URL field) → generator-sizer.com |
| 6 | Medium | Same condensed version, separate phrasing | Medium canonical URL setting → generator-sizer.com guide |
| 7 | Companion Google Doc | "Generator Wattage Reference Chart 2026 — free printable" (OPS hack) | Links to guide + calculator naturally; one doc only |

Rule: every surface carries the canonical tag (or a bare link where canonicals don't exist) pointing back to generator-sizer.com. Only step 1 is self-canonical.

---

## 3. Topical-cluster map — home backup power (generator-sizer.com)

```
                    /  (home — calculator, cluster hub)
        ┌───────────────┬──────────────────┼──────────────────────┐
   /about        /best-portable-generators  /well-pump-watts   /refrigerator-freezer
 (trust page,   (TRANSACTIONAL money page)  (informational)     (informational)
  E-E-A-T node)
        └────────────────────────────────────┴────────────────────┘
                          /find-a-commercial-generator-service
                          (transactional / lead-gen node)
```

Internal-link anchors (tighten on existing pages — no new pages needed for this map):
- `/` → `/best-portable-generators` — anchor: "best portable generators for home backup" (hub → money page, above the fold footer area)
- `/` → `/well-pump-watts` — anchor: "how many watts does a well pump use?"
- `/` → `/refrigerator-freezer` — anchor: "refrigerator & freezer startup wattage"
- `/well-pump-watts` → `/` — anchor: "generator size calculator (adds up your loads)"
- `/refrigerator-freezer` → `/` — anchor: "size your generator for fridge + freezer"
- `/best-portable-generators` → `/` — anchor: "check the size you need with the calculator"
- `/best-portable-generators` → `/well-pump-watts` — anchor: "running a well pump? check its wattage first" (money page → supporting info = topical depth signal)
- `/about` → `/` — anchor: "why we built the generator size calculator" (E-E-A-T node feeds hub)
- `/find-a-commercial-generator-service` → `/` — anchor: "not commercial? use the home generator calculator"
- `/` → `/find-a-commercial-generator-service` — anchor: "need commercial generator service? find a technician" (hub → lead-gen)
- Cross-site (footer internal links only, not counted as backlinks per florian doctrine): solarsizer → `/` "solar side of backup power"; weldingcalc none (different cluster).

---

## 4. Build order — SHIPS THIS WEEK vs NEXT (all items need Jeremy's YES before live changes)

### This week (draft-ready, gated)
1. [Jeremy's yes] Tighten internal-link anchors per §3 on the 6 live generator-sizer.com pages (pure edits, no new pages).
2. [Jeremy's yes] Publish flagship guide "What Size Generator Do I Need?" on generator-sizer.com with self-canonical.
3. [Jeremy's yes] Optimize /best-portable-generators against "best portable generator for home backup power" (title/H1/anchors — no new claims, published-spec data only).

### Next week (gated)
4. [Jeremy's yes] Repurposing chain steps 2–7 (HF mirror, X thread, LinkedIn, Medium, companion Doc) — one per day max (publish-slow rule).
5. [Jeremy's yes] 3 buy-intent keyword pages per sister site (solarsizer, weldingcalc) — create-vs-optimize check against each sitemap first.
6. [Jeremy's yes] EMD registration: exact .coms UNAVAILABLE (verified via RDAP 2026-09-11: solarsizer.com parked w/ GoDaddy squatter exp 2027-03, weldingcalc.com active competitor site, hvacloadcalc.com parked). Alternatives at Cloudflare at-cost (~$21/yr total): solar-sizer.com + welding-calculator.com. Decide: hyphen .coms vs weldingcalc.org.
7. [Jeremy's yes] Backlink pitches via distribution pipe only: cabin-solar blogs → solarsizer cabin page; welding articles → thickness chart. No exchanges.

### Not doing (house rule)
- No automated link exchanges (Borja step 4 modified).
- No invented wattage/spec numbers — published manufacturer data only.
- Nothing changes on any site without Leo + Jeremy gate.
