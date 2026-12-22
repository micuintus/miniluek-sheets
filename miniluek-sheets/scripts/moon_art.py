"""Hand-placed clues on the twelve Nia illustrations. Design coordinates: 1350 by 573."""

from functools import lru_cache
from math import cos, pi, sin

from PIL import Image, ImageDraw, ImageFilter

import miniluek as m
from moon_book import DREAM_NAMES

INK = "#202749"
GOLD = "#ffca48"
CORAL = "#e9444a"
TEAL = "#08776e"
CREAM = "#fff6dc"
WHITE = "#ffffff"
ART = m.ASSETS / "moon"
SCALE = 25 / 1350  # cm per design unit
WIDTH = m.px(25)
HEIGHT = m.px(9.4)


class Paper:
    def __init__(self, img, scale):
        self.img = img
        self.d = ImageDraw.Draw(img)
        self.scale = scale

    def pt(self, x, y):
        return round(x * self.scale), round(y * self.scale)

    def oval(self, x, y, rx, ry, fill, edge=None, w=2):
        self.d.ellipse([self.pt(x - rx, y - ry), self.pt(x + rx, y + ry)], fill, edge, round(w * self.scale))

    def line(self, pts, colour, w):
        self.d.line([self.pt(x, y) for x, y in pts], fill=colour, width=round(w * self.scale), joint="curve")

    def poly(self, pts, fill, edge=None, w=2):
        self.d.polygon([self.pt(x, y) for x, y in pts], fill)
        if edge:
            self.line(pts + pts[:1], edge, w)

    def label(self, x, y, word, size, colour, limit=None, stroke=0, level=False):
        d = self.d
        word = str(word)
        f = m.font(round(size * self.scale / m.CM, 3))
        if limit and d.textlength(word, f) > limit * self.scale:
            size *= limit * self.scale / d.textlength(word, f)
            f = m.font(round(size * self.scale / m.CM, 3))
        l, top, r, b = d.textbbox((0, 0), word, font=f)
        if level:
            # Centre a capital, so that all words of one page stand on the same line.
            _, top, _, b = d.textbbox((0, 0), "H", font=f)
        xx, yy = self.pt(x, y)
        d.text(
            (xx - (l + r) / 2, yy - (top + b) / 2),
            word,
            font=f,
            fill=colour,
            stroke_width=round(stroke * self.scale),
            stroke_fill=CREAM,
        )

    def number(self, x, y, n, r=25):
        self.oval(x, y, 1.08 * r, 1.08 * r, WHITE)
        self.oval(x, y, r, r, INK, GOLD, 0.10 * r)
        self.label(x, y - 0.02 * r, n, r * (1.31 if n < 10 else 1.04), WHITE)


def shape_points(name):
    angles = [i * pi / 40 for i in range(80)]
    if name == "circle":
        return [(cos(a), sin(a)) for a in angles]
    if name == "square":
        return [(-0.88, -0.88), (0.88, -0.88), (0.88, 0.88), (-0.88, 0.88)]
    if name == "triangle":
        return [(0, -1), (1, 0.82), (-1, 0.82)]
    if name == "heart":
        return [
            (sin(a) ** 3, (13 * cos(a) - 5 * cos(2 * a) - 2 * cos(3 * a) - cos(4 * a) + 2) / -16) for a in angles
        ]
    if name == "star":
        return [
            (r * sin(i * pi / 5), -r * cos(i * pi / 5)) for i in range(10) for r in [1.12 if i % 2 == 0 else 0.54]
        ]
    if name == "crescent":
        outer = [(cos(a), sin(a)) for a in angles[14:67]]
        inner = [(0.46 - 0.70 * sin(a), -0.89 * cos(a)) for a in angles[:41]]
        return outer + inner
    raise ValueError(name)


def patch(p, x, y, name, r, cloth=False):
    edges = shape_points(name)

    def points(k):
        return [(x + dx * r * k, y + dy * r * k) for dx, dy in edges]

    p.poly(points(1), CORAL if cloth else CREAM, INK, 3)
    if name == "crescent":
        return
    path = points(0.84 if cloth else 1.14)
    for (a, b), (u, v) in zip(path, path[1:] + path[:1]):
        d = ((a - u) ** 2 + (b - v) ** 2) ** 0.5
        n = max(1, round(d / 10))
        for i in range(n):
            p.line(
                [(a + (u - a) * t / n, b + (v - b) * t / n) for t in (i, i + 0.55)], WHITE if cloth else TEAL, 1.7
            )


def dragon(p, clues):
    spots = [
        (191, 287, 114, 252),
        (332, 180, 270, 147),
        (362, 333, 283, 296),
        (499, 146, 417, 114),
        (569, 313, 504, 256),
        (719, 272, 654, 211),
    ]
    for i, (x, y, a, b) in enumerate(spots):
        patch(p, x, y, clues[i], 46)
        p.number(a, b, i + 1)


def firefly(p, x, y):
    for side in (-1, 1):
        p.line([(x, y - 10), (x + side * 7, y - 23)], INK, 2)
        p.oval(x + side * 13, y, 9, 12, "#90eee5", INK)
    p.oval(x, y + 7, 9, 14, GOLD, INK, 2.5)
    p.oval(x, y - 9, 8, 8, INK)
    p.line([(x - 7, y + 4), (x + 7, y + 4)], INK, 3)


def fireflies(p, clues):
    lights = [(480, 190), (576, 390), (829, 395), (931, 181), (1111, 374), (1208, 173)]
    dots = {1: [(0, 0)], 2: [(-29, 0), (29, 0)], 3: [(-28, -20), (28, -20), (0, 25)]}
    for i, (x, y) in enumerate(lights):
        for a, b in dots[clues[i]]:
            firefly(p, x + a, y + b)
        p.number(x - 70, y - 67, i + 1)


def leaves(p, x, y, n):
    for i in range(n):
        xx = x + 49 * (i - (n - 1) / 2)
        path = [(xx + 17 * cos(t) + 6 * sin(t), y + 29 * sin(t)) for t in (a * pi / 30 for a in range(60))]
        p.poly(path, "#53bf80", TEAL, 2)
        p.line([(xx + 6, y + 35), (xx - 4, y - 19)], TEAL, 3)
        p.line([(xx - 9, y - 5), (xx + 1, y + 6), (xx + 11, y - 9)], TEAL, 2)


def sails(p, clues):
    boats = [
        (290, 430, 221, 377, 50),
        (328, 158, 259, 135, 41),
        (460, 371, 363, 322, 90),
        (575, 189, 517, 130, 78),
        (788, 267, 727, 209, 71),
        (954, 318, 1038, 267, 95),
    ]
    for i, (x, y, a, b, size) in enumerate(boats):
        p.label(x, y, clues[i], size, INK)
        p.number(a, b, i + 1)


def dots(p, x, y, n, gap, r):
    for dx, dy in m.DICE[n]:
        p.oval(x + dx * gap, y + dy * gap, r, r, "#14142c")


def bug(p, x, y, kind, n=None):
    for s in (-1, 1):
        p.line([(x + s * 4, y - 31), (x + s * 15, y - 47)], INK, 3)
    p.oval(x, y - 30, 14, 11, INK)
    if kind == "beetle":
        p.oval(x, y + 4, 39, 39, "#ff6d55", INK, 2.5)
    else:
        for s in (-1, 1):
            p.oval(x + s * 24, y - 12, 24, 25, GOLD, INK)
            p.oval(x + s * 20, y + 21, 21, 21, GOLD, INK)
        p.oval(x, y + 2, 33, 30, GOLD)
    if n:
        dots(p, x, y + 3, n, 18, 7.5)


def pond(p, clues):
    pads = [
        (316, 166, 154, 121),
        (151, 307, 47, 247),
        (285, 452, 113, 410),
        (1042, 160, 913, 98),
        (1192, 282, 1056, 237),
        (1090, 440, 922, 385),
    ]
    for i, (x, y, a, b) in enumerate(pads):
        beetle, butterfly = clues[i]
        dx = 56 if i < 4 else -56
        bug(p, x - dx, y, "beetle", beetle)
        bug(p, x + dx, y, "butterfly", butterfly)
        p.number(a, b, i + 1)


def owl(p, x, y):
    p.poly(
        [
            (x - 15, y - 14),
            (x - 7, y - 8),
            (x + 7, y - 8),
            (x + 15, y - 14),
            (x + 13, y + 6),
            (x + 7, y + 13),
            (x - 7, y + 13),
            (x - 13, y + 6),
        ],
        GOLD,
    )
    for dx in (-6, 6):
        p.oval(x + dx, y - 2, 5.6, 6, WHITE)
        p.oval(x + dx, y - 2, 3, 3, INK)
    p.poly([(x - 3, y + 4), (x + 3, y + 4), (x, y + 8)], "#ba360e")


def owls(p, clues):
    houses = [(171, 279), (400, 438), (465, 138), (677, 280), (1001, 436), (1154, 163)]
    for i, (x, y) in enumerate(houses):
        for j in range(3):
            yy = y + 42 * (j - 1)
            p.oval(x, yy, 19.5, 19.5, INK, "#9d5736", 1.5)
            if j == clues[i]:
                owl(p, x, yy)
        p.number(x - 69, y - 59, i + 1)


def rooms(p, x, y, index):
    p.poly(
        [(x - 36, y - 52), (x, y - 75), (x + 36, y - 52), (x + 36, y + 65), (x - 36, y + 65)],
        "#f5d0a5",
        "#9d5736",
        2,
    )
    for j in range(3):
        p.oval(x, y + 5 + 37 * (j - 1), 15, 15, GOLD if j == index else INK, INK)


def choir(p, clues):
    for i, (x, y) in enumerate([(89, 220), (269, 123), (370, 265), (759, 109), (999, 277), (1260, 104)]):
        p.number(x, y, i + 1)


def rhythm(p, x, y, s):
    for i, mark in enumerate(s):
        xx = x + 49 * (i - 1)
        if mark == "o":
            p.oval(xx, y, 18, 18, "#097db1", INK)
        else:
            p.poly([(xx - 20, y + 16), (xx, y - 19), (xx + 20, y + 16)], "#f25941", INK)


def peter(p, clues):
    # The tip of each speech bubble points at its performer.
    bubbles = [
        (174, 483, 202, 427),
        (422, 501, 459, 446),
        (599, 94, 716, 91),
        (865, 212, 879, 283),
        (1136, 120, 1057, 171),
        (1192, 315, 1201, 372),
    ]
    for i, (x, y, a, b) in enumerate(bubbles):
        p.poly([(x - 17, y), (a, b), (x + 17, y)], CREAM)
        p.d.rounded_rectangle([p.pt(x - 99, y - 32), p.pt(x + 99, y + 32)], round(p.scale * 29), CREAM)
        p.number(x - 68, y, i + 1, 24)
        rhythm(p, x + 25, y, clues[i])


def pearls(p, clues):
    shells = [
        (527, 216, 429, 168),
        (512, 469, 411, 416),
        (811, 258, 706, 215),
        (921, 325, 1027, 279),
        (1192, 191, 1103, 143),
        (1161, 456, 1062, 409),
    ]
    for i, (x, y, a, b) in enumerate(shells):
        n = clues[i]
        for j in range(n):
            xx = x + 25 * (j - (n - 1) / 2)
            p.oval(xx, y, 11, 11, "#fffbde", "#70255f")
            p.oval(xx - 3, y - 3, 4, 4, WHITE)
        p.number(a, b, i + 1)


def toys(p, clues):
    balls = [(135, 405), (303, 362), (451, 301), (590, 435), (788, 335), (951, 298)]
    for i, (x, y) in enumerate(balls):
        p.label(x, y, clues[i], 100, INK)
        p.number(x - 69, y - 55, i + 1)


def key(p, x, y, n):
    p.poly(
        [
            (x, y - 9),
            (x + 72, y - 9),
            (x + 72, y + 23),
            (x + 60, y + 23),
            (x + 60, y + 9),
            (x + 49, y + 9),
            (x + 49, y + 19),
            (x + 37, y + 19),
            (x + 37, y + 7),
            (x, y + 7),
        ],
        GOLD,
        "#87401d",
        2.5,
    )
    p.oval(x - 26, y, 46, 46, GOLD, "#87401d", 2.5)
    p.oval(x - 26, y, 39, 39, "#ffecab", "#e1902b")
    dots(p, x - 26, y, n, 20, 8)


def whale(p, clues):
    for i, (x, y) in enumerate([(272, 132), (418, 63), (669, 131), (851, 46), (1034, 173), (1295, 154)]):
        p.number(x, y, i + 1)


def cocoa(p, clues):
    cups = [
        (330, 266, -0.37),
        (545, 148, 0.33),
        (528, 387, -0.40),
        (813, 389, 0.38),
        (862, 150, -0.36),
        (1030, 318, 0.27),
    ]
    for i, (x, y, slope) in enumerate(cups):
        marshmallows(p, x, y, slope, clues[i], 1)
        p.number(x - 83, y - 65, i + 1)


def marshmallows(p, x, y, slope, n, s):
    for j in range(n):
        dx = (j - (n - 1) / 2) * 28 * s
        xx, yy = x + dx * cos(slope), y + dx * sin(slope)
        p.oval(xx, yy + 5 * s, 12 * s, 11 * s, "#f7bda0", "#8b3a31", 1.5)
        p.oval(xx, yy - 4 * s, 12 * s, 10 * s, "#fffdea", "#f7bda0", 1.5)


def stitch(p, x, y, kind, r):
    name, colour = {"o": ("heart", "#fa5063"), "x": ("star", "#008ac3"), "m": ("crescent", GOLD)}[kind]
    points = [(x + dx * r, y + dy * r) for dx, dy in shape_points(name)]
    p.poly(points, colour, WHITE if r < 30 else INK, 2.5)


def sky(p, clues):
    # Start of stripe, slope, arch, all in the same left-to-right reading direction.
    rows = [
        (248, 104, -0.06, 22),
        (56, 240, 0.12, -19),
        (471, 199, 0.04, 24),
        (152, 334, 0.14, -12),
        (498, 322, -0.14, 22),
        (356, 454, -0.10, 19),
    ]
    paired = all(len(s) == 4 for s in clues)
    for i, (x, y, slope, bend) in enumerate(rows):
        s = clues[i]
        slots = [54, 97, 158, 201, 262, 305] if paired else [46 * (k + 1) for k in range(len(s) + 2)]
        width = slots[-1]
        curve = [(x + t, y + t * slope + bend * sin(pi * t / width)) for t in range(width + 1)]
        p.line(curve, "#bbc8eb", 5)
        p.number(x, y, i + 1)
        if paired:
            for start, end in zip(slots[::2], slots[1::2]):
                p.line(curve[start : end + 1], INK, 49)
                for t in (start, end):
                    p.oval(*curve[t], 24, 24, INK)
        for t, kind in zip(slots, s):
            stitch(p, *curve[t], kind, 17)
        for t in slots[-2:]:
            a, b = curve[t]
            p.oval(a, b, 17, 17, INK, WHITE, 2)
            p.label(a, b, "?", 25, WHITE)


@lru_cache(maxsize=12)
def dream_sprite(name):
    i = list(DREAM_NAMES).index(name)
    x, y = 350 * (i % 4), 350 * (i // 4)
    with Image.open(ART / "dreams.png") as atlas:
        return atlas.crop((x, y, x + 350, y + 350))


def dream(p, x, y, name, size):
    side = round(size * p.scale)
    icon = dream_sprite(name).resize((side, side), Image.LANCZOS)
    p.img.paste(icon, p.pt(x - size / 2, y - size / 2), icon)


def doors(p, clues):
    signs = [(141, 251), (358, 96), (541, 337), (825, 336), (990, 95), (1220, 246)]
    for i, (x, y) in enumerate(signs):
        p.label(x, y, clues[i], 42, "#42223a", 142)
        p.number(x - 102, y - 18, i + 1, 23)


def tree_panel(qs, reveal):
    with Image.open(ART / "tree.jpg") as src:
        img = src.convert("RGB")
    p = Paper(img, img.width / 1043)
    # The tree can stand behind the board. The wishes stay with their numbers.
    signs = [
        (307, 201, 300, 234, 84, 89),
        (464, 51, 465, 76, 48, 61),
        (447, 485, 459, 514, 98, 102),
        (613, 469, 615, 502, 94, 115),
        (648, 192, 650, 224, 59, 96),
        (912, 139, 914, 170, 72, 98),
    ]
    for i, (x, y, a, top, width, height) in enumerate(signs):
        p.label(x, y, qs[i].clue, 30, "#42223a", 81 if i == 1 else 104)
        p.number(x - (60 if i == 1 else 72), y - 12, i + 1, 15)
        if reveal:
            r = width / 2
            glow = Image.new("L", p.pt(width * 2, height + width), 0)
            ImageDraw.Draw(glow).rounded_rectangle(
                [p.pt(r, r), p.pt(r + width, r + height)], round(r * p.scale), 255
            )
            glow = glow.filter(ImageFilter.GaussianBlur(radius=r * p.scale * 0.48))
            img.paste(Image.new("RGB", glow.size, "#ffcb50"), p.pt(a - width, top - r), glow)
            arch = [(a - r, top + height), (a - r, top + r)]
            arch.extend((a - r * cos(t * pi / 40), top + r - r * sin(t * pi / 40)) for t in range(41))
            p.poly(arch + [(a + r, top + height)], CREAM, GOLD, 2)
            dream(p, a, top + height * 0.56, qs[i].answer, width * 0.92)
    return img


def palace(p, clues):
    for i, index in enumerate(clues):
        row, col = divmod(index, 3)
        p.number((499, 703, 914)[col], (96, 263, 427)[row], i + 1, 23)


def window_map(p, x, y, window):
    for k in range(9):
        j, i = divmod(k, 3)
        a, b = x + (i - 1) * 35, y + (j - 1) * 35
        p.d.rounded_rectangle(
            [p.pt(a - 16, b - 16), p.pt(a + 16, b + 16)],
            round(4 * p.scale),
            "#edf4ff",
            "#506294",
            round(1.7 * p.scale),
        )
        if k == window:
            p.poly([(a + dx * 13, b + dy * 13) for dx, dy in shape_points("star")], GOLD, "#643919", 1.6)


def wings(p, clues):
    # The two group centres follow the folds of each painted wing.
    pairs = [
        ((117, 126), (226, 119), (178, 204)),
        ((356, 126), (473, 138), (405, 206)),
        ((524, 272), (619, 270), (566, 363)),
        ((736, 145), (877, 134), (804, 233)),
        ((954, 294), (1070, 304), (1006, 393)),
        ((1145, 151), (1250, 139), (1200, 239)),
    ]
    for i, (left, right, badge) in enumerate(pairs):
        for side, ((x, y), count) in enumerate(zip((left, right), clues[i])):
            dx, dy = (16, 16) if count == 4 else (16, 24)
            if i == 2 and side == 0:
                dx, dy = 9, 28
            for u, v in m.DICE[count]:
                p.oval(x + u * dx * (1 if side else -1), y + v * dy, 10, 10, "#191734")
        p.number(*badge, i + 1, 24)


def bells(p, clues):
    faces = [
        (135, 192, 132, 50, 157),
        (319, 130, 76, 254, 86),
        (486, 160, 103, 409, 89),
        (930, 183, 101, 853, 119),
        (1068, 129, 76, 1008, 74),
        (1201, 241, 141, 1146, 152),
    ]
    for i, (x, y, width, a, b) in enumerate(faces):
        left, right = clues[i]
        text = f"{left}+{right}"
        p.label(x, y + 2, text, 54, CREAM, width)
        p.label(x, y, text, 54, "#452140", width)
        p.number(a, b, i + 1, 23)


def pyjamas(p, clues):
    spots = [
        (191, 287, 114, 252),
        (303, 175, 227, 144),
        (324, 343, 286, 405),
        (477, 139, 394, 104),
        (490, 325, 420, 277),
        (632, 267, 570, 200),
    ]
    for i, (x, y, a, b) in enumerate(spots):
        patch(p, x, y, clues[i], 46)
        p.number(a, b, i + 1)


def berries(p, clues):
    # The flying saucer, pancake, tray, chopping board, recipe book and cake stand.
    targets = [
        (161, 255, -0.30, 95, 258),
        (350, 197, 0.18, 267, 127),
        (371, 483, 0, 268, 431),
        (626, 428, -0.07, 561, 379),
        (832, 399, -0.18, 728, 359),
        (1239, 309, 0, 1302, 263),
    ]
    for i, (x, y, angle, a, b) in enumerate(targets):
        for j in range(clues[i]):
            off = 37 * (j - (clues[i] - 1) / 2)
            xx, yy = x + off * cos(angle), y + off * sin(angle)
            p.oval(xx, yy, 15, 15, "#464691", INK, 2)
            p.oval(xx - 5, yy - 5, 4, 4, "#9fbbff")
            p.oval(xx + 4, yy + 4, 4, 3, INK)
        p.number(a, b, i + 1, 23)


def tarts(p, x, y, n):
    for i in range(n):
        xx = x + (i - (n - 1) / 2) * 53
        p.poly([(xx - 23, y - 3), (xx + 23, y - 3), (xx + 16, y + 20), (xx - 16, y + 20)], "#eb9551", "#773b27", 2)
        for k in (-1, 0, 1):
            p.line([(xx + 11 * k, y + 2), (xx + 8 * k, y + 18)], "#b35a29", 2)
        p.oval(xx, y - 5, 23, 14, "#ed9551", "#773b27")
        p.oval(xx, y - 6, 17, 9, "#fff2b7", "#bd652e", 1)


def storm(p, clues):
    objects = [
        (168, 165, 73, 109, 103),
        (733, 385, 670, 369, 46),
        (784, 119, 671, 77, 122),
        (804, 452, 697, 469, 94),
        (1083, 98, 994, 103, 64),
        (1218, 341, 1133, 295, 99),
    ]
    for i, (x, y, a, b, size) in enumerate(objects):
        p.label(x, y, clues[i], size, INK, stroke=3)
        p.number(a, b, i + 1, 23)


def bunks(p, clues):
    for i, (x, y) in enumerate([(443, 83), (161, 237), (437, 443), (862, 441), (944, 221), (765, 56)]):
        p.number(x, y, i + 1)


def bunk_choice(p, x, y, which):
    for side in (-39, 39):
        p.line([(x + side, y - 54), (x + side, y + 60)], INK, 5)
    for i in range(3):
        cy = y + (i - 1) * 38
        p.d.rounded_rectangle(
            [p.pt(x - 37, cy - 12), p.pt(x + 37, cy + 12)],
            round(p.scale * 4),
            GOLD if i == which else "#e2e8fa",
            INK,
            round(p.scale * 2),
        )
        if i == which:
            p.poly([(x + u * 10, cy + v * 10) for u, v in shape_points("star")], INK)


def tower(p, clues):
    for i, (x, y) in enumerate([(708, 63), (451, 118), (981, 190), (484, 297), (1060, 291), (1300, 229)]):
        p.number(x, y, i + 1)


def queen(p, clues):
    places = [
        (198, 483, 30, 118, 418),
        (423, 104, 26, 526, 85),
        (351, 452, 25, 310, 407),
        (256, 232, 26, 146, 224),
        (641, 451, 29, 552, 401),
        (1147, 247, 26, 1059, 198),
    ]
    for i, (x, y, step, a, b) in enumerate(places):
        n = clues[i]
        for j in range(n):
            t = j - (n - 1) / 2
            yy = y + (0.75 * t * t - 9 * t if i == 3 else 0)
            p.oval(x + step * t, yy, 11, 11, "#fffcf0", "#782546", 2)
            p.oval(x + step * t - 3, yy - 3, 4, 4, WHITE)
        p.number(a, b, i + 1, 23)


def escape(p, clues):
    places = [
        (142, 129, 57, 90, 90, CREAM),
        (387, 333, 309, 299, 84, INK),
        (575, 460, 499, 429, 78, INK),
        (771, 408, 711, 385, 53, CREAM),
        (1006, 365, 943, 397, 85, INK),
        (1154, 91, 1051, 73, 78, INK),
    ]
    for i, (x, y, a, b, size, ink) in enumerate(places):
        p.label(x, y, clues[i], size, ink)
        p.number(a, b, i + 1, 23)


def tea(p, clues):
    for i, (x, y) in enumerate([(131, 398), (75, 132), (632, 175), (419, 284), (740, 467), (903, 83)]):
        p.number(x, y, i + 1)


def sleepover(p, clues):
    cups = [
        (208, 343, 0, 221, 407),
        (419, 362, -0.06, 428, 437),
        (619, 404, -0.14, 632, 463),
        (781, 394, 0, 783, 445),
        (1012, 202, 0.23, 998, 259),
        (1175, 371, 0, 1177, 440),
    ]
    for i, (x, y, slope, a, b) in enumerate(cups):
        marshmallows(p, x, y, slope, clues[i], 0.78)
        p.number(a, b, i + 1, 23)


def belfry(p, clues):
    faces = [
        (183, 241, 94, 105, 205),
        (818, 156, 73, 851, 84),
        (998, 191, 82, 934, 139),
        (993, 416, 83, 1006, 330),
        (1195, 101, 70, 1111, 56),
        (1196, 366, 90, 1237, 302),
    ]
    for i, (x, y, width, a, b) in enumerate(faces):
        left, right = clues[i]
        p.label(x, y, f"{left}+{right}", 50, "#32173f", width, stroke=1.5)
        p.number(a, b, i + 1, 23)


def draw_clues(scene, turns):
    with Image.open(ART / (scene + ".jpg")) as src:
        img = src.convert("RGB")
    p = Paper(img, img.width / 1350)
    SCENES[scene](p, [q.clue for q in turns])
    top, bottom = CROPS.get(scene, (32, 542))
    return img.resize(
        (WIDTH, HEIGHT), Image.LANCZOS, box=(0, round(top * p.scale), img.width, round(bottom * p.scale))
    )


SCENES = {
    "pyjamas": pyjamas,
    "berries": berries,
    "storm": storm,
    "bunks": bunks,
    "tower": tower,
    "queen": queen,
    "escape": escape,
    "tea": tea,
    "sleepover": sleepover,
    "belfry": belfry,
    "dragon": dragon,
    "fireflies": fireflies,
    "sails": sails,
    "pond": pond,
    "owls": owls,
    "choir": choir,
    "peter": peter,
    "pearls": pearls,
    "toys": toys,
    "whale": whale,
    "cocoa": cocoa,
    "sky": sky,
    "palace": palace,
    "doors": doors,
    "wings": wings,
    "bells": bells,
}
CROPS = {
    "storm": (9, 553),
    "bunks": (3, 564),
    "tower": (17, 552),
    "queen": (19, 551),
    "escape": (14, 552),
    "tea": (10, 552),
    "sleepover": (10, 552),
    "belfry": (13, 558),
    "whale": (5, 557),
    "peter": (34, 557),
    "owls": (20, 545),
    "sky": (25, 551),
    "palace": (10, 552),
    "doors": (34, 544),
    "wings": (16, 535),
    "bells": (11, 551),
}


def draw_choice(p, x, y, scene, value):
    if scene in ("dragon", "pyjamas"):
        patch(p, x, y, value, 46, cloth=True)
    elif scene == "berries":
        tarts(p, x, y, value)
    elif scene == "bunks":
        bunk_choice(p, x, y, value)
    elif scene == "fireflies":
        leaves(p, x, y, value)
    elif scene in (
        "sails",
        "choir",
        "pearls",
        "cocoa",
        "wings",
        "bells",
        "storm",
        "tower",
        "queen",
        "sleepover",
        "belfry",
    ):
        p.label(x, y, value, 114, INK)
    elif scene == "pond":
        bug(p, x, y, value)
    elif scene == "owls":
        rooms(p, x, y, value)
    elif scene == "peter":
        rhythm(p, x, y, value)
    elif scene in ("toys", "escape"):
        key(p, x, y, value)
    elif scene in ("whale", "tea"):
        p.label(x, y, value, 46, INK, 161)
    elif scene == "sky":
        for dx, kind in zip((-36, 36), value):
            stitch(p, x + dx, y, kind, 30)
    elif scene == "palace":
        window_map(p, x, y, value)
    elif scene == "doors":
        dream(p, x, y, value, 122)
    else:
        raise ValueError(scene)
