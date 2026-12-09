
# BLOCKSCOUT API — btcc data layer (2026-09-06)

Source: TheMaran tip. Key: stored in btcc .env as BLOCKSCOUT_API_KEY (secret — never in prompts/notes/memory).

## Tier (free)
- 100k credits/day, 5 requests/sec, most endpoints ~20 credits → ~5,000 calls/day
- CATCH: eth_getLogs + txlistinternal capped at 1,000 records per call — design queries in small block ranges
- Key shown once; if lost, regenerate at dev.blockscout.com

## What btcc uses it for (READ-ONLY, feeds the pre-chart gate)
1. **Funder trace** (papa_couch gate): GET /addresses/{wallet}/transactions → map first-buyer funding chains, detect shared funders / deployer proximity
2. **Top-holder %** via token holders endpoints on token addresses
3. **Pool/liquidity events** via tx history on pair addresses
4. BTC-adjacent: this covers EVM chains (base = Robinhood Chain, id 1); BTC itself stays on CoinGecko/mempool.space (no key needed)

## Rate-limit discipline
- 5 rps hard cap → batch sleeps (0.25s between calls) in any script
- ~5k calls/day budget → a full 20-buyer funder trace = ~21 calls; 100 tokens/day traceable without denting the budget
- 1k-record cap → paginate with next_page_params (returned in every response)

## NOT for
- No trading execution, no bot framework, no RPC nodes — data reading only (house rule)
