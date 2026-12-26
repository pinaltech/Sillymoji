"""Sillymoji Extended set, wave 7 (Spec 27.2): negative squared letters, circled/squared CJK badges, more arcade sprites, Unicode 17 geomantic
figures and historical asteroid symbols, editorial/control/keycap symbols, religion/weather/astrology, alchemical labware, Linear B, Mayan and
circled numbers.  Outlines for the font-based glyphs come from SIL OFL Noto fonts (extract_fonts3.py -> font_data3.py)."""
import math
from waves.wave1_games import *  # noqa: F401,F403
from waves.wave1_games import INK, text_shape, rr_d, kanji
from waves.wave2_board_astro import Z, ln, strk, pol  # noqa: F401
from waves.wave4_tarot_arcade import sprite  # noqa: F401
from waves.wave5_pictographs import tablet
from waves.wave2_board_astro import badge_line
from waves import hiero
from objlib import *  # noqa: F401,F403
import animals.bird  # noqa: F401
import animals.sea  # noqa: F401
from reg import REG, sym
import symlib
from data import font_data3
from data import wave7_table as T
from data.wave10_table import kanji_grow

symlib.GLYPHS.update(font_data3.GLYPHS)
N = T.name_of

# ------------------------------------------------------------------------------ 1. negative squared letters
for _cp in T.NEG_LETTERS:
    def _nl(g, ch=chr(0x41 + (_cp - 0x1F170))):
        P(g, rr(8, 8, 112, 112, 26), "red", sh=True, bbox=(8, 8, 120, 120), gloss=True, crown=0.55)
        P(g, text_shape(ch, 64, 64, 62, "cap", 2.2), "pearl", sh=False, bbox=(30, 28, 98, 100), gloss=False, flat=True)
    sym(f"{_cp:x}", f"{N(_cp)}: a red rounded square with a bold pearl capital letter, matching the blood-type squares")(_nl)

# ------------------------------------------------------------------------------ 2. circled / squared / tortoise-shell CJK badges
for _cp, _r, _k in T.CJK:
    def _cj(g, cp=_cp, r=_r, k=_k):
        ch = T.cjk_char(cp)
        if k == "circle":
            ball(g, 64, 64, 56, r, sh=False, crown=0.6, **({"shine": False} if r == "gold" else {}))
            kanji(g, ch, 64, 64, 58, "pearl", kanji_grow(ch))
        elif k == "square":
            P(g, rr(8, 8, 112, 112, 26), r, sh=True, bbox=(8, 8, 120, 120), gloss=True, crown=0.55)
            kanji(g, ch, 64, 64, 70, "pearl", kanji_grow(ch))
        else:
            P(g, rr(8, 8, 112, 112, 30), "honey", sh=True, bbox=(8, 8, 120, 120), gloss=True, crown=0.55)
            I(g, Shape().stroke("M 29 28 L 18 39 V 89 L 29 100", 7.5) + Shape().stroke("M 99 28 L 110 39 V 89 L 99 100", 7.5), "#6E3A26")
            kanji(g, ch, 64, 64, 58, "chessb", kanji_grow(ch))
    sym(f"{_cp:x}", f"{N(_cp)}: a {'' + _r + ' ball' if _k == 'circle' else '' + _r + ' rounded square' if _k == 'square' else 'honey tortoise-shell tile with brackets'} carrying the character {T.cjk_char(_cp)}")(_cj)

# ------------------------------------------------------------------------------ 3. more arcade sprites
# Side profile pointing right, as in the code chart: front sight, barrel, trigger, stock dropping at the butt.
RIFLE = ["..........#.", "...#########", "ooo####oooo.", "oooo.##.....", "oooo..#.....", "oo.........."]
# Matte mid values: the steel ramp's white hotspot erased the barrel on white.
RIFLE_METAL = dict(highlight="#8E9AD0", core="#7480BC", falloff="#5A649E", deep="#3C447A", bounce="#9CA8FF")
RIFLE_WOOD = dict(highlight="#C98A50", core="#B97640", falloff="#98592E", deep="#6E3A26", bounce="#C9704E")
for _k, (_n, _r, _f) in enumerate((("left", 0, True), ("up", 3, False), ("right", 0, False), ("down", 1, False))):
    sym(f"{0x1CC65 + _k:x}", f"{_n}-pointing rifle: a chunky pixel-art rifle in side profile, in periwinkle steel and wood blocks")(
        lambda g, r=_r, fl=_f: sprite(g, RIFLE, {"#": RIFLE_METAL, "o": RIFLE_WOOD}, r, fl, cell=10))


def rays(g, inward):
    s = Shape()
    for i in range(8):
        a = i * 45
        r0, r1, w0, w1 = (18, 54, 3, 13) if inward else (22, 56, 13, 3)
        s = s + Shape().fill(rpoly([(64 + r0, 64 - w0 / 2), (64 + r1, 64 - w1 / 2), (64 + r1, 64 + w1 / 2), (64 + r0, 64 + w0 / 2)], 1.4)).tf(R(a, 64, 64))
    Z(g, s, "orange", bbox=(8, 8, 120, 120))


sym("1cc69", "eight rays inward: eight orange rays narrowing towards an open centre")(lambda g: rays(g, True))
sym("1cc6a", "eight rays outward: eight orange rays narrowing outwards from an open centre")(lambda g: rays(g, False))

# ------------------------------------------------------------------------------ 4. geomantic figures & asteroid symbols (Unicode 17.0)
for _i, (_nm, _pat) in enumerate(T.GEO.items()):
    def _geo(g, pat=_pat):
        tablet(g, "plum")
        for row, c in enumerate(pat):
            y = 30 + row * 23
            for x in ((64,) if c == "1" else (44, 84)):
                P(g, circ(x, y, 8), "gold", sh=False, bbox=(x - 8, y - 8, x + 8, y + 8), shine=False)
    sym(f"{0x1CEE0 + _i:x}", f"geomantic figure {_nm}: four rows of gold dots, one or two per row, on a plum rounded tablet")(_geo)


DOVE, DOLPHIN = REG["1f54a"][1], REG["1f42c"][1]
RAMPS["tan"] = dict(highlight="#FFD9A8", core="#F2BE8A", falloff="#D9955E", deep="#BA7342", bounce="#FF8C6B")


def star_(g, x, y, r=8):
    P(g, star_d(x, y, r, 0.45, 5, 1), "yellow", sh=False, bbox=(x - r, y - r, x + r, y + r), gloss=True)


def A_hebe(g):
    P(g, "M 38 30 H 90 C 90 62 76 70 64 70 C 52 70 38 62 38 30 Z", "gold", sh=True, bbox=(38, 30, 90, 70), gloss=True)
    Z(g, ln(64, 70, 64, 96, 7) + ln(46, 100, 82, 100, 8), "gold", bbox=(40, 66, 88, 106))


def A_iris(g):
    Z(g, ln(16, 95, 112, 95, 7), "pearl", bbox=(12, 91, 116, 99), gloss=False)
    for r_, c in ((45, "red"), (35, "yellow"), (25, "teal")):
        Z(g, strk(arc(64, 89, r_, 180, 360), 8), c, bbox=(14, 40, 114, 96))
    star_(g, 64, 81, 13)


def A_flora(g):
    Z(g, ln(64, 66, 64, 108, 6), "green", bbox=(58, 62, 70, 110))
    P(g, "M 64 94 C 80 86 90 88 94 78 C 82 74 70 80 64 94 Z", "green", sh=False, bbox=(64, 74, 94, 94), gloss=True)
    for i in range(5):
        a = math.radians(-90 + i * 72)
        x, y = 64 + 14 * math.cos(a), 46 + 14 * math.sin(a)
        P(g, circ(x, y, 10), "pink", sh=False, bbox=(x - 10, y - 10, x + 10, y + 10), gloss=True)
    P(g, circ(64, 46, 7), "yellow", sh=False, bbox=(57, 39, 71, 53), gloss=True)


def A_metis(g):
    star_(g, 64, 36, 15)
    P(g, "M 20 82 Q 64 44 108 82 Q 64 120 20 82 Z", "pearl", sh=False, bbox=(20, 62, 108, 102), gloss=False)
    ball(g, 64, 82, 14, "teal", sh=False, crown=0.5)
    P(g, circ(64, 82, 6), "plum", sh=False, bbox=(58, 76, 70, 88), flat=True)


def A_parthenope(g):
    star_(g, 64, 29, 14)
    Z(g, strk("M 46 111 C 70 96 86 84 86 70 C 86 58 74 50 64 46 C 54 50 42 58 42 70 C 42 84 58 96 82 111", 9), "teal", bbox=(36, 40, 92, 116), gloss=False)


def A_victoria(g):
    for a, h in ((-64, 40), (64, 40), (0, 42)):
        leaf = f"M 64 66 C {64 - 15} {66 - h * 0.3} {64 - 9} {66 - h * 0.75} 64 {66 - h} C {64 + 9} {66 - h * 0.75} {64 + 15} {66 - h * 0.3} 64 66 Z"
        P(g, Shape().fill(leaf, 1.5).tf(R(a, 64, 66)), "green", sh=False, bbox=(22, 22, 106, 66), gloss=False)
    Z(g, ln(64, 56, 64, 78, 7), "green", bbox=(58, 52, 70, 82))
    star_(g, 64, 89, 29)


def A_egeria(g):
    P(g, "M 64 24 C 80 34 92 34 98 34 C 98 70 88 92 64 104 C 40 92 30 70 30 34 C 36 34 48 34 64 24 Z", "blue", sh=True, bbox=(30, 24, 98, 104), gloss=True)
    star_(g, 64, 62, 16)


def A_irene(g):
    g.xf = (0.72, 0, 0, 0.72, 21.5, 35)
    DOVE(g)
    g.xf = None
    star_(g, 30, 35, 15)


def A_eunomia(g):
    P(g, Shape().fill(heart_d(64, 66, 30)), "red", sh=True, bbox=(30, 36, 98, 100), gloss=True)
    star_(g, 64, 64, 12)


def A_psyche(g):
    star_(g, 58, 31, 14)
    wing = "M 25 104 C 18 76 30 57 55 62 C 68 50 82 43 94 49 C 112 58 110 82 103 104 Z"
    P(g, wing, "purple", sh=True, bbox=(20, 46, 110, 104), gloss=False)
    I(g, "M 30 101 Q 34 80 48 70 M 30 101 Q 58 68 90 58 M 30 101 Q 66 88 98 84", "#3D1C86", w=4, op=0.6, clip=wing)
    for x, y, r, c in ((95, 60, 6.5, "yellow"), (101, 77, 5.5, "yellow"), (97, 93, 4.5, "yellow"), (68, 73, 8, "pink"), (50, 89, 6, "pink")):
        P(g, circ(x, y, r), c, sh=False, bbox=(x - r, y - r, x + r, y + r), gloss=False)


def A_thetis(g):
    g.xf = (0.78, 0, 0, 0.78, 16, 7)
    DOLPHIN(g)
    g.xf = None
    star_(g, 36, 92, 15)


def A_melpomene(g):
    P(g, "M 64 14 L 72 62 H 56 Z", "silver", sh=True, bbox=(56, 14, 72, 62), gloss=True)
    Z(g, ln(44, 65, 84, 65, 9) + ln(64, 68, 64, 81, 8), "gold", bbox=(40, 60, 88, 86))
    star_(g, 64, 101, 15)


def A_fortuna(g):
    star_(g, 64, 29, 14)
    Z(g, Shape().ring(64, 77, 28, 8) + Shape().ring(64, 77, 7, 6) + ln(64, 49, 64, 105, 5) + ln(36, 77, 92, 77, 5) + ln(44, 57, 84, 97, 5) + ln(84, 57, 44, 97, 5),
      "gold", bbox=(32, 45, 96, 109))


def A_proserpina(g):
    ball(g, 64, 70, 30, "red", sh=True, crown=0.5)
    P(g, "M 50 42 L 54 30 L 60 38 L 64 28 L 68 38 L 74 30 L 78 42 Z", "red", sh=False, bbox=(50, 28, 78, 42), gloss=True, r=1)
    star_(g, 64, 72, 16)


def A_bellona(g):
    Z(g, ln(40, 104, 40, 30, 6), "gold", bbox=(36, 26, 44, 108))
    P(g, "M 40 14 L 50 36 H 30 Z", "silver", sh=True, bbox=(30, 14, 50, 36), gloss=True)
    Z(g, strk("M 80 78 C 66 62 98 54 80 40 C 70 30 90 26 90 18", 7), "tan", bbox=(66, 14, 100, 82))
    star_(g, 89, 97, 15)


def A_amphitrite(g):
    shell = ("M 52 106 C 28 100 14 80 16 52 Q 22 66 34 64 Q 34 78 48 76 Q 50 88 64 86 Q 78 88 80 76 Q 94 78 94 64 Q 106 66 112 52 "
             "C 114 80 100 100 76 106 Z")
    P(g, shell, "pink", sh=True, bbox=(14, 52, 114, 106), gloss=False)
    I(g, "M 58 108 L 26 72 M 61 108 L 45 82 M 64 108 L 64 91 M 67 108 L 83 82 M 70 108 L 102 72", "#9C1E63", w=4, op=0.6, clip=shell)
    P(g, rr(46, 102, 36, 11, 5), "pink", sh=True, bbox=(46, 102, 82, 113), gloss=False)
    star_(g, 64, 56, 25)


def A_leukothea(g):
    P(g, "M 48 108 L 54 52 H 74 L 80 108 Z", "pearl", sh=True, bbox=(48, 52, 80, 108), gloss=True)
    P(g, rr(52, 36, 24, 18, 4), "yellow", sh=False, bbox=(52, 36, 76, 54), gloss=True)
    P(g, "M 48 36 L 64 20 L 80 36 Z", "red", sh=False, bbox=(48, 20, 80, 36), gloss=True)
    Z(g, ln(30, 44, 44, 44, 5) + ln(84, 44, 98, 44, 5), "yellow", bbox=(26, 40, 102, 48))


ASTER_FN = [A_hebe, A_iris, A_flora, A_metis, A_parthenope, A_victoria, A_egeria, A_irene, A_eunomia, A_psyche, A_thetis, A_melpomene, A_fortuna,
            A_proserpina, A_bellona, A_amphitrite, A_leukothea]
for _i, _fn in enumerate(ASTER_FN):
    def _as(g, fn=_fn):
        # sh=False: contact shadows stay on the emblem, because a pearl or red one glows on the night blue (spec 12.8)
        P(g, rr(8, 8, 112, 112, 26), "navy", sh=False, bbox=(8, 8, 120, 120), gloss=True, crown=0.5)
        fn(g)
    sym(f"{0x1CEC0 + _i:x}", f"historical asteroid symbol {T.ASTER[_i]}: a small emblem in satin colour on a night-blue rounded tablet")(_as)

def crosshair(frame):
    """Four ticks through a frame. The font's open centre closes to a pinhole at this weight."""
    s = Shape().fill(rr(60.5, 13.5, 7, 43.5, 1)).fill(rr(60.5, 71, 7, 43.5, 1)).fill(rr(13.5, 60.5, 43.5, 7, 1)).fill(rr(71, 60.5, 43.5, 7, 1))
    return s + frame


# ------------------------------------------------------------------------------ 5-8 + Linear B: font-based glyphs
FLAT = (0x1F76C, 0x1F76E, 0x1F771, 0x237E, 0x2042)  # flat signs: no metal or glass hotspot
for _cp, _f, _r, _st, _sz, _gr in T.FONTED:
    if _cp in (0x2316, 0x2607, 0x2608):  # drawn below
        continue

    def _fg(g, cp=_cp, r=_r, st=_st, sz=_sz, gr=_gr):
        if st == "term":
            tablet(g, "plum")
        elif st == "disc":
            hiero.disc(g)
            P(g, text_shape(chr(cp), 64, 64, hiero.disc_size(cp, sz), "box", gr), "plum", sh=False, bbox=(24, 24, 104, 104), gloss=False, flat=True)
            return
        kw = {"shine": False} if cp in FLAT else {}
        Z(g, text_shape(chr(cp), 64, 64, sz, "box", gr), r, bbox=(14, 14, 114, 114), gloss=st == "bare", **kw)
    sym(f"{_cp:x}", f"{N(_cp)}: " + ("a plum stamped sign on a terracotta disc" if _st == "disc" else f"a satin {_r} glyph" + (" on a tablet" if _st == "term" else "")))(_fg)


@sym("2316", f"{N(0x2316)}: a satin red ring crossed by four ticks that stop short of its centre")
def _(g):
    Z(g, crosshair(Shape().ring(64, 64, 29.8, 7.2)), "red", bbox=(14, 14, 114, 114))


def bolt(x, lead=()):
    """The bent arrow that 2607 and 2608 share, elbow at (x, 64), as one mitred 12.8px band. `lead` holds the points before its top end."""
    top = (x + 29, 22.4) if lead else (x + 32.2, 17.8)
    pts, h, sides = [*lead, top, (x, 64), (x + 28, 92)], 3.9, ([], [])
    dirs = [((b[0] - a[0]) / math.dist(a, b), (b[1] - a[1]) / math.dist(a, b)) for a, b in zip(pts, pts[1:])]
    for i, (px, py) in enumerate(pts):
        (ax, ay), (bx, by) = dirs[max(i - 1, 0)], dirs[min(i, len(dirs) - 1)]
        k = h / (1 + ax * bx + ay * by)
        for side, s in zip(sides, (1, -1)):
            side.append((px - s * k * (ay + by), py + s * k * (ax + bx)))
    d = "M " + " L ".join(f"{a:.2f} {b:.2f}" for a, b in sides[0] + sides[1][::-1]) + " Z"
    # head: tip at the origin, shaft running up
    head = "M 0 0 Q 6 -14 19.5 -27.5 V -32.5 Q 10 -28 3.9 -21 H -3.9 Q -10 -28 -19.5 -32.5 V -27.5 Q -6 -14 0 0 Z"
    return Shape().fill(d, 5) + Shape().fill(head, 5).tf(symlib.mm(symlib.T(x + 45, 109), R(-45, 0, 0)))


@sym("2607", f"{N(0x2607)}: a satin gold bolt with one bend, ending in an arrowhead that points to the lower right")
def _(g):
    Z(g, bolt(44.5), "gold", bbox=(14, 14, 114, 114), shine=False)


@sym("2608", f"{N(0x2608)}: a satin blue stem and top bar running into a bent bolt with an arrowhead that points to the lower right")
def _(g):
    Z(g, bolt(64, ((22.4, 109.5), (22.4, 22.4))), "blue", bbox=(14, 14, 114, 114))


# ------------------------------------------------------------------------------ Mayan numerals U+1D2E0-1D2F3


def _mayan_look(n):
    marks = [f"{('one', 'two', 'three', 'four')[k - 1]} {word}{'s' if k > 1 else ''}" for k, word in ((n % 5, "dot"), (n // 5, "bar")) if k]
    return (" over ".join(marks) + " in brick red" if marks else "a brick-red shell glyph") + " on a sand stone tablet"


for _n in range(20):
    def _my(g, n=_n):
        P(g, rr(8, 8, 112, 112, 26), "sand", hem=False, sh=True, bbox=(8, 8, 120, 120), gloss=True, crown=0.5)
        if n == 0:  # chart form: a shell with a sagging lip and three ribs above it
            P(g, ell(64, 64, 46, 32), "brick", sh=False, bbox=(18, 32, 110, 96), gloss=True)
            lip = Shape().stroke("M 20 58 Q 64 94 108 58", 6)
            for x, y in ((43, 70), (64, 75), (85, 70)):
                lip.stroke(f"M {x} 37 L {x} {y}", 6)
            I(g, lip, "#FFF3C9")
            return
        bars, dots = divmod(n, 5)
        rows = (1 if dots else 0) + bars
        h = rows * 24
        y = 64 - h / 2 + 12
        if dots:
            xs = [64 + (i - (dots - 1) / 2) * 24 for i in range(dots)]
            for x in xs:
                P(g, circ(x, y, 9.5), "brick", sh=False, bbox=(x - 10, y - 10, x + 10, y + 10), gloss=True)
            y += 24
        for _ in range(bars):
            P(g, rr(18.5, y - 8, 91, 16, 8), "brick", sh=False, bbox=(18.5, y - 8, 109.5, y + 8), gloss=True)  # as wide as four dots
            y += 24
    sym(f"{0x1D2E0 + _n:x}", _mayan_look(_n))(_my)

# ------------------------------------------------------------------------------ circled & negative circled numbers
# blue like 11-50 (246A-2473, 3251-325F, 32B1-32BF)
for _k, _cp in enumerate(T.CIRCLED_NUM):
    def _cn(g, k=_k):
        ball(g, 64, 64, 56, "blue", sh=False, crown=0.6)
        P(g, badge_line(str(k)), "pearl", sh=False, bbox=(30, 30, 98, 98), gloss=False, flat=True)
    sym(f"{_cp:x}", f"{N(_cp)}: a blue ball with the pearl numeral {_k}")(_cn)
for _k, _cp in enumerate(T.NEG_NUM):
    def _nn(g, k=_k):
        ball(g, 64, 64, 56, "navy", sh=False, crown=0.6)
        P(g, text_shape(str(k), 64, 64, 44 if k < 10 else 36, "cap", 2.4), "pearl", sh=False, bbox=(30, 30, 98, 98), gloss=False, flat=True)
    sym(f"{_cp:x}", f"{N(_cp)}: a navy ball with the pearl numeral {_k}")(_nn)
