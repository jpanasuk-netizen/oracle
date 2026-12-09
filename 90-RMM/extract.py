#!/usr/bin/env python3
"""RMM extract.py — semantic topic-unit extraction + merge into nodes.jsonl.
Usage: python extract.py <session.md | ->   (reads file or stdin)

Merging rule (paper layer 1): topic-unit vs existing nodes via Jaccard on
keyword sets. overlap >= 0.5 -> merge (append content, union topics);
otherwise initialize a new node.
"""
import json, sys, time, uuid
from pathlib import Path

BASE = Path(__file__).resolve().parent
NODES = BASE / "memory" / "nodes.jsonl"
MERGE_THRESHOLD = 0.5

STOP = set("the a an and or of to in for on with is are was were be been it its this that these those as at by from not but if then do does did we you i".split())

def toks(s):
    return {w for w in "".join(c if c.isalnum() else " " for c in s.lower()).split() if w not in STOP and len(w) > 2}

def load_nodes():
    if not NODES.exists():
        return []
    return [json.loads(l) for l in NODES.read_text(encoding="utf-8").splitlines() if l.strip()]

def save_nodes(nodes):
    NODES.write_text("\n".join(json.dumps(n) for n in nodes) + "\n", encoding="utf-8")

def split_units(text):
    """Split raw session text into topic units: paragraphs / bullets."""
    units = []
    for block in text.replace("\r\n", "\n").split("\n\n"):
        block = block.strip()
        if len(block) < 20:
            continue
        for line in block.splitlines():
            line = line.lstrip(" -•>").strip()
            if len(line) >= 20:
                units.append(line)
        if len(block.splitlines()) <= 1:
            units.append(block)
    return units

def main():
    if len(sys.argv) < 2:
        print("usage: extract.py <session.md | ->")
        return
    text = sys.stdin.read() if sys.argv[1] == "-" else Path(sys.argv[1]).read_text(encoding="utf-8")
    nodes = load_nodes()
    now = time.time()
    added = merged = 0
    for unit in split_units(text):
        ut = toks(unit)
        if not ut:
            continue
        best, best_j = None, 0.0
        for n in nodes:
            nt = toks(n.get("content", "") + " " + " ".join(n.get("topics", [])))
            if not nt:
                continue
            j = len(ut & nt) / len(ut | nt)
            if j > best_j:
                best, best_j = n, j
        if best is not None and best_j >= MERGE_THRESHOLD:
            best["content"] += " | " + unit
            best["topics"] = sorted(set(best.get("topics", [])) | ut)[:15]
            best["last_hit"] = now
            merged += 1
        else:
            nodes.append({
                "id": uuid.uuid4().hex[:12], "topics": sorted(ut)[:10],
                "content": unit, "reward": 0.0, "uses": 0,
                "created": now, "last_hit": now,
            })
            added += 1
    save_nodes(nodes)
    print(json.dumps({"units": added + merged, "merged": merged, "new_nodes": added, "total_nodes": len(nodes)}))

if __name__ == "__main__":
    main()
