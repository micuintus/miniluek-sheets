"""Six choices per story. The moon covers the unchosen neighbour, never a fixed side."""

from typing import NamedTuple

from luek_model import BACK, MIR_TB, TILE_OF, check_pattern, pattern_of

# Each pair of columns needs one child tile in each row. Tile 3 mirrors to 5,
# which puts them in the same column even when the answer sides change.
DEALS = {
    "pyjamas": (1, 12, 7, 2, 3, 9),
    "berries": (12, 1, 2, 7, 9, 3),
    "storm": (1, 12, 2, 7, 3, 11),
    "pond": (12, 1, 7, 2, 3, 9),
    "bunks": (1, 12, 2, 7, 9, 3),
    "tower": (12, 1, 7, 2, 11, 3),
    "peter": (1, 12, 7, 2, 11, 3),
    "queen": (12, 1, 2, 7, 3, 11),
    "escape": (12, 1, 7, 2, 9, 3),
    "tea": (1, 12, 2, 7, 3, 9),
    "sleepover": (12, 1, 2, 7, 11, 3),
    "sky": (1, 12, 7, 2, 3, 11),
    "palace": (1, 12, 2, 7, 11, 3),
    "doors": (1, 12, 7, 2, 9, 3),
    "wings": (12, 1, 7, 2, 3, 11),
    "belfry": (12, 1, 2, 7, 3, 9),
}


ENCORE_ART = {
    "pyjamas": "dragon",
    "berries": "fireflies",
    "storm": "sails",
    "bunks": "owls",
    "tower": "choir",
    "queen": "pearls",
    "escape": "toys",
    "tea": "whale",
    "sleepover": "cocoa",
    "belfry": "bells",
}


def picture(scene, again):
    return ENCORE_ART.get(scene, scene) if again else scene


def layout(scene, again=False):
    if again:
        order = list(DEALS)
        scene = order[(order.index(scene) + 4) % len(order)]
    return mirrored_lid(list(DEALS[scene]))


def mirrored_lid(upper):
    lower = [TILE_OF[col, MIR_TB[corner]] for col, corner in (BACK[t] for t in upper)]
    lid = [upper, lower]
    check_pattern(pattern_of(lid))
    for row in lid:
        for a, b in zip(row[::2], row[1::2]):
            if not min(a, b) <= 6 < max(a, b):
                raise ValueError(f"pair {a}, {b} needs one child and one moon tile")
    return lid


class Turn(NamedTuple):
    clue: object
    answer: object
    foil: object


DREAM_NAMES = {
    "moon": "Mond",
    "mouse": "Maus",
    "fish": "Fisch",
    "fox": "Fuchs",
    "boat": "Boot",
    "ball": "Ball",
    "ring": "Ring",
    "rose": "Rose",
    "hat": "Hut",
    "house": "Haus",
    "book": "Buch",
    "bear": "Bär",
}


def wishes(lang, again=False):
    pairs = [
        ("mouse", "moon"),
        ("fish", "fox"),
        ("boat", "ball"),
        ("ring", "rose"),
        ("hat", "house"),
        ("book", "bear"),
    ]
    if again:
        pairs = [(b, a) for a, b in pairs[3:] + pairs[:3]]
    return [Turn(DREAM_NAMES[a] if lang == "de" else a, a, b) for a, b in pairs]


def match(values, foils):
    return [Turn(v, v, f) for v, f in zip(values, foils)]


def turns(scene, lang, again=False):
    de = lang == "de"
    if scene == "pyjamas":
        shapes = ["circle", "triangle", "heart", "square", "star", "crescent"]
        return match(shapes, shapes[2:] + shapes[:2] if again else shapes[::-1])
    if scene == "berries":
        return (
            match([3, 1, 2, 3, 2, 1], [2, 3, 1, 1, 3, 2])
            if again
            else match([2, 3, 1, 2, 1, 3], [3, 1, 2, 1, 3, 2])
        )
    if scene == "storm":
        sails = "UTPENA" if again else "OMASFT"
        foils = sails[3:] + sails[:3]
        return [Turn(s, s.lower(), f.lower()) for s, f in zip(sails, foils)]
    if scene == "pond":
        # Tuples give counts on the red beetle and the yellow butterfly.
        groups = (
            [(2, 3), (5, 4), (4, 5), (3, 2), (6, 5), (5, 6)]
            if again
            else [(3, 1), (2, 5), (1, 2), (4, 2), (3, 6), (5, 2)]
        )
        return [
            Turn((b, f), "beetle" if b > f else "butterfly", "butterfly" if b > f else "beetle") for b, f in groups
        ]
    if scene == "bunks":
        return (
            match([2, 0, 1, 0, 2, 1], [0, 1, 2, 2, 1, 0])
            if again
            else match([0, 1, 2, 2, 1, 0], [1, 2, 0, 1, 0, 2])
        )
    if scene == "tower":
        names = "Fuchs Maus Bär Löwe Hase Ente" if de else "fox mouse bear lion rabbit duck"
        letters = "".join(w[0].upper() for w in names.split())
        shift = -1 if again else 1
        return [Turn(w, letters[i], letters[(i + shift) % 6]) for i, w in enumerate(names.split())]
    if scene == "peter":
        calls = ["oox", "xox", "oxx", "oxo", "xoo", "xxo"]
        pairs = [3, 2, 5, 4, 0, 1]
        if again:
            calls.reverse()
        return match(calls, [calls[j] for j in pairs])
    if scene == "queen":
        return (
            match([3, 5, 2, 1, 6, 4], [4, 6, 1, 2, 4, 3])
            if again
            else match([2, 4, 1, 6, 3, 5], [3, 5, 2, 5, 2, 4])
        )
    if scene == "escape":
        return (
            match([5, 1, 4, 6, 2, 3], [6, 3, 5, 5, 1, 2])
            if again
            else match([3, 6, 2, 5, 1, 4], [4, 5, 1, 6, 2, 3])
        )
    if scene == "tea":
        if again:
            words = "Mütze Katze Fisch Hund Maus Boot" if de else "hat cat fish dog mouse boat"
            foils = "Münze Karte Fuchs Hand Mais Beet" if de else "hut cap fist dot mouth boot"
        else:
            words = "Fuchs Hut Maus Tasse Tisch Kuchen" if de else "fox hat mouse cup table cake"
            foils = "Fisch Huf Made Tanne Tiger Koffer" if de else "fog ham mouth cub tiger cave"
        return match(words.split(), foils.split())
    if scene == "sleepover":
        groups = [4, 3, 5, 1, 2, 2] if again else [2, 5, 4, 1, 2, 3]
        foils = [4, 5, 5, 3, 2, 4] if again else [4, 5, 6, 1, 2, 5]
        return [Turn(n, n + 1, f) for n, f in zip(groups, foils)]
    if scene == "sky":
        runs = (
            ["xoxo", "momom", "oxox", "xmxmx", "omom", "oxoxo"]
            if again
            else ["oxox", "momo", "xoxo", "omom", "xmxm", "mxmx"]
        )
        choices = []
        for i, s in enumerate(runs):
            a, b = s[-2:]
            foil = (b + a, a + a, b + b)[i % 3]
            choices.append(Turn(s, a + b, foil))
        return choices
    if scene == "palace":
        return (
            match([3, 6, 7, 1, 2, 5], [6, 7, 1, 2, 5, 3])
            if again
            else match([0, 1, 4, 5, 8, 6], [1, 4, 5, 8, 6, 0])
        )
    if scene == "doors":
        return wishes(lang, again)
    if scene in ("wings", "belfry"):
        # Two parts and an alternative total.
        sums = {
            ("wings", False): [(1, 2, 4), (2, 2, 6), (3, 3, 5), (2, 3, 6), (4, 2, 4), (1, 3, 3)],
            ("belfry", False): [(1, 3, 6), (2, 3, 6), (4, 2, 4), (3, 3, 5), (1, 2, 4), (2, 2, 3)],
            ("wings", True): [(2, 2, 6), (3, 3, 4), (3, 2, 6), (2, 4, 5), (3, 1, 3), (2, 1, 4)],
            ("belfry", True): [(3, 2, 6), (3, 1, 3), (2, 2, 6), (3, 3, 5), (2, 4, 4), (2, 1, 4)],
        }
        return [Turn((a, b), a + b, foil) for a, b, foil in sums[scene, again]]
    raise ValueError(scene)
