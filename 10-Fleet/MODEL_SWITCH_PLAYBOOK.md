
# Annatar 6-layer loop — model-switch playbook (Kimi K3 / GLM 5.3, 2026-09-06)

Source: x.com/AnnatarXBT/status/2096490078537138268 (leaked AI-eng internal doc summary)
Context: saved for when the house switches back to Kimi K3 or GLM 5.3 (our NIM defaults). The loop is model-agnostic — the layers are what compound, not the model.

## The 6 layers (Generate → Evaluate → Remember → Schedule → Optimize → Recurse)
1. **Generate** — writes its own brief, then builds against it
2. **Evaluate** — second layer grades the work and hands it back (separate verifier, fresh context)
3. **Remember** — keeps what worked; the same mistake costs you once
4. **Schedule** — picks the next job; the queue runs itself
5. **Optimize** — rewrites its own instructions from what shipped
6. **Recurse** — pull one layer out and the whole degrades (six = floor)

Human moves operator → architect.

## House mapping (already ~built — this is the validation frame)
- Generate = every swarm worker + cron job with a task contract (harness gap-closure)
- Evaluate = qa worker (deterministic-first, fresh context — never self-grading)
- Remember = MemCore + bot-improver dreaming + Obsidian wiki
- Schedule = the cron fleet + mission-control :3007
- Optimize = bot-improver one-fix-per-run + failure→infrastructure rule
- Recurse = the loop itself — verify by pulling a layer and watching degradation

## Model-switch checklist (Kimi K3 / GLM 5.3 day)
The layers survive the swap; only Generate changes. Before switching:
1. Re-run bot-improver with the new model on ONE known task; compare contract-pass rate
2. Check verifier still catches the new model's failure modes (jaggedness differs per model — route by measured p, not brand)
3. Keep glm-5.3-flash for auxiliary (compression/titles) per BizDev routing memory; heavy = the switched model
4. Anything that fails verification twice on the new model → route back or rewrite the prompt for its jaggedness profile
