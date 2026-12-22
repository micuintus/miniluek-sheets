"""Nia’s Picture Atlas: forty bilingual pages for the miniLÜK box, and the extras for the website."""

import argparse
from pathlib import Path

from PIL import Image, ImageDraw

import miniluek as m
from atlas_art import (
    BLUE,
    HEIGHT,
    PINK,
    WIDTH,
    Detail,
    answers,
    badge,
    control_pattern,
    hinge,
    write_line,
)
from atlas_book import PAGES, WHOLE, check, layout, turns
from atlas_scenes import half_page
from luek_model import pattern_of
from moon_art import INK, TEAL

FOOT = {
    "en": dict(
        pink="1–6   Pink circle",
        blue="7–12   Blue square",
        whole="Choose from all twelve answers.",
        pause="You can pause after six.",
        name="Name the pictures together first.",
        hinge="Hinge along this edge",
    ),
    "de": dict(
        pink="1–6   Rosa Kreis",
        blue="7–12   Blaues Quadrat",
        whole="Alle zwölf Antworten stehen zur Wahl.",
        pause="Pause nach sechs möglich.",
        name="Erst zusammen die Bilder benennen.",
        hinge="Scharnier an diese Kante",
    ),
}
# Pages on which another name for a picture would change the answer.
SPOKEN = set("rhymes picnic kites igloo pear cablecar nightpost farmyard dominoes".split())


def read_aloud(d, x, story, colour):
    f = m.font(0.53, False)
    lines = [""]
    for word in story.split():
        trial = (lines[-1] + " " + word).strip()
        if d.textlength(trial, f) > m.px(WIDTH - 0.6):
            lines.append(word)
        else:
            lines[-1] = trial
    if len(lines) > 3:
        raise ValueError(story)
    for k, line in enumerate(lines):
        write_line(d, x + 0.30, 6.98 + k * 0.76, line, 0.53, colour, WIDTH - 0.6, False)


def questions(img, d, sid, qs):
    k = 0.0102
    for i, q in enumerate(qs):
        x, y = 0.7 + i // 6 * (WIDTH + 0.2), 6.82 + i % 6 * 0.55
        with Detail(img, (x + 0.05) / k, (y - 0.28) / k, 0.56 / k, 0.56 / k, m.CM * k) as p:
            badge(p, (x + 0.33) / k, y / k, sid, i)
        write_line(d, x + 0.83, y - 0.17, q.clue.value, 0.425, INK, WIDTH - 1.0, False)


def mount(page, painting, x, y):
    """Hang a painting on the page, with round corners."""
    w, h = painting.size
    mask = Image.new("L", (3 * w, 3 * h))
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, 3 * w - 1, 3 * h - 1), 3 * m.px(0.42), fill=255)
    page.paste(painting, (m.px(x), m.px(y)), mask.resize((w, h), Image.LANCZOS))


def render(sid, lang):
    entry = PAGES[sid]
    qs = turns(sid, lang)
    lid = layout(sid)
    img = Image.new("RGB", (m.W, m.H), "white")
    d = ImageDraw.Draw(img)
    for half, name in enumerate(entry.get("art_" + lang, entry["art"])):
        x = 0.7 + half * (WIDTH + 0.2)
        painting = half_page(sid, lang, name, qs, half)
        mount(img, painting, x, 0.5)
        if "story" in entry:
            read_aloud(d, x, entry["story"][lang][half], INK)
        elif "questions" not in entry:
            assert abs(painting.height - m.px(HEIGHT)) < 2
    if "questions" in entry:
        questions(img, d, sid, qs)
    title, setup, question = entry[lang]
    left = m.COLS[0] - m.CELL / 2
    number = str(list(PAGES).index(sid) + 1)
    write_line(d, left, 10.11, number, 0.56, TEAL, 1.4)
    write_line(d, left + 0.45 + 0.33 * len(number), 10.11, title, 0.56, INK, 17.5)
    write_line(d, left, 10.81, setup, 0.41, INK, 19.15, False)
    write_line(d, left, 11.39, question, 0.44, TEAL, 19.15)
    control_pattern(img, pattern_of(lid), left + 19.85, 10.31)
    hinge(img, left + 19.85, 10.19, 4.15)
    answers(img, sid, qs, lid, lang)
    foot = FOOT[lang]
    if sid in WHOLE:
        write_line(d, left, 20.0, foot["whole"], 0.35, INK, 9, False)
    else:
        write_line(d, left, 20.0, foot["pink"], 0.35, PINK, 4.0)
        write_line(d, left + 4.4, 20.0, foot["blue"], 0.35, BLUE, 4.5)
    write_line(d, left + 9.85, 20.0, foot["name" if sid in SPOKEN else "pause"], 0.34, INK, 7.3, False)
    write_line(d, left + 24, 20.0, foot["hinge"], 0.34, INK, 6, False, "r")
    hinge(img, left + 24 - d.textlength(foot["hinge"], m.font(0.34, False)) / m.CM - 1.45, 20.15, 1.2)
    return img


def select(value):
    ids = list(PAGES)
    chosen = [ids[int(v) - 1] if v.isdigit() and 0 < int(v) <= len(ids) else v for v in value.split(",")]
    if set(chosen) - set(PAGES):
        raise argparse.ArgumentTypeError("choose page numbers from 1 to 40 or names such as picnic")
    return chosen


def build(args):
    if args.extras:
        from atlas_extras import extras

        yield from extras(args.language)
        return
    for sid in args.only or PAGES:
        yield render(sid, args.language)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="test every page without drawing it")
    parser.add_argument("--language", choices=["en", "de"], default="en")
    parser.add_argument("--only", type=select, help="for example 7,15 or picnic,hop")
    parser.add_argument("--extras", action="store_true", help="how to play, paper tiles and fit test")
    parser.add_argument("--previews", type=Path)
    parser.add_argument("-o", "--out", type=Path)
    args = parser.parse_args()
    check()
    if args.check and not args.out:
        return
    if not args.out:
        parser.error("specify -o FILE.pdf or --check")
    if args.extras and args.only:
        parser.error("--extras makes a separate file")
    if args.previews:
        args.previews.mkdir(parents=True, exist_ok=True)
    title = "Nias Bilderatlas" if args.language == "de" else "Nia’s Picture Atlas"
    if args.extras:
        title += ": Spielanleitung" if args.language == "de" else ": How to play"
    for number, img in enumerate(build(args), 1):
        img.save(
            args.out,
            "PDF",
            resolution=m.DPI,
            quality=94,
            append=number > 1,
            title=title if number == 1 else None,
        )
        if args.previews:
            img.resize((m.W // 3, m.H // 3), Image.LANCZOS).save(args.previews / f"page{number:02}.png")
    print(f"wrote {args.out}: {number} pages")


if __name__ == "__main__":
    main()
