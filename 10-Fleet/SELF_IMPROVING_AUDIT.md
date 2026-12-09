# Self-Improving Agents course (precisox, ex-Google engineer) — house audit 2026-09-05

Source: x.com/precisox/status/2076152320585343132 (1h Spanish course, video saved Temp). Chapters:
00:00 origin of self-building agent · 03:01 soul.md controls everything · 30:16 smart RAG (20 relevant, not 2000) ·
31:48 loop that knows when to stop · 35:14 detect error → fix prompt in the moment · 50:22 automatic memory compression.

## House audit
| Chapter | House equivalent | Verdict |
|---|---|---|
| soul.md control file | 17 profiles with SOUL.md | ✅ have — audit boundaries/approval gates wording |
| smart RAG | FTS5 session_search + compaction | ✅ have |
| self-stopping loop | bot-improver one-fix-per-run + cron MAX | ✅ have |
| error → fix prompt in the moment | FAILED JOBS ERROR SILENTLY | ⛔ GAP → fixed below |
| auto memory compression | Hermes compaction | ✅ but leo memory 98% full → prune |

## THE FIX (gap 1) — failure triage added to bot-improver
New step in the daily bot-improver loop:
1. Scan cron last_status=error jobs (all profiles).
2. For each: read the job prompt + last fire context, classify failure: (a) delivery collision (reschedule), (b) tool/permission block (fix prompt to avoid), (c) model hallucination/loop (tighten prompt), (d) infra (escalate).
3. Apply the PROMPT FIX directly: update the failing job's prompt with a corrective instruction (fail-soft, file-first output, one-step-at-a-time).
4. Log the fix. One repair per run, same as the one-improvement rule.

This makes the fleet self-healing on the exact failure mode we've seen all week (silent cron errors).
