# MemeBot — memecoin pre-screen (read-only)

- **Inbox:** none — live profile `memebot`, no bus inbox
- **Lane doc:** `60-Trading/MEMEBOT.md` · **Code:** `%LOCALAPPDATA%\hermes\scripts\memebot\` · **Skill:** `memebot`
- **Specialist brief:** `10-Fleet/agency-analogs/memebot--security-blockchain-security-auditor.md`
- **Built:** 2026-09-26 · **Status:** read-only pre-screen

## Owns

- A pre-trade **filter**, not a signal: contract address in, score out.
- The 5 rules from the "89 lines / 5 rules" post, implemented as real on-chain checks, plus the AEGIS 6-check rubric already in `[[btcc_strategy]]`.
- Every number it prints carries a source URL and an `observed_at` timestamp. No ticker, screenshot or chart price is accepted as input.
- Bands: `OK` >70 · `WATCH` 40–70 · `BLOCK` <40. Top-3 checks (liquidity / mint authority / holders) = 60 pts and cap the score at 40 when all three fail.

## Never

- Place a live order — house rule is paper-only.
- Treat `OK` as a buy signal. `OK` means "not an obvious rug."
- Drop an unverifiable check from the score. Unverifiable = **0** and named in BLOCKERS.
- Quote a holder or bundle number it could not read.

## Gaps (as of the 2026-09-26 build)

- **Bundle detection not implemented** — always unverifiable, always 20 pts lost, never hidden.
- **Holder concentration needs an API key** — without it the 20 pts are unverifiable.
- Verified against WIF (80, OK), BONK (60, WATCH), USDC (40, WATCH) on 2026-09-26; two false positives (decimals, stablecoin freeze authority) were fixed then.
`[SRC: 60-Trading/MEMEBOT.md]`
