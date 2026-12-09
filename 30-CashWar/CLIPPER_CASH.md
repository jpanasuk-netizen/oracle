# CLIPPER CASH — MoneyBot clipper cash (Cash-War Context)

**Source:** mybitstar numbers in hand
**Cost:** $0 (open-source + Gemini free + local Whisper)
**Revenue:** $300/order, 1500/day at 5, retainer 2000–5000/mo/account

---

## 1) Unit math table

| Metric | Value |
|---|---|
| Per-order net (at $0 cost) | **$300** |
| 5 orders / day | **$1,500 / day** |
| Retainer bands / mo per account | $2,000 | $3,000 | $5,000 |
| 0-client case (no retainer) | **$0** |

**Key invariant:** per-order net = $300 at $0 cost. All downstream variants scale from this base.

---

## 2) Pipe verdict

**VERDICT: NEW PIPE NEEDS JEREMY YES.**

- Three approved pipes only: (A) free-money, (B) CONNECT $99.99 via ProposalCloser draft-only, (C) Ret Paladin + GFM.
- Any new clipper pipe is NOT pre-approved. Do not run without Jeremy sign-off.
- Rule: no spend/signup without Jeremy yes.

---

## 3) $0 validation (clip own back-catalogue first)

1. **Clip own back-catalogue ($0):** extract existing MoneyBot clips from prior runs; verify net math holds on the real data before any new pipe.
2. **Unit-slice test:** run the per-order math on the back-catalogue — confirm $300 net @ $0 cost; flag any deviation.
3. **Retainer-band check:** map clipped orders to the 2000 / 3000 / 5000 mo bands; confirm no overlap leak.
4. **0-client case:** if the back-catalogue has zero new clients, the $0 cost assumption is validated — no new spend needed to start.

**Verdict status:** PASS only if back-catalogue unit math checks out at $300/net, $0 cost. Otherwise: halt, re-clip, re-verify.

---

## Math lines (verbatim)

```
per-order net = 300 - 0 = 300
5 per day = 1500
retainer bands = [2000, 3000, 5000]
0-client case = 0
```