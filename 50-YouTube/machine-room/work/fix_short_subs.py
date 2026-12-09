#!/usr/bin/env python3
"""Fix Machine Room Shorts subtitles: old burned-in subs clip off left/right
edges and sit flush at the bottom.

Pipeline per short (all local, $0):
 1. Transcribe audio with local faster-whisper -> timed word cues
 2. Group cues into <=2-line, <=22-char wrapped caption cues
 3. Cover the old subtitle zone with a blurred+darkened bottom band
 4. Burn the new wrapped ASS captions into the safe zone (MarginV 150)
Originals preserved; output goes to shorts_fixed/.
"""
import os
import re
import subprocess
import sys
from faster_whisper import WhisperModel

FFMPEG = "ffmpeg"
FFPROBE = "ffprobe"

SHORTS_DIR = r"C:\Users\jpana\Documents\HermesVideosPull\machine-room-renders\shorts"
OUT_DIR = r"C:\Users\jpana\Documents\HermesVideosPull\machine-room-renders\shorts_fixed"

SHORTS = [
    "V2_short_1_hook.mp4",
    "V2_short_2_meat.mp4",
    "V2_short_3_payoff.mp4",
    "V3_short_1_hook.mp4",
    "V3_short_2_meat.mp4",
    "V3_short_3_payoff.mp4",
]

MODEL_SIZE = "small"        # good accuracy/speed on CPU for 60s clips
MAX_CHARS = 22
MAX_LINES = 2
MAX_GAP = 0.7               # seconds; split cues on bigger gaps
MAX_CUE_DUR = 3.5

ASS_HEADER = """[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 2
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Sub,Arial,66,&H00FFFFFF,&H00FFFFFF,&H00101010,&HC8000000,-1,0,0,0,100,100,0,0,1,4,2,2,70,70,150,1
"""


def ts_to_ass(t: float) -> str:
    h = int(t // 3600); m = int(t % 3600 // 60); s = t % 60
    return f"{h}:{m:02d}:{s:05.2f}"


def wrap(words):
    lines, cur = [], ""
    for w in words:
        if cur and len(cur) + 1 + len(w) <= MAX_CHARS:
            cur += " " + w
        else:
            if cur:
                lines.append(cur)
            cur = w
        if len(lines) == MAX_LINES:
            break
    if cur and len(lines) < MAX_LINES:
        lines.append(cur)
    return "\\N".join(lines)


def transcribe(media: str):
    model = WhisperModel(MODEL_SIZE, device="cpu", compute_type="int8")
    segs, _ = model.transcribe(media, word_timestamps=True, vad_filter=True)
    words = []
    for seg in segs:
        for w in (seg.words or []):
            txt = w.word.strip()
            if txt:
                words.append((w.start, w.end, txt))
    return words


def build_cues(words):
    cues, cur, start = [], [], None
    end = 0.0
    for ws, we, txt in words:
        if start is None:
            start = ws
        if cur and (ws - end > MAX_GAP or we - start > MAX_CUE_DUR
                    or sum(len(c) + 1 for c in cur) + len(txt) > MAX_CHARS * MAX_LINES):
            cues.append((start, end, " ".join(cur)))
            cur, start = [], ws
        cur.append(txt)
        end = we
    if cur:
        cues.append((start, end, " ".join(cur)))
    return cues


def write_ass(cues, path):
    with open(path, "w", encoding="utf-8-sig") as f:
        f.write(ASS_HEADER + "\n[Events]\n")
        f.write("Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n")
        for s, e, text in cues:
            f.write(f"Dialogue: 0,{ts_to_ass(s)},{ts_to_ass(e)},Sub,,0,0,0,,{wrap(text.split())}\n")


def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    fail = []
    for name in SHORTS:
        src = os.path.join(SHORTS_DIR, name)
        if not os.path.exists(src):
            print("SKIP missing", name); continue
        print(f"== {name}")
        words = transcribe(src)
        if not words:
            print("  no speech detected, copying as-is"); 
            subprocess.run(["cp", src, os.path.join(OUT_DIR, name)])
            continue
        cues = build_cues(words)
        print(f"  {len(words)} words -> {len(cues)} cues")
        ass = os.path.join(OUT_DIR, name.rsplit(".", 1)[0] + ".ass")
        write_ass(cues, ass)

        dst = os.path.join(OUT_DIR, name)
        # Run ffmpeg with CWD=OUT_DIR + RELATIVE ass path (Windows path colons
        # break the ass filter option parser).
        ass_rel = os.path.basename(ass)
        # 1) blur+darken old subtitle zone (bottom 300px), 2) burn new ASS on top
        vf = (
            "split=2[bg][fg];"
            "[bg]crop=1080:330:0:1590,boxblur=18:3,eq=brightness=-0.25[bband];"
            "[fg][bband]overlay=0:1590[base];"
            f"[base]ass={ass_rel}"
        )
        r = subprocess.run([
            FFMPEG, "-y", "-v", "error", "-i", src,
            "-filter_complex", vf,
            "-c:v", "libx264", "-preset", "medium", "-crf", "19",
            "-c:a", "copy", "-movflags", "+faststart", dst,
        ], capture_output=True, text=True, cwd=OUT_DIR)
        if r.returncode == 0:
            print("  OK ->", dst)
        else:
            fail.append(name)
            print("  FAIL:", r.stderr[-300:])
    return 1 if fail else 0


if __name__ == "__main__":
    sys.exit(main())
