#!/usr/bin/env python3
"""Render 'THE WORLD TODAY' — one-page newspaper of 26 Nov 2026 world news.

Fresh build: six verified stories, flat pictograms drawn with Pillow
primitives only. Deterministic: no randomness, no timestamps, fixed fonts.
Output: entry.png, 1024x1024, next to this script.
"""

import os
import sys
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
FONT_DIR = "/usr/share/fonts/truetype/dejavu"

PAPER = (247, 242, 231)
INK = (26, 26, 26)
GREY = (105, 100, 90)
RED = (180, 35, 24)
BLUE = (29, 78, 137)
TEAL = (14, 116, 110)
NAVY = (30, 58, 95)
OCHRE = (146, 96, 16)
PLUM = (110, 45, 90)
CARD = (255, 253, 247)
LINE = (26, 26, 26)

W = H = 1024


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


F_MAST = font("DejaVuSerif-Bold.ttf", 62)
F_DATE = font("DejaVuSans-Bold.ttf", 19)
F_TAG = font("DejaVuSans.ttf", 16)
F_CITY = font("DejaVuSans-Bold.ttf", 19)
F_HEAD = font("DejaVuSans-Bold.ttf", 24)
F_CAP = font("DejaVuSans.ttf", 16)
F_STAT = font("DejaVuSans-Bold.ttf", 30)
F_FOOT = font("DejaVuSans.ttf", 15)


def wrap(d, text, f, max_w):
    """Greedy word wrap returning a list of lines that fit max_w."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if d.textlength(trial, font=f) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def centred(d, cx, y, text, f, fill):
    d.text((cx - d.textlength(text, font=f) / 2, y), text, font=f, fill=fill)


def flame(d, cx, cy, s, col):
    """Simple teardrop flame from two ellipses + triangle."""
    d.ellipse([cx - s * 0.45, cy - s * 0.5, cx + s * 0.45, cy + s * 0.55], fill=col)
    d.polygon([(cx - s * 0.35, cy), (cx, cy - s * 0.95), (cx + s * 0.35, cy)],
              fill=col)
    d.ellipse([cx - s * 0.18, cy - s * 0.05, cx + s * 0.18, cy + s * 0.35],
              fill=(247, 201, 72))


def burst(d, cx, cy, r, col):
    pts = []
    for i in range(12):
        ang = i * 30 * 3.14159 / 180
        rr = r if i % 2 == 0 else r * 0.45
        pts.append((cx + rr * __import__("math").cos(ang),
                    cy + rr * __import__("math").sin(ang)))
    d.polygon(pts, fill=col)


def pict_tanker(d, x, y, w, h, accent):
    # road + tanker truck + flame above the tank
    d.line([(x, y + h - 18), (x + w, y + h - 18)], fill=INK, width=4)
    d.rounded_rectangle([x + 18, y + 52, x + w - 70, y + 96], radius=10,
                        fill=accent)
    d.rectangle([x + w - 70, y + 62, x + w - 22, y + 96], fill=INK)
    d.rectangle([x + w - 58, y + 70, x + w - 30, y + 84], fill=PAPER)
    for wx in (x + 48, x + w - 52):
        d.ellipse([wx - 11, y + 92, wx + 11, y + 114], fill=INK)
        d.ellipse([wx - 4, y + 99, wx + 4, y + 107], fill=GREY)
    flame(d, x + w // 2 - 20, y + 34, 30, (230, 90, 20))
    d.ellipse([x + w - 96, y + 8, x + w - 66, y + 38], fill=(120, 120, 120))
    d.ellipse([x + w - 78, y + 18, x + w - 48, y + 48], fill=(150, 150, 150))


def pict_mall(d, x, y, w, h, accent):
    # shopping mall block + diagonal missile + impact burst
    d.rectangle([x + 30, y + 48, x + w - 30, y + h - 14], fill=accent)
    d.rectangle([x + 30, y + 48, x + w - 30, y + 66], fill=INK)
    for r in range(2):
        for c in range(4):
            wx = x + 48 + c * 52
            wy = y + 82 + r * 34
            d.rectangle([wx, wy, wx + 30, wy + 20], fill=(247, 201, 72))
    d.line([(x + w - 96, y + 6), (x + w - 30, y + 62)], fill=RED, width=7)
    d.polygon([(x + w - 96, y + 6), (x + w - 76, y + 2),
               (x + w - 84, y + 24)], fill=RED)
    burst(d, x + w - 34, y + 66, 22, (230, 90, 20))


def pict_tariff(d, x, y, w, h, accent):
    # bar chart climbing + percent sign
    base = y + h - 20
    bars = [34, 58, 48, 88]
    for i, bh in enumerate(bars):
        bx = x + 34 + i * 52
        col = accent if i < 3 else RED
        d.rectangle([bx, base - bh, bx + 34, base], fill=col)
    d.line([(x + 20, base), (x + w - 16, base)], fill=INK, width=4)
    d.line([(x + 20, base), (x + 20, y + 10)], fill=INK, width=4)
    d.text((x + w - 108, y + 6), "20%", font=F_STAT, fill=RED)


def pict_ship(d, x, y, w, h, accent):
    # supertanker hull on waves + spiked mine + burst
    d.polygon([(x + 22, y + 66), (x + w - 22, y + 66), (x + w - 48, y + 104),
               (x + 48, y + 104)], fill=accent)
    d.rectangle([x + w // 2 - 8, y + 30, x + w // 2 + 8, y + 66], fill=INK)
    d.rectangle([x + w // 2 - 34, y + 44, x + w // 2 + 34, y + 66], fill=INK)
    for i in range(3):
        wy = y + 116 + i * 12
        d.arc([x + 10 + i * 8, wy - 8, x + 90 + i * 8, wy + 14],
              start=0, end=180, fill=BLUE, width=4)
        d.arc([x + w - 110 + i * 8, wy - 8, x + w - 20 + i * 8, wy + 14],
              start=0, end=180, fill=BLUE, width=4)
    mx, my = x + 44, y + 30
    d.ellipse([mx - 13, my - 13, mx + 13, my + 13], fill=INK)
    for dx, dy in ((0, -18), (0, 18), (-18, 0), (18, 0)):
        d.line([(mx, my), (mx + dx, my + dy)], fill=INK, width=3)
    burst(d, x + w - 52, y + 34, 20, (230, 90, 20))


def pict_rubble(d, x, y, w, h, accent):
    # damaged building + fallen blocks + warning triangle
    d.rectangle([x + 34, y + 30, x + w - 90, y + h - 16], fill=accent)
    d.polygon([(x + 34, y + 30), (x + 84, y + 30), (x + 34, y + 74)], fill=PAPER)
    for r in range(3):
        for c in range(3):
            wx = x + 52 + c * 44
            wy = y + 84 + r * 26
            d.rectangle([wx, wy, wx + 26, wy + 14], fill=INK)
    d.rectangle([x + w - 78, y + 92, x + w - 40, y + h - 16], fill=INK)
    d.rectangle([x + w - 66, y + 66, x + w - 28, y + 90], fill=INK)
    d.polygon([(x + w - 52, y + 8), (x + w - 14, y + 62),
               (x + w - 90, y + 62)], fill=(247, 201, 72))
    d.text((x + w - 56, y + 30), "!", font=F_STAT, fill=INK)


def pict_parade(d, x, y, w, h, accent):
    # parade balloon + rain cloud + lightning + power pole
    d.ellipse([x + 52, y + 8, x + w - 92, y + 78], fill=accent)
    d.line([(x + 66, y + 78), (x + 58, y + 108)], fill=INK, width=3)
    d.line([(x + w - 106, y + 78), (x + w - 98, y + 108)], fill=INK, width=3)
    d.ellipse([x + w - 92, y + 84, x + w - 34, y + 112], fill=GREY)
    d.ellipse([x + w - 74, y + 72, x + w - 16, y + 100], fill=(150, 150, 150))
    d.polygon([(x + w - 56, y + 104), (x + w - 40, y + 104),
               (x + w - 52, y + 122), (x + w - 34, y + 122),
               (x + w - 58, y + 148)], fill=(247, 201, 72))
    d.line([(x + 22, y + 96), (x + 22, y + h - 14)], fill=INK, width=5)
    d.line([(x + 10, y + 96), (x + 34, y + 96)], fill=INK, width=4)
    d.line([(x + 22, y + 116), (x + 34, y + 116)], fill=INK, width=3)


PICT = {
    "tanker": pict_tanker,
    "mall": pict_mall,
    "tariff": pict_tariff,
    "ship": pict_ship,
    "rubble": pict_rubble,
    "parade": pict_parade,
}

STORIES = [
    dict(city="CAIRO", accent=RED, pict="tanker",
         head="Fuel tanker blast kills 31",
         cap="Explosion on the Ring Road burns 27 vehicles; driver detained.",
         stat="31 DEAD"),
    dict(city="KYIV", accent=BLUE, pict="mall",
         head="Missile hits mall, 7 hurt",
         cap="Russia fires 113 drones overnight; shoppers flee the strike.",
         stat="113 DRONES"),
    dict(city="WASHINGTON", accent=TEAL, pict="tariff",
         head="US plans tariffs on 14 economies",
         cap="China faces up to 20%; hearing set for 25 January.",
         stat="UP TO 20%"),
    dict(city="STRAIT OF HORMUZ", accent=NAVY, pict="ship",
         head="Mine hits supertanker",
         cap="2m+ barrels aboard; drone blamed on Iran kills 2 Italian technicians in Kuwait.",
         stat="2M+ BARRELS"),
    dict(city="GAZA", accent=OCHRE, pict="rubble",
         head="Strike kills 9 in Deir al-Balah",
         cap="Third night of strikes despite a year-old ceasefire.",
         stat="9 KILLED"),
    dict(city="NEW YORK", accent=PLUM, pict="parade",
         head="Macy's parade delayed by storm",
         cap="First delay in 100 years; storm cuts power to 900,000.",
         stat="900,000 OUT"),
]


def draw_card(d, box, s):
    x0, y0, x1, y1 = box
    d.rounded_rectangle(box, radius=8, fill=CARD, outline=INK, width=2)
    d.rounded_rectangle([x0, y0, x1, y0 + 36], radius=8, fill=s["accent"])
    d.rectangle([x0, y0 + 22, x1, y0 + 36], fill=s["accent"])
    d.text((x0 + 12, y0 + 7), s["city"], font=F_CITY, fill=(255, 255, 255))
    py = y0 + 44
    PICT[s["pict"]](d, x0 + 12, py, (x1 - x0) - 24, 158, s["accent"])
    ty = py + 166
    for ln in wrap(d, s["head"], F_HEAD, (x1 - x0) - 24):
        d.text((x0 + 12, ty), ln, font=F_HEAD, fill=INK)
        ty += 29
    ty += 6
    for ln in wrap(d, s["cap"], F_CAP, (x1 - x0) - 24):
        d.text((x0 + 12, ty), ln, font=F_CAP, fill=GREY)
        ty += 21
    d.line([(x0 + 12, y1 - 44), (x1 - 12, y1 - 44)], fill=(200, 194, 182),
           width=2)
    d.text((x0 + 12, y1 - 36), s["stat"], font=F_STAT, fill=s["accent"])


def build():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    # masthead
    d.line([(32, 30), (992, 30)], fill=INK, width=4)
    centred(d, W // 2, 44, "THE WORLD TODAY", F_MAST, INK)
    d.line([(32, 122), (992, 122)], fill=INK, width=2)
    centred(d, W // 2, 132, "WEDNESDAY, 26 NOVEMBER 2026", F_DATE, RED)
    centred(d, W // 2, 158, "One day  •  Six stories  •  Four continents",
            F_TAG, GREY)
    d.line([(32, 182), (992, 182)], fill=INK, width=4)
    # grid 3 x 2
    margin, gut = 32, 16
    pw = (W - 2 * margin - 2 * gut) // 3
    ph = 384
    top = 198
    for i, s in enumerate(STORIES):
        col, row = i % 3, i // 3
        x0 = margin + col * (pw + gut)
        y0 = top + row * (ph + gut)
        draw_card(d, (x0, y0, x0 + pw, y0 + ph), s)
    # footer
    fy = top + 2 * ph + gut + 14
    d.line([(32, fy), (992, fy)], fill=INK, width=2)
    centred(d, W // 2, fy + 10,
            "All figures as reported on 26 November 2026  •  26 NOV 2026",
            F_FOOT, GREY)
    out = os.path.join(HERE, "entry.png")
    img.save(out, format="PNG", optimize=True)
    print("wrote", out, os.path.getsize(out), "bytes")


if __name__ == "__main__":
    build()
