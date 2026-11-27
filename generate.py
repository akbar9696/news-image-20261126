#!/usr/bin/env python3
"""Draw the 26 November 2026 world-news front page (1024x1024 PNG).

Six stories, one panel each, drawn from scratch with Pillow primitives:
flat pictograms on the left, headline + one-sentence caption on the right.
Deterministic: no randomness, no timestamps, no network. Running this
script twice writes byte-identical output.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (246, 241, 227)
INK = (20, 20, 20)
NAVY = (20, 39, 61)
GOLD = (192, 138, 0)
WHITE = (255, 255, 255)
RED = (179, 38, 30)
GREY = (90, 90, 90)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


SERIF_B = lambda s: font("DejaVuSerif-Bold.ttf", s)
SANS_B = lambda s: font("DejaVuSans-Bold.ttf", s)
SANS = lambda s: font("DejaVuSans.ttf", s)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap by pixel width; returns list of lines."""
    words, lines, cur = text.split(), [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def fit_lines(draw, text, fnt, max_w, max_lines, shrink_to=14):
    """Shrink the font until the text fits in max_lines; returns (font, lines)."""
    size = fnt.size
    while size > shrink_to:
        lines = wrap(draw, text, fnt, max_w)
        if len(lines) <= max_lines:
            return fnt, lines
        size -= 1
        fnt = rebuild(fnt, size)
    return fnt, wrap(draw, text, fnt, max_w)


def rebuild(fnt, size):
    name = os.path.basename(getattr(fnt, "path", "DejaVuSans.ttf"))
    return font(name, size)


def flame(draw, cx, base_y, scale, orange=(232, 106, 24), yellow=(250, 196, 52)):
    """Stylised flame: outer orange teardrop, inner yellow teardrop."""
    s = scale
    outer = [(cx - 0.55 * s, base_y), (cx - 0.75 * s, base_y - 0.9 * s),
             (cx - 0.25 * s, base_y - 1.5 * s), (cx, base_y - 2.1 * s),
             (cx + 0.3 * s, base_y - 1.4 * s), (cx + 0.7 * s, base_y - 0.8 * s),
             (cx + 0.55 * s, base_y)]
    draw.polygon(outer, fill=orange)
    inner = [(cx - 0.3 * s, base_y), (cx - 0.4 * s, base_y - 0.6 * s),
             (cx - 0.1 * s, base_y - 1.1 * s), (cx + 0.15 * s, base_y - 0.7 * s),
             (cx + 0.3 * s, base_y)]
    draw.polygon(inner, fill=yellow)


def burst(draw, cx, cy, r, colour):
    """Impact starburst: 8 triangles radiating from a centre."""
    import math
    for k in range(8):
        a = math.pi * k / 4
        a2 = a + math.pi / 8
        tip = (cx + r * math.cos(a), cy + r * math.sin(a))
        p1 = (cx + 0.25 * r * math.cos(a2 - 0.35), cy + 0.25 * r * math.sin(a2 - 0.35))
        p2 = (cx + 0.25 * r * math.cos(a2 + 0.35), cy + 0.25 * r * math.sin(a2 + 0.35))
        draw.polygon([tip, p1, p2], fill=colour)
    draw.ellipse([cx - 0.3 * r, cy - 0.3 * r, cx + 0.3 * r, cy + 0.3 * r], fill=colour)


# ---------------------------------------------------------------- pictograms
# Each draws inside a (x0, y0, w, h) box. Flat shapes only, no text.

def pic_tanker(draw, x0, y0, w, h):
    """Fuel tanker truck with flames above the tank (Cairo)."""
    cx = x0 + w // 2
    wheel_y = y0 + h - 48  # wheel centres; tank sits on the wheels
    # smoke puffs
    for sx, sy, r in ((cx - 34, y0 + 44, 13), (cx - 8, y0 + 30, 16), (cx + 20, y0 + 44, 12)):
        draw.ellipse([sx - r, sy - r, sx + r, sy + r], fill=(120, 120, 120))
    flame(draw, cx - 18, y0 + 132, 26)
    flame(draw, cx + 22, y0 + 132, 20)
    # tank: capsule body, bottom edge resting just above the wheels
    draw.rounded_rectangle([x0 + 16, y0 + 142, x0 + 102, y0 + 196], radius=22, fill=(214, 214, 214))
    draw.rounded_rectangle([x0 + 16, y0 + 142, x0 + 102, y0 + 162], radius=18, fill=(179, 38, 30))
    # cab, same baseline as the tank
    draw.rectangle([x0 + 104, y0 + 152, x0 + 130, y0 + 196], fill=(38, 68, 110))
    draw.rectangle([x0 + 110, y0 + 158, x0 + 124, y0 + 172], fill=(180, 220, 240))
    # wheels + ground line
    for wx in (x0 + 40, x0 + 80, x0 + 116):
        draw.ellipse([wx - 12, wheel_y - 12, wx + 12, wheel_y + 12], fill=(20, 20, 20))
        draw.ellipse([wx - 5, wheel_y - 5, wx + 5, wheel_y + 5], fill=(150, 150, 150))
    draw.line([x0 + 8, wheel_y + 14, x0 + w - 8, wheel_y + 14], fill=(20, 20, 20), width=3)


def pic_missile(draw, x0, y0, w, h):
    """Shopping-centre block under a missile streak (Kyiv)."""
    # building
    draw.rectangle([x0 + 22, y0 + 108, x0 + 128, y0 + 216], fill=(70, 90, 120))
    draw.rectangle([x0 + 22, y0 + 108, x0 + 128, y0 + 124], fill=(38, 68, 110))
    for row in range(3):
        for col in range(4):
            wx = x0 + 34 + col * 24
            wy = y0 + 136 + row * 26
            draw.rectangle([wx, wy, wx + 14, wy + 16], fill=(250, 196, 52))
    burst(draw, x0 + 75, y0 + 96, 26, (232, 106, 24))
    # missile streak from top-right
    draw.line([x0 + 132, y0 + 18, x0 + 92, y0 + 74], fill=(179, 38, 30), width=7)
    draw.polygon([(x0 + 132, y0 + 18), (x0 + 118, y0 + 22), (x0 + 124, y0 + 34)], fill=(20, 20, 20))
    draw.line([x0 + 96, y0 + 66, x0 + 78, y0 + 88], fill=(232, 106, 24), width=4)
    # falling debris dots
    for dx, dy in ((x0 + 40, y0 + 66), (x0 + 116, y0 + 60), (x0 + 60, y0 + 40)):
        draw.ellipse([dx - 3, dy - 3, dx + 3, dy + 3], fill=(90, 90, 90))


def pic_tariff(draw, x0, y0, w, h):
    """Big percent sign over a rising arrow chart (Washington)."""
    # chart bars
    base = y0 + h - 46
    for i, bh in enumerate((44, 66, 92)):
        bx = x0 + 22 + i * 30
        draw.rectangle([bx, base - bh, bx + 20, base], fill=(14, 107, 107))
    # rising arrow
    draw.line([x0 + 20, base - 96, x0 + 70, base - 128, x0 + 118, base - 150],
              fill=(179, 38, 30), width=6)
    draw.polygon([(x0 + 118, base - 150), (x0 + 98, base - 148), (x0 + 114, base - 128)],
                 fill=(179, 38, 30))
    # giant percent
    pct = SANS_B(96)
    draw.text((x0 + 18, y0 + 8), "%", font=pct, fill=(20, 39, 61))


def pic_ship(draw, x0, y0, w, h):
    """Supertanker at sea with a spiked naval mine (Strait of Hormuz)."""
    sea = y0 + 158
    draw.rectangle([x0, sea, x0 + w, y0 + h], fill=(36, 84, 130))
    for wx in range(x0 + 6, x0 + w - 6, 26):
        draw.arc([wx, sea + 12, wx + 22, sea + 30], 0, 180, fill=(255, 255, 255), width=3)
    # hull + containers
    draw.polygon([(x0 + 14, sea - 6), (x0 + 136, sea - 6), (x0 + 124, sea + 26),
                  (x0 + 26, sea + 26)], fill=(120, 30, 26))
    for i, col in enumerate(((232, 106, 24), (250, 196, 52), (14, 107, 107))):
        cx0 = x0 + 30 + i * 32
        draw.rectangle([cx0, sea - 34, cx0 + 28, sea - 8], fill=col)
    draw.rectangle([x0 + 108, sea - 52, x0 + 128, sea - 8], fill=(240, 240, 240))
    # spiked mine, top-right
    mx, my, mr = x0 + 112, y0 + 52, 20
    import math
    for k in range(8):
        a = math.pi * k / 4
        x1, y1 = mx + (mr - 4) * math.cos(a), my + (mr - 4) * math.sin(a)
        x2, y2 = mx + (mr + 12) * math.cos(a), my + (mr + 12) * math.sin(a)
        draw.line([x1, y1, x2, y2], fill=(20, 20, 20), width=4)
    draw.ellipse([mx - mr, my - mr, mx + mr, my + mr], fill=(20, 20, 20))
    draw.ellipse([mx - 7, my - 7, mx + 7, my + 7], fill=(90, 90, 90))


def pic_gaza(draw, x0, y0, w, h):
    """Two apartment blocks, one broken, dust rising (Gaza)."""
    # intact block
    draw.rectangle([x0 + 78, y0 + 96, x0 + 132, y0 + 216], fill=(120, 100, 70))
    for row in range(4):
        for col in range(2):
            wx = x0 + 88 + col * 22
            wy = y0 + 108 + row * 26
            draw.rectangle([wx, wy, wx + 12, wy + 14], fill=(250, 220, 140))
    # broken block: jagged top
    draw.polygon([(x0 + 18, y0 + 216), (x0 + 18, y0 + 150), (x0 + 34, y0 + 132),
                  (x0 + 48, y0 + 152), (x0 + 62, y0 + 138), (x0 + 70, y0 + 156),
                  (x0 + 70, y0 + 216)], fill=(90, 76, 56))
    for row in range(2):
        for col in range(2):
            wx = x0 + 26 + col * 22
            wy = y0 + 168 + row * 24
            draw.rectangle([wx, wy, wx + 12, wy + 13], fill=(200, 180, 120))
    # strike burst on the broken block's roof + dust at its base
    burst(draw, x0 + 44, y0 + 136, 20, (232, 106, 24))
    draw.line([x0 + 44, y0 + 136, x0 + 58, y0 + 96], fill=(179, 38, 30), width=4)
    draw.line([x0 + 58, y0 + 96, x0 + 66, y0 + 78], fill=(232, 106, 24), width=4)
    for sx, sy, r in ((x0 + 30, y0 + 196, 12), (x0 + 58, y0 + 206, 10), (x0 + 84, y0 + 198, 9)):
        draw.ellipse([sx - r, sy - r, sx + r, sy + r], fill=(160, 150, 130))


def pic_parade(draw, x0, y0, w, h):
    """Parade balloon under a storm cloud, rain below (New York)."""
    # storm cloud
    for cx, cy, r in ((x0 + 52, y0 + 52, 22), (x0 + 82, y0 + 40, 26), (x0 + 112, y0 + 54, 20)):
        draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(70, 78, 88))
    draw.rectangle([x0 + 34, y0 + 52, x0 + 128, y0 + 72], fill=(70, 78, 88))
    # rain
    for rx in range(x0 + 34, x0 + 128, 16):
        draw.line([rx, y0 + 80, rx - 6, y0 + 98], fill=(36, 84, 130), width=4)
    # balloon: striped ellipse + ropes + basket
    draw.ellipse([x0 + 30, y0 + 108, x0 + 120, y0 + 182], fill=(179, 38, 30))
    draw.ellipse([x0 + 52, y0 + 108, x0 + 98, y0 + 182], fill=(255, 255, 255))
    draw.ellipse([x0 + 66, y0 + 108, x0 + 84, y0 + 182], fill=(20, 39, 61))
    draw.line([x0 + 52, y0 + 182, x0 + 62, y0 + 206], fill=(20, 20, 20), width=3)
    draw.line([x0 + 98, y0 + 182, x0 + 88, y0 + 206], fill=(20, 20, 20), width=3)
    draw.rectangle([x0 + 60, y0 + 206, x0 + 90, y0 + 220], fill=(192, 138, 0))


# ---------------------------------------------------------------- stories
# Six stories, each verified against wire reports of 26 Nov 2026:
# Cairo tanker blast (31 dead), Kyiv mall strike (7 hurt, 113 drones),
# US tariffs on 14 economies (China up to 20%), Hormuz mine on a
# supertanker (2M+ barrels) + 2 Italians killed in Kuwait, Gaza strikes
# (9 dead), Macy's parade postponed by storm (900k without power).

STORIES = [
    dict(kicker="CAIRO, EGYPT", accent=(179, 38, 30), tint=(248, 226, 216),
         pic=pic_tanker, headline="Tanker blast kills 31",
         caption="A fuel tanker overturns and explodes on Cairo's Ring Road; 27 vehicles burn. The driver is held."),
    dict(kicker="KYIV, UKRAINE", accent=(38, 68, 110), tint=(220, 230, 242),
         pic=pic_missile, headline="Missiles hit Kyiv mall",
         caption="Russian missiles strike a shopping centre; 7 wounded as 113 drones are launched overnight."),
    dict(kicker="WASHINGTON, USA", accent=(14, 107, 107), tint=(214, 236, 232),
         pic=pic_tariff, headline="US tariffs on 14 economies",
         caption="Washington proposes new tariffs on 14 partners, China up to 20%. A hearing is set for 25 January."),
    dict(kicker="STRAIT OF HORMUZ", accent=(36, 84, 130), tint=(214, 230, 240),
         pic=pic_ship, headline="Mine hits supertanker",
         caption="A mine strikes a tanker carrying 2 million barrels; drones blamed on Iran kill 2 Italians in Kuwait."),
    dict(kicker="GAZA", accent=(120, 100, 70), tint=(240, 232, 210),
         pic=pic_gaza, headline="Strikes kill 9 in Gaza",
         caption="Israeli strikes in Deir al-Balah kill 9, a third straight night despite a year-old ceasefire."),
    dict(kicker="NEW YORK, USA", accent=(70, 78, 88), tint=(226, 232, 238),
         pic=pic_parade, headline="Parade halted by storm",
         caption="Macy's Thanksgiving Parade is postponed, a first in 100 years. The storm cuts power to 900,000."),
]


def draw_panel(draw, story, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=WHITE, outline=INK, width=2)
    pw = 150  # pictogram strip
    draw.rectangle([x + 2, y + 2, x + pw, y + h - 2], fill=story["tint"])
    draw.line([x + pw, y + 2, x + pw, y + h - 2], fill=INK, width=2)
    story["pic"](draw, x + 2, y + 2, pw - 2, h - 4)
    tx = x + pw + 14
    tw = w - pw - 28
    ty = y + 14
    draw.text((tx, ty), story["kicker"], font=SANS_B(19), fill=story["accent"])
    ty += 30
    fnt, lines = fit_lines(draw, story["headline"], SANS_B(27), tw, 2)
    for line in lines:
        draw.text((tx, ty), line, font=fnt, fill=INK)
        ty += fnt.size + 4
    ty += 4
    fnt, lines = fit_lines(draw, story["caption"], SANS(19), tw, 4)
    for line in lines:
        draw.text((tx, ty), line, font=fnt, fill=(40, 40, 40))
        ty += fnt.size + 5


def build():
    img = Image.new("RGB", (W, H), PAPER)
    draw = ImageDraw.Draw(img)
    # masthead
    draw.rectangle([0, 0, W, 148], fill=NAVY)
    draw.text((W // 2, 12), "THE WORLD TODAY", font=SERIF_B(58),
              fill=WHITE, anchor="ma")
    draw.text((W // 2, 82), "THURSDAY, 26 NOVEMBER 2026", font=SANS_B(32),
              fill=(250, 196, 52), anchor="ma")
    draw.text((W // 2, 120), "Six stories that defined the day",
              font=SANS(19), fill=(200, 210, 220), anchor="ma")
    draw.rectangle([0, 148, W, 154], fill=GOLD)
    # grid: 2 columns x 3 rows
    mx, gap = 18, 14
    pw = (W - 2 * mx - gap) // 2
    top = 168
    bottom = H - 52
    ph = (bottom - top - 2 * gap) // 3
    for i, story in enumerate(STORIES):
        row, col = divmod(i, 2)
        draw_panel(draw, story, mx + col * (pw + gap), top + row * (ph + gap), pw, ph)
    # footer
    draw.line([mx, H - 44, W - mx, H - 44], fill=INK, width=2)
    draw.text((W // 2, H - 36),
              "All six events were first reported on 26 November 2026  •  Cairo — Kyiv — Washington — Hormuz — Gaza — New York",
              font=SANS(16), fill=GREY, anchor="ma")
    return img


if __name__ == "__main__":
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    build().save(out, "PNG", optimize=True)
    print("wrote", out, os.path.getsize(out), "bytes")
