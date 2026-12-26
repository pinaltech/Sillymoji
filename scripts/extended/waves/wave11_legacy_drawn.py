"""Sillymoji Extended set, wave 11 (Spec 27.2): finishes the wave-10 blocks.

* Legacy Computing Supplement glyphs Noto lacks: Adwaita Mono outlines (SIL OFL, extract.py --target fonts7) on the plum terminal tablet.
  Glyphs whose ink reaches the character cell edge are pieces of a larger picture, so they keep the cell; free-standing pictographs are
  scaled to the tablet.
* The Musical Symbols combining marks (Noto Music outlines) and the invisible beam/tie/slur/phrase controls (drawn).
* The 56 glyphs no font covers yet: quadrant chess pieces, runner/person halves, vehicles and explosions as pixel art, and the
  Unicode 17.0/18.0 additions (accidentals, figured-bass digits, asteroid forms, geometric shapes, legacy pictographs) drawn from the
  code charts."""
import math
from waves.wave1_games import *  # noqa: F401,F403
from waves.wave1_games import text_shape, kanji, rr_d
from waves.wave2_board_astro import Z, ln, strk, pol
from waves.wave4_tarot_arcade import sprite, accent, SAUCER
from waves.wave5_pictographs import tablet, note_flags, FLAGS
from waves.wave10_block_fill2 import bake, bars, diagonals, frame, outline_shape, slant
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
CELL_D = "M 21.6 21.6 H 106.4 V 106.4 H 21.6 Z"  # with the 0.4px every cell piece grows


def term(g):
    tablet(g, "plum")


# ------------------------------------------------------------------------------ Adwaita Mono legacy glyphs
def adw(g, cp):
    term(g)
    adv, d = symlib.GLYPHS[chr(cp)]
    bb = symlib.path_bbox(d)
    fx0, fy0, fx1, fy1 = T.ADW_CELL
    edge = 12
    if cp not in T.ADW_WHOLE and (cp in T.ADW_KEEP or bb[0] - fx0 < edge or fx1 - bb[2] < edge or bb[1] - fy0 < edge or fy1 - bb[3] < edge):
        sx, sy = CW / (fx1 - fx0), CW / (fy1 - fy0)
        tf = mm(TR(CELL[0], CELL[1]), mm(S(sx, sy), TR(-fx0, -fy0)))
        # the font runs diagonals past the corners of the cell, almost onto the tablet rim
        over = max(fx0 - bb[0], bb[2] - fx1) * sx > 0.6 or max(fy0 - bb[1], bb[3] - fy1) * sy > 0.6
        Z(g, Shape()._add("fill", f'd="{d}"', bb, 0.8 / min(sx, sy), tf), "lime", bbox=CELL, gloss=False, clip=CELL_D if over else None)
    elif T.ADW_WHOLE.get(cp):
        w, h = T.ADW_WHOLE[cp]
        d = bake(d, lambda x: 64 + (x - (bb[0] + bb[2]) / 2) * w / (bb[2] - bb[0]), lambda y: 64 + (y - (bb[1] + bb[3]) / 2) * h / (bb[3] - bb[1]))
        Z(g, Shape()._add("fill", f'd="{d}"', symlib.path_bbox(d), 0.8), "lime", bbox=CELL, gloss=False)
    else:
        Z(g, text_shape(chr(cp), 64, 64, 78, "box", 1.0), "lime", bbox=CELL, gloss=False)


for _cp in T.ADW:
    if chr(_cp) in symlib.GLYPHS:
        sym(f"{_cp:x}", f"{T.name(_cp)}: lime terminal graphics on a plum terminal tablet")(lambda g, cp=_cp: adw(g, cp))

# ------------------------------------------------------------------------------ musical combining marks & controls
MARK_WEIGHT = {0x1D18A: 3, 0x1D18B: 3, 0x1D1AB: 2}  # strokes under 1px at 16px


def flag_mark(n):
    """The flags of the drawn notes with a piece of their stem."""
    pitch, root, _, _ = FLAGS[n]
    foot = 9 + (n - 1) * pitch + root + .8
    s = pol([(45, 7), (55, 7), (55, foot), (45, foot)], [4.5, 4.5, .01, 1.5]) + note_flags(50, n)
    b = s.bbox()
    return s.tf(mm(TR(64, 64), mm(S(1.12), TR(-(b[0] + b[2]) / 2, -(b[1] + b[3]) / 2))))


DRAWN_MARKS = {
    # the traced ring closes up around the string
    0x1D1AD: Shape().ring(64, 84, 19.5, 8).fill(rr(60, 20, 8, 66, 1.5)),
    0x1D165: bars((56, 22, 8, 84)), 0x1D166: bars((56, 22, 8, 84)) + diagonals(60, 64, 22, 8),
    0x1D167: slant(64, 68, 34, 1), 0x1D168: slant(64, 68, 34, 2), 0x1D169: slant(64, 68, 34, 3),
    **{0x1D16D + n: flag_mark(n) for n in FLAGS},
    0x1D17D: bars((24, 56, 80, 16)), 0x1D182: bars((24, 72, 80, 16)).disc(64, 52, 10),
    # the font cuts a bevel off the corner
    0x1D187: outline_shape([("M50 -1011.5 L493 -799 L476 -768 L85 -957 V-768 H50 Z", False)], 84, 2.0),
}
for _cp in T.MARKS:
    if _cp in T.CONTROLS or chr(_cp) not in symlib.GLYPHS:
        continue
    if _cp in (0x1D16D, 0x1D17C):  # augmentation and staccato dots are small in the chart, not the large circle 1F7E3
        sym(f"{_cp:x}", f"{T.name(_cp)}: a small satin purple music dot")(
            lambda g: Z(g, Shape().disc(64, 64, 19), "purple", bbox=(45, 45, 83, 83), gloss=False))
        continue
    sym(f"{_cp:x}", f"{T.name(_cp)}: a satin purple music mark")(
        lambda g, cp=_cp: Z(g, DRAWN_MARKS.get(cp) or text_shape(chr(cp), 64, 64, 84, "box", 2.0 + MARK_WEIGHT.get(cp, 0)), "purple", bbox=(14, 14, 114, 114), gloss=False))


def music_control(g, kind, begin):
    tablet(g)
    dx = 5 if begin else -5  # keeps the sign clear of the bracket
    if kind != "beam":
        dx = 7 if begin else -7  # the heavier arcs need more room
    if kind == "beam":
        sh = pol([(44, 38), (90, 28), (90, 41), (44, 51)], [1.5, 1.5, .01, .01]) + pol([(44, 42), (50, 42), (50, 89), (44, 89)], .01) + pol([(84, 32), (90, 32), (90, 80), (84, 80)], .01)
        for x, y in ((40.4, 90), (80.4, 81)):
            sh = sh + Shape().fill(ell(x, y, 10, 7.5)).tf(R(-20, x, y))
    elif kind == "tie":
        sh = strk("M 38 72 Q 64 50 90 72", 10)
    elif kind == "slur":
        sh = strk("M 34 80 C 44 40 84 40 94 80", 10)
    else:
        sh = strk("M 33 94 V 84 C 37 36 91 36 95 84 V 94", 10)
    Z(g, sh.tf(TR(dx, 0)), "purple", bbox=(24, 24, 104, 100), gloss=False)
    x = 22 if begin else 106
    d = 8 if begin else -8
    Z(g, strk(f"M {x + d} 24 L {x} 24 L {x} 104 L {x + d} 104", 6.5), "blue", bbox=(14, 18, 114, 110))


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


def saltire_d(reach, r):
    """Contour of two crossed round-ended bars of half width r."""
    d = []
    for a in (45, 135, 225, 315):
        c, s = math.cos(math.radians(a)), math.sin(math.radians(a))
        d.append(f"{64 + r * (c + s):.2f} {64 + r * (s - c):.2f} L" + arc(64 + reach * c, 64 + reach * s, r, a - 90, a + 90)[1:])
    return "M " + " L ".join(d) + " Z"


@sym("1fbcb", "white cross mark: a thick lime outlined saltire on a plum terminal tablet")
def _(g):
    term(g)
    Z(g, Shape().fill(saltire_d(42.43, 11) + " " + saltire_d(42.43, 4.5), eo=True), "lime", bbox=CELL, gloss=False)


@sym("1fbcd", "black small up-pointing chevron: a small solid lime chevron on a plum terminal tablet")
def _(g):
    term(g)
    Z(g, pol([(64, 46), (88, 74), (76, 82), (64, 66), (52, 82), (40, 74)], 2), "lime", bbox=CELL, gloss=False)


@sym("332c", "square paatu: the katakana word paatu in pearl on a navy rounded square")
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
OLD_PC = [
    "...######...", "...#oooo#...", "...#oooo#...", "...#oooo#...", "...#oooo#...", "...#oooo#...", "...#oooo#...", "...######...",
    "..########..", ".#e#e#e#e##.", "##e#e#e#e###", "############"]
# the flat ramp starts at its highlight, so alloy would leave the barrel tip pale
RAMPS["gunmetal"] = dict(highlight="#8E9CCB", core="#7482B8", falloff="#5F6DA3", deep="#3D477A", bounce="#8C9CFF")
SPRITES = [
    (0x1CC9E, TANK, {"#": "green", "o": "gunmetal", "e": "plum"}, 0, True), (0x1CC9F, TANK, {"#": "green", "o": "gunmetal", "e": "plum"}, 0, False),
    (0x1CCA0, BOOSTER, {"#": "alloy", "o": "red", "f": "yellow"}, 0, True), (0x1CCA1, BOOSTER, {"#": "alloy", "o": "red", "f": "yellow"}, 0, False),
    (0x1CCA2, COASTER, {"#": "red", "e": "alloy", "y": "yellow"}, 0, True), (0x1CCA3, COASTER, {"#": "red", "e": "alloy", "y": "yellow"}, 0, False),
    (0x1CC48, BASSINET, {"#": "pink", "e": "alloy"}, 0, False), (0x1CC49, BASSINET, {"#": "pink", "e": "alloy"}, 0, True),
    (0x1CDF8, PLANE, {"#": "blue"}, 2, False), (0x1CDF9, PLANE, {"#": "blue"}, 3, False),
    (0x1CDFD, BOOM1, {"#": "orange", "o": "yellow"}, 0, False), (0x1CDFE, BOOM2, {"#": "orange", "o": "yellow"}, 0, False),
    (0x1CDFF, BOOM3, {"#": "orange", "o": "yellow"}, 0, False),
    (0x1CEB2, OLD_PC, {"#": "alloy", "o": "teal", "e": "slate"}, 0, False),
]


def pixels(g, rows, pal, rot=0, flip=False, cell=9):
    """Accents and eyes as in wave 4: matching parts keep one colour across the sprite. An alloy body is paint or plastic, so it takes no hotspot."""
    # openings, eyes, and parts of one to three cells, on which a whole gradient would show
    flats = {k: RAMPS[r]["core"] for k, r in pal.items() if r in ("plum", "slate", "pink") and k != "#" or (k, r) in (("e", "yellow"), ("l", "green"))}
    ramps = {k: dict(RAMPS[r]) if r == "alloy" and k == "#" else r if k == "#" or r in ("gunmetal", "teal") else accent(r) for k, r in pal.items()}
    sprite(g, rows, ramps, rot, flip, cell=cell, flats=flats)


for _cp, _rows, _pal, _rot, _flip in SPRITES:
    sym(f"{_cp:x}", f"{T.name(_cp)}: a chunky pixel-art sprite in satin {_pal['#']} blocks")(
        lambda g, rows=_rows, pal=_pal, rot=_rot, flip=_flip: pixels(g, rows, pal, rot, flip))
sym("1cdfa", f"{T.name(0x1CDFA)}: a small chunky pixel-art airplane in satin blue blocks")(lambda g: sprite(g, PLANE, {"#": "blue"}, 0, False, cell=6))

# ------------------------------------------------------------------------------ Unicode 17/18 legacy pictographs
SNAKE = ["............", "......###...", ".....#e###..", ".....####...", "....##......", "...##.......", "...##.......", "....####....",
         ".......##...", ".......##...", "..#######...", ".######....."]
NOSE = [
    "....####....", "....####....", "....####....", "....####....", "....####....", "...######...", ".##########.", "############",
    "##ee####ee##", "##ee####ee##", ".##########.", "....####...."]
FRAGILE = ["..########..", "..########..", "..###.####..", "...##.###...", "....#.##....", ".....##.....", ".....##.....", ".....##.....",
           ".....##.....", "....####....", "..########.."]
OFFICE = ["...######...", "...#o##o#...", "...######...", "...#o##o#...", "...######...", "...#o##o#...", "...######...", "...#o##o#...",
          "...######...", "...##ee##...", "...##ee##..."]
TREE = [
    "....####....",
    "..########..",
    "..########..",
    "############",
    "############",
    "############",
    ".###.ee.###.",
    "..ee.ee.ee..",
    "...eeeeee...",
    "....eeee....",
    ".....ee.....",
    ".....ee....."]
APPLE = [".....e......", "......ell...", "...##e#.....", "..########..", ".##########.", ".####o#####.", ".##########.", ".##########.",
         "..########..", "...##..##..."]
CHERRY = [
    "..........ee",
    ".........ee.",
    "........ee..",
    ".......ee...",
    "...###ee....",
    ".########...",
    ".#oo######..",
    "##o#######..",
    "##########..",
    "##########..",
    ".########...",
    "...####....."]
BERRY = [".....ee.....", "...eeeeee...", "..########..", ".##o###o###.", ".##########.", ".###o###o##.", "..########..", "...##o###...",
         "....####....", ".....##....."]
for _cp, _rows, _pal in ((0x1CCFA, SNAKE, {"#": "green", "e": "yellow"}), (0x1CCFB, SAUCER, {"#": "purple", "o": "yellow"}),
                         (0x1CCFC, NOSE, {"#": "orange", "e": "plum"}), (0x1CEBA, FRAGILE, {"#": "blue"}), (0x1CEBB, OFFICE, {"#": "alloy", "o": "yellow", "e": "brown"}),
                         (0x1CEBC, TREE, {"#": "green", "e": "brown"}), (0x1CEBD, APPLE, {"#": "red", "o": "pink", "e": "brown", "l": "green"}),
                         (0x1CEBE, CHERRY, {"#": "red", "o": "pink", "e": "green"}), (0x1CEBF, BERRY, {"#": "red", "o": "yellow", "e": "green"})):
    sym(f"{_cp:x}", f"{T.name(_cp)}: a chunky pixel-art sprite in satin {_pal['#']} blocks")(lambda g, rows=_rows, pal=_pal: pixels(g, rows, pal))


# ------------------------------------------------------------------------------ Unicode 17/18 music
PURPLE_BOX = (14, 10, 114, 118)


def arrow_head(x, y, up):
    d = -1 if up else 1
    return pol([(x - 13, y), (x + 13, y), (x, y + d * 18)], 2)


def sharp_shape(stems, arrow=None):
    """Thin stems and thick rising beams like 266F.  The arrow is the end of one stem: the right one pointing up, the left one down."""
    top, bottom, mid = {"up": (32, 114, 71), "down": (14, 96, 57), None: (12, 116, 64)}[arrow]
    slope, half = 0.22, 9 * (stems - 1) + (13 if stems > 1 else 18)
    sh = Shape()
    for i in range(stems):
        x = 64 - 9 * (stems - 1) + 18 * i
        y0, y1 = top - slope * (x - 64), bottom - slope * (x - 64)
        if arrow == "up" and i == stems - 1:
            y0, sh = 24, sh + arrow_head(x, 28, True)
        elif arrow == "down" and i == 0:
            y1, sh = 104, sh + arrow_head(x, 100, False)
        sh = sh + pol([(x - 4.25, y0), (x + 4.25, y0), (x + 4.25, y1), (x - 4.25, y1)], 2.5)
    for cy in (mid - 16, mid + 16):
        rise = slope * half
        sh = sh + pol([(64 - half, cy + rise - 7.5), (64 + half, cy - rise - 7.5), (64 + half, cy - rise + 7.5), (64 - half, cy + rise + 7.5)], 2.5)
    return sh


def flat_shape(pair, arrow):
    """266D mirrored, alone or back to back with 266D on one stem; an arrow is that stem's end."""
    kx, ky = {(False, False): (1, 1), (False, True): (0.7, 0.78), (True, False): (0.7, 0.9), (True, True): (0.62, 0.78)}[pair, bool(arrow)]
    w = 11 * (1 if ky == 1 else 0.8)
    x = 64 if pair else 82 if arrow else 91.5
    top = 24 if arrow == "up" else 10 if arrow == "down" else 12 if pair else 8
    foot = {"up": 118, "down": 92, None: 116 if pair else 118.5}[arrow] - w / 2  # the round stroke ends are the tip
    end = 104 if arrow == "down" else foot
    sh = pol([(x - w / 2, top), (x + w / 2, top), (x + w / 2, end), (x - w / 2, end)], [4, 4, 0.1, 0.1])
    for side in (-1, 1) if pair else (-1,):
        sx = side * kx
        sh = sh + strk(f"M {x + side if arrow == 'down' else x} {foot} C {x + 35.5 * sx} {foot - 15 * ky} {x + 58.5 * sx} {foot - 30 * ky} {x + 54.5 * sx} {foot - 48 * ky} "
                       f"C {x + 50.5 * sx} {foot - 66 * ky} {x + 21.5 * sx} {foot - 63 * ky} {x + side} {foot - 39 * ky}", w)
    if arrow:
        sh = sh + arrow_head(x, 28 if arrow == "up" else 100, arrow == "up")
    return sh


def accidental(g, kind, arrow=None):
    sh = flat_shape("and" in kind, arrow) if "flat" in kind else sharp_shape(1 if kind == "half sharp" else 3, arrow)
    Z(g, sh, "purple", bbox=PURPLE_BOX, gloss=False)


for _cp, _k, _a in ((0x1D1EB, "half sharp", None), (0x1D1EC, "one and a half sharp", None), (0x1D1ED, "reversed flat", None),
                    (0x1D1EE, "reversed flat and flat", None), (0x1D1EF, "half sharp", "up"), (0x1D1F0, "half sharp", "down"),
                    (0x1D1F1, "one and a half sharp", "up"), (0x1D1F2, "one and a half sharp", "down"), (0x1D1F3, "reversed flat", "up"),
                    (0x1D1F4, "reversed flat", "down"), (0x1D1F5, "reversed flat and flat", "up"), (0x1D1F6, "reversed flat and flat", "down")):
    _look = "reversed flat and flat sharing one stem" if _k == "reversed flat and flat" else _k
    sym(f"{_cp:x}", f"{T.name(_cp)}: a satin purple {_look}" + (f", a stem ending in an arrowhead pointing {_a}" if _a else ""))(lambda g, k=_k, a=_a: accidental(g, k, a))

# digit x, cap height and stroke, where the chart crosses each digit: foot, crossbar, top flag, ascender, top bar, tail
FIGURE = {"2": (64, 84, (81, 84, 81, 118)), "4": (54, 78, (100, 63, 100, 102)), "5": (64, 84, (79, 10, 79, 41)),
          "6": (64, 84, (65, 12, 96, 43)), "7": (64, 84, (57, 10, 57, 47)), "9": (64, 84, (32, 82, 63, 116))}
FIGURE_LOW = {"5": (58, 94, (54, 80, 106, 111)), "7": (64, 94, (38, 56, 100, 92))}
for _cp, _dg, _low in ((0x1D1F7, "2", False), (0x1D1F8, "4", False), (0x1D1F9, "5", False), (0x1D1FA, "6", False), (0x1D1FB, "7", False),
                       (0x1D1FC, "9", False), (0x1D1FD, "5", True), (0x1D1FE, "7", True)):
    def _fb(g, dg=_dg, low=_low):
        x, cap, stroke = (FIGURE_LOW if low else FIGURE)[dg]
        sh = text_shape(dg, x, 64, cap, "cap", 2.4)
        if dg == "4":
            sh = sh.fill(rr(76, 72.9, 38, 17, 5))  # the crossbar runs on through the stroke
        Z(g, sh, "purple", bbox=PURPLE_BOX, gloss=False)
        Z(g, ln(*stroke, 10 if low else 11), "blue", bbox=PURPLE_BOX, gloss=False)
    sym(f"{_cp:x}", f"{T.name(_cp)}: a satin purple figured-bass digit {_dg} crossed by a {'blue low stroke' if _low else 'short blue stroke'}")(_fb)


@sym("1d1ff", "musical symbol longa rest: a satin purple block that fills two staff spaces, with three staff lines running out on both sides")
def _(g):
    Z(g, frame((8, 24, 112, 8), (8, 56, 112, 8), (8, 88, 112, 8), (32, 24, 64, 72)), "purple", bbox=PURPLE_BOX, gloss=False)


sym("1d127", "musical symbol combining stress: a satin purple slanted accent stroke thickening as it rises to the right")(
    lambda g: Z(g, pol([(32, 80), (84, 40), (96, 54), (39, 90)], 4), "purple", bbox=PURPLE_BOX, gloss=False))
sym("1d128", "musical symbol combining unstress: a satin purple breve curve")(
    lambda g: Z(g, strk("M 38 44 C 40 92 88 92 90 44", 10), "purple", bbox=PURPLE_BOX))


# ------------------------------------------------------------------------------ Unicode 17/18 symbols
@sym("2b96", "equals sign with infinity above: a satin blue infinity loop over two equals bars")
def _(g):
    Z(g, text_shape("∞", 64, 42, 64, "box", 3.0) + ln(30, 76, 98, 76, 10) + ln(30, 96, 98, 96, 10), "blue", bbox=(14, 14, 114, 114))


@sym("1f1ae", "tomobiki symbol: the characters tomobiki in pearl on a purple rounded square")
def _(g):
    P(g, rr(8, 8, 112, 112, 26), "purple", sh=True, bbox=(8, 8, 120, 120), gloss=True, crown=0.55)
    kanji(g, "友引", 64, 64, 86, "pearl", 1.4)


ASTRO = (14, 14, 114, 114)
sym("1f777", "vesta form two: a satin red square box with two outward curled horns on a short stem")(
    lambda g: Z(g, strk(rr(32, 68, 64, 42, 2), 9) + ln(64, 66, 64, 42, 9) + strk("M 20 50 L 20 42 " + arc(42, 42, 22, 180, 360, move=False), 9)
                + strk(arc(86, 42, 22, 180, 360) + " L 108 50", 9), "red", bbox=ASTRO))
sym("1f778", "astraea form two: a satin teal barbed arc on a crossed stem that ends in a small ring")(
    lambda g: Z(g, strk(arc(64, 58, 44, 180, 360), 9) + ln(20, 58, 33, 47, 8) + ln(108, 58, 95, 47, 8) + ln(64, 14, 64, 89, 9)
                + ln(46, 76, 82, 76, 9) + Shape().ring(64, 102, 11, 8), "teal", bbox=ASTRO))
sym("1f779", "hygiea form two: a satin green serpentine stroke with a six-point asterisk at the upper right")(
    lambda g: Z(g, strk("M 20 42 C 20 28 30 20 43 20 C 56 20 64 29 64 41 C 64 54 52 58 41 62 C 28 67 22 73 22 83 C 22 93 30 99 39 99 "
                        "C 49 99 50 91 56 85 C 61 79 68 76 76 76 C 88 76 96 83 96 92 C 96 102 86 105 76 108 C 66 111 59 112 56 118", 9)
                + ln(78, 34, 112, 34, 8) + ln(86.5, 19.3, 103.5, 48.7, 8) + ln(103.5, 19.3, 86.5, 48.7, 8), "green", bbox=ASTRO))
sym("1f77a", "parthenope form two: a satin blue lyre with curled arms, a round body and three strings")(
    lambda g: Z(g, strk("M 17 29 C 16 20 22 15 29 15 C 37 15 42 20 42 28 C 42 46 24 56 24 76 C 24 98 42 114 64 114 C 86 114 104 98 104 76 "
                        "C 104 56 86 46 86 28 C 86 20 91 15 99 15 C 106 15 112 20 111 29", 8.5)
                + ln(42, 28, 86, 28, 8) + ln(28, 92, 100, 92, 8) + ln(50, 28, 50, 92, 6.5) + ln(64, 28, 64, 92, 6.5) + ln(78, 28, 78, 92, 6.5),
                "blue", bbox=ASTRO))

GEO = (12, 12, 116, 116)


def ring_bar(g):
    Z(g, Shape().disc(64, 64, 48), "orange", bbox=GEO)
    P(g, rr(57, 20, 14, 88, 7), "pearl", sh=False, bbox=GEO, flat=True)


sym("1f7da", "black circle with white vertical bar: a satin orange disc cut by a pearl vertical bar")(ring_bar)
sym("1f7db", "bullet in double circle: two satin orange rings around a solid orange bullet")(
    lambda g: Z(g, Shape().ring(64, 64, 46, 8) + Shape().ring(64, 64, 30, 7) + Shape().disc(64, 64, 12), "orange", bbox=GEO))
sym("1f7f1", "circle with double vertical and horizontal line: a satin orange ring crossed by two vertical bars and one horizontal bar")(
    lambda g: Z(g, Shape().ring(64, 64, 44, 8) + ln(56, 20, 56, 108, 6) + ln(72, 20, 72, 108, 6) + ln(20, 64, 108, 64, 6), "orange", bbox=GEO))
sym("1f7f2", "double circle with double horizontal line: two satin orange rings crossed by two horizontal bars")(
    lambda g: Z(g, Shape().ring(64, 64, 46, 7) + Shape().ring(64, 64, 30, 6) + ln(18.7, 56, 109.3, 56, 6) + ln(18.7, 72, 109.3, 72, 6), "orange", bbox=GEO))
sym("1f7f3", "circled bottom right oblique half black circle: a satin orange ring around a solid half disc on its lower right side")(
    lambda g: Z(g, Shape().ring(64, 64, 46, 7) + Shape().fill(arc(64, 64, 34, -45, 135) + " Z", 1.5), "orange", bbox=GEO))


def half_disc(g, cx, a0):
    d = arc(cx, 64, 46, a0, a0 + 180) + " Z"
    P(g, d, "pearl", sh=False, bbox=GEO)
    Z(g, strk(d, 9), "orange", bbox=GEO)


# centred like the chart and the solid halves 25D6 25D7
sym("1f7f4", "left half white circle: a pearl half disc with a satin orange outline, round side to the left")(lambda g: half_disc(g, 87, 90))
sym("1f7f5", "right half white circle: a pearl half disc with a satin orange outline, round side to the right")(lambda g: half_disc(g, 41, -90))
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
sym("1f7fd", "lower left flattened right triangle: the satin green outline of a low right triangle with its right angle at the lower left")(
    lambda g: Z(g, strk("M 22 62 V 96 H 96.4 Z", 8), "green", bbox=GEO))
sym("1f7fe", "lower right flattened right triangle: the satin green outline of a low right triangle with its right angle at the lower right")(
    lambda g: Z(g, strk("M 106 62 V 96 H 31.6 Z", 8), "green", bbox=GEO))
sym("1f7ff", "rhombus: a satin purple rhombus outline leaning to the right")(
    lambda g: Z(g, strk("M 42.8 34.5 H 105.6 L 84.8 93.5 H 22.4 Z", 9), "purple", bbox=GEO))
