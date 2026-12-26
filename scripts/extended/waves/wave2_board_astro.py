"""Sillymoji Extended set, wave 2 (Spec 27.2): remaining game pieces, standalone symbols, astronomy, ARIB map leftovers, recycling types.

Imported at the end of glyphs.py (shares its kit).  Symbols are drawn as satin strokes / plates in one ramp each (Spec 12.7-12.9).
"""
import math
from waves.wave1_games import *  # noqa: F401,F403
from waves.wave1_games import INK, text_shape, rr_d
from objlib import *  # noqa: F401,F403
from reg import sym
from travel.ground import sedan, sedan_lower
from travel.build import courses


# Signs whose lower corners turn too dark for #1E1F22 inside their own box (spec 27.2). The musical signs share one frame, so the block keeps one colour.
WIDE = {"26e1", "303e", "2bf0", "1f66a", "1f668", "1f757", "22c8", "1f739", "1f674", "1f749", "1f676", *(f"{c:x}" for c in range(0x2160, 0x2189))}


def Z(g, shape, ramp, bbox=None, **kw):
    if ramp in ("purple", "blue") and (g.stem in WIDE or g.stem.startswith("1d1")):
        bbox = (0, 0, 140, 140)
    kw.setdefault("sh", False)
    kw.setdefault("gloss", True)
    P(g, shape, ramp, bbox=bbox, **kw)


def ln(x1, y1, x2, y2, w):
    return Shape().line(x1, y1, x2, y2, w)


BADGE_SIZE = {"digit": 50, "digits": 44, "upper": 52, "lower": 52}


def badge_line(t, k=1.0):
    """Badge lettering at one size per series; lower-case letters share a baseline instead of being centred one by one."""
    kind = ("digit" if len(t) == 1 else "digits") if t.isdigit() else "lower" if t.islower() else "upper"
    sh = Shape().glyphs(t, 64, 64, BADGE_SIZE[kind] * k, mode="cap", grow=1.8)
    if kind == "lower":
        base = 64 + BADGE_SIZE[kind] * k * 0.75 / 2  # x-height letters end up centred
        ys = path_bbox(GLYPHS[t][1])
        sc = BADGE_SIZE[kind] * k / 712
        sh = sh.tf(T(0, base + sc * (ys[1] + ys[3]) / 2 - 64))
    return sh


def strk(d, w):
    return Shape().stroke(d, w)


def pol(pts, r=2.0):
    return Shape().fill(rpoly(pts, r))


# ------------------------------------------------------------------------------ dice  U+2680-2685
PIPS = {1: [(64, 64)], 2: [(38, 38), (90, 90)], 3: [(38, 38), (64, 64), (90, 90)], 4: [(38, 38), (90, 38), (38, 90), (90, 90)],
        5: [(38, 38), (90, 38), (64, 64), (38, 90), (90, 90)], 6: [(38, 38), (90, 38), (38, 64), (90, 64), (38, 90), (90, 90)]}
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
    ramp, hem = ("chessw", True) if white else ("plum", "#9C8CC4")
    ink = "#8F6C3E" if white else "#B9A5DA"
    side = Shape().fill(arc(64, 60, 50, 180, 360) + " " + arc(64, 68, 50, 0, 180).replace("M", "L", 1) + " Z")
    P(g, side, ramp, hem=hem, sh=False, bbox=(14, 18, 114, 118), gloss=False, crown=0.4)
    if not white:
        dark_rim(g, side)
    P(g, circ(64, 60, 50), ramp, hem=hem, sh=False, bbox=(14, 10, 114, 110), gloss=True, crown=0.5)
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


def shogi_turned(g, ramp, ink, op, hem=False):
    """2616/2617 point down; the gradients stay lit from the upper left."""
    turn = lambda pts: [(128 - x, 128 - y) for x, y in pts]
    P(g, rpoly(turn(SHOGI), 7), ramp, hem=hem, sh=False, bbox=(22, 16, 106, 120), gloss=True)
    I(g, Shape().stroke(rpoly(turn([(64, 26), (84, 38), (92, 98), (36, 98), (44, 38)]), 4), 3.2), ink, op=op)


sym("26c9", "turned white shogi piece: a pale boxwood pentagonal shogi piece pointing down with a soft engraved inner outline")(
    lambda g: shogi_turned(g, "sand", "#A8702E", 0.6, hem=True))
sym("26ca", "turned black shogi piece: a dark-stained wooden pentagonal shogi piece pointing down with a pale engraved inner outline")(
    lambda g: shogi_turned(g, "wood", "#F7CE9B", 0.7))


# ------------------------------------------------------------------------------ music  U+266C-266F
@sym("266c", "beamed sixteenth notes: two purple notes with tilted oval heads and straight stems joined by two thick sloping beams")
def _(g):
    beamed_stems(g, [rpoly([(42, y), (105, y - 14), (105, y + 3), (42, y + 17)], 2) for y in (22, 47)], 99)
    note_head(g, 38, 100)
    note_head(g, 92, 88)


@sym("266d", "music flat sign: a purple flat accidental with a tall stem and a thick looping bowl")
def _(g):
    Z(g, pol([(33, 8), (44, 8), (44, 113), (33, 113)], [5, 5, 0.1, 0.1]) + strk("M 38.5 113 C 74 98 97 83 93 65 C 89 47 60 50 39.5 74", 11), "purple", bbox=(33, 8, 99, 119), gloss=False)


@sym("266e", "music natural sign: a purple natural accidental with two offset stems and two sloping bars")
def _(g):
    Z(g, pol([(36, 12), (47, 12), (47, 100), (36, 102.7)], [3, 3, 0.5, 3]) + pol([(39, 50), (89, 37.5), (89, 57.5), (39, 70)], 0.5) + pol([(39, 82), (89, 69.5), (89, 89.5), (39, 102)], 0.3)
      + pol([(81, 28), (92, 28), (92, 116), (81, 116)], 3), "purple", bbox=(36, 12, 92, 116), gloss=False)


@sym("266f", "music sharp sign: a purple sharp accidental with two upright stems and two thick sloping bars")
def _(g):
    Z(g, pol([(44, 14), (55, 14), (55, 114), (44, 114)], 3) + pol([(75, 8), (86, 8), (86, 108), (75, 108)], 3)
      + pol([(24, 42), (104, 26), (104, 48), (24, 64)], 3) + pol([(24, 80), (104, 64), (104, 86), (24, 102)], 3), "purple", bbox=(24, 8, 104, 114), gloss=False)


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


@sym("1f6c8", "circled information: a blue ball with a plump pearl lowercase i")
def _(g):
    ball(g, 64, 64, 56, "blue", sh=False, crown=0.6)
    P(g, circ(64, 34, 8.5), "pearl", sh=False, bbox=(55, 25, 73, 43), gloss=False, flat=True)
    P(g, rr(55, 50, 18, 46, 6), "pearl", sh=False, bbox=(55, 50, 73, 96), gloss=False, flat=True)


@sym("1f6c7", "prohibited sign: a thick red ring with a diagonal slash over a soft pearl disc")
def _(g):
    # the proportions of 1f6ab; the slash ends under the ring
    P(g, circ(64, 64, 51), "pearl", sh=False, bbox=(18, 18, 110, 110), gloss=False)
    Z(g, Shape().ring(64, 64, 48, 11.5) + ln(30.1, 30.1, 97.9, 97.9, 11.5), "red", bbox=(10, 10, 118, 118))


# ------------------------------------------------------------------------------ cultural / occult
@sym("2625", "ankh: a plump gold ankh, its teardrop loop resting on a crossbar with flared arms above a flared stem")
def _(g):
    loop = strk("M 64 70 C 52 60 39 48 39 32 C 39 18 49 11 64 11 C 79 11 89 18 89 32 C 89 48 76 60 64 70 Z", 12)
    bar = pol([(20, 63), (57, 68), (71, 68), (108, 63), (108, 89), (71, 83), (57, 83), (20, 89)], 4)
    stem = pol([(56, 76), (72, 76), (77, 119), (51, 119)], 4)
    Z(g, loop + bar + stem, "gold", bbox=(20, 5, 108, 119))


@sym("262d", "hammer and sickle: a gold hammer and sickle crossed on a red ball")
def _(g):
    ball(g, 64, 64, 56, "red", sh=False, crown=0.6)
    blade = "M 58 22 C 88 22 104 44 98 66 C 92 90 62 98 40 84 L 45 76 C 62 84 80 76 84 60 C 88 44 78 30 58 22 Z"
    P(g, Shape().fill(blade, 1.5) + ln(43, 80, 28, 96, 11), "gold", sh=False, bbox=(22, 22, 100, 102), gloss=False)
    P(g, ln(48, 48, 94, 97, 10), "yellow", sh=True, bbox=(40, 40, 100, 102), gloss=False)
    P(g, Shape().fill(rr(27, 32, 38, 20, 4)).tf(R(-43, 46, 42)), "yellow", sh=True, bbox=(28, 24, 64, 60), gloss=False)


def pentagram(g, ramp, inverted):
    sgn = 1 if inverted else -1
    cy = 59 if inverted else 69
    pts = [(64 + 53 * math.cos(math.radians(90 * sgn + i * 72)), cy + 53 * math.sin(math.radians(90 * sgn + i * 72))) for i in range(5)]
    order = [pts[i] for i in (0, 2, 4, 1, 3)]
    Z(g, Shape().stroke(poly_d(order), 10), ramp, bbox=(8, 8, 120, 120))


sym("26e4", "pentagram: a plum-purple five-pointed pentagram pointing up, drawn in thick satin lines")(lambda g: pentagram(g, "purple", False))
sym("26e7", "inverted pentagram: a purple five-pointed pentagram pointing down, drawn in thick satin lines")(lambda g: pentagram(g, "purple", True))


@sym("2624", "caduceus: a gold winged staff entwined by two green snakes whose heads face each other under the wings")
def _(g):
    for sx in (-1, 1):
        wing = f"M {64 + sx * 4} 24 C {64 + sx * 20} 12 {64 + sx * 42} 12 {64 + sx * 57} 23 C {64 + sx * 42} 24 {64 + sx * 32} 27 {64 + sx * 24} 34 C {64 + sx * 36} 32 {64 + sx * 44} 35 {64 + sx * 50} 41 C {64 + sx * 34} 41 {64 + sx * 20} 40 {64 + sx * 4} 38 Z"
        P(g, wing, "gold", sh=False, bbox=(7, 12, 121, 42), gloss=True, r=2)
    Z(g, ln(64, 16, 64, 118, 8), "gold", bbox=(60, 12, 68, 122))
    P(g, circ(64, 12, 7.5), "gold", sh=False, bbox=(56, 4, 72, 20), gloss=True)

    def x(sx, v):
        return 64 + sx * v

    def body(sx):
        return (strk(f"M {x(sx, -17)} 50 C {x(sx, -36)} 50 {x(sx, -34)} 67 {x(sx, 0)} 76 C {x(sx, 31)} 84 {x(sx, 29)} 96 {x(sx, 0)} 101", 9)
                + strk(f"M {x(sx, 0)} 101 C {x(sx, -10)} 103.5 {x(sx, -13)} 108 {x(sx, -9)} 113", 6))
    for sx in (-1, 1):
        P(g, body(sx), "green", sh=True, bbox=(36, 45, 92, 116), gloss=False)
    # the left snake passes in front at the upper crossing, the right one at the lower
    P(g, strk("M 55 73 Q 64 76 73 79", 9), "green", sh=True, bbox=(36, 45, 92, 116), gloss=False)
    P(g, strk("M 73 97.5 Q 67 100 56 102", 9), "green", sh=True, bbox=(36, 45, 92, 116), gloss=False)
    for sx in (-1, 1):
        head = (f"M {x(sx, -26)} 50 C {x(sx, -26)} 42 {x(sx, -17)} 41 {x(sx, -12)} 44 L {x(sx, -4)} 49 C {x(sx, -2)} 51 {x(sx, -3)} 53 {x(sx, -6)} 53.5 "
                f"L {x(sx, -15)} 56 C {x(sx, -21)} 58 {x(sx, -26)} 55 {x(sx, -26)} 50 Z")
        P(g, head, "green", sh=True, bbox=(38, 42, 90, 58), gloss=False)
        I(g, Shape().disc(x(sx, -15), 48, 2.2), "#3B1A2E")


# ------------------------------------------------------------------------------ gender / pairing  U+26A2-26A5
def venus(cx, cy, r, stem, w=9, bar=14):
    return Shape().ring(cx, cy, r, w) + ln(cx, cy + r, cx, cy + r + stem, w) + ln(cx - bar, cy + r + stem * 0.55, cx + bar, cy + r + stem * 0.55, w)


def mars(cx, cy, r, ln_, w=9, head=17):
    ux, uy = math.cos(math.radians(-45)), math.sin(math.radians(-45))
    sx, sy = cx + ux * r, cy + uy * r
    tx, ty = cx + ux * (r + ln_), cy + uy * (r + ln_)
    s = Shape().ring(cx, cy, r, w) + ln(sx, sy, tx, ty, w)
    return s + ln(tx, ty, tx - head, ty, w) + ln(tx, ty, tx, ty + head, w)


@sym("26a2", "doubled female sign: two pink venus rings overlapping, each with its own stem and crossbar")
def _(g):
    Z(g, venus(46, 38, 20, 54, bar=10) + venus(82, 38, 20, 54, bar=10), "pink", bbox=(15, 15, 113, 117))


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


@sym("20bf", "bitcoin sign: a glossy orange coin ball with a pearl tilted capital B crossed by two short vertical strokes, inside a thin pearl ring")
def _(g):
    ball(g, 64, 64, 56, "orange", sh=False, crown=0.6)
    Z(g, Shape().ring(64, 64, 47, 3.2), "pearl", bbox=(14, 14, 114, 114), op=0.5)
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


@sym("2647", "pluto: the purple PL monogram, a P standing on the baseline bar of an L")
def _(g):
    Z(g, ln(36.5, 15.5, 36.5, 111.5, 10) + strk("M 36.5 15.5 H 66 C 102 15.5 102 69 66 69 H 36.5", 10) + ln(36.5, 111.5, 95.5, 111.5, 10), "purple", bbox=(31, 10, 101, 117))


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


def moon(g, right):
    # r rounds the horn tips and grows the outline by the same amount, so the radii are inset by it
    d = crescent_d(49.5, 64, 49.5, 19.5, 46.5) if right else crescent_d(78.5, 64, 49.5, 108.5, 46.5)
    P(g, d, "yellow", r=5, sh=False, bbox=(26, 12, 102, 116), gloss=True, crown=0.6)
    for cx, cy, r in ((38, 72, 6), (50, 97, 4.5), (42, 47, 4)):  # the craters of 1f319
        I(g, circ(128 - cx if right else cx, cy, r), "#E8782A", op=0.22)


@sym("263d", "first quarter moon: a plump golden crescent bulging to the right with rounded horns and three soft craters")
def _(g):
    moon(g, True)


@sym("263e", "last quarter moon: a plump golden crescent bulging to the left with rounded horns and three soft craters")
def _(g):
    moon(g, False)


# ------------------------------------------------------------------------------ ARIB map & road leftovers
def wheel(g, x, y, r=12):
    P(g, circ(x, y, r), "slate", sh=True, bbox=(x - r, y - r, x + r, y + r))
    P(g, circ(x, y, r * 0.56), "steel", sh=False, bbox=(x - r, y - r, x + r, y + r))
    I(g, Shape().disc(x, y, r * 0.17), "#5C678F")


def side_car(g, ramp):
    sedan_lower(g, sedan(g, ramp))


@sym("26d0", "car sliding: a small red two-door car in side view thrown into a tilt with two curving skid marks trailing from its tyres")
def _(g):
    Z(g, strk("M 51 87.3 L 45 88 C 28 90 38 106 10 104", 7) + strk("M 96.5 70 L 95 76 C 88 104 68 92 62 104 C 58 114 48 116 34 116", 7), "rock", bbox=(6, 72, 100, 120))
    g.xf = mm(mm(T(9, -14), R(-14, 64, 76)), S(-0.86, 0.86, 64, 76))
    side_car(g, "red")
    g.xf = None


@sym("26e8", "black cross on shield: a deep blue heraldic shield with a plump pearl cross for first aid")
def _(g):
    P(g, "M 64 8 C 84 18 100 20 112 20 C 112 70 98 100 64 120 C 30 100 16 70 16 20 C 28 20 44 18 64 8 Z", "blue", sh=False, bbox=(16, 8, 112, 120), gloss=True, r=2)
    P(g, Shape().fill(rr(54, 32, 20, 64, 5)).fill(rr(34, 52, 60, 20, 5)), "pearl", sh=False, bbox=(34, 32, 94, 96), gloss=False, flat=True)


def roof_ribs(g, roof, ridge, y0, y1, n, color, op):
    """Tile ribs that fan out from the ridge like the roofs of 1f3ef. `roof(grow)` gives the outline: rounding (r=2) makes
    the poured roof 1px larger than its path, so the clip grows with it and the ribs end flush."""
    d = []
    for k in range(1, n + 1):
        t = 2 * k / (n + 1) - 1
        x = 64 + t * ridge
        d.append(f"M {x:.2f} {y0 - 3} Q {x + t * 3:.2f} {(y0 + y1) / 2:.2f} {x + t * 13:.2f} {y1 + 2}")
    I(g, " ".join(d), color, w=1.4, op=op, clip=roof(1))


def tier(g, y, wall_w, wall_h, eave, ridge, ribs, under):
    P(g, rr(64 - wall_w, y, 2 * wall_w, wall_h, 2), "pearl", hem=True, shadow=under, bbox=(64 - wall_w, y, 64 + wall_w, y + wall_h))
    yb, yt = y + 6, y - 12
    k = eave - ridge

    def roof(a=0):
        return (f"M {64 - eave} {yb + a} Q {64 - ridge - k * 0.35} {yb - 2} {64 - ridge} {yt - a} H {64 + ridge} "
                f"Q {64 + ridge + k * 0.35} {yb - 2} {64 + eave} {yb + a} Q 64 {yb - 8 + a} {64 - eave} {yb + a} Z")

    P(g, roof(), "slate", r=2, bbox=(64 - eave, yt, 64 + eave, yb))
    roof_ribs(g, roof, ridge, yt, yb, ribs, RAMPS["slate"]["deep"], 0.4)


@sym("26eb", "castle: a Japanese castle keep with a sloped base of stone blocks, three white tiers, a row of three windows and three ribbed slate roofs with upswept eaves and two gold finials")
def _(g):
    base = rpoly([(24, 92), (104, 92), (116, 118), (12, 118)], 4)
    P(g, base, "rock", bbox=(12, 92, 116, 118))
    # the box ends short of the right foot, or the bottom course gets a sliver of a stone there
    courses(g, base, (14, 96, 113, 118), 7.5, 20, "#3C3258", w=1.5, op=0.4)
    tier(g, 76, 36, 20, 54, 30, 9, RAMPS["rock"]["deep"])
    tier(g, 50, 27, 18, 43, 21, 7, RAMPS["slate"]["deep"])
    tier(g, 27, 18, 14, 31, 12, 5, RAMPS["slate"]["deep"])
    for x in (53, 75):
        P(g, rpoly([(x, 7), (x + 4, 17), (x - 4, 17)], 1.5), "gold", sh=False)
    for x in (44, 60, 76):
        I(g, rr(x, 83, 8, 9, 2), "#5C678F")


@sym("26ec", "historic site: weathered sandstone temple ruins with a broken pediment and jointed lintel over two standing fluted columns, and one snapped column")
def _(g):
    P(g, rr(8, 106, 112, 12, 4), "rock", bbox=(8, 106, 120, 118), gloss=True)
    P(g, rr(15, 98, 98, 10, 3), "sand", bbox=(15, 98, 113, 108), shadow=RAMPS["rock"]["deep"])
    stump = rpoly([(88, 100), (88, 70), (93, 64), (97, 70), (102, 62), (108, 74), (108, 100)], 1.6)
    for x, d in ((20, rr(20, 42, 20, 58, 3)), (54, rr(54, 42, 20, 58, 3)), (88, stump)):
        P(g, d, "sand", bbox=(x, 42, x + 20, 100))
        dx = 6.2 if x == 88 else 7  # beside the broken tip of the stump, not up into it
        I(g, f"M {x + dx} 40 V 102 M {x + dx + 6} 40 V 102", "#A8702E", w=1.8, op=0.4, clip=d)
    lintel = rpoly([(12, 31), (76, 31), (82, 35), (77, 38), (84, 45), (12, 45)], 2)
    P(g, lintel, "sand", bbox=(12, 31, 84, 45))
    I(g, "M 30 30 V 46 M 64 30 V 46", "#A8702E", w=1.5, op=0.4, clip=lintel)
    gable = rpoly([(8, 32), (56, 9), (66, 14), (62, 20), (72, 25), (68, 32)], 2.5)
    P(g, gable, "sand", bbox=(8, 9, 72, 32))
    I(g, "M 18.5 33 L 70 8.3", "#A8702E", w=1.5, op=0.4, clip=gable)


@sym("26ef", "map symbol for lighthouse: a red-and-white striped lighthouse tower with a gold paned lamp room under a red roof, a stone base and light beams on both sides")
def _(g):
    for sx in (-1, 1):
        Z(g, ln(64 + sx * 22, 24, 64 + sx * 50, 14, 6) + ln(64 + sx * 22, 34, 64 + sx * 54, 34, 6) + ln(64 + sx * 22, 44, 64 + sx * 50, 54, 6), "yellow", bbox=(8, 8, 120, 62), op=0.9)
    body = "M 44 112 L 52 46 H 76 L 84 112 Z"
    P(g, body, "pearl", hem=True, sh=True, bbox=(44, 46, 84, 112), gloss=True)
    for y0, y1 in ((52, 64), (76, 90), (100, 112)):
        P(g, body, "red", sh=False, bbox=(44, 46, 84, 112), gloss=False, flat=True, clip=f"M 20 {y0} H 108 V {y1} H 20 Z")
    lamp = rr(50, 28, 28, 20, 4)
    P(g, lamp, "gold", sh=True, bbox=(50, 28, 78, 48), gloss=True, shadow="#7583BC")
    I(g, "M 59.3 26 V 50 M 68.7 26 V 50", "#A64E29", w=1.6, op=0.5, clip=lamp)
    P(g, "M 46 28 L 64 10 L 82 28 Z", "red", sh=True, shadow="#A64E29", bbox=(46, 10, 82, 28), gloss=True, r=2)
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
    # half a tooth of turn: the handles leave through a gap instead of behind a tooth
    P(g, Shape().fill(gear_d(64, 64, 40, 30, 8)).tf(R(22.5, 64, 64)), "steel", hem=True, sh=True, bbox=(24, 24, 104, 104), gloss=True)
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
    P(g, text_shape(str(n), 64, 75, 36, "cap", 2.0), "green", sh=False, bbox=(46, 55, 82, 95), gloss=False)


for _n in range(1, 8):
    sym(f"{0x2672 + _n:x}", f"plastic recycling symbol {_n}: a triangle of three green chasing arrows around a green numeral {_n}")(lambda g, n=_n: recycle(g, n))
