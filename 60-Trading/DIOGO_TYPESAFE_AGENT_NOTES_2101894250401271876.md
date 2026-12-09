# CompleteSkeptic — TypeSafe notes for a coding agent

Source: https://x.com/CompleteSkeptic/status/2101894250401271876
Doc: https://docs.google.com/document/d/1G61uUB0FifUnmmrPzFQojZ3KpczYKmXGpgEXDJ2l_Zg
Date ingested: 2026-09-22. Applied to the Kalshi desk, not as a new coding harness.

## What the notes say
A coding agent is a loop with a few tools. The expensive mistakes come from treating context as one growing blob: routing to a smaller model and back, dumping every tool schema, compacting instead of picking what this question needs, and merging a subagent's state into the decision.

TypeSafe wants the opposite. State is explicit. One call asks the questions that share that state. Code decides what is allowed to run. Extra work stays read-only and off the write path. Batteries are short descriptions, not a second brain.

## What was applied
`app/jev_layer.py`
- Raw tweets are no longer in the Jev snapshot. The side question shares that snapshot, so post text was sitting next to YES/NO.
- Listing catalogs that no question reads are out of the snapshot too. Desk leans stay.
- `should_escalate` only becomes a route when Layer-2 is actually enabled. It is off. A fast YES or NO is no longer thrown away because a slower model was requested and none is configured.

`app/judge.py`
- A stale Jev miss is still a skip. Other desks still do not take the shot.

## What was not applied
The appendix tools (context compressors, ast-grep, repo-search subagents) are for a coding agent. They are not on the order path. No new fill gate. The 76¢ cap is unchanged. Jev still decides the side.
