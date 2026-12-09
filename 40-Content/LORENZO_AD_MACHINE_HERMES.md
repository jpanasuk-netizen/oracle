# Lorenzo (lorenzo_pravata) — "How to build an ad machine" — GLM-5.3 + Hermes adaptation

Source: https://x.com/lorenzo_pravata/status/2098123313117630644 (article 2097982651466444812, 2026-09-11)
Scam check: Clean educational. No product pitch, real citations (Meta Andromeda, Doshi & Hauser AI-creativity study), worked example uses public info with explicit disclaimer. Task: Jeremy wants this built with GLM-5.3 (current chat model) + Hermes instead of Codex+Astra.

## The core system (tool-agnostic)
A chain where brand context + research + concept selection + briefs + QA + Meta feedback all flow through one agent workspace — so lessons follow the work instead of dying between strategist/creator/buyer.

**6 stages:**
1. **Brand workspace** — one project per brand: product info, customer research, approved creative, account exports. AGENTS.md rules: source product claims, preserve customer quotes verbatim, flag missing evidence, check creative log before proposing a new batch. Each stage = separate skill with required input + defined output (fix one step without breaking the chain).
2. **Research extraction (before any ads)** — extract buying situations, desired outcomes, objections, product evidence; quotes verbatim with source. If material is thin, output must SAY so — plausible interpretation ≠ customer insight.
3. **Concept selection** — before writing: buyer situation, awareness level, belief to change, supported promise, proof, format, opening visual. Doshi/Hauser caution: AI assistance raises judged quality while homogenizing content → force distinct concepts. Batch size = production capacity.
4. **Production briefs** — name the action, framing, product detail, footage. 5 hook options = copy/visual tests within ONE concept (record them as such). Read-aloud pass; keep the actual corrections as "what natural means" examples. Filename discipline: ad-level results must trace back to hook+edit.
5. **QA that can stop a brief** — PASS/FLAG/FAIL against written criteria w/ exact line + reason + correction. Show reviewer accepted AND rejected examples. Invented testimonial = FAIL. Re-review finished creative (transcript, key frames, overlays) — clean script ≠ clean edit. Human watches the full asset.
6. **Results → next decision** — join export to creative log by ad ID, flag unmatched rows first. Compute metrics from raw totals (never average percentages across ads). Low delivery = weak evidence. Observational data ≠ causal proof — controlled tests for causal claims. Next brief references the decision that spawned it.

## HERMES/GLM-5.3 BUILD MAP (what Jeremy asked for)
- **Workspace** = Hermes project/vault folder per brand (HermesVault/40-Content/ads/<brand>/) — AGENTS.md equivalent = HOUSE-CONTEXT-RULES.md + per-project AGENTS.md (Hermes reads AGENTS.md natively ✓)
- **Skills chain** = Hermes skills: ads-research → ads-concepts → ads-brief → ads-qa → ads-analysis. Each skill defines required input/output (matches Hermes skill format exactly — this maps 1:1).
- **Model** = GLM-5.3 via the house's current provider (z-ai/glm-5.3-flash runs the fleet now). OpenAI's Astra caveats (repeats phrases, over-follows conflicting instructions) apply to ANY model → the QA stage matters more, not less, on GLM.
- **Creative log** = markdown ledger per brand; every draft references the decision + receipts (matches RECEIPTS RULE installed 2026-09-11 in content doctrine — same discipline).
- **Meta exports** = CSV in the brand folder; analysis skill joins by ad ID, flags unmatched, computes from totals.
- **Human gates**: concept selection + final creative watch = Jeremy (house rule: agent ranks attention, human owns truth).

## What's missing to run it
- A real Meta ads account + export history (none exists yet — house has no paid ads running; paid ads parked per PIPES.md until positioning proven)
- First client/brand to run the chain on (own products qualify: calculator network = product info is ready)
- Sound: this can be dry-run on our OWN offer before any client — Frame/Q Streaming creative or the calculators' "free tool vs $2k/mo agency" angle
