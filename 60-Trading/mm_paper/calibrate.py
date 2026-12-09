"""Calibrate A-S gamma per venue from that venue's own mid history.

Usage: python calibrate.py [config_file]
  (default config.json; pass config.kraken.json for the Kraken run)
"""
import json, math, os, sys

BASE = os.path.dirname(os.path.abspath(__file__))
cfg_name = sys.argv[1] if len(sys.argv) > 1 else "config.json"
cfg = json.load(open(os.path.join(BASE, cfg_name)))
venue = cfg.get("venue", "coinbase")

def sname(name):
    if venue == "coinbase":
        return name
    stem, ext = os.path.splitext(name)
    return f"{stem}_{venue}{ext}"

mid_hist = json.load(open(os.path.join(BASE, sname("mid_hist.json"))))
rets = [math.log(mid_hist[i] / mid_hist[i-1]) for i in range(1, len(mid_hist))]
mu = sum(rets) / len(rets)
sigma = (sum((x - mu) ** 2 for x in rets) / len(rets)) ** 0.5
mid = mid_hist[-1]

print(f"[{venue}] ticks={len(mid_hist)}  sigma/tick={sigma:.3e}  ({sigma*1e4:.2f} bp of mid)")

# target: inventory half-spread ~2bp of mid -> gamma*T = 2bp / (sigma^2 * mid^2)
target_half_bps = 2e-4
gamma_T = target_half_bps / (sigma**2 * mid**2)
cfg["gamma"] = round(gamma_T, 8)
cfg["T_ticks"] = 1
json.dump(cfg, open(os.path.join(BASE, cfg_name), "w"), indent=1)
print(f"[{venue}] config updated: gamma={cfg['gamma']}, T_ticks=1")
