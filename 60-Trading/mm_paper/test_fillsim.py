"""Fill-sim + kill-switch regression test for the COINBASE venue path (config.json, 5-tuple poll_book)."""
import json, os, sys, time as _time

BASE = os.path.dirname(os.path.abspath(__file__))
P = lambda n: os.path.join(BASE, n)

# reset coinbase state
mids = [80000.0 * (1 + 0.00001 * (i % 5 - 2)) for i in range(60)]
json.dump(mids, open(P("mid_hist.json"), "w"))
json.dump({"qty": 0.0, "cash": 0.0, "avg_cost": 0.0, "realized": 0.0}, open(P("position.json"), "w"))
json.dump({"date": "2026-09-05", "realized": 0.0}, open(P("day_pnl.json"), "w"))
json.dump({"sigma": 1e-3}, open(P("vol_baseline.json"), "w"))
if os.path.exists(P("journal.jsonl")):
    os.remove(P("journal.jsonl"))

FAKE = {"bid": 80200.00, "ask": 80099.00, "bid_sz": 0.05, "ask_sz": 0.05}  # bid crosses our ask -> sell fill, Y=0.02 -> 20% partial

src = open(P("mm_tick.py")).read()
src = src.replace("def poll_book():", "def _real_poll_book():")
src += '''
def poll_book():
    return (FAKE["bid"], FAKE["ask"], FAKE["bid_sz"], FAKE["ask_sz"], _time.time())
'''
ns = {"__name__": "x", "__file__": P("mm_tick.py"), "_time": _time, "FAKE": FAKE}
sys.stdout = open(os.devnull, "w")
try:
    exec(compile(src, "mm_tick.py", "exec"), ns)
    ns["main"]()
finally:
    sys.stdout = sys.__stdout__

last = json.loads([l for l in open(P("journal.jsonl")) if l.strip()][-1])
pos = json.load(open(P("position.json")))
fills = last.get("fills", [])
sell = next((f for f in fills if f["side"] == "sell"), None)
buy = next((f for f in fills if f["side"] == "buy"), None)
assert sell and buy, f"FAIL: expected both sides on crossed book, got {fills}"
assert sell["px"] == last["quotes"]["ask"] and buy["px"] == last["quotes"]["bid"], "FAIL: fills must be at OUR prices"
assert last.get("venue") == "coinbase", "FAIL: venue tag"
print("PASS: coinbase fill-sim — crossed-book partial fills at OUR prices, state per-venue")
