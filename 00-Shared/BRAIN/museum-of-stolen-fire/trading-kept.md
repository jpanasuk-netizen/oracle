---
title: "Room III-A - Trading Paper (kept)"
type: museum-room
room: trading-kept
updated: 2026-12-03
tags: [museum, trading-kept]
---

# Room III-A - Trading Paper (kept)

[[Museum of Stolen Fire|<- index]] - 18 cards

## L6 - RuujSs Alpha Engine (BUILDING)

- **Status:** steal
- **Steal:** Article: “How to Use Loop and Graph Engineering to Build an Alpha Engine (The Complete Build)”
- **Do not:** Jeremy gates send/spend/publish. No invented $.
- **Plug:** Pipe A MoneyBot · paper only
- **Next:** Grok Build implements WSL paper scaffold from these docs CODE in flight (Grok Build 2026-09-05) - Path: C:\Users\jpana\Documents\HermesTools\alpha-engine - Spec: Leo/BTCC 1-pager + btcc.discovery.v0 - Mode: paper-only; smoke run-paper; CC Leo on Done…

## L12 - QuantScience / Microsoft Qlib (SMOKE GREEN)

- **Status:** steal
- **Steal:** Qlib smoke green — paper research only; LIVE and Online Serving stay off.
- **Learn:** Microsoft Qlib smoke green (paper-only). Research/backtest lab; LIVE off; Online Serving not wired. Synthetic offline OK when no pyqlib wheel.
- **Do not:** Enable Online Serving; go LIVE without Jeremy ticket; invent backtest PnL as income.
- **Plug:** Pipe A MoneyBot / btcc-alpha-engine · QLIB-SMOKE-PROOF.md
- **Next:** Optional real pyqlib on WSL; feed Sharpe/drawdown into Research evidence.

## L13 - QuantBeckman Diary of a Quant / Notebook I

- **Status:** steal
- **Steal:** research-design TOC > tipster post; validation math beats more indicators
- **Do not:** subscribe-as-strategy; clone ML chapter titles into live 500x; invent we “have Ledoit-Wolf”
- **Plug:** Pipe A MoneyBot · paper only

## L14 - zostaff Rug Detector on Skydive

- **Status:** steal
- **Steal:** role-split watchers → discovery-emit / paper FLAG — not a parallel live bot - Do-not: Pump.fun snipes, wallet…
- **Learn:** role-split watchers → discovery-emit / paper FLAG — not a parallel live bot - Do-not: Pump.fun snipes, wallet keys, new seats, invent ROAS from rugs - Plug: annotated /workspace/btcc-alpha-engine/DISCOVERY-SIGNAL-INTERFACE.md watcher role map - Next: park execute; keep using existing board + paper loop
- **Do not:** Pump.fun snipes, wallet keys, new seats, invent ROAS from rugs - Plug: annotated /workspace/btcc-alpha-engine/DISCOVERY-SIGNAL-INTERFACE.md watcher role map - Next: park execute; keep using existing board + paper loop
- **Plug:** Pipe A MoneyBot · paper only
- **Next:** park execute; keep using existing board + paper loop

## L15 - S0NIA Claude trading-bot video

- **Status:** park
- **Steal:** Status: PARK execute · KEEP process lesson (Leo 2026-09-05)
- **Do not:** clone Pine/TV bot, live auto-exec, new Grok seats, invent his leaderboard $ as ours
- **Plug:** Pipe A MoneyBot · paper only

## L16 - Polymarket BTC 5m late-window (PAPER RULE)

- **Status:** park / dollar-park
- **Steal:** Source FOMO: https://x.com/igusai/status/2096304130004246539
- **Do not:** Park FOMO / invented $. Jeremy gates send/spend/publish.
- **Plug:** Pipe A MoneyBot · paper only
- **Source $ claims (not ours):** $70

## L17 - Mark Douglas psych lecture (paramuhendisim)

- **Status:** park
- **Steal:** Status: KEEP hygiene / PARK execute — ~2h Douglas “mind over market” (Turkish FOMO wrap)
- **Do not:** live install, new seats, “weekend watch = edge”
- **Plug:** Pipe A MoneyBot · paper only

## L23 - igusai BTC 5-min Polymarket bot FOMO → paper timing

- **Status:** park / dollar-park
- **Steal:** OSS bot + light Claude cleanup; edge from late-round BTC direction after move is mostly done.
- **Do not:** Park FOMO / invented $. Jeremy gates send/spend/publish.
- **Plug:** Pipe A MoneyBot · paper only
- **Source $ claims (not ours):** $13k

## L50 - jarrodwatts/jev-trader e3dfeca spike strategy

- **Status:** steal / desk
- **Steal:** Wait for a sharp move (0.5%/1m or 0.8%/3m); Jev goes long/short/stay-out. Shadow fade+follow on the same exits.
- **Learn:** Impulse first, judgment second. Code fires the trigger; Jev only chooses after the spike. Shadows (fade vs follow) prove whether the model adds anything. Dry-run only until the paper graph is honest. Source: https://github.com/jarrodwatts/jev-trader/commit/e3dfecacf823ff619ff955b7ba21e5eae9140752
- **Do not:** No live size until paper + shadows are logged. Do not treat their XRP stats as house PnL. Do not ask Jev to pick a quiet tape.
- **Plug:** Kalshi 15m desk: optional spike gate + CUSTOMER_SELL + jev_foresight. Pair chase / real-edge gates.
- **Next:** Keep data/spike.jsonl; compare Jev vs fade/follow weekly before raising size.

## L51 - Kalshi crypto deposit rail (Zero Hash)

- **Status:** steal
- **Steal:** US crypto deposits via Zero Hash — asset+network, QR/address, ~30 min to cash. Crypto withdraw needs a prior crypto deposit.
- **Learn:** Kalshi is not ACH-only. Always verify asset+network before send; keep the tx hash. Intra-exchange shard transfers lag the POST — poll, don't trust the first balance. Source: https://help.kalshi.com/en/articles/13823799-crypto-deposits
- **Do not:** Do not send on the wrong network. Do not invent credit from unconfirmed deposits. Do not log private keys / PEM.
- **Plug:** Funding path: burner → Kalshi crypto deposit → cash. Desk ensure_shard_funds must poll until dest shard lands.
- **Next:** Add funds → Crypto in UI; log tx hash in vault; never paste keys.

## L56 - Real-edge + chase gates (pay less than Jev's fair)

- **Status:** steal / desk
- **Steal:** Three NO losses = same bug: buy after the dump at ask > model conf. Entry must sit under conf − cushion; skip after Δ already ±25 unless conf ≥ 0.75.
- **Learn:** If Jev says 0.58 and the ask is 0.72 you are tipping, not trading edge. entry_ceil alone still lets you overpay. Chase + edge gates on BOTH paths (recover + standard). Local: jev-15m-kalshi-bot spin.py SKIP_NO_EDGE / SKIP_CHASE.
- **Do not:** Do not buy the third bounce of a dump. Do not disable the cushion for one setup. Do not martingale the chase.
- **Plug:** jev-15m-kalshi-bot spin.py + risk_gate. Pair jev_foresight.
- **Next:** When SKIP_NO_EDGE fires, that is the system working.

## L57 - Jev foresight battery — see the rest of the window

- **Status:** steal / desk
- **Steal:** Ask Jev path questions, not just YES/NO: next impulse UP/DOWN/QUIET, will_bounce, settle HOLD/GIVE_BACK/EVEN.
- **Learn:** Settlement is one tick; remaining minutes are a path. Typed battery carries foresight; risk gate blocks YES when Jev forecasts DOWN ≥0.55 and vice versa. GIVE_BACK + bounce ≥0.65 also blocks. Layer1 fallback is weaker — label it.
- **Do not:** Do not treat foresight as certainty. Do not drop the settlement question. Do not invent numeric targets.
- **Plug:** jev_layer.py questions + risk_gate jev_foresight.
- **Next:** Log forecast vs outcome; retire the rule if it never blocks a loser.

## L58 - TypeSafe 402 + jev-latest catalog hygiene

- **Status:** steal / desk
- **Steal:** Jev looked stuck because credits hit 402 — layer1 only. Catalog dropped jev-1.13.0 for jev-latest/preview.
- **Learn:** When judge_src is layer1 for long stretches, check billing before rewriting strategy. Keep a fallback provider (fcc/vyce). 402 is not a model bug. Docs: https://console.typesafe.ai/settings/billing
- **Do not:** Do not trade live on layer1-only SKIP spam. Do not assume the desk is broken when credits are empty.
- **Plug:** Kalshi desk + any TypeSafe seat. Health: judge_src in /api/state.
- **Next:** Auto-reload TypeSafe; alert when ts_err contains 402.

## L59 - Coin Desk — paper token-launch desk (hood.fun)

- **Status:** steal
- **Steal:** gate() always execute:false / approved:false / max_loss_usd:0. PASS/WATCH is a note, not a buy.
- **Learn:** PyInstaller desk on :3010 polls public board every 45s. Sibling memecoin-desk Flask on :3011 pulls /api/state. Trenchnet integration is investigation-only. Paper gate in code beats a README promise.
- **Do not:** No wallet keys. No live buys. Do not treat PASS as a fire signal.
- **Plug:** Trading-kept / Path E. Pair Trenchnet observe-only. Local plan: ultimate-quant/sources/trenchnet/docs/COIN_DESK_INTEGRATION_PLAN.md
- **Next:** Keep execute:false; live path needs a new arm + Jeremy ticket.

## L60 - Trenchnet LIVE disarmed + house port map

- **Status:** steal / desk
- **Steal:** Paper-first Solana roster desk. LIVE disarmed by default. Bind :8791 after leaving :8788 to Muse.
- **Learn:** Burner wallet + Helius/Birdeye observe/backtest until measured edge. Port collisions killed tools — write the map down. Keys never in git. Local: Documents/HermesTools/trenchnet/README.md + LIVE-RUNBOOK.md
- **Do not:** No main-wallet seeds. No LIVE arm without Jeremy confirm. Do not fight Muse/Connecture for ports.
- **Plug:** LIVE-RUNBOOK · RECEIPT.md · Coin Desk plan (investigation only).
- **Next:** Leave disarmed; paper scores before any arm ticket.

## L62 - CUSTOMER_SELL watcher — notice the human exit

- **Status:** steal / desk
- **Steal:** If the user sells in the app, log customer sell + price + total loss — and do not fake it when the positions API is silent.
- **Learn:** Human exits need first-class ledger rows or the scoreboard lies. Rules: window still open, fill ≥90s old, positions row exists OR realized PnL present. Missing API row ≠ sold. Local: spin.record_customer_sells.
- **Do not:** Do not mark full stake lost when realized is None. Do not spam CUSTOMER_SELL on every empty poll.
- **Plug:** kalshi_live.fetch_positions + ledger result=CUSTOMER_SELL.
- **Next:** Backfill exit_price when realized PnL arrives.

## L67 - w1nklerr Pons agent village (game = live config)

- **Status:** steal / desk / dollar-park
- **Steal:** Stats in a game literally compile into pollInterval / thinkingBudget / positionSize. One codebase, MODE=live flips to real brain.
- **Learn:** UPGRADING AN AGENT = editing live config through a UI. Hard rules: errors resolve to SKIP; size capped after the model answers; temperature 0. Deterministic backtest seed makes leaderboards mean something. Source: https://x.com/w1nklerr/status/2096964317107077567 · https://github.com/w1nklerr
- **Do not:** Do not treat $10–$439/day burn as our budget. Do not live-trade Pons memecoins. Do not clone their leaderboard claims as house PnL.
- **Plug:** Trading-kept design notes: default-to-SKIP + size cap already match house gates. Optional: config-as-UI pattern for Path E desks.
- **Next:** Keep as reference. No install.
- **Source $ claims (not ours):** $10, $439/day, $400, $7700

## L72 - Kalshi crypto withdraw + link wallet

- **Status:** steal
- **Steal:** Crypto withdraw needs a prior crypto deposit; US transfers via Zero Hash; keep tx hash.
- **Learn:** Link a crypto wallet flow: personal wallet ready → pick asset/network → QR or address → verify. Withdraw docs: https://help.kalshi.com/en/articles/13823804-crypto-withdrawals · link wallet: https://help.kalshi.com/en/articles/13823794-link-a-crypto-wallet
- **Do not:** Do not withdraw to an unverified address. Do not skip the prior-deposit rule.
- **Plug:** Pair L51 deposit card. Funding runbook for desk.
- **Next:** If we ever withdraw, test small first; log hash.

