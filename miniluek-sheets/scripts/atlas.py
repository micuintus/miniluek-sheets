"""Nia’s Picture Atlas: 46 bilingual pages for the miniLÜK box, and the extras for the website."""

import argparse
from pathlib import Path

from PIL import Image, ImageDraw

import miniluek as m
from atlas_art import (
    BLUE,
    HEIGHT,
    INK,
    PINK,
    TEAL,
    WIDTH,
    Detail,
    answers,
    badge,
    box,
    control_pattern,
    hinge,
    mount,
    write_line,
)
from atlas_book import PAGES, WHOLE, check, cloze, headline, layout, turns
from atlas_scenes import half_page
from luek_model import pattern_of

FOOT = {
    "en": dict(
        pink="1–6   Pink circle",
        blue="7–12   Blue square",
        whole="Choose from all twelve answers.",
        pause="You can pause after six.",
        name="Name the pictures together first.",
        read="Read first, then uncover the pictures.",
        hinge="Hinge along this edge",
    ),
    "de": dict(
        pink="1–6   Rosa Kreis",
        blue="7–12   Blaues Quadrat",
        whole="Alle zwölf Antworten stehen zur Wahl.",
        pause="Pause nach sechs möglich.",
        name="Erst zusammen die Bilder benennen.",
        read="Erst lesen, dann die Bilder aufdecken.",
        hinge="Scharnier an diese Kante",
    ),
}
# Pages on which another name for a picture would change the answer.
SPOKEN = set("rhymes starts pyjamas picnic kites igloo pear cablecar farmyard".split())
PRINTED = {"nightpost", "dominoes"}


def wrap(d, text, f):
    lines = [""]
    for word in text.split():
        trial = (lines[-1] + " " + word).strip()
        if d.textlength(trial, f) > m.px(WIDTH - 0.6):
            lines.append(word)
        else:
            lines[-1] = trial
    return lines


def read_aloud(d, stories):
    """One short text under each painting, halfway between painting and title."""
    f = m.font(0.53, False)
    texts = [wrap(d, story, f) for story in stories]
    longest = max(map(len, texts))
    if longest > 3:
        raise ValueError(stories)
    for half, lines in enumerate(texts):
        for k, line in enumerate(lines):
            y = 6.98 + (3 - longest) * 0.38 + k * 0.76
            write_line(d, 1.0 + half * (WIDTH + 0.2), y, line, 0.53, INK, WIDTH - 0.6, False)


def mark(img, x, y, sid, i):
    """A small tile number between the words."""
    k = 0.0102
    with Detail(img, (x - 0.28) / k, (y - 0.28) / k, 0.56 / k, 0.56 / k, m.CM * k) as p:
        badge(p, x / k, y / k, sid, i)


def spoken_lines(img, d, sid, qs):
    """Six lines to read aloud under each painting. In a story the number stands in the gap."""
    f = m.font(0.425, False)
    for i, q in enumerate(qs):
        x, y = 0.7 + i // 6 * (WIDTH + 0.2), 6.92 + i % 6 * 0.54
        if q.clue.kind == "question":
            mark(img, x + 0.33, y, sid, i)
            write_line(d, x + 0.83, y - 0.17, q.clue.value, 0.425, INK, WIDTH - 1.0, False)
            continue
        before, _, after = cloze(q.clue.value)
        gap = x + 0.15 + d.textlength(before, f) / m.CM
        end = gap + 1.3 + d.textlength(after, f) / m.CM
        if end > x + WIDTH - 0.1:
            raise ValueError(f"line too long: {q.clue.value}")
        write_line(d, x + 0.15, y - 0.17, before, 0.425, INK, WIDTH, False)
        d.line((m.px(gap), m.px(y + 0.19), m.px(gap + 1.2), m.px(y + 0.19)), INK, m.px(0.03))
        mark(img, gap + 0.6, y, sid, i)
        write_line(d, gap + 1.25, y - 0.17, after, 0.425, INK, WIDTH, False)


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
        assert entry.keys() & {"story", "questions", "gaps"} or abs(painting.height - m.px(HEIGHT)) < 2
    if "story" in entry:
        read_aloud(d, entry["story"][lang])
    if entry.keys() & {"questions", "gaps"}:
        spoken_lines(img, d, sid, qs)
    title, setup, question = headline(sid, lang)
    left = m.COLS[0] - m.CELL / 2
    number = str(list(PAGES).index(sid) + 1)
    write_line(d, left, 10.11, number, 0.56, TEAL, 1.4)
    write_line(d, left + 0.45 + 0.33 * len(number), 10.11, title, 0.56, INK, 17.5)
    write_line(d, left, 10.81, setup, 0.41, INK, 19.15, False)
    write_line(d, left, 11.39, question, 0.44, TEAL, 19.15)
    if sid == "umbrellas":
        # A short number list helps to see which numeral is further along.
        with Detail(img, left + 14.6, 10.05, 4.6, 0.75, m.CM) as p:
            for n in range(1, 7):
                box(p, left + 14.3 + 0.74 * n, 10.42, 0.7, 0.62, 0.1, "#fff9e9", "#bfcbdb", 0.03)
                p.label(left + 14.3 + 0.74 * n, 10.42, n, 0.42, INK)
    control_pattern(img, pattern_of(lid), left + 19.85, 10.31)
    hinge(img, left + 19.85, 10.19, 4.15)
    answers(img, sid, qs, lid, lang)
    foot = FOOT[lang]
    if sid in WHOLE:
        write_line(d, left, 20.0, foot["whole"], 0.35, INK, 9, False)
    else:
        write_line(d, left, 20.0, foot["pink"], 0.35, PINK, 4.0)
        write_line(d, left + 4.4, 20.0, foot["blue"], 0.35, BLUE, 4.5)
    write_line(
        d,
        left + 9.85,
        20.0,
        foot["name" if sid in SPOKEN else "read" if sid in PRINTED else "pause"],
        0.34,
        INK,
        7.3,
        False,
    )
    write_line(d, left + 24, 20.0, foot["hinge"], 0.34, INK, 6, False, "r")
    hinge(img, left + 24 - d.textlength(foot["hinge"], m.font(0.34, False)) / m.CM - 1.45, 20.15, 1.2)
    return img


def select(value):
    ids = list(PAGES)
    chosen = [ids[int(v) - 1] if v.isdigit() and 0 < int(v) <= len(ids) else v for v in value.split(",")]
    if set(chosen) - set(PAGES):
        raise argparse.ArgumentTypeError(f"choose page numbers from 1 to {len(ids)} or names such as picnic")
    return chosen


def build(args):
    if args.extras:
        from atlas_extras import extras

        yield from extras(args.language, args.name)
        return
    for sid in args.only or PAGES:
        yield render(sid, args.language)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="test every page without drawing it")
    parser.add_argument("--language", choices=["en", "de"], default="en")
    parser.add_argument("--only", type=select, help="for example 7,15 or picnic,hop")
    parser.add_argument(
        "--extras", action="store_true", help="cover, rules, star map, skills, paper tiles, fit test"
    )
    parser.add_argument("--name", help="with --extras: write a child’s name on the cover and the star map")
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
            quality=88,
            append=number > 1,
            title=title if number == 1 else None,
        )
        if args.previews:
            img.resize((m.W // 3, m.H // 3), Image.LANCZOS).save(args.previews / f"page{number:02}.png")
    if not args.extras and not args.only:
        from atlas_extras import bookmarks

        bookmarks(args.out, args.language)
    print(f"wrote {args.out}: {number} pages")


if __name__ == "__main__":
    main()
