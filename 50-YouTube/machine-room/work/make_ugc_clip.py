"""UGC Tier A $0 test clip: V3_UGC_TIER_A.mp4 (9:16, 15s, 4 beat cards).
PIL cards (house navy/gold) + edge-TTS voice line + ffmpeg xfade assemble.
MPT :8089 down -> ffmpeg fallback, same $0 path.
"""
import asyncio, subprocess
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import edge_tts

BASE = Path(r"C:/Users/jpana/Documents/HermesVault/50-YouTube/machine-room")
OUT = BASE / "work" / "ugc"
OUT.mkdir(parents=True, exist_ok=True)
W, H = 1080, 1920
NAVY, GOLD, CREAM = (13, 27, 42), (212, 175, 55), (245, 240, 230)

def font(sz, bold=True):
    for name in (["arialbd.ttf", "arial.ttf"] if bold else ["arial.ttf"]):
        try:
            return ImageFont.truetype(name, sz)
        except OSError:
            continue
    return ImageFont.load_default()

def wrap(draw, text, f, maxw):
    lines, cur = [], []
    for w in text.split():
        cur.append(w)
        if draw.textlength(" ".join(cur), font=f) > maxw:
            cur.pop(); lines.append(" ".join(cur)); cur = [w]
    if cur:
        lines.append(" ".join(cur))
    return lines

def card(n, kicker, big, sub, fname):
    img = Image.new("RGB", (W, H), NAVY)
    d = ImageDraw.Draw(img)
    # phone-frame energy: top + bottom gold bars (10px + 4px separator motif)
    d.rectangle([0, 0, W, 10], fill=GOLD)
    d.rectangle([0, 10, W, 14], fill=GOLD)
    d.rectangle([0, H - 14, W, H], fill=GOLD)
    # kicker
    f_k = font(46)
    d.text((90, 200), kicker, font=f_k, fill=GOLD)
    # big caption
    f_b = font(88)
    y = 780
    for ln in wrap(d, big, f_b, W - 180):
        d.text((90, y), ln, font=f_b, fill=CREAM)
        y += 112
    # sub
    if sub:
        f_s = font(52, bold=False)
        y += 40
        for ln in wrap(d, sub, f_s, W - 180):
            d.text((90, y), ln, font=f_s, fill=(170, 175, 185))
            y += 68
    # beat tick
    d.text((90, H - 140), f"BEAT {n}/4", font=font(40), fill=(90, 100, 115))
    img.save(OUT / fname)

card(1, "MACHINE ROOM · UGC TEST", "This video cost me $60 to make.", "no face · no studio · no ads", "b1.png")
card(2, "", "It made $700 while I slept — and the math is not magic.", "", "b2.png")
card(3, "", "One script. Free tools. One render overnight.", "the full breakdown is on the channel", "b3.png")
card(4, "", "Machine Room.", "the gears behind the money stories", "b4.png")

LINE = ("This video cost me sixty dollars to make. It's made seven hundred while I slept — "
        "and the math is not magic. One script, free tools, one render overnight. "
        "Full breakdown's on the channel — Machine Room.")

async def vo():
    mp3 = OUT / "vo.mp3"
    c = edge_tts.Communicate(LINE, "en-US-JennyNeural", rate="+8%")
    await c.save(str(mp3))

asyncio.run(vo())
r = subprocess.run(["ffprobe", "-v", "quiet", "-show_entries", "format=duration",
                    "-of", "csv=p=0", str(OUT / "vo.mp3")], capture_output=True, text=True)
print("VO duration:", r.stdout.strip())
