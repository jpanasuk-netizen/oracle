# Authority Moments Draft — Jeremy

Seven moments from the actual record. No embellishment. Facts sourced from biography only; anything uncertain is flagged.

---

## 1. The Recovery Engagement — 19 of 20 Accounts Saved

**WHAT HAPPENED:** On a Fortune-100 data platform recovery engagement, the team walked in with 20 accounts failing and walked out having recovered 19 of them. Informatica specialist work — the kind where you get called in after someone else's build has caught fire. The number is the point: 19/20 is not "we helped," it's "we saved nearly everything."

**THE LESSON:** Rescue work is a different skill than greenfield work — diagnosis under pressure, not construction with a clean whiteboard.

**THE BELIEF:** The ability to arrive when things are already broken and fix them is worth more than the ability to build something new. Most data platforms are broken; few people can be handed a mess.

**CONTENT ANGLES:**
- Post: "19 of 20. Here's what a data platform rescue actually looks like from the inside — and why the account you think is dead usually isn't."
- Video: The rescue playbook — the first 5 things to check when you inherit a broken Fortune-100 data stack.
- Post: Why data platform projects fail (collected from 20 failing accounts — the failure patterns repeat).

**PILLAR:** AI-infrastructure-in-public / business-failure forensics (enterprise scale)

---

## 2. Micron Fab Data — PowerExchange CDC Off SQL Server at Semiconductor Scale

**WHAT HAPPENED:** Built CDC pipelines (PowerExchange) off SQL Server, ran PowerCenter Grid/HA, and landed data via Big Data Edition into Teradata and Hadoop — across multiple semiconductor fabs. Fab data doesn't forgive downtime; the grids had to be genuinely high-availability, not nominally.

**THE LESSON:** Enterprise HA isn't a checkbox — Grid/HA at fab scale means designing for failure as a normal event, not an exception.

**THE BELIEF:** Real infrastructure skill is proven in environments where downtime has physical-world cost. Semiconductor manufacturing data is one of those.

**CONTENT ANGLES:**
- Post: "What CDC at semiconductor-fab scale taught me about change data capture that no tutorial will."
- Video: Grid/HA explained by someone who ran it where the stakes were physical — what "high availability" actually costs.
- Post: The Teradata-vs-Hadoop landing layer decision at Micron — how the tradeoffs looked in practice, not in a slide deck.

**PILLAR:** AI-infrastructure-in-public

---

## 3. The Warehouse Nights — Cargill, Horizon Milling, Dawn Foods

**WHAT HAPPENED:** Hands-on ops across Cargill oils (20+ warehouses, nightly ERP cuts after hours), Horizon Milling, and Dawn Foods. At Dawn Foods, the warehouse load process went from 8 hours to under 1 hour. This wasn't dashboard work — it was sitting inside operational systems at night, with real warehouses running on the output.

**THE LESSON:** Eight hours to under one isn't a tech win; it's a business win measured in hours of a real operation's day.

**THE BELIEF:** Data work that can't be traced to an operational number someone feels (hours saved, trucks shipped) is decoration. The best engineering happens close to the physical operation, after everyone else has gone home.

**CONTENT ANGLES:**
- Post: "8 hours → under 1. The warehouse load process fix, step by step — and why the answer was boring."
- Video: Night-cut ERP operations: what running data jobs at 2am for 20+ warehouses teaches you about fragile systems.
- Post: The gap between enterprise data teams and the warehouse floor — stories from Cargill/Dawn and why most BI never reaches the people it was built for.

**PILLAR:** business-failure forensics (positive case) / credibility for "I've touched real ops"

---

## 4. The Collapse — Two Years Rebuilding From Scratch

**WHAT HAPPENED:** The Informatica-only skillset became obsolete. One tool, one vendor, one skill — and the market moved. Jeremy spent roughly two years rebuilding from scratch.

**THE LESSON:** Specializing deeply in a single proprietary tool is a leveraged bet, and leverage cuts both ways.

**THE BELIEF:** Skill diversification isn't career insurance theater — it's the difference between a two-year detour and a two-year death. He now bets on fundamentals (systems, data, ops judgment) that transfer, over tool mastery that doesn't.

**CONTENT ANGLES:**
- Post: "I spent two years rebuilding my career from zero because I bet everything on one tool. Here's the exact sequence." (forensics tone, not confessional)
- Video: The obsolete-specialist problem: how to audit your own skill stack for single-vendor exposure.
- Post: What he'd tell his 2015 self about specialization vs. range — with the receipt.

**PILLAR:** business-failure forensics (anchor moment for the whole pillar)

---

## 5. The 4070 Lab — 15 Containers on a Single Consumer GPU

**WHAT HAPPENED:** Built a private AI lab on one RTX 4070: a 15-container Docker stack (tabby-tavern among them), DeerFlow, and local Qwen models. No cloud bill, no cluster — one gaming GPU and a Dockerfile discipline.

**THE LESSON:** The gap between "I want to run local AI" and "my AI stack runs" is 15 containers of unglamorous engineering. Constraint (one GPU) is a forcing function for good architecture.

**THE BELIEF:** You don't need an enterprise budget to build serious AI infrastructure. A single consumer GPU, run well, teaches you more than rented API credits ever will — and it's yours, private, and always on.

**CONTENT ANGLES:**
- Video: Full tour of the 15-container lab — what each container does and why it earns its RAM on a 4070.
- Post: "Everything I run locally on one RTX 4070 (and what I still send to the cloud)."
- Series: Local model routing in practice — when Qwen local is good enough and when it isn't, from someone who actually routes daily.

**PILLAR:** 4070-lab-building

---

## 6. The Fleet — 17 Bots With Governance, Not Vibes

**WHAT HAPPENED:** Runs an agent fleet of 17 bots under real governance: evidence gates (bots must show proof before claims ship), charter rules, and GRAID — a self-graded, append-only prediction ledger that keeps the fleet (and its operator) honest over time.

**THE LESSON:** One human plus agents scales only if you build the accountability layer first. Un-governed fleets don't scale — they drift.

**THE BELIEF:** The future isn't "AI replaces people" or "people ignore AI" — it's small human teams operating agent fleets with real governance. The moat is the governance layer, not the agents.

**CONTENT ANGLES:**
- Post: "17 bots report to me. Here's the governance layer that keeps them from lying to me." (evidence gates, charter rules)
- Video: GRAID explained — why an append-only prediction ledger is the cheapest, hardest-to-fake accountability system for an agent fleet.
- Post: The failure modes of running a bot fleet without governance — drawn from his own logs, not hypotheticals.

**PILLAR:** one-human-plus-agent-fleet (anchor moment)

---



**THE LESSON:** Scarcity is the honest deadline. A cash war strips strategy down to what actually produces money this week — and doing it publicly means every claim has to be verifiable.

**THE BELIEF:** Transparency under pressure is the strongest form of credibility. Building (and failing, and winning) in public while under real financial constraint proves the playbook works or it doesn't — no positioning available.

**CONTENT ANGLES:**
- Video: The 30-day cash-war scoreboard — what got monetized, what didn't, receipts included.
- Post: Why he chose public over quiet: the argument that build-in-public is worth more during a collapse than during a launch.

**PILLAR:** cash-war transparency (anchor moment)

---

## Quick Map

| # | Moment | Pillar anchor |
|---|--------|---------------|
| 1 | 19/20 recovery | AI-infra / failure forensics |
| 2 | Micron fab CDC/HA | AI-infra |
| 3 | Warehouse nights (8h→<1h) | Ops credibility |
| 4 | Two-year rebuild | Failure forensics |
| 5 | 4070 lab, 15 containers | 4070-lab-building |
| 6 | 17-bot fleet + GRAID | one-human-plus-agent-fleet |
| 7 | Cash war in public | cash-war transparency |

---

## Note to Jeremy

Edit these. Wrong facts, wrong emphasis, wrong lesson — tell Leo and it gets fixed. This draft was built only from the biography facts on file; anything I couldn't source (dates, client names I shouldn't name publicly, exact numbers) is either omitted or flagged. The angles are starting points, not commitments.
