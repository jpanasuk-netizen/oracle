---
title: Local AI - Heretic Inkling 2 Mini
tags: [local-ai, heretic, llama-cpp, inkling, lightbringer, open-webui]
created: 2026-11-28
status: working
---
# Local AI - Heretic Inkling 2 Mini

Part of [[House - Index]]. Built 2026-11-28 for Jeremy on LightBringer (RTX 4070 12 GB, 32 GB RAM).

## What it is
- **Inkling-2-Mini-Heretic** (Thinking Machines Inkling 2 Mini, MoE, Apache 2.0) decensored with p-e-w/heretic. Source: `mradermacher/Inkling-2-Mini-Heretic-GGUF` (base `JoaoZaokk/Inkling-2-Mini-Heretic`), quant **Q4_K_M**, 17,478,095,136 bytes.
- Runs fully local, no cloud, no key.

## Where it lives (all on C:)
- Model: `C:\models\heretic\Inkling-2-Mini-Heretic.Q4_K_M.gguf`
- Runtime: `C:\models\heretic\runtime\llama.cpp-b12843\llama-server.exe` (llama.cpp b12843, CUDA 12.4 build)
- Launcher + scripts: `C:\Users\jpana\heretic-launcher\` (`heretic.py` start/chat, `heretic-stop.py`, `heretic.ico`, `heretic-stop.ico`, `server.log`, `heretic.pid`, `bench.txt`)
- Desktop shortcuts (OneDrive-redirected desktop): `HERETIC.lnk` (start + styled chat) and `HERETIC STOP.lnk` (stops only the Heretic llama-server, matched by its gguf path; never touches other llama/Hermes processes or port 8080).

## API
- OpenAI-compatible: `http://127.0.0.1:8091/v1`, model id / alias **`inkling-2-mini-heretic`**. Port 8080 is Hermes, never used.

## Open WebUI
- Connection added to the Open WebUI database (`D:\OpenWebUI\data\webui.db`, config keys `openai.api_base_urls/api_keys/api_configs`) as a 3rd OpenAI connection: `http://127.0.0.1:8091/v1`, tagged local/heretic. Existing connections untouched. Backup of the DB: `C:\Users\jpana\heretic-launcher\owui-backup\`.
- Open WebUI must be restarted to pick it up. The model appears only while HERETIC is running. Not checked in the UI itself (needs Jeremy's login); the endpoint itself was verified (`/v1/models` returns the alias, chat answers).

## 12 GB offload flags (locked in launcher)
`llama-server -m <gguf> -c 8192 -fa on -t 8 -b 512 -ub 512 --parallel 1 --fit off -ngl 99 --n-cpu-moe 14 --jinja --alias inkling-2-mini-heretic --port 8091`
- The MoE experts of the first 14 layers stay in system RAM; everything else on the GPU. Don't raise context much: VRAM sits near 11.5 of 12.3 GB.
- Auto-fit (`--fit on`, ctx 12288) overcommitted RAM/VRAM and gave 1.3 tok/s.

## Measured speed (tok/s generate, cold start excluded)
| config | gen tok/s |
|---|---|
| auto-fit first run (cold, RAM thrashing) | 1.3 |
| all experts on CPU | 5.2 |
| n-cpu-moe 16 + q8 KV | 4.6 |
| n-cpu-moe 14 (bench) | 5.7 |
| n-cpu-moe 14, warm, via the shortcut | 11.1 (first request after load 3.9) |
RAM pressure from other apps (Chrome etc.) is the main limiter; close tabs for best speed.

## How to start / stop
- Start: double-click **HERETIC** (loads in ~30-60 s, then chat; `/quit` leaves the model serving for Open WebUI, `/stop` unloads).
- Stop: double-click **HERETIC STOP**.

## Model inventory (LightBringer, 2026-11-28)
| model | where | runtime | Heretic? |
|---|---|---|---|
| Inkling-2-Mini-Heretic Q4_K_M | C:\models\heretic | llama.cpp | **yes** |
| qwen3-embedding-0.6b.gguf (embeddings only) | C:\Users\jpana\.kiro\crew\models | Kiro crew | no (embedding model, no Heretic version applicable) |
| kimi-k3:cloud, minimax-m3:cloud | Ollama cloud (not downloaded) | Ollama | no (remote) |
No other local chat models found on C:, D:, LM Studio, Ollama, Hugging Face cache or Open WebUI's folders. The WSL Hermes stack's disk was not fully scanned. D:\OpenWebUI has an older llama.cpp (b10107, CPU only) and no models. Nothing deleted.
