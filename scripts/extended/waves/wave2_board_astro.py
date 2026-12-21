"""Sillymoji Extended set, wave 2 (Spec 27.2): remaining game pieces, standalone symbols, astronomy, ARIB map leftovers, recycling types.

Imported at the end of glyphs.py (shares its kit).  Symbols are drawn as satin strokes / plates in one ramp each (Spec 12.7-12.9).
"""
import math
from waves.wave1_games import *  # noqa: F401,F403
from waves.wave1_games import INK, text_shape, rr_d
from objlib import *  # noqa: F401,F403
from reg import sym


def Z(g, shape, ramp, bbox=None, **kw):
    kw.setdefault("sh", False)
    kw.setdefault("gloss", True)
    P(g, shape, ramp, bbox=bbox, **kw)


def ln(x1, y1, x2, y2, w):
    return Shape().line(x1, y1, x2, y2, w)


def strk(d, w):
    return Shape().stroke(d, w)


def pol(pts, r=2.0):
    return Shape().fill(rpoly(pts, r))


# ------------------------------------------------------------------------------ dice  U+2680-2685
PIPS = {1: [(64, 64)], 2: [(40, 40), (88, 88)], 3: [(38, 38), (64, 64), (90, 90)], 4: [(40, 40), (88, 40), (40, 88), (88, 88)],
        5: [(38, 38), (90, 38), (64, 64), (38, 90), (90, 90)], 6: [(40, 36), (88, 36), (40, 64), (88, 64), (40, 92), (88, 92)]}
for _n in range(1, 7):
    def _die(g, n=_n):
        P(g, rr(12, 12, 104, 104, 22), "pearl", hem=True, sh=True, bbox=(12, 12, 116, 116), gloss=True, crown=0.45)
        for x, y in PIPS[n]:
            if n == 1:
                P(g, circ(x, y, 19), "red", sh=False, bbox=(x - 19, y - 19, x + 19, y + 19), gloss=True)
            else:
                P(g, circ(x, y, 10), "plum", sh=False, bbox=(x - 10, y - 10, x + 10, y + 10), gloss=True)
    sym(f"{0x2680 + _n - 1:x}", f"die face {_n}: a plump pearl die seen head-on with {'one big red' if _n == 1 else 'plum-black'} pip{'s' if _n > 1 else ''}, satin shaded from the upper left")(_die)


# ------------------------------------------------------------------------------ draughts  U+26C0-26C3
def crown_d(cx, cy, s):
    return rpoly([(cx - 15 * s, cy + 9 * s), (cx - 17 * s, cy - 9 * s), (cx - 7 * s, cy - 1 * s), (cx, cy - 13 * s), (cx + 7 * s, cy - 1 * s), (cx + 17 * s, cy - 9 * s), (cx + 15 * s, cy + 9 * s)], 2.2 * s)


def draught(g, white, king):
    ramp = "chessw" if white else "chessb"
    ink = "#8F6C3E" if white else "#B9A5DA"
    P(g, circ(64, 68, 50), ramp, hem=white, sh=False, bbox=(14, 18, 114, 118), gloss=False, crown=0.4)   # side thickness
    P(g, circ(64, 60, 50), ramp, hem=white, sh=False, bbox=(14, 10, 114, 110), gloss=True, crown=0.5)
    I(g, Shape().ring(64, 60, 37, 3.4), ink, op=0.55)
    if king:
        P(g, crown_d(64, 62, 1.35), "gold", sh=False, bbox=(40, 40, 88, 80), gloss=True)
    else:
        I(g, Shape().ring(64, 60, 24, 3.0), ink, op=0.45)


for _i, (_w, _k) in enumerate(((True, False), (True, True), (False, False), (False, True))):
    sym(f"{0x26C0 + _i:x}", f"{'white' if _w else 'black'} draughts {'king' if _k else 'man'}: a plump {'ivory' if _w else 'plum-black'} checker disc with a grooved ring{' and a gold crown' if _k else ''}")(
        lambda g, w=_w, k=_k: draught(g, w, k))


# ------------------------------------------------------------------------------ shogi  U+2616-2617
SHOGI = [(64, 8), (94, 26), (106, 112), (22, 112), (34, 26)]


@sym("2616", "white shogi piece: a pale boxwood pentagonal shogi piece with a soft engraved inner outline")
def _(g):
    P(g, rpoly(SHOGI, 7), "sand", hem=True, sh=False, bbox=(22, 8, 106, 112), gloss=True)
    I(g, Shape().stroke(rpoly([(64, 26), (84, 38), (92, 98), (36, 98), (44, 38)], 4), 3.2), "#A8702E", op=0.6)


@sym("2617", "black shogi piece: a dark-stained wooden pentagonal shogi piece with a pale engraved inner outline")
def _(g):
    P(g, rpoly(SHOGI, 7), "wood", sh=False, bbox=(22, 8, 106, 112), gloss=True)
    I(g, Shape().stroke(rpoly([(64, 26), (84, 38), (92, 98), (36, 98), (44, 38)], 4), 3.2), "#F7CE9B", op=0.7)


# ------------------------------------------------------------------------------ music  U+266C-266F
@sym("266c", "beamed sixteenth notes: two purple notes with tilted oval heads and straight stems joined by two thick sloping beams")
def _(g):
    note_head(g, 34, 98)
    note_head(g, 88, 86)
    P(g, rr(42, 28, 9, 72, 4), "purple", sh=False, bbox=(42, 28, 51, 100), gloss=True)
    P(g, rr(96, 16, 9, 72, 4), "purple", sh=False, bbox=(96, 16, 105, 88), gloss=True)
    P(g, "M 42 22 L 105 8 L 105 26 L 42 40 Z", "purple", sh=False, bbox=(42, 8, 105, 40), gloss=True)
    P(g, "M 42 46 L 105 32 L 105 50 L 42 64 Z", "purple", sh=False, bbox=(42, 32, 105, 64), gloss=True)


@sym("266d", "music flat sign: a purple flat accidental with a tall stem and a thick looping bowl")
def _(g):
    Z(g, rr(36, 8, 11, 104, 5) + "", "purple") if False else Z(g, Shape().fill(rr(36, 8, 11, 106, 5)), "purple", bbox=(36, 8, 47, 114))
    Z(g, strk("M 42 108 C 76 94 98 80 94 64 C 90 48 62 50 42 72", 11), "purple", bbox=(34, 44, 102, 112))


@sym("266e", "music natural sign: a purple natural accidental with two offset stems and two sloping bars")
def _(g):
    Z(g, pol([(36, 12), (47, 12), (47, 94), (36, 94)], 3) + pol([(36, 50), (92, 36), (92, 56), (36, 70)], 3) + pol([(36, 82), (92, 68), (92, 88), (36, 102)], 3)
      + pol([(81, 28), (92, 28), (92, 116), (81, 116)], 3), "purple", bbox=(36, 12, 92, 116))


@sym("266f", "music sharp sign: a purple sharp accidental with two upright stems and two thick sloping bars")
def _(g):
    Z(g, pol([(44, 14), (55, 14), (55, 114), (44, 114)], 3) + pol([(75, 8), (86, 8), (86, 108), (75, 108)], 3)
      + pol([(24, 42), (104, 26), (104, 48), (24, 64)], 3) + pol([(24, 80), (104, 64), (104, 86), (24, 102)], 3), "purple", bbox=(24, 8, 104, 114))


# ------------------------------------------------------------------------------ high-demand standalone symbols
@sym("203d", "interrobang: a bold orange question mark and exclamation mark merged on one shared stem and dot")
def _(g):
    Z(g, pol([(52, 10), (76, 10), (69, 84), (59, 84)], 4), "red", bbox=(52, 10, 76, 84))
    Z(g, strk("M 32 38 C 32 6 98 6 98 38 C 98 62 64 58 64 82", 14) + Shape().disc(64, 106, 11), "orange", bbox=(24, 8, 106, 118))


@sym("2318", "place of interest sign: a blue looped-square command symbol made of four corner loops joined by a crossing square")
def _(g):
    s = ln(50, 38, 50, 90, 10) + ln(78, 38, 78, 90, 10) + ln(38, 50, 90, 50, 10) + ln(38, 78, 90, 78, 10)
    for x, y in ((38, 38), (90, 38), (38, 90), (90, 90)):
        s = s + Shape().ring(x, y, 12, 10)
    Z(g, s, "blue", bbox=(21, 21, 107, 107))


@sym("1f6c8", "circled information: a glossy blue ball with a plump pearl lowercase i")
def _(g):
    ball(g, 64, 64, 56, "blue", sh=False, crown=0.6)
    P(g, circ(64, 34, 8.5), "pearl", sh=False, bbox=(55, 25, 73, 43), gloss=False, flat=True)
    P(g, rr(55, 50, 18, 46, 6), "pearl", sh=False, bbox=(55, 50, 73, 96), gloss=False, flat=True)


@sym("1f6c7", "prohibited sign: a thick red ring with a diagonal slash over a soft pearl disc")
def _(g):
    P(g, circ(64, 64, 46), "pearl", sh=False, bbox=(18, 18, 110, 110), gloss=False, op=0.9)
    Z(g, Shape().ring(64, 64, 46, 14) + ln(31, 31, 97, 97, 14), "red", bbox=(10, 10, 118, 118))


# ------------------------------------------------------------------------------ cultural / occult
@sym("2625", "ankh: a plump gold ankh with an oval loop, a long stem and a crossbar")
def _(g):
    Z(g, Shape().stroke(ell(64, 38, 20, 26), 12) + ln(64, 64, 64, 116, 13) + ln(28, 78, 100, 78, 13), "gold", bbox=(22, 6, 106, 122))


@sym("262d", "hammer and sickle: a gold hammer and sickle crossed on a glossy red ball")
def _(g):
    ball(g, 64, 64, 56, "red", sh=False, crown=0.6)
    P(g, strk(arc(60, 72, 28, 120, 340), 8) + ln(38, 88, 30, 106, 10), "gold", sh=False, bbox=(22, 30, 98, 110), gloss=True)
    P(g, ln(46, 104, 84, 44, 9), "yellow", sh=True, bbox=(38, 40, 90, 108), gloss=True)
    P(g, Shape().fill(rr(68, 22, 40, 20, 5)).tf(R(38, 88, 32)), "yellow", sh=True, bbox=(62, 8, 114, 58), gloss=True)


def pentagram(g, ramp, inverted, ring_ramp):
    sgn = 1 if inverted else -1
    pts = [(64 + 38 * math.cos(math.radians(90 * sgn + i * 72)), 66 + 38 * math.sin(math.radians(90 * sgn + i * 72))) for i in range(5)]
    order = [pts[i] for i in (0, 2, 4, 1, 3)]
    Z(g, Shape().ring(64, 64, 50, 9), ring_ramp, bbox=(10, 10, 118, 118))
    Z(g, Shape().stroke(poly_d(order), 9), ramp, bbox=(20, 20, 108, 112))


sym("26e4", "pentagram: a plum-purple five-pointed pentagram drawn in thick satin lines inside a ring")(lambda g: pentagram(g, "purple", False, "purple"))
sym("26e7", "inverted pentagram: a red five-pointed pentagram pointing down drawn in thick satin lines inside a ring")(lambda g: pentagram(g, "red", True, "red"))


@sym("2624", "caduceus: a gold winged staff entwined by two green snakes")
def _(g):
    for sx in (-1, 1):
        wing = f"M {64 + sx * 4} 30 C {64 + sx * 20} 20 {64 + sx * 42} 22 {64 + sx * 56} 34 C {64 + sx * 40} 34 {64 + sx * 30} 38 {64 + sx * 22} 46 C {64 + sx * 36} 44 {64 + sx * 44} 48 {64 + sx * 50} 54 C {64 + sx * 34} 54 {64 + sx * 20} 52 {64 + sx * 4} 48 Z"
        P(g, wing, "gold", sh=False, bbox=(8, 20, 120, 56), gloss=True, r=2)
    Z(g, ln(64, 22, 64, 116, 8), "gold", bbox=(60, 10, 68, 116))
    for sx in (-1, 1):
        Z(g, strk(f"M 64 110 C {64 - sx * 38} 100 {64 - sx * 36} 76 64 70 C {64 + sx * 36} 64 {64 + sx * 34} 48 {64 + sx * 8} 40", 8), "green", bbox=(22, 30, 106, 114))
    P(g, circ(64, 14, 7), "gold", sh=False, bbox=(57, 7, 71, 21), gloss=True)


# ------------------------------------------------------------------------------ gender / pairing  U+26A2-26A5
def venus(cx, cy, r, stem, w=9):
    return Shape().ring(cx, cy, r, w) + ln(cx, cy + r, cx, cy + r + stem, w) + ln(cx - 14, cy + r + stem * 0.55, cx + 14, cy + r + stem * 0.55, w)


def mars(cx, cy, r, ln_, w=9, head=17):
    ux, uy = math.cos(math.radians(-45)), math.sin(math.radians(-45))
    sx, sy = cx + ux * r, cy + uy * r
    tx, ty = cx + ux * (r + ln_), cy + uy * (r + ln_)
    s = Shape().ring(cx, cy, r, w) + ln(sx, sy, tx, ty, w)
    return s + ln(tx, ty, tx - head, ty, w) + ln(tx, ty, tx, ty + head, w)


@sym("26a2", "doubled female sign: two pink venus rings overlapping, each with its own stem and crossbar")
def _(g):
    Z(g, venus(46, 38, 20, 54) + venus(82, 38, 20, 54), "pink", bbox=(15, 15, 113, 117))


@sym("26a3", "doubled male sign: two blue mars rings side by side on a diagonal, each with a parallel arrow to the upper right")
def _(g):
    Z(g, mars(42, 62, 18, 30, 9, 15) + mars(66, 88, 18, 30, 9, 15), "blue", bbox=(20, 20, 112, 110))


@sym("26a4", "male and female sign: a pink venus ring with a stem and cross interlocked with a blue mars ring with an arrow")
def _(g):
    Z(g, venus(42, 44, 20, 46), "pink", bbox=(13, 15, 71, 116))
    Z(g, mars(76, 76, 20, 34, 9, 16), "blue", bbox=(48, 22, 112, 106))


@sym("26a5", "male and female sign: one ring with a blue arrow to the upper right and a pink stem with a crossbar below, in equal halves")
def _(g):
    cx, cy, r = 58, 58, 19
    ux = math.cos(math.radians(-45))
    sx, sy, tx, ty = cx + ux * r, cy - ux * r, cx + ux * (r + 24), cy - ux * (r + 24)
    Z(g, strk(arc(cx, cy, r, 180, 360), 9) + ln(sx, sy, tx, ty, 9) + ln(tx, ty, tx - 15, ty, 9) + ln(tx, ty, tx, ty + 15, 9), "blue", bbox=(36, 22, 98, 60))
    Z(g, strk(arc(cx, cy, r, 0, 180), 9) + ln(cx, cy + r, cx, 114, 9) + ln(44, 98, 72, 98, 9), "pink", bbox=(36, 56, 80, 120))


@sym("20bf", "bitcoin sign: a glossy orange coin ball with a pearl tilted capital B crossed by two short vertical strokes")
def _(g):
    ball(g, 64, 64, 56, "orange", sh=False, crown=0.6)
    b = text_shape("B", 64, 64, 50, "cap", 2.0) + ln(56, 26, 56, 38, 5.5) + ln(72, 26, 72, 38, 5.5) + ln(56, 90, 56, 102, 5.5) + ln(72, 90, 72, 102, 5.5)
    P(g, b.tf(R(14, 64, 64)), "pearl", sh=False, bbox=(36, 20, 92, 108), gloss=False, flat=True)


# ------------------------------------------------------------------------------ astronomy
def cross(cx, cy, hw, w=9):
    return ln(cx - hw, cy, cx + hw, cy, w)


@sym("263f", "mercury: a slate-teal mercury sign with a ring, a crescent of horns above and a cross below")
def _(g):
    Z(g, Shape().ring(64, 52, 20, 9) + strk("M 42 14 C 46 34 82 34 86 14", 9) + ln(64, 72, 64, 116, 9) + cross(64, 96, 16), "teal", bbox=(32, 6, 96, 120))


@sym("2641", "earth: a green globe ring with a cross on top")
def _(g):
    Z(g, Shape().ring(64, 78, 34, 10) + ln(64, 44, 64, 10, 10) + cross(64, 24, 14, 10), "green", bbox=(18, 4, 110, 118))


@sym("2643", "jupiter: an orange jupiter sign with a curled arc sweeping into a long bar crossed by a stem")
def _(g):
    Z(g, strk("M 28 36 C 28 10 68 10 68 42 C 68 58 46 70 24 80 L 100 80", 10) + ln(82, 46, 82, 116, 10), "orange", bbox=(18, 6, 108, 122))


@sym("2644", "saturn: a brown saturn sign with a crossed stem and a looping bowl ending in a hook")
def _(g):
    Z(g, ln(48, 12, 48, 64, 10) + cross(48, 28, 16, 10) + strk("M 48 56 C 72 40 100 54 90 78 C 86 90 76 100 84 114", 10), "brown", bbox=(30, 6, 104, 122))


@sym("2645", "uranus: a teal uranus sign with two arrowed uprights joined by a bar, a stem and a dotted ring below")
def _(g):
    s = ln(34, 18, 34, 66, 9) + ln(94, 18, 94, 66, 9) + ln(34, 44, 94, 44, 9) + ln(64, 44, 64, 78, 9) + Shape().ring(64, 92, 14, 9)
    for x in (34, 94):
        s = s + strk(f"M {x - 9} 28 L {x} 14 L {x + 9} 28", 8)
    Z(g, s, "teal", bbox=(20, 6, 108, 120))
    P(g, circ(64, 92, 5), "teal", sh=False, bbox=(59, 87, 69, 97), gloss=False)


@sym("2646", "neptune: a blue trident sign with a curved cup, three arrowed tines, a stem and a crossbar")
def _(g):
    s = strk("M 30 26 C 30 76 98 76 98 26", 9) + ln(64, 14, 64, 116, 9) + cross(64, 92, 16)
    for x, y in ((30, 28), (98, 28), (64, 14)):
        s = s + strk(f"M {x - 10} {y + 12} L {x} {y - 2} L {x + 10} {y + 12}", 8)
    Z(g, s, "blue", bbox=(16, 8, 112, 120))


@sym("2647", "pluto: a purple pluto sign with a ring held in an upturned bowl above a stem and a cross")
def _(g):
    Z(g, Shape().ring(64, 38, 13, 9) + strk("M 34 26 C 34 74 94 74 94 26", 9) + ln(64, 74, 64, 116, 9) + cross(64, 98, 16), "purple", bbox=(26, 14, 102, 122))


@sym("263c", "white sun with rays: a gold sun drawn as a thick ring around a pale centre with twelve rounded rays")
def _(g):
    P(g, circ(64, 64, 24), "cream", sh=False, bbox=(40, 40, 88, 88), gloss=False)
    s = Shape().ring(64, 64, 25, 9)
    for i in range(12):
        a = math.radians(i * 30)
        s = s + ln(64 + 39 * math.cos(a), 64 + 39 * math.sin(a), 64 + 53 * math.cos(a), 64 + 53 * math.sin(a), 8.5)
    Z(g, s, "yellow", bbox=(6, 6, 122, 122))


def crescent_d(cx, cy, R_, cx2, r2, left=True):
    d = abs(cx2 - cx)
    a = (R_ * R_ - r2 * r2 + d * d) / (2 * d)
    h = math.sqrt(R_ * R_ - a * a)
    sx = -1 if cx2 < cx else 1
    px = cx + sx * a
    top, bot = (px, cy - h), (px, cy + h)
    # outer arc the long way round the side opposite the bite, inner arc back along the bite
    if sx > 0:   # bite on the right -> crescent opens right (first quarter)
        return f"M {top[0]:.2f} {top[1]:.2f} A {R_} {R_} 0 1 0 {bot[0]:.2f} {bot[1]:.2f} A {r2} {r2} 0 0 1 {top[0]:.2f} {top[1]:.2f} Z"
    return f"M {top[0]:.2f} {top[1]:.2f} A {R_} {R_} 0 1 1 {bot[0]:.2f} {bot[1]:.2f} A {r2} {r2} 0 0 0 {top[0]:.2f} {top[1]:.2f} Z"


@sym("263d", "first quarter moon: a plump golden crescent bulging to the left with soft satin shading")
def _(g):
    P(g, crescent_d(60, 64, 52, 90, 44), "yellow", sh=False, bbox=(8, 12, 80, 116), gloss=True, crown=0.6)


@sym("263e", "last quarter moon: a plump golden crescent bulging to the right with soft satin shading")
def _(g):
    P(g, crescent_d(68, 64, 52, 38, 44), "yellow", sh=False, bbox=(48, 12, 120, 116), gloss=True, crown=0.6)


# ------------------------------------------------------------------------------ ARIB map & road leftovers
@sym("26d0", "car sliding: a small red car tilted on a road with two curving slate skid marks behind it")
def _(g):
    Z(g, strk("M 10 96 C 30 84 40 112 66 100", 6) + strk("M 10 112 C 30 100 40 124 66 116", 6), "slate", bbox=(6, 82, 70, 122), op=0.8)
    g.xf = R(-14, 76, 62)
    P(g, "M 30 74 C 30 62 38 56 46 54 L 58 40 C 62 36 66 36 70 36 L 92 36 C 100 36 104 40 108 48 L 114 56 C 120 58 122 66 122 74 L 122 78 L 30 78 Z", "red", sh=True, bbox=(30, 36, 122, 78), gloss=True, r=3)
    P(g, "M 62 44 L 70 44 L 70 56 L 52 56 Z", "glass", sh=False, bbox=(52, 44, 70, 56), gloss=False, flat=True)
    P(g, "M 78 44 L 92 44 C 96 44 98 46 100 56 L 78 56 Z", "glass", sh=False, bbox=(78, 44, 100, 56), gloss=False, flat=True)
    for x in (52, 102):
        P(g, circ(x, 80, 11), "plum", sh=True, bbox=(x - 11, 69, x + 11, 91), gloss=True)
        P(g, circ(x, 80, 4.5), "silver", sh=False, bbox=(x - 5, 75, x + 5, 85), gloss=False, flat=True)
    g.xf = None


@sym("26e8", "black cross on shield: a deep blue heraldic shield with a plump pearl cross for first aid")
def _(g):
    P(g, "M 64 8 C 84 18 100 20 112 20 C 112 70 98 100 64 120 C 30 100 16 70 16 20 C 28 20 44 18 64 8 Z", "blue", sh=False, bbox=(16, 8, 112, 120), gloss=True, r=2)
    P(g, Shape().fill(rr(54, 32, 20, 64, 5)).fill(rr(34, 52, 60, 20, 5)), "pearl", sh=False, bbox=(34, 32, 94, 96), gloss=False, flat=True)


def tier(g, cx, y, wall_w, wall_h, roof_w, roof_h):
    P(g, rr(cx - wall_w, y, 2 * wall_w, wall_h, 2), "pearl", hem=True, sh=True, bbox=(cx - wall_w, y, cx + wall_w, y + wall_h), gloss=False)
    yr = y - roof_h + 4
    P(g, rpoly([(cx - roof_w - 8, yr + roof_h - 8), (cx - roof_w * 0.5, yr), (cx + roof_w * 0.5, yr), (cx + roof_w + 8, yr + roof_h - 8), (cx + roof_w, yr + roof_h), (cx - roof_w, yr + roof_h)], 2.5),
      "slate", sh=True, bbox=(cx - roof_w - 8, yr, cx + roof_w + 8, yr + roof_h), gloss=True)


@sym("26eb", "castle: a Japanese castle keep with a stone base, three white tiers and three slate-blue sweeping tiled roofs")
def _(g):
    P(g, "M 14 118 L 24 94 H 104 L 114 118 Z", "rock", sh=False, bbox=(14, 94, 114, 118), gloss=True)
    tier(g, 64, 74, 36, 20, 46, 12)
    tier(g, 64, 50, 26, 18, 36, 11)
    tier(g, 64, 28, 17, 14, 26, 10)
    for x in (48, 80):
        I(g, rr(x - 4, 80, 8, 10, 2), "#5C678F", op=0.7)
    I(g, rr(60, 56, 8, 8, 2), "#5C678F", op=0.7)


@sym("26ec", "historic site: weathered sand-stone temple ruins with a lintel, a pediment, two standing columns and one broken column")
def _(g):
    P(g, rr(12, 100, 104, 14, 4), "rock", sh=True, bbox=(12, 100, 116, 114), gloss=True)
    for x in (24, 54, 84):
        P(g, rr(x, 40, 20, 62, 4), "sand", sh=True, bbox=(x, 40, x + 20, 102), gloss=True)
    P(g, rr(14, 28, 100, 14, 4), "sand", sh=True, bbox=(14, 28, 114, 42), gloss=True)
    P(g, "M 64 4 L 118 28 H 10 Z", "sand", sh=True, bbox=(10, 4, 118, 28), gloss=True, r=2)
    P(g, circ(64, 21, 4), "rock", sh=False, bbox=(60, 17, 68, 25), flat=True)


@sym("26ef", "map symbol for lighthouse: a red-and-white striped lighthouse tower with a gold lamp room and light beams on both sides")
def _(g):
    for sx in (-1, 1):
        Z(g, ln(64 + sx * 22, 24, 64 + sx * 50, 14, 6) + ln(64 + sx * 22, 34, 64 + sx * 54, 34, 6) + ln(64 + sx * 22, 44, 64 + sx * 50, 54, 6), "yellow", bbox=(8, 8, 120, 62), op=0.9)
    body = "M 44 112 L 52 46 H 76 L 84 112 Z"
    P(g, body, "pearl", hem=True, sh=True, bbox=(44, 46, 84, 112), gloss=True)
    for y0, y1 in ((52, 64), (76, 90), (100, 112)):
        P(g, body, "red", sh=False, bbox=(44, 46, 84, 112), gloss=False, flat=True, clip=f"M 20 {y0} H 108 V {y1} H 20 Z")
    P(g, rr(50, 28, 28, 20, 4), "gold", sh=True, bbox=(50, 28, 78, 48), gloss=True)
    P(g, "M 46 28 L 64 10 L 82 28 Z", "red", sh=True, bbox=(46, 10, 82, 28), gloss=True, r=2)
    P(g, rr(36, 108, 56, 10, 4), "rock", sh=False, bbox=(36, 108, 92, 118), gloss=True)


def gear_d(cx, cy, Ro, Ri, n, r=2.0):
    pts = []
    step = 2 * math.pi / n
    for i in range(n):
        a = i * step - math.pi / 2
        for da, rad in ((-0.30, Ri), (-0.17, Ro), (0.17, Ro), (0.30, Ri)):
            pts.append((cx + rad * math.cos(a + da * step * 1.0), cy + rad * math.sin(a + da * step * 1.0)))
    return rpoly(pts, r)


@sym("26ed", "gear without hub: a solid steel gear with eight square teeth and a soft satin face, no centre hole")
def _(g):
    P(g, gear_d(64, 64, 54, 40, 8), "steel", hem=True, sh=False, bbox=(10, 10, 118, 118), gloss=True, crown=0.6)
    I(g, Shape().ring(64, 64, 24, 3.2), "#5C678F", op=0.35)


@sym("26ee", "gear with handles: a steel gear with a hub and two red crank handles ending in round knobs")
def _(g):
    for a in (-45, 135):
        x, y = 64 + 52 * math.cos(math.radians(a)), 64 + 52 * math.sin(math.radians(a))
    P(g, ln(30, 98, 98, 30, 13), "red", sh=False, bbox=(20, 20, 108, 108), gloss=True)
    P(g, gear_d(64, 64, 40, 30, 8), "steel", hem=True, sh=True, bbox=(24, 24, 104, 104), gloss=True)
    P(g, circ(64, 64, 11), "plum", sh=False, bbox=(53, 53, 75, 75), gloss=True)
    for x, y in ((28, 100), (100, 28)):
        P(g, circ(x, y, 12), "red", sh=True, bbox=(x - 12, y - 12, x + 12, y + 12), gloss=True)


# ------------------------------------------------------------------------------ plastic recycling  U+2673-2679
def recycle(g, n):
    A, B, C = (64, 10), (118, 106), (10, 106)
    V = (A, B, C)
    for i in range(3):
        p, q, r_ = V[i], V[(i + 1) % 3], V[(i + 2) % 3]
        m0 = ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)
        ex, ey = q[0] - p[0], q[1] - p[1]
        L1 = math.hypot(ex, ey)
        fx, fy = r_[0] - q[0], r_[1] - q[1]
        L2 = math.hypot(fx, fy)
        ux, uy = fx / L2, fy / L2
        # arrow body: mid of side p-q -> corner q -> along q-r up to 30% (head follows)
        t_end = 0.34
        e = (q[0] + fx * t_end, q[1] + fy * t_end)
        body = f"M {m0[0]:.2f} {m0[1]:.2f} L {q[0]:.2f} {q[1]:.2f} L {e[0]:.2f} {e[1]:.2f}"
        Z(g, strk(body, 12), "green", bbox=(6, 6, 122, 118))
        hl, hw = 17, 14
        tip = (e[0] + ux * hl, e[1] + uy * hl)
        nx, ny = -uy, ux
        Z(g, pol([tip, (e[0] + nx * hw, e[1] + ny * hw), (e[0] - nx * hw, e[1] - ny * hw)], 2.0), "green", bbox=(6, 6, 122, 118))
    P(g, text_shape(str(n), 64, 76, 30, "cap", 1.6), "plum", sh=False, bbox=(50, 58, 78, 94), gloss=False, flat=True)


for _n in range(1, 8):
    sym(f"{0x2672 + _n:x}", f"plastic recycling symbol {_n}: a triangle of three green chasing arrows around a plum numeral {_n}")(lambda g, n=_n: recycle(g, n))
