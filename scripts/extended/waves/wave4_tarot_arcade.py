"""Sillymoji Extended set, wave 4 (Spec 27.2): legal/licensing marks, proto-emoji & East Asian classics, Egyptian hieroglyphs,
minor bodies, status marks & fleurons, Tarot trumps, Unicode 16 retro-arcade sprites (pixel art)."""
import math
from waves.wave1_games import *  # noqa: F401,F403
from waves.wave1_games import INK, spaced, text_shape, rr_d, kanji
from waves.wave2_board_astro import Z, ln, strk, pol, crescent_d, crown_d  # noqa: F401
from waves.wave2_board_astro import crown_d  # noqa: F401,F811
from waves.wave3_retro_xiangqi import *  # noqa: F401,F403
from activities.game import jester
from waves import hiero
from objlib import *  # noqa: F401,F403
from reg import sym
import symlib
from data import font_data
symlib.GLYPHS.update(font_data.GLYPHS)


def venus_(cx, cy, r, stem, w=9):
    return Shape().ring(cx, cy, r, w) + ln(cx, cy + r, cx, cy + r + stem, w) + ln(cx - 14, cy + r + stem * 0.55, cx + 14, cy + r + stem * 0.55, w)


def arrowhead(x, y, dx, dy, length=18, half=12):
    n = math.hypot(dx, dy)
    dx, dy = dx / n, dy / n
    return pol([(x + dx * length, y + dy * length), (x - dy * half, y + dx * half), (x + dy * half, y - dx * half)], 2.0)


# ------------------------------------------------------------------------------ 1. licensing & legal marks
def disc_plate(g):
    P(g, circ(64, 64, 54), "pearl", hem=True, sh=True, bbox=(10, 10, 118, 118), gloss=False)
    Z(g, Shape().ring(64, 64, 45, 8), "plum", bbox=(14, 14, 114, 114), gloss=False, crown=0.15)


def c_arc(cx, cy, r, w, left=False):
    return strk(arc(cx, cy, r, 230, 490) if left else arc(cx, cy, r, 50, 310), w)


@sym("1f12f", "copyleft: a pearl disc with a plum ring around a mirrored letter C")
def _(g):
    disc_plate(g)
    Z(g, c_arc(64, 64, 22, 9, left=True), "plum", bbox=(38, 38, 90, 90), gloss=False, crown=0.15)


@sym("1f16d", "creative commons: a pearl disc with a plum ring around two small letter Cs")
def _(g):
    disc_plate(g)
    Z(g, c_arc(48, 64, 15, 7.5) + c_arc(80, 64, 15, 7.5), "plum", bbox=(28, 44, 100, 84), gloss=False, crown=0.15)


def struck(g, sign, tilt=45, w=7, gap=2.6):
    """A plum sign cut by a backslash that runs from ring to ring, with a clear band of disc on both sides of it."""
    ux, uy = math.cos(math.radians(tilt)), math.sin(math.radians(tilt))
    near, far = w / 2 + gap, 44
    sides = [poly_d([(64 + a * ux - b * k * uy, 64 + a * uy + b * k * ux) for a, b in ((-far, near), (far, near), (far, far), (-far, far))]) for k in (1, -1)]
    Z(g, sign, "plum", bbox=(36, 34, 92, 94), gloss=False, crown=0.15, clip=" ".join(sides))
    Z(g, ln(64 - 44 * ux, 64 - 44 * uy, 64 + 44 * ux, 64 + 44 * uy, w), "plum", bbox=(14, 14, 114, 114), gloss=False, crown=0.15)


@sym("1f16e", "public domain: a pearl disc with a plum ring around a letter C struck by a backslash")
def _(g):
    disc_plate(g)
    struck(g, c_arc(64, 64, 22, 9))


@sym("1f16f", "attribution: a pearl disc with a plum ring around a standing person pictogram")
def _(g):
    disc_plate(g)
    legs = Shape().fill(rr(52.5, 60, 10, 42, 3.5)).fill(rr(65.5, 60, 10, 42, 3.5))
    P(g, Shape().disc(64, 35, 9).fill(rr(47, 47, 34, 28, 8)) + legs, "plum", sh=False, bbox=(47, 26, 81, 102), crown=0.15)


@sym("1f10e", "share-alike: a pearl disc with a plum ring around a circular arrow")
def _(g):
    disc_plate(g)
    head = arc_pt(64, 64, 24, 195)
    Z(g, strk(arc(64, 64, 24, 195, 480), 9) + arrowhead(*head, -0.26, 0.97, 18, 13), "plum", bbox=(34, 34, 94, 94), gloss=False, crown=0.15)


@sym("1f10f", "non-commercial: a pearl disc with a plum ring around a dollar sign struck by a backslash")
def _(g):
    disc_plate(g)
    struck(g, text_shape("$", 64, 64, 58, "cap", 0))


@sym("2117", "sound recording copyright: a blue ring around a bold letter P")
def _(g):
    Z(g, Shape().ring(64, 64, 48, 10) + text_shape("P", 64, 64, 54, "cap", 2.2), "blue", bbox=(12, 12, 116, 116))


@sym("211e", "prescription: a bold green letter R whose long diagonal leg is crossed by a short stroke")
def _(g):
    r_ = strk("M 34 102 V 20 H 58 C 74 20 84 29 84 42 C 84 55 74 64 58 64 H 34", 13)
    Z(g, r_ + ln(55, 64, 100, 113, 13) + ln(96, 82, 69, 107, 13), "green", bbox=(26, 12, 108, 120))


# ------------------------------------------------------------------------------ 2. proto-emoji & East Asian classics
@sym("3020", "postal mark face: a smiling yellow face wearing a red postal cap marked with the white postal sign")
def _(g):
    ball(g, 64, 72, 48, "yellow", sh=False, crown=0.6)
    P(g, "M 14 58 C 10 8 118 8 114 58 Z", "red", sh=True, bbox=(14, 20, 114, 58), gloss=True)
    P(g, rr(14, 52, 100, 10, 5), "red", sh=True, bbox=(14, 52, 114, 62), gloss=True)
    I(g, ln(54, 34, 74, 34, 4).prims and (Shape().line(54, 32, 74, 32, 4) + Shape().line(56, 40, 72, 40, 4) + Shape().line(64, 40, 64, 48, 4)), "#FFFFFF")
    for x in (46, 82):
        P(g, ell(x, 82, 5.5, 8), "plum", sh=False, bbox=(x - 6, 74, x + 6, 90), gloss=False, flat=True)
    Z(g, strk("M 42 100 Q 64 116 86 100", 6), "plum", bbox=(38, 96, 90, 112))


@sym("3012", "postal mark: a red Japanese postal sign made of two horizontal bars over a stem")
def _(g):
    Z(g, ln(22, 23, 106, 23, 14) + ln(30, 49, 98, 49, 14) + ln(64, 49, 64, 105, 14), "red", bbox=(14, 15, 114, 111))


# U+3004 outline from Noto Sans CJK JP Black (SIL OFL 1.1)
symlib.GLYPHS["\u3004"] = (1000, "M697 -794V-595C697 -556 697 -465 611 -465C537 -465 525 -536 525 -554H474V-329C462 -335 448 -343 422 -343C357 -343 308 -294 308 -230C308 -182 332 -159 362 -125C385 -99 387 -86 387 -76C387 -41 363 -16 330 -16C252 -16 91 -168 91 -380C91 -606 274 -789 500 -789V-840C243 -840 40 -635 40 -380C40 -151 209 37 331 37C404 37 441 -19 441 -74C441 -115 421 -137 404 -154C373 -185 359 -203 359 -232C359 -259 382 -287 417 -287C463 -287 477 -250 474 -203H525C525 -448 525 -447 525 -447C546 -431 566 -417 607 -417C641 -417 684 -429 713 -463C742 -497 749 -532 749 -594V-703C850 -627 909 -513 909 -380C909 -158 728 29 500 29V80C754 80 960 -123 960 -380C960 -564 855 -721 697 -794Z")


@sym("3004", "Japanese industrial standard mark: a heavy blue broken circle with a stylised monogram running through it")
def _(g):
    Z(g, text_shape("\u3004", 64, 64, 106, "box", 2.6), "blue", bbox=(8, 8, 120, 120))


@sym("26fb", "Japanese bank map symbol: a thick gold weight shape, rounded top and bottom with a half-round notch in each side")
def _(g):
    fundo = ("M 16 36 C 18 19 38 14 64 14 C 90 14 110 19 112 36 C 97 39 89 50 89 64 C 89 78 97 89 112 92 "
             "C 110 109 90 114 64 114 C 38 114 18 109 16 92 C 31 89 39 78 39 64 C 39 50 31 39 16 36 Z")
    Z(g, strk(fundo, 12), "gold", bbox=(10, 8, 118, 120), shine=False)


@sym("26fc", "headstone: a grey-blue rounded gravestone with an engraved cross and two cracks on a grassy mound with a few blades of grass")
def _(g):
    stone = "M 30 112 V 42 C 30 6 98 6 98 42 V 112 Z"
    P(g, stone, "storm", hem=True, sh=False, bbox=(30, 14, 98, 112))
    I(g, "M 26 68 L 41 76 L 36 83 L 43 89 M 102 57 L 89 65 L 93 73", "#5C678F", w=2, op=0.55, clip=stone)
    arms = [(59.5, 30.5), (68.5, 30.5), (68.5, 46.5), (84.5, 46.5), (84.5, 55.5), (68.5, 55.5), (68.5, 86.5), (59.5, 86.5), (59.5, 55.5), (43.5, 55.5), (43.5, 46.5), (59.5, 46.5)]
    I(g, rpoly(arms, [2, 2, 0.4] * 4), "#5C678F")
    for x, dx, dy in ((19, -6, -12), (27, -3, -15), (35, -1, -17), (93, 1, -17), (101, 3, -15), (109, 6, -12)):
        I(g, f"M {x} 110 Q {x + dx * 0.4} {110 + dy * 0.6} {x + dx} {110 + dy}", "#3BD466", w=3)
    P(g, "M 9 114 C 30 94 98 94 119 114 Z", "green", r=5, sh=False, bbox=(6, 97, 122, 117))


for _cp, _ch, _n in ((0x1F260, "福", "Fu (fortune)"), (0x1F261, "祿", "Lu (prosperity)"), (0x1F262, "壽", "Shou (longevity)"), (0x1F263, "喜", "Xi (joy)"),
                     (0x1F264, "囍", "Shuangxi (double happiness)"), (0x1F265, "財", "Cai (wealth)")):
    # dense characters keep their counters open only with a light grow (spec 19.2)
    _fit = (64, 0) if _cp in (0x1F262, 0x1F263, 0x1F264) else (62, 0)

    def _med(g, ch=_ch, fit=_fit):
        ball(g, 64, 64, 56, "red", sh=False, crown=0.6)
        Z(g, Shape().ring(64, 64, 47, 4), "gold", bbox=(14, 14, 114, 114), shine=False)
        P(g, text_shape(ch, 64, 64, fit[0], "box", fit[1]), "gold", sh=False, bbox=(14, 14, 114, 114), shine=False)
    sym(f"{_cp:x}", f"rounded symbol for {_n}: a red medallion with a thin gold ring and the gold character {_ch}")(_med)


# ------------------------------------------------------------------------------ 3. Egyptian hieroglyphs
for _cp, _n in ((0x13080, "eye of Horus"), (0x132F9, "ankh"), (0x131FC, "five-pointed star"), (0x130E0, "sitting cat"), (0x13153, "owl"),
                (0x1318F, "frog"), (0x13188, "lizard"), (0x13189, "turtle"), (0x1319D, "fish")):
    def _hi(g, ch=chr(_cp)):
        hiero.tile(g, ord(ch))
    sym(f"{_cp:x}", f"egyptian hieroglyph {_n}: a satin gold hieroglyph on a lapis-blue rounded tablet")(_hi)


# ------------------------------------------------------------------------------ 4. minor bodies
@sym("26b3", "ceres: a green sickle whose hook curls over to the left and runs down into a stem with a crossbar")
def _(g):
    Z(g, strk(arc(64, 42, 29, 222, 450), 10) + ln(64, 71, 64, 116, 10) + ln(44, 96, 84, 96, 10), "green", bbox=(30, 8, 98, 122))


@sym("26b4", "pallas: a teal diamond above a stem with a crossbar")
def _(g):
    Z(g, Shape().stroke(rpoly([(64, 8), (92, 38), (64, 68), (36, 38)], 3), 10) + ln(64, 68, 64, 118, 10) + ln(44, 96, 84, 96, 10), "teal", bbox=(26, 2, 102, 122))


@sym("26b5", "juno: a pink eight-armed star on a stem with a crossbar")
def _(g):
    s = ln(64, 13, 64, 116, 10) + ln(37, 40, 91, 40, 10)
    for a in (45, 135):
        dx, dy = 27 * math.cos(math.radians(a)), 27 * math.sin(math.radians(a))
        s = s + ln(64 - dx, 40 - dy, 64 + dx, 40 + dy, 10)
    Z(g, s + ln(44, 96, 84, 96, 10), "pink", bbox=(32, 8, 96, 122))


@sym("26b6", "vesta: an orange upright flame stroke over two nested chevrons with flat outer arms")
def _(g):
    s = ln(64, 17, 64, 52, 10) + strk("M 30 52 H 44 L 64 72 L 84 52 H 98", 10) + strk("M 15 82 H 40 L 64 106 L 88 82 H 113", 10)
    Z(g, s, "orange", bbox=(10, 12, 118, 112))


@sym("26b7", "chiron: a brown ring at the bottom of a stem with two angled arms")
def _(g):
    Z(g, Shape().ring(64, 98, 15, 9) + ln(64, 82, 64, 14, 10) + ln(64, 50, 94, 20, 10) + ln(64, 50, 94, 80, 10), "brown", bbox=(30, 6, 106, 120))


@sym("26b8", "black moon lilith: a plum crescent above a stem with a crossbar")
def _(g):
    moon = Shape().fill(crescent_d(64, 36, 28, 84, 24))
    Z(g, moon + ln(64, 63, 64, 118, 10) + ln(44, 96, 84, 96, 10), "purple", bbox=(36, 8, 92, 122))


for _cp, _n in ((0x2BF0, "eris"), (0x2BF2, "sedna")):
    sym(f"{_cp:x}", f"{_n}: a satin {'purple' if _n == 'eris' else 'red'} {_n} astrological sign")(
        lambda g, ch=chr(_cp), r=("purple" if _cp == 0x2BF0 else "red"): Z(g, text_shape(ch, 64, 64, 100, "box", 1.6), r, bbox=(14, 14, 114, 114)))


# ------------------------------------------------------------------------------ 5. status, ornaments & oddities
@sym("26ad", "marriage: two interlocked gold rings")
def _(g):
    Z(g, Shape().ring(46, 64, 26, 10) + Shape().ring(82, 64, 26, 10), "gold", bbox=(10, 28, 118, 100))


@sym("26ae", "divorce: two separated gold rings with a red slash between them")
def _(g):
    Z(g, Shape().ring(34, 64, 22, 10) + Shape().ring(94, 64, 22, 10), "gold", bbox=(2, 32, 126, 96))
    Z(g, ln(52, 96, 76, 32, 9), "red", bbox=(48, 28, 80, 100))


@sym("26af", "unmarried partnership: two gold rings joined by a short bar")
def _(g):
    Z(g, Shape().ring(34, 64, 22, 10) + Shape().ring(94, 64, 22, 10) + ln(50, 64, 78, 64, 10), "gold", bbox=(2, 32, 126, 96))


@sym("26b2", "neuter: a teal ring on a straight vertical stem")
def _(g):
    Z(g, Shape().ring(64, 44, 29, 11) + ln(64, 73, 64, 114, 11), "teal", bbox=(29, 9, 99, 120))


@sym("2bd1", "uncertainty sign: an orange symbol of doubt")
def _(g):
    frame = Shape().stroke(rpoly([(64, 10), (118, 64), (64, 118), (10, 64)], 3), 10)
    Z(g, frame + text_shape("?", 64, 64, 52, "cap", 3.2), "orange", bbox=(5, 5, 123, 123))


@sym("2621", "caution sign: a heavy orange dangerous-bend symbol")
def _(g):
    Z(g, strk("M 27 20 H 90 C 102 20 106 28 98 36 L 31 94 C 23 101 26 108 37 108 H 102", 14), "orange", bbox=(19, 12, 111, 116))


@sym("2766", "floral heart: a rose floral heart fleuron")
def _(g):
    Z(g, text_shape("\u2766", 64, 64, 104, "box", 1.6), "rose", bbox=(10, 10, 118, 118))


@sym("2767", "rotated floral heart bullet: a green rotated floral heart fleuron")
def _(g):
    Z(g, text_shape("\u2767", 64, 64, 104, "box", 1.6), "green", bbox=(10, 10, 118, 118))


# ------------------------------------------------------------------------------ 6. Tarot trumps  U+1F0E0-1F0F5
# Themes are the NamesList.txt annotations (French Tarot Nouveau), not the occult major arcana.
TRUMPS = ["fool", "individual", "childhood", "youth", "maturity", "old age", "morning", "afternoon", "evening", "night", "earth and air",
          "water and fire", "dance", "shopping", "open air", "visual arts", "spring", "summer", "autumn", "winter", "the game", "collective"]
ROMAN = ["0", "I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X", "XI", "XII", "XIII", "XIV", "XV", "XVI", "XVII", "XVIII", "XIX", "XX", "XXI"]
SCENE = rr_d(35, 43, 58, 66, 6)
RAMPS["hairgrey"] = dict(highlight="#FFFFFF", core="#DCE1F4", falloff="#B4BEE2", deep="#7E8DC2", bounce="#C5CCF2")
HAIR_HEM = "#BCC6E4"
# snow beside the pearl card needs its own blue shade to keep an edge
RAMPS["snowfield"] = dict(highlight="#FFFFFF", core="#EDF2FF", falloff="#C6D3F7", deep="#93A7E0", bounce="#D3DDFB")


def spokes(n, cx, cy, r0, r1, w, off=0):
    s = Shape()
    for i in range(n):
        a = math.radians(off + i * 360 / n)
        s = s + ln(cx + r0 * math.cos(a), cy + r0 * math.sin(a), cx + r1 * math.cos(a), cy + r1 * math.sin(a), w)
    return s


def scene(g, *stops):
    vgrad(g, SCENE, stops, 43, 109)


def land(g, d, ramp):
    P(g, d, ramp, sh=False, clip=SCENE, bbox=(35, 80, 93, 112))


def tarot_face(g, cx, cy, r, smile=True, drop=0):
    P(g, circ(cx, cy, r), "yellow", sh=False, bbox=(cx - r, cy - r, cx + r, cy + r))
    cy += drop
    I(g, Shape().fill(ell(cx - r * 0.36, cy, r * 0.12, r * 0.17)).fill(ell(cx + r * 0.36, cy, r * 0.12, r * 0.17)), INKC)
    if smile:
        I(g, f"M {cx - r * 0.34:.2f} {cy + r * 0.38:.2f} Q {cx} {cy + r * 0.72:.2f} {cx + r * 0.34:.2f} {cy + r * 0.38:.2f}", INKC, w=r * 0.13)


def shoulders(g, cx, top, w, bot, ramp):
    P(g, f"M {cx - w} {bot} V {top + 14} C {cx - w} {top + 4} {cx - w * 0.5} {top} {cx} {top} C {cx + w * 0.5} {top} {cx + w} {top + 4} {cx + w} {top + 14} V {bot} Z", ramp, sh=False,
      bbox=(cx - w, top, cx + w, bot), r=2)


def ic_fool(g):
    g.xf = mm(T(0, 14), S(0.68, 0.68, 64, 62))
    jester(g, "purple", "green", "green", "yellow")
    g.xf = None


def ic_individual(g):
    shoulders(g, 64, 84, 24, 109, "blue")
    tarot_face(g, 64, 65, 20)


def ic_childhood(g):
    for x in (40, 88):
        P(g, circ(x, 78, 6), "yellow", sh=False, bbox=(x - 6, 72, x + 6, 84))
    tarot_face(g, 64, 78, 27, smile=False)
    I(g, "M 64 54 C 56 50 60 41 67 44 C 72 47 67 53 63 50", "#A9612F", w=3.4)
    P(g, rr(52, 85, 24, 13, 6.5), "teal", sh=False, bbox=(52, 85, 76, 98))
    I(g, Shape().ring(64, 99, 5.5, 3), "#FF6BA6")
    P(g, circ(64, 91.5, 4), "pink", sh=False, bbox=(60, 87, 68, 96))


def ic_youth(g):
    tarot_face(g, 64, 81, 27)
    P(g, "M 37 68 C 37 36 91 36 91 68 C 76 62 52 62 37 68 Z", "red", sh=False, bbox=(36, 44, 92, 72), gloss=True)
    P(g, "M 36.6 65.6 C 52 58.8 76 58.8 91.4 65.6 C 92.4 68 92.5 71 92 74 C 76 67.2 52 67.2 36 74 C 35.5 71 35.6 68 36.6 65.6 Z", "blue", sh=False, bbox=(36, 60, 92, 74), r=1)
    P(g, circ(64, 45, 3.4), "blue", sh=False, bbox=(60, 41, 68, 49))


def ic_maturity(g):
    shoulders(g, 64, 87, 27, 109, "navy")
    P(g, rpoly([(54, 87), (74, 87), (64, 104)], 1.5), "pearl", sh=False, flat=True)
    P(g, rpoly([(61, 90), (67, 90), (68, 104), (64, 109), (60, 104)], 1), "red", sh=False, flat=True)
    tarot_face(g, 64, 68, 21)
    P(g, "M 42 68 C 38 48 50 43 64 43 C 78 43 90 48 86 68 C 84 60 79 57 72 58 C 62 60 52 58 48 56 C 45 60 44 64 42 68 Z", "brown", sh=False, bbox=(40, 43, 88, 68), r=1.5)


def ic_old_age(g):
    for x in (40, 88):
        I(g, circ(x, 74, 9), HAIR_HEM)
        P(g, circ(x, 74, 7.6), "hairgrey", sh=False, bbox=(x - 9, 65, x + 9, 83))
    tarot_face(g, 64, 77, 26)
    # the hem is a larger copy underneath: a hem on each puff would cross its neighbours at the joins
    I(g, Shape().disc(48, 55, 9).disc(64, 51, 10).disc(80, 55, 9), HAIR_HEM)
    P(g, Shape().disc(48, 55, 7.6).disc(64, 51, 8.6).disc(80, 55, 7.6), "hairgrey", sh=False, bbox=(39, 41, 89, 64))
    I(g, Shape().ring(54.6, 76, 7, 2.4).ring(73.4, 76, 7, 2.4).line(61.6, 75, 66.4, 75, 2.4), "#6D4AC4")


def ic_morning(g):
    scene(g, (0, "#8FD8FF"), (60, "#FFE9C2"), (100, "#FFD08A"))
    rays = Shape()
    for a in (-150, -120, -90, -60, -30):
        (x0, y0), (x1, y1) = arc_pt(64, 89, 22, a), arc_pt(64, 89, 28, a)
        rays = rays + ln(x0, y0, x1, y1, 4.4)
    I(g, rays, "#FFA22E")
    P(g, circ(64, 89, 17), "yellow", sh=False, bbox=(47, 72, 81, 106))
    land(g, "M 30 92 C 44 82 56 86 66 92 C 76 97 88 92 98 86 V 114 H 30 Z", "green")


def ic_afternoon(g):
    scene(g, (0, "#2E9BFF"), (100, "#BDEBFF"))
    Z(g, spokes(8, 64, 69, 16, 20, 4.2), "orange", bbox=(42, 47, 86, 91))
    P(g, circ(64, 69, 12.5), "yellow", sh=False, bbox=(51, 56, 77, 82))
    land(g, "M 30 98 C 46 90 60 92 70 96 C 80 99 90 97 98 94 V 114 H 30 Z", "green")


def ic_evening(g):
    scene(g, (0, "#5B3FB8"), (45, "#F0528A"), (75, "#FFA24A"))
    P(g, circ(64, 86, 19), "red", sh=False, bbox=(45, 67, 83, 105))
    land(g, "M 30 88 H 98 V 114 H 30 Z", "indigo")
    I(g, "M 52 93 H 76 M 56 99 H 72 M 60 105 H 68", "#FF9A6B", w=3)


def ic_night(g):
    scene(g, (0, "#1F2A78"), (100, "#5B4FC0"))
    P(g, crescent_d(60, 68, 17, 68, 14), "yellow", sh=False, bbox=(43, 51, 77, 85))
    for x, y, r in ((80, 54, 5), (84, 76, 3.8), (44, 88, 3.4)):
        I(g, star_d(x, y, r, 0.5, 5, 1), "#FFF3B0")
    land(g, "M 30 100 C 48 90 62 94 72 99 C 82 103 90 99 98 95 V 114 H 30 Z", "navy")


def ic_earth_air(g):
    I(g, "M 38 57 H 66 C 76 57 76 45.5 67 45.5 C 61 45.5 60 51 64 52", "#6B98F5", w=4.6)
    I(g, "M 44 66 H 82 C 92 66 92 54 84 54 C 79 54 78 59 81 60", "#6B98F5", w=4.6)
    L(g, "M 64 92 V 82.5", 3.6, "green", sh=False)
    P(g, "M 35 109 C 36 92 50 86 64 86 C 78 86 92 92 93 109 Z", "brown", sh=False, bbox=(35, 86, 93, 109), r=2)
    for x, y, r in ((50, 97, 1.5), (58, 103, 1.2), (67, 95, 1.2), (74, 102, 1.6), (83, 99, 1.1), (43, 104, 1.1)):
        I(g, Shape().disc(x, y, r), "#4A2618", op=0.38)
    for d, rib, ramp in (("M 65 83 C 52 85 48 79 48 74 C 58 72 65 76 65 83 Z", "M 66 83 Q 58 79 51 76.5", "leaf"),
                         ("M 63 82 C 76 83.5 80 77 80 73 C 70 71 63 74 63 82 Z", "M 62 82 Q 70 77.5 77 75.5", "green")):
        P(g, d, ramp, sh=False, r=1.5)
        I(g, rib, "#0D696B", w=1.1, op=0.38, clip=d)


def ic_water_fire(g):
    fl = "M 64 6 C 72 30 100 44 100 78 C 100 104 84 120 64 120 C 42 120 26 104 26 80 C 26 62 38 52 44 38 C 48 52 54 58 58 58 C 56 40 56 22 64 6 Z"
    for k, ramp in ((0.49, "red"), (0.33, "orange"), (0.18, "yellow")):
        P(g, Shape().fill(fl).tf(mm(T(-11.5, -17), S(k, k, 64, 120))), ramp, sh=False, gloss=False)
    P(g, "M 77 56 C 82 68 94 78 94 91 C 94 102 86 109 77 109 C 68 109 60 102 60 91 C 60 78 72 68 77 56 Z", "blue", hem="#FFFFFF", sh=True, bbox=(60, 56, 94, 109), gloss=True, r=2)


def ic_dance(g):
    Z(g, strk("M 60 71 L 48.5 62 Q 45.8 59.8 46.7 56.5 L 50 46 M 66 71 L 77.5 67 Q 80 66 81.6 63.6 L 88 54", 5), "yellow", bbox=(44, 44, 92, 76))
    Z(g, strk("M 60 92 L 56 109 M 68 90 L 81.5 96.8 Q 84 98 86.2 96.4 L 92 92", 5), "yellow", bbox=(52, 88, 94, 112))
    I(g, ln(64, 63, 64, 73, 6), "#FFA92F")
    P(g, "M 57 69 H 69 L 70 80 C 78 86 84 90 86 96 C 74 100 54 101 42 97 C 46 90 54 86 57 80 Z", "red", sh=False, bbox=(42, 69, 86, 100), r=2.5, gloss=True)
    tarot_face(g, 64, 57, 9.5, drop=1.6)
    P(g, "M 54 57 C 53 45 74 43 74 56 C 68 55 62 54 59 51 C 58 54 56 56 54 57 Z", "brown", sh=False, r=1)
    P(g, circ(72, 47, 4.6), "brown", sh=False)


def ic_shopping(g):
    I(g, "M 53 64 V 57 C 53 44 75 44 75 57 V 64", "#8A2A5E", w=4.4)
    bag = rpoly([(41, 61), (87, 61), (92, 108), (36, 108)], 5)
    P(g, bag, "pink", sh=False, bbox=(36, 61, 92, 108), gloss=False)
    I(g, "M 34 67.5 H 94", RAMPS["pink"]["deep"], w=1.4, op=0.32, clip=bag)
    P(g, Shape().fill(heart_d(64, 87, 12)), "pearl", sh=False, flat=True)


def ic_open_air(g):
    scene(g, (0, "#6EC6FF"), (100, "#D9F4FF"))
    P(g, circ(80, 55, 7), "yellow", sh=False, bbox=(73, 48, 87, 62))
    P(g, rr(43, 86, 5, 14, 1.5), "wood", sh=False)
    P(g, Shape().fill(rpoly([(45.5, 50), (56, 74), (35, 74)], 3)).fill(rpoly([(45.5, 62), (58, 90), (33, 90)], 3)), "leaf", sh=False, clip=SCENE, bbox=(35, 52, 56, 90))
    land(g, "M 30 98 C 50 92 76 92 98 98 V 114 H 30 Z", "green")
    P(g, rpoly([(68, 68), (90, 103), (46, 103)], 3), "orange", sh=False, bbox=(46, 68, 90, 103))
    P(g, rpoly([(68, 82), (76, 103), (60, 103)], 1.5), "plum", sh=False, flat=True)


def ic_visual_arts(g):
    g.xf = mm(T(-3, 10), S(0.54, 0.52, 64, 64))
    d = "M 64 10 C 108 10 124 44 112 74 C 104 96 80 88 78 100 C 74 118 40 122 22 104 C 2 84 6 36 28 20 C 38 12 50 10 64 10 Z"
    P(g, Shape().fill(d + " " + circle_d(44, 86, 9), eo=True), "wood", sh=False, bbox=(6, 10, 118, 118))
    # the hole runs the other way round, so the non-zero clip keeps the grain out of it
    I(g, "M 0 48 C 30 38 88 52 128 42 M 0 76 C 36 68 76 84 128 72 M 0 108 C 28 98 60 112 90 104", RAMPS["wood"]["deep"], w=2, op=0.18,
      clip=d + " " + arc(44, 86, 9, 270, -90) + " Z")
    for x, y, c in ((26, 60, "red"), (38, 34, "yellow"), (64, 27, "blue"), (90, 36, "green")):
        P(g, circ(x, y, 10.5), c, sh=False, bbox=(x - 11, y - 11, x + 11, y + 11))
    g.xf = R(36, 77, 80)
    P(g, rr(71, 46, 6, 38, 3), "purple", sh=False)
    P(g, rr(70, 80, 8, 8, 1.5), "steel", sh=False)
    P(g, "M 70 88 H 78 C 80 95 76 99 74 104 C 72 99 68 95 70 88 Z", "red", sh=False, r=0.8)
    g.xf = None


def season(g, sky, ground, crown, sun=False):
    """One tree in one frame for all four seasons, so the set reads as a sequence."""
    scene(g, *sky)
    if sun:
        P(g, circ(84, 53, 6.5), "yellow", sh=False, bbox=(77, 46, 91, 60))
    land(g, "M 30 100 C 50 94 78 94 98 100 V 114 H 30 Z", ground)
    s = Shape().fill(rpoly([(59.6, 106), (62, 58), (66, 58), (68.4, 106)], 2)) + strk("M 64 85 L 50 70 M 64 83 L 78 67 M 56 76.4 L 45 74 M 71 75 L 83 72.4", 4)
    P(g, s, "wood", sh=False, bbox=(44, 58, 84, 106))
    if crown:
        P(g, Shape().disc(64, 60, 14).disc(50, 69, 11).disc(78, 69, 11).disc(64, 73, 13), crown, sh=False, bbox=(39, 46, 89, 86))


def ic_spring(g):
    season(g, ((0, "#BDEBFF"), (100, "#F2FBFF")), "lime", "pink")
    for x, y in ((56, 58), (70, 55), (48, 70), (64, 72), (79, 68)):
        I(g, petal5(x, y, 2.3), "#FFFFFF")
        I(g, Shape().disc(x, y, 1.3), "#FFC629")
    for x, y in ((42, 102), (52, 104), (84, 102)):
        I(g, petal5(x, y, 2).disc(x, y, 1), "#FF6BA6")


def petal5(x, y, r):
    s = Shape()
    for k in range(5):
        a = math.radians(-90 + 72 * k)
        s.disc(x + r * 1.05 * math.cos(a), y + r * 1.05 * math.sin(a), r)
    return s


def ic_summer(g):
    season(g, ((0, "#2E9BFF"), (100, "#BDEBFF")), "green", "green", sun=True)
    for x, y in ((54, 62), (69, 58), (48, 73), (64, 76), (79, 72)):
        P(g, circ(x, y, 3.2), "red", sh=False, bbox=(x - 3, y - 3, x + 3, y + 3))


def ic_autumn(g):
    season(g, ((0, "#FFE3B0"), (100, "#FFF6DF")), "sand", "orange")
    for x, y, a, c in ((44, 90, 20, "#F0542E"), (84, 88, -30, "#FF9A2E"), (52, 103, 70, "#D9402E"), (78, 104, -70, "#F0542E"), (40, 102, -20, "#FF9A2E")):
        I(g, Shape().fill(ell(x, y, 2.4, 4.4)).tf(R(a, x, y)), c)


def ic_winter(g):
    season(g, ((0, "#6E8FE8"), (100, "#C9DAFF")), "snowfield", None)
    I(g, strk("M 44.8 72 L 49 73 M 83.2 70.4 L 78.6 71.4", 3.4) + ln(64, 59.6, 64, 62.5, 4), "#FFFFFF")
    for x, y in ((44, 54), (55, 60), (74, 52), (86, 60), (42, 86), (54, 92), (76, 88), (87, 84)):
        I(g, Shape().disc(x, y, 2.3), "#FFFFFF")


def ic_game(g):
    for a, ramp, mk in ((-15, "cardblack", spade_shape), (15, "cardred", heart_shape)):
        g.xf = mm(T(-12 if a < 0 else 12, 0 if a < 0 else 4), R(a, 64, 74))
        P(g, rr(49, 51, 30, 46, 5), "pearl", hem="#7E8BC4", sh=True, bbox=(49, 51, 79, 97))
        P(g, mk(64 if a > 0 else 61, 73, 8.7), ramp, sh=False, gloss=False)
        g.xf = None


def ic_collective(g):
    front = "M 45 109 V 98 C 45 86 53 82 64 82 C 75 82 83 86 83 98 V 109 Z"
    for x, ramp in ((46, "green"), (82, "orange")):
        shoulders(g, x, 71, 13, 109, ramp)
        soft(g, front, RAMPS[ramp]["deep"], 0.4, 1.6, clip=rr(x - 13, 84, 26, 24.4, 1))
        tarot_face(g, x, 61, 11)
    P(g, front, "blue", sh=False, bbox=(45, 82, 83, 109), r=2)
    tarot_face(g, 64, 72, 14)


ICONS = [ic_fool, ic_individual, ic_childhood, ic_youth, ic_maturity, ic_old_age, ic_morning, ic_afternoon, ic_evening, ic_night, ic_earth_air,
         ic_water_fire, ic_dance, ic_shopping, ic_open_air, ic_visual_arts, ic_spring, ic_summer, ic_autumn, ic_winter, ic_game, ic_collective]


def numeral(txt, cx, cy, size=13, gap=1.6):
    """Even gaps between letters: the font advances fuse XVIII into one bar."""
    return spaced(txt, cx, cy, size, gap, 0.3)


def tarot(g, i):
    P(g, rr(22, 6, 84, 116, 11), "pearl", hem=True, sh=True, bbox=(22, 6, 106, 122), gloss=False)
    I(g, Shape().stroke(rr_d(29, 13, 70, 102, 7), 2.4), "#C98A55", op=0.6)
    P(g, numeral(ROMAN[i], 64, 28), "plum", sh=False, bbox=(40, 20, 88, 34), gloss=False, flat=True)
    ICONS[i](g)


for _i in range(22):
    sym(f"{0x1F0E0 + _i:x}", f"tarot {'trump ' + ROMAN[_i] + ', ' if _i else ''}{TRUMPS[_i]}: a pearl tarot card with a gold frame, a plum Roman numeral and a picture of the trump's theme")(lambda g, i=_i: tarot(g, i))


# ------------------------------------------------------------------------------ 7. retro arcade sprites (pixel art)
def build_grid(rows):
    w = max(len(r) for r in rows)
    rows = [r.ljust(w, ".") for r in rows]
    n = 12
    px, py = (n - w) // 2, (n - len(rows)) // 2
    grid = [["."] * n for _ in range(n)]
    for y, r in enumerate(rows):
        for x, c in enumerate(r):
            grid[py + y][px + x] = c
    return grid


def rot90(grid):
    n = len(grid)
    return [[grid[n - 1 - c][r] for c in range(n)] for r in range(n)]


def sprite(g, rows, pal, rot=0, flip=False, cell=9, flats={}):
    grid = build_grid(rows)
    if flip:
        grid = [r[::-1] for r in grid]
    for _ in range(rot):
        grid = rot90(grid)
    x0 = 64 - 6 * cell
    for ch, ramp in pal.items():
        s = Shape()
        for r in range(12):
            for c in range(12):
                if grid[r][c] == ch:
                    s = s.fill(rr_d(x0 + c * cell + 0.4, x0 + r * cell + 0.4, cell - 0.8, cell - 0.8, 1.6))
        if s.prims and ch in flats:
            I(g, s, flats[ch])
        elif s.prims:
            P(g, s, ramp, sh=False, bbox=None, gloss=(ch == "#"), flat=(ch != "#"))


GOKART = ["..##....##..", ".##..##..##.", ".##.#oo#.##.", ".##.####.##.", "....####....", "....####....", ".....##.....", "...######...", ".##.####.##.", ".##.####.##.", ".##..##..##.", ".##......##."]
SAUCER = ["....####....", "..########..", ".##########.", "############", ".#o#o#o#o##.", "..###..###.."]
SAUCER_BEAMS = SAUCER + ["..o..oo..o..", ".o...oo...o.", "o....oo....o"]
MON_OPEN = ["..#.....#..", "...#...#...", "..#######..", ".##o###o##.", "###########", "#.#######.#", "#.#.....#.#", "...##.##..."]
MON_CLOSED = ["..#.....#..", "#..#...#..#", "#.#######.#", "###o###o###", "###########", ".#########.", "..#.....#..", ".#.......#."]
SQUID_OPEN = ["....###....", "..#######..", ".#########.", "###o###o###", "###########", "..##.#.##..", ".#..#.#..#.", "#..#...#..#"]
SQUID_CLOSED = ["....###....", "..#######..", ".#########.", "###o###o###", "###########", "...##.##...", "..#..#..#..", "...#...#..."]
CRAB_R = ["...####....", "..######...", ".##o##o##..", ".#########.", "..#######..", "...#.#.#...", "..#..#...#.", ".#....#..#."]
SPIDER_C = ["..#.....#..", "#..#...#..#", "#.#######.#", "###o###o###", ".#########.", "..#######..", "..#.#.#.#..", ".#.......#."]
SPIDER_S = ["#.#.....#.#", ".#.#...#.#.", "..#######..", ".##o###o##.", "###########", ".#########.", "#.#.....#.#", "#.........#"]
OCTO_1 = ["...#####...", ".#########.", "###########", "##o#####o##", "###########", "..##...##..", ".##.###.##.", "##.......##"]
OCTO_2 = ["...#####...", ".#########.", "###########", "##o#####o##", "###########", "...##.##...", "..##.#.##..", ".##.....##."]
ROCKET = [".....oo.....", "....oooo....", "...######...", "...##ee##...", "...######...", "...######...", "..########..", ".oo######oo.", ".oo######oo.", "oo...##...oo", "....ffff....", ".....ff....."]
BOMB = [".....##.....", "....####....", "...######...", "...##o###...", "...######...", "...######...", "...######...", "..########..", ".rr.####.rr.", ".rrr.##.rrr.", ".rr......rr.", "............"]
MUSHROOM = ["...######...", ".##########.", "############", "###oo###oo##", ".##########.", "...######...", ".....##.....", "....####....", ".....##.....", "....####....", "...######...", "..########.."]
SNAKE_OPEN = [".##......##.", ".##......##.", ".###....###.", "..###..###..", "..########..", "..#e####e#..", "..########..", "..########..", "...######...", "....####....", ".....##.....", ".....##....."]
SNAKE_CLOSED = ["....####....", "...######...", "..########..", "..#e####e#..", "..########..", "..########..", "...######...", "....####....", ".....##.....", ".....##....."]
FISH = ["............", "....####....", "..########.#", ".##e#######.", ".##########.", "..########.#", "....####....", "............"]
FISH_OPEN = ["....####....", "..########.#", ".##e#######.", "...########.", ".....######.", "...########.", "..########.#", "....####...."]
BIRD = ["##........##", "###......###", ".###....###.", "..###..###..", "...######...", "..###o####..", "..########..", "...######...", "....#..#...."]
PAL = lambda c: {"#": c, "o": "pearl", "e": "plum", "f": "yellow", "r": "red"}
# U+1CC02-1CC04 in the code chart: one figure whose head leads in the named direction.
STICK = [".....##.....", "....####....", "....####....", ".....##.....", "..########..", ".#...##...#.", ".....##.....", ".....##.....", "....#..#....", "...#....#...", "..#......#..", ".##......##."]
RAMPS["bombblack"] = dict(highlight="#A294C2", core="#6C5A8E", falloff="#584778", deep="#493964", bounce="#9868B4")


def accent(ramp):
    """Accent cells are lit across the whole sprite; a pale highlight would give matching fins two different colours."""
    rp = RAMPS[ramp]
    return dict(rp, highlight=mix(rp["highlight"], rp["core"], 0.75))


# Matte steel: a hotspot whites out the hull on #FFFFFF.
RAMPS["hull"] = dict(RAMPS["steel"], highlight="#D4DDF2", core="#B9C4E6")


EYE = {"pearl": RAMPS["pearl"]["bounce"], "yellow": RAMPS["yellow"]["core"]}


def sp(stem, name, rows, main, rot=0, flip=False, pal=None, eye=None):
    """`eye` names the cells that are eyes: one flat colour, because light across the sprite gives a pair two colours."""
    pal = pal or PAL(main)
    p = {k: r if k == "#" else accent(r) for k, r in pal.items()}
    flats = {eye: EYE[pal[eye]]} if eye else {}
    sym(f"{stem:x}", f"{name}: a chunky pixel-art sprite in satin {main} blocks")(lambda g: sprite(g, rows, p, rot, flip, flats=flats))


sp(0x1CC00, "up-pointing go-kart", GOKART, "red", pal={"#": "red", "o": "yellow"})
sp(0x1CC01, "right-pointing go-kart", GOKART, "red", rot=1, pal={"#": "red", "o": "yellow"})
sp(0x1CC02, "left-pointing stick figure", STICK, "blue", rot=3)
sp(0x1CC03, "right-pointing stick figure", STICK, "blue", rot=1)
sp(0x1CC04, "down-pointing stick figure", STICK, "blue", rot=2)
sp(0x1CC4A, "flying saucer with beams", SAUCER_BEAMS, "purple", pal={"#": "purple", "o": "yellow"})
sp(0x1CC4B, "flying saucer without beams", SAUCER, "purple", pal={"#": "purple", "o": "yellow"})
sp(0x1CC4C, "alien monster open jaws", MON_OPEN, "green", eye="o")
sp(0x1CC4D, "alien monster closed jaws", MON_CLOSED, "green", eye="o")
sp(0x1CC4E, "alien squid open tentacles", SQUID_OPEN, "teal", eye="o")
sp(0x1CC4F, "alien squid closed tentacles", SQUID_CLOSED, "teal", eye="o")
sp(0x1CC50, "alien crab stepping right", CRAB_R, "orange", eye="o")
sp(0x1CC51, "alien crab stepping left", CRAB_R, "orange", flip=True, eye="o")
sp(0x1CC52, "alien spider crouching", SPIDER_C, "pink", eye="o")
sp(0x1CC53, "alien spider spread", SPIDER_S, "pink", eye="o")
sp(0x1CC54, "alien monster step 1", OCTO_1, "lime", eye="o")
sp(0x1CC55, "alien monster step 2", OCTO_2, "lime", eye="o")
for _k, _n in enumerate(("left-pointing", "up-pointing", "right-pointing", "down-pointing")):
    _r = (3, 0, 1, 2)[_k]
    sp(0x1CC56 + _k, f"{_n} rocket ship", ROCKET, "steel", rot=_r, pal={"#": "hull", "o": "red", "e": "glass", "f": "yellow"})
    sp(0x1CC60 + _k, f"{_n} atomic bomb", BOMB, "slate", rot=_r, pal={"#": "bombblack", "o": "yellow", "r": "red"})
    sp(0x1CC70 + _k, f"{('left', 'up', 'right', 'down')[_k]}-facing snake head with open mouth", SNAKE_OPEN, "green", rot=_r, pal={"#": "green", "e": "yellow"}, eye="e")
    sp(0x1CC74 + _k, f"{('left', 'up', 'right', 'down')[_k]}-facing snake head with closed mouth", SNAKE_CLOSED, "green", rot=_r, pal={"#": "green", "e": "yellow"}, eye="e")
sp(0x1CC64, "mushroom cloud", MUSHROOM, "orange", pal={"#": "orange", "o": "yellow"})
sp(0x1CC92, "left-facing fish", FISH, "blue", pal={"#": "blue", "e": "pearl"}, eye="e")
sp(0x1CC93, "right-facing fish", FISH, "blue", flip=True, pal={"#": "blue", "e": "pearl"}, eye="e")
sp(0x1CC94, "left-facing fish with open mouth", FISH_OPEN, "blue", pal={"#": "blue", "e": "pearl"}, eye="e")
sp(0x1CC95, "right-facing fish with open mouth", FISH_OPEN, "blue", flip=True, pal={"#": "blue", "e": "pearl"}, eye="e")
sp(0x1CC96, "flapping bird", BIRD, "teal", pal={"#": "teal", "o": "pearl"}, eye="o")


@sym("1cc6f", "black neutral face: a plum-black ball with two pearl oval eyes and a straight pearl mouth")
def _(g):
    ball(g, 64, 64, 56, "plum", sh=False, crown=0.5, hem="#9C8CC4")
    dark_rim(g, circ(64, 64, 56))
    for x in (44, 84):
        P(g, ell(x, 53, 8.6, 11.6), "pearl", sh=False, bbox=(x - 8.6, 41.4, x + 8.6, 64.6), gloss=False, flat=True)
    Z(g, ln(42, 90, 86, 90, 8), "pearl", bbox=(38, 84, 90, 96))


for _k, (_n, _a) in enumerate((("left", 180), ("upper", 270), ("right", 0), ("lower", 90))):
    def _pac(g, a=_a):
        s = arc_pt(64, 64, 54, a + 45)
        P(g, f"M 64 64 L {s[0]:.2f} {s[1]:.2f} " + arc(64, 64, 54, a + 45, a + 315, move=False) + " Z", "yellow", sh=False, bbox=(10, 10, 118, 118), gloss=True, crown=0.6)
    sym(f"{0x1CC6B + _k:x}", f"black large circle minus {_n} quarter section: a plump yellow chomping disc with a quarter cut out of its {_n} side")(_pac)
