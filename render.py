#!/usr/bin/env python3
"""Render the 26 November 2026 world-news summary image.

Draws a single 1600x1600 PNG with Pillow: a masthead, six story panels
in a 2x3 grid, and an "also today" ticker. Every story below was checked
against reporting published on 26 November 2026 (Reuters, BBC, CNBC,
Al Jazeera, Euronews, The Guardian, via the day's news round-ups).

Run:  python3 render.py            -> writes entry.png next to this file
Requires Pillow and the DejaVu fonts shipped with most Linux systems.
No network access, fully deterministic.
"""

from __future__ import annotations

from PIL import Image, ImageDraw, ImageFont

SIZE = 1600
OUT = "entry.png"

# --- palette -------------------------------------------------------------
BG = (13, 24, 40)          # deep navy page
PANEL = (23, 39, 60)       # panel fill
PANEL_EDGE = (52, 76, 110) # panel border
INK = (238, 242, 247)      # headline white
BODY = (196, 209, 224)     # body grey-blue
MUTED = (139, 157, 180)    # captions
GOLD = (245, 166, 35)
RED = (229, 72, 77)
BLUE = (91, 141, 239)
ORANGE = (247, 107, 21)
PURPLE = (142, 124, 255)
TEAL = (46, 197, 182)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(name: str, size: int) -> ImageFont.FreeTypeFont:
    return ImageFont.truetype(f"{FONT_DIR}/{name}", size)


F_TITLE = font("DejaVuSans-Bold.ttf", 64)
F_SUB = font("DejaVuSans.ttf", 30)
F_TAG = font("DejaVuSans-Bold.ttf", 24)
F_HEAD = font("DejaVuSans-Bold.ttf", 37)
F_BODY = font("DejaVuSans.ttf", 27)
F_STAT = font("DejaVuSans-Bold.ttf", 30)
F_TICK = font("DejaVuSans-Bold.ttf", 26)
F_TICK_BODY = font("DejaVuSans.ttf", 26)
F_SRC = font("DejaVuSans.ttf", 21)

# --- stories -------------------------------------------------------------
# (tag, place, accent, headline, body, stat, icon)
STORIES = [
    (
        "TRADE", "WASHINGTON", GOLD,
        "US proposes tariffs on 14 partners",
        "The USTR proposed new duties on China, the EU, Japan and "
        "eleven others, citing factory overcapacity \u2014 18\u201320% for "
        "several Asian exporters. Beijing and Brussels rejected the move.",
        "14 PARTNERS HIT", "bars",
    ),
    (
        "GULF", "KUWAIT CITY", RED,
        "Drone attack kills two Italians in Kuwait",
        "Two Rheinmetall Italia technicians died at an air-defence "
        "station; four more were hurt. Kuwait blamed Iran, which "
        "denied any role.",
        "2 KILLED \u00b7 4 HURT", "drone",
    ),
    (
        "WAR", "KYIV", BLUE,
        "Russia and Ukraine trade overnight strikes",
        "Russian ballistic missiles hit Kyiv, killing at least three. "
        "Ukraine said it struck a Russian air base, damaging five "
        "planes. Trump urged Putin to pull back.",
        "87 MISSILES DOWNED", "burst",
    ),
    (
        "DISASTER", "CAIRO", ORANGE,
        "Tanker fire kills 31 on Cairo ring road",
        "A fuel tanker overturned and caught fire on the Ring Road, "
        "killing 31 people and injuring 21. The driver, detained, "
        "admitted speeding while overtaking.",
        "31 DEAD \u00b7 21 HURT", "flame",
    ),
    (
        "ASIA", "PYONGYANG", PURPLE,
        "Kim vows a bigger nuclear arsenal",
        "Kim Jong Un toured nuclear-weapons facilities and called for "
        "wider deployment of tactical nuclear weapons, brushing off "
        "a Trump overture.",
        "TACTICAL NUKES", "atom",
    ),
    (
        "SPACE", "WASHINGTON", TEAL,
        "FCC clears SpaceX's million-satellite plan",
        "The FCC authorised up to 1,000,000 satellites for orbital "
        "data centres. Amazon objected; scientists warn of crowded "
        "skies.",
        "1,000,000 SATELLITES", "sat",
    ),
]

TICKER = (
    "ALSO TODAY   \u00b7   Hern\u00e1ndez de Cos picked to lead the ECB   "
    "\u00b7   Ebola cases pass 12,000 in DR Congo   \u00b7   EU leaders clash "
    "over a \u20ac2 trillion budget"
)


def wrap(draw: ImageDraw.ImageDraw, text: str, fnt, width: int) -> list[str]:
    """Greedy word wrap to a pixel width."""
    lines: list[str] = []
    for paragraph in text.split("\n"):
        line = ""
        for word in paragraph.split(" "):
            trial = f"{line} {word}".strip()
            if draw.textlength(trial, font=fnt) <= width or not line:
                line = trial
            else:
                lines.append(line)
                line = word
        if line:
            lines.append(line)
    return lines


# --- pictograms (simple geometric icons, drawn with PIL primitives) ------
def icon_bars(d: ImageDraw.ImageDraw, x: int, y: int, c) -> None:
    for i, h in enumerate((34, 56, 82)):
        bx = x + i * 34
        d.rectangle([bx, y + 96 - h, bx + 24, y + 96], fill=c)
    d.line([x - 6, y + 96, x + 104, y + 96], fill=c, width=5)


def icon_drone(d: ImageDraw.ImageDraw, x: int, y: int, c) -> None:
    d.ellipse([x + 34, y + 34, x + 66, y + 66], fill=c)
    for cx, cy in ((x + 8, y + 8), (x + 84, y + 8),
                   (x + 8, y + 84), (x + 84, y + 84)):
        d.ellipse([cx - 12, cy - 12, cx + 12, cy + 12], outline=c, width=5)
        d.line([cx, cy, x + 50, y + 50], fill=c, width=4)


def icon_burst(d: ImageDraw.ImageDraw, x: int, y: int, c) -> None:
    cx, cy = x + 50, y + 50
    for k in range(8):
        ang = k * 3.14159 / 4
        ex = cx + 46 * (1 if k % 2 == 0 else 0.55) * _cos(ang)
        ey = cy + 46 * (1 if k % 2 == 0 else 0.55) * _sin(ang)
        d.line([cx, cy, int(ex), int(ey)], fill=c, width=7)
    d.ellipse([cx - 13, cy - 13, cx + 13, cy + 13], fill=c)


def _cos(a: float) -> float:
    import math
    return math.cos(a)


def _sin(a: float) -> float:
    import math
    return math.sin(a)


def icon_flame(d: ImageDraw.ImageDraw, x: int, y: int, c) -> None:
    pts = [(x + 50, y + 2), (x + 78, y + 38), (x + 92, y + 66),
           (x + 70, y + 98), (x + 30, y + 98), (x + 8, y + 66),
           (x + 22, y + 38)]
    d.polygon(pts, fill=c)


def _fit_font(draw: ImageDraw.ImageDraw, text: str, start: int,
              max_width: int) -> ImageFont.FreeTypeFont:
    """Largest DejaVu regular size at which text fits max_width."""
    size = start
    while size > 10:
        fnt = font("DejaVuSans.ttf", size)
        if draw.textlength(text, font=fnt) <= max_width:
            return fnt
        size -= 1
    return font("DejaVuSans.ttf", 10)


def icon_atom(d: ImageDraw.ImageDraw, x: int, y: int, c) -> None:
    cx, cy = x + 50, y + 50
    d.ellipse([cx - 48, cy - 48, cx + 48, cy + 48], outline=c, width=6)
    for start in (210, 330, 90):
        d.pieslice([cx - 34, cy - 34, cx + 34, cy + 34],
                   start=start, end=start + 60, fill=c)
    d.ellipse([cx - 10, cy - 10, cx + 10, cy + 10], fill=c)


def icon_sat(d: ImageDraw.ImageDraw, x: int, y: int, c) -> None:
    d.rectangle([x + 38, y + 38, x + 62, y + 62], fill=c)
    d.rectangle([x + 2, y + 30, x + 32, y + 70], outline=c, width=5)
    d.rectangle([x + 68, y + 30, x + 98, y + 70], outline=c, width=5)
    d.line([x + 32, y + 50, x + 38, y + 50], fill=c, width=4)
    d.line([x + 62, y + 50, x + 68, y + 50], fill=c, width=4)
    d.arc([x + 18, y + 66, x + 82, y + 108], start=0, end=180, fill=c, width=5)


ICONS = {"bars": icon_bars, "drone": icon_drone, "burst": icon_burst,
         "flame": icon_flame, "atom": icon_atom, "sat": icon_sat}


def draw_panel(img: Image.Image, d: ImageDraw.ImageDraw, box, story) -> None:
    tag, place, accent, headline, body, stat, icon = story
    x0, y0, x1, y1 = box
    d.rounded_rectangle(box, radius=18, fill=PANEL, outline=PANEL_EDGE,
                        width=2)
    d.rectangle([x0, y0, x1, y0 + 8], fill=accent)
    pad = 30
    tx = x0 + pad
    # tag chip
    chip = f"{tag}  \u00b7  {place}"
    cw = d.textlength(chip, font=F_TAG) + 28
    cy = y0 + 34
    d.rounded_rectangle([tx, cy, tx + cw, cy + 40], radius=20, fill=accent)
    d.text((tx + 14, cy + 6), chip, font=F_TAG, fill=(10, 18, 30))
    # icon, top right: drawn at 100px, scaled to 64, clear of the chip
    overlay = Image.new("RGBA", (100, 100), (0, 0, 0, 0))
    od = ImageDraw.Draw(overlay)
    ICONS[icon](od, 0, 0, accent + (255,))
    overlay = overlay.resize((64, 64), Image.LANCZOS)
    img.paste(overlay, (x1 - 94, y0 + 30), overlay)
    # headline
    hy = y0 + 104
    for i, line in enumerate(wrap(d, headline, F_HEAD, x1 - x0 - 2 * pad)):
        d.text((tx, hy + i * 46), line, font=F_HEAD, fill=INK)
    # body
    by = hy + 46 * len(wrap(d, headline, F_HEAD, x1 - x0 - 2 * pad)) + 14
    for i, line in enumerate(wrap(d, body, F_BODY, x1 - x0 - 2 * pad)):
        d.text((tx, by + i * 36), line, font=F_BODY, fill=BODY)
    # stat chip, bottom left
    sw = d.textlength(stat, font=F_STAT) + 32
    sy = y1 - 34 - 44
    d.rounded_rectangle([tx, sy, tx + sw, sy + 44], radius=22,
                        outline=accent, width=3)
    d.text((tx + 16, sy + 7), stat, font=F_STAT, fill=accent)


def main() -> None:
    img = Image.new("RGB", (SIZE, SIZE), BG)
    d = ImageDraw.Draw(img)

    # masthead
    d.text((60, 44), "THE WORLD IN ONE IMAGE", font=F_TITLE, fill=INK)
    d.text((60, 122),
           "Thursday, 26 November 2026  \u00b7  six stories that defined the day",
           font=F_SUB, fill=MUTED)
    d.line([60, 178, SIZE - 60, 178], fill=GOLD, width=4)

    # 2 x 3 grid of panels (panel width/height derived from the
    # margins and gaps, so the grid always fills the band exactly)
    margin, gap = 60, 24
    top, bottom = 204, 1380
    pw = (SIZE - 2 * margin - 2 * gap) // 3
    ph = (bottom - top - gap) // 2
    for i, story in enumerate(STORIES):
        row, col = divmod(i, 3)
        x0 = margin + col * (pw + gap)
        y0 = top + row * (ph + gap)
        draw_panel(img, d, (x0, y0, x0 + pw, y0 + ph), story)

    # ticker (font shrinks until the line fits the band)
    d.rounded_rectangle([60, 1412, SIZE - 60, 1496], radius=14,
                        outline=PANEL_EDGE, width=2)
    tick_font = _fit_font(d, TICKER, 26, SIZE - 2 * 60 - 48)
    d.text((84, 1436), TICKER, font=tick_font, fill=BODY)

    # sources (same fit, two lines if it still will not fit at 21)
    src = ("Sources: Reuters \u00b7 BBC \u00b7 CNBC \u00b7 Al Jazeera \u00b7 "
           "Euronews \u00b7 The Guardian \u2014 reporting published "
           "26 Nov 2026 (UTC). Drawn summary, not photographs.")
    src_font = _fit_font(d, src, 21, SIZE - 2 * 60)
    d.text((60, 1524), src, font=src_font, fill=MUTED)

    img.save(OUT, "PNG")
    print(f"wrote {OUT} ({SIZE}x{SIZE})")


if __name__ == "__main__":
    main()
