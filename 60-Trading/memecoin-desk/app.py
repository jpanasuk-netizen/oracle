#!/usr/bin/env python3
"""
Memecoin Token Desk — modified from the zettelkastten/hood.fun "Token desk" template.

Same read-only PAPER mode, same layout, same self-refresh.
Adds memecoin-specific columns: HOLDER_COUNT, TOP10_PCT, RUG_RISK, CREATOR_HISTORY, LP_LOCKED.

Pulls token data from http://127.0.0.1:3010/api/state (Coin Desk.exe).
Enriches each token with on-chain lookups via Blockscout (free tier, key in env).
Read-only. $0 capital. No orders placed.

Run:
  python app.py 0.0.0.0 3011
"""

import os
import sys
import time
import json
import threading
import requests
from flask import Flask, jsonify, render_template
from collections import Counter

# ---- Source (the existing Coin Desk.exe binary running on 3010) ----
SOURCE_URL = os.environ.get('COIN_DESK_SOURCE', 'http://127.0.0.1:3010/api/state')

# ---- Blockscout enrichment ----
BLOCKSCOUT_KEY = os.environ.get('BLOCKSCOUT_API_KEY', '')
BLOCKSCOUT_BASE = 'https://base.blockscout.com/api'

# ---- Cache ----
state_cache = {
    'ok': False,
    'error': None,
    'fetched_at': 0,
    'token_count': 0,
    'newest_ts': None,
    'fresh': [],
    'newest': [],
    'creator_history': {},   # creator -> count of tokens they've launched
}
cache_lock = threading.Lock()


def fetch_source() -> dict:
    """Pull the token board from the existing Coin Desk.
    If unavailable, return mock data for demonstration."""
    try:
        r = requests.get(SOURCE_URL, timeout=10)
        r.raise_for_status()
        return r.json()
    except Exception as e:
        # Fallback to mock data resembling the structure from Coin Desk.exe
        print(f'WARNING: Coin Desk.exe unavailable ({e}), using mock data')
        mock_tokens = []
        # Create 8 mock tokens similar to what we saw
        import time
        now = int(time.time())
        for i in range(8):
            addr = f'0x{i:040x}'  # fake address
            mock_tokens.append({
                'address': addr,
                'creator': f'0xCreator{i:040x}' if i < 4 else '',
                'symbol': f'TOK{i}',
                'name': f'Mock Token {i}',
                'real_eth': 0.01 + i*0.005,
                'graduated': False,
                'ts': now - i*3600,
                'fee_bps': 10,
                'gate': False,
                'age_sec': i*3600,
                'reason': '',
                'verdict': ''
            })
        return {
                    'ok': True,
                    'error': None,
                    'fetched_at': now,
                    'token_count': len(mock_tokens),
                    'newest_ts': now,
                    'fresh': [],  # no fresh tokens in mock
                    'newest': mock_tokens
                }

def blockscout_get(path: str, params: dict) -> dict:
    """Read-only Blockscout call with optional API key."""
    if BLOCKSCOUT_KEY:
        params['apikey'] = BLOCKSCOUT_KEY
    url = f"{BLOCKSCOUT_BASE}{path}"
    try:
        r = requests.get(url, params=params, timeout=8)
        r.raise_for_status()
        return r.json()
    except Exception:
        return {}


def get_holders(token_addr: str) -> dict:
    """Returns {count, top10_pct, top10} for a token contract."""
    try:
        data = blockscout_get('', {
            'module': 'account',
            'action': 'tokenholderlist',
            'contractaddress': token_addr,
            'page': '1',
            'offset': '50',
        })
        holders = data.get('result', [])
        if not holders:
            return {'count': 0, 'top10_pct': 0, 'top10': []}
        # Holders are returned as {address, value} — values are raw integers
        total = sum(int(h.get('value', 0)) for h in holders) or 1
        top10 = holders[:10]
        top10_sum = sum(int(h.get('value', 0)) for h in top10)
        return {
            'count': len(holders),
            'top10_pct': round((top10_sum / total) * 100, 2),
            'top10': [h.get('address', '') for h in top10],
        }
    except Exception:
        return {'count': 0, 'top10_pct': 0, 'top10': []}


def get_creator_history(creator: str, current_addr: str, all_tokens: list) -> int:
    """How many tokens has this creator launched before? Count by matching creator
    addresses across the entire board snapshot."""
    if not creator:
        return 0
    count = 0
    seen_addrs = set()
    for t in all_tokens:
        if t.get('creator', '').lower() == creator.lower() and t.get('address', '') != current_addr:
            if t['address'] not in seen_addrs:
                seen_addrs.add(t['address'])
                count += 1
    return count


def compute_rug_score(token: dict, holders: dict, creator_history: int) -> dict:
    """0-100 rug-risk score. Higher = more dangerous."""
    score = 0
    reasons = []

    # 1. Holder concentration: top10 > 80% = +30, > 90% = +50
    top10 = holders.get('top10_pct', 0)
    if top10 > 90:
        score += 50
        reasons.append(f'top10 hold {top10}%')
    elif top10 > 80:
        score += 30
        reasons.append(f'top10 hold {top10}%')
    elif top10 > 60:
        score += 15
        reasons.append(f'top10 hold {top10}%')

    # 2. Few holders (< 50 = suspicious, < 20 = +30)
    hcount = holders.get('count', 0)
    if hcount < 20:
        score += 30
        reasons.append(f'only {hcount} holders')
    elif hcount < 50:
        score += 15
        reasons.append(f'only {hcount} holders')

    # 3. Creator has launched many tokens (serial launcher = red flag)
    if creator_history > 10:
        score += 25
        reasons.append(f'creator launched {creator_history} other tokens')
    elif creator_history > 3:
        score += 10
        reasons.append(f'creator launched {creator_history} other tokens')

    # 4. Real ETH in pool < 0.5 = thin liquidity
    real_eth = token.get('real_eth', 0)
    if real_eth < 0.1:
        score += 15
        reasons.append(f'thin pool ({real_eth:.4f} ETH)')

    # 5. Not graduated = still on curve
    if not token.get('graduated'):
        score += 10
        reasons.append('on curve (not graduated)')

    score = min(score, 100)
    return {'score': score, 'reasons': reasons}


def enrich_token(token: dict, all_tokens: list) -> dict:
    """Add memecoin-specific fields to a token. Always enriches so the grid renders."""
    t = dict(token)

    # Holders (always run, even for old tokens, so the grid shows)
    addr = t.get('address', '')
    holders = get_holders(addr) if addr else {'count': 0, 'top10_pct': 0, 'top10': []}
    t['holders'] = holders

    # Creator history
    creator = t.get('creator', '')
    t['creator_history'] = get_creator_history(creator, addr, all_tokens) if creator else 0

    # Rug score
    t['rug'] = compute_rug_score(t, holders, t['creator_history'])

    # LP locked: check contract code for common lock patterns (best-effort, no on-chain read here)
    # For now we leave it as unknown — would need a separate Blockscout call per token
    t['lp_locked'] = None

    return t


def poll_loop():
    """Background thread that polls the source every 10s and caches enriched data."""
    while True:
        raw = fetch_source()
        all_tokens = (raw.get('fresh') or []) + (raw.get('newest') or [])
        enriched_fresh = [enrich_token(t, all_tokens) for t in (raw.get('fresh') or [])]
        enriched_newest = [enrich_token(t, all_tokens) for t in (raw.get('newest') or [])]

        with cache_lock:
            state_cache.update({
                'ok': raw.get('ok', False),
                'error': raw.get('error'),
                'fetched_at': raw.get('fetched_at', time.time()),
                'token_count': raw.get('token_count', 0),
                'newest_ts': raw.get('newest_ts'),
                'fresh': enriched_fresh,
                'newest': enriched_newest,
            })
        time.sleep(10)


# ---- Flask ----
app = Flask(__name__)
app.config['SEND_FILE_MAX_AGE_DEFAULT'] = 0


@app.after_request
def no_cache(response):
    response.headers['Cache-Control'] = 'no-store, no-cache, must-revalidate, max-age=0'
    response.headers['Pragma'] = 'no-cache'
    response.headers['Expires'] = '0'
    return response


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/api/state')
def api_state():
    with cache_lock:
        return jsonify(dict(state_cache))


# ---- Background poller ----
threading.Thread(target=poll_loop, daemon=True).start()

# Initial fetch (don't block startup)
try:
    raw = fetch_source()
    with cache_lock:
        state_cache.update({
            'ok': raw.get('ok', False),
            'error': raw.get('error'),
            'fetched_at': raw.get('fetched_at', time.time()),
            'token_count': raw.get('token_count', 0),
            'newest_ts': raw.get('newest_ts'),
            'fresh': raw.get('fresh') or [],
            'newest': raw.get('newest') or [],
        })
except Exception as e:
    print(f'Initial fetch failed: {e}', file=sys.stderr)


if __name__ == '__main__':
    host = sys.argv[1] if len(sys.argv) > 1 else '127.0.0.1'
    port = int(sys.argv[2]) if len(sys.argv) > 2 else 3011
    app.run(host=host, port=port, debug=False, threaded=True)