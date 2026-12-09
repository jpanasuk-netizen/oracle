# SAPPER (Autonomous Pentest Swarm) — Background Research Thread

**Status:** WATCH
**Opened:** 2026-11-12
**Next check:** ~2026-12-17
**Source:** X post by @MAXdeg0 flagged by Jeremy
**Trigger prompt:** keep a background research thread going on SAPPER and autonomous pentest agents; like blogwatcher-cli on CTX2-CTX5 sites with mentions of SAPPER, and aggregate literature on multi-agent red-team architectures

## What we know now
- SAPPER = open-source autonomous pentesting tool
- Architecture: one AI commander + swarm of AI agents
- Runs real tools: Nmap, Nuclei
- Has built-in hacking knowledge base
- Integrates Claude Code and Codex
- Runs inside Kali Linux
- Competed in Tencent CTF: 8 hours autonomously vs 634 teams
- Full open source

## Things to track through 2026-11
- [ ] New commits, forks, discussion on the repo (watch GitHub trending if surfaceable)
- [ ] Academic / blog literature citing SAPPER or this multi-agent red-team architecture
- [ ] Similar tools launched in the space (comparable agent-swarm pentest projects)
- [ ] Any real-world incidents or evaluations using this framework
- [ ] Multi-agent red-team architecture papers (especially ones referencing commander/swarm + real tool use)

## Method
- When the weekly reminder fires, run a quick web search for:
  - `SAPPER AI pentest autonomous` or repo name if identified
  - `multi-agent red team architecture 2026`
  - CTX2-CTX5 / security blog feeds via blogwatcher-cli if available
- Aggregate into a dated log below.

## Log
- 2026-11-12: Thread opened. No deep research yet.
- 2026-11-26: **Material development — repo evolved to `sapper-v2`** (GitHub `N1nEmAn/sapper-v2`, published 2026-10-30, author N1nEmAn / VarFusion Lab, MIT-licensed; ~2,580★ by 11-23). Now explicitly "a multi-agent orchestration harness, not a single agent."
  - **Wins (self-reported):** Champion, 3rd Tencent Cloud Intelligent Attack-Defense Challenge online qualifier (634 teams · 80.18/100 · 8h fully unattended · 1B tokens vs runner-up's 4.5B · 85 flags · 25s faster). First Prize, GeekCon 2026 AI Challenge. `v18-champion` release (frozen `8e03190`) + ~1.2GB pre-built Docker (Kali toolchain + Claude Code CLI + sapper CLI + 63-entry offline KB).
  - **New:** general-purpose base extracted as **nvwabase / Nüwa Foundation** (Create `nuwa spawn` / Language `nuwa say·listen` / History `nuwa fact·intent·recall`), reusable outside pentest. Roles: commander, generals, scouts, soldiers, signalman, zero-strategy watchdog. Fully swappable agent CLI + model (Claude Code / Codex / Code Buddy / DeepSeek; GLM-5.3 for commander/generals, DeepSeek V4.1 Flash for soldiers/scouts). Context-saturation self-heal at ~260K tokens (worker replaced by successor reading the fact graph).
  - **Verification caution:** PlayCISO "Claims Checked" (11-05) and ibl.ai "What Agencies Should Know" (11-23) both flag results as self-reported with no independent/organizer confirmation; competition-only (CTF arena), not production-ready — boot hard-checks arena API, requires doctrine/env rewrite for real networks.
  - **Security-blog coverage:** PlayCISO, ibl.ai, Thaki Cloud ("Eight Hours of Unattended Pentesting"), explainx.ai, thenextgentechinsider, alphasignal.ai, aiezz tutorial. No CTX2-CTX5-specific posts surfaced.
  - **Adjacent AI red-team literature (new):** PentestMCP (Springer Cluster Computing; GPT-5.2 → 87.2% recon / 74.0% vuln / 64.9% exploit); PentestLLMAgent (IJCAI 2026; task-dependency-graph planning, 77% AutoPentest-Bench); AutoSecAgent (J. Supercomputing; recursive memory + real-time RAG); ARTEMIS (ICLR 2026, Stanford/CMU/Gray Swan — AI agents vs 10 human pentesters on ~8k-host university network).
- 2026-12-03: **Repo still growing; coverage broadening; adjacent multi-agent-red-team literature accreted.**
  - **sapper-v2 activity:** ~2,748★ / 1,318 forks / 32 commits on `master` / 4 open issues (vs ~2,580★ & 13 commits at the 11-23 / 11-05 reads). Still MIT, still only release `v18-champion` (frozen `8e03190`). New in-repo docs surfaced: `CHANGELOG.md`, `skill/SKILL.md` (offensive fact-graph setup — confirms fork of `claude-fact-graph`), `docker/commander/SPEC.md`.
  - **New coverage since last check:** OpSecRadar DevSecOps deployment/OpSec guide (opsecradar.com/security/sapper-v2-autonomous-pentest, filed as GitHub issue #6 — sandbox + secret-injection + proxy rotation); lyh-blogs.top hands-on "sapper-lab" (built a `mock_bench.py` to run sapper **off** the Tencent arena — confirms the boot hard-check on `BENCHMARK_BASE_URL`); aifrontierpost.com hands-on tutorial; explainx.ai (11-17).
  - **Adjacent AI red-team / multi-agent literature (new this cycle):** MAStrike (arXiv 2606.12918 — Shapley-guided *collusive* red-teaming of hierarchical MAS, MABench benchmark, 61.8% ASR vs Claude Opus 4.7); Microsoft Research "Red-teaming a network of agents" (100+ always-on agent sandbox, 4 network-level attack patterns + emergent defense); "No One Architecture Fits All" (arXiv 2610.00557 — RL+RL vs LLM+LLM invert across CAGE-4 / Cyberwheel); Rapid7 "Formalizing Red Teaming as a Multi-Agent AI Architecture" (Glasswing + Claude Mythos); CSA research note on XBOW autonomous red-team agent (#1 HackerOne US leaderboard, ~1,060 reports); Unit42 ARTEX/CyberStrikeAI ecosystem note + FBI ARTEX-weaponization warning.
  - **CTX2-CTX5:** still no posts mentioning SAPPER.
  - **Verification caveat unchanged:** no independent/organizer confirmation of competition results surfaced this cycle.

---
*Do not build tooling unless Jeremy says so.*
*This is a watch-and-aggregate thread, not an implementation ticket.*
