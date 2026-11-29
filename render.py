#!/usr/bin/env python3
"""Render the world-news poster for Sunday, 29 November 2026.

Draws a 1024x1024 newspaper-style poster with six panels, one per story,
using only Pillow primitives (no borrowed photos, no downloaded art).
Run: python3 render.py  -> writes entry.png next to this script.
"""
import textwrap
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = "entry.png"

FONT_DIR = "/usr/share/fonts/truetype/dejavu/"
BOLD = FONT_DIR + "DejaVuSans-Bold.ttf"
REG = FONT_DIR + "DejaVuSans.ttf"

NAVY = (16, 32, 64)
PAPER = (250, 247, 240)
INK = (24, 24, 24)
GREY = (90, 90, 90)
RED = (178, 34, 34)
WHITE = (255, 255, 255)

STORIES = [
    {
        "tag": "SPAIN",
        "color": (178, 34, 34),
        "head": "Spain votes in snap general election",
        "sub": "38.7m voters decide 350 seats; polls open 09:00-20:00 CET.",
        "art": "ballot",
    },
    {
        "tag": "TAIWAN",
        "color": (0, 110, 110),
        "head": "KMT wins local polls; nuclear vote passes",
        "sub": "Opposition takes 11 of 22 posts; referendum yes wins 62%.",
        "art": "check",
    },
    {
        "tag": "AFGHANISTAN",
        "color": (150, 80, 0),
        "head": "School blast kills 10, hurts 110 in Kunar",
        "sub": "Blast at explosives depot beside a school; most hurt are children.",
        "art": "school",
    },
    {
        "tag": "CALIFORNIA, USA",
        "color": (40, 90, 160),
        "head": "Magnitude 5.0 quake rattles Los Angeles",
        "sub": "Offshore quake, then a 4.5 aftershock.",
        "art": "quake",
    },
    {
        "tag": "ISRAEL",
        "color": (30, 60, 140),
        "head": "Netanyahu offers rival first turn as PM",
        "sub": "Rival Eisenkot would serve first in rotation.",
        "art": "shake",
    },
    {
        "tag": "SPORT",
        "color": (30, 130, 60),
        "head": "Spain reach Davis Cup final",
        "sub": "Alcaraz powers 2-0 semi-final win over Great Britain.",
        "art": "tennis",
    },
]


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    lines = []
    for para in text.split("\n"):
        lines.extend(textwrap.wrap(para, width=40) or [""])
    out = []
    for line in lines:
        while draw.textlength(line, font=fnt) > width:
            cut = line.rfind(" ", 0, len(line) // 2 + 1)
            if cut <= 0:
                cut = len(line) - 1
            out.append(line[:cut])
            line = line[cut:].strip()
        out.append(line)
    return out


def draw_ballot(d, x, y, w, h):
    # Spanish flag stripes behind a ballot box.
    d.rectangle([x, y, x + w, y + h], fill=(245, 245, 245))
    d.rectangle([x, y, x + w, y + h * 0.33], fill=(200, 40, 40))
    d.rectangle([x, y + h * 0.66, x + w, y + h], fill=(200, 40, 40))
    d.rectangle([x, y + h * 0.33, x + w, y + h * 0.66], fill=(245, 200, 40))
    bx, by, bw, bh = x + w * 0.28, y + h * 0.30, w * 0.44, h * 0.52
    d.rectangle([bx, by, bx + bw, by + bh], fill=(30, 60, 110),
                outline=NAVY, width=3)
    d.rectangle([bx + bw * 0.2, by + bh * 0.12, bx + bw * 0.8, by + bh * 0.22],
                fill=WHITE)
    d.rectangle([bx + bw * 0.35, by - h * 0.22, bx + bw * 0.65, by + bh * 0.12],
                fill=WHITE, outline=NAVY, width=2)


def draw_check(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(225, 240, 235))
    cx, cy, r = x + w / 2, y + h / 2, min(w, h) * 0.32
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(0, 130, 90))
    d.line([(cx - r * 0.55, cy), (cx - r * 0.1, cy + r * 0.45),
            (cx + r * 0.6, cy - r * 0.5)], fill=WHITE, width=9, joint="curve")
    d.rectangle([x + w * 0.08, y + h * 0.78, x + w * 0.92, y + h * 0.9],
                fill=(0, 110, 110))


def draw_school(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(250, 235, 220))
    sx, sy = x + w * 0.18, y + h * 0.42
    sw, sh = w * 0.5, h * 0.42
    d.polygon([(sx - 8, sy), (sx + sw / 2, sy - h * 0.24),
               (sx + sw + 8, sy)], fill=(150, 80, 0))
    d.rectangle([sx, sy, sx + sw, sy + sh], fill=(245, 225, 190),
                outline=(120, 70, 20), width=3)
    d.rectangle([sx + sw * 0.42, sy + sh * 0.5, sx + sw * 0.58, sy + sh],
                fill=(120, 70, 20))
    d.rectangle([sx + sw * 0.12, sy + sh * 0.18, sx + sw * 0.3, sy + sh * 0.42],
                fill=(140, 180, 220))
    d.rectangle([sx + sw * 0.7, sy + sh * 0.18, sx + sw * 0.88, sy + sh * 0.42],
                fill=(140, 180, 220))
    # blast burst above the roof
    bx, by, r = x + w * 0.72, y + h * 0.28, h * 0.30
    pts = []
    import math
    for i in range(12):
        ang = math.pi * 2 * i / 12
        rr = r if i % 2 == 0 else r * 0.45
        pts.append((bx + rr * math.cos(ang), by + rr * math.sin(ang)))
    d.polygon(pts, fill=(230, 120, 20), outline=(180, 60, 0))


def draw_quake(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(225, 232, 245))
    # building silhouettes
    for bx, bw, bh in [(0.06, 0.16, 0.5), (0.26, 0.2, 0.68), (0.5, 0.16, 0.42),
                       (0.7, 0.2, 0.6)]:
        d.rectangle([x + w * bx, y + h * (0.9 - bh), x + w * (bx + bw),
                     y + h * 0.9], fill=(70, 90, 130))
    # seismograph zigzag
    pts = []
    import random
    random.seed(7)
    n = 26
    for i in range(n + 1):
        px = x + w * 0.05 + w * 0.9 * i / n
        py = y + h * 0.45 + (random.choice([-1, 1]) * h * 0.22
                             if i % 3 == 0 else h * 0.03)
        pts.append((px, py))
    d.line(pts, fill=(178, 34, 34), width=4, joint="curve")
    # crack in the ground
    d.line([(x + w * 0.1, y + h * 0.9), (x + w * 0.35, y + h * 0.82),
            (x + w * 0.55, y + h * 0.9), (x + w * 0.8, y + h * 0.84)],
           fill=(40, 40, 40), width=3, joint="curve")


def draw_shake(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(228, 234, 248))
    # two figures facing each other, shaking hands
    d.ellipse([x + w * 0.2, y + h * 0.18, x + w * 0.36, y + h * 0.42],
              fill=(30, 60, 140))
    d.ellipse([x + w * 0.64, y + h * 0.18, x + w * 0.8, y + h * 0.42],
              fill=(178, 34, 34))
    d.pieslice([x + w * 0.14, y + h * 0.42, x + w * 0.44, y + h * 0.95],
               180, 360, fill=(30, 60, 140))
    d.pieslice([x + w * 0.56, y + h * 0.42, x + w * 0.86, y + h * 0.95],
               180, 360, fill=(178, 34, 34))
    d.line([(x + w * 0.38, y + h * 0.62), (x + w * 0.62, y + h * 0.62)],
           fill=NAVY, width=6)
    d.ellipse([x + w * 0.45, y + h * 0.55, x + w * 0.55, y + h * 0.7],
              fill=(245, 200, 120), outline=NAVY, width=2)


def draw_tennis(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(215, 240, 215))
    # court
    d.rectangle([x + w * 0.08, y + h * 0.62, x + w * 0.92, y + h * 0.92],
                fill=(40, 140, 70), outline=WHITE, width=3)
    d.line([(x + w * 0.5, y + h * 0.62), (x + w * 0.5, y + h * 0.92)],
           fill=WHITE, width=3)
    # racket
    d.ellipse([x + w * 0.08, y + h * 0.08, x + w * 0.42, y + h * 0.52],
              outline=(60, 60, 60), width=6)
    for i in range(1, 5):
        fx = x + w * 0.08 + w * 0.34 * i / 5
        d.line([(fx, y + h * 0.12), (fx, y + h * 0.48)], fill=(150, 150, 150),
               width=1)
    d.line([(x + w * 0.25, y + h * 0.52), (x + w * 0.18, y + h * 0.66)],
           fill=(120, 70, 20), width=7)
    # tennis ball
    bx, by, r = x + w * 0.72, y + h * 0.3, h * 0.26
    d.ellipse([bx - r, by - r, bx + r, by + r], fill=(200, 220, 40),
              outline=(120, 140, 20), width=3)
    d.arc([bx - r, by - r, bx + r, by + r], 300, 60, fill=WHITE, width=4)
    d.arc([bx - r, by - r, bx + r, by + r], 120, 240, fill=WHITE, width=4)


ART = {"ballot": draw_ballot, "check": draw_check, "school": draw_school,
       "quake": draw_quake, "shake": draw_shake, "tennis": draw_tennis}


def render():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- header band ----
    d.rectangle([0, 0, W, 148], fill=NAVY)
    d.rectangle([0, 148, W, 156], fill=RED)
    f_kicker = font(BOLD, 34)
    f_date = font(BOLD, 64)
    d.text((32, 18), "WORLD NEWS  •  THE DAY IN SIX STORIES",
           font=f_kicker, fill=(200, 210, 235))
    d.text((32, 62), "Sunday, 29 November 2026", font=f_date, fill=WHITE)

    # ---- story grid: 2 cols x 3 rows ----
    # Art band across the full panel width, text below it: headlines get
    # the whole panel width so they fit in two lines at 300px viewing size.
    # Grid ends at y=986 so the footer below it never overlaps a panel.
    margin, gap = 16, 14
    top = 168
    pw = (W - 2 * margin - gap) // 2
    ph = (986 - top - 2 * gap) // 3
    f_tag = font(BOLD, 24)
    f_head = font(BOLD, 31)
    f_sub = font(REG, 23)
    for i, s in enumerate(STORIES):
        col, row = i % 2, i // 2
        x = margin + col * (pw + gap)
        y = top + row * (ph + gap)
        d.rectangle([x, y, x + pw, y + ph], fill=WHITE,
                    outline=(200, 195, 185), width=2)
        d.rectangle([x, y, x + pw, y + 8], fill=s["color"])
        ax, ay, aw, ah = x + 14, y + 16, pw - 28, 80
        ART[s["art"]](d, ax, ay, aw, ah)
        tx = x + 16
        d.text((tx, y + 102), s["tag"], font=f_tag, fill=s["color"])
        lines = wrap(d, s["head"], f_head, pw - 32)
        ly = y + 130
        for ln in lines[:2]:
            d.text((tx, ly), ln, font=f_head, fill=INK)
            ly += 34
        sub = wrap(d, s["sub"], f_sub, pw - 32)
        sy = y + 130 + 2 * 34 + 4
        for ln in sub[:2]:
            d.text((tx, sy), ln, font=f_sub, fill=GREY)
            sy += 26

    # ---- footer ----
    d.text((16, H - 26), "Sources: Reuters, BBC, The New York Times, The Hindu.",
           font=font(REG, 18), fill=GREY)
    foot = "make.fun / news-image-20261129"
    fx = W - 16 - d.textlength(foot, font=font(REG, 18))
    d.text((fx, H - 26), foot, font=font(REG, 18), fill=GREY)

    img.save(OUT, "PNG", optimize=True)
    print(f"wrote {OUT} {img.size}")


if __name__ == "__main__":
    render()
