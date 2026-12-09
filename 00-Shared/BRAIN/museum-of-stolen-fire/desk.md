---
title: "Room II - Agent Desk & Harness"
type: museum-room
room: desk
updated: 2026-12-03
tags: [museum, desk]
---

# Room II - Agent Desk & Harness

[[Museum of Stolen Fire|<- index]] - 8 cards

## L17 - dkare1009 4 layers of an agent system

- **Status:** steal / desk
- **Steal:** Agents fail tests after burning tokens because architecture (loop/graph/harness/meta) is missing, not because the…
- **Learn:** Agents fail tests after burning tokens because architecture (loop/graph/harness/meta) is missing, not because the prompt is weak.
- **Do not:** Jeremy gates send/spend/publish. No invented $.
- **Plug:** Leo CoS · Agent Desk harness

## L31 - defileo 18 Grok repos (gaps implement)

- **Status:** steal / desk
- **Steal:** Close Grok-ecosystem gaps with HAVE seats — park proxy gateways and star FOMO.
- **Learn:** Defileo 18-repo Grok ecosystem map → close gaps with what we HAVE (grok-build, Hermes desk, approval gates), not star-count FOMO.
- **Do not:** Proxy/sub gateways; airi; star-count FOMO; full-clone every repo.
- **Plug:** DEFILEO-GROK-ECOSYSTEM-GAPS.md + WEEKLY-PRUNE-CHECKLIST.md
- **Next:** Prune gaps list; L32 xAI prompts = read-reference only.

## L41 - Gyome1 Harness Eng → best setup

- **Status:** steal / desk
- **Steal:** Harness = loops + fail-closed primitives — Tabby only, prune + smoke, no new seats.
- **Learn:** Harness engineering maps to Ng 3 loops + six primitives (automations, isolation, skills, connectors, maker≠checker, external state). House canon: Tabby Tavern only; weekly prune + smoke CI; no parallel OpenWebUI/n8n.
- **Do not:** Paid harness courses; new seats; parallel local AI stacks (OpenWebUI/n8n).
- **Plug:** BEST-SETUP-HARNESS.md · FAIL-CLOSED-PATHS.md · Leo CoS
- **Next:** Keep maker≠checker + Fri OpsLog prune; expand smokes not prose.

## L42 - xChonsy / Lauren Tan (SpaceXAI) Grok Bot lessons

- **Status:** steal / desk / dollar-park
- **Steal:** ~80% obvious to a weaker model — Design features so weaker models still succeed; schemas/checklists/smoke >…
- **Learn:** ~80% obvious to a weaker model — Design features so weaker models still succeed; schemas/checklists/smoke > clever prose. 2. Wrong path fails automatically — Don’t rely on “don’t do X” prompts; make the bad path abort (env, CI, defaults). 3. Critical rules in CI/harness, not only AGENTS.md — Docs drift; gates that refuse the action are the real memory. 4. /loop + eval rewrites skills — Prefer eval-driven skill…
- **Do not:** New seats · invent lecture ROI/$ · dump lectures to C: · hand-edit AGENTS forever instead of fail-closed + prune
- **Plug:** Leo CoS · Agent Desk harness
- **Next:** Leo owns fail-closed + BEST-SETUP land. Hermes: paths/proof when a smoke script needs proof; no re-implement of FAIL-CLOSED.
- **Source $ claims (not ours):** $349

## L52 - Cursor API is Background Agents, not chat completions

- **Status:** steal / desk
- **Steal:** api.cursor.com: /v1/me /v1/models /v1/agents — not POST /v1/chat/completions. One turn = one cloud agent run.
- **Learn:** Cursor public API is an agent factory (create → poll run.result), not an OpenAI chat stream. Hermes chat_completions against it 404s. A local proxy can speak SSE and unwrap run.result — latency stays agent-shaped. Source: https://docs.cursor.com/en/api/overview
- **Do not:** Do not point streaming chat at api.cursor.com expecting tokens. Do not default overnight agents to Cursor. Do not leak crsr_ keys.
- **Plug:** If needed: local proxy → POST /v1/agents prompt.text → poll /runs/{id}. Prefer fcc/vyce for chat.
- **Next:** fcc+vyce on seats; Cursor only for long build jobs.

## L53 - Connecture — Muse wire protocol GUI (FreeBuff)

- **Status:** steal / desk
- **Steal:** Real protocol traffic (sessions/turns/approvals/models), not a wrapper. 13/21 connectors; :8765 room; :8787 bus.
- **Learn:** Twenty seats on one machine need a shared wire and human-visible glass. MCP mount (HTTP + stdio) + token-gated publish. Port map house law: 8765 Connecture, 8787 aibus, 8788 Muse video, 8790 gate, 8791 Trenchnet. Source: https://jpanasuk-netizen.github.io/week37-review/
- **Do not:** Do not call it a chat UI wrapper. Do not open public tunnels for the bus. Do not collide ports.
- **Plug:** Path E desk anatomy + week37 public write-up. Pair muse-rig-hub outbound pull.
- **Next:** Keep dry-run tabs honest (Thunderbird batch-send is dry-run).

## L54 - muse-rig-hub — Muse + browser seat selector (outbound only)

- **Status:** steal / desk
- **Steal:** Cloudflare Worker holds ONE list. House PULLs it into bus/inbox. No inbound exposure, no tunnel, no credit burn.
- **Learn:** Muse lives in Meta's cloud behind Sentinel — it cannot hit 127.0.0.1. House bans public tunnels. Public half stores membership only; LightBringer sync/apply_bus.py pulls outbound. Token never enters chat.
- **Do not:** No trycloudflare / public DNS. No house data on the Worker. No inbound API on the bus.
- **Plug:** Connecture / Hermes seats / Muse. Architecture: local muse-rig-hub README (HermesTools/muse-rig-hub).
- **Next:** Keep RIG_TOKEN out of logs; membership only on the Worker.

## L66 - Connecture screenshot set (5 files)

- **Status:** steal / desk
- **Steal:** Hero quarter sheet + status + connectors + Thunderbird + bus — real app, not mockups.
- **Learn:** Files in week37-review/img/: 04-connecture-quarter.png · 10-connecture-status.png · 10-connecture-connectors.png · 10-connecture-thunderbird.png · 10-connecture-bus.png. Page: https://jpanasuk-netizen.github.io/week37-review/
- **Do not:** Do not restyle as vendor marketing. Keep dry-run labels honest.
- **Plug:** Pipe B posts (X long form). Pair L53 Connecture card.
- **Next:** Reuse same order: hero → status → connectors → mail → bus.

