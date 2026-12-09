# Snoutwork — dog enrichment store (Shopify) — first-sale push

**Status:** LIVE — checkout has a duplicate shipping rate (open blocker)
**Opened:** 2026-12-03 (rebrand of the old hemp store)
**Store:** https://snoutwork.myshopify.com · CLI store `d11iym-ay.myshopify.com`
**Shop gid:** `gid://shopify/Shop/86925312225` · Basic plan · USD
**Goal:** first sale. Dog lick mats, dropshipped from China via **CJdropshipping**.
**Store kit (source of copy/decisions):** `D:\commandcode\dog-store\` — `DECISION.md`, `products.md`, `store-copy.md`, `policies.md`, `emails.md`, `launch-checklist.md`, `DO-THIS-NOW.md`

---

## Hard rules for this store (do not break)

- **No free shipping anywhere.** Jeremy: *"no free shipping wtf"* / *"remove free shipping from everything everywhere it is is what is."* Shipping is always charged.
- **Standard = $3.50.** Chosen as the documented worst-case CJ supplier cost.
- **Express = $15.00.** Jeremy funds the difference himself if a customer picks it.
- **No 3-day transit claim.** *"we already determined 3 day is a no go take it out!"* — removed everywhere.
- **10–18 business days** on products, FAQ, About, shipping policy. No other timeline.
- **No fabricated reviews or claims.**
- **Archive products, never delete.** Archive is reversible.

---

## What is live now

### Catalogue
- 2 SKUs only: `lick-mat-2-pack` **$24.99**, `lick-mat-4-pack` **$39.99**
- 4 colour variants each, 5 images each
- The 3 old hemp products are **archived** (not deleted)
- Product creation path: API (not CSV import) — CSV exists in the store kit but the live catalogue was built via Admin API

### Theme
- **Dawn 16.2**, theme id `170172154081`, edited locally in `snoutwork-theme/`
- 10–18 day copy on product templates, FAQ, About, shipping policy
- Hero CTA → 2-pack; bundle section (`sections/snoutwork-bundle.liquid`) → 4-pack

### Verified storefront (all returned 200)
| Route | Result |
|---|---|
| `/` | 200 |
| both product pages | 200 |
| `/collections/all` | 200 — lists exactly 2 products |
| `/faq`, `/pages/about`, shipping policy | 200 |

- OG/Twitter tags present: product `og:image` 1000×1000 serving `200 image/jpeg`; homepage share image 1200×628.
- Scraper UA test (`facebookexternalhit`) sees the tags — link previews will work.

---

## Shipping work — the main thread

### Why a custom profile exists
Edits to Shopify's default **General profile** never reached checkout. Abandoned that route and built a new profile, then moved all 8 variants onto it.

### Profiles (current)
| Profile | gid | State |
|---|---|---|
| `Snoutwork US rates` | `gid://shopify/DeliveryProfile/119068098785` | US zone `518623166689` → **Standard $3.50** ("Flat rate · ships in 10-18 business days") + **Express $15.00** ("Expedited shipping"). All 8 variants live here. |
| `General profile` | `gid://shopify/DeliveryProfile/118570975457` | US rates restored to Standard $3.50 + Express $15 for future products. Its international `dhl_express`/`fedex` participants were deleted during probing and **not restored**. |
| `CJ location` | `gid://shopify/DeliveryProfile/119068590305` | Leftover from probing — resolves to **0 locations**. Delete later. |

### Locations
- Real location: `E9095 1300th Ave` → `gid://shopify/Location/97442005217`
- CJ app-owned location: `gid://shopify/Location/97983987937` (registered by the CJ app, which also created fulfillment service `cjdropshipping`)

### OPEN BLOCKER — duplicate `Standard $8.00`
Live checkout still offers **three** rates instead of two. Last verified **2026-12-04**:

```
Standard  3.50  delivery_days []
Standard  8.00  delivery_days [3,5]  desc null   <-- the leak
Express  15.00  delivery_days []
```

What was proven about the $8 rate:
- `source: "shopify"`, `carrier_service_id: null` → it is a **profile rate**, not a carrier rate.
- It is **not present in any of the three API-visible profiles**.
- It is **US-only** (Canada returns `{"shipping_rates": []}` for this cart).
- Conclusion: it lives in a profile bound to the app-owned `cjdropshipping` location that this token **cannot enumerate or edit**. Creating a profile for that location via API silently ends up with 0 locations.
- `carrierServices` = `[]`, `shopifyFunctions` = `[]`; the `deliveryCustomizations` query is **denied** (missing scope).
- Re-opened the Shopify auth prompt for `read_markets,read_delivery_customizations` — it **exited with code 1**, never approved, so the scopes were not added.

### Account/API notes
- Scopes held: read/write products, files, content, legal policies, publications, shipping; **read_locations**.
- Admin call pattern:
  ```
  npx -y @shopify/cli@latest store execute --store d11iym-ay.myshopify.com \
    --query-file _q.graphql [--variable-file _v.json] [--allow-mutations] --json
  ```
  then parse from `out.find('{\n  "data"')` with `JSONDecoder().raw_decode`.
- `deliveryProfileUpdate` **cannot edit conditioned methods** ("cannot be updated because it uses new configurations") → delete + recreate instead.
- Fast rate check without a browser (no admin token needed):
  ```
  curl -c jar -b jar -X POST https://snoutwork.myshopify.com/cart/add.js \
    -d "id=51946766434529&quantity=1"
  curl -c jar -b jar "https://snoutwork.myshopify.com/cart/shipping_rates.json\
  ?shipping_address%5Bzip%5D=54703&shipping_address%5Bcountry%5D=United%20States\
  &shipping_address%5Bprovince%5D=Wisconsin"
  ```
- Working test variant: `gid://shopify/ProductVariant/51946766434529` (Green, 2-pack), inventory item `54073988808929`.

---

## Other open threads

- **Sitemap doesn't list products.** `sitemap_products_1.xml` returns only `/` — the 2 products are not exposed to Google.
- **Footer social icons don't render.** All social link settings are blank in `config/settings_data.json`.
- **No custom domain.** Deliberate: use `snoutwork.myshopify.com` until the first sale pays for one. Do not buy a domain yet.
- **Leftover cleanup:** delete profile `gid://shopify/DeliveryProfile/119068590305` (`CJ location`); consider restoring General profile's international DHL/FedEx participants.

---

## Next moves (in order)

1. **Kill the $8 rate.** Needs either (a) the `read_delivery_customizations` / markets scope actually approved, (b) the admin UI: Settings → Shipping and delivery → find the profile listing `cjdropshipping` and delete its `Standard $8` + any legacy Express, or (c) the CJ app's own shipping settings.
   - Then re-run the curl check and require exactly `Standard 3.50` and `Express 15.00`.
2. Delete the empty `CJ location` profile.
3. Fix sitemap: confirm products are published to the Online Store channel and `Online Store → Preferences` SEO settings are on.
4. Fill social links in theme settings so the footer icons render.
5. **Test order.** Nothing has ever been purchased — no charges, no orders. Test data prepared: `<email>` / "Test Order".

---

## Where the work was done

- Theme source: `snoutwork-theme/` in the Freebuff workspace (`.../local-projects/2e32f076-.../snoutwork-theme`)
- Screenshots from verification: `header-preview-shipping-fix*.png`, `store-check*.png`, `store-product.png`
- Product photo sets: `snoutwork-product-photos/`, `snoutwork-cj-photos/`
- Store kit: `D:\commandcode\dog-store\`

## Related
- [[INDEX]] · [[DO-THIS-NOW]]
