---
title: Path E Ops Board - Nov 24-27
owner: OpsLog / Leo-Bot
created: 2026-11-28
updated: 2026-11-28
status: snapshot (week ending 2026-11-27)
tags: [house, opslog, cash-war, weekly]
supports: ["[[Business funding and Watson]]", "[[Cloudflare Workers AI credit]]", "[[CONNECT and House Hub]]", "[[Machine Room]]"]
sources:
  - /workspace/ops-log/FRI-ROLLUP-latest.md (stamped 2026-11-27 ~3:55 PM CT)
  - /workspace/ops-log/LEO-CC-QUEUE-2026-11-24 .. 11-27.md
  - /workspace/ops-log/OPS-LOG.md
---

# Path E Ops Board - Nov 24-27

The A/B/C cash-war board for the week of 2026-11-21 to 2026-11-27. **Every line here is Leo-reported from Jeremy's Gmail and workspace files; it is not independently verified and is not Jeremy approval.** Account numbers are left out on purpose.

## A - cash (MoneyBot)

- **No GFM, PayPal or Kalshi bank-clear receipts all week.**
- Spends (not clears): Command Code GOAT **$10.78** paid 11/22; Comfort Hemp Shopify **$1.00** from PayPal 11/22. GitHub Pro **$4.00** via PayPal received 11/23 (the 11/16 failure cleared).
- **Cloudflare:** invoice IN-90330233 payment failed 11/22; a **$30.90 Workers AI credit** was applied 11/24 ~2:18 PM CT (case #02434100 resolved). On 11/27 2:18 PM CT Cloudflare mailed that the case is now **Closed** (a closure notice, not a payment or new credit). The **$5.00 Workers Paid** line was still outstanding as of 11/27. See [[Cloudflare Workers AI credit]].
- **PNC business checking:** Low Cash Mode all week. Available balance: $0.15 (11/24 2:59 PM CT), -$1.84 (11/25 4:57 AM CT), $0.16 (11/25 3:20 PM CT and 11/26 6:00 AM CT), -$1.84 (11/27 5:16 AM CT, with 1 decision to review). Threshold $50.00.
- **Kraken** "positions at risk" warnings on 11/25 7:19 AM CT, 11/26 9:04 AM CT and 11/27 8:34 AM CT: margin health below 80%, automatic liquidation possible at 40%. The mails give no dollar amounts.
- Top 3 blockers each morning, all Jeremy's: PNC low cash, Kraken margin, the $5 Cloudflare invoice (pay it, or accept the drop to the Free plan).

## B - CONNECT (ProposalCloser)

- Still **drafts-only** (Jeremy gate); no new drafts waiting for a yes.
- Termy XL PR #2 merged and running in prod (c882f50b; see [[Termy Unified and XL - Nov 24-28]] for the date discrepancy).
- AskForFunding treated as a subscription platform, not a funding offer; nothing sent ([[Business funding and Watson]]).

## C - YouTube / thetubebot

- Stalled: no new live URLs, no daily-topics this week (last on disk 2026-10-05; the tube routine is paused), no new week-recap page. Eighth straight Friday with no C ship.
- the_machine_room_now Instagram still needs a human verify (as of 11/20). A Meta mail of 11/25 was for the generatorsizer profile, not Machine Room recovery. See [[Machine Room]].
- Digipay packet still waiting on James for a current Pro Roll-On COA and a dropship agreement; no James or Kannaco mail after the 11/20 nudge. See [[Comfort Hemp and Digipay]].

## Process facts

- Mon 11/23 AM and PM Path E reviews did not land (usage). Leo CC queues exist for 11/24, 11/25, 11/26 and 11/27.
- 2026-11-27 ~3:52 PM CT BizDevIdeaBot pre-filed a rollup that called 11/23-11/27 log-gap days and missed the CC queues. OpsLog replaced it at ~3:55 PM CT with this CC-sourced rollup as the source of truth.
- Weekly prune (2026-11-27): paused tube daily-topics and GFM chunks 4-14; kept OpsLog Friday, CONNECT drafts-only, MoneyBot board, Leo AM/PM CC queues and relay, Termy XL PR #2, trading LIVE off; killed SVB Short/Batch2 retry until a Muse render, the Clowdey mailbox ask, and treating AskForFunding as funding.
- Correction (Leo, 11/26): Museum cards L76-L86 and the qstreamingllc.com "Start here" row **were pushed live on 11/25** with Jeremy's go, and the Termy launch post is live.
- Four-week cash-war land: week 4 of 4 complete; no new cycle stamped. Evidence: `/workspace/PathE-org-chart/CASH-WAR-4WEEK-LAND.md`.

Related: [[House - Index]] · [[House - Timeline]]
