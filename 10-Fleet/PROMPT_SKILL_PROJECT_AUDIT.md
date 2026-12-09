
# Roxo framework audit — Prompt vs Skill vs Project (2026-09-05)

Framework: Prompt = one-time task · Skill = repeatable process · Project = persistent context.
House mapping: Prompt = chat dispatch · Skill = skills library (leo skills/) · Project = HermesVault lanes + Desktop Projects + workdirs.

## What's in the WRONG bucket (gaps to close):
1. **Bloomer demo outreach logic lives in chat prompts** → should be a SKILL (repeatable per-town playbook: scout → build demos → gallery → doorstep pitch). Currently we'd re-explain it next town.
2. **Keyword autoresearch pipeline** lives in one cron prompt (Cynthia job) → should be a SKILL so it reruns per site without re-writing the brief.
3. **Bot-improver failure-triage** described in docs → must be INSIDE the bot-improver skill file, not just the cron prompt.
4. **Application quality gate** (Eve building now) → once built, promote to skill so every bot applies the same gate.
5. **Trinity/Obsidian processing** is a repeatable routine → GROK.md exists (good, that's Project-layer rules) but the ingest-command pattern should be one line reusable.
6. **Desktop Projects not used** — Hermes has project anchoring (workdir + AGENTS.md); our workdirs are ad-hoc. Candidates: HermesVault (main), sites/ (build work), machine-room (YouTube).

## Already correct:
- Prompt layer: one-off dispatches (btcc links, grok xyz) ✓
- Skill layer: 60+ skills incl. demand-engine, faceless-video-engine ✓
- Project layer: HermesVault INDEX + lane docs ✓
