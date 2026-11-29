#!/usr/bin/env python3
"""Paint 'The World in One Day — Sunday, 29 November 2026' as one
1024x1024 broadsheet PNG.

Everything is drawn from scratch with Pillow: no downloaded pictures,
no network, no randomness. Running this file twice writes the same
bytes both times. Usage: python3 generate.py (writes entry.png here).

The six stories were checked on the morning of 29 Nov 2026 (WIB)
against Reuters, BBC, CNN, The Guardian, the USGS and the CEC-based
Taiwan counts: Spain's snap election today; Taiwan's local results
and nuclear referendum; the Manhattan Beach earthquake; the
Netanyahu–Eisenkot unity talks; Spain's Davis Cup final berth; and
the updated Myanmar airstrike toll."""

from PIL import Image, ImageDraw, ImageFont

PAGE = (1024, 1024)
TARGET = "entry.png"

# Inks and paper tones for the broadsheet.
BG = (246, 241, 231)
FG = (22, 22, 22)
MIDNIGHT = (20, 38, 74)
BRASS = (198, 148, 52)
CRIMSON = (178, 34, 34)
JADE = (15, 110, 105)
SHEET = (255, 255, 255)
MUTED = (96, 96, 96)
RULE = (205, 198, 184)
FLAG_RED = (170, 21, 27)
FLAG_YELLOW = (241, 191, 0)
BODY_GREY = (52, 52, 52)

FONT_DIR = "/usr/share/fonts/truetype/dejavu/"
SERIF = FONT_DIR + "DejaVuSerif.ttf"
SERIF_BOLD = FONT_DIR + "DejaVuSerif-Bold.ttf"
SANS = FONT_DIR + "DejaVuSans.ttf"
SANS_BOLD = FONT_DIR + "DejaVuSans-Bold.ttf"

MARGIN = 24
CONTENT_W = 976


def load_font(path, size):
    """A TrueType face at the requested point size."""
    return ImageFont.truetype(path, size)


class Broadsheet:
    """A 1024x1024 page and the small drawing vocabulary it is built with."""

    def __init__(self):
        self.image = Image.new("RGB", PAGE, BG)
        self.pen = ImageDraw.Draw(self.image)

    def flow_text(self, text, face, max_w):
        """Split text into lines that fit max_w, measured with the real face."""
        out, current = [], ""
        for word in text.split():
            trial = (current + " " + word).strip()
            if self.pen.textlength(trial, font=face) <= max_w:
                current = trial
            else:
                if current:
                    out.append(current)
                current = word
        if current:
            out.append(current)
        return out

    def blurb(self, x, y, text, face, max_w, colour, gap=None):
        """Draw a wrapped paragraph; hand back the y below its last line."""
        gap = gap if gap is not None else int(face.size * 1.32)
        for line in self.flow_text(text, face, max_w):
            self.pen.text((x, y), line, font=face, fill=colour)
            y += gap
        return y

    def tag(self, x, y, text, colour):
        """A small-caps section label with a short rule beneath it."""
        face = load_font(SANS_BOLD, 15)
        self.pen.text((x, y), text, font=face, fill=colour)
        width = self.pen.textlength(text, font=face)
        self.pen.line([(x, y + 22), (x + width, y + 22)], fill=colour, width=2)
        return y + 30

    def story(self, x, y, w, h, label, accent, headline, body,
              headline_pt=25):
        """One white story card: accent bar, label, headline, body copy."""
        pen = self.pen
        pen.rounded_rectangle([x, y, x + w, y + h], radius=6, fill=SHEET,
                              outline=RULE, width=1)
        pen.rectangle([x, y, x + w, y + 5], fill=accent)
        inner_x, inner_y = x + 16, y + 16
        after_tag = self.tag(inner_x, inner_y, label, accent)
        after_head = self.blurb(inner_x, after_tag, headline,
                                load_font(SERIF_BOLD, headline_pt), w - 32,
                                FG, gap=headline_pt + 8)
        self.blurb(inner_x, after_head + 6, body, load_font(SANS, 15),
                   w - 32, BODY_GREY, gap=20)

    def save(self):
        self.image.save(TARGET, "PNG", optimize=True)


def polling_scene(pen, x, y, w, h):
    """A polling station in miniature: Spanish flag, ballot box, a ballot
    slipping into the slot. Drawn with rectangles and one polygon only."""
    pen.rectangle([x, y, x + w, y + h], fill=(250, 246, 236))
    pen.rectangle([x, y, x + w, y + 26], fill=FLAG_RED)
    pen.rectangle([x, y + 26, x + w, y + 52], fill=FLAG_YELLOW)
    pen.rectangle([x, y + 52, x + w, y + 78], fill=FLAG_RED)
    box_x, box_y, box_w, box_h = x + 78, y + 96, 144, 72
    pen.rectangle([box_x, box_y, box_x + box_w, box_y + box_h],
                  fill=(250, 247, 240), outline=MIDNIGHT, width=3)
    pen.rectangle([box_x + 22, box_y + 6, box_x + box_w - 22, box_y + 12],
                  fill=MIDNIGHT)
    slip = [(box_x + 52, box_y - 34), (box_x + 104, box_y - 42),
            (box_x + 110, box_y + 2), (box_x + 58, box_y + 10)]
    pen.polygon(slip, fill=(255, 255, 255), outline=(120, 120, 120))
    pen.line([(box_x + 60, box_y - 22), (box_x + 96, box_y - 27)],
             fill=FLAG_RED, width=4)
    pen.line([(box_x + 61, box_y - 12), (box_x + 94, box_y - 16)],
             fill=MUTED, width=2)
    pen.line([(box_x + 62, box_y - 2), (box_x + 90, box_y - 6)],
             fill=MUTED, width=2)
    pen.text((box_x + box_w // 2, box_y + 26), "✓ VOTA",
             font=load_font(SANS_BOLD, 22), fill=FLAG_RED, anchor="ma")


def build_page():
    """Lay out the whole front page, top to bottom, and return it."""
    page = Broadsheet()
    pen = page.pen

    # ---- masthead: navy band, gold rule, title and dateline ----
    pen.rectangle([0, 0, 1024, 118], fill=MIDNIGHT)
    pen.rectangle([0, 118, 1024, 122], fill=BRASS)
    pen.text((512, 16), "THE WORLD IN ONE DAY",
             font=load_font(SERIF_BOLD, 58), fill=(250, 247, 240), anchor="ma")
    pen.text((512, 84),
             "SUNDAY, 29 NOVEMBER 2026  ·  ONE PAGE, SIX STORIES, THE WHOLE DAY",
             font=load_font(SANS_BOLD, 16), fill=BRASS, anchor="ma")

    # ---- lead story: Spain votes, with the polling scene at right ----
    lx, ly, lw, lh = MARGIN, 138, CONTENT_W, 214
    pen.rounded_rectangle([lx, ly, lx + lw, ly + lh], radius=6, fill=SHEET,
                          outline=RULE, width=1)
    pen.rectangle([lx, ly, lx + lw, ly + 5], fill=FLAG_RED)
    polling_scene(pen, lx + lw - 316, ly + 16, 300, 182)
    text_x = lx + 20
    after_tag = page.tag(text_x, ly + 18, "LEAD  ·  SPAIN VOTES", FLAG_RED)
    after_head = page.blurb(
        text_x, after_tag,
        "Spain votes in snap election that could end Sánchez's eight years",
        load_font(SERIF_BOLD, 30), 620, FG, gap=36)
    page.blurb(text_x, after_head + 6,
               "38.6 million Spaniards choose all 350 seats in Congress; polls "
               "run 09:00–20:00 CET. Final polls put the PP ahead, with Vox the "
               "likely kingmaker — 176 seats for a majority.",
               load_font(SANS, 16), 620, BODY_GREY, gap=22)

    # ---- four story cards in two rows, driven by one list ----
    cards = [
        dict(x=24, y=368, label="TAIPEI  ·  TAIWAN DECIDES", accent=JADE,
             headline="KMT 11, DPP 10 — and voters say yes to nuclear",
             body="The opposition KMT keeps Taipei and New Taipei in local "
                  "elections; the DPP flips Taichung and five more. The nuclear "
                  "referendum passes 62% to 38%."),
        dict(x=520, y=368, label="LOS ANGELES  ·  THE QUAKE",
             accent=(140, 30, 60),
             headline="Magnitude 5.0 quake rattles Los Angeles",
             body="The strongest since 2014 strikes off Manhattan Beach at "
                  "09:30; dozens of aftershocks follow, the largest 4.5. Ceiling "
                  "tiles fall at LAX; no major damage reported."),
        dict(x=24, y=560, label="JERUSALEM  ·  ISRAEL", accent=MIDNIGHT,
             headline="Netanyahu offers rival Eisenkot first turn as PM",
             body="In unity-government talks, the PM is reported willing to let "
                  "the ex-military chief serve first in a rotation — but the "
                  "talks stall over the rotation and coalition terms."),
        dict(x=520, y=560, label="BOLOGNA  ·  DAVIS CUP",
             accent=(110, 60, 140),
             headline="Spain beats Britain 2–0 to reach the Davis Cup final",
             body="Jodar beats Norrie 6–2, 7–5, then Alcaraz beats Fery 6–2, "
                  "6–1. Spain plays for the title after a perfect Saturday in "
                  "Bologna."),
    ]
    for spec in cards:
        page.story(spec["x"], spec["y"], 480, 176, spec["label"],
                   spec["accent"], spec["headline"], spec["body"])

    # ---- wide card: Myanmar, led by one big number ----
    wy = 752
    pen.rounded_rectangle([24, wy, 1000, wy + 104], radius=6, fill=SHEET,
                          outline=RULE, width=1)
    pen.rectangle([24, wy, 1000, wy + 5], fill=CRIMSON)
    pen.text((44, wy + 28), "~60", font=load_font(SERIF_BOLD, 34),
             fill=CRIMSON)
    page.blurb(216, wy + 16, "MYANMAR — Three days of airstrikes kill about 60",
               load_font(SERIF_BOLD, 24), 760, FG, gap=30)
    page.blurb(216, wy + 50,
               "Witnesses say the dead include 21 people at a wedding venue in "
               "Moe Bye — five of them children — in the latest strikes on "
               "civilian gatherings.",
               load_font(SANS, 15), 760, BODY_GREY, gap=20)

    # ---- the day in numbers: six figures, six captions ----
    ny = 872
    pen.text((24, ny), "THE DAY IN NUMBERS",
             font=load_font(SANS_BOLD, 15), fill=MIDNIGHT)
    pen.line([(24, ny + 22), (1000, ny + 22)], fill=MIDNIGHT, width=2)
    figures = [
        ("38.7M", "voters choose\nSpain's Congress"),
        ("11", "KMT posts in\nTaiwan's locals"),
        ("62%", "yes in Taiwan's\nnuclear referendum"),
        ("5.0", "magnitude of the\nLos Angeles quake"),
        ("2–0", "Spain into the\nDavis Cup final"),
        ("~60", "killed in Myanmar\nairstrikes in 3 days"),
    ]
    col_w = CONTENT_W // 6
    for idx, (big, caption) in enumerate(figures):
        col_x = 24 + idx * col_w
        centre = col_x + col_w // 2
        pen.text((centre, ny + 32), big, font=load_font(SERIF_BOLD, 30),
                 fill=MIDNIGHT, anchor="ma")
        for j, line in enumerate(caption.split("\n")):
            pen.text((centre, ny + 70 + j * 16), line,
                     font=load_font(SANS, 12), fill=MUTED, anchor="ma")
        if idx:
            pen.line([(col_x, ny + 34), (col_x, ny + 100)], fill=RULE, width=1)

    # ---- also-today band: one line of briefs, shrunk to fit ----
    band_y = 976
    pen.rectangle([0, band_y, 1024, band_y + 32], fill=MIDNIGHT)
    briefs = ("ALSO TODAY:  Costa Rica bars UN rapporteur Albanese  •  "
              "Argentina loses Sea Lion bid  •  UK pensions cyberattack  •  "
              "Yemen hijack ends, crew safe  •  Hamas: Israel tried to kill "
              "al-Hayya")
    size = 13
    while size > 9 and pen.textlength(briefs, font=load_font(SANS, size)) > 1000:
        size -= 1
    pen.text((512, band_y + 8), briefs, font=load_font(SANS, size),
             fill=(235, 238, 245), anchor="ma")

    # ---- footer: where the day's news was checked ----
    pen.text((512, 1010),
             "Sources: Reuters · BBC · CNN · The Guardian · USGS — the stories "
             "leading Sunday 29 November 2026",
             font=load_font(SANS, 11), fill=MUTED, anchor="ma")
    return page


if __name__ == "__main__":
    build_page().save()
    print("wrote", TARGET)
