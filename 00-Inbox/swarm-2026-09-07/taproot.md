# taproot — swarm 2026-09-07

Lane: WSL lab / 4070. xAI-only. No Vyce. No send/spend/post. No long job started. No llama bounce.

Checked 2026-09-07 ~23:12 CT. Numbers from `nvidia-smi` (Windows + WSL) and CTranslate2 in the existing MoneyPrinterTurbo venv. No invented tok/s.

---

## PRIMARY — a004e18b GPU transcribe

Ticket: queue `blakefakhoury` “how to get a YouTube cms” (tweet 2096754276882333840). CPU `faster_whisper` timed out at 120s. Needs GPU or chunking. Evidence gate. **No transcript claimed.**

### Source file (exists)

| check | result |
|---|---|
| path | `C:\Users\jpana\Documents\HermesVault\transcripts\blakefakhoury_youtube_cms.mp4` |
| size | 33,070,758 bytes |
| duration | 503.060317 s (~8.4 min) |
| stub | `transcripts\transcribe_blake.py` — `WhisperModel("base", device="cpu")`, `video_path` undefined |

### GPU pulse (brief)

Windows `nvidia-smi`:

```
NVIDIA GeForce RTX 4070, driver 610.74, 12282 MiB total, 2791 used / 9222 free, 21% util, compute 8.9
```

WSL default `Ubuntu-22.04` (Running, hostname LightBringer, Ubuntu 22.04.5, Python 3.10.12):

- `/usr/lib/wsl/lib/nvidia-smi` + `libcuda.so` present
- GPU 0 UUID `GPU-ba469069-049d-d4ff-f475-deaf0ae51187`
- 12282 MiB, 2773 used / 9240 free, 10% util, compute 8.9
- compute-apps: **empty**
- `:1234` / `:3001`: **not listening**
- no `faster_whisper` in system python or hermes/annie/taproot venvs on this distro

WSL lab distro `Ubuntu` (was **Stopped**; probe started it; Ubuntu 24.04.1, Python 3.12.3):

- same 4070 visible (2645 used / 9368 free at probe; 53% util spike, no compute pid)
- hermes-agent venv **exists**: `/home/jpanasuk/.hermes/hermes-agent/venv/bin/python`
- that venv: **no** `faster_whisper`
- `:1234` not listening here either
- systemd user session failed to start (`jpanasuk`) — noted, not repaired

**llama.cpp HOLD honored.** Did not compose-up, rename, or bounce `:1234`. It is simply down right now (~2.6–2.8 GiB VRAM is desktop/WDDM, not a listed CUDA app).

### Can the 4070 run faster-whisper?

**Yes.** Ada 8.9, 12 GB, ~9 GB free. CTranslate2 already sees the card from the existing Windows venv:

```
C:\Users\jpana\Documents\HermesTools\MoneyPrinterTurbo\.venv\Scripts\python.exe
Python 3.11.15
faster_whisper 1.1.0
ctranslate2 4.8.2
cuda_count 1
cuda compute types: float16, bfloat16, float32, int8, int8_float16, int8_bfloat16, int8_float32
```

Cached Hub weights (no download needed for house `small`):

- `models--Systran--faster-whisper-small` (+ `.en`)
- also `base`, `tiny` (and `.en`)

VRAM: `small` + `float16` is ~1–2 GB. Fits beside current ~2.8 GB used. Do **not** load `large-v3` unless Jeremy asks. Queue rule remains `small`. GPU `float16` (or `int8_float16` if we want the house int8 flavor on CUDA). 503 s on `small`/CUDA should be well under the old 120 s CPU cap — still **not started**.

WSL can see the GPU; WSL does **not** currently have `faster_whisper` installed. Do not pip-install this turn (network + venv mutation). Use the Windows MPT venv that already has CUDA CT2.

### Draft command (DO NOT RUN)

PowerShell, overnight-not-required (8.4 min, GPU). One job. Writes markdown next to the mp4. Does not touch llama.

```powershell
$py  = "C:\Users\jpana\Documents\HermesTools\MoneyPrinterTurbo\.venv\Scripts\python.exe"
$vid = "C:\Users\jpana\Documents\HermesVault\transcripts\blakefakhoury_youtube_cms.mp4"
$out = "C:\Users\jpana\Documents\HermesVault\transcripts\blakefakhoury_youtube_cms.md"
# DRAFT ONLY — do not start from this swarm
& $py -c @"
from faster_whisper import WhisperModel
from datetime import datetime
vid = r'$vid'
out = r'$out'
model = WhisperModel('small', device='cuda', compute_type='float16')
segments, info = model.transcribe(vid, language='en', beam_size=5, vad_filter=True)
lines = []
for s in segments:
    lines.append(f'[{s.start:.1f}s] {s.text.strip()}')
body = '\n'.join(lines)
header = '''# how to get a YouTube cms
- Source: https://x.com/blakefakhoury/status/2096754276882333840
- Local video: ``C:\\Users\\jpana\\Documents\\HermesVault\\transcripts\\blakefakhoury_youtube_cms.mp4``
- ASR: faster-whisper ``small``, device=``cuda``, compute_type=``float16``, language=``%s`` (prob=%.3f), vad_filter=true, beam_size=5
- Transcribed: %s
- Evidence rule: transcript body is ASR-only. No wording invented or cleaned.

## Transcript

''' % (info.language, info.language_probability, datetime.now().strftime('%Y-%m-%d'))
open(out, 'w', encoding='utf-8').write(header + body + '\n')
print('wrote', out, 'segs', len(lines), 'lang', info.language)
"@
```

WSL equivalent (same venv via `/mnt/c`, still draft):

```bash
# DRAFT ONLY — do not start
/mnt/c/Users/jpana/Documents/HermesTools/MoneyPrinterTurbo/.venv/Scripts/python.exe -c '...'
```

If CUDA load fails, fall back is ffmpeg 60 s slices + `small`/`cpu`/`int8` — annie lane, not this seat. Do not invent the transcript either way.

---

## hermes-bot WSL coding overlap

**Yes, overlap exists. Split is clean for this ticket.**

| seat | owns | this job |
|---|---|---|
| **taproot** | LightBringer `Ubuntu` (not `Ubuntu-22.04`), 4070, llama HOLD, GPU jobs | run/queue CUDA whisper when Jeremy says go |
| **hermes-bot** | Hermes CLI `~/.local/bin/hermes`, bus glue, WSL coding continuity | **not** the GPU job; do not bounce llama for whisper |
| **annie** | `~/annie-scratch` ML ramp | chunking plan if CUDA blocked |
| **thetubebot** | Machine Room / CMS content use | queue + checklist, not VRAM |

hermes-bot’s own swarm note already parks `a004e18b` on thetubebot + taproot. Hermes venv on lab Ubuntu has no `faster_whisper`. No coding conflict unless someone `pip install`s into that venv — don’t. Lab `Ubuntu` was Stopped at check; default `Ubuntu-22.04` is the live WSL. Do not mix Tabby ↔ Taproot. Do not treat `Ubuntu-22.04` docker (`open-seo`, `polybot-*` seen Up on that distro) as the llama stack.

---

## SKIP — remaining OPEN (not WSL/4070)

| id | task | why SKIP |
|---|---|---|
| `02386be3` | BkashJosi agency model on bot-bus | fleet proposal. hermes-bot / grok-build. jeremy-yes. No GPU. |
| `399dd57c` | startup-ideas-scaffold `generate.js` + Hermes wiring | grok-build coding. Hermes *lane wiring* is hermes-bot if anyone codes it; not 4070. No post. |
| `6002a606` | parasite SEO SERP audit | seo-bot / evidence. Not lab. |
| `7cfbda12` | BTCC strategy card + flowchart | btcc paper. Not lab. |
| `8e7ec6df` | leopardracer extract + repurpose | bizdevideabot. No send. |
| `ce73d0f1` | free-tier LLM API for Hermes lookups | freemodelsbot. Remote free keys, not local 4070. No card. |
| `de7849e9` | SEO seed keywords from live sites | cynthia / seo-bot. |
| `eabbba51` | install agency-agents into fleet | pair of `02386be3`. Do not install 273 specialists. jeremy-yes. |
| `ed9d56b5` | RitOnchain tweet → BTCC journal | btcc evidence. |
| `f2fc0c53` | Machine Room Shorts quota retry | thetubebot. No upload from this seat. No GPU needed. |

---

## Lane close

4070 is up, CUDA is real, `small` is cached, VRAM is free enough. Job is a 503 s GPU whisper, not overnight. **Draft only — not started.** llama stays untouched.
