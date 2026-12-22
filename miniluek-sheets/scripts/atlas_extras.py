"""Three pages for the website: how to play, paper tiles for families without a box, fit test."""

import json

from PIL import Image, ImageDraw, ImageOps

import miniluek as m
from atlas_art import BLUE, PINK, hinge, picture, write_line
from atlas_book import PAGES, PRESETS, layout
from atlas_scenes import painting
from luek_model import BACK, pattern_of
from moon import paste_panel
from moon_art import CREAM, GOLD, INK, TEAL, Paper

TEXTS = json.loads((PRESETS / "atlas/extras.json").read_text(encoding="utf-8"))
UPSIDE = {"BL": "TL", "TL": "BL", "BR": "TR", "TR": "BR"}


def paper_back(tile):
    """What a paper tile shows once it is flipped over its upper edge and stays in its place."""
    colour, corner = BACK[tile]
    return colour, UPSIDE[corner]


def check_paper():
    """On every page the flipped paper tiles show the printed pattern, although nobody turns a box."""
    for sid in PAGES:
        lid = layout(sid)
        assert [[paper_back(t) for t in row] for row in lid] == pattern_of(lid), sid


def sheet(title, footer):
    img = Image.new("RGB", (m.W, m.H), "#fffcf6")
    d = ImageDraw.Draw(img)
    if title:
        write_line(d, 1.08, 0.82, title, 0.85, INK, 25.9)
    if footer:
        write_line(d, 1.08, 19.65, footer, 0.38, TEAL, 27.4, False)
    return img, d


def block(d, x, y, header, body, colour, width=12.85, size=0.45, lead=0.61):
    write_line(d, x, y, header, 0.535, colour, width)
    lines = [""]
    for word in body.split(" "):
        trial = (lines[-1] + " " + word).strip()
        if d.textlength(trial, m.font(size, False)) > m.px(width):
            lines.append(word)
        else:
            lines[-1] = trial
    for i, line in enumerate(lines):
        write_line(d, x, y + 0.82 + i * lead, line, size, INK, width, False)
    return len(lines)


def how_to_play(t):
    img, d = sheet("", t["note"])
    cover = ImageOps.fit(painting("nia"), (m.px(27.5), m.px(6.6)), Image.LANCZOS, centering=(0.5, 0.56))
    paste_panel(img, cover, 1.08, 0.78)
    write_line(d, 2.1, 2.1, t["title"], 1.04, GOLD, 14)
    write_line(d, 2.1, 3.8, t["tag"], 0.48, CREAM, 12.3)
    p = Paper(img, m.CM)
    p.oval(2.81, 5.75, 0.58, 0.58, PINK, CREAM, 0.06)
    p.label(2.81, 5.75, "4", 0.74, CREAM)
    for x in (4.38, 5.91):
        picture(p, x, 5.75, "tulip", 1.33)
    p.line([(7.2, 5.75), (8.7, 5.75)], GOLD, 0.08)
    p.line([(8.3, 5.4), (8.7, 5.75), (8.3, 6.1)], GOLD, 0.08)
    p.oval(10.15, 5.75, 0.86, 0.86, CREAM, PINK, 0.09)
    p.label(10.15, 5.75, "2", 1.03, INK)
    for i, (head, text) in enumerate(t["steps"]):
        row, col = divmod(i, 2)
        if block(d, 1.2 + col * 13.95, 7.96 + row * 5.66, head, text, (TEAL, PINK, BLUE, INK)[i]) > 7:
            raise ValueError(head)
    return img


def dashes(d, x0, x1, y):
    for k in range(int((x1 - x0) / 0.3)):
        u = x0 + 0.08 + k * 0.3
        d.line((m.px(u), m.px(y), m.px(u + 0.16), m.px(y)), "#8792a3", m.px(0.03))


def paper_tiles(t):
    img, d = sheet(t["tiles"], "")
    img.paste("white", (0, m.px(4.5), m.W, m.H))
    for i, (head, text) in enumerate(t["paper"]):
        block(d, 1.1 + i * 9.35, 2.0, head, text, (TEAL, PINK, BLUE)[i], 8.7, 0.38, 0.5)
    side, gap = 3.7, 0.5
    left, top = (29.7 - 6 * side - 5 * gap) / 2, 5.0
    for tile in range(1, 13):
        row, col = divmod(tile - 1, 6)
        x, y = left + col * (side + gap), top + row * (2 * side + 0.45)
        box = (m.px(x), m.px(y), m.px(x + side), m.px(y + 2 * side))
        d.rectangle(box, "white")
        d.text((m.px(x + side / 2), m.px(y + side / 2)), str(tile), INK, m.font(2.0), "mm")
        colour, corner = paper_back(tile)
        x0, y0, x1, y1 = m.px(x), m.px(y + side), m.px(x + side), m.px(y + 2 * side)
        d.rectangle((x0, y0, x1, y1), m.TILE_RGB[colour])
        middle = (x0 + x1) // 2
        a = x0 if corner[1] == "L" else x1
        tip = y0 if corner[0] == "T" else y1
        d.polygon([(a, y0), (a, y1), (middle, tip)], m.CREAM)
        hinge(img, x + side / 2 - 0.6, y + side + 0.2, 1.2)
        dashes(d, x, x + side, y + side)
        d.rectangle(box, outline=INK, width=m.px(0.025))
    return img


def extras(lang):
    check_paper()
    t = TEXTS[lang]
    yield how_to_play(t)
    yield paper_tiles(t)
    yield m.fit_test_page({"fit": t["fit"]})
