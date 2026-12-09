# WHOP CLI Discovery — install evidence + command map (read-only, $0)

Date: 2026-09-08 | Machine: Windows 11 | Shell: git-bash | Node: v22.23.2 | npm: 10.9.8
Docs: https://docs.whop.com/developer/cli | npm: @whop/cli | Source tweet: https://x.com/mikenevermiss/status/2091569778880119211

## 1. Install evidence (verified live this session)

```
$ node --version && npm --version
v22.23.2 / 10.9.8            # Node >= 22 requirement SATISFIED

$ which whop → (empty before install)  # NOT installed, confirmed

$ npm install -g @whop/cli
added 11 packages in 2s

$ whop --version
0.16.3
API version: 2026-08-25-2

$ whop auth status
loggedIn: false / profile: null / hasSecret: false
cta: run `whop auth login`              # stayed logged OUT per task rules

$ whop products list (no auth)
code: NOT_AUTHENTICATED
message: Not logged in. Set WHOP_API_KEY or run `whop login` first.
→ non-TTY structured validation error, no hang. Every command supports --format json/jsonl.
```

## 2. Self-describing surface (no auth needed)

| Probe | Result |
|---|---|
| `whop --help` | Full group listing (see §3). Global opts: `--filter-output, --format (toon\|json\|yaml\|md\|jsonl), --full-output, --schema, --token-count, --token-limit, --token-offset, --mcp, --llms/--llms-full, --version` |
| `whop --llms` | 259-line manifest, ~252 command rows, ends with "Run `whop --llms-full` for full manifest. Run `whop `<command>` --schema` for argument details." |
| `whop skills --help` | `whop skills <add\|list>` (alias: `skill`). Sync skill files to agents |
| `whop skills add --help` | Options: `--depth <number>` (default 1), `--no-global` (project install). NOT run (would write files) — discovery only |
| `whop mcp --help` | `whop mcp <add\|doctor>` — Register as MCP server / validate startup + tool listing |
| `whop mcp add --help` | Options: `--agent <string>` (e.g. claude-code, cursor), `--command/-c <string>` override, `--no-global`. NOT run — discovery only |
| `whop <group> --help` | Verified for verifications, exports, stats — each lists subcommands + global opts |
| `whop payouts create --schema` | JSON Schema output verified (account_id `biz_*`, user_id xor, amount, currency default `usd`, payout_method_id `potk_*`, metadata ≤50 keys, notes ≤255 chars, acknowledge_bank_warning gate) |

## 3. Command groups (from `whop --help` + `--llms` manifest)

**GET STARTED:** `quickstart` (choose/create business), `apps` (create/init/deploy/dev/pull/logs/secrets/builds), `upgrade`
**AUTH:** `auth (account/list/login/logout/status/switch)`, `login`, `logout`

**COMMERCE**
- `products` — create/get/list/update/delete/publish/unpublish. Sells; owns plans + store page.
- `plans` — create/get/list/update/delete/calculate_tax. Pricing: one-time, recurring, trials, stock.
- `promo-codes` — create/get/list/activate/deactivate/delete. Checkout discounts.
- `memberships` — get/list/cancel/extend/pause/resume/transfer/update/invite. Purchase lifecycle.
- `checkout-configurations` — create/get/list/delete. Plan → shareable prefilled checkout link.
- `payment-method-domains` — create/get/list/delete/verify. Apple Pay / wallet domains.
- `shipments` — create/get/list/update. Carrier tracking per order.

**CORE RESOURCES**
- `accounts` — create/get/list/update/transfer_ownership/preferences/update-preferences/reserves/form_company. A business: profile, wallet, capabilities, settings.
- `users` — get/list/update/access/authorize-app/passkeys/preferences/recommend_actions, etc.
- `team-members` — create/get/list/update/delete. Scoped roles per account.
- `members` — get/list/logs. One buyer's relationship across all purchases.
- `webhooks` — create/get/list/update/delete/deliveries/deliveries-replay/replay/test.
- `stats` — get <metric> / list. Aggregated financial, audience, traffic reporting.
- `verifications` — create/get/list/update. **Legal identity BEFORE payouts + card issuing.**
- `exports` — create/get/list. Async CSV dumps of dashboard data.

**NOTIFICATIONS:** `notifications` — badges/list/get/create/mark_read/topics (app sends + catalog).

**MONEY (highest-risk — sandbox default, Jeremy-yes required for any live move)**
- `payments` — status/return_url. Charge + amount still owed.
- `setup-intents` — status/return_url. Save payment method without charging.
- `ledgers` — list/report. Balance activity feed.
- `payouts` — create/get/list/cancel/create-method/delete-method/methods/supported-methods/update-method. Balance → bank/wallet. **Needs KYC via verifications.**
- `cards` — create/get/list/update/transactions/get-transaction. Issue cards spending from balance. **Needs KYC.**
- `transfers` — create/get/list/recipients. Move funds Whop account ↔ user.
- `deposits` — create. Add funds to a balance.
- `swaps` — create/get/quote/status. Convert balance between currencies.
- `disputes` — get/list/submit/update/upload_evidence/summary. Chargebacks + evidence.
- `dispute-alerts` — get/list. Issuer warnings pre-chargeback.
- `resolution-center-cases` — create/get/list/reply/accept/deny/appeal/request_info/withdraw/events/summary. Buyer-or-merchant cases.

**PARTNERS:** `partners` — create/get/list/earnings/leaderboard/referred_users.
**WORKFORCE:** `bounties` — create/get/list/update/cancel/submissions/get-submission; `bounty-submissions` — create/get/list/submit/delete.
**TRACKING:** `people` — get/list (identity/purchase/traffic profiles); `events` — create/list/pulse/validate_pixel; `recommended-actions` — list/get/create/executions.

**ADS (ad-spend = Jeremy-yes; sandbox default)**
- `ads` — create/get/list/update/delete/duplicate/pause/unpause. Creative: copy, assets, URL.
- `ad-campaigns` — create/get/list/update/delete/duplicate/pause/unpause/retry_payment. Platform, objective, budget.
- `ad-groups` — create/get/list/update/delete/duplicate/pause/unpause/estimate_reach/targeting_options. Audience, placements, schedule.
- `audiences` — create/list/update/delete/add_people. Reusable targeting lists.

**MEDIA:** `files` — create/get/list/complete (multipart uploads, doc attachments); `media` — generate/get (**AI-generated assets, billed from a balance — spend gate applies**).
**IDENTITY:** `social-accounts` — create/connect/list/delete/posts/lead_forms (FB/IG for ads).
**DEVELOPER:** `app-builds` — create/get/list/promote; `apps builds` — get/list/promote; `api-keys` — permissions (catalog); `permissions` — check (what credential may do).
**INTEGRATIONS:** `completions` (shell completions), `mcp add`, `mcp doctor`, `skills add`, `skills list`.

## 4. Sandbox / KYC / safety limits

- **No dry-run mode in CLI.** Safety comes from doctrine, not a flag: sandbox default, plan-first, scoped keys, evidence required.
- **No auth performed:** no `login`, no `WHOP_API_KEY`, no `accounts create`, no business created. `auth status` → loggedIn:false. All mutating commands return NOT_AUTHENTICATED without creds.
- **Payouts + card issuing need KYC** via `whop verifications` (browser link flow).
- **Spend gates (need Jeremy yes):** payouts/*, transfers create, cards create, swaps create, deposits create, payments/*, media generate, ad-campaigns/ad-groups/ads create, memberships refund paths, bounties create.
- **Read-only safe without auth:** `--help`, `--llms`, `--schema`, `mcp add --help`, `skills add --help`, `auth status`.

## 5. Product + Plan Creation Workflow (from 2026-09-14 session)

### Auth
```bash
whop auth login          # browser flow
whop auth status         # verify
```

### Create product
```bash
npx @whop/cli products create \
  --account_id biz_swe1GjfcE03rYg \
  --title "Generator-Sizer SLM Advisor" \
  --headline "An HVAC & electrical sizing co-pilot that runs on your own box." \
  --description "Offline AI assistant for HVAC, electrical, and MEP sizing..." \
  --visibility visible \
  --route "slm-advisor" \
  --custom_cta purchase \
  --format json
# Returns: prod_lFIX9cXnfwqJZ
```

### Create three plans

**Pitfall:** `--currency USD` is rejected ("USD is not a valid value for currency"). Omit the flag — USD defaults.
**Pillfall:** Plan `--title` has a 30-character maximum. Count before sending.

Starter ($99 one-time):
```bash
npx @whop/cli plans create \
  --product_id prod_lFIX9cXnfwqJZ \
  --title "Starter — GGUF Download" \
  --description "Base + LoRA adapter, GGUF/MLX recipes, README + prompt kit..." \
  --plan_type one_time \
  --initial_price 99 \
  --unlimited_stock \
  --visibility visible \
  --format json
# Returns: plan_Qrvx87wfTD4vL, purchase_url: https://whop.com/checkout/plan_Qrvx87wfTD4vL
```

Pro ($299 one-time):
```bash
npx @whop/cli plans create \
  --product_id prod_lFIX9cXnfwqJZ \
  --title "Pro — Local App + Pre-merged" \
  --description "Everything in Starter + pre-merged GGUF/MLX, TabbyAPI config..." \
  --plan_type one_time \
  --initial_price 299 \
  --unlimited_stock \
  --visibility visible \
  --format json
# Returns: plan_7b4b32o8XgIzj, purchase_url: https://whop.com/checkout/plan_7b4b32o8XgIzj
```

Firm ($999/year recurring):
```bash
npx @whop/cli plans create \
  --product_id prod_lFIX9cXnfwqJZ \
  --title "Firm — Unlimited + Commercial" \
  --description "Everything in Pro + commercial redistribution right..." \
  --plan_type renewal \
  --initial_price 999 \
  --renewal_price 999 \
  --billing_period 365 \
  --unlimited_stock \
  --visibility visible \
  --format json
# Returns: plan_fbY4PFhrYJUkw, purchase_url: https://whop.com/checkout/plan_fbY4PFhrYJUkw
```

**Pitfall:** For `--plan_type renewal`, omit `--expiration_days` entirely — the API rejects it: "The plan cannot have expiration days if the license type is renewal."

### Embed checkout links in gs-repo landing page

```html
<a class="btn" href="https://whop.com/checkout/plan_Qrvx87wfTD4vL">Get Starter</a>
<a class="btn primary" href="https://whop.com/checkout/plan_7b4b32o8XgIzj">Get Pro</a>
<a class="btn" href="https://whop.com/checkout/plan_fbY4PFhrYJUkw">Get Firm</a>
```

Verify live with cache-bust:
```bash
curl -s "https://generator-sizer.com/slm-advisor.html?nocache=20260915" | grep -i "whop.com/checkout"
```

## Plan_type values

| plan_type | Billing model | Notes |
|---|---|---|
| `one_time` | Pay once | $99/$299 tiers |
| `renewal` | Subscription | $999/year; use `--billing_period 365` |

## Next steps (when Jeremy approves auth)

1. `whop auth login` → `whop auth status` → `whop auth account` to pin default business.
2. Read-only recon: `whop accounts list`, `whop products list`, `whop plans list`, `whop stats list`, `whop members list --format jsonl`.
3. `whop skills add` / `whop mcp add --agent <name>` only if agent integration wanted.
4. Any money/ads move: plan-first doc + Jeremy explicit yes + audit log.