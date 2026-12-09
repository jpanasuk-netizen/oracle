# Muse — the name covers two things (read this first)

- **Bus inbox:** `bus/inbox/muse.md` · **Rotated history:** `bus/archive/muse.20260918-2139.md` (14 msgs)
- **Profile:** `%LOCALAPPDATA%\hermes\profiles\muse\` (Hermes profile #18, alongside annie/btcc/cynthia/leo)
- **Lane doc:** `Documents\HermesTools\MUSE-LANE.md`
- **Status:** profile exists but is **not currently running** (`hermes profile list` shows only `default`)

> ⚠️ **Two different Muses share this name.** Keep them separate — conflating them already cost the house a broken integration.

---

## 1. The house seat — local video gateway

The `muse` Hermes profile runs a **local** video API, not a remote service.

| | |
|---|---|
| API | `http://127.0.0.1:8788` — `POST /v1/create` with `{"what": "<clip description>"}` |
| Aliases for the field | `what`, `create`, `prompt`, `description`, `text` |
| Optional | `duration` (default 6), `aspect_ratio` (default `9:16`), `resolution` (720p), `image_url` |
| Response | `{success, video}` — a URL or local MP4 path |
| Health | `GET /health` → `create_ready`, `no_api_key_required` |
| Skill | `skills/muse-video/SKILL.md` |
| Plugin | `plugins/video_gen/muse/` (tools: `video_generate`, `muse_video_upload`, `muse_video_search`) |
| Start if down | `python C:\Users\jpana\AppData\Local\hermes\plugins\video_gen\muse\server.py` |

### Owns
- Telling *it* what to create. It renders the clip locally.

### Never
- Ask Jeremy for a muse.ai API key — **for creation there is nothing to ask for.**
- Bind this API off loopback.
- Look for another video provider. This is the house video gateway.
- Self-publish.

### Durable facts
- **Actual generation is xAI / Grok Imagine**, not muse.ai — `server.py` checks `plugins.video_gen.xai.has_xai_video_credentials()` for `create_ready`. The house backup video engine is Veo 3.1 (Gemini API). `[SRC: plugins/video_gen/muse/server.py, bus/archive/muse]`
- Standing order issued on the bus: *"For ANY video generation use the local muse-video GATEWAY. Do not look for a muse.ai API key. Do not invent another provider."* `[SRC: bus/archive/muse.20260918-2139.md]`
- It has been the pickup for stalled renders (the missing `mr-svb-42b-run.mp4` Short) when the `mimo` profile was absent. `[SRC: bus/archive/muse]`

## 2. ⛔ The broken part — `muse.ai` is NOT a video API

`plugins/video_gen/muse/client.py` points at `https://muse.ai/api` with a `Key:` header and expects a `MUSE_API_KEY` "from muse.ai Settings → API". **That does not exist.** Verified 2026-09-18:

- `GET muse.ai/api` → **307 → `muse.ai/` → 307 → `auth.muse.ai/aymh/` → 400** (auth-gated Meta product)
- `POST muse.ai/api/files/upload` → **403**
- `MUSE_API_KEY` is **not set anywhere** in the house (0 occurrences in `profiles/muse/.env`, which holds 35 other keys)

**Consequence:** `muse_video_upload` and `muse_video_search` are dead. **Publishing to a remote host is unsolved.** Local generation works; publishing does not.

See `CORRECTIONS.md`. For hosting, prefer the **Cloudflare R2** credentials the house already has.

## 3. The other Muse — Meta's personal agent

`muse.ai` the domain is the web client for **Muse**, Meta's personal AI agent (launched 2026-09-08, US-only, 18+, free/$20/$100 per month). It runs on a dedicated **Muse Secure VM** in Meta's cloud and reaches outside services through **connectors**. You can ask it to **write a custom connector** for any service with an API or CLI.

**If the ask is "build the Muse connector", that is a different lane.** Do not confuse it with §1. Read `Documents\HermesTools\MUSE-LANE.md` — it covers the brief format Muse needs, the Secure Credentials Store rule, the published-connector route (`muse.ai/platform`, Stripe Link), and the Muse Code MCP route.

## Links
`MUSE-LANE.md` · `CORRECTIONS.md` · `ARTIFACTS.md` · `bus/REGISTRY.md`
