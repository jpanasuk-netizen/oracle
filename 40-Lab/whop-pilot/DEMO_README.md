# Whop Pilot Demo — Cedar Ridge Generator Services

**Status: BUILD ONLY. Product is DRAFT/hidden. Nothing published, nothing sent, no outreach.**

## What this is
End-to-end pilot demo for selling generator-operator services (install + maintenance plans) through Whop checkout, styled after generator-sizer.com.

- **Fictional operator:** Cedar Ridge Generator Services, Eau Claire, WI (fictional name; pricing modeled on real western-WI market rates).
- **Demo page:** `cedar-ridge-demo.html` + `assets/styles.css` (generator-sizer dark theme: #0d1117 bg, #f78166 accent).
- **Market pricing used:** 22kW standby install $6,000–$8,000 (equipment $4–7k + gas piping + electrical/ATS + site prep); annual maintenance plan $250–$500/yr. Sources: Team Austin (WI), HomeCostCalc WI tier table ($8,668 avg for 16–22kW), homeyou Eau Claire ($6–11k installed).
- **Lead capture:** "Request install quote" form (front-end only — no backend, no data sent).
- **Sizing CTA:** links to live generator-sizer.com calculator.

## Whop draft product (verified hidden)
| Item | Value |
|---|---|
| Product | Generator Install + Maintenance Plan — Cedar Ridge (PILOT DRAFT) |
| Product ID | `prod_GPp01U3YIoISG` (visibility: **hidden**, route `cedar-ridge-pilot-draft`) |
| Plan | `plan_KCWXaTrxKE0HO` — "Cedar Ridge Maintenance", one-time $349, hidden, unlimited stock |
| Checkout config | `ch_LtA6795GKoZmZrX` → https://whop.com/checkout/ch_LtA6795GKoZmZrX/ |
| Account | `biz_swe1GjfcE03rYg` (jpanasuk-netizen) |
| Metadata | `{"pilot":"whop-pilot-demo","status":"DRAFT_DO_NOT_PUBLISH"}` |

The page's checkout button points to the checkout-configuration link (`ch_…`), not the raw plan URL, so plan changes (price/title) carry through without editing the page.

## What Jeremy reviews
1. Open `cedar-ridge-demo.html` in a browser — check copy, pricing table, styling.
2. Confirm the $349 one-time "maintenance plan" is the right product shape vs. a $49/yr recurring (one-line change: `--plan_type renewal --renewal_price 49 --billing_period 365`).
3. Optionally load https://whop.com/checkout/ch_LtA6795GKoZmZrX/ — it's live checkout but the product is hidden; nobody can find it without the link.
4. Decide publish/hold. **Do not publish or share without explicit approval.**

## Hard rules
- Product stays `hidden` / DRAFT until Jeremy says otherwise.
- No emails, DMs, posts, or outreach referencing this asset.
- Cedar Ridge Generator Services is fictional; page says so in tag + footer.
