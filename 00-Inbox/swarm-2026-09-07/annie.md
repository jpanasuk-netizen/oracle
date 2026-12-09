## annie

Lane: Scratch / ML ramp (annie-scratch only). xAI-only. No send/spend/post. jeremy-yes = draft only. No transcript invented. No long ASR run this seat.

### a004e18b — GPU-or-chunk plan (NOT transcribed)

Ticket: blakefakhoury YouTube CMS video. `transcribe_blake.py` used faster-whisper `base` on **CPU** and timed out at **120s**. Draft a GPU-or-chunking plan. Do not invent a transcript.

**Status: PLAN ONLY.** No `blakefakhoury_youtube_cms.md` / `.txt` body. ASR not run past a 5.7s CUDA model-load smoke test.

#### Evidence (2026-09-07, short commands only)

| check | result |
|---|---|
| path | `C:\Users\jpana\Documents\HermesVault\transcripts\blakefakhoury_youtube_cms.mp4` |
| exists | yes |
| size | 33,070,758 bytes (31.5 MiB; ticket ~33MB) |
| mtime | 2026-09-07 18:55:22 |
| duration | **503.060317 s (~8.38 min)** via ffprobe |
| streams | h264 1280×720 + aac 44100 stereo |
| sibling script | `transcripts\transcribe_blake.py` (broken; see below) |
| output transcript | **none** (do not invent) |

**GPU / CUDA (Windows `nvidia-smi`):**

```
NVIDIA GeForce RTX 4070  |  12282 MiB  |  driver 610.74  |  CUDA UMD 13.3
used ~2709–3315 MiB  |  free ~8.7–9.5 GiB  |  util ~22–32%  |  WDDM
compute apps: none (only C+G desktop)
```

Query-form `nvidia-smi --query-gpu=...` failed (exit 1) on this host; default `nvidia-smi` succeeded. Card is up.

**WSL (Ubuntu 22.04.5, host LightBringer):** same 4070, compute_cap **8.9**, 8698 MiB free. `ss` showed **nothing on :1234**. No WSL faster-whisper: `~/annie-scratch/.venv`, `~/.hermes/hermes-agent/venv`, `~/taproot/.venv` all **MISSING**. WSL `/usr/bin/python3` 3.10.12 has no ctranslate2 / faster_whisper.

**Windows Python that actually has CUDA whisper:**

| interpreter | result |
|---|---|
| default `python` 3.14.6 (`pythoncore-3.14-64`) | no torch, no ctranslate2, no faster_whisper |
| hermes-agent **venv** 3.11.16 | **faster_whisper 1.2.1**, **ctranslate2 4.8.1**, `get_cuda_device_count() = 1` |
| hermes-agent runtime 3.11 (no venv) | no fw / ct2 |

ct2 CUDA compute types: `float16`, `float32`, `bfloat16`, `int8`, `int8_float16`, `int8_bfloat16`, `int8_float32`.

HF cache already has `Systran/faster-whisper-base` (plus `base.en`, `small`, `small.en`, `tiny`, `tiny.en`). ffmpeg/ffprobe on PATH (WinGet links).

**Smoke test (no transcribe):** hermes venv loaded `WhisperModel("base", device="cuda", compute_type="float16")` → `device_ok cuda float16 base` in **5728 ms**. That is the only CUDA ASR action this seat took.

#### Why CPU timed out at 120s

`transcribe_blake.py` as on disk:

1. **`video_path` never defined** (`sys` imported, `argv` unused). After model load it would `NameError` — unless a caller injected the name.
2. **`device="cpu"` hardcoded.** 8.4 min h264 on CPU `base` beam_size=5 is routinely >120s (house already saw whisper timeout on a 9-min Machine Room V1).
3. **Loop `break` after `seg.start >= 30`.** Even a successful run would abort the generator ~30s in; `full` would not be full.
4. Tool wrapper timeout **120s** is the kill, not an ASR error. Next run needs **timeout ≥ 600s**.

House convention on other vault transcripts (`diego`, `florian`, `natecurtiss`, …): faster-whisper **`small` / CPU / int8 / vad_filter / beam 5**. This ticket’s script is **`base`**. Plan below uses **GPU `base` float16** to match the ticket script; optional quality pass is GPU `small` float16 (still tiny on 12GB). Do not mix a CPU-small overnight job with this GPU run.

STACK.md: llama.cpp **:1234 DO NOT BOUNCE**. :1234 was not listening in the WSL probe. GPU `base` is ~1 GiB; 8.7+ GiB free. Whisper can share the 4070. Do not kill llama if it comes back.

#### Path A — preferred: GPU (hardware + fw CUDA proven)

Do **not** use default `python`. Use hermes venv. Extract 16 kHz mono WAV first so ASR is not decoding 33MB h264.

**1. WAV (seconds, not ASR):**

```
ffmpeg -y -i "C:\Users\jpana\Documents\HermesVault\transcripts\blakefakhoury_youtube_cms.mp4" -vn -ac 1 -ar 16000 -c:a pcm_s16le "C:\Users\jpana\Documents\HermesVault\transcripts\_scratch\blake.wav"
```

**2. ASR (timeout 600s, one process, not concurrent with TRANSCRIPTION_QUEUE overnight jobs):**

Interpreter: `C:\Users\jpana\AppData\Local\hermes\hermes-agent\venv\Scripts\python.exe`

```python
from faster_whisper import WhisperModel

wav = r"C:\Users\jpana\Documents\HermesVault\transcripts\_scratch\blake.wav"
out = r"C:\Users\jpana\Documents\HermesVault\transcripts\blakefakhoury_youtube_cms.md"
model = WhisperModel("base", device="cuda", compute_type="float16")
segments, info = model.transcribe(
    wav, beam_size=5, vad_filter=True, language="en"
)
lines = [f"[{seg.start:.1f}s] {seg.text.strip()}" for seg in segments]
# write house header + "## Transcript" + lines
# header must record: device=cuda, compute_type=float16, model=base,
# language + probability from info, duration 503.06s, ASR-only evidence rule
```

Expected wall: model already cached + 5.7s load + GPU `base` on 8.4 min ≈ **well under 2 min** after WAV extract. If a 120s wrapper is the only runner, **do not start** — it will look like another timeout even on GPU warmup+decode. Use 600s.

**Output contract (match `transcripts/diego_exits_ugc.md`):**

- Header metadata only. Body = ASR text with timestamps. **No invented / “cleaned” wording.**
- Filename: `transcripts/blakefakhoury_youtube_cms.md`
- Do not put YouTube CMS copy into CONNECT (HARD RULE).

**VRAM etiquette:** one whisper at a time. If llama.cpp is back on :1234, still OK for `base` float16; skip GPU `small` if free VRAM < 4 GiB. Never bounce :1234.

**If CUDA load fails** (ct2 cuda_n drops to 0, WDDM TDR, OOM): stop Path A, go Path B. Do not sit on a hung GPU process.

#### Path B — fallback: ffmpeg 60s slices + whisper `base` CPU int8

Use only if Path A cannot load CUDA. Same hermes venv. Same WAV first.

503.06 s → **9 slices** (8×60s + last ~23.06s).

```
$wav = "C:\Users\jpana\Documents\HermesVault\transcripts\_scratch\blake.wav"
$dir = "C:\Users\jpana\Documents\HermesVault\transcripts\_scratch\blake_chunks"
# i = 0..8
ffmpeg -y -ss <i*60> -t 60 -i $wav -c copy "$dir\blake_<i>.wav"
```

Per chunk (timeout 120s **each** is OK on CPU `base` for 60s audio; do **not** wrap the whole 9-chunk loop in 120s):

```python
WhisperModel("base", device="cpu", compute_type="int8")
# transcribe chunk i; add (i*60) to every seg.start / seg.end
# append; do not drop the 30s break-bug
```

Stitch in time order. Overlaps: none if `-ss` on WAV with `-c copy` (decoded PCM, cut is sample-accurate enough for 60s). Last chunk ends at 503.06.

If even 60s CPU `base` exceeds 120s: drop to `tiny` int8 for the chunk, flag that chunk in the header as `tiny`, do not silently mix models in the body without a note.

#### Do not

- Do not invent a transcript or “summary of what Blake probably said.”
- Do not run the 8.4 min job inside a 120s tool timeout.
- Do not use Windows `python` 3.14.
- Do not start WSL whisper until annie-scratch venv exists (it does not).
- Do not bounce llama.cpp :1234.
- Do not concurrent with eddieeizner / twetsfyp overnight queue (`50-YouTube/TRANSCRIPTION_QUEUE.md` — those files are not even downloaded).
- Do not put this video in CONNECT copy.
- Do not write campaign files under `C:\resumes` from this ticket.

#### Next owner

Annie/taproot run Path A with 600s timeout (or Path B if CUDA load fails). thetubebot consumes the md after it exists. This file is the plan, not the transcript.

---

### SKIP — remaining OPEN (not annie-scratch / not this ML job)

| id | task (one line) | why SKIP |
|---|---|---|
| `02386be3` | BkashJosi agency-agents → fleet model | hermes-bot / Leo desks. Not scratch ML. |
| `399dd57c` | startup-ideas-scaffold generate.js + X-post | grok-build. xAI-only. No post. |
| `6002a606` | Parasite SEO vs live-site seeds | seo-bot. |
| `7cfbda12` | BTCC top-10 strategy card | btcc paper. |
| `8e7ec6df` | leopardracer extract + drafts | bizdevideabot. No send. |
| `ce73d0f1` | Free-tier LLM API for Hermes lookups | freemodelsbot. Not annie-scratch. |
| `de7849e9` | SEO seed keywords from live sites | seo-bot / cynthia. |
| `eabbba51` | Implement agency-agents into fleet | hermes-bot. Do not install 273 agents. |
| `ed9d56b5` | RitOnchain tweet → BTCC journal | btcc. |
| `f2fc0c53` | Queue remaining Machine Room Shorts | thetubebot. Upload = post; jeremy-yes. |

`ce73d0f1` is inference-adjacent, not an annie-scratch ramp. Left to freemodelsbot.

### Count

OPEN 11 · in-lane 1 (`a004e18b` PLAN) · SKIP 10 · transcript 0 · send 0 · spend 0 · post 0

Evidence this seat: nvidia-smi (4070 up), ffprobe (503.06s), hermes venv ct2 cuda_n=1, WhisperModel CUDA load 5728 ms, WSL probe (no fw venv). **No ASR text.**
