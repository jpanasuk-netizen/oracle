
# nykdotdev stack — house gap audit (2026-09-05)

| Repo | What it is | House gap? | Action |
|---|---|---|---|
| **mission-control** (6.2k) | Self-hosted control plane for agent ops: dispatch tasks, inspect runs, review failures, track SPEND, SQLite-backed local dashboard | ⛔ BIG GAP — we manage 52 cron jobs blind; no dispatch/run-failure/spend UI. We debug via `cronjob list` | **INSTALL** — local dashboard, works with Hermes-class runtimes |
| awesome-hermes-agent (5.6k) | Curated Hermes ecosystem resource list | Resource, not software | READ for gaps later (listicle — skip-class) |
| **council-of-high-intelligence** (4.2k) | Structured multi-perspective deliberation for big decisions | PARTIAL — we do ad-hoc multi-agent votes (BizDev rankings). Formalizing = better big calls (localbiz2pitch go/no-go, pipe pivots) | **INSTALL** — use for the big decisions only |
| marketing-dashboard (452) | Local-first marketing ops control center (CRM, outreach, content, analytics) | PARTIAL — Friday metrics roll-up is text; this is a UI. Useful at Q Streaming client volume, overkill now | PARK (idea) |
| **lacp** (302) | Policy/evidence/recovery controls wrapping CLI agents: approval gates, execution records, rollback | PARTIAL — our charter is policy; but no execution RECORDS/rollback for Grok swarm edits. We already enabled L7 checkpoints in Hermes | INSTALL if Grok edits production files; low priority now |
| **xint** (250) | Search/monitor/analyze X data from terminal | ⛔ GAP — we triage Jeremy's pasted links one at a time; no standing X monitoring for our lanes/keywords | **INSTALL** — feeds scout + watcher lanes |
| awesome-agent-cortex (213) | Curated agent-stack map | Resource list | skip-class |
| llmquota (50) | TUI tracking LLM quota across Claude/Codex/Cursor/Hermes | PARTIAL — X credits tracked manually; we have no LLM quota tracker | INSTALL (small, useful) |
| openclaw-to-hermes (37) | Migration tool | N/A — already on Hermes | skip |

## BUILD ORDER
1. mission-control (agent ops visibility — fixes the blind-fleet problem)
2. xint (X monitoring → scout/watcher lanes)
3. council-of-high-intelligence (decision layer)
4. llmquota (quota tracking)
Park: marketing-dashboard (client-volume trigger), lacp (Grok-edit trigger). Skip: listicles, migration.
