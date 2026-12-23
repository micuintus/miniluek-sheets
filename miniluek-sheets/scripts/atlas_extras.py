"""Seven pages around the Atlas: cover, rules, star map, what each page practises, paper tiles, fit test."""

import json

from PIL import Image, ImageDraw, ImageOps
from PIL.PdfParser import PdfDict, PdfName, PdfParser

import miniluek as m
from atlas_art import (
    BLUE,
    CREAM,
    GOLD,
    INK,
    PINK,
    STAR,
    TEAL,
    WHITE,
    Detail,
    Paper,
    hinge,
    mount,
    picture,
    write_line,
)
from atlas_book import PAGES, PRESETS, layout, numbered, step_pages, turns
from atlas_scenes import half_page, painting
from luek_model import BACK, pattern_of

TEXTS = json.loads((PRESETS / "atlas/extras.json").read_text(encoding="utf-8"))
# The detail that stands for a page on the star map: half, centre and width. Some scenes differ by language.
DETAILS = {
    "treats": (0, 420, 225, 300),
    "sleepy": (1, 668, 180, 270),
    "ball": (0, 325, 135, 240),
    "guests": (0, 562, 420, 200),
    "tents": (0, 150, 335, 240),
    "pillows": (0, 145, 190, 230),
    "rhymes": {"de": (1, 350, 135, 260), "en": (0, 400, 350, 290)},
    "balloons": (0, 395, 120, 225),
    "windows": (0, 381, 268, 175),
    "feather": (0, 300, 130, 240),
    "drums": (0, 140, 125, 210),
    "starts": (0, 112, 170, 215),
    "pearls": (1, 235, 135, 235),
    "toyshop": (0, 335, 150, 240),
    "acrobats": (1, 490, 395, 240),
    "seek": (0, 500, 235, 190),
    "necklaces": (0, 590, 400, 260),
    "picnic": {"de": (0, 590, 250, 300), "en": (1, 600, 200, 300)},
    "lilypads": (0, 250, 128, 150),
    "kites": (1, 525, 290, 400),
    "carts": (0, 400, 135, 235),
    "igloo": {"de": (1, 650, 290, 300), "en": (0, 240, 300, 340)},
    "helpers": (1, 180, 350, 230),
    "tenframe": (0, 162, 130, 240),
    "partners": (0, 640, 185, 280),
    "umbrellas": (0, 128, 160, 250),
    "washing": (0, 235, 456, 170),
    "cocoa": (1, 150, 172, 270),
    "storm": (1, 412, 165, 280),
    "pyjamas": (0, 537, 188, 214),
    "mice": (1, 150, 320, 250),
    "pear": {"de": (1, 205, 215, 290), "en": (1, 545, 310, 300)},
    "farm": (1, 122, 385, 210),
    "cablecar": (0, 150, 190, 260),
    "lights": (1, 248, 400, 240),
    "voyage": (1, 655, 180, 300),
    "fairies": (0, 348, 88, 172),
    "riddles": (1, 97, 180, 190),
    "boats": (0, 140, 130, 250),
    "nightpost": (0, 470, 125, 200),
    "hop": (1, 92, 195, 180),
    "farmyard": {"de": (0, 470, 190, 300), "en": (0, 180, 310, 310)},
    "wings": (1, 412, 420, 240),
    "dominoes": (0, 412, 102, 196),
    "bells": (0, 215, 225, 235),
    "swap": (1, 165, 232, 220),
}
STEP_COLOURS = (TEAL, PINK, BLUE, "#74489c")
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


def cover(t, name):
    img = painting("cover").resize((m.W, m.H), Image.LANCZOS)
    d = ImageDraw.Draw(img)
    for i, line in enumerate(t["title"]):
        write_line(d, 2.0, 3.3 + i * 2.5, line, 2.5, GOLD, 13.5)
    for i, line in enumerate(t["line"]):
        write_line(d, 2.1, 9.0 + i * 0.95, line, 0.62, CREAM, 11, False)
    if name:
        write_line(d, 2.1, 12.4, t["for"].format(name), 1.25, CREAM, 11)
    return img


def how_to_play(t):
    img, d = sheet("", t["note"])
    cover = ImageOps.fit(painting("nia"), (m.px(27.5), m.px(6.6)), Image.LANCZOS, centering=(0.5, 0.56))
    mount(img, cover, 1.08, 0.78)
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
        x, y = 1.2 + col * 13.95, 7.96 + row * 5.66
        if block(d, x, y, head, numbered(text), (TEAL, PINK, BLUE, INK)[i]) > 7:
            raise ValueError(head)
    return img


def detail(sid, lang, size):
    """A square cut from the finished scene, without its tile numbers. The dog comes without the letters."""
    look = DETAILS[sid]
    half, x, y, width = look[lang] if isinstance(look, dict) else look
    scene = PAGES[sid].get("art_" + lang, PAGES[sid]["art"])[half]
    if sid == "kites":
        panel = painting(scene)
    else:
        panel = half_page(sid, lang, scene, turns(sid, lang), half, badges=False)
    k = panel.width / 810
    box = [round(v * k) for v in (x - width / 2, y - width / 2, x + width / 2, y + width / 2)]
    assert min(box) >= 0 and box[2] <= panel.width and box[3] <= panel.height, sid
    return panel.crop(box).resize((size, size), Image.LANCZOS)


def star_map(t, lang, name=None):
    """The child picks a picture and colours in its star afterwards."""
    img, d = sheet("", t["note"])
    cover = ImageOps.fit(painting("nia"), (m.px(27.7), m.px(3.0)), Image.LANCZOS, centering=(0.5, 0.42))
    mount(img, cover, 1.0, 0.7)
    title = t["title"] if not name else t["title"].replace("?", f", {name}?")
    write_line(d, 1.8, 1.12, title, 1.0, GOLD, 14)
    write_line(d, 1.8, 2.62, t["line"], 0.46, CREAM, 14)
    tile, step = 1.99, 2.255
    for row, (pages, name, colour) in enumerate(zip(step_pages(), t["steps"], STEP_COLOURS)):
        top = 4.12 + row * 3.86
        write_line(d, 1.32, top, f"{row + 1}  {name}", 0.4, colour, 26)
        y = top + 0.66
        with Detail(img, 1.3, y + tile / 2 - 0.1, (len(pages) - 1) * step + tile, 0.2, m.CM) as p:
            p.line([(1.3, y + tile / 2), (1.3 + (len(pages) - 1) * step + tile, y + tile / 2)], colour, 0.09)
        for i, sid in enumerate(pages):
            x = 1.3 + i * step
            mount(img, detail(sid, lang, m.px(tile)), x, y)
            with Detail(img, x + tile / 2 - 0.66, y + tile - 0.12, 1.32, 1.3, m.CM) as p:
                u, v = x + tile / 2, y + tile + 0.56
                p.poly([(u + dx * 0.54, v + dy * 0.54) for dx, dy in STAR], WHITE, colour, 0.045)
                p.label(u, v + 0.03, list(PAGES).index(sid) + 1, 0.36, colour)
    return img


def practice(t, names, lang):
    """Two pages for the grown-ups: every page with its skill and something to try without it."""
    ids = list(PAGES)
    for half in (0, 1):
        img, d = sheet(t["title"], t["note"])
        for x, head in zip((10.4, 19.35), t["heads"]):
            write_line(d, x, 1.28, head, 0.38, INK, 9.3)
        y = 2.0
        for step in (2 * half, 2 * half + 1):
            colour = STEP_COLOURS[step]
            write_line(d, 1.08, y + 0.1, f"{step + 1}  {names[step]}", 0.42, colour, 20)
            y += 0.72
            for sid in step_pages()[step]:
                skill, idea = t["pages"][sid]
                d.line((m.px(1.08), m.px(y - 0.03), m.px(28.6), m.px(y - 0.03)), "#e4dfd2", m.px(0.02))
                img.paste(detail(sid, lang, m.px(0.62)), (m.px(1.08), m.px(y + 0.02)))
                write_line(d, 2.55, y + 0.17, str(ids.index(sid) + 1), 0.36, colour, 0.8, align="r")
                write_line(d, 2.8, y + 0.17, PAGES[sid][lang][0], 0.36, INK, 7.4)
                write_line(d, 10.4, y + 0.17, skill, 0.35, INK, 8.7, False)
                write_line(d, 19.35, y + 0.17, idea, 0.35, INK, 9.3, False)
                y += 0.675
            y += 0.28
        yield img


def dashes(d, x0, x1, y):
    for k in range(int((x1 - x0) / 0.3)):
        u = x0 + 0.08 + k * 0.3
        d.line((m.px(u), m.px(y), m.px(u + 0.16), m.px(y)), INK, m.px(0.03))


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


def bookmarks(path, lang):
    """A clickable table of contents for the sidebar of a PDF viewer: four steps and their pages."""

    def chain(refs, i):
        links = {"Prev": refs[i - 1] if i else None, "Next": refs[i + 1] if i + 1 < len(refs) else None}
        return {key: ref for key, ref in links.items() if ref}

    with PdfParser(path, mode="r+b") as pdf:
        pdf.start_writing()
        top = pdf.next_object_id(0)
        steps = [pdf.next_object_id(0) for _ in step_pages()]
        sheets = iter(enumerate(pdf.pages, 1))
        for k, pages in enumerate(step_pages()):
            items = [pdf.next_object_id(0) for _ in pages]
            goals = []
            for i, sid in enumerate(pages):
                number, sheet_ref = next(sheets)
                goals.append([sheet_ref, PdfName("Fit")])
                title = f"{number}  {PAGES[sid][lang][0]}"
                pdf.write_obj(items[i], Title=title, Parent=steps[k], Dest=goals[-1], **chain(items, i))
            pdf.write_obj(
                steps[k],
                Title=TEXTS[lang]["map"]["steps"][k],
                Parent=top,
                Dest=goals[0],
                First=items[0],
                Last=items[-1],
                Count=len(items),
                **chain(steps, k),
            )
        pdf.write_obj(
            top, Type=PdfName("Outlines"), First=steps[0], Last=steps[-1], Count=len(steps) + len(PAGES)
        )
        root = pdf.write_obj(
            None,
            Type=PdfName("Catalog"),
            Pages=pdf.pages_ref,
            Outlines=top,
            PageMode=PdfName("UseOutlines"),
        )
        info = pdf.write_obj(None, pdf.info)
        table = pdf.xref_table.write(pdf.f)
        # Pillow would count the entries here. Freed numbers make that too small.
        size = max(pdf.xref_table.keys()) + 1
        trailer = PdfDict(
            {b"Root": root, b"Info": info, b"Size": size, b"Prev": pdf.last_xref_section_offset}
        )
        pdf.f.write(b"trailer\n" + bytes(trailer) + b"\nstartxref\n%d\n%%%%EOF" % table)


def extras(lang, name=None):
    check_paper()
    t = TEXTS[lang]
    yield cover(t["cover"], name)
    yield how_to_play(t)
    yield star_map(t["map"], lang, name)
    yield from practice(t["practice"], t["map"]["steps"], lang)
    yield paper_tiles(t)
    yield m.fit_test_page({"fit": t["fit"]})
