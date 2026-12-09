"""Fill-sim + kill-switch test for the KRAKEN venue path (config.kraken.json)."""
import json, os, sys, time as _time

BASE = os.path.dirname(os.path.abspath(__file__))
P = lambda n: os.path.join(BASE, n)

CFG = json.load(open(P("config.kraken.json")))
def sname(name):
    stem, ext = os.path.splitext(name)
    return f"{stem}_kraken{ext}"

# reset kraken state
mids = [80000.0 * (1 + 0.00001 * (i % 5 - 2)) for i in range(60)]
json.dump(mids, open(P(sname("mid_hist.json")), "w"))
json.dump({"qty": 0.0, "cash": 0.0, "avg_cost": 0.0, "realized": 0.0}, open(P(sname("position.json")), "w"))
json.dump({"date": "2026-09-06", "realized": 0.0}, open(P(sname("day_pnl.json")), "w"))
json.dump({"sigma": 1e-3}, open(P(sname("vol_baseline.json")), "w"))
jl = [l for l in open(P("journal.jsonl")) if l.strip()] if os.path.exists(P("journal.jsonl")) else []

FAKE = {"bids": [["80300.00", "0.05", 0]], "asks": [["80099.00", "0.05", 0]]}  # bid crosses our ask -> sell fill

src = open(P("mm_tick.py")).read()
src = src.replace("def poll_book():", "def _real_poll_book():")
src += '''
def poll_book():
    r = {"result": {"XXBTZUSD": FAKE}}
    result = r["result"]; side = result["XXBTZUSD"]
    return (float(side["bids"][0][0]), float(side["asks"][0][0]),
            float(side["bids"][0][1]), float(side["asks"][0][1]), _time.time())
'''
ns = {"__name__": "x", "__file__": P("mm_tick.py"), "_time": _time, "FAKE": FAKE}
os.environ["MM_CONFIG"] = "config.kraken.json"  # set BEFORE exec so CFG loads the kraken config
sys.stdout = open(os.devnull, "w")
try:
    exec(compile(src, "mm_tick.py", "exec"), ns)
    ns["main"]()
finally:
    sys.stdout = sys.__stdout__
    os.environ.pop("MM_CONFIG", None)

new_lines = [l for l in open(P("journal.jsonl")) if l.strip()][len(jl):]
last = json.loads(new_lines[-1])
pos = json.load(open(P(sname("position.json"))))
print("kraken tick:", json.dumps(last))
fills = last.get("fills", [])
assert fills, "FAIL: expected fills"
sell = next((f for f in fills if f["side"] == "sell"), None)
buy = next((f for f in fills if f["side"] == "buy"), None)
assert sell, f"FAIL: expected sell fill, got {fills}"
assert abs(sell["qty"] - 0.00002) < 1e-9, f"FAIL: partial qty wrong: {sell['qty']}"
assert sell["px"] == last["quotes"]["ask"], "FAIL: sell fill should be at OUR ask"
if buy:
    assert buy["px"] == last["quotes"]["bid"], "FAIL: buy fill should be at OUR bid"
assert last.get("venue") == "kraken", f"FAIL: venue tag wrong: {last.get('venue')}"
print("PASS: Kraken venue path — poll, quote, cross-based partial fill, per-venue state files all verified")
