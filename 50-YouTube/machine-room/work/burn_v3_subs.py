#!/usr/bin/env python3
"""Stage 2 (Hermes venv): transcribe the new narration on the muxed V3
files and burn wrapped subtitles, using fix_short_subs logic."""
import os, subprocess, sys

WORK = r"C:\Users\jpana\Documents\HermesVault\50-YouTube\machine-room\work"
OUT_DIR = r"C:\Users\jpana\Documents\HermesVideosPull\machine-room-renders\shorts_fixed"
sys.path.insert(0, WORK)
from fix_short_subs import transcribe, build_cues, write_ass

for name in ["V3_short_2_meat", "V3_short_3_payoff"]:
    src = os.path.join(OUT_DIR, name + "_audio.mp4")
    words = transcribe(src)
    print(name, len(words), "words")
    cues = build_cues(words)
    ass = os.path.join(OUT_DIR, name + ".ass")
    write_ass(cues, ass)
    dst = os.path.join(OUT_DIR, name + ".mp4")
    ass_rel = os.path.basename(ass)
    vf = (
        "split=2[bg][fg];"
        "[bg]crop=1080:330:0:1590,boxblur=18:3,eq=brightness=-0.25[bband];"
        "[fg][bband]overlay=0:1590[base];"
        f"[base]ass={ass_rel}"
    )
    r = subprocess.run(["ffmpeg","-y","-v","error","-i",src,
        "-filter_complex",vf,
        "-c:v","libx264","-preset","medium","-crf","19",
        "-c:a","copy","-movflags","+faststart",dst],
        capture_output=True,text=True,cwd=OUT_DIR)
    print(" ", "OK" if r.returncode==0 else "FAIL "+r.stderr[-300:])
