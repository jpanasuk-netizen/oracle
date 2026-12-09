# PLAN_GATES — Review Gates & Evidence Doctrine (Fleet Charter Extension)

Sources: agentiker-plan-follow (IVRZ-da, MIT) plan-gate pattern + PolyBrain (mosesman831, MIT) evidence doctrine. Adapted 2026-09-09 for our charter/approval-line system. Not installing the PolyBrain skill itself — see "PolyBrain coverage check" below.

## 1. Plan gates (from agentiker-plan-follow)

When running a structured multi-step plan, tasks are not just a todo list — they are enforceable gates:

- **Dependencies**: each task may declare `depends_on`. A task cannot start until its dependencies are complete.
- **Parallel groups**: tasks inside a group run in parallel; groups run sequentially. Only one group is active at a time.
- **Review gates**: a task can require a review before it closes. Review profiles (adapted to our lanes):
  - `unit-test` — tests + coverage + edge cases
  - `api-route` — validation + error handling + security
  - `ui-component` — a11y + responsive + state handling
  - `security` — secrets + injection + XSS + auth
  - `full` — all of the above
- **Reviewer independence**: the reviewer must not be the same agent/session that did the work. Use an independent subagent or a fleet bot for the review pass.
- **Auto-verify**: on task completion, run the plan's verify command automatically; completion fails if verification fails.
- **Auto-commit/drift**: commit on verified completion; on every verify, diff against the task's declared file scope — work that leaked outside scope is flagged as drift before commit.
- **One-task visibility**: the active worker sees only the current task (plus its dependencies), not the whole plan.
- **Archive, don't delete**: completed plans are archived (soft delete) for history, not destroyed.
- **Template required**: plans are created from a template (bugfix, feature, deploy, research, refactor, analysis...), never free-form — structure is the point.

Charter mapping: any gate marked `security`/`full`, or a task that spends/publishes, routes through the normal Jeremy approval line. Review gates never override the charter.

## 2. Evidence doctrine (from PolyBrain)

- **Citation enforcement**: conclusions without citations get discarded, not silently included. A claim must carry its source URL/quote or it does not enter the deliverable.
- **Claim-by-claim verification**: before final output, each claim is checked against its cited source; verdicts are PASS/FAIL, and FAIL claims are dropped.
- **Artifact logging**: every run leaves a timestamped artifact trail so any conclusion can be traced back to its inputs.

House hard rule ("no source → no number/claim") already matches the first bullet — PLAN_GATES makes it operational: cite-or-drop is a gate, not a style preference.

## 3. PolyBrain coverage check

What our GRAID/COACH stack already covers:
- Multi-agent decomposition + parallel execution (delegate/subagents, fleet lanes) ✅
- Verifier role / claim verification ✅ (council + grounded-citations skill)
- Artifact trails ✅ (workspace files + session logs)

What was genuinely missing → adopted as an extension below:
- **Multi-model role routing**: our subagents inherit one model config; PolyBrain's core idea is that different roles (researcher / synthesizer / verifier) may run different models. We already have partial support (grok-swarm offload, FreeModelsBot, gemini second opinion) but no standing rule.

### Extension — ROLE_MODEL_ROUTING

For high-stakes research/verification work, assign roles to different models deliberately:
- **Researcher**: cheap/free tier or Grok offload (volume, breadth).
- **Synthesizer**: the primary strong model in the chat.
- **Verifier**: a DIFFERENT model from the synthesizer (e.g. gemini second opinion, Grok TUI) — same-model verification inherits same-model blind spots.
- **Fallback**: if a role's model is down, degrade to the fallback tier and note the degradation in the artifact, don't silently substitute.

Apply this by default whenever a deliverable is (a) external-facing or (b) feeding a spend/publish decision.
