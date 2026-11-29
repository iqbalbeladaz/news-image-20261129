#!/usr/bin/env python3
"""Render 'The World in One Day — Sunday, 29 November 2026' as a
1024x1024 broadsheet PNG. Pure Pillow, no network, deterministic: the
same input always writes the same bytes. Run:  python3 generate.py
(writes entry.png next to this file).

Stories verified 29 Nov 2026 ~07:15 WIB from Reuters, BBC, CNN,
The Guardian, USGS and CEC-based Taiwan results: Spain's snap
election (today), Taiwan local results + nuclear referendum, the
Manhattan Beach quake, Netanyahu–Eisenkot unity talks, Spain's
Davis Cup final berth, and the updated Myanmar airstrike toll."""

import math
import textwrap
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = "entry.png"

# ---- palette ----
PAPER = (246, 241, 231)
INK = (22, 22, 22)
NAVY = (20, 38, 74)
NAVY_DK = (13, 26, 52)
GOLD = (198, 148, 52)
RED = (178, 34, 34)
TEAL = (15, 110, 105)
CARD = (255, 255, 255)
GREY = (96, 96, 96)
LINE = (205, 198, 184)
ORANGE = (232, 116, 30)
SPAIN_RED = (170, 21, 27)
SPAIN_GOLD = (241, 191, 0)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap measured with the real font; returns list of lines."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def para(draw, xy, text, fnt, max_w, fill, leading=None):
    """Draw wrapped paragraph; returns y just below the last line."""
    x, y = xy
    leading = leading or int(fnt.size * 1.32)
    for line in wrap(draw, text, fnt, max_w):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def kicker(draw, x, y, text, color):
    """Small caps section label with a short rule."""
    f = font(SANS_B, 15)
    draw.text((x, y), text, font=f, fill=color)
    w = draw.textlength(text, font=f)
    draw.line([(x, y + 22), (x + w, y + 22)], fill=color, width=2)
    return y + 30


def card(draw, x, y, w, h, kicker_text, color, headline, headline_size, body):
    draw.rounded_rectangle([x, y, x + w, y + h], radius=6, fill=CARD,
                           outline=LINE, width=1)
    draw.rectangle([x, y, x + w, y + 5], fill=color)
    kx, ky = x + 16, y + 16
    kicker(draw, kx, ky, kicker_text, color)
    hy = ky + 30
    hy = para(draw, (kx, hy), headline, font(SERIF_B, headline_size),
              w - 32, INK, leading=headline_size + 8)
    para(draw, (kx, hy + 6), body, font(SANS, 15), w - 32, (52, 52, 52),
         leading=20)
    return y + h


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ================= masthead =================
    d.rectangle([0, 0, W, 118], fill=NAVY)
    d.rectangle([0, 118, W, 122], fill=GOLD)
    d.text((512, 16), "THE WORLD IN ONE DAY",
           font=font(SERIF_B, 58), fill=(250, 247, 240), anchor="ma")
    d.text((512, 84), "SUNDAY, 29 NOVEMBER 2026  ·  ONE PAGE, SIX STORIES, THE WHOLE DAY",
           font=font(SANS_B, 16), fill=GOLD, anchor="ma")

    # ================= lead story: Spain votes =================
    lx, ly, lw, lh = 24, 138, 976, 214
    d.rounded_rectangle([lx, ly, lx + lw, ly + lh], radius=6, fill=CARD,
                        outline=LINE, width=1)
    d.rectangle([lx, ly, lx + lw, ly + 5], fill=SPAIN_RED)
    # drawn scene panel on the right: polling station, Spanish flag,
    # ballot box with a ballot going in
    px, py, pw, ph = lx + lw - 316, ly + 16, 300, 182
    d.rectangle([px, py, px + pw, py + ph], fill=(250, 246, 236))
    # Spanish flag stripes across the top of the panel
    d.rectangle([px, py, px + pw, py + 26], fill=SPAIN_RED)
    d.rectangle([px, py + 26, px + pw, py + 52], fill=SPAIN_GOLD)
    d.rectangle([px, py + 52, px + pw, py + 78], fill=SPAIN_RED)
    # ballot box
    bx, by, bw, bh = px + 78, py + 96, 144, 72
    d.rectangle([bx, by, bx + bw, by + bh], fill=(250, 247, 240),
                outline=NAVY, width=3)
    d.rectangle([bx + 22, by + 6, bx + bw - 22, by + 12], fill=NAVY)
    # ballot slip going into the slot, tilted
    slip = [(bx + 52, by - 34), (bx + 104, by - 42), (bx + 110, by + 2),
            (bx + 58, by + 10)]
    d.polygon(slip, fill=(255, 255, 255), outline=(120, 120, 120))
    d.line([(bx + 60, by - 22), (bx + 96, by - 27)], fill=SPAIN_RED, width=4)
    d.line([(bx + 61, by - 12), (bx + 94, by - 16)], fill=GREY, width=2)
    d.line([(bx + 62, by - 2), (bx + 90, by - 6)], fill=GREY, width=2)
    # check mark on the box
    d.text((bx + bw // 2, by + 26), "✓ VOTA", font=font(SANS_B, 22),
           fill=SPAIN_RED, anchor="ma")

    tx = lx + 20
    kicker(d, tx, ly + 18, "LEAD  ·  SPAIN VOTES", SPAIN_RED)
    hy = ly + 48
    hy = para(d, (tx, hy),
              "Spain votes in snap election that could end Sánchez's eight years",
              font(SERIF_B, 30), 620, INK, leading=36)
    para(d, (tx, hy + 6),
         "38.6 million Spaniards choose all 350 seats in Congress; polls "
         "run 09:00–20:00 CET. Final polls put the PP ahead, with Vox the "
         "likely kingmaker — 176 seats for a majority.",
         font(SANS, 16), 620, (52, 52, 52), leading=22)

    # ================= story cards, row 1 =================
    y1 = 368
    card(d, 24, y1, 480, 176, "TAIPEI  ·  TAIWAN DECIDES", TEAL,
         "KMT 11, DPP 10 — and voters say yes to nuclear", 25,
         "The opposition KMT keeps Taipei and New Taipei in local elections; "
         "the DPP flips Taichung and five more. The nuclear referendum "
         "passes 62% to 38%.")
    card(d, 520, y1, 480, 176, "LOS ANGELES  ·  THE QUAKE", (140, 30, 60),
         "Magnitude 5.0 quake rattles Los Angeles", 25,
         "The strongest since 2014 strikes off Manhattan Beach at 09:30; "
         "dozens of aftershocks follow, the largest 4.5. Ceiling tiles fall "
         "at LAX; no major damage reported.")

    # ================= story cards, row 2 =================
    y2 = 560
    card(d, 24, y2, 480, 176, "JERUSALEM  ·  ISRAEL", NAVY,
         "Netanyahu offers rival Eisenkot first turn as PM", 25,
         "In unity-government talks, the PM is reported willing to let the "
         "ex-military chief serve first in a rotation — but the talks stall "
         "over the rotation and coalition terms.")
    card(d, 520, y2, 480, 176, "BOLOGNA  ·  DAVIS CUP", (110, 60, 140),
         "Spain beats Britain 2–0 to reach the Davis Cup final", 25,
         "Jodar beats Norrie 6–2, 7–5, then Alcaraz beats Fery 6–2, 6–1. "
         "Spain plays for the title after a perfect Saturday in Bologna.")

    # ================= wide card: Myanmar =================
    y3 = 752
    d.rounded_rectangle([24, y3, 1000, y3 + 104], radius=6, fill=CARD,
                        outline=LINE, width=1)
    d.rectangle([24, y3, 1000, y3 + 5], fill=RED)
    d.text((44, y3 + 28), "~60", font=font(SERIF_B, 34), fill=RED)
    para(d, (216, y3 + 16),
         "MYANMAR — Three days of airstrikes kill about 60",
         font(SERIF_B, 24), 760, INK, leading=30)
    para(d, (216, y3 + 50),
         "Witnesses say the dead include 21 people at a wedding venue in "
         "Moe Bye — five of them children — in the latest strikes on "
         "civilian gatherings.",
         font(SANS, 15), 760, (52, 52, 52), leading=20)

    # ================= the day in numbers =================
    y4 = 872
    d.text((24, y4), "THE DAY IN NUMBERS", font=font(SANS_B, 15), fill=NAVY)
    d.line([(24, y4 + 22), (1000, y4 + 22)], fill=NAVY, width=2)
    nums = [
        ("38.7M", "voters choose\nSpain's Congress"),
        ("11", "KMT posts in\nTaiwan's locals"),
        ("62%", "yes in Taiwan's\nnuclear referendum"),
        ("5.0", "magnitude of the\nLos Angeles quake"),
        ("2–0", "Spain into the\nDavis Cup final"),
        ("~60", "killed in Myanmar\nairstrikes in 3 days"),
    ]
    cw = 976 // 6
    for i, (big, label) in enumerate(nums):
        cx0 = 24 + i * cw
        d.text((cx0 + cw // 2, y4 + 32), big, font=font(SERIF_B, 30),
               fill=NAVY, anchor="ma")
        for j, ln in enumerate(label.split("\n")):
            d.text((cx0 + cw // 2, y4 + 70 + j * 16), ln,
                   font=font(SANS, 12), fill=GREY, anchor="ma")
        if i:
            d.line([(cx0, y4 + 34), (cx0, y4 + 100)], fill=LINE, width=1)

    # ================= also today band =================
    y5 = 976
    d.rectangle([0, y5, W, y5 + 32], fill=NAVY)
    also = ("ALSO TODAY:  Costa Rica bars UN rapporteur Albanese  •  Argentina "
            "loses Sea Lion bid  •  UK pensions cyberattack  •  Yemen hijack "
            "ends, crew safe  •  Hamas: Israel tried to kill al-Hayya")
    fsize = 13
    while fsize > 9 and d.textlength(also, font=font(SANS, fsize)) > 1000:
        fsize -= 1
    d.text((512, y5 + 8), also, font=font(SANS, fsize),
           fill=(235, 238, 245), anchor="ma")

    # footer
    d.text((512, 1010),
           "Sources: Reuters · BBC · CNN · The Guardian · USGS — the stories leading Sunday 29 November 2026",
           font=font(SANS, 11), fill=GREY, anchor="ma")

    img.save(OUT, "PNG", optimize=True)


if __name__ == "__main__":
    main()
    print("wrote", OUT)
