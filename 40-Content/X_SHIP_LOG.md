# X SHIP LOG — @Jasper_Black
Log every post actually shipped (Jeremy fires). One line per post: date | slot | source | first line of post.

| Date | Slot (ET) | Source | Post | Tweet ID |
|---|---|---|---|---|
| 2026-09-06 | 8:30a value (late API) | Week1 #10 | How I make diagrams with AI without garbled text | 2096712122696925236 |
| 2026-09-06 | 12:30p asset (late API) | Week1 #12 | Lessons from running an automated faceless-video studio | 2096712126161379692 |
| 2026-09-06 | 7:30p personality | Week1 #21 | Sunday in the lab | 2096712129193939127 |
| 2026-09-06 | custom | custom tweet | Basically, you can learn AI Infrastructure in 21 days too! | 2096740983065174518 |
| 2026-09-06 | custom | custom tweet | Two ways to make serious money in GTM | 2096741501699301474 |
| 2026-09-16 | — | #29, #36, #33 | NOTHING SHIPPED — slot jobs failed (format mismatch), unlogged until now | — |
| 2026-09-20 | — | #28, #32, #38 | NOTHING SHIPPED — blocked on missing OAuth credentials | — |
| 2026-09-21 | — | (retry #28, #32, #38) | NOTHING SHIPPED — same credentials issue | — |
| 2026-09-22 | 8:30a value | Week1 #6 | This week's honest numbers from the lab: | (queued, pending Jeremy fire) |
| 2026-09-22 | 12:30p asset | Week1 #7 | Before: "pick a niche" paralysis. | (queued, pending Jeremy fire) |
| 2026-09-22 | 7:30p personality | Week1 #13 | I spent years in Fortune-100 data platforms. | (queued, pending Jeremy fire) |
| 2026-09-25 | 8:30a value | Week1 #4 | Every procedure gets written down once as a "skill" | (queued, pending Jeremy fire) |
| 2026-09-25 | 12:30p asset | Week1 #16 | Each calculator ships with real worked examples — the generator sizer must produce the answer an electrician would. | (queued, pending Jeremy fire) |
| 2026-09-25 | 7:30p personality | Week1 #19 | Sunday in the lab: finance layer reviewed, content queue loaded for the week, ML lessons scheduled, sites monitored. | (queued, pending Jeremy fire) |
| 2026-09-26 | 8:30a value | Week2 #28 | FTX's fraud was one database column. | (queued, pending Jeremy fire, uses #28 fresh not #6) |
| 2026-09-26 | 12:30p asset | Week1 #5 | Current roster: 17 bots. One gaming PC. RTX 4070, 12GB. | (queued, pending Jeremy fire, uses #5 fresh not #7) |
| 2026-09-26 | 7:30p personality | Week1 #15 | I built 17 agents on a single gaming GPU. | (queued, pending Jeremy fire, uses #15 fresh not #13) |
| 2026-09-27 | — | #27, #20, slot labeled #3 (body is evergreen #17) | UNCONFIRMED — queue was prepared, no tweet ids, live timeline not read | — |
| 2026-09-28 | 8:30a / 12:30p / 7:30p | #30, #8, #9 | QUEUED for Jeremy to fire. Not posted. | — |
| 2026-10-08 | 8:30a / 12:30p / 7:30p | #31, #35, #38 | QUEUED for Jeremy to fire. Not posted. | — |
| 2026-10-09 | 8:30a / 12:30p / 7:30p | #25, #39, #27 | QUEUED for Jeremy to fire. Not posted. | — |
| 2026-10-10 | 8:30a / 12:30p / 7:30p | #41, #44, #46 | QUEUED for Jeremy to fire. Not posted. | — |
| 2026-10-19 | 8:30a / 12:30p / 7:30p | #48 / #54 / #18 | QUEUED for Jeremy to fire. Not posted. | — |
| 2026-10-20 → 2026-10-29 | all slots | various queue picks | NOTHING SHIPPED — slot jobs ran daily and FAILED: upload-post HTTP 401 Invalid API key + X app missing OAuth 1.0a write permissions (confirmed in cron run outputs incl. 2026-10-28 07:32) | — |

## 2026-10-10 morning reconcile

- Yesterday's queue (2026-10-09): #25, #39, #27 → queued, not fired. Skip list holds them.
- The 2026-09-29 "next queue" scratch drafted #43, #52, #49 but never copied to the live fire file (its own header said "Do not copy ... until Monday's evening ship-log gate has run"). Monday's gate never logged them as queued or shipped — so #43, #52, #49 remain AVAILABLE and stay in reserve, not pulled today.
- Today's fresh picks from Week 3 (never queued, never shipped): #41, #44, #46. No Ret Paladin. No auto-posting.

## 2026-09-28 morning reconcile

- The old table rows began with `|||`, so the log did not render as a table. Rebuilt as a normal markdown table. Row text is unchanged.
- Live @Jasper_Black timeline was not read. X API total balance was $0.00 (prepaid −$0.06), so this reconcile is the ship log plus the 2026-09-27 queue only.
- 2026-09-27 (#27, #20, and a slot labeled #3 whose body is evergreen #17) is UNCONFIRMED. An earlier line that said NOTHING SHIPPED for that day was wrong: the account was never checked. Do not treat those three as shipped, and do not re-queue them today.
- Real Week 1 #3 was never queued. It is fresh again.
- 2026-09-28 queue in X_DAILY_QUEUE.md: #30 value, #8 asset substitute, #9 personality. Jeremy fires. Nothing posted from this run.

## 2026-09-22 table gap

The 2026-09-22 queue was #6, #7, and #13. #13 was missing from the table and is now a row: 7:30p personality, Week 1 origin story, first line "I spent years in Fortune-100 data platforms.", status queued pending Jeremy fire. It stays on the skip list. It was not fired from this run, and it should not be queued again until the account is actually checked.
