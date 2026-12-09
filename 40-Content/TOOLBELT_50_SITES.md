# Toolbelt — 50-website toolbox (AlexRiad84837 listicle, triaged)

Source: x.com/AlexRiad84837/status/2096168338376552563 (Sep 5, 2026). Standard engagement-bait listicle shape — but the links themselves are mostly legit, well-known utilities. Triage below by which fleet lane actually uses them.

## thetubebot / faceless-video pipeline (direct workflow value)
- **squoosh.app** — image compression (thumbnails, slide PNGs before video render)
- **remove.bg / cleanup.pictures / unscreen.com** — background/object removal, video background removal (unscreen is the one directly useful for faceless video)
- **photopea.com** — free Photoshop in-browser (thumbnail + slide graphics without a license)
- **shots.so / smartmockups.com** — product/UI mockups (for any app-shape B-roll)
- **carbon.now.sh / ray.so** — code screenshots (for AI/dev topic videos)
- **summarize.tech** — YouTube video summaries (research competitors' videos fast)
- **tunefind.com** — track down songs used in shows (audio reference)
- **musicforprogramming.net / mynoise.net / coffitivity.com** — background audio beds

## research / sources (when we need credible material for scripts or reports)
- **archive.org / gutenberg.org / openlibrary.org** — primary sources, public-domain books
- **unpaywall.org / doaj.org / openstax.org / openculture.com** — free papers, journals, textbooks, courses
- **elicit.org / consensus.app / connectedpapers.com / semanticscholar.org / scispace.com** — academic search + paper understanding
- **wolframalpha.com** — math/facts for script accuracy
- **justwatch.com** — where content streams (reference checks)
- **alternativeto.net** — when a tool in the pipeline needs a replacement

## ops / security
- **haveibeenpwned.com / virustotal.com** — breach checks + file/URL scanning (run any sketchy download through VirusTotal before executing)
- **downdetector.com** — is an API down or is it us
- **fast.com** — bandwidth check before big uploads
- **archive.ph** — save a webpage as it was (evidence capture for sources; pairs with no-Done-without-evidence rule)
- **privnote.com / temp-mail.org / 10minutemail.com / file.io** — ephemeral comms/files (use sparingly, never for anything that needs an audit trail)

## dev
- **regex101.com / explainshell.com / jsonformatter.org / codebeautify.org** — standard debug utilities
- **phind.com** — dev-focused AI search
- **tineye.com** — reverse image search (verify a claimed image's origin before using it as a source)
- **raindrop.io** — bookmark manager (candidate for fleet shared-links; only with Jeremy's ok)

## NOT adopted
- builderz/solana anything is not in this list (that was a different post) — nothing crypto-wallet related here. No signups required for anything above except raindrop.io.

## Fleet notes
- thetubebot: squoosh + photopea + unscreen + carbon are the four that plug directly into the current faceless-video render pipeline.
- Source-verification doctrine: archive.ph + tineye + virustotal = the evidence trio. Any claim sourced from a webpage → archive.ph snapshot before citing.
- Nothing here needs credentials or spend; list is safe to hand to any worker.
