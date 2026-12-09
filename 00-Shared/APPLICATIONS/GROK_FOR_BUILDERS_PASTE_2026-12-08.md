# Grok for Builders — paste copy (approved 2026-12-08)

Form: https://grok.com/builders — sign in with X (@Jasper_Black), then paste.

## Form fields, short answers

- Name: Jeremy Panasuk
- Email: <email>
- X: @Jasper_Black — https://x.com/Jasper_Black
- GitHub: https://github.com/jpanasuk-netizen
- Company: Q Streaming LLC — https://qstreamingllc.com/
- Work link: https://github.com/jpanasuk-netizen/Ignition

## Page 1 — Who is applying


Three things I've built recently:

1. Ignition — a Rust desktop app with real release discipline. An eight-crate Rust workspace (core, desktop_app, cli, pty, engine_ffi, wasm, x_core, x_cli) built on the Termy terminal core: an X growth cockpit and Post Studio. About 640 Rust source files, roughly 380 of them carrying tests. From the v1.0.0-rc.13 tag I've landed around 120 commits of my own — PTY and engine work, dependency hardening, a written SECURITY.md, and a 56-item roadmap driven to zero. Public source tree: https://github.com/jpanasuk-netizen/termy-x

2. A calculator network that has to survive Google. Eight live domains — https://generator-sizer.com/, https://solar-sizer.com/, https://battery-bank-sizer.com/, https://welding-calculator.com/, https://hvac-load-calc.com/, https://trailertowcalc.com/, https://chickencoopcalc.com/, https://aquarium-stocking.com/ — plus a SwiftUI iPhone app on the same engine. Nineteen new pages shipped in two batches, with sitemaps, IndexNow receipts, and a read-only Search Console pull I published without inventing a single number. Alongside it: paid Shopify theme and Admin GraphQL work, and the $49 Shop Packs.

3. Museum of Stolen Fire, and a progress desk that keeps me honest. The museum is 123 cards of builder and agent technique — hand-written, no framework, on GitHub Pages, gated by a dependency-free validator I wrote that fails on bad schema, duplicate IDs or unresolved links. The progress desk is 203 dated entries from July to December 2026, each tied to a commit, a live URL or a house log, including the parts that did not ship. It's the closest thing I have to a public engineering journal, and nobody asked me to build it.

## Page 2 — What I'm building with Grok

My thesis: the bottleneck for a solo builder is no longer writing code, it's keeping the paperwork of the work — the decisions, the release discipline, the parts that rot. That's what I'd use Ultra for.

Grok Build on the Rust repo. Ignition is eight crates and a long tail of small, isolated jobs: PTY edge cases, Windows-only error paths, gaps in the engine_ffi test surface. That is the shape of work an agent working inside the repo does well, and exactly the work I currently defer.

Grok Bot as the curator of the desk. The museum is a data problem wearing a website costume: 123 cards, 7 clusters, shared accession numbers, 37 cards with no defined next action, transcripts in a folder. I want a bot that reads the card JSON, proposes the missing next for each, flags cards that contradict each other, and drafts transcript-to-card passes — then I review and merge. The validator stays the gate; the bot proposes, never commits. Same pattern on the progress desk: reconcile this week's receipts against the timeline and draft the week note.

Grok API in the paper desks. Three of my Kalshi BTC 15-minute repos ship deliberately disarmed: no strategy, no keys, paper only. The honest writeup of 181 samples at 0.0% is the most useful thing I've published about them. Grok API would do the nightly reconciliation — read the day's fills, summarise what the rules actually did, and flag where the paper log and the story disagree. No model gets order routing, ever.

What I'd write up while doing it: whether an agent-first workflow survives contact with a real Rust workspace, and where Grok Bot's multi-agent handoffs actually break. That write-up belongs in the museum, in public.

## Page 3 — Links, and what you get back

- GitHub: https://github.com/jpanasuk-netizen
- Ignition (Rust, X growth cockpit): https://github.com/jpanasuk-netizen/Ignition
- termy-x (public source tree): https://github.com/jpanasuk-netizen/termy-x
- Museum of Stolen Fire: https://jpanasuk-netizen.github.io/house-hub/museum/
- House hub: https://jpanasuk-netizen.github.io/house-hub/
- Progress desk (203 entries): https://jpanasuk-netizen.github.io/house-hub/progress/
- Calculator network: https://generator-sizer.com/ · https://solar-sizer.com/ · https://welding-calculator.com/ · https://hvac-load-calc.com/
- Company: https://qstreamingllc.com/ · https://shoppacks.net/
- X: https://x.com/Jasper_Black
- Email: <email>

I'm asking for Ultra to run Grok Build and Grok Bot against real repositories with real release discipline, not toy prompts. In return you get a public, honest record of what worked and what didn't — including the failures, which is the part most builder programs never hear about.

## Provenance

- Source: Freebuff artifact "Grok for Builders — Application (Jeremy Panasuk)", revision 5 (2026-12-07). Text copied verbatim; only the "Page" headers were reformatted as plain text for pasting into a single field.
- Numbers trace to the GitHub API read of the 55 public repos and the house-hub progress desk (203 entries). No revenue, balance or RPM figures.
- Status 2026-12-08: approved by Jeremy. Not submitted — the form itself needs his signed-in session.
