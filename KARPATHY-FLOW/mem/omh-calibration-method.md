# OMH Calibration Method

Distilled from the WORKFLOWS.md measurable-loop quality bar and the skill-common-rail execution rules. Prose summary, not a dump.

## Declare the evaluation contract first

When a goal is measurable, state the scoring command, metric name, improvement direction, and the rule that the loop may not modify its own scoring harness — before the first attempt. When no such contract exists, say the goal is unmeasured instead of scoring by judgement.

## Run attempt, commit, measure, keep or reset

Each cycle is one attempt followed by a commit and a measurement, then a keep-or-discard decision bound to the declared metric. A reset (discard) is the normal outcome; rewinding to an older commit is reserved for a run of discards tracing to one bad ancestor. On an equal metric keep the simpler change; always keep an improvement achieved by deletion; never let a small gain buy added complexity.

## Keep a human-scannable ledger

Beside any machine artifacts, maintain one tab-separated line per cycle: commit, metric, cost, keep/discard/crash, and a one-line description. The loop itself appends to it so progress stays inspectable without re-reading full logs.

## Keep logs out of context

Send long-running cycle output to a log file and pull only the declared metric and error lines into working context. Read the whole log only when the cycle crashed.

## Spend verification by cost tier

Use cheap inner-loop checks frequently and expensive outer-loop checks sparingly. Add verifier lanes only when risk or evidence warrants them. Verify with the smallest relevant test or inspection before claiming completion, and keep progress evidence-backed throughout.

## Watch the three failure warnings

Before a loop starts looking self-steering, surface verification gap, comprehension debt, and cognitive surrender as explicit warnings. Missing or failed verification routes back to plan or research, or waits for evidence — never forward on judgement alone.

## Completion needs linked evidence

A judge verdict of done, a turn-ceiling pause, or a gate-retry pause is narration, not completion. Completion requires the linked goal ledger gate plus observed evidence. Queued ticks alone are not observed work. Any claim of 4-5x fewer wasted cycles from this discipline is UNVERIFIED.
