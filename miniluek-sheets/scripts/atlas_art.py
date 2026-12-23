"""Painted stickers, marks and answer fields of the Picture Atlas. One painting is 810 units wide."""

import re
from functools import partial
from math import cos, pi, sin

from PIL import Image, ImageDraw, ImageFilter, features

import miniluek as m
from atlas_book import family, noun_picture
from lane_scenes import shape_pts

ART = m.ASSETS / "atlas"
STICKERS = m.ASSETS / "stickers"
PINK, BLUE = "#b42165", "#12589d"
INK, TEAL, GOLD = "#202749", "#08776e", "#ffca48"
WHITE, CREAM = "#ffffff", "#fff6dc"
PAPER = "#fff9e9"
WIDTH = 14.05
HEIGHT = WIDTH * 544 / 810
SCALE = m.CM * WIDTH / 810

# Beginners need to see f and i apart, and an l that cannot be taken for an I. Pillow can only do that with Raqm.
READABLE = ["-liga", "cv39"] if features.check("raqm") else None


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

    def label(self, x, y, word, size, colour, limit=None, stroke=0, level=False, joined=()):
        d = self.d
        word = str(word)
        long = partial(d.textlength, features=READABLE)
        f = m.font(round(size * self.scale / m.CM, 3))
        if limit and long(word, f) > limit * self.scale:
            size *= limit * self.scale / long(word, f)
            f = m.font(round(size * self.scale / m.CM, 3))
        l, top, r, b = d.textbbox((0, 0), word, font=f, features=READABLE)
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
            features=READABLE,
        )
        for i, j in joined:
            start = xx - (l + r) / 2 + long(word[:i], f) + 0.05 * f.size
            end = xx - (l + r) / 2 + long(word[:j], f) - 0.05 * f.size
            line = yy - (top + b) / 2 + f.getmetrics()[0] + 0.13 * f.size
            d.line((start, line, end, line), TEAL, max(1, round(0.055 * f.size)))


class Detail(Paper):
    """A part of the page, drawn at a multiple of its size. Pillow leaves jagged edges, scaling down removes them."""

    def __init__(self, page, x, y, w, h, scale, fine=3):
        self.page, self.fine = page, fine
        self.at = round(x * scale), round(y * scale)
        self.size = round(w * scale), round(h * scale)
        (a, b), (c, d) = self.at, self.size
        super().__init__(
            page.crop((a, b, a + c, b + d)).resize((fine * c, fine * d), Image.LANCZOS), fine * scale
        )

    def pt(self, x, y):
        a, b = super().pt(x, y)
        return a - self.fine * self.at[0], b - self.fine * self.at[1]

    def __enter__(self):
        return self

    def __exit__(self, *_):
        self.page.paste(self.img.resize(self.size, Image.LANCZOS), self.at)


def mount(page, painting, x, y):
    """Hang a painting on the page, with round corners."""
    w, h = painting.size
    mask = Image.new("L", (3 * w, 3 * h))
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, 3 * w - 1, 3 * h - 1), 3 * m.px(0.42), fill=255)
    page.paste(painting, (m.px(x), m.px(y)), mask.resize((w, h), Image.LANCZOS))


def write_line(d, x, top, value, size, colour, width, bold=True, align="l"):
    """One line of text on a fixed baseline, a little smaller if it would not fit."""
    while d.textlength(value, m.font(size, bold)) > m.px(width):
        size = round(size - 0.01, 2)
        if size < 0.31:
            raise ValueError(f"line too long: {value}")
    f = m.font(size, bold)
    rise = -d.textbbox((0, 0), "Hd", font=f, anchor="ls")[1]
    d.text((m.px(x), m.px(top) + rise), value, font=f, fill=colour, anchor=align + "s")


def hinge(img, x, y, w):
    """A small grey hinge: the same mark below the answers and above the control pattern."""
    knuckle = min(0.6, w * 0.3)
    with Detail(img, x - 0.1, y - 0.1, w + 0.2, 0.2, m.CM) as p:
        p.line([(x, y), (x + w, y)], "#8792a3", 0.04)
        for u in (x + w * 0.25, x + w * 0.75):
            box(p, u, y, knuckle, 0.11, 0.05, "#8792a3")


def control_pattern(img, look, x, y, side=0.65, gap=0.05):
    step = side + gap
    with Detail(img, x - 0.05, y - 0.05, 6 * step + 0.05, 2 * step + 0.05, m.CM) as p:
        for r, row in enumerate(look):
            for c, (colour, corner) in enumerate(row):
                a, b = x + c * step, y + r * step
                edge = a if corner[1] == "L" else a + side
                tip = b if corner[0] == "T" else b + side
                p.d.rectangle([p.pt(a, b), p.pt(a + side, b + side)], m.TILE_RGB[colour])
                p.poly([(edge, b), (edge, b + side), (a + side / 2, tip)], m.CREAM)
                box(p, a + side / 2, b + side / 2, side, side, 0, None, "#787878", 0.017)


def box(p, x, y, w, h, r, colour, line=None, weight=2):
    p.d.rounded_rectangle(
        [p.pt(x - w / 2, y - h / 2), p.pt(x + w / 2, y + h / 2)],
        round(r * p.scale),
        colour,
        line,
        max(1, round(weight * p.scale)),
    )


def badge(p, x, y, sid, i):
    group = family(sid, i)
    colour = (PINK, BLUE)[group] if group is not None else INK
    if group == 1:
        box(p, x, y, 49, 49, 10, colour, WHITE, 3)
    else:
        p.oval(x, y, 25, 25, colour, GOLD if group is None else WHITE, 3)
    p.label(x, y, i + 1, 31 if i < 9 else 26, WHITE)


def fit(p, im, w, h=None):
    k = min(w / im.width, (w if h is None else h) / im.height) * p.scale
    return im.resize((max(1, round(im.width * k)), max(1, round(im.height * k))), Image.LANCZOS)


def stamp(p, x, y, im, w, h=None, turn=0, foot=False):
    """Centre an image on (x, y), or stand it on that point."""
    sprite = fit(p, im, w, h)
    if turn:
        sprite = sprite.rotate(turn, Image.BICUBIC, expand=True)
    a, b = p.pt(x, y)
    p.img.paste(sprite, (a - sprite.width // 2, b - (sprite.height if foot else sprite.height // 2)), sprite)


def soft_shadow(p, x, y, rx, ry, colour=(10, 22, 48), alpha=90, blur=3):
    k = p.scale
    pad = blur * 3 * k
    layer = Image.new("RGBA", (round(2 * rx * k + 2 * pad), round(2 * ry * k + 2 * pad)), (*colour, 0))
    ImageDraw.Draw(layer).ellipse((pad, pad, layer.width - pad, layer.height - pad), (*colour, alpha))
    layer = layer.filter(ImageFilter.GaussianBlur(blur * k))
    a, b = p.pt(x, y)
    p.img.paste(layer, (a - layer.width // 2, b - layer.height // 2), layer)


PORTRAITS = (
    "swing:bear swing:duck swing:fox swing:bunny swing:mouse swing:lion "
    "tumble:bunny tumble:mouse tumble:lion tumble:bear tumble:duck tumble:fox"
).split()


def cached(key, make):
    if key not in m._sprites:
        m._sprites[key] = make()
    return m._sprites[key]


def portrait(name):
    def make():
        with Image.open(ART / "portraits.jpg") as sheet:
            i = PORTRAITS.index(name)
            face = sheet.crop((300 * i, 0, 300 * i + 300, 300)).convert("RGBA")
        mask = Image.new("L", face.size)
        ImageDraw.Draw(mask).ellipse((2, 2, 297, 297), fill=255)
        face.putalpha(mask)
        return face

    return cached(("portrait", name), make)


def sticker(name):
    def make():
        with Image.open(STICKERS / f"{name}.png") as im:
            return im.convert("RGBA")

    return cached(("sticker", name), make)


def silhouette(name):
    """A sticker as a shadow on cloth. It looks the other way, so nobody can lay outline on outline."""

    def make():
        im = sticker(name)
        edge = 12
        mask = Image.new("L", (im.width + 2 * edge, im.height + 2 * edge))
        mask.paste(im.getchannel("A").point(lambda v: 255 if v > 110 else 0), (edge, edge))
        # Close the pale hairlines at whiskers and cheeks.
        mask = mask.filter(ImageFilter.MaxFilter(5)).filter(ImageFilter.MinFilter(5))
        mask = mask.transpose(Image.FLIP_LEFT_RIGHT).filter(ImageFilter.GaussianBlur(im.width / 170))
        dark = Image.new("RGBA", mask.size, "#43304f")
        dark.putalpha(mask.point(lambda v: v * 226 // 255))
        return dark.crop((edge, edge, edge + im.width, edge + im.height))

    return cached(("silhouette", name), make)


def picture(p, x, y, name, size, turn=0):
    if name.startswith("portrait:"):
        stamp(p, x, y, portrait(name.split(":", 1)[1]), size)
        p.oval(x, y, size / 2, size / 2, None, INK, size / 75)
    else:
        stamp(p, x, y, sticker(name), size, turn=turn)


# Rows and a triangle, so no set copies a die face.
ROWS = {1: [1], 2: [2], 3: [3], 4: [4], 5: [3, 2], 6: [1, 2, 3]}


def group(p, x, y, name, n, size, style="row"):
    if style == "rows":
        dx, dy = size * 1.14, size * 1.1
        rows = ROWS[n]
        pts = []
        for i, k in enumerate(rows):
            v = ((len(rows) - 1) / 2 - i) * dy
            pts += [((j - (k - 1) / 2) * dx, v) for j in range(k)]
    else:
        pts = m.positions(n, style, size, size)
    for a, b in pts:
        picture(p, x + a, y - b, name, size)


def die(p, x, y, n, side, frame=True, turn=0):
    if frame:
        box(p, x, y, side, side, 0.17 * side, PAPER, INK, 0.032 * side)
    c, s = cos(turn * pi / 180) * 0.272 * side, sin(turn * pi / 180) * 0.272 * side
    for a, b in m.DICE[n]:
        p.oval(x + a * c - b * s, y - a * s - b * c, side * 0.096, side * 0.096, INK)


def fingers(p, x, y, n, size, lang):
    """One to three start with the index finger (English) or the thumb (German). Four to six look alike."""
    if n < 6:
        stamp(p, x, y, sticker(f"hand-{lang}-{n}" if n < 4 else f"hand-{n}"), size)
        return
    five, one = sticker("hand-5"), sticker("hand-de-1")
    k = size * 0.58 / five.width
    stamp(p, x - size * 0.24, y, five.transpose(Image.FLIP_LEFT_RIGHT), five.width * k, size)
    stamp(p, x + size * 0.3, y, one, one.width * k, size)


def outline(n, x, y, r, turn=0, second=False):
    """Six shapes. The second set shows a lopsided triangle and a long, narrow rectangle."""
    pts = shape_pts(n, 0, 0, r)
    if second and n == 2:
        pts = [(-1.12 * r, 0.62 * r), (1.12 * r, 0.62 * r), (0.62 * r, -0.72 * r)]
    if second and n == 3:
        pts = [(-1.2 * r, -0.36 * r), (1.2 * r, -0.36 * r), (1.2 * r, 0.36 * r), (-1.2 * r, 0.36 * r)]
    c, s = cos(turn * pi / 180), sin(turn * pi / 180)
    return [(x + u * c - v * s, y + u * s + v * c) for u, v in pts]


def shape(p, x, y, n, r, colour, turn=0, second=False, stitch=False):
    p.poly(outline(n, x, y + 3, r, turn, second), "#692e3f")
    p.poly(outline(n, x, y, r, turn, second), colour, INK, 2.5)
    if stitch:
        pts = outline(n, x, y, r * 0.8, turn, second)
        for (u, v), (a, b) in zip(pts, pts[1:] + pts[:1]):
            steps = max(1, round(((a - u) ** 2 + (b - v) ** 2) ** 0.5 / 10))
            for j in range(steps):
                p.line(
                    [(u + (a - u) * t / steps, v + (b - v) * t / steps) for t in (j, j + 0.58)], WHITE, 1.65
                )


SPOT = "#2a1c3a"
# The two kinds of butterfly, measured from the head: spots on the outer or inner side in the upper,
# middle or lower row, and the frame of one right wing. The lit left wing uses the same spots mirrored.
WINGS = {
    "butterfly": dict(
        spots=dict(OU=(67, -22), IU=(32, 4), OM=(58, 10), IM=(21, 22), OL=(48, 60), IL=(19, 50)),
        frame=(5.6, -44.5, 88.8, 95.5),
        dot=8.6,
    ),
    "moth": dict(
        spots=dict(OU=(61, -18), IU=(30, 3), OM=(52, 11), IM=(19, 20), OL=(42, 58), IL=(18, 47)),
        frame=(5, -37.5, 82.7, 84.2),
        dot=8,
    ),
}


def wing(p, x, y, kind, spots):
    """One right wing, cut from the painting, with its spots."""
    look = WINGS[kind]
    a, b, c, d = look["frame"]
    high = 146
    k = high / (d - b)
    stamp(p, x, y, sticker("wing-" + kind), (c - a) * k + 2, high)
    for spot in spots.split("+"):
        u, v = look["spots"][spot]
        p.oval(x + (u - (a + c) / 2) * k, y + (v - (b + d) / 2) * k, look["dot"] * k, look["dot"] * k, SPOT)


STAR = [(r * sin(i * pi / 5), -r * cos(i * pi / 5)) for i, r in enumerate([1.12, 0.54] * 5)]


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
            p.poly([(a + dx * 13, b + dy * 13) for dx, dy in STAR], GOLD, "#643919", 1.6)


# Answer shapes: colour, size and turn differ from the patch. Neither blue nor pink, which name the fields.
SHAPE_LOOK = (
    ("#e07b39", 58, -24),
    ("#3f9b57", 64, 32),
    ("#d4a017", 52, 45),
    ("#a0683a", 60, -38),
    ("#e07b39", 50, 20),
    ("#3f9b57", 66, -16),
    ("#d4a017", 62, 58),
    ("#a0683a", 54, 24),
    ("#e07b39", 64, -30),
    ("#3f9b57", 56, 40),
    ("#d4a017", 60, -20),
    ("#a0683a", 64, 34),
)


# Letters that make one sound together get a line below, as the Berlin guidance asks for first words.
UNITS = {
    "en": re.compile(r"sh|ch|ck|th|wh|ee|ea|oa|ai|ou|oo|ow|[aeiou]r(?![aeiou])|([a-z])\1", re.I),
    "de": re.compile(r"sch|chs|ch|ck|au|eu|ei|ai|ie|[aeiou]h(?![aeiou])|([a-z])\1", re.I),
}


def units(word, lang):
    return [m.span() for m in UNITS[lang].finditer(word)] if len(word) > 2 else []


def word_size(qs, lang):
    """All printed words of one page share the size that fits the longest of them."""
    words = [q.answer.value for q in qs if q.answer.kind == "text"]
    if not any(len(w) > 2 for w in words):
        return 124
    f = m.font(1)
    return min(56 if lang == "de" else 67, *(174 * f.size / f.getlength(w) for w in words))


def draw_answer(p, x, y, answer, lang, tile=1, size=124):
    kind, v = answer
    if kind == "text":
        lower = v != v.upper()
        p.label(x, y - (8 if lower else 0), v, size, INK, 174, level=lower, joined=units(v, lang))
    elif kind == "card":
        # Both forms of a letter side by side, as on a letter card.
        p.label(x, y, v + v.lower(), 104, INK, 174, level=True)
    elif kind == "picture":
        picture(p, x, y, v, 156 if v.startswith(("portrait:", "puppies-", "monsters-")) else 130)
    elif kind == "noun":
        picture(p, x, y, noun_picture(v), 128)
    elif kind == "die":
        die(p, x, y, v, 127)
    elif kind == "fingers":
        fingers(p, x, y, v, 147, lang)
    elif kind in ("collection", "extra", "inverted"):
        inverted = kind == "inverted"
        group(p, x, y, *v, 57 if inverted else 42, "down" if inverted else "col")
    elif kind == "shape":
        colour, r, turn = SHAPE_LOOK[tile - 1]
        xs, ys = zip(*outline(v, 0, 0, r, turn, tile > 6))
        x, y = x - (min(xs) + max(xs)) / 2, y - (min(ys) + max(ys)) / 2
        shape(p, x, y, v, r, colour, turn, tile > 6)
    elif kind == "window":
        window_map(p, x, y, v)
    elif kind == "jewels":
        symbol, n = v
        picture(p, x - 43, y, symbol, 68)
        p.label(x + 41, y, n, 94, INK)
    elif kind == "wing":
        wing(p, x, y, *v)
    elif kind == "pair":
        for j, name in enumerate(v):
            picture(p, x + (j - 0.5) * 79, y, name, 70)
    else:
        raise ValueError(answer)


def answers(img, sid, qs, lid, lang):
    side = m.CELL * m.CM / SCALE
    size = word_size(qs, lang)
    for row, y in zip(lid, m.LID_ROWS):
        for tile, x in zip(row, m.COLS):
            field = family(sid, tile - 1)
            edge = (PINK, BLUE)[field] if field is not None else "#bfcbdb"
            radius = side / 2 if field == 0 else (0.17 if field == 1 else 0.35) * m.CM / SCALE
            u, v = x * m.CM / SCALE, (m.PH - y) * m.CM / SCALE
            with Detail(img, u - side / 2 - 2, v - side / 2 - 2, side + 4, side + 4, SCALE, 2) as p:
                box(p, u, v, side, side, radius, WHITE, edge, 0.055 * m.CM / SCALE)
                draw_answer(p, u, v, qs[tile - 1].answer, lang, tile, size)
