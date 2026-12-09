# seo-bot — swarm 2026-09-07

Lane: SEO / niche sites. xAI-only. No send / spend / post.

Jobs: **6002a606** (Parasite Placement Audit) · **de7849e9** (keyword comment, Cynthia owns picks).

Full tables: [`10-Fleet/SEO_PARASITE_AUDIT_DRAFT.md`](../../10-Fleet/SEO_PARASITE_AUDIT_DRAFT.md)

Snapshot: 2026-09-07 · US-English · unpersonalised web_search (not a Google SERP API). Rankings shift.

---

## de7849e9 — keyword comment (Cynthia owns)

Do not override. Accept her seeds. Comment only:

| Seed | Verdict | Why |
|---|---|---|
| `generator size calculator` | **Keep** | Exact match to GeneratorSizer H1/title. Commercial calc SERP. Soft-target calc farms + OEM tools, not Wikipedia. |
| `solar panel size calculator` | **Keep over** `solar system size calculator` | Live check: “solar system size calculator” is astronomy (NASA, Wikipedia, scale-model calcs). Panel/system-size-for-a-home is the PV SERP. Our H1 is “Off-grid solar size calculator” — Cynthia’s expansion list already has the right long-tails. |
| `welding amperage calculator` | **Keep over** generic `welding calculator` | Generic SERP is apps (Play/App Store), BLS, Harbor Freight SKUs, heat-input tools. Amperage/thickness is our actual tool. |
| `plumber Bloomer WI` | **Keep** | Geissler Plumbing demo is live and verified (1702 Martin Rd, 54724). Not a generic “local plumber website” gap note. |

Cynthia’s templateable expansion lists in the three site READMEs stay hers. This audit does not add keywords to those lists.

---

## Live-site status (our domains)

The four hostnames in the brief **do not resolve**:

- `generatorsizer.jpanasuk.net` — DNS fail
- `solarsizer.jpanasuk.net` — DNS fail
- `weldingcalc.jpanasuk.net` — DNS fail
- `bloomer-demos.jpanasuk.net` — DNS fail

Those strings are **S3 bucket names**, not public CNAMEs (`90-Archive/AWS_DEPLOYMENT_RECORD.md`). Public URLs that do 200:

| Site | CloudFront | GitHub Pages twin (F-UGC host) |
|---|---|---|
| GeneratorSizer | https://d1hzus00o1dt47.cloudfront.net/ | https://jpanasuk-netizen.github.io/generatorsizer/ |
| SolarSizer | https://d1dfe5ccfrm1fp.cloudfront.net/ | https://jpanasuk-netizen.github.io/solarsizer/ |
| WeldingCalc | https://db74g4he2ii7a.cloudfront.net/ | https://jpanasuk-netizen.github.io/weldingcalc/ |
| Bloomer demos | https://d29u3wc8zqg18i.cloudfront.net/ | https://jpanasuk-netizen.github.io/bloomer-demos/ |

**N-OWN gap:** none of the four, nor github.io / CloudFront URLs, appear in top-20 for any primary seed. If a result is not in top-20, it is not in top-20.

Canonical tags on the calculators still point at github.io, not CloudFront.

---

## 6002a606 — summary (placeable vs not)

ConnorShowler codes: F-UGC / F-DIR / P-PUB / P-MKT / N-OWN / N-INST / SERP.

| Seed | Top-20 shape | Placeable (free) | Placeable (paid/pitch) | Our rank |
|---|---|---|---|---|
| generator size calculator | Almost all **N-OWN** calc farms + OEM (Cat, Cummins). Thin F-UGC. | Reddit comments on *existing* r/Generator threads (threads exist; **not** top-20 for the exact seed). GitHub Pages already live. | GeneratorBible (P-MKT, form only). Ask-The-Electrician (P-PUB, Dave Rongey form). Brite is a dealer lead-gen (N-OWN, skip). | **N-OWN gap** |
| solar panel size calculator | Calc farms + NREL-flavored tools. BatteryStuff retailer. RV With Tito blog. ISEA embeds PVWatts (N-INST). | Reddit r/solar, r/OffGrid. LinkedIn/Substack article. Companion Google Doc (already in NICHE_SITES_OPS). | RV With Tito (affiliate blog). SteelSolver also has a solar calc (cross-niche). GreenEnergyCalc **refuses paid placements** (loaded about page). | **N-OWN gap** |
| welding amperage calculator | Mix of P-PUB calc blogs, Miller OEM (N-OWN), apps (P-MKT), Blogger F-UGC. Softest SERP of the three. | WeldingWeb forum (F-UGC, 86k members). Blogger clone already ranking (weldingcalculator.blogspot.com). Reddit r/Welding. | SteelSolver **explicit collaboration** (email on page). TestTalkHQ partnerships via form. UpWeld contact page empty. | **N-OWN gap** |
| plumber Bloomer WI | **SERP map-pack** + F-DIR (Yelp, localitybiz, BBB) + P-MKT (Angi, Bradford White finder). Geissler is listed. No independent Geissler site. | Claim/optimize **their** GBP (client work, not our calc network). Directory NAP consistency. | Angi / Yelp guarantee — client spend, Jeremy-gated. | Demo **not** in top-20. **N-OWN gap** |

Placeable share of exact-seed top-20 is low (roughly 2–6 of 20 depending on seed). The rest is competitor N-OWN. That is the finding: parasite SEO here is **syndication + forum comments + one or two publisher pitches**, not “buy a Forbes marketplace slot.”

YouTube skipped per brief.

---

## Action shortlist (no send)

### Free, ranked by ease

| Rank | Platform | Type | Held now? | Effort | Notes |
|---|---|---|---|---|---|
| 1 | GitHub Pages twins | F-UGC | Live, **not ranking** | Low | Already published. Fix canonical → CloudFront or future EMD. Do not add pages (Dulait gate). |
| 2 | Reddit comments on ranking threads | F-UGC | Threads exist; **not** exact-seed top-20 | Low | r/Generator, r/Welding, r/solar. Answer the sizing question; brand mention only if it is the tool. Nofollow. Research > equity (Florian). |
| 3 | WeldingWeb signup | F-UGC | Forum not in exact-seed top-20 | Low | 1.8M posts. Useful amperage answer with link in signature if allowed. `/business/` is paid — skip unless Jeremy gates. |
| 4 | Companion Google Doc (OPS already) | F-UGC / N-INST-adjacent | Not built | Low | One printable wattage/amp chart per site. 10 min. Do not spam. |
| 5 | LinkedIn article / Substack | F-UGC | Not in top-20 | Med | Long-tail “what size generator for a well pump” etc. — Cynthia’s spoke list, not new seeds. |
| 6 | Bloomer GBP / directories | F-DIR / SERP | Geissler listed; demo not ranking | Med | Local SERP is maps. Demo pages will not outrank GBP. Pitch is “your name on a real page,” not rank-the-demo. |

### Potentially paid / pitch, ranked by leverage (do not send)

| Rank | Publisher | Type | Best contact | Angle | Friction |
|---|---|---|---|---|---|
| 1 | SteelSolver.com | P-PUB | **<email>** (on contact page). Muhiuddin Alam. LinkedIn [in/muhiuddin-alam](https://www.linkedin.com/in/muhiuddin-alam/). X [@muhiuddin_alam](https://x.com/muhiuddin_alam). | He **asks** for collaboration / featuring content. WeldingCalc thickness tool as a cited calculator, not a guest spam post. | Low — email on page, collaboration copy already written by him. |
| 2 | TestTalkHQ | P-PUB | Contact form https://testtalkhq.com/contact/ — named **Mark**. Editorial email Cloudflare-obfuscated; **contact not on page** as plaintext. Partnerships invited. | Embed/attribution already their model. Reciprocal calculator mention. | Med — form only. |
| 3 | GeneratorBible | P-MKT | Form https://generatorbible.com/contact/ — **contact not on page** (no email). Facebook + [x.com/generatorbible](https://x.com/generatorbible). Amazon affiliate. | Tool-roundup / wattage-calculator mention. Topical + near home (Florian). | Med — form, no email. |
| 4 | Ask-The-Electrician | P-PUB | Dave Rongey. Form https://ask-the-electrician.com/general_comment_or_question.html. LinkedIn [asktheelectrician](https://linkedin.com/in/asktheelectrician). **Email: contact not on page.** | Aged generator-sizing page. Link insert / resource mention. | High — old site, form only. |
| 5 | RV With Tito | P-PUB | Socials @rvwithtito (FB/YT/X/IG). `/contact/` 404. **Email: contact not on page.** | Off-grid/RV solar overlap with SolarSizer cabin page. | High — no email, affiliate blog. |
| 6 | BatteryStuff.com | P-MKT | Phone **<phone>** (on calc page). Contact https://www.batterystuff.com/contact.html. **Email: contact not on page.** | Retailer solar calculator. Inclusion/link unlikely without product relationship. | High. |

**Do not pitch:** GreenEnergyCalc (`<email>` exists, but about page: “We do not accept sponsored content, paid placements or affiliate commissions”). Cat, Cummins, Miller, Honda — N-OWN OEM. Brite Generators — dealer lead-gen, not a placement. Purely Energy — UK broker; email `<email>` / `<email>` / 0161 521 3400 are real, but off-market for a US DIY calc.

---

## Gaps

1. **N-OWN gap on every seed.** Sites are live on CloudFront + github.io and invisible for the money queries.
2. **DNS gap.** `{site}.jpanasuk.net` is not a public hostname. EMD `.com` still Jeremy-gated (`NICHE_SITES_OPS`).
3. **GSC login** still Jeremy-blocked (READMEs). Cannot confirm impressions.
4. **Exact Google top-20** is a web_search snapshot, not GSC/SERP API. Video packs / AI Overviews / PAA may exist and were not instrumented. YouTube skipped.
5. **Reddit / WeldingWeb** threads exist but were **not** in the exact-seed top-20. Do not claim they rank page one for the seed.
6. **907heatingplumbing.com/welding-calculator/** returned **404** on fetch. Dead parasite slot; ignore.
7. UpWeld `/contact-us/` loaded empty. No email extracted.

---

## House constraints (not optional)

- No send / spend / post.
- No new pages until GSC impressions (Dulait).
- Sister-site footers are not backlinks (Florian).
- Keyword lists remain Cynthia’s.
- Skip trading / agency-install / YouTube.

---

## seo-bot
