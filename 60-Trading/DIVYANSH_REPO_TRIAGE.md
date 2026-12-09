
# DivyanshT91162 10-repo list — triage + gap implementation (2026-09-06)
(Same list as iam_nafisahmed's earlier post — this is the completed triage that job never delivered.)

| Repo | What it actually is | Verdict |
|---|---|---|
| AutoHedge | Autonomous SOLANA trading hedge fund, live execution | ⛔ KILL — live trading, memecoin markets, paper-only rule |
| Vibe-Trading | Personal trading agent framework (272KB README, shadow accounts) | 🟡 PAPER-ONLY — shadow-account mode could serve btcc's paper sim; but we already specced MM_BOT_PAPER_SPEC. Skip unless btcc wants its verification patterns |
| **claude-ads** | Claude-first paid-media ops: audits, plans, monitoring — READ-ONLY by default, live changes gated | ✅ **GAP-FILL for Pipe F/G** — when a CONNECT/Q Streaming client runs ads, this is the read-only analysis layer. Install then, not now (no ad accounts yet) |
| **notfair (Toprank)** | SEO/GEO/marketing skills plugin for Claude Code/Codex/**Hermes** — site audits, traffic-drop investigation, GA4/GSC analysis | ✅ **DIRECT GAP-FILL** — our SEO lane (Cynthia's keyword run, NICHE_SITES_OPS) is self-built; this is a maintained plugin with the same workflows. INSTALL for leo/cynthia |
| FinceptTerminal | Financial terminal, AGPL free edition / $99/mo enterprise | 🟡 SKIP — btcc's needs are lighter; overkill |
| agentic-inbox | Self-hosted AI email client on Cloudflare Workers | 🟡 PARK — Gmail works; revisit if CONNECT replies need automation |
| clawrouter | README missing at both branches | ⬜ skip (can't evaluate) |
| camofox-browser | Anti-detection browser (fingerprint spoofing C++ level) | ⛔ SKIP for now — anti-detection is for scraping hostile platforms; our targets (GitHub Pages, public APIs) don't fight us. Also ToS-gray |
| Open-Higgsfield-AI | 400+ gen models, unrestricted, no filters | 🟡 Idea-only — Machine Room is PIL+real-art by doctrine; unrestricted gen contradicts the Adebayo real-art direction |
| hyperframes | HTML→deterministic MP4 framework, built for agents | ⚠️ ALREADY EVALUATED — HyperFrames sits at HermesTools/hyperframes; ffmpeg shim broken pre-render; role = motion layer, MPT = B-roll. Same project, no news |
