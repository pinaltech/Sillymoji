"""Recipes of trace_charge.py.

name: (source, crop box in shares of the image, height of the box in cloth px, {class: colours}, {part: (classes, blur, level, smallest area)}[, repaints])
`blur` is the softening radius in cloth px. `level` is the share of ink that counts as inside: below 0.5 thickens a part, above thins it.
The class "~" is line art that dissolves into the colours beside it. A repaint is (polygon in shares of the crop box, class).
"""
import math


def at(w, h, pts):
    """Repaint polygon in cloth pixels around the middle of a crop box of `w` by `h` cloth pixels."""
    return tuple((x / w + 0.5, y / h + 0.5) for x, y in pts)


def arc(x, y, r, a0, a1, n=16):
    return tuple((x + r * math.cos(math.radians(a0 + (a1 - a0) * i / n)), y + r * math.sin(math.radians(a0 + (a1 - a0) * i / n))) for i in range(n + 1))


def slit(x0, y0, x1, y1, w=0.3):
    return (x0 - w, y0), (x0 + w, y0), (x1 + w, y1), (x1 - w, y1)


def px(w, h, x0, y0, x1, y1):
    return x0 / w, y0 / h, x1 / w, y1 / h


RECIPES = {
    "albania": ("Albania", (0.28, 0.18, 0.72, 0.82), 50, {"red": ["#ff0000"], "ink": ["#000000"]}, {"eagle": ("ink", 0.35, 0.42, 1.0)}),
    "montenegro": ("Montenegro", (0.35, 0.15, 0.65, 0.85), 58, {"red": ["#e30000"], "gold": ["#ffc000"], "line": ["#d17624"], "blue": ["#0071bc"], "green": ["#39b54a"]},
                   {"eagle": ("gold line blue green", 0.25, 0.45, 1.5)}),
    "montenegro_lion": ("Montenegro", px(2000, 1000, 925, 453, 1078, 572), 10, {"blue": ["#0071bc", "#39b54a"], "gold": ["#ffc000", "#d17624"]}, {"lion": ("gold", 0.22, 0.45, 1.0)}),
    "bhutan": ("Bhutan", (0.13, 0.11, 0.88, 0.93), 62, {"gold": ["#ffcd00"], "orange": ["#ff671f"], "white": ["#ffffff"], "line": ["#000000", "#808080"]},
               {"dragon": ("white line", 0.45, 0.36, 2.0)},
               [(at(85.06, 62, ((22.2, -16.9), (24.2, -17.9), (26.4, -16.4), (28.6, -16.4), (31, -17.6), (38, -17), (38, -12), (33.6, -12), (30.3, -13.2), (28, -12.4), (27, -10.5),
                                  (26.2, -12.5), (25.6, -14.2), (23, -15.4), (21.3, -15.9))), "orange")]),
    "papua": ("Papua_New_Guinea", (0.48, 0.08, 0.86, 0.63), 40, {"bg": ["#c8102e", "#000000"], "gold": ["#ffcd00"]}, {"bird": ("gold", 0.3, 0.4, 1.0)}),
    "zambia": ("Zambia", (0.65, 0.07, 0.99, 0.28), 17, {"bg": ["#147f55"], "eagle": ["#f99815"], "line": ["#000000"]},
               {"eagle": ("eagle line", 0.3, 0.45, 1.0)}),
    "mexico": ("Mexico", px(1225, 700, 440, 200, 780, 520), 40,
               {"bg": ["#ffffff"], "light": ["#dbad6c", "#d2a567", "#aa6f2f"], "brown": ["#953220", "#8f4620", "#803f1d"], "dark": ["#5c3a1d", "#4d2a15", "#231f20"],
                "gold": ["#f9c83a", "#fcca3e", "#f1a720"], "olive": ["#9ca168", "#717732", "#78732e", "#b5b88a"], "teal": ["#04534e", "#0c8489"], "aqua": ["#30c2dc"],
                "orange": ["#f9aa51"], "red": ["#e92736", "#f15770"]},
               {"eagle": ("light brown dark", 0.25, 0.42, 6), "dark": ("dark", 0.28, 0.45, 1.6)}),
    "brunei": ("Brunei", (0.32, 0.19, 0.68, 0.81), 48, {"gold": ["#f7e017"], "white": ["#ffffff"], "ink": ["#000000"], "red": ["#cf1126"]}, {"crest": ("red", 0.2, 0.45, 1.0)},
               # the motto on crescent and ribbon goes; the gap between them and the slits between the fingers get wide enough to show
               [(at(55.74, 48, arc(0, 2.65, 14.85, 8, 172) + arc(0, 0, 13.3, 160, 20)), "red"),
                (at(55.74, 48, ((-12.5, 14.8), (-8.5, 16.9), (-4, 18.6), (0, 19.2), (4, 18.6), (8.5, 16.9), (12.5, 14.8), (13, 17), (8, 20.4), (4, 21.8), (0, 22.2), (-4, 21.8), (-8, 20.4), (-13, 17))), "red"),
                (at(55.74, 48, arc(0, 2.7, 16.1, 38, 142) + arc(0, 2.7, 15.2, 142, 38)), "white")]
               + [(at(55.74, 48, slit(sg * x0, -7, sg * x1, -1.6)), "white") for sg in (-1, 1) for x0, x1 in ((24.9, 23.7), (23.4, 22.3))]),
    "conch": ("the_Turks_and_Caicos_Islands", px(5600, 2800, 3770, 865, 4145, 1322), 14, {"gold": ["#fcd116"], "~": ["#000000"], "orange": ["#fcad56"], "pink": ["#ffa1a1", "#f1b2dc"]},
              {"all": ("orange pink", 0.25, 0.42, 1.0), "pink": ("pink", 0.25, 0.45, 1.0)}),
    "montserrat": ("Montserrat", px(5600, 2800, 3590, 687, 4789, 2190), 37,
                   {"sky": ["#00a2dd"], "~": ["#000000"], "white": ["#ffffff"], "skin": ["#ffe1cf"], "harp": ["#ff9a08", "#ffdf00"], "hair": ["#eeaa00"], "ground": ["#a53d08"],
                    "cross": ["#551100"], "dress": ["#008021"], "navy": ["#012169"]},
                   {"cross": ("cross", 0.15, 0.45, 1.0), "skin": ("skin", 0.2, 0.36, 0.5), "dress": ("dress", 0.25, 0.45, 1.0), "hair": ("hair", 0.2, 0.38, 0.6),
                    "harp": ("harp", 0.25, 0.36, 0.8)}),
    "virgin": ("the_British_Virgin_Islands", px(5600, 2800, 3940, 710, 4450, 1960), 32,
               {"green": ["#006129"], "~": ["#000000"], "white": ["#ffffff"], "skin": ["#ffc6b5"], "hair": ["#9c5100"], "gold": ["#ffc72c"], "red": ["#ff0000"]},
               {"all": ("white skin hair", 0.25, 0.45, 1.0), "white": ("white", 0.25, 0.45, 1.0), "skin": ("skin", 0.2, 0.4, 0.8), "hair": ("hair", 0.2, 0.42, 0.8)}),
    "cow": ("Andorra", px(5000, 3500, 2560, 1700, 2880, 1922), 9, {"gold": ["#fedd00"], "red": ["#da291c"], "blue": ["#005eb8"]}, {"cow": ("red blue", 0.18, 0.42, 0.5)}),
    "mitre": ("Andorra", px(5000, 3500, 2060, 1245, 2476, 1660), 12, {"bg": ["#da291c", "#713f2a"], "gold": ["#fedd00"], "white": ["#ffffff"]},
              {"white": ("white", 0.18, 0.4, 0.5), "gold": ("gold", 0.18, 0.4, 0.5)}),
    "shahada": ("Saudi_Arabia", (0.24, 0.24, 0.76, 0.51), 20, {"green": ["#005430"], "white": ["#ffffff"]}, {"text": ("white", 0.18, 0.4, 0.3)}),
    "sabre": ("Saudi_Arabia", (0.30, 0.66, 0.70, 0.76), 7, {"green": ["#005430"], "white": ["#ffffff"]}, {"all": ("white", 0.2, 0.36, 0.6)}),
    "haiti_palm": ("Haiti", px(3333, 2000, 1390, 576, 1950, 860), 10, {"white": ["#ffffff"], "~": ["#000000"], "gold": ["#f1b517"], "blue": ["#00209f", "#d21034"], "green": ["#016a16"]},
                   {"palm": ("green", 0.25, 0.42, 1.0)}),
    "tristan": ("Tristan_da_Cunha", px(4000, 2000, 3230, 930, 3562, 1570), 27, {"navy": ["#00247d", "#012169", "#1668e2", "#ffffff", "#1353b4"], "body": ["#806600", "#7e572e", "#be874e", "#c89b6b", "#a06e3b", "#6c4a27"]},
                {"lobster": ("body", 0.3, 0.42, 1.5)}),
    "mozambique": ("Mozambique", (0.01, 0.30, 0.29, 0.70), 32, {"red": ["#d21034"], "gold": ["#fce100"], "white": ["#ffffff"], "ink": ["#000000"]},
                   {"ink": ("ink", 0.22, 0.5, 4.0)}),
}
