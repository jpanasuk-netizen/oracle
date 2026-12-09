#!/usr/bin/env python3
"""RMM retrieve.py — score memory nodes for a query, Gumbel-exlore, log retrieval.
Usage: python retrieve.py "query text" [top_k]
"""
import json, math, random, sys, time
from pathlib import Path

BASE = Path(__file__).resolve().parent
NODES = BASE / "memory" / "nodes.jsonl"
CITES = BASE / "memory" / "citations.log"
WEIGHTS = BASE / "reranker.json"

STOP = set("the a an and or of to in for on with is are was were be been it its this that these those as at by from not but if then do does did".split())

def toks(s):
    return {w for w in "".join(c if c.isalnum() else " " for c in s.lower()).split() if w not in STOP and len(w) > 2}

def load():
    if not NODES.exists():
        return []
    return [json.loads(l) for l in NODES.read_text(encoding="utf-8").splitlines() if l.strip()]

def gumbel():
    return -math.log(-math.log(random.random() + 1e-9) + 1e-9)

def main():
    query = sys.argv[1]
    k = int(sys.argv[2]) if len(sys.argv) > 2 else 5
    w = json.loads(WEIGHTS.read_text(encoding="utf-8"))
    nodes = load()
    if not nodes:
        print(json.dumps({"query": query, "nodes": []}))
        return
    qt = toks(query)
    now = time.time()
    scored = []
    for n in nodes:
        nt = toks(n.get("content", "") + " " + " ".join(n.get("topics", [])))
        if not nt:
            continue
        relevance = len(qt & nt) / max(1, len(qt | nt))          # Jaccard
        reward = max(-5.0, min(5.0, n.get("reward", 0.0)))        # clamped citation score
        recency = math.exp(-(now - n.get("last_hit", now)) / (30 * 86400))  # 30-day decay
        novelty = 1.0 / (1.0 + n.get("uses", 0))                  # favor less-used
        logit = (w["w_relevance"] * relevance + w["w_reward"] * (reward / 5.0)
                 + w["w_recency"] * recency + w["w_novelty"] * novelty)
        score = logit + w["epsilon"] * gumbel()
        scored.append((score, n))
    scored.sort(key=lambda x: -x[0])
    top = scored[:k]
    ids = [n["id"] for _, n in top]
    CITES.open("a", encoding="utf-8").write(json.dumps({
        "ts": now, "query": query, "retrieved": ids, "cited": []
    }) + "\n")
    print(json.dumps({"query": query, "nodes": [
        {"id": n["id"], "score": round(s, 3), "topics": n.get("topics", []),
         "content": n.get("content", "")[:300]} for s, n in top]}, indent=1))

if __name__ == "__main__":
    main()
