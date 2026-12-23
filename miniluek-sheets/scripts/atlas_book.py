"""Nia’s Picture Atlas: 46 pages in four steps, twelve numbered clues on each."""

import json
import re
from collections import Counter
from pathlib import Path
from typing import NamedTuple

from luek_model import block_pattern, check_pattern, pattern_library, pattern_of, placement_of

PRESETS = Path(__file__).resolve().parents[1] / "presets"
PAGES = json.loads((PRESETS / "atlas/book.json").read_text(encoding="utf-8"))
# The page that opens each step.
STEPS = "treats starts tenframe voyage".split()
PATTERNS = pattern_library() + [
    block_pattern(list(zip(order, ("GT", "K", "K")))) for order in ("RGB", "BRG", "GBR", "RBG", "BGR")
]
# Neighbours compete once, including the last with the first.
ACTORS = {
    "balloons": "chick fox penguin panda bunny cat mouse frog bear pig owl dog",
    "carts": "goat chick panda horse cat elephant bear sheep owl lion frog zebra",
    "umbrellas": "seal fox unicorn penguin hedgehog bunny monkey mouse cow pig duck dog",
}
CHARMS = "heart star fish strawberry shell moon".split()
LIGHTS = dict(zip("HSMT", "heart star moon tulip".split()))
GAPS = "STST__ H_H_HM HSH__S _MT_TM T_TM_M HSHS__ T_T_TH S__TST M_M_MS HMH__M HMHM__ S_S_ST".split()
SHADOWS = (
    "hop-bunny hop-frog hop-squirrel hop-hedgehog hop-kangaroo hop-penguin "
    "giraffe hop-mouse rooster hop-seal hop-icebear hop-puffin"
).split()
# What each animal in the picture needs.
HELP = ("ladder plaster towel key torch pump glasses wateringcan soap needle spoon hairbrush").split()
# Animal, the stone it stands on, the number it has rolled.
# The lawn first, then the ice. Three animals share a path of ten stones.
HOPS = (
    "bunny12 frog41 mouse62 hedgehog22 squirrel52 kangaroo81 "
    "penguin11 seal33 icebear73 snowfox23 puffin43 snowhare62"
).split()
# Spots on the left half of a wing: outer or inner column, upper, middle or lower row.
MIRROR = "OU IU OU+IL IU+OL OM+IU OU+IM OM+IL IM+OL IU+IL OU+OL OU+IM+OL IU+OM+IL".split()
# Stickers whose file name differs from the lowercase word.
PICTURES = {
    "Affe": "monkey",
    "Auge": "eye",
    "Auto": "car",
    "Bär": "bear",
    "Banane": "banana",
    "Baum": "tree",
    "Biene": "bee",
    "Birne": "pear",
    "Drachen": "kite",
    "Esel": "donkey",
    "Eule": "owl",
    "Hose": "trousers",
    "Igel": "hedgehog",
    "Junge": "boy",
    "Nadel": "needle",
    "Seife": "soap",
    "Uhr": "wallclock",
    "Vogel": "bird",
    "clock": "wallclock",
    "hand": "hand-5",
    "Blume": "flower",
    "Boot": "boat",
    "Ente": "duck",
    "Erdbeere": "strawberry",
    "Fahne": "flag",
    "Feder": "feather",
    "Fisch": "fish",
    "Fliege": "fly",
    "Fuchs": "fox",
    "Geschenk": "gift",
    "Glocke": "bell",
    "Hahn": "rooster",
    "Hand": "hand-5",
    "Hase": "bunny",
    "Haus": "house",
    "Herz": "heart",
    "Honig": "honey",
    "Huhn": "hen",
    "Hund": "dog",
    "Hut": "hat",
    "Katze": "cat",
    "Kirsche": "cherry",
    "Kuh": "cow",
    "Löwe": "lion",
    "Lutscher": "lollipop",
    "Mais": "corn",
    "Maus": "mouse",
    "Melone": "melon",
    "Mond": "moon",
    "Mund": "mouth",
    "Muschel": "shell",
    "Nase": "nose",
    "Orange": "orange",
    "Pilz": "mushroom",
    "Schal": "scarf",
    "Seehund": "seal",
    "Sonne": "sun",
    "Tanne": "fir",
    "Tasse": "cup",
    "Tisch": "table",
    "Torte": "cake",
    "Wal": "whale",
    "Wolke": "cloud",
    "Wolle": "wool",
    "Wurm": "worm",
    "Zelt": "tent",
    "Ziege": "goat",
}
TOPPINGS = dict(zip("BHST", ("strawberry", "kiwi", "cookie", "star")))
KINDS = {
    "fruit": "apple pear banana strawberry".split(),
    "clothes": "shirt trousers sock hat".split(),
    "vehicles": "car bus bicycle train".split(),
}
# The intruder, its seat and its three hosts. The next intruder is always among the hosts, so a second
# picture from the line is still free below until tile eleven.
WASHING = (
    "car 0 pear banana apple|pear 2 sock hat trousers|sock 1 banana strawberry apple|"
    "banana 3 bus train bicycle|bus 2 hat shirt trousers|hat 0 strawberry apple pear|"
    "strawberry 3 train bicycle car|train 1 shirt trousers sock|shirt 0 bicycle bus car|"
    "bicycle 2 trousers hat shirt|trousers 3 apple banana strawberry|apple 1 car bus train"
).split("|")
STOWAWAYS = "M2 F4 C1 M3 C4 F1 F3 M1 C2 M4 F2 C3".split()
CREW = {"M": "mouse", "F": "frog", "C": "chick"}

# One search field: every clue and every answer occurs once, and twelve choices are no extra hurdle.
WHOLE = set(
    "treats guests balloons toyshop carts umbrellas washing cocoa partners lights fairies boats "
    "nightpost farmyard dominoes swap".split()
)

# One digit per tile. A stands for ten.
COUNTS = {
    "treats": "231132 133221",
    "guests": "352614 526143",
    "pillows": "315264 251436",
    "drums": "361425 316524",
    "pearls": "542163 361542",
    "acrobats": "465213 352641",
    "lilypads": "416325 251364",
    "farm": "534726 648537",
    "tenframe": "7A5869 9685A7",
    "cocoa": "461532 624153",
    "mice": "416253 314652",
    "ball": "204153 351402",
    "windows": "058164 274380",
}
# On the farm page every number belongs to one kind of animal or plant.
CROWDS = (
    "duckling frog butterfly cattail swan waterlily".split(),
    "chick cat apple hen pig sunflower".split(),
)

DUELS = {
    "balloons": "41 31 26 25 63 24 64 35 53 46 45 32",
    "carts": "14 52 24 62 31 15 32 34 56 43 65 45",
    "umbrellas": "25 41 63 35 24 62 12 43 65 23 54 34",
}
SUMS = "21 11 32 22 34 24 12 31 11 23 43 33"
FAIRIES = "H12 S22 S32 H23 G11 G13 G32 S11 H13 S12 G21 H11".split()


class Mark(NamedTuple):
    kind: str
    value: object


class Turn(NamedTuple):
    clue: Mark
    answer: Mark


def turn(kind, value, target, answer):
    return Turn(Mark(kind, value), Mark(target, answer))


def family(sid, index):
    return None if sid in WHOLE else index // 6


def numbered(text):
    """Page names in braces become page numbers."""
    return text.format(**{name: n for n, name in enumerate(PAGES, 1)})


def step_pages():
    """The page names of each step."""
    ids = list(PAGES)
    starts = [ids.index(first) for first in STEPS] + [len(ids)]
    return [ids[a:b] for a, b in zip(starts, starts[1:])]


def headline(sid, lang):
    """Title, story line and task."""
    return [numbered(line) for line in PAGES[sid][lang]]


def layout(sid):
    return placement_of(PATTERNS[PAGES[sid]["pattern"]])


def vocabulary(lang):
    path = "buchstaben" if lang == "de" else "letters"
    sheets = json.loads((PRESETS / f"letters/{path}.json").read_text(encoding="utf-8"))["sheets"]
    return {s["id"]: s["tasks"] for s in sheets}


def words(lang, group):
    names = [
        t["word"].capitalize() if lang == "de" else t["word"].lower() for t in vocabulary(lang)[group + "5"]
    ]
    # "Daisy" was often called flower or sunflower.
    return ["doughnut" if w == "daisy" else w for w in names]


def alphabet(lang):
    return [chr(65 + int(t.split(":")[1])) for t in vocabulary(lang)["A1"]]


def noun_picture(word):
    return PICTURES.get(word, word.lower())


def listening(sid, lang):
    """An adult reads the question. The answer is the animal itself."""
    entry = PAGES[sid]
    for i, (who, en, de) in enumerate(entry["questions"]):
        scene = entry["art"][i // 6]
        face = {"sleepy": f"portrait:{scene}:{who}", "riddles": f"{scene}-{who}"}.get(sid, who)
        yield turn("question", de if lang == "de" else en, "picture", face)


def cloze(line):
    """Split a story line at its gap: the text before, the missing word, the text after."""
    return re.fullmatch(r"([^{}]*)\{([^{}]+)\}([^{}]*)", line).groups()


def story(sid, lang):
    """An adult reads aloud and stops at each number. The child says the missing word."""
    for line in PAGES[sid]["gaps"][lang]:
        yield turn("gap", line, "noun" if sid == "feather" else "text", cloze(line)[1])


def reading(sid, lang):
    entry = PAGES[sid]
    if sid in ("rhymes", "starts"):
        for clue, answer in entry["pairs_" + lang]:
            yield turn("noun", clue, "noun", answer)
    elif sid == "storm":
        for c in entry["letters_" + lang]:
            yield turn("text", c, "text", c.lower())
    elif sid in ("toyshop", "partners"):
        for i, k in enumerate(entry["order"]):
            c = alphabet(lang)[k]
            clue = c.lower() if sid == "partners" and i > 5 else c
            yield turn("text", clue, "text", c.lower() if sid == "partners" and i < 6 else c)
    elif sid in ("kites", "picnic", "pear"):
        names = words(lang, "M" if sid == "pear" else "A")
        for i in entry["order_" + lang]:
            word = names[i]
            if sid == "kites":
                yield turn("text", word[0].upper(), "noun", word)
            else:
                yield turn("noun", word, "text", word[0].upper() if sid == "picnic" else word[0].lower())
    elif sid == "pyjamas":
        for letter, word in entry["pairs_" + lang]:
            yield turn("card", letter, "noun", word)
    elif sid == "igloo":
        for half in entry["vowels_" + lang]:
            for word in half:
                yield turn("noun", word, "card", word[0].upper())
    elif sid == "cablecar":
        for word, start in entry["starts_" + lang]:
            yield turn("text", start, "noun", word)
    elif sid in ("nightpost", "dominoes"):
        for word in entry["words_" + lang]:
            yield turn("text", word, "noun", word)
    elif sid == "farmyard":
        for i in entry["order_" + lang]:
            t = vocabulary(lang)["M7"][i]
            yield turn("picture", t["pic"], "text", t["word"])


def count(sid, i, n):
    half = i // 6
    if sid == "treats":
        food = TOPPINGS["BHBHSTSTBHST"[i]]
        return turn("topping", (food, n), "inverted", (food, n))
    if sid == "guests":
        guest, gift = (("bee", "tulip"), ("tropicalfish", "shell"))[half]
        return turn("guests", (guest, n), "collection", (gift, n))
    if sid == "pillows":
        mark = Mark("fingers", n) if not half else Mark("stars", n)
        return Turn(mark, Mark("die", n))
    if sid == "drums":
        return turn("die", n, "fingers", n)
    if sid == "pearls":
        return turn("pearls", n, "text", str(n))
    if sid == "acrobats":
        return turn("text", str(n), "collection", (("cookie", "balloon")[half], n))
    if sid == "lilypads":
        return turn("path", n, "text", str(n))
    if sid == "farm":
        return turn("crowd", (CROWDS[half][i % 6], n), "text", str(n))
    if sid == "tenframe":
        return turn("chest", n, "text", str(n))
    if sid == "cocoa":
        sweet = ("heart", "star")[half]
        return turn("sweets", (sweet, n), "extra", (sweet, n + 1))
    if sid == "mice":
        return turn("take", n + 1, "text", str(n))
    if sid == "ball":
        return turn("patch", n, "shape", n)
    return turn("tower", n, "window", n)


def restore(rail):
    unit = [next(c for c in rail[j::2] if c != "_") for j in (0, 1)]
    return tuple(LIGHTS[unit[i % 2]] for i, c in enumerate(rail) if c == "_")


def exercises(sid, lang):
    if "questions" in PAGES[sid]:
        yield from listening(sid, lang)
    elif "gaps" in PAGES[sid]:
        yield from story(sid, lang)
    elif sid in COUNTS:
        for i, c in enumerate(COUNTS[sid].replace(" ", "")):
            yield count(sid, i, int(c, 16))
    elif sid in DUELS:
        actors = ACTORS[sid].split()
        # Two interleaved runs keep both candidates open through tile ten.
        for i, pos in enumerate((0, 5, 1, 2, 6, 7, 3, 8, 9, 10, 4, 11)):
            hero, other = actors[pos], actors[(pos + 1) % len(actors)]
            a, b = map(int, DUELS[sid].split()[i])
            choose_left = (a < b) if sid == "carts" else (a > b)
            animals = (hero, other) if choose_left else (other, hero)
            yield turn("duel", (animals[0], a, animals[1], b), "picture", hero)
    elif sid == "tents":
        for who in SHADOWS:
            yield turn("shadow", who, "picture", who)
    elif sid == "helpers":
        for i, thing in enumerate(HELP):
            yield turn("trouble", i, "picture", thing)
    elif sid == "hop":
        for token in HOPS:
            who, start, roll = token[:-2], int(token[-2]), int(token[-1])
            yield turn("hop", (who, start, roll), "text", str(start + roll))
    elif sid == "wings":
        for i, spots in enumerate(MIRROR):
            yield turn("mirror", spots, "wing", (("butterfly", "moth")[i // 6], spots))
    elif sid == "fairies":
        for token, u, v in FAIRIES:
            name = {"H": "heart", "S": "star", "G": "gem"}[token]
            a, b = int(u), int(v)
            yield turn("fairy", (name, a, b), "jewels", (name, a + b))
    elif sid == "boats":
        for who, hidden in STOWAWAYS:
            yield turn("crew", (CREW[who], 5 - int(hidden)), "jewels", (CREW[who], int(hidden)))
    elif sid == "bells":
        for pair in SUMS.split():
            a, b = map(int, pair)
            yield turn("sum", (a, b), "text", str(a + b))
    elif sid == "washing":
        for row in WASHING:
            intruder, seat, *hosts = row.split()
            hosts.insert(int(seat), intruder)
            yield turn("line", tuple(hosts), "picture", intruder)
    elif sid == "necklaces":
        for half, order in enumerate(((2, 3, 4, 5, 0, 1), (5, 3, 1, 4, 0, 2))):
            for j, a in enumerate(order):
                pair = (CHARMS[a], CHARMS[order[(j + 1) % 6]])
                short = j in ((0, 3, 5) if half == 0 else (1, 2, 4))
                chain = pair * 2 if short else (pair * 3)[1:]
                yield turn("extend", chain, "picture", CHARMS[a])
    elif sid == "lights":
        for rail in GAPS:
            yield turn("repair", tuple(None if c == "_" else LIGHTS[c] for c in rail), "pair", restore(rail))
    else:
        yield from reading(sid, lang)


def turns(sid, lang):
    return list(exercises(sid, lang))


# The vowel and everything after it, as spoken. One code per rhyme.
RIMES = {
    "en": "cat hat|star car|goat boat|moon spoon|bear pear|fox box|snake cake|clock sock|mouse house|"
    "duck truck|whale snail|bee tree",
    "de": "Hase Nase|Tisch Fisch|Hund Mund|Schuh Kuh|Maus Haus|Fliege Ziege|Zahn Hahn|Zitrone Melone|"
    "Socke Glocke|Affe Giraffe|Schal Wal|Fahne Banane",
}


# Words with the same first sound. Its letter may differ, as in Vogel and Fuchs.
ONSETS = {
    "en": "wolf worm whale wateringcan|cat cake car|tree train|bird bee boat ball|grandpa goat|Nia nose|fish fox|"
    "dog duck|mouse moon",
    "de": "Wolf Wurm Wal Wolke|Katze Kuh Kiwi|Baum Biene Boot Bus|Vogel Fuchs Fisch Feder|Opa Orange|Nia Nase|Hund Haus|"
    "Maus Mond",
}


def check_reading(sid, lang, qs):
    entry = PAGES[sid]
    if sid == "rhymes":
        rime = {w: i for i, pair in enumerate(RIMES[lang].split("|")) for w in pair.split()}
        for q in qs:
            mates = [p for p in qs if rime[p.answer.value] == rime[q.clue.value]]
            assert mates == [q], (lang, q)
    if sid == "starts":
        sound = {w: i for i, group in enumerate(ONSETS[lang].split("|")) for w in group.split()}
        for half in (qs[:6], qs[6:]):
            for q in half:
                assert [p for p in half if sound[p.answer.value] == sound[q.clue.value]] == [q], (lang, q)
    if sid in ("kites", "pyjamas", "cablecar", "nightpost"):
        for i, q in enumerate(qs):
            matches = [
                p
                for j, p in enumerate(qs)
                if family(sid, j) == family(sid, i)
                and p.answer.value.upper().startswith(q.clue.value.upper())
            ]
            assert matches == [q], (sid, lang, q)
    if sid == "partners":
        assert all(q.clue.value.swapcase() == q.answer.value for q in qs)
    if sid == "cablecar":
        initials = Counter(w[0] for w, _ in entry["starts_" + lang])
        assert min(initials.values()) >= 3, initials
    if sid in ("nightpost", "dominoes"):
        names = entry["words_" + lang]
        # The first letter never settles it. In the last set the length does not either.
        starts = Counter(w[0] for w in names)
        assert min(starts.values()) >= 2, starts
        for start in starts if sid == "dominoes" else ():
            lengths = [len(w) for w in names if w.startswith(start)]
            assert max(lengths) - min(lengths) <= 1, start


def check_story(sid, lang, qs):
    if "gaps" not in PAGES[sid]:
        return
    heard = " ".join(headline(sid, lang))
    for q in qs:
        before, word, after = cloze(q.clue.value)
        heard += " " + before
        # Nobody may hear or read the missing word before its gap.
        assert not re.search(rf"\b{word}\b", heard + after, re.I), (sid, lang, word)
        heard += word + after
    initials = [q.answer.value[0].lower() for q in qs]
    if sid == "voyage":
        assert len(set(initials[:6])) == len(set(initials[6:])) == 6, initials
    if sid == "swap":
        assert min(Counter(initials).values()) > 1, initials


def check_number(sid, qs):
    if sid in COUNTS and sid not in ("ball", "windows"):
        # No half counts up or down in even steps.
        for half in COUNTS[sid].split():
            v = [int(c, 16) for c in half]
            assert all(b - a != c - b or a == b for a, b, c in zip(v, v[1:], v[2:])), (sid, half)
    if sid == "treats":
        for food in TOPPINGS.values():
            tiles = [i for i, q in enumerate(qs) if q.clue.value[0] == food]
            assert sorted(qs[i].clue.value[1] for i in tiles) == [1, 2, 3] and tiles[-1] >= 8
    if sid == "mice":
        assert sorted(q.clue.value for q in qs) == sorted(list(range(2, 8)) * 2)
    if sid == "hop":
        for half in (qs[:6], qs[6:]):
            landings = [int(q.answer.value) for q in half]
            assert len(set(landings)) == 6 and max(landings) <= 10
            assert all(1 <= q.clue.value[2] <= 3 for q in half)
            # Naming the start or counting it as the first hop leads to a number that is also below.
            wrong = {str(q.clue.value[1]) for q in half} | {str(int(q.answer.value) - 1) for q in half}
            assert len(wrong & {q.answer.value for q in half}) >= 4, wrong
        assert len({q.clue.value[0] for q in qs}) == 12
    if sid == "fairies":
        assert {q.answer.value for q in qs} == {(k, n) for k in ("star", "gem", "heart") for n in range(2, 6)}
    if sid == "boats":
        assert {q.answer.value for q in qs} == {(k, n) for k in CREW.values() for n in range(1, 5)}
        # The visible number is always on offer as well, so counting alone does not settle it.
        assert all(q.clue.value in {p.answer.value for p in qs} for q in qs)
    if sid not in DUELS:
        return
    counts = [q.clue.value for q in qs]
    assert Counter(who for l, _, r, _ in counts for who in (l, r)) == Counter(ACTORS[sid].split() * 2)
    used = set()
    for q in qs[:10]:
        assert not used.intersection(q.clue.value), sid
        used.add(q.answer.value)
    left = [q.clue.value[0] == q.answer.value for q in qs]
    assert sum(left[:6]) == sum(left[6:]) == 3, left
    for half in (left[:6], left[6:]):
        assert half not in ([True, False] * 3, [False, True] * 3), sid
    for i, ((_, a, _, b), first) in enumerate(zip(counts, left)):
        assert (a > b) == (first != (sid == "carts"))
        ratio = max(a, b) / min(a, b)
        assert 1 <= min(a, b) < max(a, b) <= 6
        if sid == "umbrellas":
            assert 2 <= abs(a - b) <= 4 if i < 6 else abs(a - b) == 1
        elif i < 6:
            assert ratio >= 2
        else:
            assert ratio < 1.7


def check_logic(sid, qs):
    if sid == "washing":
        kind = {thing: k for k, things in KINDS.items() for thing in things}
        assert sorted(q.answer.value for q in qs) == sorted(kind)
        for i, q in enumerate(qs):
            groups = Counter(kind[t] for t in q.clue.value)
            assert sorted(groups.values()) == [1, 3] and groups[kind[q.answer.value]] == 1
            free = {p.answer.value for p in qs[i + 1 :]}
            assert i == 11 or free.intersection(q.clue.value), q
    if sid == "necklaces":
        for half in (qs[:6], qs[6:]):
            assert all(
                q.answer.value not in t.clue.value for i, q in enumerate(half) for t in half[i + 1 : 5]
            )
        assert len({frozenset(q.clue.value) for q in qs}) == 12
        assert sum(q.clue.value[0] == q.answer.value for q in qs) == 6
        assert all(q.clue.value[-2] == q.answer.value for q in qs)
    if sid == "lights":
        assert sum(q.answer.value[0] == q.answer.value[1] for q in qs) == 4
        assert sum("__" in rail for rail in GAPS) == 6
        for q in qs:
            fill = iter(q.answer.value)
            seq = [c or next(fill) for c in q.clue.value]
            assert seq[:2] * 3 == seq and seq[0] != seq[1]
    if sid == "wings":
        for half in (MIRROR[:6], MIRROR[6:]):
            shapes = [frozenset(spots.split("+")) for spots in half]
            swapped = [frozenset({"O": "I", "I": "O"}[s[0]] + s[1] for s in spots) for spots in shapes]
            # Whoever slides the wing across instead of mirroring it finds that wing below, too.
            assert len(set(shapes)) == 6 and sum(s in shapes for s in swapped) == 6, half


def check_path():
    """Sounds before letters, and no letter or numeral that no earlier page has shown."""
    ids = list(PAGES)
    assert ids.index("rhymes") < ids.index("starts") < ids.index("toyshop")
    for lang in ("en", "de"):
        letters, numerals, sounds = set(), set(), set()
        for sid in PAGES:
            sides = [mark for q in turns(sid, lang) for mark in q]
            marks = [mark.value for mark in sides if mark.kind == "text"]
            printed = set("".join(v for v in marks if len(v) > 1 and not v.isdigit()))
            assert printed <= letters, (sid, lang, printed - letters)
            if sid == "voyage":
                # Here the first sound has to lead to the word.
                assert {v[0].upper() for v in marks} <= sounds, {v[0].upper() for v in marks} - sounds
            if sid in ("picnic", "kites", "igloo", "pyjamas", "pear"):
                sounds |= {m.value.upper() for m in sides if m.kind == "card" or m.kind == "text"}
            letters |= {v for v in marks if len(v) == 1 and not v.isdigit()}
            letters |= {v for mark in sides if mark.kind == "card" for v in (mark.value, mark.value.lower())}
            counts = {int(v) for v in marks if v.isdigit()}
            assert sid in ("pearls", "tenframe") or counts <= numerals, (sid, counts - numerals)
            numerals |= counts
        alphabet = "abcdefghijklmnopqrstuvwxyz"
        assert letters >= set(alphabet + alphabet.upper()) and numerals == set(range(1, 11))


def check():
    looks = [pattern_of(layout(s)) for s in PAGES]
    assert len(PAGES) == len({str(look) for look in looks}) == 46
    # Neighbouring pages differ in their colours, not only in the pale corners.
    colours = [[tile[0] for row in look for tile in row] for look in looks]
    assert all(one != two for one, two in zip(colours, colours[1:]))
    check_path()
    contests = [frozenset(q.clue.value[::2]) for sid in DUELS for q in turns(sid, "en")]
    assert len(set(contests)) == 36 and all(len(pair) == 2 for pair in contests)
    for lang in ("en", "de"):
        uses = Counter(name for p in PAGES.values() for name in p.get("art_" + lang, p["art"]))
        assert max(uses.values()) == 1, uses.most_common(1)
    tasks = Counter()
    for sid, row in PAGES.items():
        lid = layout(sid)
        check_pattern(pattern_of(lid))
        assert sorted(lid[0] + lid[1]) == list(range(1, 13))
        tasks[tuple(row["en"][1:])] += 1
        for lang in ("en", "de"):
            qs = turns(sid, lang)
            assert len(qs) == 12 and len(row[lang]) == 3, sid
            for side in (0, 1):
                assert len({(family(sid, i), q[side]) for i, q in enumerate(qs)}) == 12, (sid, side, lang)
            check_reading(sid, lang, qs)
            check_story(sid, lang, qs)
            check_number(sid, qs)
            check_logic(sid, qs)
    assert max(tasks.values()) == 1
    print(f"{len(PAGES)} pages per language, 12 distinct clues and 12 distinct answers per page")
