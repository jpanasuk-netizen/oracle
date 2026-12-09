
# parlex_exe — Bayes updating for prediction markets → btcc intel (2026-09-06)

Source: x.com/parlex_exe/status/2082128175987855520 (older post, high quality)
Claim "~$65k monthly" UNVERIFIED. The math itself is standard and real.

## The core framework
**Price = probability.** A 38¢ contract = crowd's 38% belief. Your job is not predicting the future — it's computing where the price SHOULD be after news, and acting in the gap before the crowd finishes the same math.

**Bayes in odds form** (the desk version):
- posterior odds = prior odds × likelihood ratio (Bayes factor)
- prior = the current market price (never invent one)
- likelihood ratio = P(E|H) / P(E|¬H) — how much more the news fits the world where the outcome happens
- LR=1 → noise, move nothing. LR=3 on a 30¢ market → posterior 56¢ → 26-pt edge
- Log-odds form: evidence ADDS across independent news (Bletchley Park's deciban method — Turing/I.J. Good)

## The four trading rules
1. Market price = prior. Never substitute gut.
2. Price the evidence, not the emotion. Most news is weaker than it feels (LR near 1).
3. Update, compare, trade only a real gap (after fees). The formula mostly says SIT STILL.
4. Edge decays as the crowd reprices — the window IS the edge.

## The three failure modes (kills people)
1. **Double-counting** — news already in the price has LR=1, not 3
2. **Correlated headlines ≠ independent evidence** — five outlets echoing one leak = ONE fact, count it once
3. **Garbage likelihoods in = confident garbage out** — calibrate honestly or the precision works against you

## House mapping (paper-only, fully compatible)
- This is EXACTLY the btcc confluence doctrine formalized: fib/golden-pocket confluence = likelihood ratios; watchlist entries = prior; the journal = the log-odds ledger. The 9-source batch was evidence accumulation.
- Maps cleanly to MM_BOT_PAPER_SPEC: the "execution simulator" for prediction markets would be a Bayes-updater — prior from the book, LR per headline, posterior vs price, trade only gap > fee threshold.
- The 3 failure modes = the watchlist's reject conditions: double-counting = the duplicate-source trap; correlated headlines = the same-event-different-outlet trap; calibration = our "no invented numbers" rule is literally likelihood calibration.
- PAPER-ONLY stays: prediction-market execution = real-money gambling on Polymarket-class platforms (kill-list). The FRAMEWORK is journal math, not a live bot.

## Sources he cites (free)
- Bayes & Price 1763 (original essay) · I.J. Good 1950 (odds form) · McGrayne "The Theory That Would Not Die" (history)
