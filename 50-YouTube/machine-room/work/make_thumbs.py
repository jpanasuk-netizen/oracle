from PIL import Image, ImageDraw, ImageFont
from pathlib import Path

OUT = Path(r"C:\Users\jpana\Documents\HermesVault\50-YouTube\machine-room\assets\thumbs")
OUT.mkdir(parents=True, exist_ok=True)

NAVY = (12, 18, 32)
NAVY2 = (18, 28, 48)
GOLD = (232, 184, 74)
CREAM = (242, 238, 230)
RED = (214, 72, 72)
TEAL = (64, 180, 168)


def font(size, bold=False):
    for c in (
        r"C:\Windows\Fonts\segoeuib.ttf" if bold else r"C:\Windows\Fonts\segoeui.ttf",
        r"C:\Windows\Fonts\arialbd.ttf" if bold else r"C:\Windows\Fonts\arial.ttf",
    ):
        if Path(c).exists():
            return ImageFont.truetype(c, size)
    return ImageFont.load_default()


def wrap(draw, text, fnt, max_w):
    words = text.split()
    lines, cur = [], []
    for w in words:
        t = (" ".join(cur + [w])).strip()
        if draw.textbbox((0, 0), t, font=fnt)[2] <= max_w:
            cur.append(w)
        else:
            if cur:
                lines.append(" ".join(cur))
            cur = [w]
    if cur:
        lines.append(" ".join(cur))
    return lines


def make(name, kicker, headline, accent, badge):
    W, H = 1280, 720
    img = Image.new("RGB", (W, H), NAVY)
    d = ImageDraw.Draw(img)

    # diagonal bands
    for i in range(-200, W + 200, 90):
        d.polygon([(i, 0), (i + 40, 0), (i - 160, H), (i - 200, H)], fill=NAVY2)

    # gold top bar
    d.rectangle([0, 0, W, 18], fill=GOLD)
    # accent block left
    d.rectangle([0, 18, 28, H], fill=accent)

    f_kick = font(28, bold=True)
    f_head = font(64, bold=True)
    f_badge = font(22, bold=True)
    f_big = font(120, bold=True)

    d.text((64, 56), kicker.upper(), font=f_kick, fill=GOLD)

    lines = wrap(d, headline, f_head, 980)
    y = 120
    for ln in lines[:4]:
        # stroke
        d.text((66, y + 2), ln, font=f_head, fill=(0, 0, 0))
        d.text((64, y), ln, font=f_head, fill=CREAM)
        y += 78

    # big number / badge on right
    # estimate width
    bb = d.textbbox((0, 0), badge, font=f_big)
    bw = bb[2] - bb[0]
    bx = W - 80 - bw
    by = H - 180
    d.text((bx + 4, by + 4), badge, font=f_big, fill=(0, 0, 0))
    d.text((bx, by), badge, font=f_big, fill=accent)

    # brand chip
    chip = "THE MACHINE ROOM"
    cb = d.textbbox((0, 0), chip, font=f_badge)
    cw = cb[2] - cb[0]
    d.rounded_rectangle([64, H - 78, 64 + cw + 28, H - 36], radius=8, fill=GOLD)
    d.text((78, H - 72), chip, font=f_badge, fill=NAVY)

    path = OUT / name
    img.save(path, "PNG", optimize=True)
    print("wrote", path, path.stat().st_size)


make("V1_thumb.png", "Documentary", "The Man Who Lost $10B Overnight", RED, "$10B")
make("V2_thumb.png", "Explainer", "Why 90% of Businesses Fail", GOLD, "90%")
make("V3_thumb.png", "Faceless Math", "The $60 Video That Makes $700", TEAL, "$700")
make("B2_FTX_thumb.png", "How It Works", "FTX's $8 Billion Hole", RED, "$8B")
make("B2_HOLLY_thumb.png", "Hollywood", "The Hit Movie That Lost $167M", GOLD, "$167M")
make("B2_CC_thumb.png", "How It Works", "How Cards Pay When You Pay In Full", TEAL, "0%")
