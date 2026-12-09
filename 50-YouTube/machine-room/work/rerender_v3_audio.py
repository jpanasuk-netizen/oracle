#!/usr/bin/env python3
"""Re-render V3_short_2_meat and V3_short_3_payoff: generate edge-tts
narration, mux over the silent track, then burn wrapped subtitles."""
import asyncio, os, subprocess, sys

SHORTS_DIR = r"C:\Users\jpana\Documents\HermesVideosPull\machine-room-renders\shorts"
OUT_DIR = r"C:\Users\jpana\Documents\HermesVideosPull\machine-room-renders\shorts_fixed"
WORK = r"C:\Users\jpana\Documents\HermesVault\50-YouTube\machine-room\work"
sys.path.insert(0, WORK)
# This file only runs the TTS+mux stage (py -3.14 has edge-tts but not
# faster_whisper); subtitle burn runs later with the Hermes venv python.

VOICE = "en-US-AndrewMultilingualNeural"
RATE = "+0%"

SCRIPTS = {
    "V3_short_2_meat": (
        "Here's the exact mechanics of how a sixty-dollar video makes seven hundred dollars while you sleep. "
        "Step one: pick one question your customers already ask every single week. "
        "Step two: record a one-take answer on your phone. No script, no editing, no studio. That's the sixty dollars: your time, once. "
        "Step three: put it where your buyers already look, your site, your email, and YouTube. "
        "Now the math. One honest answer video brings in a handful of qualified leads every month for years. "
        "Close even two of them, and that's seven hundred dollars from a video you made once, in one take, for free. "
        "It keeps working at three a.m. You don't. That's the machine."
    ),
    "V3_short_3_payoff": (
        "So what do you actually do first? Here's your payoff. "
        "Today, write down the three questions customers ask you the most. "
        "Tomorrow, record the first one. One take, phone camera, sixty seconds, done. "
        "Don't edit it. Don't overthink it. Raw beats polished, because trust beats production value. "
        "This week, publish it in three places: your website, one email, and YouTube. "
        "Then repeat every week. In ninety days you'll own a small library of videos that answer, convince, and close for you around the clock. "
        "That's the sixty-dollar video system. Start with one question today."
    ),
}

async def gen_tts(name, text):
    import edge_tts
    mp3 = os.path.join(OUT_DIR, f"{name}_tts.mp3")
    await edge_tts.Communicate(text, VOICE, rate=RATE).save(mp3)
    return mp3

def dur(path):
    return float(subprocess.run(["ffprobe","-v","error","-show_entries","format=duration",
        "-of","csv=p=0",path],capture_output=True,text=True).stdout.strip())

for name, text in SCRIPTS.items():
    src = os.path.join(SHORTS_DIR, name + ".mp4")
    mp3 = asyncio.run(gen_tts(name, text))
    vd = dur(mp3); vlen = dur(src)
    print(f"{name}: tts {vd:.1f}s vs video {vlen:.1f}s")
    # pad audio to video length with silence
    a_out = mp3.replace(".mp3", "_padded.m4a")
    subprocess.run(["ffmpeg","-y","-v","error","-i",mp3,
        "-af","apad=whole_dur=%f" % vlen,"-c:a","aac","-b:a","128k",a_out],check=True)
    # mux: replace silent audio track
    m4 = os.path.join(OUT_DIR, name + "_audio.mp4")
    subprocess.run(["ffmpeg","-y","-v","error","-i",src,"-i",a_out,
        "-map","0:v","-map","1:a","-c:v","copy","-c:a","copy",
        "-shortest","-movflags","+faststart",m4],check=True)
    print("muxed ->", m4)
