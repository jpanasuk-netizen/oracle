# Termy X

Jeremy Panasuk's local desktop X client, separate from [[Termy XL]]. This note covers Leo-Bot and house-bot work from late August through **2026-11-24** (America/Chicago). No secrets. Termy X, its shortcut, `%LOCALAPPDATA%\termyx-app`, and `%APPDATA%\termy` were not edited for this vault write.

## Goal

Ship a free, local desktop X client that Jeremy uses himself (build in public on @Jasper_Black), then package and validate it so other people can run it on their own X login. See also [[Termy X Ultimate Plan]].

## Current status (2026-11-24)

- Product build and AI reply work exist; the business layer (validation, payments, launch, SEO pages) does not.
- The **release package is still pending**: a final candidate bundle (GUI, safe CLI, VLC/prereqs, runtime, fonts/licenses, manifest, checksums, notes) excluding secrets, drafts, session, and config. No public upload or merge of that package without a destination approval.
- On 2026-11-22 Jeremy asked to map a SaaS roadmap and Dan Koe's 0→first-sale method onto Termy X. The combined plan is in [[Termy X Ultimate Plan]]. Features 1–3 were offered as a branch build; not started as of this write.
- Hosted Supabase project `termyx` was **paused 2026-11-18** (unpause within 90 days; Pro is a spend gate). Local DB remains primary.

## Decisions / product rules

Standing rules (workstream memory 2026-11-22):

- No paid official X API.
- VLC runtime bundled in releases.
- Regular image tweets included; **image Q-tweets excluded**.
- Quote retweet labeled Q-tweet.
- Optional Supabase sync with local DB primary (hosted project `termyx` as the default in-app auth when it is unpaused).
- Account-scoped action states persisted and reconciled on start.
- Every action (Like / Retweet / Q-tweet / Reply / Follow and undos) must actually reach X, with success shown.
- Every post needs Jeremy's approval of the exact text. No test posts without that yes.
- Jeremy is director and tester, not the coder of record.

## Timeline

### October 2026

- **2026-10-06.** Grok Build owned the Termy-X build on LightBringer: recover unpushed Cursor work, finish the X panel and the `x` CLI, then a Windows release build, screenshots, and a push to Origin. Leo coordinated only and kept other bots from duplicating the work. (Journal 2026-10-06.) The public repo was last pushed that day at 4:31 PM CT. (Journal 2026-10-07.)
- **2026-10-07.** Journal note: Termy-X described as an open-source, MIT-licensed Rust terminal app at the GitHub URL below, cited as having **1,908 passing tests**. Termy-X and the X Trends Desk were built by Grok Build, not Claude. (Journal 2026-10-07.)
- **Week of Oct 13–19** `[hub]` — Termy X Linux build merged at `33dcd5f`, plus launch posts (LinkedIn / HN / Dev.to / Facebook).
- **2026-10-11.** The repo had no GitHub releases. A Windows GitHub release with a download was started. Jeremy required that the release use **each user's own X login**, with none of his accounts, tokens, or cookies baked in, plus a "connect your own X" README section. Any "Windows release out now" post was to wait until the download link was confirmed working. (Journal 2026-10-11.)
- **2026-10-19–26.** Product preferences recorded: promo posts should always include the repo link; Ctrl+Shift+X opens Termy X (note in the README); Ctrl+C copies when the Twitter side is focused and kills the running command when the PowerShell/cmd side is focused; the CLI pane should not overlap the Twitter window. (Profile 2026-10-19 / 2026-10-26.)
- **2026-10-20.** A daily AI-trends run posted 7 tweets from @Jasper_Black via OpenCLI on LightBringer, about 4:07–4:26 PM CT, including a vibe-coding post that plugged the Termy X repo. (Journal 2026-10-20.)

### November 2026

- **Week of Nov 2–8** `[hub]` — Termy X Nov 4 rc.10 merge + Reply Guy panel.
- **2026-11-05.** Jeremy wants Termy/Termy-X not to show a quit nag or "something is open" confirmation before closing when only Grok/agent panes are busy. (Profile 2026-11-05.)
- **2026-11-05 / 2026-11-06.** CoderLegion / Reply Guy notes staged in Leo-Bot box folders `termy-coderlegion-2026-11-05` and `termy-coderlegion-2026-11-06`.
- **2026-11-08.** Hermes handoff delivered and verified at `D:\hermes\Termy-X-Handoff-2026-11-08` (README-FIRST + 8 files / refreshed ZIP, source PR and cloud links added). Complete Hermes instructions; latest 25e installed; **276 tests** vs a running **2ac** build. No extra approved posts; no paid official X. Transfer outside the allowed root was blocked, not bypassed.
- **2026-11-09.** CoderLegion Termy X piece live: https://coderlegion.com/34131 (~2:48 PM CT). (Fri rollup 2026-11-13.)
- **Quote-tweet path.** Original correct Q-tweet verified; a later GUI posting regression was fixed and installed as 25e (not live-verified in that pass). Remaining runtime verification was handed to the Hermes folder, with no further post authorization.
- **Live quote (approved, once).** Published the exact "100 is enough" text once. X independently verifies https://x.com/Jasper_Black/status/2119413665547821165 quotes https://x.com/Jasper_Black/status/2118971448614334959 as @Jasper_Black. No more posts or retries were authorized.
- Text-only release without image Q-tweets was approved at 12:18 CT (date in the recovery-ship task). Image quotes must clear unsupported UI, while ordinary post images are preserved. Live write verification still awaits exact approval.
- **2026-11-18.** Supabase project `termyx` paused (unpause within 90 days; Pro is a spend gate). (Fri rollup 2026-11-20 addendum.)
- **2026-11-22.** Jeremy sent https://x.com/hridoyreh/status/2124512397616648283 (10-step SaaS plan) "for termy x," then https://x.com/BuzzMalx/status/2124527718813651343 (Dan Koe 0→first sale) to integrate. Combined plan: [[Termy X Ultimate Plan]].

## Links

- Repo: https://github.com/jpanasuk-netizen/termy-x
- CoderLegion: https://coderlegion.com/34131
- Approved live quote: https://x.com/Jasper_Black/status/2119413665547821165
- Related: [[Termy XL]] (Trends Desk lives in the same repo via PR #2, but is a separate install)

## Open items

- Finish the release package.
- Decision: start free prep (competitor teardown, landing-page / waitlist copy, Show HN and X launch drafts) — drafts only until each piece is approved.
- Decision: "build 1–3" on a branch, Termy X left unchanged until tested. See [[Termy X Ultimate Plan]].
- Decision on unpausing or replacing hosted `termyx` (spend gate).
- No paid official X API. No test posts without approval of the exact text.
