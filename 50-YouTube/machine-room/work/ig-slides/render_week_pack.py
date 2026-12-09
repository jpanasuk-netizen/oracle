"""Render Machine Room week carousels from Slideshow Pattern Mine (2026-09-10).
Structures: S01/S02. Topics: Batch 2 fact-checked scripts. 1080x1920 PIL.
"""
from PIL import Image, ImageDraw, ImageFont
import os

W, H = 1080, 1920
ROOT = "C:/Users/jpana/Documents/HermesVault/50-YouTube/machine-room/work/ig-slides"
OUT_CC = os.path.join(ROOT, "s03-credit-cards")
OUT_HOLLY = os.path.join(ROOT, "s04-hollywood")
OUT_FTX = os.path.join(ROOT, "s05-ftx-hole")
for d in (OUT_CC, OUT_HOLLY, OUT_FTX):
    os.makedirs(d, exist_ok=True)

BG = (14, 15, 20)
WHITE = (240, 240, 235)
GRAY = (170, 175, 185)
DIM = (110, 115, 128)
TEAL = (120, 200, 190)
GOLD = (245, 197, 66)
RED = (220, 90, 90)
FOOTER = "youtube.com/@themachineroomtoday"


def font(size, bold=True):
    for p in [
        "C:/Windows/Fonts/arialbd.ttf" if bold else "C:/Windows/Fonts/arial.ttf",
        "C:/Windows/Fonts/segoeuib.ttf" if bold else "C:/Windows/Fonts/segoeui.ttf",
    ]:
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
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def render(out, idx, total, kicker, title_lines, body_lines, sub_lines, accent):
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W, 14], fill=accent)
    d.rectangle([60, 120, W - 60, H - 220], outline=(45, 48, 60), width=3)
    d.rectangle([60, 120, W - 60, 132], fill=accent)
    y = 200
    d.text((100, y), kicker, font=font(42), fill=accent)
    y += 80
    ft = font(72)
    for ln in title_lines:
        for wl in wrap(d, ln, ft, W - 220):
            d.text((100, y), wl, font=ft, fill=WHITE)
            y += 90
        y += 6
    y += 20
    fb = font(46)
    for ln in body_lines:
        for wl in wrap(d, ln, fb, W - 220):
            d.text((100, y), wl, font=fb, fill=GRAY)
            y += 64
        y += 8
    y += 16
    fs = font(42)
    for ln in sub_lines:
        for wl in wrap(d, ln, fs, W - 220):
            d.text((100, y), wl, font=fs, fill=DIM)
            y += 58
    ff = font(38)
    d.text((100, H - 140), f"{idx}/{total}", font=ff, fill=accent)
    fw = d.textlength(FOOTER, font=ff)
    d.text((W - 100 - fw, H - 140), FOOTER, font=ff, fill=DIM)
    # brand chip
    chip = "THE MACHINE ROOM"
    cf = font(32)
    cw = d.textlength(chip, font=cf)
    d.rounded_rectangle([100, H - 210, 100 + cw + 28, H - 168], radius=8, fill=accent)
    d.text((114, H - 204), chip, font=cf, fill=BG)
    p = os.path.join(out, f"slide-{idx:02d}.png")
    img.save(p, "PNG", optimize=True)
    return p


def pack(out, kicker, accent, slides):
    n = len(slides)
    for i, s in enumerate(slides, 1):
        render(out, i, n, kicker, s[0], s[1], s[2], accent)
    print("RENDERED", n, "→", out)


# S03 credit cards (structure: S01 persona → mechanism → action)
pack(OUT_CC, "MACHINE ROOM // CREDIT CARDS", TEAL, [
    (["YOU PAY IN FULL.", "ZERO INTEREST.", "Somebody still gets paid."], [], ["Just not by you."]),
    (["This is for Rae."], ["Pays the statement balance every month.", "Feels like she is beating the bank.", "Still gets a new offer every week."], ["The bank is not confused.", "The math is."]),
    (["Swipe fee is the first gear."], ["U.S. credit interchange sits near 1.8%.", "The shop pays it, not you.", "Rewards are a cut of that fee", "sent back to your pocket."], ["Points are not magic.", "They are a rebate on a tax."]),
    (["Why keep a customer", "who never pays interest?"], ["Transactors can be slightly unprofitable", "on the transaction alone.", "Volume, annual fees, and the option", "to revolve keep the card in the wallet."], ["Option value is a product."]),
    (["~80% of card profit", "still comes from", "the credit function."], ["Late fees and interest dominate.", "Heavy revolvers are a minority of accounts", "and a majority of the profit pool."], ["The free user is marketing."]),
    (["Who pays for 2% back?"], ["Often the merchant. Sometimes the mix.", "Sometimes a fee you stop noticing.", "Nothing in the chain is free."], ["Follow the fee, not the sticker."]),
    (["Rae does not need", "to cancel the card."], ["She needs the gear labeled:", "1. Interchange (shop pays)", "2. Float (your patience)", "3. Revolve option (future you)"], ["Use the tool. Stop worshipping it."]),
    (["Monday test:"], ["1. Who is the customer in this fee?", "2. What would break if I paid late once?", "3. Am I the product or the borrower?"], ["Answer before the next offer email."]),
    (["We show the gears."], ["Money mechanics. No folklore.", "Full explainer on the channel.", FOOTER], []),
    (["Save this."], ["Next time someone says", '"credit cards are free if you pay in full,"', "you will know which machine is running."], []),
])

# S04 Hollywood (structure: S02 myth-bust + proof numbers)
pack(OUT_HOLLY, "MACHINE ROOM // HOLLYWOOD", GOLD, [
    (["A $938 MILLION MOVIE.", "Booked a $167 MILLION LOSS."], [], ["That is not a typo."]),
    (["This is for anyone", "who still trusts the P&L."], ["Harry Potter and the Order of the Phoenix", "grossed about $938M worldwide.", "A leaked studio statement still had it", "deep in the red."], ["Hollywood accounting is a machine,", "not a mistake."]),
    (["The gears are boring", "and legal."], ["Distribution fee to a related company.", "Overhead charged to the film.", "Interest on the production budget.", "Sometimes two sets of books."], ["Same movie. Different ledgers."]),
    (["Coming to America", "and Forrest Gump", "played the same game."], ["Murphy's film: studio claimed a loss", "on a $288M worldwide gross.", "Gump: Paramount books showed a loss", "while the box office kept climbing."], ["Net points die in that fog."]),
    (["Theaters take a big cut.", '"Often roughly half" — not a statute.'], ["Distribution fees around 30% are common,", "not universal.", "The point is related-party pricing,", "not one magic percentage."], ["Mechanism > slogan."]),
    (["Why does it matter", "if you do not make movies?"], ["Any business can bill itself.", "Any holding company can rent itself space.", "If the customer cannot see the pipes,", "the profit story is optional."], ["Ask: who is on both sides of this fee?"]),
    (["Monday test:"], ["1. Who invoices whom?", "2. Is the fee arm's length?", "3. Which P&L would a stranger trust?"], ["If you cannot answer #1,", "you are reading marketing."]),
    (["We show the gears."], ["Hit movies that 'lose' money.", "The pipes, not the press release.", FOOTER], []),
    (["Swipe."], ["Save this for the next", '"how did that lose money?"', "headline."], []),
])

# S05 FTX (structure: S01 curiosity loop + mechanism)
pack(OUT_FTX, "MACHINE ROOM // FTX", RED, [
    (["THEY HID AN $8B HOLE", "BEHIND A FAKE CUSTOMER."], [], ["Not a metaphor. A line item."]),
    (["This is for anyone", "who thought the audits would catch it."], ["FTX raised at a $32B valuation.", "Months later the vault was empty.", "The accounting had a special switch."], ["allow_negative."]),
    (["Code, not vibes."], ["A feature let Alameda go negative", "with no withdrawal limit.", "Ordinary customers did not get that switch.", "The hole grew in the dark."], ["Testimony, not Twitter."]),
    (["The fake customer", "had a nickname."], ["Debtors' filings describe a sham account", 'tied to a "Korean friend."', "Around $8.9B sat behind that label."], ["Names are camouflage."]),
    (["Collapse week is short."], ["Balance sheet leak.", "Token sale. 'FTX is fine.'", "Deal. Walk. Chapter 11."], ["Days, not quarters."]),
    (["What the courtroom fixed."], ["25 years. Forfeiture over $11B.", "Customer recoveries planned above petition value", "for most small claims."], ["Punishment is not prevention."]),
    (["The gear to keep:"], ["If one entity can trade against you", "and also hold your chips,", "you do not have an exchange.", "You have a casino with a logo."], []),
    (["Monday test:"], ["1. Who can go negative here?", "2. Who is the customer on the other side?", "3. What is the withdrawal rule under stress?"], ["No answer? No deposit."]),
    (["We show the gears."], ["FTX mechanics. Sources in the video.", FOOTER], []),
    (["Save this."], ["Next 'this is fine' post,", "ask for the negative-balance rule."], []),
])

print("WEEK PACK DONE")
