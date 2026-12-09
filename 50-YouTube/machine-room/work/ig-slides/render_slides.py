"""Render DeerFlow IG carousels: 9:16 1080x1920 simple-faceless PNGs."""
from PIL import Image, ImageDraw, ImageFont
import os

W, H = 1080, 1920
OUT1 = "C:/Users/jpana/Documents/HermesVault/50-YouTube/machine-room/work/ig-slides/s01-parking-meter"
OUT2 = "C:/Users/jpana/Documents/HermesVault/50-YouTube/machine-room/work/ig-slides/s02-ninety-percent-lie"

BG = (14, 15, 20)
PANEL = (24, 26, 34)
ACCENT1 = (245, 197, 66)   # parking-meter amber
ACCENT2 = (120, 200, 190)  # machine-room teal
WHITE = (240, 240, 235)
GRAY = (170, 175, 185)
DIM = (110, 115, 128)

def font(size, bold=True):
    # DejaVu ships with matplotlib/pillow installs on most systems; fall back to default
    for p in ["C:/Windows/Fonts/arialbd.ttf" if bold else "C:/Windows/Fonts/arial.ttf",
              "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"]:
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()

def wrap(draw, text, fnt, max_w):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=fnt) <= max_w:
            cur = t
        else:
            if cur: lines.append(cur)
            cur = w
    if cur: lines.append(cur)
    return lines

def render(out, idx, total, kicker, title_lines, body_lines, sub_lines, accent, footer):
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    # top bar
    d.rectangle([0, 0, W, 14], fill=accent)
    # side panel frame
    d.rectangle([60, 120, W-60, H-220], outline=(45, 48, 60), width=3)
    d.rectangle([60, 120, W-60, 132], fill=accent)
    y = 200
    fk = font(44)
    d.text((100, y), kicker, font=fk, fill=accent)
    y += 80
    ft = font(76)
    for ln in title_lines:
        for wl in wrap(d, ln, ft, W-220):
            d.text((100, y), wl, font=ft, fill=WHITE)
            y += 96
        y += 8
    y += 24
    fb = font(48)
    for ln in body_lines:
        for wl in wrap(d, ln, fb, W-220):
            d.text((100, y), wl, font=fb, fill=GRAY)
            y += 66
        y += 10
    y += 20
    fs = font(44)
    for ln in sub_lines:
        for wl in wrap(d, ln, fs, W-220):
            d.text((100, y), wl, font=fs, fill=DIM)
            y += 60
    # footer: slide count + brand
    ff = font(40)
    d.text((100, H-140), f"{idx}/{total}", font=ff, fill=accent)
    fw = d.textlength(footer, font=ff)
    d.text((W-100-fw, H-140), footer, font=ff, fill=DIM)
    p = os.path.join(out, f"slide-{idx:02d}.png")
    img.save(p)
    return p

S01 = dict(kicker="TABBY TAVERN // PARKING METER", accent=ACCENT1, footer="link in bio",
slides=[
 (["YOUR $20 CHATGPT SEAT", "IS A PARKING METER."], [], ["It just started writing tickets again."]),
 (["This is for Marcus."], ["Freelance analyst. Windows. RTX 4070.", "Client PDF still sitting in ChatGPT", "when the 5-hour cap came back."], ["August 25. Plus. Work and Codex. Not Pro. You."]),
 (["You did not buy a machine.", "You rented a window."], ["$20/month Plus is public pricing.", "The window is five hours, then you wait", "or you buy the $100 / $200 Pro leash."], ["A parking meter does not care", "that the client is still on the call."]),
 (["The factory is already", "in the box."], ["You bought the 4070 to play games.", "12 GB is the working-class card.", "Enough to run a local 8-9B", "without asking San Francisco for a refill."], ["Not an 80B on 8 GB. That pages the SSD.", "A demo, not a job."]),
 (["Most people installed the agent.", "They never moved the brain."], ["OpenClaw. Hermes. DeerFlow. Fine tools.", "Default setup still logs into ChatGPT.", 'So the "local employee" keeps sending', "the client PDF out the front door."], ["The worker is on your PC.", "The memory is not."]),
 (["The upgrade is not", '"a better model."', "It is: the file never", "leaves the room."], ["Contracts. Internal numbers.", "The PDF Marcus should not have pasted.", "Local stack = chat + search + model", "on the same Docker network."], ["No new subscription. No 5-hour horn."]),
 (["Enough, on a 4070,", "looks like this:"], ["One model loaded. Not three at once.", "A chat UI you actually open.", "An agent pointed at localhost,", "not api.openai.com."], ["If it only works after a 5090,", "it is a flex, not a stack."]),
 (["Local will not write", "your Series B memo."], ["It will not hit a usage wall", "at 11:47pm either.", "Frontier stays for the hard hour.", "The other 11 hours should not cost a ticket."], ["Rent the specialist. Own the clerk."]),
 (["The stack I run on a 4070", "is in the link in bio."], ["Tabby Tavern. WSL. Docker. Local model.", "One GPU. No parking meter.", "huggingface.co/jpanasuk"], []),
 (["Tonight, before you", "paste another PDF:"], ["1. Stop the chat about to leave the house.", "2. Open the bio.", "3. Point the agent at the box you paid for."], ["Marcus does not need a new GPU.", "He needs the wire."]),
])

S02 = dict(kicker="MACHINE ROOM // GEARS NOT FOLKLORE", accent=ACCENT2, footer="link in bio",
slides=[
 (["THE TOMBSTONE", "IS LABELED WRONG."], [], ['"90% of businesses fail" is a VC slogan.', "Not your odds."]),
 (["This is for Dana."], ["28. Bookkeeper. 1:07am.", "Third finance clip tonight.", "One said quit. One said 90% die.", "Neither showed the gears."], ["No pep talk needed. She needs the machine."]),
 (["That 90% is", "a returns test."], ["Venture needs ~10x.", "A shop that pays Dana for ten years", 'still "fails" that test.'], ["If nobody told you which game", "the number is from, it is a spell."]),
 (['Shops don\'t die of "not hustling."', "They die when the model dies."], ["Collapsing-business tape (Sep 7, 2026):", "the service people stopped using,", "the price people stopped paying,", "Amazon on the mom-and-pop till."], ["Work ethic did not evaporate.", "The customer did."]),
 (["He cited a retailer survey:"], ["90% said Amazon hit their revenue.", '28% said the hit was "significant."'], ["That 90% is a survey answer,", "not a law of nature. Still a gear."]),
 ((["A bank is not a vault.", "It is a cheap-money machine."], ["You deposit. They pay almost nothing.", "They lend it more expensive.", "The spread is the business.", "The marble is decoration."], [])),
 (["The prize is not the loans."], ["The prize is deposits that do not leave", "when rates move.", "Same assets. Different cost of money.", "Winner = cheaper borrower,"], ["Boring banks get bought for checking", "accounts, not the vault door."]),
 (["Dana does not need", "to own a bank."], ["Stop using folklore as a business plan.", "Wrong-game 90%. Dead-model shops.", "Spread machines dressed as vaults.", "See the gear, the guru clip goes quiet."], []),
 (["Monday test:"], ["1. What game is this number from?", "2. Did the customer leave, or the story?", "3. Who pays for the cheap money?"], ["Can't answer #1? Don't make", "a life decision on the slide."]),
 (["We show the gears."], ["The numbers behind money, shops,", "and machines. No folklore.", 'No "just believe."', "Machine Room - link in bio", "youtube.com/@themachineroomtoday"], []),
 ((["Save this for the next 1am clip."], ["They lead with 90%, never say which 90%?", "Swipe. The tombstone is labeled wrong."], [])),
])

# fix S02 slide 6/11 tuple nesting (kept uniform below)
def flat(s):
    t, b, s2 = s
    if isinstance(t, tuple): t = list(t)
    return (t, b, s2)

count = 0
for i, s in enumerate(S01["slides"], 1):
    render(OUT1, i, len(S01["slides"]), S01["kicker"], s[0], s[1], s[2], S01["accent"], S01["footer"]); count += 1
for i, s in enumerate(S02["slides"], 1):
    t, b, s2 = flat(s)
    render(OUT2, i, len(S02["slides"]), S02["kicker"], t, b, s2, S02["accent"], S02["footer"]); count += 1
print(f"RENDERED {count} PNGs")
