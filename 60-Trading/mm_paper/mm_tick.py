"""MM Paper Bot — single tick: poll -> guard -> quote -> simulate fills -> update inventory -> journal.

PAPER ONLY. Read-only public market data, all fills simulated, nothing sent anywhere.
Run: python mm_tick.py   (one tick; cron schedules repeated ticks)
"""
import json, math, os, sys, time, urllib.request
from datetime import datetime, timezone

BASE = os.path.dirname(os.path.abspath(__file__))
CFG_FILE = os.environ.get("MM_CONFIG", "config.json")
CFG = json.load(open(os.path.join(BASE, CFG_FILE)))
P = lambda *a: os.path.join(BASE, *a)

def load(name, default):
    f = P(name)
    if os.path.exists(f):
        return json.load(open(f))
    return default

def save(name, obj):
    json.dump(obj, open(P(name), "w"), indent=1)

def _state_name(name):
    """Per-venue state files so Kraken and Coinbase runs don't cross-contaminate."""
    venue = CFG.get("venue", "coinbase")
    if venue == "coinbase":
        return name
    stem, ext = os.path.splitext(name)
    return f"{stem}_{venue}{ext}"

def load_state(name, default):
    return load(_state_name(name), default)

def save_state(name, obj):
    save(_state_name(name), obj)

def poll_book():
    req = urllib.request.Request(CFG["poll_url"], headers={"User-Agent": "mm-paper-lab/0.1"})
    with urllib.request.urlopen(req, timeout=10) as r:
        book = json.load(r)
    if CFG.get("venue") == "kraken":
        # Kraken /0/public/Depth: {"error":[], "result":{"XXBTZUSD":{"asks":[[px,vol,ts]],"bids":[[px,vol,ts]]}}}
        result = book.get("result", {})
        key = next(iter(result))
        side = result[key]
        bid = float(side["bids"][0][0]); ask = float(side["asks"][0][0])
        return bid, ask, float(side["bids"][0][1]), float(side["asks"][0][1]), time.time()
    # Coinbase level-1 book: {"bids":[[px,vol,n]],"asks":[[px,vol,n]]} (prices as strings)
    if "best_bid" in book:
        return float(book["best_bid"]), float(book["best_ask"]), 1.0, 1.0, time.time()
    bid = float(book["bids"][0][0]); ask = float(book["asks"][0][0])
    return bid, ask, float(book["bids"][0][1]), float(book["asks"][0][1]), time.time()

# ---------- risk guard (Hermes-owned veto, cannot place anything) ----------
def risk_guard(book_ts, mid_hist, position, day_pnl):
    if os.path.exists(os.path.join(os.path.dirname(BASE), "KILL")):
        return "KILL file present"
    if time.time() - book_ts > CFG["stale_book_seconds"]:
        return "stale book"
    if len(mid_hist) >= 10:
        rets = [math.log(mid_hist[i] / mid_hist[i-1]) for i in range(1, len(mid_hist))]
        mu = sum(rets) / len(rets)
        sigma = (sum((x - mu) ** 2 for x in rets) / len(rets)) ** 0.5
        if len(mid_hist) >= CFG["vol_lookback_ticks"] // 2 and sigma > 0:
            base = load("vol_baseline.json", {"sigma": 0.0})
            if base["sigma"] > 0 and sigma > base["sigma"] * CFG["vol_spike_multiple"]:
                return f"vol spike {sigma:.2e} > {CFG['vol_spike_multiple']}x baseline"
    if day_pnl <= -CFG["max_daily_paper_loss_usd"]:
        return "daily paper loss limit"
    notional = abs(position["qty"]) * (mid_hist[-1] if mid_hist else 0)
    if notional > CFG["max_notional_usd"]:
        return "max notional"
    return None

# ---------- quote engine: Avellaneda-Stoikov + inventory-aware size ----------
def quote(mid, sigma_per_tick, q_btc):
    g, k = CFG["gamma"], CFG["k"]
    T = CFG.get("T_ticks", 1)  # horizon in ticks; 1 = requote every tick
    r = mid - q_btc * g * sigma_per_tick**2 * mid**2 * T
    half = (1 / g) * math.log(1 + g / k) + 0.5 * g * sigma_per_tick**2 * mid**2 * T
    bid, ask = r - half, r + half
    # inventory-aware size: shrink as |q| -> q_max
    frac = max(0.0, 1 - abs(q_btc) / CFG["q_max_btc"])
    size = round(CFG["order_size_btc"] * frac, 6)
    return round(bid, 2), round(ask, 2), size

# ---------- execution sim: pessimistic cross-based fills ----------
def simulate_fills(bid, ask, size, book):
    fills = []
    best_ask = float(book["best_ask"]) if "best_ask" in book else float(book["asks"][0][0])
    best_bid = float(book["best_bid"]) if "best_bid" in book else float(book["bids"][0][0])
    ask_size = float(book.get("best_ask_size", book["asks"][0][1] if "asks" in book else 1))
    bid_size = float(book.get("best_bid_size", book["bids"][0][1] if "bids" in book else 1))
    # our sell quote fills if real best bid crosses up through it
    if size > 0 and best_bid >= ask:
        Y = size / max(bid_size, 1e-8)
        fills.append(("sell", ask, size if Y >= 1 else round(size * Y, 6)))
    # our buy quote fills if real best ask crosses down through it
    if size > 0 and best_ask <= bid:
        Y = size / max(ask_size, 1e-8)
        fills.append(("buy", bid, size if Y >= 1 else round(size * Y, 6)))
    return fills

def main():
    position = load_state("position.json", {"qty": 0.0, "cash": 0.0, "avg_cost": 0.0, "realized": 0.0})
    book_hist = load_state("book_hist.json", [])
    mid_hist = load_state("mid_hist.json", [])
    day = load_state("day_pnl.json", {"date": CFG["session_date"], "realized": 0.0})
    if day["date"] != datetime.now(timezone.utc).strftime("%Y-%m-%d"):
        day = {"date": datetime.now(timezone.utc).strftime("%Y-%m-%d"), "realized": 0.0}

    try:
        bid, ask, bid_sz, ask_sz, ts = poll_book()
        bid, ask = float(bid), float(ask)
        book = {"best_bid": bid, "best_ask": ask, "ts": ts,
                "best_bid_size": float(bid_sz),
                "best_ask_size": float(ask_sz)}
    except Exception as e:
        save_state("book_hist.json", book_hist)
        print(json.dumps({"tick": "poll_failed", "error": str(e)}))
        return

    mid = (bid + ask) / 2
    book_hist.append(book); mid_hist.append(mid)
    book_hist, mid_hist = book_hist[-200:], mid_hist[-200:]

    # rolling vol estimate
    if len(mid_hist) >= 10:
        rets = [math.log(mid_hist[i] / mid_hist[i-1]) for i in range(1, len(mid_hist))]
        mu = sum(rets) / len(rets)
        sigma = max((sum((x - mu) ** 2 for x in rets) / len(rets)) ** 0.5, 1e-9)
        base = load_state("vol_baseline.json", {"sigma": 0.0})
        if base["sigma"] == 0 and len(mid_hist) >= CFG["vol_lookback_ticks"] // 2:
            save_state("vol_baseline.json", {"sigma": sigma})

    block = risk_guard(book["ts"], mid_hist, position, day["realized"])
    result = {"ts": datetime.now(timezone.utc).isoformat(), "mid": mid}
    if block:
        result["blocked"] = block
        save_state("book_hist.json", book_hist); save_state("mid_hist.json", mid_hist)
        with open(P("journal.jsonl"), "a") as f:
            f.write(json.dumps({"mode": "PAPER", **result}) + "\n")
        print(json.dumps(result)); return

    sigma_tick = sigma if len(mid_hist) >= 10 else 5e-5
    qb, qa, size = quote(mid, sigma_tick, position["qty"])
    # sanity clamp: quotes must bracket our own view sensibly; if vol estimate is off
    # (e.g. fresh state file), the A-S half-spread can blow up — cap at 0.1% of mid.
    max_half = mid * 0.001
    if (qa - qb) / 2 > max_half:
        mid_r = (qb + qa) / 2
        qb, qa = round(mid_r - max_half, 2), round(mid_r + max_half, 2)
    result["quotes"] = {"bid": qb, "ask": qa, "size_btc": size, "spread": round(qa - qb, 2)}

    fills = simulate_fills(qb, qa, size, book)
    fee = CFG["fee_rate"]
    # sort so buys process first: a same-tick sell closing a fresh buy earns real spread P&L
    fills = sorted(fills, key=lambda f: 0 if f[0] == "buy" else 1)
    for side, px, qty in fills:
        if qty <= 0:
            continue
        if side == "buy":
            cost = px * qty * (1 + fee)
            position["avg_cost"] = ((position["qty"] * position["avg_cost"]) + cost) / (position["qty"] + qty) if position["qty"] + qty > 0 else px
            position["qty"] = round(position["qty"] + qty, 8); position["cash"] -= cost
            result.setdefault("fills", []).append({"side": side, "px": px, "qty": qty, "pnl": None})
        else:
            proceeds = px * qty * (1 - fee)
            pnl = (px * (1 - fee) - position["avg_cost"]) * qty if position["qty"] > 0 else 0.0
            position["qty"] = round(position["qty"] - qty, 8); position["cash"] += proceeds
            position["realized"] = round(position["realized"] + pnl, 4)
            day["realized"] = round(day["realized"] + pnl, 4)
            result.setdefault("fills", []).append({"side": side, "px": px, "qty": qty, "pnl": round(pnl, 4)})
    result["position_qty"] = position["qty"]
    result["day_realized"] = day["realized"]
    result["venue"] = CFG.get("venue", "coinbase")

    save_state("position.json", position); save_state("book_hist.json", book_hist)
    save_state("mid_hist.json", mid_hist); save_state("day_pnl.json", day)
    with open(P("journal.jsonl"), "a") as f:
        f.write(json.dumps({"mode": "PAPER", **result}) + "\n")
    print(json.dumps(result))

if __name__ == "__main__":
    main()
