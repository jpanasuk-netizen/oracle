"""$0 deterministic diagram renderer test — text-perfect labels via PIL."""
from PIL import Image, ImageDraw, ImageFont

W, H = 1920, 1080
NAVY = (13, 27, 42)
GOLD = (212, 175, 55)
WHITE = (240, 240, 240)
GREY = (100, 116, 139)

img = Image.new("RGB", (W, H), NAVY)
d = ImageDraw.Draw(img)

def font(sz):
    for p in ["C:/Windows/Fonts/arialbd.ttf", "C:/Windows/Fonts/arial.ttf"]:
        try:
            return ImageFont.truetype(p, sz)
        except OSError:
            pass
    return ImageFont.load_default()

# Title
f_title, f_box, f_lbl = font(72), font(44), font(30)
d.text((W//2, 110), "TOTAL RETURN SWAP", anchor="mm", font=f_title, fill=GOLD)
d.line([(W//2-300, 170), (W//2+300, 170)], fill=GOLD, width=3)

# Boxes
d.rounded_rectangle([140, 380, 780, 700], radius=20, outline=GOLD, width=4)
d.text((460, 540), "ARCHEGOS\n(Bill Hwang)", anchor="mm", font=f_box, fill=WHITE, align="center")
d.rounded_rectangle([1140, 380, 1780, 700], radius=20, outline=GOLD, width=4)
d.text((1460, 470), "BANK", anchor="mm", font=f_box, fill=WHITE)
d.text((1460, 545), "Goldman · Morgan Stanley\nCredit Suisse · Nomura", anchor="mm", font=f_lbl, fill=WHITE, align="center")
d.text((1460, 650), "holds stock on his behalf", anchor="mm", font=f_lbl, fill=GREY)

# Arrows with labels
d.line([(780, 460), (1140, 460)], fill=GOLD, width=4)
d.polygon([(1140, 460), (1105, 440), (1105, 480)], fill=GOLD)
d.text((960, 420), "receives profits", anchor="mm", font=f_lbl, fill=GOLD)
d.line([(1140, 620), (780, 620)], fill=GOLD, width=4)
d.polygon([(780, 620), (815, 600), (815, 640)], fill=GOLD)
d.text((960, 665), "pays losses", anchor="mm", font=f_lbl, fill=GOLD)

# Bottom caption
d.text((W//2, 900), "The stock shows up on the bank's books — not his.", anchor="mm", font=font(38), fill=WHITE)

img.save("V1_TRS_pil_test.png")
print("saved", img.size)
