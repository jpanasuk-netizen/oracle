# MAXX PLAYBOOK — New Parts Adapted to Our Stack

Source: MAXX X article 2095229312278413312 (extract: `MAXX_2097335257259188320.md`).
Only genuinely-new patterns vs DRE_OUTREACH_SYSTEM / REALMARVEL_AI_YT_WORKFLOW / VIDEO_SERVICES_OFFER / ugc-ad-framework are here. Status: DRAFT — Jeremy gates activation.

## 1. Freshly-Funded Lead Filter (NEW targeting layer)

Our DRE system targets verticals; this targets *funding events* — budget already allocated, growth pressure from investors.

Filter: raised **$2M–$30M in the last 30 days** · B2B/SaaS/consumer/DTC · **US/UK/Canada** · **5–100 employees** (email reaches a decision-maker, but they can pay).
Secondary tier: DTC brands doing ~$200k/mo on Meta (funded or not) — they already know what an ad is worth.

Sources: Crunchbase news, Dealroom, TechCrunch, X funding announcements.
Sourcing-agent hard rules (adopt into our lead-gen bot's instructions):
- 2–3 contacts per company: head of marketing, head of growth, founder/CEO.
- Email patterns: `first@`, `first.last@` — verify against any publicly listed email; Apollo/Hunter API preferred over pattern-guessing.
- Missing data = `null`, never guessed ("a wrong personalized fact burns the lead forever").
- Dedupe against existing CSV before writing.

## 2. Folder Human-CheckPoint (adopt for lead flow)

```
ad-agency/
  leads.csv
  to-review/    # agent drops research briefs, one .md per company
  approved/     # I move it here = greenlit for ad + pitch
  rejected/     # I move it here with a one-line note why
  scripts/      # only for approved companies
```

CLAUDE.md rules:
- write every research brief to /to-review as {company}.md
- never touch /approved or /rejected, those folders are mine
- only write ad scripts and emails for companies in /approved
- when I reject a brief, read my note and propose an update to your own rules so the same mistake never happens again

Daily human job: read /to-review, verify facts aren't hallucinated, drag to approved/rejected. Nothing pitches without passing the gate.

## 3. Rejection Note → Permanent Rule (self-improving filter)

Every rejection becomes a sourcing filter, e.g. "rejected: they sell to enterprises, way too big" → agent adds an enterprise-exclusion rule. This is the strongest idea in the article and costs nothing.

## 4. Ad-As-Outbound (NEW channel — GATED: needs Jeremy's budget yes)

Make an AI ad selling our own video service, put **$10–20/day** behind it targeting founders/marketers. The ad IS the portfolio — proof of capability without a pitch. Landing page (Claude Code) + short VSL + Calendly. Later: run client testimonials as the ads. **Do not launch without Jeremy's sign-off on spend.**

## Bonus: his 3-email sequence rules (compatible with CONNECT BCC flow)

- Subject: lowercase, 2–5 words, no emoji, never "free"/"offer".
- First sentence must be impossible to send to any other company ("saw you just raised" fails; "your homepage says 5-minute onboarding but your ads only talk about integrations" passes).
- Mention we already made them an ad — link it, one link only.
- Every email ends with ONE question answerable in one word.
- No attachments, no images. Review first batch before it sends.

## His research prompt (subset of ours; the "THE GAP" item is worth keeping)

Run per company with extended thinking: homepage (quote headline verbatim), 3 competitors + one differentiator each, customer-review verbatim phrases (G2/Trustpilot/Reddit), **THE GAP: what the brand isn't saying that competitors suggest it should** — then one-sentence ad angle. Missing data = "no data", never an assumption.
