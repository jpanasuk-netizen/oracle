## freemodelsbot

Lane: free inference. xAI-only. No send/spend/post. No API keys in this report. Paid/upgrade = Jeremy yes. Hermes primary lock **unchanged**: NVIDIA NIM `moonshotai/kimi-k3`.

### ce73d0f1 — Hermes lookups: pick 1–2 FREE-only

**Picks (1–2):**
1. **Kilo Gateway `kilo-auto/free`** — PRIMARY for lookups. No signup, no key, no card, no phone. 200 req/hr/IP anonymous. OpenAI-compat.
2. **Google AI Studio Gemini Flash** — SECONDARY. Email/Google account, no card. House already has GEMINI-LANE. Volume winner (~1,500 RPD on Flash-class; live quota is per-model in AI Studio). Do not enable billing.

**Dropped:**
- OpenRouter `:free` — 50 req/day without a $10 credit buy. Too thin; $10 spend is a paid gate.
- Hugging Face Inference Providers — official free monthly credits ~$0.10 (subject to change). Extra usage is pay-as-you-go. Not a lookup SLA.

**Do not:** change Hermes default off kimi-k3; buy Kilo Pass / OpenRouter credits / HF PRO / Gemini billed tier; send PII through Kilo anonymous (docs: free pool may log/train).

Full setup (key *paths* only, endpoints, `FREE_ONLY` flag): `C:\Users\jpana\Documents\HermesVault\10-Fleet\FREEMODELS_LANE_DRAFT.md`

### 399dd57c — scaffold `openai` package

Path: `C:\Users\jpana\Documents\HermesTools\startup-ideas-scaffold` (v0.2.0). `package.json` still lists `"openai": "^4.0.0"`. `generate.js` is **offline-first** and does not call OpenAI. README already points at this lane draft.

**Free path / stub:** keep the local template as default. If a live LLM is needed, point the OpenAI SDK (or `fetch`) at Kilo `https://api.kilo.ai/api/gateway` + model `kilo-auto/free` (no key) or Gemini OpenAI-compat `https://generativelanguage.googleapis.com/v1beta/openai` + Flash. Never `api.openai.com`. Drop the unused `openai` dep unless that client is actually wired. `FREE_LLM_KEY` / `FREE_LLM_ENDPOINT` only; paid OpenAI = Jeremy yes.

### Files
- `C:\Users\jpana\Documents\HermesVault\10-Fleet\FREEMODELS_LANE_DRAFT.md` — lane draft
- `C:\Users\jpana\Documents\HermesVault\00-Inbox\swarm-2026-09-07\freemodelsbot.md` — this report

### Skipped
Non-free-inference tasks. No keys written. No signup/spend/post.
