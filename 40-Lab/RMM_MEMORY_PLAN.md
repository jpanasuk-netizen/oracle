# marfinxx — Google Reflective Memory Management (RMM) → Hermes implementation plan

Source: https://x.com/marfinxx/status/2098383477385150860 (Google AI Research paper summary, 2026-09-11)
Scam check: Research paper summary, plausible and specific (LongMemEval numbers, three-layer architecture). The "production results" percentages (-43% irrelevant context, -37% hallucination, +28% task completion) are presented as the author's validation — treat as claims until we measure locally. TASK: implement the pattern with GLM-5.3 + Hermes.

## The RMM loop (3 layers)
1. **Prospective Reflection (write path)** — decompose raw sessions into semantic topic units (not token chunks); merge new facts into existing memory nodes or create new entities. Output: structured, deduplicated memory bank.
2. **Retrospective Reflection (attribution)** — generator emits inline citations to the exact memory snippets used. Cited = +1 reward; retrieved-but-ignored = −1. Zero human labeling.
3. **Differentiable Reranking (read path)** — lightweight linear reranker over relevance logits + Gumbel noise for exploration vs exploitation; updated online via REINFORCE.

## HERMES IMPLEMENTATION (files + flow)
Store under HermesVault/90-RMM/ (new):

- `sessions/raw/YYYY-MM-DD-<slug>.md` — raw session summaries (input)
- `memory/nodes.jsonl` — one JSON per node: {id, topics[], content, reward, uses, created, last_hit}
- `memory/citations.log` — append-only: {ts, query, node_ids_retrieved[], node_ids_cited[]}
- `reranker.json` — linear weights {w_relevance, w_reward, w_recency, w_novelty} + exploration ε

Flow (scripts-only, $0, no extra API):
1. **extract.py** — after each session, GLM prompts raw notes → topic units → merge/init into nodes.jsonl (dedupe by topic-vector overlap; simple Jaccard on keyword sets first pass)
2. **retrieve.py** — score = w·[relevance, reward, recency, novelty] + Gumbel noise; return top-K node ids; log retrieved set
3. **cite-check.py** — Hermes responses that reference nodes get cited-ids logged; daily job applies +1/−1 rewards
4. **update.py** — REINFORCE-lite: nudge weights toward configurations whose retrievals got cited (tiny learning rate, weight clipping to avoid the collapse the paper's skeptics feared)

## House wiring
- Feeds: Hermes memory tool (compact facts) stays for cross-session identity; RMM handles TASK knowledge (procedures, results, lessons) at volume memory can't hold.
- Boot prompt injection: top-5 nodes by reranker for the session's first query.
- Measure locally (our LongMemEval): retrieval precision on 20 past queries w/ known answers, before vs after 2 weeks of reward updates.

## Build order
1. Schema + extract.py (day 1)
2. retrieve.py + boot injection (day 1-2)
3. cite logging + reward job (day 2)
4. REINFORCE update + before/after eval (day 3)
Gate: Jeremy yes on creating 90-RMM/ + wiring into session boot.
