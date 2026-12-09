"""V1 subtitle fix: edge-TTS per-paragraph render -> timing map -> SRT.
$0 path. No publishing. Outputs V1_archegos_fixed.srt + offsets json.
"""
import asyncio, json, re, subprocess, sys
from pathlib import Path
import edge_tts

BASE = Path(r"C:/Users/jpana/Documents/HermesVault/50-YouTube/machine-room")
WORK = BASE / "work" / "v1_fix"
WORK.mkdir(parents=True, exist_ok=True)
VOICE = "en-US-GuyNeural"
RATE = "-4%"

script = (BASE / "V1_archegos_script.md").read_text(encoding="utf-8")
# narration = lines 7..37 (between the --- fences), strip (pause) markers
lines = script.splitlines()
paras = []
for ln in lines:
    s = ln.strip()
    if s.startswith("|") or s.startswith("#") or not s:
        continue
    if s == "---":
        continue
    if s.startswith("SOURCES") or s.startswith("NOTE:") or s.startswith("THE MACHINE ROOM") \
            or s.startswith("Narration script") or s.startswith("(Fact-checked"):
        continue
    paras.append(s)
paras = [re.sub(r"\(pause\)", "", p).strip() for p in paras]
paras = [p for p in paras if p]
print(f"{len(paras)} narration paragraphs")

def chunks_of(text, max_words=9):
    words = text.split()
    out, cur = [], []
    for w in words:
        cur.append(w)
        # break at sentence end or length
        if len(cur) >= max_words and w.endswith((".", "!", "?")):
            out.append(" ".join(cur)); cur = []
        elif len(cur) >= max_words + 3:
            out.append(" ".join(cur)); cur = []
    if cur:
        out.append(" ".join(cur))
    return out

async def render():
    offsets = []
    t = 0.0
    for i, p in enumerate(paras):
        mp3 = WORK / f"p{i:02d}.mp3"
        c = edge_tts.Communicate(p, VOICE, rate=RATE)
        await c.save(str(mp3))
        # duration via ffprobe
        r = subprocess.run(["ffprobe", "-v", "quiet", "-show_entries", "format=duration",
                            "-of", "csv=p=0", str(mp3)], capture_output=True, text=True)
        dur = float(r.stdout.strip().splitlines()[-1])
        # add small inter-paragraph gap
        offsets.append({"idx": i, "start": t, "dur": dur, "text": p})
        t += dur + 0.35
    return offsets

def fmt(ts):
    h = int(ts // 3600); m = int(ts % 3600 // 60); s = ts % 60
    return f"{h:02d}:{m:02d}:{s:06.3f}".replace(".", ",")

offsets = asyncio.run(render())
total = offsets[-1]["start"] + offsets[-1]["dur"]
print(f"total narration ~{total/60:.1f} min")

srt_n = 0
srt_lines = []
for o in offsets:
    chs = chunks_of(o["text"])
    weights = [len(c) for c in chs]
    wsum = sum(weights)
    cur = o["start"]
    for c, w in zip(chs, weights):
        d = o["dur"] * (w / wsum)
        srt_n += 1
        srt_lines.append(f"{srt_n}\n{fmt(cur)} --> {fmt(min(cur + d, o['start'] + o['dur']))}\n{c}\n")
        cur += d
srt_path = BASE / "V1_archegos_fixed.srt"
srt_path.write_text("\n".join(srt_lines), encoding="utf-8")
(WORK / "offsets.json").write_text(json.dumps(offsets, indent=1), encoding="utf-8")
# full narration audio concatenated
concat = WORK / "concat.txt"
concat.write_text("\n".join(f"file 'p{i:02d}.mp3'" for i in range(len(paras))), encoding="utf-8")
print("SRT:", srt_path, f"({srt_n} cues)")
