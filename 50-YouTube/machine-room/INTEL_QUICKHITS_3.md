
## TechElyra 10 AI tools (2026-09-06) — gap-check vs house
VEED/Synthesia/Descript/Riverside = paid; our $0 stack covers the jobs (MPT+PIL+edge-TTS+ffmpeg).
Worth noting only: **Vozo (AI dubbing/translation)** — multi-language dub leverage from vampScally intel; $0 alternative = edge-TTS already supports 40+ locales. Skip all; no gaps.
Conclusion: the listicle validates our $0 stack covers the paid-tool landscape.

## polydao graph store (2026-09-06) — ADOPT for MemCore design
Append-only JSONL store: one log per day (sealed daily), sha256 blobs (free dedup), derived DuckDB index (safe to delete + rebuild), writers append-only (extractor/linker/checker), human approves merges, corrections APPENDED not overwritten.
**This is the missing MemCore implementation spec.** Corrections outvote wrong claims by append-order — no editing history.
Action: MemCore.md gets superseded by this log-based design when we build the write-back layer.
