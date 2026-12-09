---
title: Repo intake — OpenMontage and agency-agents
owner: Buffy
created: 2026-12-07
status: read, not adopted
tags: [intake, repos, video, agents]
supports: ["[[BRAIN]]", "[[FLEET]]", "[[ARTIFACTS]]"]
---

# Repo intake — OpenMontage and agency-agents

Two upstream repos were cloned into the vault. This note records what they are and what is actually usable, so nobody has to re-read 1,746 markdown files to find out. **Neither is house work and neither is adopted.** Both are read-only intake.

## OpenMontage

- **Origin:** `https://github.com/calesthio/OpenMontage` · HEAD `08e2151` (2026-09-05) · 449 commits · **AGPLv3**
- **What it is:** the first open-source, agentic video production system. You describe a video; the AI coding assistant in your IDE drives research → script → scene plan → assets → edit → compose → publish.
- **Size:** 2,479 files — 1,421 markdown, 521 python, 95 html, 56 tsx.
- **Shape:** 13 pipeline manifests (`talking-head`, `animated-explainer`, `clip-factory`, `podcast-repurpose`, `cinematic`, `animation`, `character-animation`, `hybrid`, `avatar-spokesperson`, `localization-dub`, `documentary-montage`, `screen-demo`, `framework-smoke`), 157 Layer-2 skills, 577 Layer-3 skills, 174 tool modules across 12 families (video 62, graphics 27, audio 22, analysis 15, enhancement 7, avatar 5, capture 4).
- **The idea worth stealing:** *agent-first orchestration.* There is no Python orchestrator, no Python reviewer, no Python handler. The agent reads a YAML manifest, reads a stage-director markdown skill, calls a small tool, self-reviews, checkpoints, and stops at a human gate. Python exists only for tools and persistence. That is the same split the house already runs (`BRAIN.md` + seat pages + thin scripts), stated one layer more formally.
- **Also worth stealing:** the selector-plus-provider pattern (`tts_selector` + one tool per provider), a cost tracker with estimate → reserve → reconcile and a `single_action_approval_usd` threshold, and canonical artifacts validated against JSON schemas at every stage.
- **License caution:** AGPLv3 is copyleft. Reading it and re-implementing an idea is fine. Copying its source into a house product or a paid offer means the whole work inherits AGPL obligations. Do not paste its code into `house-hub`, `Ignition`, `the-closer` or a client deliverable.

## agency-agents

- **Origin:** `https://github.com/msitarzewski/agency-agents` · HEAD `053ddbb` (2026-09-21) · 421 commits · **MIT**
- **What it is:** 325 agent personality files, each a role prompt with identity, mission, deliverables and success metrics, organised into 24 divisions. Ships `scripts/install.sh` / `convert.sh` plus a desktop app that installs into Claude Code, Cursor, Codex, Gemini, OpenCode, Hermes and others.
- **Divisions, largest first:** engineering 64 · specialized 59 · marketing 36 · game-development 21 · integrations 18 · strategy 16 · gis 13 · security 12 · design 10 · sales 9 · testing 9 · paid-media 7 · project-management 7 · academic 6 · spatial-computing 6 · support 6 · finance 5 · product 5 · healthcare 3 · research 1.
- **Most house-relevant files:** `specialized/zk-steward.md` (Zettelkasten discipline), `specialized/agents-orchestrator.md`, `specialized/agentic-identity-trust.md`, `engineering/engineering-multi-agent-systems-architect.md`, `engineering/engineering-minimal-change-engine.md`, `marketing/marketing-aeo-foundations.md` and `marketing/marketing-agentic-search-optimizer.md` (both map onto the `llms.txt` / AEO work), `engineering/engineering-ats-validator-architect.md` (maps onto the packet work).
- **License:** MIT — usable and adaptable with attribution. Still not house canon: adopting anything is a Jeremy/Leo call.

## What this means for us

1. **Do not vendor either into the vault's memory.** Neither is tracked by vault git (0 files in the index). They are clones; deleting them loses nothing but the download.
2. **The transferable lesson is the architecture, not the code.** Instruction-driven stages, one skill per step, evidence artifacts per stage, a hard human gate before spend — the house already runs this. OpenMontage is a worked example at a scale we have not hit.
3. **The Machine Room lane has a real gap this fills:** a render pipeline with an explicit cost gate per paid tool. MiMo/Muse render today without a per-action dollar stop.
4. **agency-agents is a library, not a roster.** Pulling 325 personas in would violate "one job per turn" and FLEET's seat discipline. Read specific files, never install the roster.

## Evidence

- `OpenMontage/README.md`, `PROJECT_CONTEXT.md`, `AGENT_GUIDE.md`, `docs/ARCHITECTURE.md`, `skills/INDEX.md`, `config.yaml`, `pipeline_defs/*.yaml`
- `agency-agents/README.md`, `divisions.json`, per-division agent files
- Counts generated 2026-12-07 by scanning every file in both trees (`.git` excluded)
