"""Sillymoji Extended set, wave 11 (Spec 27.2): finishes the wave-10 blocks.

* Legacy Computing Supplement glyphs Noto lacks: Adwaita Mono outlines (SIL OFL, extract.py --target fonts7) on the plum terminal tablet.
  Glyphs whose ink reaches the character cell edge are pieces of a larger picture, so they keep the cell; free-standing pictographs are
  scaled to the tablet.
* The Musical Symbols combining marks (Noto Music outlines) and the invisible beam/tie/slur/phrase controls (drawn).
* The 56 glyphs no font covers yet: quadrant chess pieces, runner/person halves, vehicles and explosions as pixel art, and the
  Unicode 17.0/18.0 additions (accidentals, figured-bass digits, asteroid forms, geometric shapes, legacy pictographs) drawn from the
  code charts."""
from waves.wave1_games import *  # noqa: F401,F403
from waves.wave1_games import text_shape, kanji, rr_d
from waves.wave2_board_astro import Z, ln, strk, pol
from waves.wave4_tarot_arcade import sprite, SAUCER
from waves.wave5_pictographs import tablet
from food.kit import ball
from objlib import *  # noqa: F401,F403
from reg import sym
import symlib
from symlib import mm, S, T as TR
from data import font_data7
from data import wave11_table as T

for _ch, _g in font_data7.GLYPHS.items():
    symlib.GLYPHS.setdefault(_ch, _g)

CELL = (22, 22, 106, 106)
CW = CELL[2] - CELL[0]


def term(g):
    tablet(g, "plum")


# ------------------------------------------------------------------------------ Adwaita Mono legacy glyphs
def adw(g, cp):
    term(g)
    adv, d = symlib.GLYPHS[chr(cp)]
    bb = symlib.path_bbox(d)
    fx0, fy0, fx1, fy1 = T.ADW_CELL
    edge = 12
    if bb[0] - fx0 < edge or fx1 - bb[2] < edge or bb[1] - fy0 < edge or fy1 - bb[3] < edge:
        sx, sy = CW / (fx1 - fx0), CW / (fy1 - fy0)
        tf = mm(TR(CELL[0], CELL[1]), mm(S(sx, sy), TR(-fx0, -fy0)))
        Z(g, Shape()._add("fill", f'd="{d}"', bb, 0.8 / min(sx, sy), tf), "lime", bbox=CELL, gloss=False)
    else:
        Z(g, text_shape(chr(cp), 64, 64, 78, "box", 1.0), "lime", bbox=CELL, gloss=False)


for _cp in T.ADW:
    if chr(_cp) in symlib.GLYPHS:
        sym(f"{_cp:x}", f"{T.name(_cp)}: lime terminal graphics on a plum terminal tablet")(lambda g, cp=_cp: adw(g, cp))

# ------------------------------------------------------------------------------ musical combining marks & controls
MARK_WEIGHT = {0x1D166: 3.5, 0x1D1AD: 2, 0x1D18A: 3, 0x1D18B: 3, 0x1D1AB: 2, 0x1D16E: 2, 0x1D16F: 2, 0x1D170: 1.2}  # strokes under 1px at 16px
for _cp in T.MARKS:
    if _cp in T.CONTROLS or chr(_cp) not in symlib.GLYPHS:
        continue
    sym(f"{_cp:x}", f"{T.name(_cp)}: a satin purple music mark")(
        lambda g, cp=_cp: Z(g, Shape().fill(rr(56, 22, 8, 84, 1.5)) if cp == 0x1D165 else text_shape(chr(cp), 64, 64, 84, "box", 2.0 + MARK_WEIGHT.get(cp, 0)), "purple", bbox=(14, 14, 114, 114), gloss=cp in (0x1D16D, 0x1D17C)))


def music_control(g, kind, begin):
    tablet(g)
    dx = 5 if begin else -5  # keeps the sign clear of the bracket
    if kind == "beam":
        sh = pol([(44, 38), (90, 28), (90, 41), (44, 51)], 1.5) + pol([(44, 42), (49, 42), (49, 90), (44, 90)], 1) + pol([(85, 32), (90, 32), (90, 81), (85, 81)], 1)
        for x, y in ((39.5, 90), (80.5, 81)):
            sh = sh + Shape().fill(ell(x, y, 10, 7.5)).tf(R(-20, x, y))
    elif kind == "tie":
        sh = strk("M 38 72 Q 64 50 90 72", 7)
    elif kind == "slur":
        sh = strk("M 34 80 C 44 40 84 40 94 80", 7)
    else:
        sh = strk("M 33 94 V 84 C 37 36 91 36 95 84 V 94", 6)
    Z(g, sh.tf(TR(dx, 0)), "purple", bbox=(24, 24, 104, 100), gloss=False)
    x = 22 if begin else 106
    d = 8 if begin else -8
    Z(g, strk(f"M {x + d} 24 L {x} 24 L {x} 104 L {x + d} 104", 5), "blue", bbox=(14, 18, 114, 110))


for _i, _k in enumerate(("beam", "beam", "tie", "tie", "slur", "slur", "phrase", "phrase")):
    _cp = 0x1D173 + _i
    sym(f"{_cp:x}", f"{T.name(_cp)}: a purple {_k} sign on a pearl tablet with a blue {'opening' if _i % 2 == 0 else 'closing'} bracket")(
        lambda g, k=_k, b=_i % 2 == 0: music_control(g, k, b))


# ------------------------------------------------------------------------------ terminal pixel pieces
def mirror(half):
    return [r + r[::-1] for r in half]


def pix_cell(g, rows, x0=0, y0=0, n=8, gap=0.6):
    term(g)
    c = CW / n
    s = Shape()
    for r in range(n):
        for k in range(n):
            if rows[y0 + r][x0 + k] == "#":
                s = s.fill(rr_d(CELL[0] + k * c + gap, CELL[1] + r * c + gap, c - 2 * gap, c - 2 * gap, 1.2))
    Z(g, s, "lime", bbox=CELL, gloss=False)


KING = mirror([".......#", ".....###", ".......#", "....####", "...#####", "...#####", "....####", ".....###", ".....###", "....####",
               "...#####", "....####", "...#####", "..######", "..######", "........"])
QUEEN = mirror(["..#..#.#", "..##.###", "...#####", "...#####", "....####", ".....###", ".....###", "....####", ".....###", ".....###",
                "....####", "...#####", "....####", "..######", "..######", "........"])
ROOK = mirror(["...##.##", "...#####", "...#####", "....####", ".....###", ".....###", ".....###", ".....###", ".....###", ".....###",
               "....####", "...#####", "....####", "..######", "..######", "........"])
BISHOP = mirror([".......#", "......##", ".....###", "....####", "....##.#", "....####", ".....###", "......##", ".....###", ".....###",
                 "....####", "...#####", "....####", "..######", "..######", "........"])
PAWN = mirror(["........", "........", "......##", ".....###", ".....###", "......##", ".....###", "......##", "......##", ".....###",
               "....####", "...#####", "....####", "..######", "..######", "........"])
KNIGHT = ["................", ".......##.......", "......#####.....", ".....#######....", "....###.#####...", "...##########...",
          "..###########...", "..####..######..", "........######..", ".......#######..", "......#######...", ".....########...",
          "....##########..", "...############.", "...############.", "................"]
QUADS = (("upper left", 0, 0), ("upper right", 8, 0), ("lower left", 0, 8), ("lower right", 8, 8))
for _base, (_nm, _rows) in zip(range(0x1CCBA, 0x1CCD2, 4), (("king", KING), ("queen", QUEEN), ("rook", ROOK), ("bishop", BISHOP),
                                                           ("knight", KNIGHT), ("pawn", PAWN))):
    for _j, (_q, _x, _y) in enumerate(QUADS):
        sym(f"{_base + _j:x}", f"{T.name(_base + _j)}: the {_q} quarter of a lime pixel chess {_nm} on a plum terminal tablet")(
            lambda g, rows=_rows, x=_x, y=_y: pix_cell(g, rows, x, y))

PERSON = ["...##...", "..####..", "..####..", "...##...", ".######.", "#.####.#", "#.####.#", "#.####.#", "..####..", "..#..#..",
          "..#..#..", "..#..#..", "..#..#..", "..#..#..", ".##..##.", "........"]
RUN1 = ["....##..", "...####.", "...####.", "....##..", "...###..", "..#####.", ".#.###.#", "#..###..", "...###..", "..##.##.",
        "..#...##", ".##....#", ".#......", "##......", "........", "........"]
RUN2 = ["....##..", "...####.", "...####.", "....##..", "...###..", "..####..", "..####..", "..#.##..", "...###..", "...##...",
        "...##...", "..###...", "..#.#...", ".##.##..", "........", "........"]
FLIP = lambda rows: [r[::-1] for r in rows]
HALVES = [(0x1CDE6, PERSON, 0), (0x1CDE7, PERSON, 8), (0x1CDE8, RUN1, 0), (0x1CDE9, RUN1, 8), (0x1CDEA, RUN2, 0), (0x1CDEB, RUN2, 8),
          (0x1CDEC, FLIP(RUN1), 0), (0x1CDED, FLIP(RUN1), 8), (0x1CDEE, FLIP(RUN2), 0), (0x1CDEF, FLIP(RUN2), 8)]
for _cp, _rows, _y in HALVES:
    sym(f"{_cp:x}", f"{T.name(_cp)}: the {'top' if _y == 0 else 'bottom'} half of a lime pixel figure on a plum terminal tablet")(
        lambda g, rows=_rows, y=_y: pix_cell(g, rows, 0, y))

SAUCER16 = ["......####......", "....########....", "...##########...", ".##############.", "################", "#.##.##.##.##.##",
            ".##############.", "...###....###..."] + ["." * 16] * 8
for _cp, _x in ((0x1CCA4, 0), (0x1CCA5, 8)):
    sym(f"{_cp:x}", f"{T.name(_cp)}: the {'left' if _x == 0 else 'right'} half of a lime pixel flying saucer on a plum terminal tablet")(
        lambda g, x=_x: _saucer_half(g, x))


def _saucer_half(g, x):
    rows = ["." * 16] * 4 + SAUCER16[:8] + ["." * 16] * 4
    pix_cell(g, rows, x, 4)


def speckle(g, phase):
    pix_cell(g, ["".join("#" if (r * 3 + k + phase) % 4 == 0 else "." for k in range(8)) for r in range(8)])


sym("1cc46", "speckle fill frame-1: an even lime speckle of single pixels on a plum terminal tablet")(lambda g: speckle(g, 0))
sym("1cc47", "speckle fill frame-2: the lime speckle shifted by two pixels on a plum terminal tablet")(lambda g: speckle(g, 2))


@sym("1fbcb", "white cross mark: a thick lime outlined saltire on a plum terminal tablet")
def _(g):
    term(g)
    Z(g, ln(34, 34, 94, 94, 22) + ln(94, 34, 34, 94, 22), "lime", bbox=CELL, gloss=False)
    P(g, ln(34, 34, 94, 94, 9) + ln(94, 34, 34, 94, 9), "plum", sh=False, bbox=CELL, flat=True)


@sym("1fbcd", "black small up-pointing chevron: a small solid lime chevron on a plum terminal tablet")
def _(g):
    term(g)
    Z(g, pol([(64, 46), (88, 74), (76, 82), (64, 66), (52, 82), (40, 74)], 2), "lime", bbox=CELL, gloss=False)


@sym("332c", "square paatu: the katakana word paatu in pearl on a glossy navy rounded square")
def _(g):
    P(g, rr(8, 8, 112, 112, 26), "navy", sh=True, bbox=(8, 8, 120, 120), gloss=True, crown=0.55)
    kanji(g, "パー", 64, 44, 72, "pearl", 1.2)
    kanji(g, "ツ", 64, 88, 36, "pearl", 1.2)


# ------------------------------------------------------------------------------ colour pixel sprites (match the wave-4 arcade set)
TANK = ["............", "............", "............", ".....###....", "....#####ooo", "....#####...", ".##########.", "############",
        "#e#e#e#e#e##", ".##########."]
BOOSTER = ["............", "............", ".....oo.....", "ff.#######..", "fff########.", "fff#########", "fff########.", "ff.#######..",
           ".....oo....."]
COASTER = ["............", "..y...y.....", ".yyy.yyy....", "#########...", "##########..", "###########.", ".e.......e..", "eee.....eee.",
           ".e.......e.."]
BASSINET = [".###........", "#####.......", "##.##.......", "##..#######.", "############", ".##########.", "..########..", "...e....e...",
            "..eee..eee.."]
PLANE = [".....##.....", ".....##.....", "....####....", "....####....", ".##########.", "############", ".....##.....", ".....##.....",
         ".....##.....", "....####....", "...######..."]
BOOM1 = ["............", "............", "............", ".....##.....", "...#.##.#...", "....#oo#....", "..##oooo##..", "....#oo#....",
         "...#.##.#...", ".....##.....", "............"]
BOOM2 = ["#....##....#", ".#...##...#.", "..#......#..", "............", "....o..o....", "##...oo...##", "##...oo...##", "....o..o....",
         "............", "..#......#..", ".#...##...#.", "#....##....#"]
BOOM3 = ["#....#.....#", "............", "..#.....#...", "............", "#.........#.", ".....o......", ".#.........#", "............",
         "...#.....#..", "............", "#.....#....#"]
OLD_PC = ["..########..", "..#oooooo#..", "..#oooooo#..", "..#oooooo#..", "..#oooooo#..", "..#oooooo#..", "..########..", ".....##.....",
          ".##########.", ".#e#e#e#e##.", ".##########."]
SPRITES = [
    (0x1CC9E, TANK, {"#": "green", "o": "steel", "e": "plum"}, 0, False), (0x1CC9F, TANK, {"#": "green", "o": "steel", "e": "plum"}, 0, True),
    (0x1CCA0, BOOSTER, {"#": "silver", "o": "red", "f": "yellow"}, 0, True), (0x1CCA1, BOOSTER, {"#": "silver", "o": "red", "f": "yellow"}, 0, False),
    (0x1CCA2, COASTER, {"#": "red", "e": "steel", "y": "yellow"}, 0, True), (0x1CCA3, COASTER, {"#": "red", "e": "steel", "y": "yellow"}, 0, False),
    (0x1CC48, BASSINET, {"#": "pink", "e": "silver"}, 0, False), (0x1CC49, BASSINET, {"#": "pink", "e": "silver"}, 0, True),
    (0x1CDF8, PLANE, {"#": "blue"}, 2, False), (0x1CDF9, PLANE, {"#": "blue"}, 3, False),
    (0x1CDFD, BOOM1, {"#": "orange", "o": "yellow"}, 0, False), (0x1CDFE, BOOM2, {"#": "orange", "o": "yellow"}, 0, False),
    (0x1CDFF, BOOM3, {"#": "orange", "o": "yellow"}, 0, False),
    (0x1CEB2, OLD_PC, {"#": "silver", "o": "teal", "e": "slate"}, 0, False),
]
for _cp, _rows, _pal, _rot, _flip in SPRITES:
    sym(f"{_cp:x}", f"{T.name(_cp)}: a chunky pixel-art sprite in satin {_pal['#']} blocks")(
        lambda g, rows=_rows, pal=_pal, rot=_rot, flip=_flip: sprite(g, rows, pal, rot, flip))
sym("1cdfa", f"{T.name(0x1CDFA)}: a small chunky pixel-art airplane in satin blue blocks")(lambda g: sprite(g, PLANE, {"#": "blue"}, 0, False, cell=6))

# ------------------------------------------------------------------------------ Unicode 17/18 legacy pictographs
SNAKE = ["............", "......###...", ".....#e###..", ".....####...", "....##......", "...##.......", "...##.......", "....####....",
         ".......##...", ".......##...", "..#######...", ".######....."]
NOSE = ["....##......", "....##......", "....###.....", ".....##.....", ".....###....", "......###...", "......####..", "..##.#####..",
        "..########..", "...######..."]
FRAGILE = ["..########..", "..########..", "..###.####..", "...##.###...", "....#.##....", ".....##.....", ".....##.....", ".....##.....",
           ".....##.....", "....####....", "..########.."]
OFFICE = ["...######...", "...#o##o#...", "...######...", "...#o##o#...", "...######...", "...#o##o#...", "...######...", "...#o##o#...",
          "...######...", "...##ee##...", "...##ee##..."]
TREE = [".....##.....", "....####....", "...######...", "....####....", "..########..", ".##########.", "...######...", ".##########.",
        "############", ".....ee.....", ".....ee.....", "....eeee...."]
APPLE = [".....e......", "......e##...", "...##e#.....", "..########..", ".##########.", ".####o#####.", ".##########.", ".##########.",
         "..########..", "...##..##..."]
CHERRY = [".......ee...", "......e.e...", ".....e...e..", "....e....e..", "...e......e.", ".###.....e..", "##o##...###.", "#####..##o##",
          ".###...#####", "........###."]
BERRY = [".....ee.....", "...eeeeee...", "..########..", ".##o###o###.", ".##########.", ".###o###o##.", "..########..", "...##o###...",
         "....####....", ".....##....."]
for _cp, _rows, _pal in ((0x1CCFA, SNAKE, {"#": "green", "e": "yellow"}), (0x1CCFB, SAUCER, {"#": "purple", "o": "yellow"}),
                         (0x1CCFC, NOSE, {"#": "orange"}), (0x1CEBA, FRAGILE, {"#": "blue"}), (0x1CEBB, OFFICE, {"#": "steel", "o": "yellow", "e": "brown"}),
                         (0x1CEBC, TREE, {"#": "green", "e": "brown"}), (0x1CEBD, APPLE, {"#": "red", "o": "pink", "e": "brown"}),
                         (0x1CEBE, CHERRY, {"#": "red", "o": "pink", "e": "green"}), (0x1CEBF, BERRY, {"#": "red", "o": "yellow", "e": "green"})):
    sym(f"{_cp:x}", f"{T.name(_cp)}: a chunky pixel-art sprite in satin {_pal['#']} blocks")(lambda g, rows=_rows, pal=_pal: sprite(g, rows, pal))


# ------------------------------------------------------------------------------ Unicode 17/18 music
PURPLE_BOX = (14, 10, 114, 118)


def flat_shape(cx, cy, s=1.0, rev=False):
    k = -1 if rev else 1
    stem = ln(cx - k * 10 * s, cy - 44 * s, cx - k * 10 * s, cy + 22 * s, 8 * s)
    bowl = strk(f"M {cx - k * 10 * s} {cy + 2 * s} C {cx + k * 6 * s} {cy - 14 * s} {cx + k * 22 * s} {cy - 2 * s} {cx + k * 8 * s} {cy + 10 * s} "
                f"L {cx - k * 10 * s} {cy + 22 * s}", 7.5 * s)
    return stem + bowl


def sharp_shape(cx, cy, stems, s=1.0):
    sh = Shape()
    w = 16 * (stems - 1) + 26
    for i in range(stems):
        x = cx - 8 * (stems - 1) + 16 * i
        sh = sh + ln(x, cy - 40 * s, x, cy + 40 * s, 7.5 * s)
    for dy in (-14, 14):
        sh = sh + ln(cx - w / 2, cy + dy * s + 5, cx + w / 2, cy + dy * s - 5, 9 * s)
    return sh


def arrow_mark(x, y, up):
    d = -1 if up else 1
    return ln(x, y - d * 2, x, y + d * 18, 7) + pol([(x - 10, y + d * 14), (x + 10, y + d * 14), (x, y + d * 28)], 1.5)


def accidental(g, kind, arrow=None):
    if kind == "half sharp":
        sh, x_ar = sharp_shape(56, 60, 1), 84
    elif kind == "one and a half sharp":
        sh, x_ar = sharp_shape(50, 60, 3), 100
    elif kind == "reversed flat":
        sh, x_ar = flat_shape(60, 70, 1.0, rev=True), 92
    else:
        sh, x_ar = flat_shape(35, 70, 0.9, rev=True) + flat_shape(93, 70, 0.9), 104
    if arrow:
        sh = sh + arrow_mark(x_ar if kind != "reversed flat and flat" else 64, 34 if arrow == "up" else 92, arrow == "up")
    Z(g, sh, "purple", bbox=PURPLE_BOX, gloss=False)


for _cp, _k, _a in ((0x1D1EB, "half sharp", None), (0x1D1EC, "one and a half sharp", None), (0x1D1ED, "reversed flat", None),
                    (0x1D1EE, "reversed flat and flat", None), (0x1D1EF, "half sharp", "up"), (0x1D1F0, "half sharp", "down"),
                    (0x1D1F1, "one and a half sharp", "up"), (0x1D1F2, "one and a half sharp", "down"), (0x1D1F3, "reversed flat", "up"),
                    (0x1D1F4, "reversed flat", "down"), (0x1D1F5, "reversed flat and flat", "up"), (0x1D1F6, "reversed flat and flat", "down")):
    sym(f"{_cp:x}", f"{T.name(_cp)}: a satin purple {_k}" + (f" with a small {_a} arrow" if _a else ""))(lambda g, k=_k, a=_a: accidental(g, k, a))

for _cp, _dg, _low in ((0x1D1F7, "2", False), (0x1D1F8, "4", False), (0x1D1F9, "5", False), (0x1D1FA, "6", False), (0x1D1FB, "7", False),
                       (0x1D1FC, "9", False), (0x1D1FD, "5", True), (0x1D1FE, "7", True)):
    def _fb(g, dg=_dg, low=_low):
        Z(g, text_shape(dg, 64, 64, 94, "cap", 2.4), "purple", bbox=PURPLE_BOX, gloss=False)
        y = 92 if low else 64
        Z(g, ln(22, y + 17, 106, y - 17, 10), "blue", bbox=PURPLE_BOX, gloss=False)
    sym(f"{_cp:x}", f"{T.name(_cp)}: a satin purple figured-bass digit {_dg} crossed by a blue {'low ' if _low else ''}stroke")(_fb)


@sym("1d1ff", "musical symbol longa rest: a tall satin purple block spanning two spaces of a thin blue staff")
def _(g):
    for y in (12, 36, 60, 84, 108):
        Z(g, ln(14, y, 114, y, 8), "blue", bbox=PURPLE_BOX, gloss=False)
    Z(g, Shape().fill(rr(48, 36, 32, 48, 2)), "purple", bbox=PURPLE_BOX, gloss=False)


sym("1d127", "musical symbol combining stress: a satin purple downward wedge accent")(
    lambda g: Z(g, pol([(44, 44), (84, 44), (64, 88)], 4), "purple", bbox=PURPLE_BOX))
sym("1d128", "musical symbol combining unstress: a satin purple breve curve")(
    lambda g: Z(g, strk("M 38 44 C 40 92 88 92 90 44", 10), "purple", bbox=PURPLE_BOX))


# ------------------------------------------------------------------------------ Unicode 17/18 symbols
@sym("2b96", "equals sign with infinity above: a satin blue infinity loop over two equals bars")
def _(g):
    Z(g, text_shape("∞", 64, 42, 64, "box", 3.0) + ln(30, 76, 98, 76, 10) + ln(30, 96, 98, 96, 10), "blue", bbox=(14, 14, 114, 114))


@sym("1f1ae", "tomobiki symbol: the characters tomobiki in pearl on a glossy purple rounded square")
def _(g):
    P(g, rr(8, 8, 112, 112, 26), "purple", sh=True, bbox=(8, 8, 120, 120), gloss=True, crown=0.55)
    kanji(g, "友引", 64, 64, 86, "pearl", 1.4)


ASTRO = (14, 14, 114, 114)
sym("1f777", "vesta form two: a satin red flame rising from a gold altar")(
    lambda g: (Z(g, Shape().fill("M 64 18 C 80 36 84 50 74 66 C 70 56 66 54 64 46 C 60 56 54 60 54 66 C 44 50 50 34 64 18 Z"), "red", bbox=ASTRO),
               Z(g, ln(34, 76, 94, 76, 9) + ln(42, 76, 42, 104, 8) + ln(86, 76, 86, 104, 8) + ln(36, 104, 92, 104, 8), "gold", bbox=ASTRO)))
sym("1f778", "astraea form two: a satin teal balance beam on a stand with two hanging pans")(
    lambda g: Z(g, ln(64, 22, 64, 104, 7) + ln(26, 38, 102, 38, 7) + ln(44, 104, 84, 104, 8) + strk("M 18 70 Q 30 86 42 70", 6)
                + strk("M 86 70 Q 98 86 110 70", 6) + ln(30, 40, 22, 68, 3.5) + ln(30, 40, 38, 68, 3.5) + ln(98, 40, 90, 68, 3.5)
                + ln(98, 40, 106, 68, 3.5), "teal", bbox=ASTRO))
sym("1f779", "hygiea form two: a satin green snake coiled around a gold bowl stem")(
    lambda g: (Z(g, strk("M 36 40 Q 64 70 92 40", 9) + ln(64, 56, 64, 100, 7) + ln(44, 104, 84, 104, 8), "gold", bbox=ASTRO),
               Z(g, strk("M 52 96 C 92 84 36 70 76 56 C 92 50 84 30 70 28", 7), "green", bbox=ASTRO)))
sym("1f77a", "parthenope form two: a satin blue fish below a gold five-point star")(
    lambda g: (P(g, star_d(64, 34, 18, 0.45, 5, 1), "gold", sh=False, bbox=ASTRO, gloss=True),
               Z(g, Shape().fill("M 24 80 C 40 60 70 60 86 80 C 70 100 40 100 24 80 Z") + pol([(84, 80), (106, 66), (106, 94)], 2), "blue", bbox=ASTRO)))

GEO = (12, 12, 116, 116)
RAMPS["halfdisc"] = dict(highlight="#F4F5FD", core="#D5DBF2", falloff="#A7B2DB", deep="#7E8BC4", bounce="#9CA8FF")  # pearl fades into #FFFFFF at 16px


def ring_bar(g):
    Z(g, Shape().disc(64, 64, 48), "orange", bbox=GEO)
    P(g, rr(57, 20, 14, 88, 7), "pearl", sh=False, bbox=GEO, flat=True)


sym("1f7da", "black circle with white vertical bar: a satin orange disc cut by a pearl vertical bar")(ring_bar)
sym("1f7db", "bullet in double circle: two satin orange rings around a solid orange bullet")(
    lambda g: Z(g, Shape().ring(64, 64, 46, 8) + Shape().ring(64, 64, 30, 7) + Shape().disc(64, 64, 12), "orange", bbox=GEO))
sym("1f7f1", "circle with double vertical and horizontal line: a satin orange ring crossed by two vertical bars and one horizontal bar")(
    lambda g: Z(g, Shape().ring(64, 64, 44, 8) + ln(56, 20, 56, 108, 6) + ln(72, 20, 72, 108, 6) + ln(20, 64, 108, 64, 6), "orange", bbox=GEO))
sym("1f7f2", "double circle with double horizontal line: two satin orange rings crossed by two horizontal bars")(
    lambda g: Z(g, Shape().ring(64, 64, 46, 7) + Shape().ring(64, 64, 30, 6) + ln(16, 56, 112, 56, 6) + ln(16, 72, 112, 72, 6), "orange", bbox=GEO))
sym("1f7f3", "circled bottom right oblique half black circle: a satin orange ring around a disc whose lower right half is filled")(
    lambda g: Z(g, Shape().ring(64, 64, 46, 7) + Shape().ring(64, 64, 26, 5) + Shape().fill(arc(64, 64, 26, -45, 135) + " Z"), "orange", bbox=GEO))
sym("1f7f4", "left half white circle: a satin orange ring whose left half is filled pearl")(
    lambda g: (P(g, arc(64, 64, 46, 90, 270) + " Z", "halfdisc", sh=False, bbox=GEO), Z(g, Shape().ring(64, 64, 46, 8), "orange", bbox=GEO)))
sym("1f7f5", "right half white circle: a satin orange ring whose right half is filled pearl")(
    lambda g: (P(g, arc(64, 64, 46, -90, 90) + " Z", "halfdisc", sh=False, bbox=GEO), Z(g, Shape().ring(64, 64, 46, 8), "orange", bbox=GEO)))
_CUBE_F = [(30, 50), (78, 50), (78, 98), (30, 98)]
_CUBE_B = [(50, 30), (98, 30), (98, 78), (50, 78)]


def cube(g, transparent):
    F, B = _CUBE_F, _CUBE_B
    edges = [(F[i], F[(i + 1) % 4]) for i in range(4)] + [(F[0], B[0]), (F[1], B[1]), (F[2], B[2]), (B[0], B[1]), (B[1], B[2])]
    if transparent:
        edges += [(F[3], B[3]), (B[2], B[3]), (B[3], B[0])]
    else:
        P(g, pol([F[3], F[0], B[0], B[1], B[2], F[2]], 1), "pearl", sh=False, hem=True, bbox=GEO)
    sh = Shape()
    for a, b in edges:
        sh = sh + ln(a[0], a[1], b[0], b[1], 6 if transparent else 7)
    Z(g, sh, "teal", bbox=GEO)


sym("1f7f6", "transparent cube: a satin teal wireframe cube with every edge showing")(lambda g: cube(g, True))
sym("1f7f7", "white cube: a pearl-faced cube outlined in satin teal with hidden edges removed")(lambda g: cube(g, False))
sym("1f7f8", "horizontal double white small square: two small satin teal square outlines side by side")(
    lambda g: Z(g, strk(rr(20, 44, 40, 40, 4), 7) + strk(rr(68, 44, 40, 40, 4), 7), "teal", bbox=GEO))
sym("1f7f9", "vertical double white small square: two small satin teal square outlines stacked")(
    lambda g: Z(g, strk(rr(44, 20, 40, 40, 4), 7) + strk(rr(44, 68, 40, 40, 4), 7), "teal", bbox=GEO))
sym("1f7fa", "white square with bottom half bisected: a satin teal square outline with a vertical bar through its lower half")(
    lambda g: Z(g, strk(rr(22, 22, 84, 84, 6), 8) + ln(64, 64, 64, 106, 7) + ln(22, 64, 106, 64, 7), "teal", bbox=GEO))
sym("1f7fb", "white square with top half bisected: a satin teal square outline with a vertical bar through its upper half")(
    lambda g: Z(g, strk(rr(22, 22, 84, 84, 6), 8) + ln(64, 22, 64, 64, 7) + ln(22, 64, 106, 64, 7), "teal", bbox=GEO))
sym("1f7fc", "white square with horizontal and vertical bisecting lines: a satin teal square outline quartered by a cross")(
    lambda g: Z(g, strk(rr(22, 22, 84, 84, 6), 8) + ln(64, 22, 64, 106, 7) + ln(22, 64, 106, 64, 7), "teal", bbox=GEO))
sym("1f7fd", "lower left flattened right triangle: a low satin green right triangle with its right angle at the lower left")(
    lambda g: Z(g, pol([(18, 58), (18, 100), (110, 100)], 4), "green", bbox=GEO))
sym("1f7fe", "lower right flattened right triangle: a low satin green right triangle with its right angle at the lower right")(
    lambda g: Z(g, pol([(110, 58), (110, 100), (18, 100)], 4), "green", bbox=GEO))
sym("1f7ff", "rhombus: a satin purple rhombus leaning to the right")(
    lambda g: Z(g, pol([(40, 30), (112, 30), (88, 98), (16, 98)], 5), "purple", bbox=GEO))
