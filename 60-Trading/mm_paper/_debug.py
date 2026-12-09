"""Debug: run one tick against the FAKE book and dump every intermediate value."""
import json, os, math, sys, time as _time

BASE = os.path.dirname(os.path.abspath(__file__))
P = lambda n: os.path.join(BASE, n)
CFG = json.load(open(P("config.json")))

mids = [80000.0 * (1 + 0.00001 * (i % 5 - 2)) for i in range(60)]
mid = 80099.5
rets = [math.log(mids[i] / mids[i-1]) for i in range(1, len(mids))]
mu = sum(rets) / len(rets)
sigma = (sum((x - mu) ** 2 for x in rets) / len(rets)) ** 0.5

g, k = CFG["gamma"], CFG["k"]
T = CFG.get("T_ticks", 1)
q = 0.0
r = mid - q * g * sigma**2 * mid**2 * T
half = (1 / g) * math.log(1 + g / k) + 0.5 * g * sigma**2 * mid**2 * T
bid, ask = round(r - half, 2), round(r + half, 2)
print(f"sigma={sigma:.3e} gamma={g} -> r={r:.2f} half={half:.4f} bid={bid} ask={ask}")

best_bid, best_ask = 80100.00, 80099.00
print(f"book: bid={best_bid} ask={best_ask}")
print(f"sell fill? best_bid({best_bid}) >= our ask({ask}) -> {best_bid >= ask}")
print(f"buy fill?  best_ask({best_ask}) <= our bid({bid}) -> {best_ask <= bid}")
Y = 0.001 / 0.05
print(f"Y={Y} -> qty={round(0.001 * Y, 6) if Y < 1 else 0.001}")
