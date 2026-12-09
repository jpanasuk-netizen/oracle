# THE MACHINE ROOM — BATCH 2 / SCRIPT 1
Primary title: **How FTX's $8 Billion Hole Actually Worked**
Format: Documentary (Copymanuel #2) · edge-TTS deep narrator · 16:9 · PIL diagrams every ~30s
Lane: money-mechanics collapse story (adjacent to V1 Archegos)
Status: FULL NARRATION — not an outline. Jeremy gates render/publish.

## Title options
1. How FTX's $8 Billion Hole Actually Worked
2. The $8 Billion They Hid Behind a Fake Customer
3. Why a $32 Billion Company Had Nothing in the Vault

**Recommended:** 1 — DailyYTNiches "How X Actually Works." 2 is the curiosity-loop title. 3 is the big-number / valuation hook.

## 5-second hook
They hid an eight-billion-dollar hole behind a fake customer's name.

---

## Narration

They hid an eight-billion-dollar hole behind a fake customer's name. Not a product. Not a subsidiary. A fake customer — inside a company Wall Street had just valued at thirty-two billion dollars. By the end of this video you'll know the mechanism that let a hedge fund drain an exchange, the database switch that made it possible inside the software, and why the man who cleaned up Enron said this was worse. The name of that fake customer is the last piece. Keep it.

[VISUAL: gold $32B valuation card with an $8B black circle punched through; small caption under the hole: "IT HAS A NAME"]

Two companies. FTX was a cryptocurrency exchange — customers deposited dollars and coins and expected them to sit there, the way cash sits at a brokerage. Alameda Research was a hedge fund. Same founder: Sam Bankman-Fried. Same inner circle. On paper they were separate. In the code, they were not.

[VISUAL: two boxes — FTX EXCHANGE / ALAMEDA HEDGE FUND — dashed line "SEPARATE ON PAPER", solid gold arrow "SAME FOUNDER"]


[VISUAL: timeline bar — Jan 2022 "$400M at $32B" → Nov 11 2022 "CHAPTER 11"]

Here is the part that should stop you. An exchange is a vault with a ledger. Your deposit is a liability — FTX owes you that money — and it is supposed to be matched by an asset sitting in a wallet or a bank. If the vault is honest, assets equal customer balances. If one account can withdraw from the vault without reducing its own balance, the ledger still looks fine while the money is already gone. That is the entire fraud. Everything else is costume.

[VISUAL: vault diagram — left stack "CUSTOMER DEPOSITS" equals right stack "ASSETS"; then right stack shrinks, left stays; gap labeled "THE HOLE"]

The costume was a single database column. In July 2019, months after FTX launched, a code change added a setting called allow_negative. Turned on for an account, it meant that account could go below zero and keep withdrawing. FTX co-founder Gary Wang told a jury the feature was switched on for Alameda the same day it was written — and that ordinary customers did not get it. Bankman-Fried had told him to make sure Alameda was never liquidated on FTX. The software obeyed.

[VISUAL: database-table mock — column "allow_negative" checked only on row ALAMEDA; other customer rows unchecked; caption "ONE ACCOUNT, NO FLOOR"]

Alameda could withdraw funds it did not have. Wang testified that this meant withdrawals even when the balance was below zero, with no limit on how much could leave. There was no automatic liquidation, no margin call that would stop the drain. To every other user, FTX looked like an exchange with rules. To Alameda, it was an open pipe into customer deposits.

[VISUAL: pipe diagram — CUSTOMER WALLETS → open gold pipe → ALAMEDA; valve labeled "allow_negative = ON"]

That is how you grow a hole you cannot see from the outside. Through 2021 and into 2022, Alameda used the pipe. Some of the money went to trades. Some went to venture bets, political donations, real estate, stadium naming rights. Nishad Singh — FTX's director of engineering, who later pleaded guilty — testified that by June 2022, Alameda had a deficit of about two-point-seven billion dollars on the platform itself, and owed about eight billion dollars in user funds it no longer had. Add them and the hole sat in the neighborhood of eleven billion.

[VISUAL: tally board — ALAMEDA PLATFORM DEFICIT $2.7B + USER FUNDS OWED $8B → ~$11B HOLE]


[VISUAL: two-column ledger — ASSETS vs LIABILITIES appearing to match; one row greyed out as "SHAM ACCOUNT $8.9B" without the nickname]

The outside world got a crack on November 2nd, 2022. CoinDesk published a leaked Alameda balance sheet dated June 30. Assets: fourteen-point-six billion. The single biggest item was not cash, not bitcoin. It was FTT — the token FTX itself had issued. Three-point-six-six billion unlocked, plus another two-point-one-six billion posted as collateral. Alameda's foundation was a coin its sister company had invented. The liabilities were dominated by about seven-point-four billion in loans.

[VISUAL: stacked bar of Alameda assets — FTT unlocked $3.66B + FTT collateral $2.16B in gold; other assets in grey; caption "SISTER-COMPANY TOKEN"]

Four days later, Binance's CEO said he would sell FTT. A run started. On November 7th, Bankman-Fried tweeted that FTX was fine, assets were fine. Wang later testified that the night before, he had learned about the sham account — the eight-billion-dollar hole — and that withdrawals were slow because there were no stablecoins left to pay. On November 8th Binance signed a letter of intent to buy FTX. On November 9th it walked away. On November 11th, FTX filed for Chapter 11.


John J. Ray III took over. He had cleaned up Enron. In his first-day declaration to the Delaware court he wrote that never in his career had he seen such a complete failure of corporate controls and such a complete absence of trustworthy financial information. Forty years in the wreckage business. He called this one unprecedented.

[VISUAL: quote card — JOHN J. RAY III / "Never in my career…" / small tag ENRON → FTX]


[VISUAL: scoreboard — CUSTOMER LIABILITY $8.7B / FIAT+STABLE MISUSED $6.4B+ / ALAMEDA TAKE $9.2B+]

A jury convicted Bankman-Fried on November 2nd, 2023 — one year to the day after the CoinDesk leak — on seven counts of fraud and conspiracy. On March 28th, 2024, Judge Lewis Kaplan sentenced him to twenty-five years in prison and more than eleven billion dollars in forfeiture. Kaplan found customers lost about eight billion, equity investors about one-point-seven billion, Alameda lenders about one-point-three billion.

[VISUAL: verdict card — 7 COUNTS / 25 YEARS / $11B+ FORFEITURE / three bars: customers $8B · investors $1.7B · lenders $1.3B]

Then a twist that looks, from a distance, like a happy ending. The estate recovered assets. Crypto prices rose. In October 2024 a bankruptcy judge approved a plan to repay customers using up to sixteen-point-five billion recovered. Most customers — those with fifty thousand dollars or less, about ninety-eight percent of them — were slated to receive at least one hundred eighteen percent of their November 2022 account value, in cash. Kaplan had already rejected the idea that repayment should shrink the crime. A thief who takes the loot to Las Vegas and wins, he said, does not get a discount for paying it back.

[VISUAL: two bars — CLAIM AT NOV 2022 vs CASH PAYOUT 118%; stamp "REPAYMENT ≠ INNOCENCE"]

Now the name. Internally they did not call it a hole. They called it their Korean friend's account. The account showed that this "friend" owed the exchange about eight-point-nine billion dollars. There was no Korean friend. There was a nickname for missing money. That is how an eight-billion-dollar hole hides in a spreadsheet: you give it a login, and a name that sounds like a customer.

[VISUAL: fake account card — "KOREAN FRIEND" / $8.9B PAYABLE; red stamp "SHAM ACCOUNT — NO SUCH PERSON"]

So what does the machine teach?

One: a vault is only a vault if nobody has a key the ledger cannot see. allow_negative was not a trading feature. It was a hole with a switch. If your money sits somewhere that can turn off the rules for one account, you do not have a deposit. You have a loan you never agreed to make.

[VISUAL: key/switch card — gold toggle "allow_negative" over a vault icon]

Two: naming the hole is how you live with it. "Korean friend" is not a punchline. It is the accounting trick that lets smart people look at a broken ledger and keep raising money. Whenever a number is too ugly to put on the main line, look for the nickname.

[VISUAL: ghost account "KOREAN FRIEND $8.9B" fading into a simple label "HOLE"]

Three: recovery is not the same as safety. Customers getting paid back is good. It does not mean the vault worked. It means prices moved and lawyers hunted. The people who were never at the table — a teachers' pension among the late-stage investors, the depositors who needed the money in November 2022 — paid in time, and in the crypto they no longer held.

[VISUAL: three-column lesson card — VAULT / NICKNAME / RECOVERY ≠ SAFETY]

I'm the Machine Room. We take the numbers behind the world's biggest money stories and we show you the gears. Next on this channel: the nine-hundred-million-dollar movie a studio swore lost money — Hollywood accounting, and why a hit film can show a loss on purpose. Subscribe so you catch it. Until then: if the vault has a special account, it is not a vault. Salute.

---

## SOURCES
- FTX Series C: $400M at $32B valuation, Jan 31 2022 (Forbes; Decrypt; PitchBook). Investors named in those reports include Temasek, Paradigm, Ontario Teachers' Pension Plan, SoftBank Vision Fund 2.
- allow_negative: Gary Wang SDNY trial testimony, Oct 2023 (code change ~July 31 2019; feature on for Alameda same day; ordinary customers did not have it; unlimited withdrawals below zero). CourtListener transcript gov.uscourts.nysd.590940.352.0.pdf.
- June 2022 hole: Nishad Singh trial testimony — Alameda ~$2.7B platform deficit + ~$8B user funds owed (TechCrunch 2023-10-16 reporting of testimony).
- "Korean friend" / $8.9B sham account / Aug 2022 knowledge: FTX debtors' report, John J. Ray III, June 26 2023 (Case 22-11068-JTD, Doc 1704-1) — FTX.com owed customers ~$8.7B as of petition date; >$6.4B fiat/stablecoin misappropriated.
- WSJ 2023-03-02: FTX presentation — $8.9B customer-fund deficit; Alameda borrowed $9.3B from customer accounts; $11.6B customer balances vs $2.7B identified customer assets (petition-date prices).
- CoinDesk 2022-11-02: leaked Alameda BS as of June 30 — $14.6B assets; $3.66B unlocked FTT; $2.16B FTT collateral; ~$8B liabilities of which $7.4B loans.
- Collapse week: CoinDesk Nov 2 → CZ FTT-sale statement Nov 6 → SBF "FTX is fine" Nov 7 → Binance LOI Nov 8 → walk-away Nov 9 → Chapter 11 Nov 11 2022.
- John J. Ray III first-day declaration, Nov 17 2022 (D. Del.): "Never in my career have I seen such a complete failure of corporate controls and such a complete absence of trustworthy financial information as occurred here."
- DOJ SDNY 2024-03-28: SBF sentenced to 25 years; forfeiture over $11B. Judge Kaplan: customers ~$8B, investors ~$1.7B, Alameda lenders ~$1.3B. Conviction Nov 2 2023, seven counts.
- Reuters 2024-10-08 / AP 2024-05-08: plan confirmed Oct 7 2024; up to $16.5B available; 98% of customers (claims ≤$50k) at least 118% of Nov 2022 account value.
- Kaplan "Las Vegas" line: reported at sentencing (The Verge / Bloomberg).
- Stadium / political / real-estate spend: Singh testimony as reported by TechCrunch 2023-10-16 (do not itemize dollar amounts beyond what testimony sourced).
