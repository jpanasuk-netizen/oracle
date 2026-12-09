# Review rules (the critic gate)

A reviewer (another bot, another session, or a fresh context) checks the diff
BEFORE it touches live notes. Run against `git diff main...worktree`.

## Blocking checks (any fail = BLOCK)
1. **Edge frontmatter present** on every new/edited agent-authored note
   (author, created; supports/contradicts/supersedes where claims are made).
2. **No invented numbers** — every $ / metric / date must cite a source file,
   URL, or tool output path. No source → no claim (HOUSE-CONTEXT-RULES).
3. **No gate violations** — nothing in the diff sends/spends/posts/publishes.
   Anything that would goes to 00-Inbox/to-review/ instead.
4. **Append, don't rewrite** — existing notes are edited additively; wholesale
   rewrites of other bots' or Jeremy's notes need `supersedes:` + a reason.
5. **Contradiction honesty** — if the draft contradicts an existing note, the
   `contradicts:` edge must name it, not silently overwrite.

## Non-blocking (note in review, don't stop)
- Wikilinks could be denser ([[links]] to related notes).
- Note placement vs INDEX.md structure.
- Style/tone.

## Verdict format (append to the draft note's frontmatter)
```yaml
review:
  reviewer: <bot-name>
  date: <YYYY-MM-DD>
  verdict: PASS | BLOCK
  notes: "<one line>"
```
BLOCK → draft stays in the worktree with the verdict; sender fixes or escalates
to Jeremy via the bus. PASS → `vault-loop.sh commit` is allowed.
