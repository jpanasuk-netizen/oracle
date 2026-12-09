# proAlishke — "The 3 A.M. Problem" Triage → BTCC Paper Loop (2026-09-08)

Source: https://x.com/proAlishke/status/2097279593249993042 → article 2097272742051487745 ("The 3 A.M. Problem")
Author: @proAlishke — quant trader ("I don't guess, I model"). Tweet JSON fetched live 2026-09-08 via api.fxtwitter → `/tmp/proAlishke.json` (32,560 bytes, 14 likes / 19 bookmarks at fetch). Article body sits behind X auth wall (api 404, page http_error) — sections below map the confirmed triage extraction, no numbers invented.

## The core idea
The 3 A.M. problem: what your bot does at 3 A.M. when nothing works as modeled. Survival isn't one good strategy — it's a funnel + lifecycle + build order that kills bad ideas before they cost money. Paper-only architecture; every lesson below maps to a BTCC paper-loop control.

## Survival funnel: 100 → 30 → 9 → 3 → 1
100 raw ideas → 30 survive first data gates → 9 survive paper → 3 reach pilot → 1 goes live. Most ideas die cheap (in gates/paper), almost none earn size. BTCC mapping: the funnel IS the PAPER→PILOT ladder — no stage-skipping, ever.

## 6-state signal lifecycle
`CANDIDATE → VALIDATED → PAPER → PILOT → LIVE → RETIRED`
- Every signal lives in exactly one state; transitions require evidence, not opinion.
- RETIRED is terminal and honorable — dead strategies stay dead (no zombie re-entry without re-validation from CANDIDATE).
- BTCC mapping: mm_paper / BTCC paper loop stages mirror this; a signal in PAPER cannot take PILOT-sized risk.

## 5 structural failures (the article's kill-list)
1. **Unverified stop** — a stop-loss assumed to work but never tested against real fills/gaps. Dies at 3 A.M. when liquidity vanishes.
2. **Maker-grades-homework** — the builder grades its own backtest. No independent verification → overfit passes.
3. **Non-idempotent double-position** — retry/duplicate order path with no idempotency key → one intent becomes two positions.
4. **Prose-lessons** — lessons written as prose, not as executable gates. A lesson that doesn't change code isn't a lesson.
5. **Silent drift + 90s deadman flatten** — no drift detection, no deadman. Stale/ranging-drifted bot keeps trading; the fix is a deadman that flattens everything if the loop goes quiet >90s.

## Build-brakes order (build this sequence, no skipping)
1. **Ledger** (record every intent/fill first — nothing exists unless the ledger says so)
2. **Kill switch** (global halt + per-signal halt, tested before any strategy code)
3. **Data gates** (bad-data rejection before logic ever sees a tick)
4. **Paper loop** (full lifecycle in PAPER with broker-simulated fills)
5. **Verification** (independent checker — never the builder — grades paper results)
6. **Research** (new ideas enter only via CANDIDATE, against verified data)
7. **Pilot ladder** (PAPER → PILOT in small-size steps, each with promotion criteria)

## Architecture takeaways → BTCC paper loop
| Article control | BTCC implementation |
|---|---|
| Idempotency | **Idempotent order keys via intent hash** — every order intent hashed (signal+side+size+bar); duplicate keys rejected before routing. Kills failure #3. |
| Broker truth | **Broker-truth reconcile** — every fill reconciled against broker statement, not internal state. Unverified stops (#1) die here. |
| Independent grading | **Falsification gauntlet incl. shuffled-label control** — builder never grades own work; shuffled-label run must destroy the edge or the edge isn't real. Kills #2. |
| Ledger-first | **Ledger-first** — intent → ledger → route → fill → reconcile. No ledger entry, no order. (Build step 1.) |
| Deadman | **90s deadman flatten** — loop heartbeat monitored; >90s silence flattens all paper positions and halts. Kills #5. |
| Prose → gates | Every lesson from a paper loss becomes an executable gate, not a paragraph. Kills #4. |

## 90-day constraints compound
Small-account rule (0.2–0.5% risk/trade) over ~90 days: survival comes from avoiding ruin, not from win rate. The funnel + lifecycle + deadman are what let compounding work — one 3 A.M. blowup erases 90 days. Paper-only until the loop proves itself across a full quarter.

## KILL list (explicit, non-negotiable)
- **No live size.** Paper fills only. (jackie exception only — named, explicit, never assumed.)
- **No unattended live.** No bot runs real capital while nobody watches; deadman + human gate required.
- **No skipping PAPER → PILOT ladder.** No signal jumps states on narrative, backtest-only evidence, or impatience.
- No live orders / wallet moves / affiliate links from this file — architecture teaches, execution KILLs.
- No publish without jeremy-yes gate. Draft only. Evidence required for every promotion claim.

## Provenance
- Tweet JSON: `/tmp/proAlishke.json` (live fetch 2026-09-08, code 200).
- Article body: not directly retrievable (X login wall; api.fxtwitter article endpoint 404, page extract http_error, x_search out of credits). Triage maps the confirmed extraction; revisit and diff against full text when accessible.
