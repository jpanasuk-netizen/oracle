# @Jasper_Black — Real-Time Store Build (10 Bespoke Slides Paired 1:1 to Tweets 1–10)

Source note: `20-Projects/ACTIVE/Snoutwork.md` (Dec 3, 2026)  
Every slide (`1600×2000` PNG) sits right beside its matching tweet below.

> **How to post cleanly (`+` -> `Post all`):** Paste Tweet 1 + attach `slide-01.png`, click **`+` (Add another post)** -> paste Tweet 2 + `slide-02.png`, repeat cleanly through Tweet 10 + `slide-10.png`, then press **Post all** once.

---

## Tweet 1/10 — [slide-01.png](file:///C:/Users/jpana/Documents/HermesVault/40-Content/snoutwork-realtime-post/slide-01.png)
```text
Everyone posts Claude prompt threads to plan an imaginary store to 100 orders.

Here is what actually happened when we built a live Shopify store from scratch today (real SKUs, API edits, 200 checks, and the checkout bug we caught tonight):
```

## Tweet 2/10 — [slide-02.png](file:///C:/Users/jpana/Documents/HermesVault/40-Content/snoutwork-realtime-post/slide-02.png)
```text
1. Picked 2 real SKUs & archived the old store

Rebranded on Shopify Basic: archived the 3 old products (never delete), pushed 2 lick-mat packs via API ($24.99 2-pack, $39.99 4-pack, 4 colors, 5 photos each). Zero fake reviews. Kept myshopify URL until sale #1 pays for a domain.
```

## Tweet 3/10 — [slide-03.png](file:///C:/Users/jpana/Documents/HermesVault/40-Content/snoutwork-realtime-post/slide-03.png)
```text
2. Banned fake free shipping & fake timelines

No free-shipping tricks. Set Standard to $3.50 (worst-case CJ supplier cost) and Express to $15. Stripped every 3-day transit claim and locked 10-18 business days across products, FAQ, About, and policies.
```

## Tweet 4/10 — [slide-04.png](file:///C:/Users/jpana/Documents/HermesVault/40-Content/snoutwork-realtime-post/slide-04.png)
```text
3. Verified every live route & link preview

Edited Dawn 16.2 locally (Hero -> 2-pack, custom bundle section -> 4-pack). Probed /, both SKUs, /collections/all, /faq, About, and policies — all HTTP 200, plus 1000x1000 product og:images tested under crawler UA.
```

## Tweet 5/10 — [slide-05.png](file:///C:/Users/jpana/Documents/HermesVault/40-Content/snoutwork-realtime-post/slide-05.png)
```text
4. The shipping glitch prompt threads never cover

Edits to Shopify's default General profile never hit checkout. So we created a dedicated US profile, moved all 8 variants onto it, and ran a live browser-free curl check on /cart/shipping_rates.json.
```

## Tweet 6/10 — [slide-06.png](file:///C:/Users/jpana/Documents/HermesVault/40-Content/snoutwork-realtime-post/slide-06.png)
```text
5. Checkout leaked THREE rates instead of two:

Standard $3.50 []
Standard $8.00 [3,5] <-- phantom leak
Express $15.00 []

Proven source=shopify, missing from ALL 3 API profiles, US-only (Canada gave []), hidden inside the app-owned CJ location outside our token scope.
```

## Tweet 7/10 — [slide-07.png](file:///C:/Users/jpana/Documents/HermesVault/40-Content/snoutwork-realtime-post/slide-07.png)
```text
6. Real Shopify API limits hit while debugging:

- deliveryProfileUpdate cannot edit conditioned methods (must delete + recreate)
- deliveryCustomizations threw scope denied when re-auth failed
- Creating an API profile for the CJ location silently resolved to 0 locations
```

## Tweet 8/10 — [slide-08.png](file:///C:/Users/jpana/Documents/HermesVault/40-Content/snoutwork-realtime-post/slide-08.png)
```text
7. Other launch gaps we logged openly instead of hiding:

- sitemap_products_1.xml shows only / (2 products aren't exposed to search yet)
- Footer social URLs blank in settings_data.json
- Empty leftover probe profile to clean up
```

## Tweet 9/10 — [slide-09.png](file:///C:/Users/jpana/Documents/HermesVault/40-Content/snoutwork-realtime-post/slide-09.png)
```text
8. Exact next order of operations before Order #1:

1. Kill CJ-location $8.00 rate via Admin / scope auth
2. Re-run curl until checkout returns $3.50 & $15.00
3. Fix product sitemap + footer social links
4. Place QA test order before $1 of ad spend
```

## Tweet 10/10 — [slide-10.png](file:///C:/Users/jpana/Documents/HermesVault/40-Content/snoutwork-realtime-post/slide-10.png)
```text
Live build in progress: https://snoutwork.myshopify.com
Full operator playbook + rules open-sourced: https://github.com/jpanasuk-netizen/oracle

Prompts look clean on Twitter slides. Real e-comm is hunting a phantom $8 shipping rate in curl at 9 PM.
```
