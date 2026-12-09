# BIZDEV-MKTG-ENGINE — Marketing Engineer lane (BizDevIdeaBot)

Source: shannholmberg "How to Become a Marketing Engineer" (full text read 2026-09-10).
Mapping: ADE = Hermes/bus · workspace = HermesVault · shared knowledge = `shared/` + memory ·
Typefully/X-API = X drafts, gated sends only · human review = gates · results loop = `Feedback/` folders.

## Hard rules (binding, override everything below)
- **$0.** No paid subs (Typefully, X API, data vendors) without Jeremy yes.
- **No sends/schedules/posts without Jeremy yes.** Drafts only. Researching posts = read; creating a draft ≠ publishing — separate gates.
- **Evidence required.** No number/claim without a source. Label every fact: `[VERIFIED-house]`, `[AUTHOR-CLAIM-UNVERIFIED]`, `[ASSUMPTION]`.
- **Income quarantine.** Never put earnings math (author's or ours) into copy, landers, outreach, or listings. Pricing may be *tested* as hypothesis, never *promised*.
- **Additive only.** Build under this folder. Don't touch other lanes' files.
- **Secrets.** API keys in `.env` (git-excluded), never in prompts, briefs, or knowledge files.

## Layout
```
BIZDEV-MKTG-ENGINE/
  README.md                  ← this file (workspace index: where things live, sources, save rules)
  shared/                    ← company knowledge every vertical reads (offer, voice, audience, results)
  verticals/content/         ← the ONE starter vertical (start-from-work-you-know: BizDev owns idea extraction + campaign angles)
  workflows/                 ← WF-01 research→brief, WF-02 brief→drafts, results-loop spec, ticket template
```

## Where to find things (agents read this first)
| Need | Read |
|---|---|
| What we sell / entry prices | `shared/offer.md` |
| How we sound | `shared/voice.md` (+ `verticals/content/voice-guide.md` for channel notes) |
| Who we target | `shared/audience.md` |
| What worked / what didn't (with numbers) | `shared/results.md` |
| Current campaign brief + research | `verticals/content/campaigns/<name>/` |
| Drafts awaiting Jeremy review | `verticals/content/drafts/` |
| Approved, publish-ready assets | `verticals/content/outputs/` |
| Which workflow to run | `workflows/WF-01-research-to-brief.md`, `workflows/WF-02-brief-to-drafts.md` |
| How results flow back | `workflows/results-loop.md` |

## Tool/data connects (all gated, $0)
- **X (read):** research posts + available performance data. Draft-only workflow; no auto-post.
- **X drafts (write):** drafts where Jeremy reviews/edits. Sending/scheduling = separate Jeremy-yes gate.
- **Skills as connects:** `/last30days`-style conversation research (X/Reddit/YouTube/web) where available; search-data API only if $0.
- **Test small first:** retrieve a few posts OR create one draft → verify → then wire into campaign.

## BizDev ownership
BizDevIdeaBot owns idea extraction + campaign angles. It feeds WF-01 research and proposes angles at the brief stage. Production (drafts, assets) runs in the content vertical. Jeremy gates: brief direction, drafts before publish, any spend/send.
