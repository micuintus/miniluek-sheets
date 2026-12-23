"""Where every clue sits in its painting. Units: 810 across, 544 high (344 on read-aloud pages)."""

from math import cos, pi, sin

from PIL import Image, ImageChops, ImageDraw

import miniluek as m
from atlas_art import (
    ART,
    GOLD,
    INK,
    PAPER,
    SCALE,
    SPOT,
    WHITE,
    WINGS,
    Paper,
    badge,
    box,
    die,
    fingers,
    fit,
    picture,
    shape,
    silhouette,
    soft_shadow,
    stamp,
    sticker,
    units,
)
from atlas_book import PAGES

# The painted surface that carries a clue: centre and half axes. Then the place of the tile number.
SPOTS = {
    "pyjamas": [
        (104, 178, 34, 30, 57, 152),
        (186, 108, 34, 30, 138, 84),
        (220, 230, 34, 30, 172, 208),
        (290, 84, 34, 30, 241, 62),
        (314, 196, 34, 30, 265, 172),
        (390, 156, 34, 30, 341, 132),
    ],
    "dragon": [
        (112, 164, 34, 30, 64, 140),
        (204, 98, 34, 30, 155, 76),
        (226, 206, 34, 30, 178, 186),
        (314, 90, 34, 30, 265, 68),
        (346, 196, 34, 30, 297, 172),
        (438, 170, 34, 30, 389, 146),
    ],
    "storm": [
        (105, 100, 40, 40, 30, 74),
        (431, 229, 30, 30, 371, 212),
        (470, 84, 60, 50, 377, 50),
        (503, 262, 50, 30, 443, 277),
        (650, 60, 24, 24, 603, 42),
        (730, 203, 40, 40, 672, 176),
    ],
    "pond": [
        (206, 96, 60, 34, 124, 97),
        (114, 178, 50, 28, 46, 182),
        (184, 277, 70, 36, 97, 275),
        (606, 90, 50, 30, 674, 92),
        (700, 166, 50, 30, 764, 168),
        (640, 270, 70, 40, 730, 270),
    ],
    "buns": [
        (111, 370, 50, 50, 48, 314),
        (185, 177, 44, 48, 118, 127),
        (311, 86, 52, 50, 227, 57),
        (496, 92, 53, 53, 558, 47),
        (652, 154, 50, 52, 704, 90),
        (696, 312, 52, 48, 773, 278),
    ],
    "squirrel": [
        (260, 312, 49, 23, 161, 311),
        (200, 218, 44, 28, 122, 184),
        (260, 132, 49, 45, 180, 86),
        (463, 71, 73, 27, 364, 40),
        (618, 170, 52, 36, 534, 172),
        (572, 296, 53, 23, 655, 255),
    ],
    "paperlights": [
        (109, 122, 60, 56, 36, 72),
        (217, 265, 60, 56, 131, 246),
        (304, 114, 60, 56, 231, 69),
        (532, 102, 60, 56, 447, 61),
        (623, 267, 60, 56, 545, 232),
        (720, 149, 60, 56, 650, 95),
    ],
    "skywhale": [
        (92, 276, 50, 50, 32, 214),
        (158, 138, 50, 50, 88, 88),
        (305, 84, 50, 50, 229, 38),
        (490, 90, 50, 50, 420, 42),
        (654, 126, 50, 50, 588, 64),
        (719, 269, 50, 50, 780, 213),
    ],
    "fireflies": [
        (285, 112.5, 46, 46, 224, 58),
        (344.8, 234.8, 46, 46, 274, 284),
        (497.2, 237.8, 46, 46, 427, 290),
        (557, 108.8, 46, 46, 486, 58),
        (666.8, 228.2, 46, 46, 594, 282),
        (725.8, 103.8, 46, 46, 654, 46),
    ],
    "flurry": [
        (120, 74, 54, 42, 62, 45),
        (264, 67, 50, 46, 205, 30),
        (337, 161, 54, 46, 270, 162),
        (492, 68, 48, 44, 430, 30),
        (524, 217, 60, 48, 455, 180),
        (692, 206, 56, 42, 635, 170),
    ],
    "nutcracker": [
        (141, 262, 36, 36, 104, 219),
        (249.5, 250.8, 44, 44, 206, 205),
        (358.5, 253.8, 43, 43, 316, 209),
        (472, 258, 39.5, 39.5, 431, 218),
        (576.2, 243, 44, 44, 533, 197),
        (675.7, 262, 35, 35, 717, 220),
    ],
    "ballet": [
        (104, 233, 42, 42, 41, 184),
        (217, 182, 30, 30, 170, 136),
        (341, 201, 34, 34, 290, 177),
        (462, 178, 30, 30, 415, 132),
        (585, 221, 35, 35, 534, 236),
        (698, 158, 30, 30, 754, 127),
    ],
    "birds": [
        (162, 401, 40, 40, 84, 352),
        (337, 138, 37, 37, 264, 139),
        (365, 309, 32, 36, 286, 319),
        (517, 225, 32, 34, 451, 208),
        (538, 393, 38, 36, 468, 433),
        (715, 377, 31, 38, 639, 398),
    ],
    "sledblocks": [
        (151, 128, 30, 32, 95, 118),
        (287, 204, 29, 33, 232, 198),
        (355, 303, 29, 33, 302, 302),
        (213, 370, 36, 42, 148, 365),
        (538, 393, 38, 36, 470, 372),
        (715, 378, 31, 38, 660, 365),
    ],
    "wirewalk": [
        (115.5, 164.5, 37, 34, 115, 228),
        (237, 171, 37, 34, 236, 235),
        (358.5, 174, 37, 34, 357, 238),
        (479, 174, 37, 34, 478, 238),
        (597.5, 171, 37, 34, 597, 232),
        (716, 165, 37, 34, 716, 230),
    ],
    "trapeze": [
        (94, 114.5, 46, 46, 97, 243),
        (225, 95, 46, 46, 220, 232),
        (349.5, 141, 46, 43, 346, 261),
        (471, 117.5, 46, 43, 475, 238),
        (596, 139, 45, 43, 603, 258),
        (717.5, 104, 47, 48, 720, 240),
    ],
    "kite": [
        (80.1, 232.1, 42, 56, 30, 186),
        (127.2, 95.9, 42, 56, 53, 62),
        (306.3, 98.4, 42, 56, 231, 70),
        (496.9, 87.8, 42, 56, 417, 60),
        (688.5, 99.5, 42, 56, 605, 66),
        (713.1, 257.4, 42, 56, 636, 262),
    ],
    "gust": [
        (80, 221, 40, 40, 40, 164),
        (165, 116, 40, 40, 108, 76),
        (318, 62, 40, 40, 256, 40),
        (423, 159, 40, 40, 373, 126),
        (540, 79, 40, 40, 480, 47),
        (575, 185, 40, 40, 524, 152),
    ],
    "cocoa": [
        (197, 159, 41, 25, 141, 121),
        (326, 89, 43, 26, 259, 59),
        (315, 235, 46, 29, 368, 300),
        (488, 235, 46, 31, 423, 208),
        (521, 94, 43, 26, 463, 67),
        (618, 188, 43, 27, 686, 163),
    ],
    "cocoa2": [
        (298, 251, 43, 45, 222, 223),
        (362, 125, 43, 45, 295, 80),
        (515, 96, 43, 45, 451, 60),
        (491, 238, 41, 43, 424, 208),
        (625, 228, 42, 44, 682, 279),
        (703, 97, 42, 44, 638, 64),
    ],
    "sails": [
        (191.5, 90, 14, 18, 147, 84),
        (171.5, 251, 16, 20, 121, 236),
        (276, 233, 32, 40, 223, 186),
        (337, 114.5, 24, 30, 291, 84),
        (464.5, 155, 24, 30, 423, 113),
        (573, 208.5, 26, 32, 617, 168),
    ],
    "nests": [
        (76, 164, 16, 60, 76, 80),
        (200, 166, 16, 46, 200, 100),
        (303, 188, 19, 80, 300, 120),
        (516, 180, 20, 82, 520, 92),
        (621, 150, 17, 58, 628, 92),
        (738.5, 188, 16, 72, 745, 110),
    ],
    "pancakes": [
        (328.5, 274, 57, 21, 252, 251),
        (206, 318, 63, 24, 118, 331),
        (472, 318.5, 63, 24, 549, 287),
        (374.5, 383, 71, 29, 295, 420),
        (654, 367, 70, 28, 612, 317),
        (554.5, 449, 80, 34, 451, 479),
    ],
    "tarts": [
        (339.5, 327, 50, 26, 339, 279),
        (504, 327, 50, 26, 504, 279),
        (671.5, 327, 50, 26, 671, 279),
        (305, 437, 56, 30, 305, 512),
        (489, 437.5, 56, 30, 489, 512),
        (676, 437.5, 56, 30, 676, 512),
    ],
    "chests": [
        (160, 184.5, 82, 42, 160, 106),
        (405, 184.5, 82, 42, 405, 106),
        (650, 184.5, 82, 42, 650, 106),
        (160, 422.5, 82, 42, 160, 344),
        (405, 422.5, 82, 42, 405, 344),
        (650, 422.5, 82, 42, 650, 344),
    ],
    "sunskirt": [
        (175, 227, 45, 45, 113, 185),
        (135, 325, 45, 45, 67, 312),
        (243, 371, 45, 45, 185, 407),
        (377, 339, 48, 48, 339, 406),
        (516, 289, 45, 45, 594, 323),
        (613, 200, 52, 40, 683, 154),
    ],
    "seasilk": [
        (201, 119, 50, 40, 266, 77),
        (91, 290, 45, 45, 43, 243),
        (244, 404, 45, 45, 166, 418),
        (404, 341, 48, 48, 335, 309),
        (563, 243, 45, 45, 493, 206),
        (635, 398, 52, 40, 720, 398),
    ],
    "cablecar": [
        (223.5, 216, 40, 28, 223.5, 277),
        (329.8, 201.8, 39.2, 26.2, 329.8, 261),
        (432.8, 184, 38.8, 27.5, 432.8, 244.5),
        (537, 162.8, 38.5, 27.8, 537, 223.5),
        (638.8, 136.8, 38.2, 26.8, 638.8, 196.5),
        (739.8, 108.8, 38.8, 27.8, 739.8, 169.5),
    ],
    "cablecar2": [
        (129, 207.5, 39.5, 26, 129, 266.5),
        (234.5, 208, 39.5, 26, 234.5, 267),
        (339.8, 198.2, 39.2, 26.2, 339.8, 257.5),
        (443.8, 182.5, 39.2, 26.5, 443.8, 242),
        (547.2, 161.5, 39.2, 26.5, 547.2, 221),
        (650, 134, 38.5, 26.5, 650, 193.5),
    ],
    "hilly": [
        (92.5, 174.2, 46.5, 17.2, 92.5, 128),
        (215.2, 131.5, 48.8, 17, 215.2, 85.5),
        (336.2, 113.5, 46.2, 17, 336.2, 67.5),
        (471.8, 139.5, 46.8, 17, 471.8, 93.5),
        (603.2, 168, 45.8, 17, 603.2, 122),
        (727.2, 183.5, 46.2, 17, 727.2, 137.5),
    ],
    "treedoors": [
        (84.8, 132, 55.8, 21.5, 84.8, 79),
        (211.2, 37.5, 62.2, 23, 301, 38),
        (323.5, 184, 58.5, 22.5, 283.5, 131),
        (489.5, 184, 59.5, 22.5, 531.5, 131),
        (597.2, 37.5, 59.8, 23, 510, 38),
        (731.5, 130, 55.5, 21.5, 731.5, 77),
    ],
    "orchard": [
        (99, 174, 28, 20, 99, 230),
        (216, 135, 26, 20, 216, 188),
        (327, 168, 29, 22, 327, 226),
        (480, 178, 29, 22, 480, 236),
        (598, 189, 30, 24, 598, 249),
        (722, 192, 35, 26, 722, 254),
    ],
    "belfry": [
        (117, 154, 30, 22, 52, 128),
        (494, 94, 27, 24, 429, 43),
        (606, 123, 25, 20, 572, 61),
        (716, 59, 26, 18, 777, 54),
        (722, 230, 29, 20, 775, 189),
        (589, 265, 29, 20, 527, 226),
    ],
    "tents1": [
        (142, 176, 66, 54, 44, 226),
        (402, 176, 66, 54, 304, 226),
        (665, 176, 66, 54, 566, 226),
        (143, 338, 68, 55, 42, 390),
        (404, 338, 68, 55, 303, 390),
        (666, 338, 68, 55, 564, 390),
    ],
    "tents2": [
        (183, 189, 56, 50, 97, 176),
        (405, 189, 56, 50, 324, 176),
        (627, 189, 56, 50, 551, 176),
        (170, 382, 57, 53, 82, 368),
        (412, 382, 57, 53, 318, 368),
        (637, 382, 57, 53, 552, 368),
    ],
    "tipping": [
        (96, 262, 60, 24, 40, 205),
        (216, 172, 60, 24, 262, 104),
        (283, 262, 60, 24, 218, 314),
        (431, 252, 60, 24, 378, 300),
        (560, 226, 60, 24, 650, 246),
        (686, 176, 60, 24, 744, 130),
    ],
    "stacked": [
        (155, 134, 74, 21, 40, 130),
        (162, 227, 78, 20, 37, 227),
        (412, 276, 78, 24, 322, 278),
        (660, 173, 62, 19, 775, 161),
        (660, 220, 74, 22, 775, 230),
        (660, 276, 74, 26, 766, 304),
    ],
}

# Where the numbers go when the painted thing itself is the clue.
SUBJECTS = {
    "peter": [(105, 205), (214, 206), (300, 108), (413, 48), (561, 138), (411, 238)],
    "whale": [(250, 245), (287, 31), (402, 33), (560, 129), (640, 123), (784, 84)],
    "ink": [(605, 322), (215, 210), (150, 380), (525, 398), (150, 108), (482, 268)],
    "race": [(90, 329), (105, 440), (330, 440), (582, 108), (300, 200), (600, 362)],
    "brass": [(67, 282), (392, 398), (455, 258), (500, 122), (405, 80), (783, 326)],
    "keeper": [(705, 262), (628, 445), (430, 212), (122, 452), (142, 110), (288, 432)],
    "vowelsA_en": [(150, 110), (664, 92), (338, 205), (205, 385), (742, 440), (450, 300)],
    "vowelsB_en": [(620, 455), (680, 70), (120, 230), (300, 395), (652, 226), (85, 455)],
    "vowelsA_de": [(100, 395), (201, 463), (182, 128), (610, 260), (418, 222), (430, 480)],
    "vowelsB_de": [(585, 330), (95, 112), (215, 322), (150, 455), (725, 45), (345, 225)],
    "beachwhale": [(250, 372), (596, 60), (490, 250), (113, 95), (330, 215), (627, 386)],
    "picnic": [(130, 169), (351, 220), (293, 313), (576, 157), (676, 321), (552, 458)],
    "daisy": [(100, 370), (405, 292), (511, 287), (530, 100), (470, 385), (747, 272)],
    "bears": [(138, 163), (386, 172), (363, 54), (566, 126), (498, 326), (153, 404)],
    "picparty": [(166, 168), (82, 361), (357, 319), (456, 121), (482, 302), (513, 484)],
    "rescuegoat": [(208, 172), (307, 470), (531, 214), (740, 226), (499, 394), (750, 387)],
    "pizza": [(103, 255), (297, 503), (480, 225), (530, 372), (585, 133), (711, 286)],
    "strawberry": [(260, 84), (109, 227), (245, 405), (402, 285), (557, 109), (651, 398)],
    "mishaps1": [(292, 62), (586, 340), (286, 203), (404, 158), (612, 198), (452, 322)],
    "mishaps2": [(761, 249), (492, 470), (140, 402), (578, 330), (516, 76), (226, 240)],
    "pond3": [(480, 321), (332, 178), (412, 52), (110, 96), (655, 135), (668, 485)],
    "farm": [(430, 517), (746, 225), (268, 110), (512, 238), (768, 450), (445, 66)],
    "roof": [(325, 62), (226, 112), (206, 425), (674, 64), (290, 440), (730, 468)],
    "quay": [(206, 288), (222, 70), (271, 373), (446, 196), (480, 322), (624, 136)],
    "tisch": [(494, 78), (322, 232), (74, 374), (376, 455), (640, 326), (660, 190)],
    "zahn": [(335, 250), (112, 388), (620, 268), (284, 54), (176, 68), (439, 102)],
}


def rows(n, step=1.12, high=1.0):
    """Up to three things in a line, four to six in two lines."""
    lines = [n] if n < 4 else [n - n // 2, n // 2]
    return [
        ((c - (k - 1) / 2) * step, (r - (len(lines) - 1) / 2) * high)
        for r, k in enumerate(lines)
        for c in range(k)
    ]


def lay(p, x, y, name, size, shade=70):
    """Put something down: it touches the surface with a small shadow."""
    soft_shadow(p, x + size * 0.03, y + size * 0.1, size * 0.4, size * 0.4, (60, 34, 20), shade, size * 0.05)
    picture(p, x, y, name, size)


def sign(p, x, y, value, size, width, angle=0, colour=INK, joined=()):
    lower = str(value) != str(value).upper()
    if lower and set("gjpqy") & set(value):
        # Descenders need room below the line.
        y -= 0.08 * size
    if not angle:
        p.label(x, y, value, size, colour, width, level=lower, joined=joined)
        return
    layer = Image.new("RGBA", p.pt(width + 16, 1.8 * size + 8))
    Paper(layer, p.scale).label(width / 2 + 8, 0.9 * size + 4, value, size, colour, width, level=lower)
    layer = layer.rotate(angle, Image.BICUBIC, expand=True)
    a, b = p.pt(x, y)
    p.img.paste(layer, (a - layer.width // 2, b - layer.height // 2), layer)


def letter_patch(p, x, y, letter, angle):
    """A cloth patch with both forms of a letter, sewn on with Nia's red thread."""
    side, k = 78, p.scale
    layer = Image.new("RGBA", (round(side * k), round(side * k)))
    q = Paper(layer, k)
    box(q, side / 2 + 1.5, side / 2 + 2.5, 68, 60, 9, "#1c5a4a")
    box(q, side / 2, side / 2, 68, 60, 9, "#fff3d6", "#c9a56a", 1.5)
    for u, v, w, h in ((0, -25, 58, 0), (0, 25, 58, 0), (-29, 0, 0, 50), (29, 0, 0, 50)):
        steps = round((w + h) / 9)
        for i in range(steps):
            a, b = (i + 0.2) / steps - 0.5, (i + 0.72) / steps - 0.5
            ends = [(side / 2 + u + w * t, side / 2 + v + h * t) for t in (a, b)]
            q.line(ends, "#e9444a", 2)
    q.label(side / 2, side / 2 - 1, letter + letter.lower(), 40, INK, 50, level=True)
    layer = layer.rotate(angle, Image.BICUBIC, expand=True)
    a, b = p.pt(x, y)
    p.img.paste(layer, (a - layer.width // 2, b - layer.height // 2), layer)


def tag(p, x, y, w):
    """A paper tag on a thread. It hangs straight even when the book leans."""
    p.line([(x, y - 48), (x, y - 22)], "#6b4a2b", 1.8)
    p.oval(x, y - 49, 3.2, 3.2, "#c98516", "#6b4a2b", 1.2)
    box(p, x + 1.5, y + 2.5, w, 46, 7, "#5a4636")
    box(p, x, y, w, 46, 7, "#fff6df", "#6b4a2b", 2)


# Text size, width and slope for each painted surface.
LETTERS = {
    "storm": ((66, 46, 74, 56, 42, 64), 90, (-9, 0, 0, 0, -16, 0)),
    "pond": (62, 90, 0),
    "sails": ((38, 42, 56, 46, 46, 49), 60, 0),
    "tipping": (38, 130, 0),
    "stacked": (36, 138, 0),
    "birds": (64, 57, (25, 8, 4, -7, -21, 4)),
    "sledblocks": (54, 56, (9, 4, 0, 5, -21, 4)),
    "hilly": (34, 88, 0),
    "treedoors": (38, 108, 0),
    "wirewalk": (60, 60, (3, 3, 4, 4, 5, 5)),
    "trapeze": (66, 70, (3, -4, 2, 1, 2, 3)),
    "cablecar": (41, 73, 0),
    "cablecar2": (41, 73, 0),
    "nests": (40, 34, 0),
    "kite": (68, 66, 0),
}


def lettering(p, scene, j, x, y, text, lang):
    def pick(v):
        return v[j] if isinstance(v, tuple) else v

    if scene == "nests":
        # A nameplate on every birdhouse, narrower than its front board.
        box(p, x + 1, y + 2, 32, 48, 5, "#4a3222")
        box(p, x, y, 32, 48, 5, "#fff3d6", "#6b4a2b", 1.8)
        for u in (-11, 11):
            p.oval(x + u, y - 19.5, 1.4, 1.4, "#8a5a34")
        y += 1.5
    if scene == "tipping":
        tag(p, x, y, 26 + p.d.textlength(text, m.font(round(38 * p.scale / m.CM, 3))) / p.scale)
    if scene == "gust":
        p.label(x, y, text, 75, INK, 72, stroke=4.5)
        return
    size, width, angle = LETTERS[scene]
    sign(p, x, y, text, pick(size), pick(width), pick(angle), joined=units(text, lang))


# The plates of the juggling squirrel tilt: things lie along the long axis.
TILT = (-0.27, -0.47, 0.12, -0.17, 0.54, 0.24)


def topping(p, x, y, scene, j, name, n):
    if scene == "squirrel":
        size = 29
        for k in range(n):
            t = (k - (n - 1) / 2) * (size + 1.5)
            lay(p, x + t * cos(TILT[j]), y - t * sin(TILT[j]) - 2, name, size)
        return
    size = 37
    spots = {1: [(0, 0)], 2: [(-0.56, 0), (0.56, 0)], 3: [(0, -0.54), (-0.57, 0.44), (0.57, 0.44)]}[n]
    for u, v in spots:
        lay(p, x + u * size, y + v * size, name, size)


BERRY_ROWS = {1: [1], 2: [2], 3: [3], 4: [2, 2], 5: [3, 2], 6: [3, 3], 7: [4, 3]}
BERRY = {"pancakes": 18, "tarts": 19}


def berries(p, x, y, scene, n):
    """One or two rows. Nothing hangs over the edge, and all berries of a painting have one size."""
    size = BERRY[scene]
    lines = BERRY_ROWS[n]
    for r, k in enumerate(lines):
        for c in range(k):
            u, v = (c - (k - 1) / 2) * 1.17 * size, (r - (len(lines) - 1) / 2) * 1.06 * size
            lay(p, x + u, y + v, "blueberry", size, 95)


def glaze(p, plain, x, y, r):
    """Bring the painted shine back over whatever is inside the glass."""
    a, b, c, d = (*p.pt(x - r, y - r), *p.pt(x + r, y + r))
    glass = plain.crop((a, b, c, d))
    core = glass.resize((9, 9), Image.BOX).crop((3, 3, 6, 6)).resize((1, 1), Image.BOX).getpixel((0, 0))
    shine = ImageChops.subtract(glass, Image.new("RGB", glass.size, core)).convert("L")
    disc = Image.new("L", glass.size)
    ImageDraw.Draw(disc).ellipse((0, 0, *glass.size), fill=255)
    p.img.paste(glass, (a, b), ImageChops.multiply(shine.point(lambda v: min(255, max(0, v - 10) * 9)), disc))


def guests(p, plain, scene, x, y, name, n):
    inside = scene == "skywhale"
    size = 28 if inside else 32
    for u, v in rows(n):
        picture(p, x + u * size, y + v * size * (1.05 if inside else 1), name, size)
    if inside:
        glaze(p, plain, x, y, 60)


def sweets(p, scene, j, x, y, name, n):
    """Marshmallows afloat: each one dips into the cocoa with a dark rim of wet."""
    tilted = scene == "cocoa"
    slope = (-0.31, 0.45, -0.4, 0.42, -0.45, 0.24)[j] if tilted else 0
    size = 17.5 if tilted else 21
    for u, v in rows(n, 1.14, 0.98 if tilted else 1.06):
        a, b = x + u * size, y + v * size + slope * u * size * 0.6
        p.oval(a, b + size * 0.1, size * 0.53, size * 0.5, "#4a2418")
        picture(p, a, b, name, size)


# Two groups of six pairs share one layout: marks, passengers, the front edge that hides them, tile number.
PAIRS = {
    "balloons": dict(
        step=(260.7, 214.6),
        marks=((88.2, 85), (200.5, 85)),
        seats=((103, 184), (184, 184)),
        front=((66, 181), (221, 181), (221, 191), (207, 226), (81, 226), (66, 191)),
        number=(143.5, 205),
        spread=(23, 16.5),
        dot=7,
        loose=((29, 6.6), (21, 5.4)),
    ),
    "carts": dict(
        step=(263.3, 243.4),
        marks=((84.7, 91.7), (200.1, 92.8)),
        seats=((119, 194), (171, 194)),
        front=((60, 191), (208, 191), (208, 240), (60, 240)),
        number=(136, 215),
        loose=((25, 6.4), (18, 5.1)),
    ),
    "umbrellas1": dict(
        step=(264.7, 247),
        marks=((71, 109), (208, 109)),
        seats=((103, 208), (180, 208)),
        front=(
            (57, 191),
            (75, 196.5),
            (97, 200),
            (141, 201.5),
            (186, 200),
            (207, 196.5),
            (225, 191),
            (226, 250),
            (56, 250),
        ),
        number=(141, 227),
    ),
    "umbrellas2": dict(
        step=(265, 246.8),
        marks=((71, 104), (212, 104)),
        seats=((104, 187), (179, 187)),
        front=((58, 180), (226, 180), (226, 193), (58, 193)),
        number=(142, 213),
    ),
}
SCATTER = (
    (),
    ((0, 0),),
    ((-24, 18), (22, -19)),
    ((-31, 7), (8, -25), (26, 16)),
    ((-30, -6), (0, -31), (-12, 29), (30, 12)),
    ((-34, -8), (7, -36), (-16, 28), (29, -4), (22, 33)),
    ((-38, -1), (-12, -34), (26, -28), (-20, 33), (39, 7), (3, 2)),
)


def layered(p, plain, polygon):
    """Put the painted front edge back over whoever stands behind it."""
    pts = [p.pt(x, y) for x, y in polygon]
    x0, y0 = min(a for a, _ in pts), min(b for _, b in pts)
    x1, y1 = max(a for a, _ in pts), max(b for _, b in pts)
    mask = Image.new("L", (x1 - x0, y1 - y0))
    ImageDraw.Draw(mask).polygon([(a - x0, b - y0) for a, b in pts], fill=255)
    p.img.paste(plain.crop((x0, y0, x1, y1)), (x0, y0), mask)


def spot_offsets(n, d):
    if n == 3:
        return [(0, -d), (-d, d), (d, d)]
    if n == 6:
        return [(u * d, v * d) for u in (-1, 0, 1) for v in (-1, 1)]
    return [(u * d, v * d) for u, v in m.DICE[n]]


def scattered(n, reach, turn):
    c, s = cos(turn * pi / 2), sin(turn * pi / 2)
    pts = [(u / 40 * reach, v / 40 * reach) for u, v in SCATTER[n]]
    return [(u * c - v * s, u * s + v * c) for u, v in pts]


def duel(p, plain, scene, i, clue):
    left, a, right, b = clue
    look = PAIRS.get(scene) or PAIRS[scene.rstrip("12")]
    c, r = i % 3, i % 6 // 3
    dx, dy = c * look["step"][0], r * look["step"][1]
    # On half of the pairs the smaller set takes up more room.
    roomy = max(a, b) if i in (0, 2, 5, 7, 9, 10) else min(a, b)
    for side, ((x, y), n) in enumerate(zip(look["marks"], (a, b))):
        if "loose" in look and scene != "balloons1":
            tight = n == max(a, b) != roomy
            reach, dot = look["loose"][tight]
            for u, v in scattered(n, reach, i + 2 * side):
                p.oval(x + dx + u, y + dy + v, dot, dot, INK)
        elif "dot" in look:
            for u, v in spot_offsets(n, look["spread"][0 if n == roomy else 1]):
                p.oval(x + dx + u, y + dy + v, look["dot"], look["dot"], INK)
        else:
            p.label(x + dx, y + dy, n, 56, INK)
    for (x, y), who in zip(look["seats"], (left, right)):
        stamp(p, x + dx, y + dy, sticker(who), 62, 56, foot=True)
    if look["front"]:
        layered(p, plain, [(x + dx, y + dy) for x, y in look["front"]])
    return look["number"][0] + dx, look["number"][1] + dy


HULLS = {
    "boats1": dict(
        step=(262.4, 240.6),
        sail=(176, 112),
        crew=(143, 191),
        front=(
            (36, 174),
            (50, 176.5),
            (80, 181.5),
            (141, 185),
            (200, 181.5),
            (236, 176.5),
            (252, 174),
            (250, 224),
            (36, 224),
        ),
        number=(87, 207),
        hatch=(191, 207),
    ),
    "boats2": dict(
        step=(250.6, 251),
        sail=(192, 116),
        crew=(154, 195),
        front=(
            (66, 178),
            (76, 180.5),
            (104, 185.5),
            (157, 189),
            (206, 186.5),
            (236, 181.5),
            (246, 180),
            (246, 222),
            (66, 222),
        ),
        number=(105, 210),
        hatch=(200, 209),
    ),
}


def crew(p, plain, scene, i, who, seen):
    """Five belong on board. The sail says so, the crew shows some, the hatch hides the rest."""
    boat = HULLS[scene]
    dx, dy = i % 3 * boat["step"][0], i % 6 // 3 * boat["step"][1]
    x, y = boat["crew"]
    p.label(boat["sail"][0] + dx, boat["sail"][1] + dy, 5, 50, "#7a4a24")
    for k in range(seen):
        stamp(p, x + dx + (k - (seen - 1) / 2) * 41, y + dy, sticker(who), 42, 42, foot=True)
    layered(p, plain, [(u + dx, v + dy) for u, v in boat["front"]])
    u, v = boat["hatch"]
    p.oval(u + dx, v + dy, 15.5, 15.5, PAPER, "#6b4a2b", 2.4)
    p.label(u + dx, v + dy, "?", 25, "#6b4a2b")
    return boat["number"][0] + dx, boat["number"][1] + dy


def lily_path(p, i, n, direction):
    """Six leaves from the flag. The columns are staggered, so that no flag stands before another path."""
    c, r = i % 2, i % 6 // 2
    x = 205 + c * 404
    y = 124 + 128 * r + 66 * c
    start = x - 164 * direction
    flag = sticker("flag")
    if direction < 0:
        flag = flag.transpose(Image.FLIP_LEFT_RIGHT)
    pads = [(x + (-112 + 52 * j) * direction, y + 26 + 8 * sin(j * 0.95 + i)) for j in range(6)]
    for j, (u, v) in enumerate(pads):
        soft_shadow(p, u + 1, v + 7, 26, 10, (4, 40, 66), 110, 2.4)
        stamp(p, u, v, sticker(f"pad{(j * 2 + i) % 5 + 1}"), 53)
    u, v = pads[n - 1]
    stamp(p, u, v + 5, sticker("frogking"), 58, 58, foot=True)
    stamp(p, start + 14 * direction, y + 32, flag, 62, 84, foot=True)
    return start, y + 40


def track(p, scene, i, who, start, roll, first):
    """A path of ten numbered stones. Three animals share it, each with the number it has rolled."""
    top = 246 if i % 6 < 3 else 446
    pitch, left = 77, 58.5

    def at(k):
        return left + (k - 1) * pitch, top + 7 * sin(k * 1.15 + (i % 6 > 2) * 2)

    if first:
        stone = sticker("floe" if scene == "ice" else "stone")
        for k in range(1, 11):
            u, v = at(k)
            soft_shadow(p, u, v + 14, 34, 12, (10, 34, 46), 120, 2.6)
            stamp(p, u, v, stone, 73)
            p.label(u, v - 4, k, 27, INK)
    u, v = at(start)
    stamp(p, u, v - 15, sticker("hop-" + who), 68, 70, foot=True)
    a, b = u + 27, v - 106
    soft_shadow(p, a + 1.5, b + 3, 21, 21, (10, 34, 46), 110, 2)
    die(p, a, b, roll, 41)
    return u - 26, v - 106


BALLOON_LINES = {
    "fields": ((190, 74), (606, 70), (190, 192), (606, 188), (190, 310), (606, 306)),
    "seaside": ((190, 80), (606, 226), (190, 218), (606, 338), (190, 356), (606, 450)),
}


def hang(im):
    """How far below its top edge a sticker first has paint in the middle, where the peg grips it."""
    column = im.getchannel("A").crop((im.width * 9 // 20, 0, max(im.width * 11 // 20, 1), im.height))
    box_ = column.point(lambda v: 255 if v > 130 else 0).getbbox()
    return box_[1] if box_ else 0


def washing(p, scene, j, things):
    """Four things pegged to a rope between two balloons."""
    x, y = BALLOON_LINES[scene][j]
    half = 150
    reach = half + 4
    rope = [(x - reach + k * reach / 15, y + 12 + 15 * sin(pi * k / 30)) for k in range(31)]
    for side in (-1, 1):
        stamp(p, x + side * (half + 4), y + 14, sticker("balloon"), 38, 64, foot=True)
    p.line(rope, "#6b4a2b", 4)
    p.line([(u, v - 0.8) for u, v in rope], "#d9b98a", 1.8)
    for k, name in enumerate(things):
        u = x + 7 + (k - 1.5) * 68
        v = y + 10 + 17 * cos((u - x) * pi / (2 * half))
        im = fit(p, sticker(name), 60, 56)
        a, b = p.pt(u, v + 5)
        p.img.paste(im, (a - im.width // 2, b - hang(im)), im)
        box(p, u, v + 5, 5.4, 15, 1.6, "#e9c48e", "#6b4a2b", 1.2)
    return x - half - 6, y + 36


HOUSES = ((155.2, 181.6), (404.8, 181.6), (656.2, 181.6), (155.2, 398.5), (406, 398.5), (658, 398.5))


def palace(window):
    """Nine painted princesses. The number stands on the left shoulder of the arch."""
    row, col = divmod(window, 3)
    return (131, 327.5, 524)[col], (88, 254, 401)[row]


def house(p, j, window):
    x, y = HOUSES[j]
    for k in range(9):
        r, c = divmod(k, 3)
        u, v = x + (c - 1) * 28, y + (r - 1) * 31
        lit = k == window
        box(p, u, v, 24.5, 27.5, 5, "#ffd76a" if lit else "#4a4a86", "#fff3cf" if lit else "#8f8fc4", 1.7)
        if lit:
            stamp(p, u, v + 13, sticker("princess"), 24, 25.5, foot=True)
        else:
            p.line([(u, v - 12), (u, v + 12)], "#8f8fc4", 1.2)
            p.line([(u - 11, v), (u + 11, v)], "#8f8fc4", 1.2)
    return x - 68, y + 63


# The necklaces hang wherever the dragon leaves room on the wall.
HOOKS = {
    "hoard1": ((208, 42), (617, 42), (208, 142), (617, 142), (208, 242), (208, 342)),
    "hoard2": ((208, 42), (617, 42), (208, 142), (617, 142), (617, 242), (617, 342)),
}


def charms(p, scene, j, chain):
    """A necklace between two golden hooks. The last charm is missing."""
    x, y = HOOKS[scene][j]
    data = chain + (None,)
    half, pitch = 152, 50

    def sag(u):
        return y + 26 * cos((u - x) * pi / (2 * half)) - 8

    string = [(x - half + k * half / 20, sag(x - half + k * half / 20)) for k in range(41)]
    soft = [(u + 2, v + 4) for u, v in string]
    p.line(soft, "#1b1236", 4)
    p.line(string, "#8a5a12", 4.4)
    p.line([(u, v - 0.7) for u, v in string], GOLD, 2.2)
    for side in (-1, 1):
        u = x + side * half
        p.oval(u + 1, y - 7, 6.4, 6.4, "#1b1236")
        p.oval(u, y - 9, 6.2, 6.2, "#d99a22", "#6b4413", 1.6)
        p.oval(u - 1.6, y - 11, 1.8, 1.5, "#fff2bd")
    for k, name in enumerate(data):
        u = x + (k - (len(data) - 1) / 2) * pitch
        v = sag(u) + 24
        p.oval(u, v - 23, 3.4, 3.4, None, "#d99a22", 1.8)
        p.oval(u + 1.4, v + 3, 22.5, 22.5, "#1b1236")
        p.oval(u, v, 22.5, 22.5, PAPER if name else "#231c46", "#c9862a" if name else "#c9cdf2", 2.4)
        if name:
            picture(p, u, v, name, 34)
        else:
            p.label(u, v, "?", 34, WHITE)
    return x - half - 29, y + 26


LIGHT_LINES = ((201, 40), (611, 40), (201, 134), (611, 134), (201, 228), (611, 228))


def lights(p, j, rail):
    """Six lamps on a line between two clouds. Two have gone out."""
    x, y = LIGHT_LINES[j]
    half = 168

    def sag(u):
        return y - 4 + 15 * cos((u - x) * pi / (2 * half))

    wire = [x - half + k * half / 15 for k in range(31)]
    p.line([(u, sag(u)) for u in wire], "#12122c", 3.4)
    p.line([(u, sag(u) - 0.7) for u in wire], "#8d93c9", 1.2)
    for side in (-1, 1):
        stamp(p, x + side * (half + 4), y + 2, sticker("cloud"), 58)
    for k, name in enumerate(rail):
        u = x + 21 + (k - 2.5) * 47.5
        v = sag(u)
        if name:
            soft_shadow(p, u, v + 30, 28, 28, (255, 226, 120), 120, 6)
        p.line([(u, v), (u, v + 8)], "#12122c", 3)
        p.oval(u, v + 31, 21.8, 21.8, "#fff4cf" if name else "#5d639c", "#d79a2e" if name else "#a7acdb", 2.2)
        if name:
            picture(p, u, v + 31, name, 31)
        else:
            p.label(u, v + 31, "?", 32, WHITE)
    return x - half - 4, y + 34


# The heads of the butterflies. Their right wing lies in the dark and carries the tile number.
BUTTERFLIES = {
    "wings1": ("butterfly", (164.4, 406.3, 646.6), (68, 225.5)),
    "wings2": ("moth", (208.8, 418.2, 635.6), (67, 220)),
}


def butterfly(p, scene, j, spots):
    kind, xs, ys = BUTTERFLIES[scene]
    x, y = xs[j % 3], ys[j // 3]
    look = WINGS[kind]
    for spot in spots.split("+"):
        u, v = look["spots"][spot]
        p.oval(x - u, y + v, look["dot"], look["dot"], SPOT)
    return x + 48, y - 3


# Left wing and right wing with the slope of its row of jewels, then the sign in the fairy’s hands and the tile number.
FAIRY_SPOTS = {
    "fairyrink": [
        ((58, 205, 0.7), (132, 181, 0.1), (122, 270.5), (149, 314)),
        ((162, 113, 0.7), (241, 90, 0.1), (222, 172), (247, 216)),
        ((292, 64, 0.7), (376, 58, -0.2), (344.5, 127.5), (366, 172)),
        ((432, 57, 0.1), (521, 64, -0.7), (469.5, 127), (447, 172)),
        ((576, 87, 0.1), (651, 108, -0.7), (595.5, 172.5), (571, 216)),
        ((687, 182, 0.1), (760, 201, -0.7), (699, 271), (671, 315)),
    ],
    "fairyglade": [
        ((244, 60, 0.5), (324, 58, -0.5), (288, 109.3), (221, 117)),
        ((374, 56, 0.5), (452, 56, -0.5), (414, 108.5), (446, 152)),
        ((496, 56, 0.5), (577, 60, -0.5), (534.5, 109.5), (603, 115)),
        ((232, 203, 0.5), (322, 204, -0.5), (280, 251.3), (212, 259)),
        ((507, 200, 0.5), (598, 200, -0.5), (551, 249.2), (485, 257)),
        ((664, 202, 0.5), (752, 202, -0.5), (710, 249.7), (775, 257)),
    ],
}


def jewels(wing, n, size):
    x, y, slope = wing
    step = (size + 1.5) / (1 + slope * slope) ** 0.5
    return [(x + slope * t, y + t) for t in ((k - (n - 1) / 2) * step for k in range(n))]


def fairy(p, scene, j, clue):
    name, a, b = clue
    left, right, board, number = FAIRY_SPOTS[scene][j]
    size = 20 if scene == "fairyrink" else 17.5
    for x, y in jewels(left, a, size) + jewels(right, b, size):
        picture(p, x, y, name, size)
    sign(p, *board, f"{a}+{b}", 34 if scene == "fairyrink" else 31, 68, 0, "#391639")
    return number


def treasure(p, x, y, n):
    """Ten places in the chest, five in a row, with a gold coin in each filled one."""
    for k in range(10):
        r, c = divmod(k, 5)
        u, v = x + (c - 2) * 30, y + (r - 0.5) * 31
        box(p, u, v, 27, 28, 5, "#0b1840", "#c9a24a", 1.5)
        if k < n:
            picture(p, u, v, "coin", 22)


# Pearls on the floor of a shell: steps to the side, then back row (0) or front row (1).
HEAPS = (
    (),
    ((0, 0.5),),
    ((-0.6, 0.4), (0.6, 0.6)),
    ((0, 0), (-0.6, 1), (0.6, 1)),
    ((-0.9, 0), (0.3, 0), (-0.3, 1), (0.9, 1)),
    ((-0.6, 0), (0.6, 0), (-1.2, 1), (0, 1), (1.2, 1)),
    ((-1.5, 0), (-0.3, 0), (0.9, 0), (-0.9, 1), (0.3, 1), (1.5, 1)),
)
# Middle of the bowl, back row, front row, step, size, then the tile number.
BOWLS = {
    "shells": (
        (306.6, 110.5, 127, 20, 19.4, 307, 54),
        (508.4, 111.5, 128, 20, 19.4, 508, 56),
        (718.3, 111.5, 128, 20, 19.4, 718, 56),
        (294.5, 257, 275.5, 22, 21.8, 298, 197),
        (492, 259, 277.5, 22, 21.8, 491, 199),
        (696, 259, 277.5, 22, 21.8, 696, 199),
    ),
}


# The queen’s necklace has come apart: pearls lying in something, set into the crown, still on their thread.
TREASURE = (
    ("lying", 20, ((106, 285.5), (93, 302), (119, 302)), (29, 301)),
    ("strung", 17.5, ((197, 109), (177, 116), (157, 125), (138, 136), (120, 149), (105, 164)), (57, 128)),
    ("lying", 20, ((200, 293),), (267, 313)),
    ("set", 16.5, ((241, 46), (272, 45), (230, 65), (256, 69), (283, 64)), (331, 42)),
    ("strung", 15, ((500, 238), (515, 243), (525.5, 253.5), (531, 267.5)), (567, 300)),
    ("strung", 17, ((688, 139), (708, 142)), (741, 97)),
)


def pearls(p, scene, j, n):
    if scene == "queen":
        how, size, spots, number = TREASURE[j]
    else:
        x, back, front, step, size, *number = BOWLS[scene][j]
        how, spots = "lying", [(x + u * step, back + v * (front - back)) for u, v in HEAPS[n]]
    assert len(spots) == n, (scene, j)
    if how == "strung":
        (a, b), (c, d) = spots[0], spots[-1]
        (e, f), (g, h) = spots[1], spots[-2]
        thread = [
            (a + (a - e) * 0.9, b + (b - f) * 0.9 - 3),
            *spots,
            (c + (c - g) * 0.9, d + (d - h) * 0.9 + 3),
        ]
        p.line([(u + 1, v + 2) for u, v in thread], "#5b3a1c", 2.4)
        p.line(thread, "#f3c44a", 2)
    for u, v in spots:
        if how == "lying":
            soft_shadow(p, u + 1.6, v + size * 0.36, size * 0.54, size * 0.26, (92, 34, 60), 150, 1.5)
        else:
            soft_shadow(p, u + 1, v + 2, size * 0.5, size * 0.5, (60, 30, 40), 110, 1.4)
    for u, v in spots:
        picture(p, u, v, "pearl", size)
    return tuple(number)


def surface(p, plain, sid, i, scene, clue, lang):
    """Draw one clue and return the place of its tile number."""
    kind, v = clue
    j = i % 6
    if kind in ("noun", "picture", "crowd", "trouble"):
        return SUBJECTS[scene][j]
    if kind == "fairy":
        return fairy(p, scene, j, v)
    if kind == "pearls":
        return pearls(p, scene, j, v)
    if kind == "mirror":
        return butterfly(p, scene, j, v)
    if kind == "duel":
        return duel(p, plain, scene, i, v)
    if kind == "crew":
        return crew(p, plain, scene, i, *v)
    if kind == "path":
        return lily_path(p, i, v, 1 if scene == "lake1" else -1)
    if kind == "hop":
        return track(p, scene, i, *v, first=j in (0, 3))
    if kind == "line":
        return washing(p, scene, j, v)
    if kind == "tower":
        return palace(v) if scene == "palace" else house(p, j, v)
    if kind == "extend":
        return charms(p, scene, j, v)
    if kind == "repair":
        return lights(p, j, v)
    x, y, rx, ry, a, b = SPOTS[scene.rstrip("12") if kind == "chest" else scene][j]
    if kind == "patch":
        colour = "#aa2356" if scene == "sunskirt" else "#5a458f"
        shape(p, x, y, v, (39, 41, 38, 44, 41, 43)[j], colour, 0, scene == "seasilk", True)
    elif kind == "text":
        lettering(p, scene, j, x, y, v, lang)
    elif kind == "card":
        letter_patch(p, x, y, v, (-7, 5, -4, 6, -5, 4)[j])
    elif kind == "topping":
        topping(p, x, y, scene, j, *v)
    elif kind == "take":
        berries(p, x, y, scene, v)
    elif kind == "chest":
        treasure(p, x, y, v)
    elif kind == "die":
        die(p, x, y, v, 1.36 * min(rx, ry), False)
    elif kind == "fingers":
        fingers(p, x, y, v, 1.9 * min(rx, ry), lang)
    elif kind == "stars":
        for u, w in rows(v):
            lay(p, x + u * 24, y + w * 24, "star", 24)
    elif kind == "guests":
        guests(p, plain, scene, x, y, *v)
    elif kind == "sweets":
        sweets(p, scene, j, x, y, *v)
    elif kind == "shadow":
        stamp(p, x, y + ry, silhouette(v), 1.7 * rx, 1.72 * ry, foot=True)
    elif kind == "sum":
        angle = 0 if scene == "orchard" else (10, -8, 10, -10, 10, -8)[j]
        sign(p, x, y, f"{v[0]}+{v[1]}", 39, 1.76 * rx, angle, "#391639")
    else:
        raise ValueError(clue)
    return a, b


def painting(scene):
    with Image.open(ART / f"{scene}.jpg") as src:
        return src.convert("RGB")


def half_page(sid, lang, scene, qs, half, badges=True):
    h = 344 if PAGES[sid].keys() & {"story", "questions", "gaps"} else 544
    size = round(810 * SCALE), round(h * SCALE)
    if PAGES[sid].keys() & {"questions", "gaps"}:
        return painting(scene).resize(size, Image.LANCZOS)
    # Draw at twice the size: scaled down, every edge is smooth.
    panel = painting(scene).resize((2 * size[0], 2 * size[1]), Image.LANCZOS)
    plain = panel.copy()
    p = Paper(panel, 2 * SCALE)
    numbers = [surface(p, plain, sid, i, scene, qs[i].clue, lang) for i in range(6 * half, 6 * half + 6)]
    for i, (x, y) in enumerate(numbers, 6 * half):
        assert 25 <= x <= 785 and 25 <= y <= h - 25, (scene, i, x, y)
        if badges:
            badge(p, x, y, sid, i)
    return panel.resize(size, Image.LANCZOS)
