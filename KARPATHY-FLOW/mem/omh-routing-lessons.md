# OMH Routing Lessons

Distilled from oh-my-hermes router docs (skill-common-rail, omh-routing SKILL.md, WORKFLOWS.md router entries). Prose summary, not a dump.

## Keep routing conservative

Route only from explicit invocation, strong catalog evidence, or a clearly workflow-shaped request. A bare product name ("omh") is a picker or clarification signal, never implementation intent. Partial command input (./, /, ./o) is a command preview, not a task.

## Low confidence returns a picker, not a forced route

When signals conflict or confidence is low, show the compact workflow picker or ask one clarifying question. Never force an ambiguous message into a workflow. Never let keyword matching make every message look like hidden implementation.

## Prepared is not observed

Every routing decision carries an evidence boundary: a routing recommendation, accepted plan, or clarified brief is planning evidence, not execution, review, CI, merge-readiness, or merge evidence. State the selected workflow, the confidence reason, the boundary, and the user-facing next action. Prepared routing cards, handoffs, and artifacts are never observed execution.

## Meta-routing consults the live catalog

A leading /omh command with an imperative remainder means: reason over the task, consult the live catalog per stage, and select or chain concrete workflows. Never route from a memorized skill list; the catalog changes after updates. The meta-router excludes itself from its own output. Without catalog access, say so and offer the picker instead of guessing.

## Respect the more specific skill

Do not route when the user already invoked a narrower skill with unambiguous signals, when the message is ordinary chat or a status acknowledgement, or when the wrapper wants evidence claims no observed artifact supports. Do not claim to override core Hermes routing.

## Follow-on work needs a fresh go-ahead (UNVERIFIED on speedup claims)

Finishing one workflow never authorizes starting the next. Recommend the follow-on engine with a one-line reason and wait for explicit user approval. Any claim that chaining saves 4-5x effort is UNVERIFIED.
