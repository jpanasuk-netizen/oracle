---
author: leo
created: 2026-09-17
supports: ["[[CASHFLOW_TRACKER]]"]
contradicts: []
supersedes: ["[[CASHFLOW_TRACKER]] monthly-burn MISSING (2026-09-05)"]
---

# Burn $400 — written into the tracker, awaiting your sign-off

**Status: COMMITTED to the live vault, pending your review here.** Jeremy said "k"
to committing (2026-09-17). Nothing in this note spends, sends or publishes — it
is a ledger correction — so it went through vault-loop rather than stopping at
this gate. Flagged here anyway so you can reject it if the read is wrong.

## What changed
`70-Finance/CASHFLOW_TRACKER.md` — commit `104123a` on `main`, branch
`loop/burn-400-verified` (deleted after commit).

1. **Monthly burn: `MISSING` → `$400/mo` all-in.** Source: Jeremy, 2026-09-17,
   stated directly — confirmed $400 is "the whole thing" and *includes* the
   Grok/bot subscription rather than sitting on top of it. This was the file's
   own standing ask since 2026-09-05.
2. **Runway is now computed** (first time it has been computable):
   - $500 verified lifetime in (5 GoFundMe donors, page-checked 2026-09-05)
   - $400/mo out
   - **Runway: none.** 1.25 months of burn, already consumed. Last verified
     dollar arrived Aug 29. All pipes A/B/C to date: $0.00 revenue.
   - To hold level from 2026-09-17 to year-end: **~$1,400** (3.5 mo × $400,
     labelled as arithmetic on Jeremy-stated burn, not an income projection).
3. Forward-view row `Grok/bot sub (amount MISSING)` → `$400/mo burn (running)`.
4. `On-hand cash balance` left **MISSING** — not invented, and no longer blocking.

## Review (vault-loop critic pass) — PASS
Verbatim verdict and the 5 blocking checks: `70-Finance/CASHFLOW_TRACKER.md`,
"## Review — 2026-09-17" section. Rule 2 (no invented numbers) traced all three
figures to source; rule 4 (append-don't-rewrite) confirmed copy-level diff on
every pre-existing line except the superseded ones.

## Open the critic flagged (non-blocking)
1. **The $400 is unitemized.** Honest but coarse. A breakdown (rent / food /
   phone / utilities / subs) would make it actionable — you could see which
   line has slack. One more ask, whenever you want it.
2. **Spec/target mismatch:** `REVIEW_RULES.md` wants the verdict in the changed
   note's frontmatter; CASHFLOW_TRACKER has no frontmatter block, so the
   verdict was recorded in-body instead. Worth fixing in the rules later.

## Your move
Nothing required — this is already live and reversible. Say "reject" and I'll
revert the commit. Say "itemize" and I'll split the $400 into lines.
