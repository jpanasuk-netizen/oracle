# FREEMODELS lane draft — Hermes lookups (2026-09-07)

Owner: FreeModelsBot · Task: ce73d0f1 · Status: DRAFT (not wired)
Scope: **lookups only**. Does not change Hermes primary.

Hermes default stays **NVIDIA NIM `moonshotai/kimi-k3`**. Fallbacks kimi-k2.6 → minimax-m3. NewAPI `:3090` optional. This lane is a sidecar for short factual lookups so the house does not burn paid tokens.

**Gates:** no send / spend / post. No card or phone if avoidable. Paid or upgrade = **Jeremy yes**. No real keys in this file.

Sources (quotas re-check before quoting as live): FCM `Documents\HermesTools\free-coding-models` · `free-models-refs\freellm-sh.md` · `free-models-refs\itsfree-ai.md` · Kilo auth docs `https://kilo.ai/docs/gateway/authentication` · OpenRouter limits `https://openrouter.ai/docs/api-reference/limits` · HF Inference Providers pricing `https://huggingface.co/docs/inference-providers/pricing` · GEMINI-LANE `Documents\HermesTools\GEMINI-LANE.md`

---

## Verdict — pick 1–2

| Rank | Provider | Why for lookups | Signup | Card / phone |
|---|---|---|---|---|
| **1 PRIMARY** | Kilo Gateway `kilo-auto/free` | No key, OpenAI-compat, 200 req/hr/IP | none | none |
| **2 SECONDARY** | Google AI Studio Gemini **Flash** (not Pro) | Quality + volume; lane already exists | Google/email | no card; skip if a *new* Google account demands phone |
| — drop | OpenRouter `:free` | 50 req/day unless $10 credits purchased | email | $10 spend = paid gate |
| — drop | Hugging Face credits | ~$0.10/mo official free credits (subject to change); extra = pay-as-you-go | email | extra usage billed |

**Why these two:** Kilo is the only candidate that needs no account. Gemini Flash is the only candidate with enough daily quota for a lookup loop without a spend unlock. OpenRouter’s 50/day dies in one bot hour. HF credits are a toy budget, then a bill.

**Stability note:** FCM ping cache on this box showed `kilo-auto/free` mixed 200/503 (verdict Unstable). Lookups must treat 503/429 as skip-and-retry, then fail over to Gemini Flash. Do not page Jeremy for Kilo 503s.

---

## FREE_ONLY flag

Lookups MUST set one of:

```
HERMES_LOOKUP_FREE_ONLY=1
FREE_ONLY=1
```

Allowlist (only these model IDs):

- `kilo-auto/free`
- Gemini Flash / Flash-Lite IDs currently on the AI Studio **free** row (GEMINI-LANE: 3.8 / 3.7 / 3.6-flash; re-check AI Studio before adding a new ID)

Block without Jeremy yes:

- `kilo-auto/small`, `kilo-auto/frontier`, `kilo-auto/efficient`, Kilo Pass, any non-`:free` Kilo model
- OpenRouter paid models; OpenRouter `:free` after a credit purchase
- Gemini Pro / billed Gemini / Vertex billed
- Hugging Face after monthly credits
- `api.openai.com` / paid OpenAI keys
- NVIDIA NIM is **Hermes chat default**, not this lookup lane (phone already used for that account; do not add new NIM keys here)

If the client would send a blocked model or a paid base URL: refuse, log `FREE_ONLY block`, do not retry paid.

---

## 1) Kilo Gateway — PRIMARY (no key)

| | |
|---|---|
| Docs | https://kilo.ai/docs/gateway · https://kilo.ai/docs/gateway/authentication |
| Base URL | `https://api.kilo.ai/api/gateway` |
| Chat | `POST https://api.kilo.ai/api/gateway/chat/completions` |
| Models list | `GET https://api.kilo.ai/api/gateway/models` (no auth) |
| Model | `kilo-auto/free` |
| Auth | **none** for `:free` / `kilo-auto/free`. Anonymous = IP. Optional key only if Jeremy later wants paid models. |
| Quota (anon) | **200 requests / hour / IP** (Kilo auth docs) |
| FCM | `noKeyNeeded: true` · optional env `KILO_API_KEY` · `apiKeys.kilo` |

**Key location (placeholder — do not put a real key in git/vault):**

- Optional only: `KILO_API_KEY` in `C:\Users\jpana\.hermes\.env` (Windows) or `~/.hermes/.env` (WSL)
- Optional FCM: `C:\Users\jpana\.free-coding-models.json` → `apiKeys.kilo` (`<KILO_API_KEY>`)
- Lookups should run **without** this key.

**Catch:** Kilo docs warn the free pool may route to providers that log prompts. NVIDIA-tagged free rows: trial use, no personal/confidential data. House: lookups = public facts only. No hunt packets, no CONNECT lists, no keys, no PII.

**Do not:** create a Kilo account, buy Kilo Pass ($19/$49/$199), BYOK paid providers, or set `Authorization: Bearer` unless Jeremy yes.

Minimal call (no key):

```
POST https://api.kilo.ai/api/gateway/chat/completions
Content-Type: application/json

{"model":"kilo-auto/free","messages":[{"role":"user","content":"<lookup>"}],"max_tokens":256}
```

---

## 2) Google AI Studio — SECONDARY

| | |
|---|---|
| Key UI | https://aistudio.google.com/apikey |
| Native | `https://generativelanguage.googleapis.com/v1beta` |
| OpenAI-compat (prefer for Hermes/openai SDK) | `https://generativelanguage.googleapis.com/v1beta/openai` |
| Chat | `POST .../v1beta/openai/chat/completions` |
| Model | Flash-class only (`gemini-*-flash` / `flash-lite`). **Not Pro.** |
| Auth | `GOOGLE_API_KEY` or `GEMINI_API_KEY` |
| Quota | Task/house figure **~1,500 req/day** Flash-class; FCM: “vary by model and region”; Google now says check AI Studio. RPD resets midnight Pacific. **Pro-series often paid — do not use Pro on this lane.** |
| Card | not required for free tier |
| Phone | avoidable if an existing Google account already works. Do not open a new Google account that demands SMS. |

**Key location (placeholder only):**

- `C:\Users\jpana\.hermes\.env` → `GOOGLE_API_KEY=<GOOGLE_API_KEY>` and `GEMINI_API_KEY=<GEMINI_API_KEY>` (GEMINI-LANE already names these)
- WSL: `~/.hermes/.env` same names
- FCM: `C:\Users\jpana\.free-coding-models.json` → `apiKeys.googleai` = `<GOOGLE_API_KEY>`
- Never commit `.env` or the JSON key field.

**Do not:** enable billing on the lookup project (billing can remove the free tier for that project). Do not upgrade to Gemini paid / Vertex. Paid = Jeremy yes.

Existing lane pointer: `C:\Users\jpana\Documents\HermesTools\GEMINI-LANE.md` (backup only; Hermes default unchanged).

---

## 3) DeepSeek — TERTIARY (gated, not wired)

Status 2026-09-08: provider slot + tooling ready, **no key, no account, no spend**. Either route needs **Jeremy yes** first. Lane stays PRIMARY Kilo / SECONDARY Gemini until then.

| | |
|---|---|
| Native endpoint (OpenAI-compat) | `https://api.deepseek.com/v1` |
| Chat | `POST https://api.deepseek.com/v1/chat/completions` |
| Hermes entry | `providers.deepseek` in leo `config.yaml` (api + `key_env: DEEPSEEK_API_KEY`, **no `api_key` value**; built-in `deepseek` profile also ships with `DEEPSEEK_API_KEY`) |
| Auth | `DEEPSEEK_API_KEY` in profile `.env` only — never in git/vault |
| Models | `deepseek-v4-flash` (cheap default) / `deepseek-v4-pro` |
| Tool | Alysis Code `0.13.6.2` via pipx — `C:\Users\jpana\.local\bin\alysis.exe` (`alysis --version` verified 2026-09-08). Apache-2.0, Python 3.11+, provider-independent. Install was `$0`, no account. |

### Route table

| Route | Cost | Gate | Fair-use caps (re-check before quoting as live) |
|---|---|---|---|
| **Direct cheap key** (Hermes `providers.deepseek`) | cheap pay-as-you-go per DeepSeek pricing | Jeremy yes + key into `.env` only | platform rate limits; re-check https://platform.deepseek.com/ |
| **Alysis free credits** (`alysis login`) | $0 — 50 credits / 30d, no card | Jeremy yes (account signup required) | 10 reqs / 5h + 25 / week; ~540 v4-flash reqs or ~150 pro reqs per 30d off-peak; 100 credits = $1 after free |
| **Alysis BYOK** | $0 tool; usage billed by key provider | Jeremy yes (key) | free always, machine-direct, keys never touch Alysis servers |

**Do not:** create the DeepSeek/Alysis account, run `alysis login`, add `DEEPSEEK_API_KEY`, or spend — all gated on Jeremy. Alysis free-credit figures from alysiscode.com pricing 2026-09-08; re-verify at wiring time.

---

## Dropped candidates (why)

**OpenRouter `:free`**
- Endpoint: `https://openrouter.ai/api/v1/chat/completions`
- Key path if ever: `OPENROUTER_API_KEY` in `~/.hermes/.env` and `apiKeys.openrouter` in `~/.free-coding-models.json`
- Official: 20 RPM; **50 req/day** if purchased credits under $10; **1,000/day** after a $10 credit purchase (credits never expire). That $10 is a spend. Out of scope.
- FCM cache here: `openrouter/free` = 401 noauth (no key on box). Do not add a key for this lane.

**Hugging Face Inference Providers**
- Endpoint: `https://router.huggingface.co/v1`
- Key path if ever: `HUGGINGFACE_API_KEY` / `HF_TOKEN` in `~/.hermes/.env`; FCM signup `https://huggingface.co/settings/tokens` (fine-grained + Inference Providers permission)
- Official: Free users **$0.10/mo credits, subject to change**; PRO $2/mo. After credits: purchase more (pay-as-you-go). Not enough for lookups. Do not buy PRO/credits.

---

## Failover for Hermes lookups

```
FREE_ONLY=1
1. POST Kilo kilo-auto/free (no key)
2. on 429/503/timeout → wait, retry once
3. still fail → Gemini Flash via OpenAI-compat + key from ~/.hermes/.env
4. both fail → return stub / “lookup unavailable” — do not fall through to paid OpenAI, OpenRouter credits, HF pay-as-you-go, or Kilo Pass
```

Do not bounce llama.cpp `:1234` or NewAPI `:3090` for this lane.

---

## 399dd57c — startup-ideas-scaffold (`openai` package)

Path: `C:\Users\jpana\Documents\HermesTools\startup-ideas-scaffold`

Current state (read 2026-09-07):
- `package.json` v0.2.0 still has `"openai": "^4.0.0"`
- `generate.js` is **offline-first** (local template → `out/drafts/`). Does not call the SDK. Default `llm` = `offline-template`
- README already: do not wire `openai` to a paid key; optional `FREE_LLM_KEY` + `FREE_LLM_ENDPOINT`; X drafts only

**Recommend (Grok Build / scaffold owner — this lane does not patch it):**

1. **Stub (keep):** local template is the house default. No network, no key, no spend.
2. **Free path (optional later):** if live generation is wanted, use the OpenAI SDK *as a client* with `baseURL` override — never default `api.openai.com`:
   - Kilo: `baseURL: "https://api.kilo.ai/api/gateway"`, `apiKey: process.env.KILO_API_KEY || "no-key"`, `model: "kilo-auto/free"`
   - Gemini: `baseURL: "https://generativelanguage.googleapis.com/v1beta/openai"`, `apiKey: process.env.GOOGLE_API_KEY`, Flash model only
   - Or env: `FREE_LLM_ENDPOINT` + `FREE_LLM_KEY` with `FREE_ONLY=1` and the allowlist above
3. **Drop unused dep:** if generate.js stays offline, remove `"openai"` from `dependencies` so `npm install` does not pull a paid-vendor SDK.
4. **Refuse:** `OPENAI_API_KEY` against `api.openai.com`. Paid OpenAI = Jeremy yes.

---

## What this lane does not do

- Does not flip Hermes default off `moonshotai/kimi-k3`
- Does not write keys, sign up, enable billing, or buy credits
- Does not post, send email, or spend
- Does not recommend gray gateways (hcnsec etc.) as lookup primary

**Next action ≤1hr (Jeremy):** none required. Kilo needs no setup. Gemini key already named in GEMINI-LANE — use it only if Kilo 503s persist. Do not buy OpenRouter $10 or HF credits.
