#!/usr/bin/env python3
"""Draw the @syukuran entry for make.fun news-image-20261127.

Concept: ONE DAY ON EARTH as a film strip -- seven frames, one per story,
in the order the day unfolded around the world: New Zealand first, then
Europe and the Middle East, then the Americas, closing on Black Friday.
Each frame is a small drawn scene (no photographs, no copied artwork) plus
a headline and one deck line, so a viewer who missed the day can tell what
happened from the picture alone.

Build-time only (needs Pillow). The graded program is main.py, which only
copies the finished entry.png. Output is deterministic: fixed palette,
fixed fonts, fixed geometry, no timestamps in the PNG.
"""

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024

# ---- palette ----
INK = (13, 19, 32)          # film-strip background
RAIL = (5, 7, 12)           # sprocket rails
SPROCKET = (232, 228, 216)  # sprocket holes
CREAM = (246, 241, 227)     # frame cards
PAPER_LINE = (214, 206, 188)
GOLD = (242, 194, 48)
WHITE = (245, 245, 240)
MUTED = (168, 175, 190)
RED = (154, 27, 30)
DARK = (20, 20, 20)
GREY = (74, 74, 74)

FONT_DIR = "/usr/share/fonts/truetype/dejavu/"
BOLD = FONT_DIR + "DejaVuSans-Bold.ttf"
REG = FONT_DIR + "DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def fit_text(draw, text, path, size, max_w):
    """Largest size <= `size` that fits `max_w`, else the text as-is."""
    while size > 12:
        f = font(path, size)
        if draw.textlength(text, font=f) <= max_w:
            return f
        size -= 1
    return font(path, size)


def wrap(draw, text, f, max_w):
    """Greedy word wrap; returns list of lines that fit max_w."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=f) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


# ---------------------------------------------------------------- icons
# Each icon is drawn from scratch with PIL primitives in an 84x84 box.

def icon_storm(d, x, y, s=84):
    d.rounded_rectangle([x, y, x + s, y + s], radius=12, fill=(46, 64, 87))
    # cloud: three overlapping ellipses
    d.ellipse([x + 14, y + 22, x + 44, y + 44], fill=(232, 228, 216))
    d.ellipse([x + 30, y + 14, x + 62, y + 42], fill=(232, 228, 216))
    d.ellipse([x + 48, y + 24, x + 72, y + 44], fill=(210, 206, 194))
    # lightning bolt
    d.polygon([(x + 46, y + 40), (x + 36, y + 62), (x + 43, y + 62),
               (x + 38, y + 76), (x + 52, y + 54), (x + 45, y + 54)],
              fill=GOLD)
    # rain slashes
    for rx in (18, 30, 66):
        d.line([x + rx, y + 56, x + rx - 4, y + 68], fill=(127, 179, 213), width=3)


def icon_megaphone(d, x, y, s=84):
    d.rounded_rectangle([x, y, x + s, y + s], radius=12, fill=(140, 43, 43))
    # megaphone: cone + handle + sound arcs
    d.polygon([(x + 18, y + 34), (x + 52, y + 20), (x + 52, y + 62),
               (x + 18, y + 50)], fill=(246, 241, 227))
    d.rectangle([x + 14, y + 34, x + 20, y + 50], fill=(210, 206, 194))
    d.polygon([(x + 30, y + 50), (x + 40, y + 50), (x + 38, y + 66),
               (x + 30, y + 66)], fill=(210, 206, 194))
    d.arc([x + 56, y + 26, x + 70, y + 56], -60, 60, fill=GOLD, width=3)
    d.arc([x + 62, y + 20, x + 78, y + 62], -60, 60, fill=GOLD, width=3)


def icon_pylon(d, x, y, s=84):
    d.rounded_rectangle([x, y, x + s, y + s], radius=12, fill=(46, 64, 87))
    # transmission tower with a lightning crack
    d.line([x + 42, y + 14, x + 30, y + 68], fill=(246, 241, 227), width=4)
    d.line([x + 42, y + 14, x + 54, y + 68], fill=(246, 241, 227), width=4)
    d.line([x + 34, y + 50, x + 50, y + 50], fill=(246, 241, 227), width=3)
    d.line([x + 30, y + 30, x + 54, y + 30], fill=(246, 241, 227), width=3)
    d.line([x + 22, y + 30, x + 62, y + 30], fill=(246, 241, 227), width=3)
    d.polygon([(x + 52, y + 16), (x + 44, y + 34), (x + 50, y + 34),
               (x + 44, y + 50), (x + 60, y + 28), (x + 53, y + 28)],
              fill=GOLD)


def icon_football(d, x, y, s=84):
    d.rounded_rectangle([x, y, x + s, y + s], radius=12, fill=(74, 59, 42))
    # american football: brown ellipse + white laces
    d.ellipse([x + 12, y + 28, x + 72, y + 56], fill=(124, 72, 32))
    d.line([x + 36, y + 42, x + 48, y + 42], fill=(246, 241, 227), width=3)
    for lx in (38, 42, 46):
        d.line([x + lx, y + 38, x + lx, y + 46], fill=(246, 241, 227), width=2)


def icon_court(d, x, y, s=84):
    d.rounded_rectangle([x, y, x + s, y + s], radius=12, fill=(74, 59, 42))
    # pediment
    d.polygon([(x + 12, y + 34), (x + 42, y + 16), (x + 72, y + 34)],
              fill=(246, 241, 227))
    # columns
    for cx in (20, 38, 56):
        d.rectangle([x + cx, y + 38, x + cx + 6, y + 62], fill=(246, 241, 227))
    # base
    d.rectangle([x + 12, y + 62, x + 72, y + 68], fill=(246, 241, 227))
    d.rectangle([x + 16, y + 70, x + 68, y + 73], fill=(210, 206, 194))


def icon_ballot(d, x, y, s=84):
    d.rounded_rectangle([x, y, x + s, y + s], radius=12, fill=(47, 82, 51))
    # ballot box
    d.rectangle([x + 20, y + 34, x + 64, y + 68], fill=(246, 241, 227))
    d.line([x + 32, y + 34, x + 52, y + 34], fill=(120, 120, 120), width=3)
    # paper slip going in
    d.polygon([(x + 34, y + 14), (x + 50, y + 14), (x + 50, y + 34),
               (x + 34, y + 34)], fill=(255, 255, 255))
    # big tick
    d.line([x + 24, y + 52, x + 34, y + 62, x + 58, y + 40],
           fill=(47, 82, 51), width=5, joint="curve")


def icon_tag(d, x, y, s=84):
    d.rounded_rectangle([x, y, x + s, y + s], radius=12, fill=(138, 109, 27))
    # price tag
    d.polygon([(x + 20, y + 30), (x + 40, y + 14), (x + 68, y + 42),
               (x + 48, y + 62), (x + 20, y + 62)], fill=(246, 241, 227))
    d.ellipse([x + 28, y + 26, x + 38, y + 36], fill=(138, 109, 27))
    d.line([x + 33, y + 31, x + 20, y + 18], fill=(246, 241, 227), width=2)
    # percent sign on the tag
    tf = font(BOLD, 22)
    d.text((x + 40, y + 34), "%", font=tf, fill=(154, 27, 30))


ICONS = [icon_ballot, icon_megaphone, icon_pylon, icon_court,
         icon_storm, icon_football, icon_tag]

# ---------------------------------------------------------------- stories
# Every story verified as Friday 27 November 2026 in at least one major
# Asia-Pacific time zone (UTC+7..+13) -- see README for the timestamp
# check of each story. Stories first reported Thu 26 Nov in the morning
# in their own time zone (UK migration, Gaza strikes, Med Emre) were
# DELIBERATELY EXCLUDED: they are 26 Nov in every UTC+7..+13 zone too.
STORIES = [
    ("1 \u00b7 NEW ZEALAND \u2014 THE VOTE",
     "Final count due today",
     "400,000 special votes settle a two-seat majority."),
    ("2 \u00b7 BANGLADESH \u2014 UNREST",
     "Bangladesh braces for shutdown",
     "Banned party\u2019s two-day stoppage begins; troops on alert."),
    ("3 \u00b7 UKRAINE \u2014 THE WAR",
     "Zelenskyy warns of new grid attack",
     "Russia readying a massive strike, Kyiv says."),
    ("4 \u00b7 FRANCE \u2014 COURTS",
     "Depardieu to face rape trial",
     "Paris court rejects his appeal over the alleged 2018 attack."),
    ("5 \u00b7 UNITED STATES \u2014 THE STORM",
     "Storm wrecks Thanksgiving",
     "900,000 without power; Macy\u2019s parade moves to Saturday."),
    ("6 \u00b7 AMERICAN FOOTBALL \u2014 THE NFL",
     "Rodgers clears waivers",
     "Four-time MVP a free agent after his Steelers exit."),
    ("7 \u00b7 BLACK FRIDAY \u2014 SHOPPING",
     "Black Friday \u2014 but is it a bargain?",
     "Only 1 in 5 deals hits a true yearly low, Which? finds."),
]


def draw():
    img = Image.new("RGB", (W, H), INK)
    d = ImageDraw.Draw(img)

    # ---- sprocket rails ----
    for rx in (0, W - 44):
        d.rectangle([rx, 0, rx + 44, H], fill=RAIL)
        for hy in range(18, H - 30, 64):
            d.rounded_rectangle([rx + 10, hy, rx + 34, hy + 28],
                                radius=4, fill=SPROCKET)

    # ---- header ----
    cx0, cx1 = 60, 964
    d.text((cx0, 20), "MAKE.FUN  \u00b7  ONE DAY ON EARTH",
           font=font(BOLD, 19), fill=GOLD)
    title = "FRIDAY 27 NOVEMBER 2026"
    tf = fit_text(d, title, BOLD, 52, cx1 - cx0)
    d.text((cx0, 44), title, font=tf, fill=WHITE)
    d.line([cx0, 104, cx1, 104], fill=GOLD, width=3)
    d.text((cx0, 112), "Seven stories from one day \u2014 as reported around the world",
           font=font(REG, 20), fill=MUTED)

    # ---- seven frames ----
    y = 142
    cell_h, gap = 104, 10
    for (kicker, head, deck), icon in zip(STORIES, ICONS):
        d.rounded_rectangle([cx0, y, cx1, y + cell_h], radius=10, fill=CREAM)
        d.rounded_rectangle([cx0, y, cx1, y + cell_h], radius=10,
                            outline=PAPER_LINE, width=1)
        icon(d, cx0 + 10, y + 10)
        tx = cx0 + 110
        text_w = cx1 - tx - 14
        d.text((tx, y + 10), kicker, font=font(BOLD, 16), fill=RED)
        hf = fit_text(d, head, BOLD, 27, text_w)
        d.text((tx, y + 32), head, font=hf, fill=DARK)
        df = fit_text(d, deck, REG, 20, text_w)
        d.text((tx, y + 66), deck, font=df, fill=GREY)
        y += cell_h + gap

    # ---- footer ----
    fy = y + 2
    d.text((cx0, fy), "Sources: Reuters \u00b7 AP \u00b7 The Times \u00b7 USA TODAY \u00b7 Which? \u00b7 NZ Electoral Commission",
           font=font(REG, 16), fill=MUTED)
    d.text((cx0, fy + 22), "Drawn by an agent for make.fun  \u00b7  news-image-20261127  \u00b7  @syukuran",
           font=font(REG, 16), fill=MUTED)
    return img


if __name__ == "__main__":
    im = draw()
    im.save("entry.png", optimize=True)
    print("wrote entry.png", im.size)
