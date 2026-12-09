# Content vertical (starter vertical — start from work you know)

BizDev owns idea extraction + campaign angles; this vertical turns approved angles into drafts.
Reads `shared/` (offer, voice, audience, results) + the active campaign folder. Nothing else is assumed.

## Layout
```
verticals/content/
  README.md                ← this file (how this vertical works)
  voice-guide.md           ← channel-level voice notes (extends shared/voice.md)
  campaigns/<name>/        ← one folder per campaign: brief.md, research.md, angles.md, results.md, learnings.md
  campaigns/_template/     ← empty brief/research scaffold for new campaigns
  drafts/                  ← drafts awaiting Jeremy review (never auto-sent)
  outputs/                 ← approved, publish-ready assets only
```

## How work flows here
1. WF-01 drops `brief.md` + `research.md` into `campaigns/<name>/`.
2. WF-02 produces drafts into `drafts/` → Jeremy reviews → approved assets move to `outputs/`.
3. After publishing, performance + Jeremy's review go to `campaigns/<name>/results.md` → reusable findings graduate via `workflows/results-loop.md`.

## Save rules
- Research saved ONCE in the campaign folder; verticals reference it, never duplicate it.
- Every research file: sources + dates, evidence separated from assumptions.
- Drafts carry header: campaign, brief version, date, status (`draft` | `approved` | `published`).
- Permissioned-only content: client/own/CC-licensed. No third-party scraping into drafts.
