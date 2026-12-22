"""Nia and the Flying Hat: six shared-reading games with the ending on the reverse."""

import argparse
import json
import re
from itertools import product
from pathlib import Path

from PIL import Image, ImageDraw

import miniluek as m
import moon
import moon_art as art
from luek_model import pattern_of, placement_of
from moon_book import match, mirrored_lid, turns

BOOK = json.loads((m.HERE.parent / "presets/flying-hat/book.json").read_text(encoding="utf-8"))
ART = m.ASSETS / "flying-hat"
MOON = (12, 7, 9, 8, 11, 10)
INK, GOLD = art.INK, art.GOLD
PLUM = "#94334e"
FIELD = re.compile(r"\{([1-6])\}")


def layout(chapter):
    upper = []
    for child, side in enumerate(chapter["sides"], 1):
        pair = [child, MOON[child - 1]]
        upper.extend(pair if side == "L" else pair[::-1])
    return mirrored_lid(upper)


def script(chapter, lang):
    text = chapter[lang]
    if chapter["picture"] == "tea":
        title, lead, task, _ = moon.BOOK["tea"][lang]
        return title, [lead, task], turns("tea", lang)
    words, others = text["words"].split(), text["other"].split()
    if len(words) != 6 or len(others) != 6:
        raise ValueError(f"{chapter['picture']}: expected six word pairs")
    return text["title"], text["lines"], match(words, others)


def check():
    assert len(BOOK) == 6 and len({c["sides"] for c in BOOK}) == 6
    assert all(sum(c["sides"][i] == "L" for c in BOOK) == 3 for i in range(3))
    for chapter in BOOK:
        name = chapter["picture"]
        assert re.fullmatch("[LR]{3}", chapter["sides"])
        if name != "tea":
            assert len(chapter["badges"]) == 6
            assert all(30 <= x <= 1320 and 42 <= y <= 528 for x, y in chapter["badges"])
        for lang in ("en", "de"):
            _, lines, qs = script(chapter, lang)
            assert len(lines) == len(chapter[lang]["after"]) == 2
            assert FIELD.findall(" ".join(lines)) == list("123456"), (name, lang)
            assert len(qs) == 6 and len({w for q in qs for w in (q.answer, q.foil)}) == 12
            for _, word, other in qs:
                assert word != other and word[0] == other[0] and len(word) == len(other), (name, word, other)
                assert all(w.istitle() if lang == "de" else w.islower() for w in (word, other))
            assert not (
                {q.answer.lower() for q in qs} & set(re.findall(r"\w+", chapter[lang].get("title", "").lower()))
            )
        lid = layout(chapter)
        expected = pattern_of(lid)
        assert placement_of(expected) == lid
        for row in lid:
            for a, b in zip(row[::2], row[1::2]):
                assert MOON[min(a, b) - 1] == max(a, b)
        for changes in product((False, True), repeat=6):
            placed = [[t for t in row] for row in lid]
            for row in placed:
                for j in (0, 2, 4):
                    if changes[min(row[j : j + 2]) - 1]:
                        row[j], row[j + 1] = row[j + 1], row[j]
            assert (pattern_of(placed) == expected) == (not any(changes))
    print("Six stories valid in both languages; the same moon queue works for all six.")


def page():
    return Image.new("RGB", (m.W, m.H), "white")


def painting(name, width, height):
    root = art.ART if name == "cherry" else ART
    with Image.open(root / (name + ".jpg")) as src:
        return src.resize((m.px(width), m.px(height)), Image.LANCZOS)


def front(lang, name):
    img = page()
    moon.paste_panel(img, painting("hat", 28.3, 19.5), 0.7, 0.7)
    d = ImageDraw.Draw(img)
    first, second = ("Nia und der", "fliegende Hut") if lang == "de" else ("Nia and the", "Flying Hat")
    moon.write_line(d, 2.1, 5.3, first, 1.52, art.CREAM, 12.5)
    moon.write_line(d, 2.05, 7.26, second, 2.12, GOLD, 12.6)
    if name:
        dedication = ("Für " if lang == "de" else "For ") + name
        moon.write_line(d, 2.17, 12.34, dedication, 0.81, art.CREAM, 11.8)
    return img


def guide(lang):
    img = page()
    d = ImageDraw.Draw(img)
    p = art.Paper(img, m.CM)
    de = lang == "de"
    title = "Du spielst den Mond" if de else "You play the moon"
    moon.write_line(d, 1.7, 1.04, title, 0.94, INK, 22)
    moon.write_line(d, 28, 1.36, "A4  /  100 %", 0.46, art.TEAL, 5, align="r")
    instructions = (
        [
            "Leg den durchsichtigen Deckel auf die Wörter, das Scharnier an die untere Blattkante.",
            "Das Kind bekommt 1 bis 6. Leg deine sechs Plättchen auf die großen Zahlen unten.",
            "Lies bis zur Zahl. Das Kind zeigt oder sagt, was fehlt. Lest beide Wörter mit dieser Zahl.",
            "Fahr mit dem Finger unter Hut und Huf entlang. Welcher Laut ändert sich am Ende?",
            "Das Kind legt die 1 auf Fuchs oder Fisch. Du legst die 12 auf das freie Wort mit der 1.",
            "Weiter bis zur 6. Erst wählt das Kind. Du nimmst das nächste Plättchen von links.",
            "Kasten voll? Zuklappen, umdrehen, öffnen. Vergleicht Farben und helle Ecken.",
            "Dreht das Blatt um und lest weiter. Findet ihr das Wort im Satz wieder?",
        ]
        if de
        else [
            "Lay the clear lid on the words, hinge on the bottom edge of the page.",
            "Give the child tiles 1 to 6. Put your six tiles on the large numbers below.",
            "Pause at each number. Let the child point or say the word. Read both words with that number.",
            "Run a finger under hat and ham as you read. Which sound changes at the end?",
            "The child puts tile 1 on fox or fog. Put tile 12 on the other word marked 1.",
            "Continue to 6. Wait for the child to choose, then take your next tile from the left.",
            "Full box? Close, turn over and open. Compare the colours and the pale corners.",
            "Turn the page and read on. Can you find the word again in the sentence?",
        ]
    )
    cues = ["Start", "Lesen", "Legen", "Ende"] if de else ["Start", "Read", "Play", "Flip"]
    for j, line in enumerate(instructions):
        y = 2.91 + (j // 2) * 2.12 + (j % 2) * 0.73
        if not j % 2:
            moon.write_line(d, 1.7, y, cues[j // 2], 0.54, art.TEAL, 2.1)
        moon.write_line(d, 4, y, line, 0.47, INK, 24.3, False)
    moon.write_line(d, 2.55, 11.92, "Deine Mondplättchen" if de else "Your moon tiles", 0.66, art.TEAL, 14)
    moon.write_line(
        d, 27.15, 12.12, "Von links nach rechts" if de else "Take from left to right", 0.42, INK, 9, False, "r"
    )
    for child, (x, n) in enumerate(zip(m.COLS, MOON), 1):
        m.rrect(d, x, 5.14, 4.02, 4.02, 0.29, "#c9b986", art.CREAM, 0.045)
        p.label(x, 15.86, n, 1.54, INK)
        p.number(x, 13.43, child, 0.355)
    line = (
        "Lass dieses Blatt neben dem Kasten liegen. Die Wortpaare unten im Deckel stehen in der Reihenfolge 6, 4, 5."
        if de
        else "Keep this page beside the box. In the lid, the bottom row of word pairs goes 6, 4, 5."
    )
    moon.write_line(d, m.PW / 2, 18.75, line, 0.4, INK, 24.8, False, "m")
    return img


def game(chapter, n, lang):
    img = page()
    title, lines, qs = script(chapter, lang)
    name = chapter["picture"]
    if name == "tea":
        panel = art.draw_clues("tea", qs)
    else:
        with Image.open(ART / (name + ".jpg")) as src:
            panel = src.convert("RGB")
        p = art.Paper(panel, panel.width / 1350)
        for k, (x, y) in enumerate(chapter["badges"], 1):
            p.number(x, y, k)
        panel = panel.resize((art.WIDTH, art.HEIGHT), Image.LANCZOS, box=(0, 35, panel.width, panel.height - 40))
    moon.paste_panel(img, panel, moon.START, 0.55)
    d = ImageDraw.Draw(img)
    x = m.COLS[0] - m.CELL / 2
    moon.write_line(d, x, 10.12, f"{n:02}   {title}", 0.55, INK, 13)
    moon.write_line(d, x + 19.15, 10.2, chapter[lang]["sound"], 0.43, PLUM, 5.9, align="r")
    for j, line in enumerate(lines):
        moon.shared_line(img, line, x, 10.76 + 0.62 * j)
    lid = layout(chapter)
    m.draw_pattern(d, pattern_of(lid), x + 19.95, 10.69, 0.65, 0.05)
    moon.choice_pairs(img, "tea", qs, lid, show_moon=False)
    prompt = (
        "Mond: Nimm das nächste Plättchen von Seite 2."
        if lang == "de"
        else "Moon: take the next tile from page 2."
    )
    moon.write_line(d, x, 20.01, prompt, 0.32, "#505c79", 17, False)
    moon.write_line(
        d,
        x + 24,
        20.01,
        "Scharnier an diese Kante" if lang == "de" else "Hinge along this edge",
        0.32,
        "#505c79",
        6,
        False,
        "r",
    )
    return img


def ending(chapter, lang):
    img = page()
    d = ImageDraw.Draw(img)
    moon.paste_panel(img, painting(chapter["reveal"], 23.5, 15.76), 3.1, 0.61)
    _, lines, qs = script(chapter, lang)
    for i, line in enumerate(lines):
        words = FIELD.sub(lambda match: qs[int(match[1]) - 1].answer, line)
        moon.write_line(d, m.PW / 2, 16.79 + 0.82 * i, words, 0.57, INK, 26, False, "m")
    for i, line in enumerate(chapter[lang]["after"]):
        moon.write_line(d, m.PW / 2, 18.57 + 0.94 * i, line, 0.62, PLUM, 26.5, align="m")
    return img


def last_pages(lang):
    paint, back = page(), page()
    paint.paste(painting("paint", 26, 17.45), (m.px(1.85), m.px(2.48)))
    question = "Und was trägt Nia? Mal ihr einen Hut!" if lang == "de" else "What about Nia? Draw her a hat!"
    moon.write_line(ImageDraw.Draw(paint), m.PW / 2, 1.3, question, 0.72, INK, 25, align="m")
    moon.paste_panel(back, painting("again", 28.3, 19.5), 0.7, 0.7)
    moon.write_line(
        ImageDraw.Draw(back),
        24.52,
        7.63,
        "Noch mal?" if lang == "de" else "Again?",
        0.99,
        art.CREAM,
        6.6,
        align="m",
    )
    return [paint, back]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--language", choices=["en", "de"], default="en")
    parser.add_argument("-o", "--out", type=Path)
    parser.add_argument("--name", default="", help="optional dedication on the cover only")
    parser.add_argument("--previews", type=Path)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    check()
    if not args.out:
        if args.check:
            return
        parser.error("specify -o FILE.pdf or --check")
    if len(args.name) > 28 or not args.name.isprintable():
        parser.error("use up to 28 printable characters for the dedication")
    pages = [front(args.language, args.name.strip()), guide(args.language)]
    for n, chapter in enumerate(BOOK, 1):
        pages.extend((game(chapter, n, args.language), ending(chapter, args.language)))
    pages.extend(last_pages(args.language))
    pages[0].save(args.out, "PDF", resolution=m.DPI, quality=92, save_all=True, append_images=pages[1:])
    if args.previews:
        args.previews.mkdir(parents=True, exist_ok=True)
        for n, img in enumerate(pages, 1):
            img.resize((m.W // 3, m.H // 3), Image.LANCZOS).save(args.previews / f"page{n:02d}.png")
    print(f"wrote {args.out}: {len(pages)} pages")


if __name__ == "__main__":
    main()
