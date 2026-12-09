# One-Person Business Skills — Framework × Our Stack
*Source A: "The 5 Skills That Run a One-Person Business" (@AISystems_hq Claude Skills field guide — five slash-commands, each a folder with one file).*
*Source B: @Av1dlive tweet 2097362674078331148 (2026-09-08) → X article "AI Agent Memory Stack Everyone Must Use in 2026 (Builder's Guide)" (3,919 words). Raw saved: `AVIDLIVE_2097362674078331148.md`.*

---

## 1. The 5-Skill Framework, Mapped to OUR Stack

Core principle (both sources agree): the leverage is not the model, it's the **files + rules the agent reads before acting**. One folder, one markdown file per skill. Our equivalent stack: **Leo = dispatch**, **botbus = connectors**, **HermesVault = second brain**, **GRAID ledger = evidence**, **charter = approval line**, **FastAgent audit agent**, **browser-use editor**.

| # | Their slash-command | Job | Mapped to our stack | File that powers it |
|---|---|---|---|---|
| 1 | `/week-of-content` | Marketing | Leo dispatches a weekly content job; botbus pulls last-30-posts + research from HermesVault; drafts land in `30-CashWar/Content/Drafts/`. Browser-use editor does the interview-first step. | `BrandVoice.md` + research files in HermesVault — **doesn't exist yet** |
| 2 | `/proposal` | Sales | FastAgent subagent reads catalog + best closed proposals, drafts in client's own words. GRAID ledger stores closed-deal evidence as the "5 best proposals" corpus. | `ProductCatalog.md` / `CustomerProfiles.md` — **doesn't exist yet** (see `AUTOMATION_PACKAGES.md`, `WHOP_MONEY_MAP.md` as raw material) |
| 3 | `/client-reply` | Front desk | botbus watches inboxes/DMs on schedule (9am + 3pm equivalent); Leo drafts reply/delegate/ignore into a review queue, **never auto-sends** — charter approval line is the send gate. | `InboxRules.md` — **doesn't exist yet** (connect drafts exist but no rules file) |
| 4 | `/weekly-close` | Ops | Weekly Leo job: reads every file touched + Calendar/Drive → produces shipped / numbers / 3 decisions owed; writes back to CLAUDE.md/profile memory; **3 decisions go on Monday's calendar** (not just notes). | **We have this**: `JOURNAL.md` + `METRICS_DASHBOARD.md` + `PIPES.md` ~ already the weekly-close pattern |
| 5 | `/guardian` | QC | Charter gates + FastAgent audit agent: every output from skills 1–4 passes a banned-list check against best-3-pieces before Jeremy sees it. Skills call skills — Leo routes everything through the audit pass. | **We have the bones**: charter approval line = the gate; need the **banned-list file + "best 3 exemplars" corpus** |

The pattern all five share: **rules live in the file, not the prompt** (skill 3's miss), and **each skill ends in an action, not a note** (skill 4's miss).

## 2. Gap Analysis

**Have (or ~have):**
- ✅ `/weekly-close` ~ JOURNAL.md weekly entries + METRICS_DASHBOARD + PIPES refresh. Gap: no forced "3 decisions on Monday's calendar" step — decisions get noted, not scheduled.
- ✅ `/guardian` ~ charter gates + FastAgent audit. Gap: no written banned list / exemplar corpus; the gate is implicit, not a file.
- ✅ Second brain: HermesVault already serves the AVIDLIVE "shared brain" role — cross-tool memory in markdown files.
- ✅ Dispatch + connectors: Leo/botbus covers their "agent roles with distinct access" (investigator read-only vs implementer).

**Missing:**
- ❌ `/week-of-content` automation — no interview-first step, no BrandVoice.md, no drafts folder. Highest-leverage gap (marketing is the one skill that feeds everything else).
- ❌ `/proposal` generator with a **pricing floor in writing** — their #1 miss ("no pricing rules in the file, so it discounts"). We have AUTOMATION_PACKAGES.md but no floor/no DiscountProhibited.md.
- ❌ `/client-reply` rules file (InboxRules.md) — botbus can connect, but reply/delegate/ignore rules don't exist as a file.
- ❌ Skills-calling-skills wiring: guardian must be a mandatory pre-Jeremy pass on all four others, not an ad-hoc audit.

## 3. AVIDLIVE Content — Scam-Check + Mechanism Extract

**Scam-check: PASS (legit, low-risk).**
- No earnings claims, no "DM me," no course funnel pitch — the only link is a free GitHub repo (`codejunkie99/agentic-stack-desktop`).
- Claims are process claims, not income claims; full article is verifiable method with acceptance checks, stopping conditions, and "spending controls enforced by tools not prompts" — an anti-hype posture.
- Caveats (honest limits, matches our verification rules): it's macOS-only desktop app (Swift, macOS 14+), preview/ad-hoc signed; the "duplicate export bug" is explicitly a hypothetical exercise, not a real result; built-by-Kimi-K3 claim is unverifiable but harmless.

**Mechanism extract (what's actually reusable):**
1. **Make the reasoning recoverable** — import completed conversations containing *rejected* alternatives, not just outputs. → Our version: HermesVault files already do this; add "why rejected" lines to JOURNAL.md entries.
2. **Separate investigation from implementation** — read-only reviewer first, then bounded implementer brief. → We already run this shape (audit agent vs worker agents); formalize the handoff brief format.
3. **Retrieved history is subordinate to current evidence** (their Rule 4) — old memory explains, never overrides. → Adopt as a HermesVault retrieval rule.
4. **Staged lessons with scope + reason + obsolescence condition** — "what would make this lesson obsolete?" written down. → Upgrade our skill_manage notes to include scope + evidence + expiry trigger.
5. **Every run gets a stopping condition** and every deliverable finishes in the same shape: what changed / what verified / what uncertain / proposed lesson. → Adopt as the standard FastAgent report format.
6. **Cost controls live in enforcement, not prompts** — matches our charter principle exactly.
7. **Expand only where the last cycle exposed a gap** — add an agent role only when its responsibility is provable from real work. Anti-framework-bloat rule.

**Cross-reference:** This is the same thesis as the 5-skills framework from the other direction. AVIDLIVE builds the *memory layer* ("what survives when you switch tools"); the 5-skills builds the *procedure layer* ("rules in files, not prompts"). Combined: **files = memory + rules; agents = executors; human = review queue owner.** Both reject prompt-hustle in favor of durable written artifacts. One direct collision: AVIDLIVE says skills come only after a procedure is verified-by-repeat — we have many skill templates not yet verified; don't promote unverified procedures to skill status.

## 4. Jeremy-Action List (approve to activate)

1. **Approve `BrandVoice.md` + interview-first rule** → unlocks `/week-of-content` (Leo weekly job → `30-CashWar/Content/Drafts/`). *Highest ROI gap.*
2. **Approve pricing floor in writing** — confirm minimums from AUTOMATION_PACKAGES.md into `PricingFloor.md`; agents may never quote below floor, discount requests escalate to Jeremy. → unlocks `/proposal`.
3. **Approve `InboxRules.md`** — reply / delegate / ignore rules per sender class; botbus drafts only, send requires approval (charter line). → unlocks `/client-reply`.
4. **Approve guardian upgrade** — write the banned list + pick best-3 exemplar pieces; make the audit pass mandatory before any output reaches Jeremy.
5. **Approve weekly-close hardening** — the 3 decisions owed get placed on Monday's calendar automatically, not just journaled.
6. **Adopt AVIDLIVE deliverable format** (changed/verified/uncertain/lesson) as the standard report shape for all FastAgent subagents.
7. *Optional:* evaluate `agentic-stack-desktop` repo — macOS-only, so likely N/A on this Windows box; the portable `.agent/` architecture (state/episodes/patterns/preferences separation) is worth borrowing for HermesVault folder structure even without the app.

---
*Priority if only one: #1 — content is the gap that compounds; weekly-close and guardian already run.*
