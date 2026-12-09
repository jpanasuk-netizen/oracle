# OMH Brief Practice

Distilled from the omh-routing SKILL.md routing contract, the skill-common-rail delegation transparency section, and WORKFLOWS.md completion-checklist patterns. Note: no dedicated ROUTING.md or brief-template file was retrievable from the repo at the paths tried (repo root, docs dir, omh-routing references); the brief shape below is reconstructed from those three sources, so template-specific details are UNVERIFIED.

## Every brief names four things

Selected workflow, confidence reason, evidence boundary, and user-facing next action. Status cards and goal cards must name the next action instead of merely summarizing work. Keep users command-agnostic by naming the next UX step rather than shell commands.

## Show what was asked, not just that something was

When delegating, surface a bounded preview of the composed delegate prompt so the user sees the actual ask. Name each delegated or parallel lane's model and, where exposed, its reasoning effort; report observed token and elapsed figures and omit unobserved ones rather than inventing them. When asked for a figure directly that was not observed, say so plainly.

## Capture a resumable handle at dispatch

Record a session or thread identifier at dispatch time and report it in the status message, so no delegate run is left with no way to resume or steer it when it stalls or times out.

## Grant permissions before dispatch, prove with a probe

Give the executor session every permission the task will need — file write and edit, command and test execution, working directory — on the dispatch itself, not through settings-file guesses. Prove the grant with a bounded scratch-edit probe before the real dispatch; a permission denial in a non-interactive run repeats identically on retry, so never redispatch until a changed grant is proven. Surface an ungrantable permission as a blocker before dispatch, not after minutes of silence.

## One question when signals conflict

If routing or brief signals conflict, ask exactly one concise question or show the compact picker. State the workflow target, constraints, validation evidence, and stop condition up front. If a required runtime capability is missing, say so and use the documented fallback openly — never degrade silently.

## Planning evidence is not permission

An accepted plan, clarified brief, or routing recommendation never authorizes starting execution. Recommend the follow-on engine with a one-line reason and start only after explicit user go-ahead in the conversation. Any claim that this briefing discipline yields 4-5x faster handoffs is UNVERIFIED.
