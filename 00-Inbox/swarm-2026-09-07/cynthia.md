## cynthia

Lane: resume/hunt packets + SEO seed keywords. Date: 2026-09-07. Gates: no send, spend, or public post. No API keys. `jeremy-yes` = draft only — not implemented here.

**Primary (de7849e9):** one primary keyword per live vertical. Intent is informational vs transactional. Rationale is live site purpose (title/H1/schema/CTA), not invented volume or CPC.

**Live-URL note (evidence, not a keyword block):** `generatorsizer.jpanasuk.net`, `solarsizer.jpanasuk.net`, `weldingcalc.jpanasuk.net`, and `bloomer-demos.jpanasuk.net` **did not resolve** (DNS fail 2026-09-07). Working twins used for this rec:

| Named host | Verified 200 |
|---|---|
| generatorsizer | https://jpanasuk-netizen.github.io/generatorsizer/ · https://d1hzus00o1dt47.cloudfront.net/ |
| solarsizer | https://jpanasuk-netizen.github.io/solarsizer/ |
| weldingcalc | https://jpanasuk-netizen.github.io/weldingcalc/ |
| bloomer-demos | https://jpanasuk-netizen.github.io/bloomer-demos/ · https://d29u3wc8zqg18i.cloudfront.net/ |
| Machine Room | https://www.youtube.com/@themachineroomtoday · live: `QiQ0qcfM9y8`, `3dOFGLXhYPY` |

Canonical tags on the calculators still point at github.io. Custom-domain / EMD purchase stays Jeremy-gated (`NICHE_SITES_OPS.md`). No new pages until GSC impressions (`sites/*/README.md`).

---

### de7849e9 — primary keyword table

| vertical | primary keyword | intent | why (live purpose, not volume) |
|---|---|---|---|
| GeneratorSizer (hub calc) | **generator size calculator** | transactional | Live `<title>` and H1 are “Generator size calculator.” Schema is `SoftwareApplication`. User adds appliances → running vs starting watts, 20% headroom, fuel/runtime → affiliate slot under the result. This is a *do the math so I can buy* query. Spoke pages already own the question form (“what size generator… fridge/freezer”, well-pump watts). Do not retarget the hub at those. |
| SolarSizer (hub calc) | **off-grid solar size calculator** | transactional | Live H1 is “Off-grid solar size calculator”; tool outputs panel count, battery Ah, inverter, MPPT amps, worst-month sun hours. Generic “solar calculator” is rooftop/savings (wrong SERP). “Off-grid” is the differentiator the page actually computes. Cabin and panels-per-battery articles are spokes — leave them. |
| WeldingCalc (hub calc) | **welding thickness calculator** | transactional | Live `<title>`/H1: thickness in → TIG amps, MIG wire/speed/gas, stick rod + duty cycle. “Welding calculator” is too broad (cost, WPS, deposition). Thickness is the unique input. `quarter-inch-steel.html` already owns “what size welder for 1/4 inch steel.” |
| Bloomer demos **hub** | — do not rank — | n/a | Gallery is a pitch portfolio (“Five shops. Five live demos.” + SMS <phone>). It is not a search property. Rank the five shops, not the index. |
| Harms Way Bar & Grill | **fish fry Bloomer WI** | transactional | Demo H1 and CTA are Friday fish fry + “Hold a Friday table.” Brand search is already Facebook. Non-branded Friday-eat query matches the page the owner would actually want. |
| Geissler Plumbing | **plumber Bloomer WI** | transactional | Service-area shop page (water heaters, drains, freeze-ups) + mock quote agent. Classic local “service + city” hire query. Directories exist; independent site does not (listed domain does not resolve — scout). |
| Krystal's Kut's & Kurl's | **hair salon Bloomer WI** | transactional | H1: “A chair in Bloomer, not a drive to Chippewa Falls.” Booking-agent mock. Google listing exists, no site. This is the map-pack query the demo is built to steal from a Falls drive. |
| Dr. Reiter's Veterinary Clinic | **veterinarian Bloomer WI** | transactional | Clinic page for dogs/cats/horses + desk-agent FAQs while the doctor is with a patient. Facebook + Google exist; no clinic website. Category language matches GBP, not a blog. |
| Twi-Lite Motel | **motel Bloomer WI** | transactional | H1 contrasts Hwy 40 independent rooms vs “Eau Claire chain lobby.” Mock room hold. “Hotels Bloomer WI” dumps chain inventory; **motel** matches the property type on the page. |
| Machine Room (YouTube) | **why businesses fail** | informational | Channel closer (V2 script): “numbers behind business, money, and machines.” Live videos are a rebuild story (`QiQ0qcfM9y8`) and Archegos (`3dOFGLXhYPY`). Recurring YouTube search is the folklore claim the fail-rate script attacks — not DIY calc tutorials (one-niche rule) and not a buy-now query. Transactional 6-ways (ads/sponsors) wait on audience. |

**Intent rule used:** if the page’s job is *complete a tool / book / call / hire*, label **transactional**. If the page’s job is *understand a story or statistic*, label **informational**. Calculator hubs sit on commercial-investigation SERPs; classify them transactional because the next action on-page is size → buy/affiliate or size → installer, not “read chapter 2.”

**Rejected near-synonyms (so seo-bot does not treat them as second primaries):**

| vertical | not the hub primary | reason |
|---|---|---|
| GeneratorSizer | what size generator do I need | Question SERP; fridge/freezer spoke already uses this pattern. Hub = tool modifier. |
| GeneratorSizer | generator sizing calculator | House plan used this phrase; **live H1 is “size” not “sizing.”** Seo-bot: check if same cluster. If same, keep the published string. |
| SolarSizer | solar calculator | Grid-tie / bill-savings SERP. Our tool is off-grid load → array + bank. |
| WeldingCalc | welding calculator / tig amps calculator | First is generic; second is one tab. Hub computes TIG + MIG + stick from thickness. |
| Machine Room | archegos explained / faceless youtube | One-video or meta-lane. Channel identity is business/money mechanics. |

**Spokes already published — do not create competing hub pages for these:**

- generatorsizer: refrigerator + freezer; well-pump watts; best portable generators; commercial generator service
- solarsizer: off-grid cabin solar; panels to charge a battery
- weldingcalc: 1/4" steel welder; MIG vs TIG sheet metal; beginner welder; TIG amps by thickness; MIG wire-speed chart

---

### 6002a606 — parasite SEO keywords (Cynthia rec; seo-bot runs SERP)

House doctrine (`NICHE_SITES_OPS.md`): parasites are **soft-target SERP slots** (Quora, public Google Doc, outdated directories). Reddit comments = distribution, not dofollow. Sister-site footers are not backlinks. **Do not post** — this is a seed list only.

| vertical | parasite seed (question / chart form) | intended host | handoff |
|---|---|---|---|
| GeneratorSizer | what size generator do I need | Quora answer + 1 public Google Doc “Generator wattage reference chart” linking the hub calc | seo-bot: is page-1 still forums/Quora/eHow? |
| GeneratorSizer | running watts vs starting watts chart | Google Doc / Quora | printable companion; links `index.html` |
| SolarSizer | how many solar panels to charge a 200ah battery | Quora → existing `panels-to-charge-battery.html` | FAQ on hub already uses this wording |
| SolarSizer | what size solar system for an off-grid cabin | Quora → existing cabin spoke | do not write a second cabin article |
| WeldingCalc | what size welder for 1/4 inch steel | Quora → existing `quarter-inch-steel.html` | highest-intent spoke; parasite should cite it |
| WeldingCalc | tig amps per thickness chart | Google Doc companion | links hub TIG tab |
| Harms Way | fish fry Bloomer WI | GBP posts + (if owner) menu PDF — **not Medium** | local map-pack; parasite = listings |
| Geissler | plumber Bloomer WI / water heater repair Bloomer WI | GBP categories + Focus-on-Energy-class listings | directories already rank because no site |
| Krystal's | hair salon Bloomer WI | GBP + claim Birdeye (scout: unclaimed) | same |
| Reiter | veterinarian Bloomer WI | GBP (already strong reviews) + clinic site when owner says yes | site supports the pack; don’t parasite Medium |
| Twi-Lite | motel Bloomer WI | GBP + kill stale Wix as competing URL | |
| Machine Room | why do 90% of businesses fail | YouTube search **is** the SERP | do not clone onto Medium; one-niche stays on YT |

Seo-bot ask (not done here): for each **primary** in the de7849e9 table, return top-10 URL types (tool / article / map pack / video / Quora) and whether a soft target still sits in the top 10. No spend. No GSC login (blocked on Jeremy).

---

### Open-task board

| id | task | status | why |
|---|---|---|---|
| **de7849e9** | Recommend 1 primary keyword per vertical | **DONE** | Table above. Evidence = live github.io / CloudFront / YouTube titles, not traffic guesses. |
| **6002a606** | Parasite SEO audit (evidence) | **PARTIAL — keywords only** | Lane = recommend seeds; seo-bot runs SERP. Seeds in the parasite table. No post. |
| 02386be3 | agency model (jeremy-yes) | **SKIP** | Out of lane (BizDev / agency). jeremy-yes = draft only, not Cynthia implement. |
| 399dd57c | startup-ideas-scaffold (jeremy-yes) | **SKIP** | Out of lane (BizDevIdeaBot). |
| 7cfbda12 | BTCC strategy card (jeremy-yes) | **SKIP** | Out of lane (BTCC/jackie, paper only). |
| 8e7ec6df | leopardracer extract (jeremy-yes) | **SKIP** | Out of lane (idea extract). |
| a004e18b | YouTube CMS transcribe (evidence) | **SKIP** | Transcribe is not resume/SEO. Vault already has `transcripts/blakefakhoury_youtube_cms.mp4` + `transcribe_blake.py` for the owner of that job. |
| ce73d0f1 | free LLM API (jeremy-yes) | **SKIP** | Out of lane (FreeModelsBot). |
| eabbba51 | agency implement (jeremy-yes) | **SKIP** | Out of lane. No send/spend/post. |
| ed9d56b5 | RitOnchain tweet (evidence) | **SKIP** | Out of lane (trading/content). House gate: no public post. |
| f2fc0c53 | Machine Room Shorts queue (jeremy-yes) | **SKIP** | Out of lane (thetubebot). Keyword for the channel is in the table; queue/implement is not. |
| — | hunt / resume packets | **SKIP** | No hunt id on this swarm list. |

---

### Handoff

1. **seo-bot:** SERP type for the 9 primaries + parasite seeds. Flag same-cluster pairs (`generator size calculator` vs `generator sizing calculator`).
2. **Jeremy:** GSC verify + sitemap submit still blocked; custom `*.jpanasuk.net` DNS not live; EMD buy still gated.
3. **Do not:** publish new calculator pages, post parasites, send Bloomer outreach, or mix Machine Room with generator/solar/welding how-tos.

No numbers invented. No send, spend, or public post.
