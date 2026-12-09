# Machine Room — Batch 2 scripts status
Drafted 2026-09-05 · folder `BATCH2/` · Jeremy gates render/publish (same gate as Batch 1).
No renders, no uploads.

## What shipped
Three full narration scripts (not beat-map outlines) in the lane that's working: money/business **mechanics** documentaries.

| File | Primary title | Format | Adjacent to |
|---|---|---|---|
| `script1.md` | How FTX's $8 Billion Hole Actually Worked | Documentary (V1-style collapse) | V1 Archegos |
| `script2.md` | The $938 Million Movie That Lost $167 Million | Explainer + doc bones (V2-style myth) | V2 "90% fail" |
| `script3.md` | How Credit Cards Actually Make Money When You Pay On Time | Explainer / How-X-Works | V2 honest-numbers |

**Picked from the brief (or adjacent):** FTX hole; Hollywood accounting (the billion-dollar movie that "lost" money); credit-card interchange when you pay on time.
**Skipped:** restaurant-failure stats (too close to live V2); fax-machine monopoly (weaker viewer-moment than the swipe).

CTA chain: 1 → Hollywood · 2 → credit cards · 3 → FTX + Hollywood (batch loop).

## Title-option lists

### Script 1 — FTX
1. How FTX's $8 Billion Hole Actually Worked *(recommended — How X Actually Works)*
2. The $8 Billion They Hid Behind a Fake Customer
3. Why a $32 Billion Company Had Nothing in the Vault

5-second hook: *They hid an eight-billion-dollar hole behind a fake customer's name.*
Curiosity loop (by ~45s): the fake customer's name. Resolved near the end: "Korean friend" sham account, $8.9B.

### Script 2 — Hollywood accounting
1. How Hollywood Accounting Actually Works
2. The $938 Million Movie That Lost $167 Million *(recommended — V2 big-number hook)*
3. Why Hit Movies Never Show a Profit

5-second hook: *A nine-hundred-thirty-eight-million-dollar movie. The studio booked a one-hundred-sixty-seven-million-dollar loss.*
Curiosity loop (by ~45s): how a hit hides a $167M loss. Resolved: three related-party pipes (distribution fee, overhead, self-interest) + two books.

### Script 3 — Credit cards
1. How Credit Cards Actually Make Money When You Pay On Time *(recommended — How X Actually Works)*
2. Is Paying Your Card Off Really Free? *(Is X Really Cheaper pattern)*
3. Why Banks Love Customers Who Never Pay Interest

5-second hook: *You pay in full. Zero interest. Someone still gets paid — just not by you.*
Curiosity loop (by ~45s): if the issuer's net on transactors is slightly negative, why keep mailing the card? Resolved: volume + annual fees + option to revolve; 80% of profit is still interest.

## QA (narration only, visuals stripped)
| Script | Words | Visual beats | Est. runtime @155 wpm | Hook words | Loop by 45s | CTA to next |
|---|---|---|---|---|---|---|
| 1 | 1,338 | 18 | ~8.6 min | 10 | yes (name) | → script 2 |
| 2 | 1,304 | 17 | ~8.4 min | 9 | yes (pipes) | → script 3 |
| 3 | 1,336 | 18 | ~8.6 min | 14 | yes (why mail the card) | → 1 + 2 |

Target was 1,200–1,500. Visuals are PIL-drawable (boxes, arrows, tallies, timelines, scoreboards) — same stack as `V1_VISUAL_PLAN.md` (navy/gold, no image-gen labels).

## Source lines (every stat)

### Script 1 — FTX
- FTX Series C: **$400M at $32B**, Jan 31 2022 — Forbes; Decrypt; PitchBook. Investors: Temasek, Paradigm, Ontario Teachers' Pension Plan, SoftBank Vision Fund 2.
- `allow_negative`: Gary Wang SDNY testimony, Oct 2023 (code ~July 31 2019; on for Alameda same day; ordinary customers did not get it; withdrawals below zero with no limit). CourtListener `gov.uscourts.nysd.590940.352.0.pdf`.
- June 2022 hole: Nishad Singh testimony — Alameda **~$2.7B** platform deficit + **~$8B** user funds owed (TechCrunch 2023-10-16). Combined ~$11B is addition of those two sourced figures, labeled "neighborhood of."
- Sham account / **"Korean friend" / $8.9B** / Aug 2022 knowledge: FTX debtors' report, John J. Ray III, June 26 2023 (Case 22-11068-JTD, Doc 1704-1). Petition-date customer liability **~$8.7B**; **>$6.4B** fiat/stablecoin misappropriated.
- WSJ 2023-03-02: FTX presentation — **$8.9B** deficit; Alameda borrowed **$9.3B**; **$11.6B** customer balances vs **$2.7B** identified assets (petition-date prices).
- CoinDesk 2022-11-02: Alameda BS as of June 30 — **$14.6B** assets; **$3.66B** unlocked FTT; **$2.16B** FTT collateral; **~$8B** liabilities of which **$7.4B** loans.
- Collapse week: CoinDesk Nov 2 → CZ FTT sale Nov 6 → SBF "FTX is fine" Nov 7 → Binance LOI Nov 8 → walk Nov 9 → Chapter 11 **Nov 11 2022**.
- John J. Ray III first-day declaration, Nov 17 2022: "Never in my career have I seen such a complete failure of corporate controls…"
- DOJ SDNY 2024-03-28: **25 years**; forfeiture **>$11B**. Kaplan: customers **~$8B**, investors **~$1.7B**, lenders **~$1.3B**. Conviction Nov 2 2023, seven counts.
- Reuters 2024-10-08 / AP 2024-05-08: plan confirmed Oct 7 2024; up to **$16.5B**; **98%** of customers (claims ≤$50k) at least **118%** of Nov 2022 account value.
- Kaplan "Las Vegas" line: sentencing coverage (The Verge / Bloomberg).
- Spend categories (real estate, donations, stadium): Singh testimony via TechCrunch — **no dollar amounts** assigned.

### Script 2 — Hollywood
- *Order of the Phoenix:* Deadline (Fleming, 2010-07-06) leaked WB statement — worldwide gross **$938.2M**; still **>$167M** in the red; interest **~$57M**. Box Office Mojo original-release worldwide **$938.2M**; budget **$150M**.
- *Coming to America:* Box Office Mojo worldwide **$288.8M**; budget **$36M**. Paramount claimed **~$17–18M** net loss (LAT 1990-02-04, 1990-03-23). Murphy **$8M** salary + **15%** of film rentals (LAT). Buchwald: formula "unconscionable"; 1992 award **$900,000**; 1995 settlement **$825,000**, judgment vacated. Overhead **15%** (LAT 1990-05-17).
- *Forrest Gump:* Paramount as of 12/31/1994 — receipts **$191M**, outlays **$253.5M**, loss **$62.5M**; P&A **$73.5M**, distribution **$62M**, Hanks+Zemeckis **$62M**, interest **$6M** (UPI 1995-05-24; LAT 1995-05-24). BO already **>$350M** by then. Groom: **$350k** rights + **3% of net**; 1995 settlement incl. seven-figure *Gump & Co.* rights + a gross percentage (UPI).
- Theater cut: "often roughly half" — industry split, **not a precise average**.
- Dist. fee "often ~30%": Deadline dealmakers, labeled **common**, not a statute.
- Two-books framing is mechanism. **No invented parent-studio profit number.**

### Script 3 — Credit cards
- **>75%** of U.S. households with a general-purpose card: SCF 2019, cited in Adams/Bord/Katcher FEDS Note 2022-09-09.
- Revolving credit **>$1T** end-2021: Fed G.19, same note.
- MDR **2.21%** (2023); credit interchange **~1.80%** since 2017: EPC dashboard citing Nilson / Verisk.
- Network **~0.14%**; rewards **~1.40–1.57%**; basic interchange **~1.7%**, premium **~2.1%**; **$30B** cash/debit→credit transfer; **$9.2B** from households **<$150k**: NBER Digest July 2026 (WP 35067).
- Credit function **~80%** of profitability; transactions slightly negative (**~−4%** of ROA); late/other fees **~15–16%**: FEDS Note 2022-09-09 (Y-14M, 13 issuers, ~80% of balances).
- End-2021: **1.3¢** net transaction income per dollar before rewards; **1.5¢** rewards: same note, Appendix Figure B.
- Heavy revolvers **20.33%** of accounts, **9.25%** of spend, **67.18%** of revolving, **72.18%** of interest, **$60.5**/month finance charges; transactors **21.47%** of accounts, **39.11%** of spend (~40%): Table 1, same note, 2014–19.
- CARD Act 2009: statute only; **no invented dollar save**.
- Visa/MC as networks, not lenders: four-party model; script flags Amex/Discover as more three-party.

## Cuts (could not source, so not in VO)
- Restaurant "82% fail by year 5" — skipped as a topic (V2 already did BLS survival).
- Any $65B Alameda "credit line" figure (journalistic paraphrase of Wang; used "no limit" from the transcript instead).
- Any invented HP/Potter parent-company profit.
- Any "average" theater split more precise than "roughly half."
- Fax-monopoly revenue as a Batch 2 video (j2/eFax is real; weaker viewer-moment).

## Production notes (from Batch 1)
- PIL diagrams only for labeled text (image-gen garbles proper nouns — `V1_VISUAL_PLAN.md`).
- MPT renders sequential, not parallel.
- Burned subs required (muted-feed rule). V1 QC-failed on subs once.
- `containsSyntheticMedia=true` on upload.
- 72h spacing, 6pm CT, category 27.

## Wave 3 conversion (2026-11-05, thetubebot)
- Pool hit floor-8 (7 verified fresh) → converted the remaining unused BATCH2 angles: 16 posts (#77-#92) in `40-Content/X_WEEK5_JASPER.md` (15 VALUE + moment #2 Micron fab as AUTHORITY — the only unused authority moment; #76 took moment #7).
- Wave-3 angles — script1: pension investors, $11.6B-vs-$2.7B 4:1 gap, 'FTX is fine' 24h beat, where-the-money-went, recovery≠safety. script2: theater cut/film rental, Murphy gross deal, Buchwald vacated win, Gump itemized ledger, related-party billing generalization. script3: $60.50/mo revolver bill, 15-16% fee engine, network 0.14%, CARD Act gap, one-statement-away.
- Batch-2 scripts now mined three waves (Week 2, Week 4, Week 5). Remaining unused material is thin — next refill needs Batch 3 scripts or fresh machine-room clips.
