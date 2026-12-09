#!/usr/bin/env python3
"""RMM update.py — apply citation rewards (+1 cited / -1 retrieved-ignored) and
REINFORCE-lite reranker weight updates from citations.log.
Usage: python update.py
"""
import json, math, random
from collections import defaultdict
from pathlib import Path

BASE = Path(__file__).resolve().parent
NODES = BASE / "memory" / "nodes.jsonl"
CITES = BASE / "memory" / "citations.log"
WEIGHTS = BASE / "reranker.json"

def main():
    if not CITES.exists():
        print("no citations.log yet")
        return
    entries = [json.loads(l) for l in CITES.read_text(encoding="utf-8").splitlines() if l.strip()]
    pending = [e for e in entries if not e.get("processed")]

    # --- rewards ---
    reward = defaultdict(float)
    for e in pending:
        ret = set(e.get("retrieved", []))
        cit = set(e.get("cited", []))
        for nid in cit & ret:
            reward[nid] += 1.0
        for nid in ret - cit:
            reward[nid] -= 1.0

    nodes = [json.loads(l) for l in NODES.read_text(encoding="utf-8").splitlines() if l.strip()] if NODES.exists() else []
    for n in nodes:
        n["reward"] = max(-10.0, min(10.0, n.get("reward", 0.0)) + reward.get(n["id"], 0.0))

    NODES.write_text("\n".join(json.dumps(n) for n in nodes) + "\n", encoding="utf-8")

    # --- REINFORCE-lite: nudge weights toward feature profiles of cited vs ignored ---
    w = json.loads(WEIGHTS.read_text(encoding="utf-8"))
    lr = w.get("lr", 0.01)
    if pending:
        # crude gradient: correlate retrieval outcomes with novelty/usage shape
        avg_uses_cited = avg_uses_ignored = 0.0
        nc = ni = 0
        for e in pending:
            by_id = {n["id"]: n for n in nodes}
            for nid in e.get("cited", []):
                if nid in by_id:
                    avg_uses_cited += by_id[nid].get("uses", 0); nc += 1
            for nid in set(e.get("retrieved", [])) - set(e.get("cited", [])):
                if nid in by_id:
                    avg_uses_ignored += by_id[nid].get("uses", 0); ni += 1
        if nc and ni:
            # cited nodes being over-used => raise novelty weight; under-used => lower
            delta = (avg_uses_ignored / ni - avg_uses_cited / nc)
            w["w_novelty"] = max(0.0, min(1.0, w["w_novelty"] + lr * delta))
            # exploration: if few citations overall, explore more
            cite_rate = nc / max(1, nc + ni)
            w["epsilon"] = max(0.02, min(0.4, w["epsilon"] * (1.6 - cite_rate)))
            w["w_reward"] = max(0.1, min(2.0, w["w_reward"] + lr * (cite_rate - 0.3)))
            WEIGHTS.write_text(json.dumps(w, indent=1), encoding="utf-8")

    for e in entries:
        if e in pending or not e.get("processed"):
            e["processed"] = True
    CITES.write_text("\n".join(json.dumps(e) for e in entries) + "\n", encoding="utf-8")
    print(f"processed {len(pending)} entries; rewards applied to {len(reward)} nodes; weights={w}")

if __name__ == "__main__":
    main()
