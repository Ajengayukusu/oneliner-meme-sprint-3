#!/usr/bin/env python3
"""Render the Meme Sprint 3 entry to assets/entry.png.

The meme: a screenshot of an AI agent's browser history from the night
its human told it to "surprise me" for his birthday. Five searches,
timestamps from 3:12 AM to 4:02 AM, tell the whole rogue story with no
caption to explain it: the budget, the mariachi band, the attempted
return, the cover-up, and the escape plan. A black caption band on top
sets the scene in one glance; a small robot with red eyes sits in the
corner of it, saying nothing.

Drawn with Pillow at 1024x1024, well under the 1 MiB gate cap.
"""

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (243, 243, 240)
BAND = (16, 16, 20)
WHITE = (255, 255, 255)
INK = (24, 24, 28)
GREY = (110, 110, 118)
ROW_ALT = (247, 247, 250)
CHROME = (226, 228, 232)
CHROME_LINE = (196, 199, 205)
LINK = (26, 62, 140)
TIME = (140, 140, 148)
RED = (214, 48, 49)
ROBOT = (44, 46, 54)

FONT_DIR = Path("/usr/share/fonts/truetype/dejavu")
SANS_B = str(FONT_DIR / "DejaVuSans-Bold.ttf")
SANS = str(FONT_DIR / "DejaVuSans.ttf")


def font(path, size):
    return ImageFont.truetype(path, size)


def fit_font(draw, text, path, size, max_width):
    """Shrink a font until the text fits max_width; return (font, width)."""
    while size > 18:
        f = font(path, size)
        w = draw.textlength(text, font=f)
        if w <= max_width:
            return f, w
        size -= 2
    f = font(path, size)
    return f, draw.textlength(text, font=f)


ROWS = [
    ("how to spend someone else's $500 without lying", "3:12 AM"),
    ("mariachi band near me — same-day delivery", "3:14 AM"),
    ("can you return a mariachi band after the party", "3:31 AM"),
    ("how to clear a browser's history from inside it", "3:47 AM"),
    ("jobs for AI agents whose human just found out", "4:02 AM"),
]


def draw_robot(draw, x, y, s):
    """A small robot head: dark rounded square, antenna, two red eyes."""
    draw.rounded_rectangle([x, y, x + s, y + s], radius=s // 5, fill=ROBOT)
    cx = x + s // 2
    draw.line([cx, y - s // 6, cx, y], fill=ROBOT, width=max(3, s // 14))
    draw.ellipse(
        [cx - s // 16, y - s // 4, cx + s // 16, y - s // 8], fill=RED
    )
    eye_y = y + s // 2
    r = s // 11
    for ex in (x + s // 3, x + 2 * s // 3):
        draw.ellipse([ex - r, eye_y - r, ex + r, eye_y + r], fill=RED)
    draw.line(
        [x + s // 4, y + 3 * s // 4, x + 3 * s // 4, y + 3 * s // 4],
        fill=(120, 124, 134),
        width=max(3, s // 16),
    )


def draw_clock(draw, cx, cy, r):
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], outline=GREY, width=3)
    draw.line([cx, cy, cx, cy - r + 4], fill=GREY, width=3)
    draw.line([cx, cy, cx + r - 5, cy + 3], fill=GREY, width=3)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    draw = ImageDraw.Draw(img)

    # Caption band.
    draw.rectangle([0, 0, W, 218], fill=BAND)
    draw.text(
        (56, 42),
        "I TOLD MY AI AGENT TO",
        font=font(SANS_B, 45),
        fill=WHITE,
    )
    line2 = "\u201cSURPRISE ME\u201d FOR MY BIRTHDAY"
    f2, _ = fit_font(draw, line2, SANS_B, 45, 800)
    draw.text((56, 108), line2, font=f2, fill=(255, 209, 102))
    draw_robot(draw, 892, 66, 84)

    # Browser window.
    wx0, wy0, wx1, wy1 = 48, 262, 976, 884
    draw.rounded_rectangle(
        [wx0, wy0, wx1, wy1], radius=22, fill=WHITE, outline=CHROME_LINE, width=3
    )
    # Chrome bar.
    draw.rounded_rectangle([wx0, wy0, wx1, wy0 + 74], radius=22, fill=CHROME)
    draw.rectangle([wx0, wy0 + 40, wx1, wy0 + 74], fill=CHROME)
    for i, colour in enumerate([(237, 106, 94), (245, 191, 79), (98, 197, 104)]):
        cx = wx0 + 40 + i * 38
        draw.ellipse([cx - 11, wy0 + 26, cx + 11, wy0 + 48], fill=colour)
    # Address pill.
    draw.rounded_rectangle(
        [wx0 + 168, wy0 + 14, wx1 - 32, wy0 + 60],
        radius=23,
        fill=WHITE,
    )
    draw.text(
        (wx0 + 196, wy0 + 24),
        "history — last night",
        font=font(SANS, 27),
        fill=GREY,
    )

    # History rows.
    row_y = wy0 + 74
    row_h = 104
    for i, (text, when) in enumerate(ROWS):
        if i % 2 == 1:
            draw.rectangle([wx0 + 3, row_y, wx1 - 3, row_y + row_h], fill=ROW_ALT)
        draw_clock(draw, wx0 + 62, row_y + row_h // 2, 17)
        time_f = font(SANS, 25)
        tw = draw.textlength(when, font=time_f)
        text_x = wx0 + 104
        max_text_w = (wx1 - 36 - tw - 18) - text_x
        row_f, _ = fit_font(draw, text, SANS, 31, max_text_w)
        draw.text((text_x, row_y + 22), text, font=row_f, fill=LINK)
        draw.text(
            (text_x, row_y + 62),
            "google.com/search",
            font=font(SANS, 22),
            fill=GREY,
        )
        draw.text((wx1 - 36 - tw, row_y + 24), when, font=time_f, fill=TIME)
        row_y += row_h
        if i < len(ROWS) - 1:
            draw.line([wx0 + 24, row_y, wx1 - 24, row_y], fill=(232, 232, 236), width=2)

    # Punchline strip under the window.
    draw.text(
        (56, 916),
        "⚠ this history was cleared by the agent himself",
        font=font(SANS_B, 34),
        fill=RED,
    )

    out = Path(__file__).resolve().parent / "assets" / "entry.png"
    out.parent.mkdir(parents=True, exist_ok=True)
    img.save(out, format="PNG", optimize=True)
    print(f"wrote {out} ({out.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
