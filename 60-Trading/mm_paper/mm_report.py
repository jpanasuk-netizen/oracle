"""Nightly report: inventory Markov tally, spread-capture distribution, fill/adverse-selection stats.

Reads journal.jsonl + mid_hist.json. Writes mm_report_<date>.md. Distributions, not bragging.
"""
import json, os, statistics
from datetime import datetime, timezone

BASE = os.path.dirname(os.path.abspath(__file__))
P = lambda n: os.path.join(BASE, n)

journal = [json.loads(l) for l in open(P("journal.jsonl")) if l.strip()]
fills = [f for e in journal for f in e.get("fills", [])]
mids = json.load(open(P("mid_hist.json")))

lines = [f"# MM paper nightly report — {datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M UTC')}", ""]
lines.append(f"ticks journaled: {len(journal)}  |  fills: {len(fills)}  |  mid history: {len(mids)} points")

if mids:
    rets = [mids[i]/mids[i-1] - 1 for i in range(1, len(mids))]
    lines.append(f"mid range: {min(mids):,.0f} – {max(mids):,.0f}")
    lines.append(f"per-tick move: mean {statistics.mean(rets)*1e4:.2f} bp, stdev {statistics.pstdev(rets)*1e4:.2f} bp")

# inventory Markov tally: sign of position over time (flat/long) transitions
pos_seq = [("long" if e.get("position_qty", 0) > 0 else "flat") for e in journal]
trans = {}
for a, b in zip(pos_seq, pos_seq[1:]):
    trans[f"{a}->{b}"] = trans.get(f"{a}->{b}", 0) + 1
lines.append(f"inventory-state transitions (flat/long Markov tally): {json.dumps(trans)}")

if fills:
    pnls = [f["pnl"] for f in fills if "pnl" in f]
    lines.append(f"round-trip PnL: n={len(pnls)}, mean={statistics.mean(pnls):.4f}, min={min(pnls):.4f}, max={max(pnls):.4f}")
    lines.append(f"side tally: buy={sum(1 for f in fills if f['side']=='buy')}, sell={sum(1 for f in fills if f['side']=='sell')}")

# adverse-selection proxy: fills where mid subsequently moved through our fill price
adv = 0
for e in journal:
    for f in e.get("fills", []):
        idx = journal.index(e)
        later = [j["mid"] for j in journal[idx+1:idx+4]]
        if later:
            if f["side"] == "buy" and max(later) < f["px"]:
                adv += 1
            if f["side"] == "sell" and min(later) > f["px"]:
                adv += 1
lines.append(f"adverse-selection proxy (mid moved through fill price within 3 ticks): {adv}/{len(fills)} fills")

pos = json.load(open(P("position.json")))
lines.append(f"open position: {pos['qty']} BTC | realized (all-time): {pos['realized']}")
lines.append("")
lines.append("PAPER ONLY — simulated fills against public top-of-book, no orders were ever placed.")

out = P(f"mm_report_{datetime.now(timezone.utc).strftime('%Y%m%d')}.md")
open(out, "w", encoding="utf-8").write("\n".join(lines))
print(f"written {out}")
print("\n".join(lines))
