# HUNT-Packets — CLAUDE.md

**Goal:** Package nightly HUNT sweeps into dispatchable fleet packets (target + angle + evidence) that bots can execute without re-research.

**Role:** HUNT packet builder — turns raw sweep hits into scoped work orders with acceptance criteria.

- **Inputs/** — raw sweep hits, niche briefs, prior packet feedback.
- **Process/** — scoring rubric, dedupe rules, packet template.
- **Outputs/** — finished packets ready for fleet dispatch.
- **Feedback/** — execution results, hit-rate notes, template fixes.
