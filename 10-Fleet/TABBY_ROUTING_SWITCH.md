# TABBY ROUTING SWITCH — xAI CLI + Kimi K3 verdict + localhost routing

Date: 2026-09-10. Standing rules honored: :1234 NOT bounced, $0 (no paid keys, no rented GPU), no downloads >15GB without fit check.

## 1. Verified sources (evidence, not article claims)

| Item | URL | License | Size / scale | Note |
|---|---|---|---|---|
| xAI coding agent (`grok` CLI/TUI) | https://github.com/xai-org/grok-build | Apache-2.0 (first-party code) | ~26k stars as of 2026-09-10 (article said ~19.6k — stale, repo grew) | Rust TUI + agent runtime, ACP support. Issues/PRs disabled (mirror). Install: `curl -fsSL https://x.ai/cli/install.sh \| bash`. First launch opens browser → grok.com auth (Jeremy action). API-key fallback: `XAI_API_KEY` from console.x.ai. Proxy override exists: `GROK_CLI_CHAT_PROXY_BASE_URL` |
| Kimi K3 weights | https://huggingface.co/moonshotai/Kimi-K3 | **Kimi K3 License** (NOT MIT — article claim is wrong; NVIDIA NIM lists "Modified MIT") | **1.56 TB** repo; 2.8T-param MoE, 104B activated, MXFP4 | Code: https://github.com/MoonshotAI/Kimi-K3. NIM endpoint: https://build.nvidia.com/moonshotai/kimi-k3 |

## 2. FIT VERDICT — Kimi K3 local: NO-FIT ❌ DO NOT DOWNLOAD

- 4070 = 12GB VRAM (12282 MiB, confirmed via nvidia-smi). K3 weights = 1.56 TB, 104B activated params → needs datacenter GPUs (H20/H100 class per eval docs).
- **Route Kimi K3 via API instead — already live:** Hermes default is kimi-k3 (NIM), Kilo/Gemini endpoints live. No action needed.
- Nothing >15GB was downloaded. Nothing was written to the GPU host except this doc.

## 3. Installed

| Component | Status |
|---|---|
| `grok` CLI binary (WSL lab) | ⏳ BLOCKED — `curl \| bash` install tripped execution policy (needs Jeremy consent). One-liner ready: `curl -fsSL https://x.ai/cli/install.sh \| bash && grok --version`. $0. Auth (`grok login` browser flow) is a Jeremy step afterward. |
| :1234 (llama.cpp, Qwen3.5-9B Q4_K, ctx 262k) | ✅ Untouched, verified LIVE 2026-09-10 (`/v1/models` returns Qwen3.5-9B). Never bounced. |

## 4. Localhost routing table (3-tier, per article shape)

| Tier | Route | Endpoint | Use |
|---|---|---|---|
| 1 — local trivial | llama.cpp Qwen3.5-9B | `http://localhost:1234/v1` (OpenAI-compat; Cursor/Cline/Continue already pointed here) | Fast/cheap drafts, completions |
| 2 — API mid | Kimi K3 via NIM + Kilo/Gemini | Existing Hermes/API keys (already live) | Real coding work — K3 is the default for a reason |
| 3 — heavy | Rented GPU | 🔒 REQUIRES Jeremy explicit yes — not provisioned | Only if tier 1–2 demonstrably fail |

`grok` CLI slot (after Jeremy approves install+login): point it at tiers via `GROK_CLI_CHAT_PROXY_BASE_URL=http://localhost:1234/v1` for $0 local runs, or default grok.com auth for frontier runs. No Continue config exists on the WSL side yet (`~/.config/continue/config.yaml` absent) — when Continue is set up, base URL stays `http://localhost:1234/v1`.

## 5. Jeremy actions (only things needing him)

1. Approve `grok` CLI install one-liner (policy-blocked, $0): `curl -fsSL https://x.ai/cli/install.sh | bash`
2. `grok login` (browser → grok.com) — usage bills to his xAI account
3. Optional: say the word if a rented-GPU tier is ever wanted (default: no)
