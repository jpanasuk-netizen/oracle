# Results-back loop (results → knowledge → next brief)
Spec: every launched campaign closes the loop. No campaign is "done" at publish.

## After launch
1. Collect per-channel performance into `campaigns/<name>/results.md`: what ran, numbers + data source, missing-tracking flags (flag gaps — never confidently attribute through them).
2. Jeremy adds the numbers-don't-show note (late follow-up? offer changed mid-flight? wrong-buyer magnet?). This note is mandatory — it is the highest-value input to the next brief.
3. Campaign review: which angles converted to qualified outcomes, what to test next. Needs spend + outcome + angle-per-asset records to answer; if records are missing, the finding is "instrument this next time."

## Graduate (reusable → shared/vertical knowledge; campaign-specific stays)
- Finding reusable beyond this campaign → append to `shared/results.md` (or voice/audience/offer) with date + pointer to campaign data. Examples: new objection → `audience.md` inbox; voice miss → `voice.md` or `voice-guide.md` red line; winning angle pattern → `results.md`.
- Then usable by the next WF-01 automatically (it reads `shared/`).

## Recurring jobs (only after manual runs are clean)
- A schedule never fixes an unfinished workflow: test manually first; define access, output, checks, failure behavior (a reporting job must flag stale data, never confidently report last week's numbers).
- Permission tiers: preparing a report / creating a draft / changing spend = different gates. Anything that sends, spends, or publishes stays Jeremy-yes, scheduled or not.

## Evidence rule
Keep the chain: brief version → drafts → what published → results → graduated finding. That chain is the concrete artifact Jeremy can show a teammate — and what the next campaign improves on.
