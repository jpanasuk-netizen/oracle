"""Kill-switch regression test (venue-agnostic — runs default coinbase config)."""
import json, os, sys, time as _time

BASE = os.path.dirname(os.path.abspath(__file__))
P = lambda n: os.path.join(BASE, n)
VAULT_60 = os.path.dirname(BASE)

mids = [80000.0 * (1 + 0.00001 * (i % 5 - 2)) for i in range(60)]
json.dump(mids, open(P("mid_hist.json"), "w"))
json.dump({"qty": 0.0, "cash": 0.0, "avg_cost": 0.0, "realized": 0.0}, open(P("position.json"), "w"))
if os.path.exists(P("journal.jsonl")):
    os.remove(P("journal.jsonl"))

FAKE = {"bid": 80100.00, "ask": 80100.50, "bid_sz": 1.0, "ask_sz": 1.0}

src = open(P("mm_tick.py")).read()
src = src.replace("def poll_book():", "def _real_poll_book():")
src += '''
def poll_book():
    return (FAKE["bid"], FAKE["ask"], FAKE["bid_sz"], FAKE["ask_sz"], _time.time())
'''
ns = {"__name__": "x", "__file__": P("mm_tick.py"), "_time": _time, "FAKE": FAKE}

# 1) no KILL -> quotes
sys.stdout = open(os.devnull, "w")
try:
    exec(compile(src, "mm_tick.py", "exec"), ns)
    ns["main"]()
finally:
    sys.stdout = sys.__stdout__
j = [json.loads(l) for l in open(P("journal.jsonl")) if l.strip()]
assert "quotes" in j[-1], f"FAIL: expected quotes, got {j[-1]}"
print("tick 1 (no KILL): quoted —", j[-1]["quotes"])

# 2) KILL file -> blocked
open(os.path.join(VAULT_60, "KILL"), "w").write("stop")
try:
    ns2 = dict(ns)
    exec(compile(src, "mm_tick.py", "exec"), ns2)
    ns2["main"]()
finally:
    sys.stdout = sys.__stdout__
    os.remove(os.path.join(VAULT_60, "KILL"))
j = [json.loads(l) for l in open(P("journal.jsonl")) if l.strip()]
assert "blocked" in j[-1] and "KILL" in j[-1]["blocked"], f"FAIL: expected KILL block, got {j[-1]}"
print("tick 2 (KILL): BLOCKED —", j[-1]["blocked"])
print("PASS: kill switch verified on current venue-aware code")
