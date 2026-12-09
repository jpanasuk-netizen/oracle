# InboxRules — Reply / Delegate / Ignore

*The `/client-reply` rules file. botbus (or Leo) watches inboxes/DMs on a schedule (9am + 3pm equivalent), classifies inbound against these rules, drafts actions into a review queue. NEVER auto-send — charter approval is the send gate.*

## Reply within 24h (Leo drafts, Jeremy approves)
- **Client inquiries** — anyone referencing a live project, proposal, or invoice. Draft same sweep, send within 24h.
- **Collaboration requests with specifics** — named person, concrete ask (guest post, joint build, podcast). Generic "collab?" without specifics = ignore.
- **Referrals / warm intros** — reply same day, thank the referrer, propose a 15-min call slot.
- **Existing-client issues** — bug report, scope question, billing. Priority over everything else; same-sweep draft.
- **Payment / invoice threads** — always reply, never let silence sit on money.

## Delegate (no reply from Jeremy needed)
- **Intel / research inbound** (X links, transcripts, articles, "look at this") → Leo: intel-ingest pipeline (fetch → scam-check → mechanism → brief → HermesVault). Jeremy sees the brief, not the raw link.
- **Routine ops** (upload confirmations, cron logs, monitoring alerts, draft status pings) → fleet logs to HermesVault/JOURNAL.md; surface only on failure.
- **Bot/swarm messages** between own agents (botbus, swarm folders) → process automatically, never occupy Jeremy's queue.
- **Community/general replies on posts** → batch, like, brief reply from drafts; no engagement farming.

## Ignore (no action, log and move on)
- **Funnels & course pitches** — "free training," webinar invites, "let me show you my system."
- **Spam & cold blast** — templated agency outreach, "I noticed your website," bulk DMs.
- **Generic pitches** — no name, no specifics, "partnership opportunities," VC spam, crypto airdrop DMs.
- **Engagement bait / rage threads** — don't feed; screenshot only if it's usable anti-guru material.

## Escalate immediately (break the queue)
- Legal threats, account strikes/bans, platform takedowns, DMCA.
- Anything mentioning a signed client's name in a dispute.
- Money over $1,000 in motion in either direction.

## Folder Human-CheckPoint (deliverables)
Agent deliverables (research briefs, creative, campaign drafts) land in `00-Inbox/to-review/`.
Jeremy moves each to `00-Inbox/approved/` or `00-Inbox/rejected/` with a note.
Rejected notes feed LESSON_LOOP (rejection = permanent rule). Nothing pitches/publishes/spends without passing this gate.

## Output format
Every classified item lands in the review queue as: `date | channel | sender | class (reply/delegate/ignore/escalate) | proposed action | evidence link`. Ignore-class items get logged, not shown.
