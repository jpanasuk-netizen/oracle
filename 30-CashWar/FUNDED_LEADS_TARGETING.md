# FUNDED_LEADS_TARGETING — Freshly-Funded Lead Module (Outreach Stack)

> Adapted from MAXX_AGENT_EDITS.md §1. Status: spec installed — **actual lead pulls are Jeremy-gated.**
> Targeting layer sits on top of DRE_OUTREACH_SYSTEM verticals; it targets *funding events*
> (budget already allocated, growth pressure from investors).

## 1. Filter Spec

| Criterion | Value |
|---|---|
| Funding event | Raised **$2M–$30M in the last 30 days** (Seed–Series B range) |
| Geography | US / UK / Canada |
| Headcount | **5–100 employees** (email reaches a decision-maker; they can pay) |
| Type | B2B / SaaS / consumer / DTC |
| Industry | Must match our LocalBiz/offer ICP (video-hungry verticals: e-com brands, apps, local franchises, service businesses with a digital front door) |
| Secondary tier | DTC brands doing ~$200k/mo on Meta — funded or not; they already know what an ad is worth |

## 2. Data Sources (checked by sourcing agent)

Free/cheap sources from `HermesTools/public-apis/README.md` + public announcements:
- **Funding Signals** (fundingsignals.net/docs) — companies that just raised, scored as sales leads, from public SEC filings (`apiKey`). Primary structured source.
- **DataCube AI news API** — daily funding rounds/trends (no key). Secondary/coverage check.
- **TechCrunch funding coverage** (web scrape/RSS), **Crunchbase news pages**, **Dealroom**, **X funding announcements** (intel-ingest pipeline can catch these).

## 3. Sourcing Hard Rules (adopted into lead-gen bot instructions)
- 2–3 contacts per company: head of marketing, head of growth, founder/CEO.
- Email patterns `first@`, `first.last@` — verify against any publicly listed email; Apollo/Hunter API preferred over pattern-guessing.
- Missing data = `null`, never guessed. A wrong personalized fact burns the lead forever.
- Dedupe against existing lead CSV before writing.

## 4. How the Pitch-Agent Sequence Uses It
1. Sourcing agent pulls candidates matching §1 → writes one research brief per company to `00-Inbox/to-review/` (folder checkpoint — see InboxRules.md).
2. Jeremy approves → moves to `approved/`. Only then is an ad script + demo render produced.
3. Pitch emails use MAXX 3-email rules: lowercase 2–5 word subject; first sentence impossible to send to any other company ("your homepage says X but your ads only talk about Y" — "saw you just raised" alone fails); link the already-made ad (one link); end with one one-word-answerable question.
4. Rejection notes flow to permanent rules per LESSON_LOOP.md (rejection = lesson with authority).

**Gate:** No lead pulls, email verification, or outreach sends happen without Jeremy's explicit go.
