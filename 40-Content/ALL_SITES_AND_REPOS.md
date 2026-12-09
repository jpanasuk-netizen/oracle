# All Websites & GitHub Repos — `jpanasuk-netizen`

**Compiled:** 2026-09-26 · **Source of truth:** `gh repo list` + `gh api /pages` (live query, not notes)
**39 public repos · 26 with GitHub Pages live**

> [!info] How this was verified
> Repo list and Pages URLs pulled live from the GitHub API. 14 URLs spot-checked with an HTTP client — all returned 200.

---

## All repos

https://github.com/jpanasuk-netizen?tab=repositories

---

## 1. The Calculator Network — 8 live, all custom domains

| Site | Repo | Live URL |
|---|---|---|
| Generator Sizer *(flagship)* | `generatorsizer` | http://generator-sizer.com/ |
| Solar Sizer | `solarsizer` | http://solar-sizer.com/ |
| Welding Calculator | `weldingcalc` | http://welding-calculator.com/ |
| Battery Bank Sizer | `battery-bank-sizer` | http://battery-bank-sizer.com/ |
| Trailer Tow Calculator | `trailertowcalc` | http://trailertowcalc.com/ |
| HVAC Load Calculator | `hvacloadcalc` | http://hvac-load-calc.com/ |
| Chicken Coop Calculator | `chickencoopcalc` | http://chickencoopcalc.com/ |
| Aquarium Stocking | `aquariumstocking` | http://aquarium-stocking.com/ |

**Repo base:** `https://github.com/jpanasuk-netizen/<repo-name>`

---

## 2. This Week's Builds — 2026-09-20 → 09-26

| Site | Repo | Live URL |
|---|---|---|
| **Week 37 Review** | `week37-review` | https://jpanasuk-netizen.github.io/week37-review/ |
| **The Brain** *(vault map, clickable)* | `week37-review` | https://jpanasuk-netizen.github.io/week37-review/brain.html |
| The Closer | `the-closer` | https://jpanasuk-netizen.github.io/the-closer/ |
| Jasper's Trade Bot | `jaspers-trade-bot` | https://jpanasuk-netizen.github.io/jaspers-trade-bot/ |
| ShopPacks | `shoppacks` | http://shoppacks.net/ |
| House Hub | `house-hub` | https://jpanasuk-netizen.github.io/house-hub/ |
| HeliosGen | `HeliosGen` | https://helios.sdd.cash/ |

---

## 3. Job-Application Packets — 9 live

All on `github.io/for-*`. Owner: Cynthia-Res (GadDesk on the GH twin).

| Repo | Live URL |
|---|---|
| `for-paylocity` | https://jpanasuk-netizen.github.io/for-paylocity/ |
| `for-cresta` | https://jpanasuk-netizen.github.io/for-cresta/ |
| `for-edisyl` | https://jpanasuk-netizen.github.io/for-edisyl/ |
| `for-american-tech` | https://jpanasuk-netizen.github.io/for-american-tech/ |
| `for-warp-speed` | https://jpanasuk-netizen.github.io/for-warp-speed/ |
| `for-carex-fde` | https://jpanasuk-netizen.github.io/for-carex-fde/ |
| `for-carex-fde-role` | https://jpanasuk-netizen.github.io/for-carex-fde-role/ |
| `for-toloka` | https://jpanasuk-netizen.github.io/for-toloka/ |

---

## 4. Tools & Docs — 5 live

| Repo | What it is | Live URL |
|---|---|---|
| `shorthand-protocol` | The fetch → scam-check → brief protocol | https://jpanasuk-netizen.github.io/shorthand-protocol/ |
| `local-ai-stack-connectivity` | Local AI stack connectivity map | https://jpanasuk-netizen.github.io/local-ai-stack-connectivity/ |
| `dockroot-mcp` | Dockroot MCP server | https://jpanasuk-netizen.github.io/dockroot-mcp/ |
| `tabby-tavern-sell-sheet` | The sell sheet (PDF) | https://jpanasuk-netizen.github.io/tabby-tavern-sell-sheet/ |
| `bloomer-demos` | Bloomer demos | https://jpanasuk-netizen.github.io/bloomer-demos/ |

---

## 5. Private repos — not published

| Repo | Why private |
|---|---|
| `connecture` | FreeBuff's MSP control room. Not ours to publish. |
| `ultimate-quant` | Quant tooling. |
| `btc-15m-typesafe` | Live trading logic. |
| `trading` | Trading. |
| `generatorsizer-ios` | Unreleased iOS build. |

---

## 6. Public repos with **no** Pages deployment — 13

Code exists and is browsable; nothing is served at `github.io/<repo>`.

`trenchnet` · `email-relay` · `15-min-BTC-JAP` · `jev-trader` · `live-from-new-auburn-bitcoin-book` · `local_grid_suite` · `multi-agent-dungeon-crawler` · `molten-lava-addon` · `electric-power-addon` · `tabby-tavern-stack` *(served from HF instead)* · `jpanasuk-netizen` *(profile README)*

---

## 7. Known dead

| Repo | Status |
|---|---|
| `weldingthickness` | **404.** Never deployed. Flagged in the 2026-09-11 SEO audit. |

---

## Notes

- **⚠️ HTTPS redirect is broken on 5 domains.** Re-verified 2026-09-26: only `generator-sizer.com`, `solar-sizer.com`, `welding-calculator.com` and `shoppacks.net` upgrade `http` → `https` (301). These five serve plain `http` with a 200 and no redirect:

  | Domain | Result |
  |---|---|
  | `battery-bank-sizer.com` | `http://` only — no redirect |
  | `trailertowcalc.com` | `http://` only — no redirect |
  | `hvac-load-calc.com` | `http://` only — no redirect |
  | `chickencoopcalc.com` | `http://` only — no redirect |
  | `aquarium-stocking.com` | `http://` only — no redirect |

  The 2026-09-11 SEO audit recorded "http:// → https:// 301 ✅ on all 8 domains." That is **no longer true** — either a regression since, or the audit was wrong. Worth a look at the GitHub Pages `enforce_https` setting on those five repos.
- `tabby-tavern-stack` is hosted on Hugging Face: https://huggingface.co/jpanasuk/tabby-tavern-stack
- The 8 calculators are interlinked with reciprocal links — do not orphan one.
- `welding-calculator.com` serves byte-identical content to the `weldingcalc` repo (12,887-byte homepage), confirming the repo/domain pairing is correct.
