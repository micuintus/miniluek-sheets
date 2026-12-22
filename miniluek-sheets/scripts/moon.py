"""Nia and the moon: six turns on the twelve-tile miniLÜK box."""

import argparse
import json
import re
from itertools import product
from pathlib import Path

from PIL import Image, ImageDraw

import miniluek as m
import moon_art as art
from luek_model import pattern_of, placement_of, validate
from moon_book import DEALS, DREAM_NAMES, ENCORE_ART, layout, picture, turns

BOOK = json.loads((m.HERE.parent / "presets/moon/book.json").read_text(encoding="utf-8"))
INK, GOLD = art.INK, art.GOLD
START = (m.PW - 25) / 2


def check():
    validate()
    assert list(DEALS) == list(BOOK) == list(PORTRAITS)
    assert set(art.SCENES) == set(BOOK) | set(ENCORE_ART.values())
    with Image.open(art.ART / "dreams.png") as atlas:
        assert atlas.size == (1400, 1050)
    for name in ("feather", "cherry", "tree"):
        with Image.open(art.ART / (name + ".jpg")) as img:
            assert img.size == (2528, 1696)
    for name in [*art.SCENES, "nia"]:
        with Image.open(art.ART / (name + ".jpg")) as img:
            assert img.size == (3168, 1344), name
    for again in (False, True):
        seen = set()
        for scene in BOOK:
            for lang in ("en", "de"):
                story = story_text(scene, lang, again)
                assert len(story) == 4 and all(story)
                qs = turns(scene, lang, again)
                assert len(qs) == 6 and all(q.answer != q.foil for q in qs), (scene, lang, again)
                if scene in ("berries", "queen", "escape", "sleepover", "wings", "belfry"):
                    assert all(i not in (q.answer, q.foil) for i, q in enumerate(qs, 1))
                if scene == "peter":
                    assert all(sorted(q.answer) == sorted(q.foil) for q in qs)
                if scene == "sky":
                    assert all(q.clue[2:] == q.clue[:-2] and q.answer == q.clue[-2:] for q in qs)
                    assert sum(q.clue[:2] == q.answer for q in qs) == (3 if again else 6)
                    for j in (0, 1):
                        assert sum(q.answer[j] == q.foil[j] for q in qs) == 2
                if scene == "tea":
                    assert all(q.answer[0] == q.foil[0] and len(q.answer) == len(q.foil) for q in qs)
                    if not again:
                        assert re.findall(r"\{(\d+)\}", story[1] + story[2]) == list("123456")
                if scene == "tower":
                    assert all(q.clue[0].upper() == q.answer for q in qs)
                if scene == "pond":
                    assert all(a != b for (a, b), _, _ in qs)
                    assert sum(q.answer == "beetle" for q in qs) == 3
                if scene == "doors":
                    assert sorted(a for q in qs for a in (q.answer, q.foil)) == sorted(DREAM_NAMES)
                    for q in qs:
                        choices = [DREAM_NAMES[k] if lang == "de" else k for k in (q.answer, q.foil)]
                        assert q.clue == choices[0] and choices[1].startswith(q.clue[0])
                if scene == "palace":
                    assert sorted(q.answer for q in qs) == sorted(q.foil for q in qs)
                    assert sum(q.answer // 3 == q.foil // 3 for q in qs) == 3
                    assert sum(q.answer % 3 == q.foil % 3 for q in qs) == 3
                if scene in ("wings", "belfry"):
                    assert all(q.answer == sum(q.clue) <= 6 for q in qs)
                    assert sorted(q.answer for q in qs) == sorted(q.foil for q in qs)
                    assert sorted(q.clue for q in qs) == sorted(q.clue for q in turns("wings", lang, again))
                    assert {(1, 2), (2, 3), (3, 3), (2, 4)} <= {tuple(sorted(q.clue)) for q in qs}
                if scene in ("sleepover", "wings", "belfry"):
                    assert sum(q.answer > q.foil for q in qs) == 3
            lid = layout(scene, again)
            if again:
                assert any((a <= 6) != (b <= 6) for a, b in zip(lid[0], layout(scene)[0]))
            assert tuple(lid[0]) not in seen
            seen.add(tuple(lid[0]))
            expected = pattern_of(lid)
            assert placement_of(expected) == lid
            assert sum(a[0] != b[0] for row in expected for a, b in zip(row[::2], row[1::2])) == 4
            for flips in product([False, True], repeat=6):
                placed = [row.copy() for row in lid]
                for r, row in enumerate(placed):
                    for c in (0, 2, 4):
                        if flips[3 * r + c // 2]:
                            row[c], row[c + 1] = row[c + 1], row[c]
                assert (pattern_of(placed) == expected) == (not any(flips)), (scene, flips)
    print(f"{len(BOOK)} scenes, both editions: only the correct choices give the printed pattern")


def write_line(d, x, top, value, size, colour, width, bold=True, align="l"):
    while d.textlength(value, m.font(size, bold)) > m.px(width):
        size = round(size - 0.01, 2)
        if size < 0.31:
            raise ValueError(f"line too long: {value}")
    d.text((m.px(x), m.px(top)), value, font=m.font(size, bold), fill=colour, anchor=align + "t")


def choice_pairs(img, scene, questions, lid, *, show_moon=True):
    d = ImageDraw.Draw(img)
    p = art.Paper(img, m.CM * art.SCALE)
    for row, y in zip(lid, m.LID_ROWS):
        for c in (0, 2, 4):
            pair = row[c : c + 2]
            child, moon = sorted(pair)
            q = questions[child - 1]
            middle = (m.COLS[c] + m.COLS[c + 1]) / 2
            m.rrect(d, middle, y, m.PITCH + m.CELL + 0.12, m.CELL + 0.12, 0.39, "#d2dbed", "#edf1f8", 0.035)
            for x, tile in zip(m.COLS[c : c + 2], pair):
                m.rrect(d, x, y, m.CELL, m.CELL, 0.34, "#d2dbed", "#ffffff", 0.035)
                a, b = x / art.SCALE, (m.PH - y) / art.SCALE
                p.number(a - 69, b - 69, child, 20)
                art.draw_choice(p, a, b, scene, q.answer if tile == child else q.foil)
                if not show_moon:
                    continue
                p.oval(a + 49, b + 71, 10, 10, "#66739a")
                p.oval(a + 54, b + 67, 9, 9, "#ffffff")
                p.label(a + 73, b + 71, moon, 21, "#546082")


def paste_panel(page, panel, x, y):
    mask = Image.new("L", panel.size)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, panel.width - 1, panel.height - 1), m.px(0.42), fill=255)
    page.paste(panel, (m.px(x), m.px(y)), mask)


def shared_line(img, s, x, top):
    d = ImageDraw.Draw(img)
    p = art.Paper(img, m.CM)
    f = m.font(0.44, False)
    start = x
    for i, piece in enumerate(re.split(r"\{([1-6])\}", s)):
        if i % 2:
            p.number(x + 0.24, top + 0.18, int(piece), 0.224)
            x += 0.48
        else:
            d.text(p.pt(x, top + 0.33), piece, fill=INK, font=f, anchor="ls")
            x += d.textlength(piece, f) / m.CM
    if x - start > 19.15:
        raise ValueError(s)


def story_text(scene, lang, again):
    entry = BOOK[scene]
    if again:
        entry = entry.get("encore", entry)
    return entry[lang]


def render(scene, lang, again=False):
    title, lead, task, ending = story_text(scene, lang, again)
    artwork = picture(scene, again)
    qs = turns(scene, lang, again)
    lid = layout(scene, again)
    page = Image.new("RGB", (m.W, m.H), "white")
    d = ImageDraw.Draw(page)
    panel = art.draw_clues(artwork, qs)
    paste_panel(page, panel, START, 0.55)
    n = list(BOOK).index(scene) + 1
    sid = f"{n:02}" + ("b" if again else "")
    left = m.COLS[0] - m.CELL / 2
    write_line(d, left, 10.12, f"{sid}   {title}", 0.55, INK, 12.5)
    write_line(d, left + 19.15, 10.24, ending, 0.36, art.TEAL, 6.5, align="r")
    if artwork == "tea":
        shared_line(page, lead, left, 10.76)
        shared_line(page, task, left, 11.38)
    else:
        write_line(d, left, 10.82, lead, 0.40, INK, 19.15, False)
        write_line(d, left, 11.39, task, 0.43, INK, 19.15)
    m.draw_pattern(d, pattern_of(lid), left + 19.95, 10.69, 0.65, 0.05)
    choice_pairs(page, artwork, qs, lid)
    hint = (
        "Du wählst. Der Mond deckt das andere Bild mit seinem Plättchen ab."
        if lang == "de"
        else "You choose. The moon covers the other picture with its tile."
    )
    if artwork != "whale":
        hint = BOOK[scene].get("hint", {}).get(lang, hint)
    write_line(d, left, 20.01, hint, 0.32, "#505c79", 18, False)
    hinge = "Scharnier an diese Kante" if lang == "de" else "Hinge along this edge"
    write_line(d, left + 24, 20.01, hinge, 0.32, "#505c79", 6, False, "r")
    return page, (sid, title, lid, pattern_of(lid))


# Portraits on the chooser are cut from the same paintings as the clues.
PORTRAITS = {
    "pyjamas": (895, 315, 295),
    "berries": (745, 193, 265),
    "storm": (845, 308, 308),
    "pond": (675, 336, 425),
    "bunks": (263, 284, 217),
    "tower": (634, 310, 315),
    "peter": (171, 296, 327),
    "queen": (419, 193, 301),
    "escape": (191, 197, 308),
    "tea": (219, 251, 367),
    "sleepover": (1024, 296, 303),
    "sky": (1089, 221, 370),
    "palace": (763, 292, 208),
    "doors": (358, 214, 159),
    "wings": (793, 171, 286),
    "belfry": (794, 171, 260),
}


def chooser(lang):
    de = lang == "de"
    page = Image.new("RGB", (m.W, m.H), "white")
    d = ImageDraw.Draw(page)
    with Image.open(art.ART / "nia.jpg") as src:
        head = src.resize((m.px(28), m.px(10.3)), Image.LANCZOS)
    paste_panel(page, head, 0.85, 0.72)
    title = ("Nia und das", "verlorene Schlaflied") if de else ("Nia and the moon’s", "lost lullaby")
    for j, line in enumerate(title):
        write_line(d, 2.1, 1.94 + j * 1.22, line, 1.13, art.CREAM if not j else GOLD, 13)
    opening = (
        [
            "„Ich habe mein Schlaflied vergessen“, seufzt der Mond.",
            "„War es ein Schnarchen?“, fragt der kleine Fuchs.",
            "„Oder der Wind in einem Segel aus Papier?“",
            "Nia öffnet ihr Glas. „Wir fangen dir einen Klang.“",
        ]
        if de
        else [
            "“I’ve forgotten my lullaby,” sighs the moon.",
            "“Was it a snore?” asks the little fox.",
            "“Or the wind in a paper sail?”",
            "Nia opens her jar. “Let’s catch you a sound.”",
        ]
    )
    for j, line in enumerate(opening):
        write_line(d, 2.1, 5.13 + j * 0.78, line, 0.48, art.CREAM, 13, False)
    invitation = "Was soll der Mond heute hören?" if de else "What shall we play for the moon tonight?"
    write_line(d, m.PW / 2, 11.46, invitation, 0.55, INK, 24, align="m")
    p = art.Paper(page, m.CM)
    radius = 1.47
    size = m.px(2 * radius)
    mask = Image.new("L", (size, size))
    ImageDraw.Draw(mask).ellipse((0, 0, size - 1, size - 1), fill=255)
    for i, (scene, (a, b, side)) in enumerate(PORTRAITS.items()):
        x, y = m.PW / 2 + (i % 8 - 3.5) * 3.47, 14.12 + (i // 8) * 3.96
        with Image.open(art.ART / (scene + ".jpg")) as src:
            bounds = [
                round(k * src.width / 1350) for k in (a - side / 2, b - side / 2, a + side / 2, b + side / 2)
            ]
            cut = src.resize((size, size), Image.LANCZOS, box=tuple(bounds))
        p.oval(x, y, radius + 0.06, radius + 0.06, art.CREAM, "#e5b469", 0.035)
        page.paste(cut, p.pt(x - radius, y - radius), mask)
        p.number(x - 1.08, y + 1.02, i + 1, 0.45)
    return page


def guide(lang):
    de = lang == "de"
    page = Image.new("RGB", (m.W, m.H), "white")
    d = ImageDraw.Draw(page)
    write_line(d, 1.3, 0.92, "Du spielst den Mond" if de else "You play the moon", 0.94, INK, 20)
    write_line(
        d, 28.4, 1.23, "A4 quer   /   100 %" if de else "A4 landscape   /   100%", 0.42, art.TEAL, 8, align="r"
    )
    d.line([(m.px(1.3), m.px(2.42)), (m.px(28.4), m.px(2.42))], "#b4c7d7", m.px(0.036))
    left = (
        [
            (
                "Aufbauen",
                [
                    "Das Kind zeigt auf ein Bild. Druckt nur dieses Blatt.",
                    "Durchsichtiger Deckel auf die Antworten, Scharnier",
                    "an die untere Blattkante. Das Kind bekommt 1 bis 6,",
                    "du bekommst 7 bis 12. Lies die kleine Geschichte vor.",
                ],
            ),
            (
                "Beispiel: der Drache auf Blatt 01",
                [
                    "Zeig auf Loch 1 und die beiden Flicken mit der 1.",
                    "Das Kind legt die 1 auf den Kreis. Beim kleinen Mond",
                    "steht die 12. Leg die 12 auf das andere Bild.",
                ],
            ),
            (
                "Dein Zug folgt immer dem Kind",
                [
                    "Auch wenn die 1 auf der Sichel liegt, deckst du",
                    "mit der 12 das andere Bild ab. Die kleine Zahl beim",
                    "Mond sagt dir bei jedem Paar, welches Plättchen",
                    "du nimmst. Ihr könnt nach jedem Paar aufhören.",
                ],
            ),
        ]
        if de
        else [
            (
                "Set up",
                [
                    "Let the child point to a story. Print just that sheet.",
                    "Lay the clear lid on the answers, hinge along the",
                    "bottom edge. The child gets tiles 1 to 6. You get",
                    "7 to 12. Read the story aloud.",
                ],
            ),
            (
                "Try the dragon on sheet 01",
                [
                    "Point to hole 1 and both patches marked 1.",
                    "The child puts tile 1 on the circle. The little moon",
                    "says 12. Put tile 12 on the picture left over.",
                ],
            ),
            (
                "Always follow the child’s move",
                [
                    "Even if tile 1 lands on the crescent, put tile 12 on",
                    "the other picture. Read the little moon number",
                    "on the uncovered picture each time. It’s fine",
                    "to stop after any pair.",
                ],
            ),
        ]
    )
    right = (
        [
            (
                "Wenn alle zwölf Plättchen liegen",
                [
                    "Zuklappen, umdrehen, öffnen. Vergleicht die Farben",
                    "und die hellen Ecken mit dem Muster auf dem Blatt.",
                    "Passt etwas nicht? Zurückdrehen und nachschauen.",
                    "Auch der Mond kann sich vergreifen.",
                ],
            ),
            (
                "Wenn die Suche schwerfällt",
                [
                    "Zeig erst auf die Stelle im Bild, dann auf das Paar.",
                    "Lass das Kind zeigen oder sagen, was es sucht.",
                    "Ist die Idee neu, spielt sie vorher mit Dingen nach.",
                    "Ein Blatt am Tag reicht. Lieblinge dürfen wiederkommen.",
                ],
            ),
            (
                "Diese Namen benutzen wir",
                [
                    "06   Fuchs, Maus, Bär, Löwe, Hase, Ente.",
                    "10   Fuchs, Hut, Maus, Tasse, Tisch, Kuchen.",
                    "10b  Mütze, Katze, Fisch, Hund, Maus, Boot.",
                    "10 und 14: für Kinder, die kurze Wörter lesen.",
                ],
            ),
            (
                "Das Ende gehört euch",
                [
                    "Spielt die grüne Zeile vor. Fangt den Klang mit",
                    "beiden Händen und schenkt ihn dem Mond.",
                    "Der flüstert „Genau so ging mein Lied“ und schnarcht.",
                ],
            ),
        ]
        if de
        else [
            (
                "When all twelve tiles are in",
                [
                    "Close, turn over and open. Check the colours and",
                    "the pale corners against the pattern on the page.",
                    "A mismatch? Turn back and look at the pair",
                    "together. The moon can make mistakes too.",
                ],
            ),
            (
                "If finding the pair gets hard",
                [
                    "Point to one clue, then its two choices. Let the child",
                    "say or show what to look for. If the idea is new,",
                    "try it with real objects first. One page is plenty",
                    "for a day. Favourites can come back.",
                ],
            ),
            (
                "Names to use",
                [
                    "06   Fox, mouse, bear, lion, rabbit, duck.",
                    "10   Fox, hat, mouse, cup, table, cake.",
                    "10b  Hat, cat, fish, dog, mouse, boat.",
                    "Save 10 and 14 for early readers.",
                ],
            ),
            (
                "The ending is yours",
                [
                    "Act out the green line. Cup the sound in your",
                    "hands and give it to the moon. The moon whispers",
                    "“That’s just how my song went” and snores.",
                ],
            ),
        ]
    )
    for x, blocks, tops in [(1.3, left, (3, 7, 14.98)), (15.5, right, (3, 7, 11, 14.98))]:
        for (heading, lines), top in zip(blocks, tops):
            write_line(d, x, top, heading, 0.535, art.TEAL, 12.85)
            for i, line in enumerate(lines):
                write_line(d, x, top + 0.85 + 0.62 * i, line, 0.444, INK, 12.85, False)
    example, _ = render("pyjamas", lang)
    for x, crop in [(1.35, (3.3, 3.64, 7.01, 7.31)), (6.2, (2.76, 12, 10.55, 15.7))]:
        page.paste(example.crop(tuple(m.px(i) for i in crop)), (m.px(x), m.px(10.32)))
    m.dotted_arrow(d, 5.13, 5.97, m.PH - 12.14, INK)
    music = (
        "07   Spieluhr: drei Töne zum Einzählen. Jede Figur spielt drei Schläge vor. Spielt sie im leisen Takt nach."
        if de
        else "07   Music box: three chimes count you in. Echo each character’s three beats in the quiet bar."
    )
    write_line(d, 1.3, 18.60, music, 0.38, art.TEAL, 27.1)
    bar = m.px(19.72)
    d.line([(m.px(1.3), bar), (m.px(11.3), bar)], INK, 4)
    for x in (1.3, 11.3):
        d.line([(m.px(x), bar - 14), (m.px(x), bar + 14)], INK, 4)
    caption = "10 cm bei tatsächlicher Größe" if de else "10 cm at actual size"
    write_line(d, 11.78, 19.56, caption, 0.37, INK, 10, False)
    return page


def tea_pages(lang):
    _, first, second, _ = BOOK["tea"][lang]
    words = {str(i): q.answer for i, q in enumerate(turns("tea", lang), 1)}
    lines = [re.sub(r"\{([1-6])\}", lambda m: words[m[1]], line) for line in (first, second)]
    ending = (
        ["Platsch! Die Kirsche fehlt.", "„Wie gefällt euch mein neuer Hut?“, fragt die Maus."]
        if lang == "de"
        else ["Splash! Where did the cherry go?", "“How do you like my new hat?” asks the mouse."]
    )
    pages = []
    for name, pair in (("feather", lines), ("cherry", ending)):
        page = Image.new("RGB", (m.W, m.H), "white")
        with Image.open(art.ART / (name + ".jpg")) as im:
            scene = im.resize((m.px(25.3), m.px(17)), Image.LANCZOS)
        paste_panel(page, scene, 2.2, 0.6)
        for i, row in enumerate(pair):
            write_line(ImageDraw.Draw(page), m.PW / 2, 18.05 + 1.12 * i, row, 0.72, INK, 26, False, "m")
        pages.append(page)
    return pages


def tree_pages(lang, again):
    qs = turns("doors", lang, again)
    pages = []
    for reveal in (False, True):
        page = Image.new("RGB", (m.W, m.H), "white")
        scene = art.tree_panel(qs, reveal)
        scene = scene.resize((m.px(28.3), m.px(19)), Image.LANCZOS)
        paste_panel(page, scene, 0.7, 0.58)
        label = "14b" if again else "14"
        line = (
            (
                "Die Türen gehen auf. Psst! Jetzt träumen alle."
                if reveal
                else "Über jeder Tür steht ein Wunsch. Lies ihn Nia vor."
            )
            if lang == "de"
            else (
                "The doors swing open. Hush! Everyone’s dreaming."
                if reveal
                else "Each door has a wish above it. Read it to Nia."
            )
        )
        write_line(ImageDraw.Draw(page), m.PW / 2, 19.88, label + "    " + line, 0.44, INK, 27, align="m")
        pages.append(page)
    return pages


def page_numbers(value):
    try:
        numbers = [int(n) for n in value.split(",")]
        if not all(1 <= n <= len(BOOK) for n in numbers) or len(set(numbers)) != len(numbers):
            raise ValueError
    except ValueError:
        raise argparse.ArgumentTypeError(f"expected distinct page numbers from 1 to {len(BOOK)}") from None
    return numbers


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("-o", "--out", type=Path)
    parser.add_argument("--check", action="store_true")
    parser.add_argument("--guide", action="store_true", help="picture chooser and grown-up instructions")
    parser.add_argument("--stories", action="store_true", help="full-page read-alouds for 10, 14 and 14b")
    parser.add_argument("--language", choices=["en", "de"], default="en")
    parser.add_argument("--only", type=page_numbers, help="comma-separated page numbers, in play order")
    parser.add_argument("--again", action="store_true", help="second printing with new choices")
    parser.add_argument("--previews", type=Path)
    parser.add_argument("--key", action="store_true")
    parser.add_argument("--fit", action="store_true")
    args = parser.parse_args()
    check()
    if args.check and not args.out:
        return
    if not args.out:
        parser.error("specify -o FILE.pdf or --check")
    if args.stories:
        if args.guide or args.only or args.key or args.fit or args.again:
            parser.error("--stories makes only the read-aloud companion")
        pages = tea_pages(args.language) + tree_pages(args.language, False) + tree_pages(args.language, True)
    elif args.guide:
        if args.only or args.again or args.key or args.fit:
            parser.error("--guide makes just the chooser and instructions")
        pages = [chooser(args.language), guide(args.language)]
    else:
        pages = play_pages(args)
    pages[0].save(args.out, "PDF", resolution=m.DPI, quality=92, save_all=True, append_images=pages[1:])
    if args.previews:
        args.previews.mkdir(parents=True, exist_ok=True)
        for i, page in enumerate(pages, 1):
            page.resize((m.W // 3, m.H // 3), Image.LANCZOS).save(args.previews / f"page{i:02}.png")
    print(f"wrote {args.out}: {len(pages)} pages")


def play_pages(args):
    selected = list(BOOK)
    if args.only is not None:
        selected = [selected[n - 1] for n in args.only]
    labels = m.LABELS[args.language]
    pages, key = [], []
    if args.fit:
        pages.append(m.fit_test_page(labels))
    for scene in selected:
        page, entry = render(scene, args.language, args.again)
        pages.append(page)
        key.append(entry)
    if args.key:
        pages.extend(m.key_pages(key, labels))
    return pages


if __name__ == "__main__":
    main()
