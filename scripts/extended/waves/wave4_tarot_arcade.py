"""Sillymoji Extended set, wave 4 (Spec 27.2): legal/licensing marks, proto-emoji & East Asian classics, Egyptian hieroglyphs,
minor bodies, status marks & fleurons, Tarot trumps, Unicode 16 retro-arcade sprites (pixel art)."""
import math
from waves.wave1_games import *  # noqa: F401,F403
from waves.wave1_games import INK, text_shape, rr_d, kanji
from waves.wave2_board_astro import Z, ln, strk, pol, crescent_d, crown_d  # noqa: F401
from waves.wave2_board_astro import crown_d  # noqa: F401,F811
from waves.wave3_retro_xiangqi import *  # noqa: F401,F403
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
    Z(g, Shape().ring(64, 64, 45, 8), "plum", bbox=(14, 14, 114, 114))


def c_arc(cx, cy, r, w, left=False):
    return strk(arc(cx, cy, r, 230, 490) if left else arc(cx, cy, r, 50, 310), w)


@sym("1f12f", "copyleft: a pearl disc with a plum ring around a mirrored letter C")
def _(g):
    disc_plate(g)
    Z(g, c_arc(64, 64, 22, 9, left=True), "plum", bbox=(38, 38, 90, 90))


@sym("1f16d", "creative commons: a pearl disc with a plum ring around two small letter Cs")
def _(g):
    disc_plate(g)
    Z(g, c_arc(48, 64, 15, 7.5) + c_arc(80, 64, 15, 7.5), "plum", bbox=(28, 44, 100, 84))


@sym("1f16e", "public domain zero: a pearl disc with a plum ring around an oval zero crossed by a slash")
def _(g):
    disc_plate(g)
    Z(g, Shape().stroke(ell(64, 64, 15, 22), 8) + ln(46, 86, 82, 42, 7), "plum", bbox=(40, 38, 90, 90))


@sym("1f16f", "attribution: a pearl disc with a plum ring around a plump person pictogram")
def _(g):
    disc_plate(g)
    P(g, circ(64, 38, 9), "plum", sh=False, bbox=(55, 29, 73, 47), gloss=True)
    P(g, rr(48, 50, 32, 34, 7), "plum", sh=False, bbox=(48, 50, 80, 84), gloss=True)
    P(g, rr(56, 80, 16, 20, 4), "plum", sh=False, bbox=(56, 80, 72, 100), gloss=True)


@sym("1f10e", "share-alike: a pearl disc with a plum ring around a circular arrow")
def _(g):
    disc_plate(g)
    Z(g, strk(arc(64, 64, 24, -60, 228), 9) + arrowhead(50, 44, 0.77, -0.64, 18, 13), "plum", bbox=(34, 34, 94, 94))


@sym("1f10f", "non-commercial: a pearl disc with a plum ring around a dollar sign struck by a slash")
def _(g):
    disc_plate(g)
    Z(g, text_shape("$", 64, 64, 46, "cap", 1.6) + ln(40, 90, 88, 38, 7), "plum", bbox=(36, 34, 92, 94))


@sym("2117", "sound recording copyright: a blue ring around a bold letter P")
def _(g):
    Z(g, Shape().ring(64, 64, 48, 10) + text_shape("P", 64, 64, 54, "cap", 2.2), "blue", bbox=(12, 12, 116, 116))


@sym("211e", "prescription: a bold green letter R with a slash across its leg")
def _(g):
    Z(g, text_shape("R", 62, 62, 82, "cap", 2.4) + ln(66, 86, 104, 116, 11), "green", bbox=(14, 14, 116, 120))


# ------------------------------------------------------------------------------ 2. proto-emoji & East Asian classics
@sym("3020", "postal mark face: a smiling yellow face wearing a red postal cap marked with the white postal sign")
def _(g):
    ball(g, 64, 72, 48, "yellow", sh=False, crown=0.6)
    P(g, "M 18 56 C 16 18 112 18 110 56 C 90 48 38 48 18 56 Z", "red", sh=True, bbox=(16, 18, 112, 58), gloss=True)
    P(g, rr(14, 52, 100, 10, 5), "red", sh=True, bbox=(14, 52, 114, 62), gloss=True)
    I(g, ln(54, 34, 74, 34, 4).prims and (Shape().line(54, 32, 74, 32, 4) + Shape().line(56, 40, 72, 40, 4) + Shape().line(64, 40, 64, 48, 4)), "#FFFFFF")
    for x in (46, 82):
        P(g, ell(x, 82, 5.5, 8), "plum", sh=False, bbox=(x - 6, 74, x + 6, 90), gloss=False, flat=True)
    Z(g, strk("M 42 100 Q 64 116 86 100", 6), "plum", bbox=(38, 96, 90, 112))


@sym("3012", "postal mark: a red Japanese postal sign made of two horizontal bars over a stem")
def _(g):
    Z(g, ln(22, 34, 106, 34, 14) + ln(30, 60, 98, 60, 14) + ln(64, 60, 64, 116, 14), "red", bbox=(14, 26, 114, 122))


@sym("3004", "JIS mark: a blue ring around the letters JIS")
def _(g):
    Z(g, Shape().ring(64, 64, 48, 10), "blue", bbox=(12, 12, 116, 116))
    Z(g, text_shape("JIS", 64, 64, 28, "cap", 1.8), "blue", bbox=(26, 46, 102, 82))


@sym("26fb", "Japanese bank: a gold coin with a square hole and a raised rim")
def _(g):
    P(g, circ(64, 64, 54), "gold", hem=False, sh=True, bbox=(10, 10, 118, 118), gloss=True)
    Z(g, Shape().ring(64, 64, 44, 5), "yellow", bbox=(14, 14, 114, 114), op=0.8)
    P(g, rr(44, 44, 40, 40, 5), "brown", sh=False, bbox=(44, 44, 84, 84), gloss=False, flat=True)


@sym("26fc", "headstone: a grey-blue rounded gravestone with an engraved cross on a green mound")
def _(g):
    P(g, "M 30 112 V 46 C 30 20 98 20 98 46 V 112 Z", "storm", hem=True, sh=True, bbox=(30, 18, 98, 112), gloss=True)
    Z(g, ln(64, 40, 64, 84, 8) + ln(50, 54, 78, 54, 8), "steel", bbox=(46, 36, 82, 88))
    P(g, "M 6 116 C 20 100 44 100 64 104 C 84 100 108 100 122 116 Z", "green", sh=False, bbox=(6, 100, 122, 116), gloss=True)


for _cp, _ch, _n in ((0x1F260, "福", "Fu (fortune)"), (0x1F261, "祿", "Lu (prosperity)"), (0x1F262, "壽", "Shou (longevity)"), (0x1F263, "喜", "Xi (joy)"),
                     (0x1F264, "囍", "Shuangxi (double happiness)"), (0x1F265, "財", "Cai (wealth)")):
    def _med(g, ch=_ch):
        ball(g, 64, 64, 56, "red", sh=False, crown=0.6)
        Z(g, Shape().ring(64, 64, 47, 4), "gold", bbox=(14, 14, 114, 114))
        kanji(g, ch, 64, 64, 60, "gold", 1.8)
    sym(f"{_cp:x}", f"rounded symbol for {_n}: a glossy red medallion with a thin gold ring and the gold character {_ch}")(_med)


# ------------------------------------------------------------------------------ 3. Egyptian hieroglyphs
for _cp, _n in ((0x13080, "eye of Horus"), (0x132F9, "ankh"), (0x131FC, "five-pointed star"), (0x130E0, "sitting cat"), (0x13153, "owl"),
                (0x1318F, "frog"), (0x13188, "lizard"), (0x13189, "turtle"), (0x1319D, "fish")):
    def _hi(g, ch=chr(_cp)):
        P(g, rr(12, 12, 104, 104, 26), "navy", hem=False, sh=True, bbox=(12, 12, 116, 116), gloss=True)
        Z(g, text_shape(ch, 64, 64, 76, "box", 1.2), "gold", bbox=(26, 26, 102, 102))
    sym(f"{_cp:x}", f"egyptian hieroglyph {_n}: a satin gold hieroglyph on a lapis-blue rounded tablet")(_hi)


# ------------------------------------------------------------------------------ 4. minor bodies
@sym("26b3", "ceres: a green open arc like a sickle above a stem with a crossbar")
def _(g):
    Z(g, strk(arc(60, 50, 30, 40, 320), 10) + ln(60, 80, 60, 116, 10) + ln(42, 100, 78, 100, 10), "green", bbox=(24, 14, 100, 122))


@sym("26b4", "pallas: a teal diamond above a stem with a crossbar")
def _(g):
    Z(g, Shape().stroke(rpoly([(64, 8), (92, 38), (64, 68), (36, 38)], 3), 10) + ln(64, 68, 64, 118, 10) + ln(44, 96, 84, 96, 10), "teal", bbox=(26, 2, 102, 122))


@sym("26b5", "juno: a pink six-armed star above a stem with a crossbar")
def _(g):
    s = Shape()
    for a in (90, 30, -30):
        s = s + ln(64 + 26 * math.cos(math.radians(a)), 38 + 26 * math.sin(math.radians(a)), 64 - 26 * math.cos(math.radians(a)), 38 - 26 * math.sin(math.radians(a)), 9)
    Z(g, s + ln(64, 66, 64, 118, 10) + ln(44, 96, 84, 96, 10), "pink", bbox=(32, 6, 96, 122))


@sym("26b6", "vesta: an orange hearth cup with a stem and a crossbar")
def _(g):
    Z(g, strk("M 32 18 V 42 Q 32 62 64 62 Q 96 62 96 42 V 18", 10) + ln(64, 62, 64, 118, 10) + ln(44, 98, 84, 98, 10), "orange", bbox=(24, 10, 104, 122))


@sym("26b7", "chiron: a brown ring at the bottom of a stem with two angled arms")
def _(g):
    Z(g, Shape().ring(64, 98, 15, 9) + ln(64, 84, 64, 14, 10) + ln(64, 50, 94, 20, 10) + ln(64, 50, 94, 80, 10), "brown", bbox=(30, 6, 106, 120))


@sym("26b8", "black moon lilith: a plum crescent above a stem with a crossbar")
def _(g):
    P(g, crescent_d(58, 36, 28, 78, 24), "purple", sh=False, bbox=(30, 8, 86, 64), gloss=True)
    Z(g, ln(64, 66, 64, 118, 10) + ln(44, 96, 84, 96, 10), "purple", bbox=(38, 62, 90, 122))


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


@sym("26b2", "neuter: a teal ring with a stem running diagonally to the lower left")
def _(g):
    Z(g, Shape().ring(72, 48, 28, 10) + ln(52, 68, 20, 108, 10), "teal", bbox=(10, 12, 112, 116))


@sym("2bd1", "uncertainty sign: an orange symbol of doubt")
def _(g):
    Z(g, text_shape("\u2bd1", 64, 64, 100, "box", 2.0), "orange", bbox=(14, 14, 114, 114))


@sym("2621", "caution sign: a yellow dangerous-bend symbol")
def _(g):
    Z(g, text_shape("\u2621", 64, 64, 100, "box", 2.0), "yellow", bbox=(14, 14, 114, 114))


@sym("2766", "floral heart: a rose floral heart fleuron")
def _(g):
    Z(g, text_shape("\u2766", 64, 64, 104, "box", 1.6), "rose", bbox=(10, 10, 118, 118))


@sym("2767", "rotated floral heart bullet: a green rotated floral heart fleuron")
def _(g):
    Z(g, text_shape("\u2767", 64, 64, 104, "box", 1.6), "green", bbox=(10, 10, 118, 118))


# ------------------------------------------------------------------------------ 6. Tarot trumps  U+1F0E0-1F0F5
TAROT = ["the fool", "the magician", "the high priestess", "the empress", "the emperor", "the hierophant", "the lovers", "the chariot", "strength",
         "the hermit", "wheel of fortune", "justice", "the hanged man", "death", "temperance", "the devil", "the tower", "the star", "the moon", "the sun",
         "judgement", "the world"]
ROMAN = ["0", "I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X", "XI", "XII", "XIII", "XIV", "XV", "XVI", "XVII", "XVIII", "XIX", "XX", "XXI"]


def spokes(n, cx, cy, r0, r1, w, off=0):
    s = Shape()
    for i in range(n):
        a = math.radians(off + i * 360 / n)
        s = s + ln(cx + r0 * math.cos(a), cy + r0 * math.sin(a), cx + r1 * math.cos(a), cy + r1 * math.sin(a), w)
    return s


def ic_fool(g):
    Z(g, strk("M 64 70 V 90 M 64 90 L 52 106 M 64 90 L 76 106 M 64 76 L 46 84 M 64 76 L 84 64", 6), "blue", bbox=(40, 58, 90, 110))
    P(g, circ(64, 60, 8), "yellow", sh=False, bbox=(56, 52, 72, 68), gloss=True)
    P(g, circ(84, 44, 8), "gold", sh=False, bbox=(76, 36, 92, 52), gloss=True)


def ic_magician(g):
    Z(g, Shape().ring(52, 58, 11, 6) + Shape().ring(76, 58, 11, 6), "purple", bbox=(36, 44, 92, 72))
    Z(g, ln(64, 76, 64, 108, 6), "gold", bbox=(60, 72, 68, 110))
    P(g, star_d(64, 74, 7, 0.5, 5, 1), "yellow", sh=False, bbox=(56, 66, 72, 82), gloss=True)


def ic_priestess(g):
    P(g, crescent_d(58, 72, 26, 78, 22), "blue", sh=False, bbox=(32, 46, 78, 98), gloss=True)
    P(g, rr(36, 100, 8, 8, 2), "slate", sh=False, bbox=(36, 100, 44, 108), flat=True)
    P(g, rr(84, 100, 8, 8, 2), "slate", sh=False, bbox=(84, 100, 92, 108), flat=True)
    P(g, circ(80, 72, 8), "pearl", sh=False, bbox=(72, 64, 88, 80), gloss=True)


def ic_empress(g):
    Z(g, venus_(64, 62, 18, 40, 8), "pink", bbox=(40, 40, 88, 112))


def ic_emperor(g):
    P(g, crown_d(64, 62, 1.4), "gold", sh=False, bbox=(40, 40, 88, 80), gloss=True)
    Z(g, ln(64, 82, 64, 108, 8) + ln(50, 92, 78, 92, 8), "red", bbox=(46, 80, 82, 112))


def ic_hierophant(g):
    Z(g, ln(64, 40, 64, 108, 7) + ln(52, 54, 76, 54, 7) + ln(46, 70, 82, 70, 7) + ln(40, 86, 88, 86, 7), "purple", bbox=(34, 36, 94, 112))


def ic_lovers(g):
    P(g, Shape().fill(heart_d(54, 66, 14)), "red", sh=True, bbox=(36, 50, 74, 86), gloss=True)
    P(g, Shape().fill(heart_d(76, 88, 14)), "pink", sh=True, bbox=(58, 72, 96, 108), gloss=True)


def ic_chariot(g):
    Z(g, Shape().ring(64, 72, 24, 7) + spokes(4, 64, 72, 0, 24, 6, 45), "orange", bbox=(36, 44, 92, 100))


def ic_strength(g):
    Z(g, Shape().ring(50, 70, 13, 7) + Shape().ring(78, 70, 13, 7), "gold", bbox=(30, 54, 98, 86))
    P(g, circ(64, 98, 7), "orange", sh=False, bbox=(56, 90, 72, 106), gloss=True)


def ic_hermit(g):
    P(g, rr(48, 58, 32, 42, 7), "glass", hem=True, sh=True, bbox=(48, 58, 80, 100), gloss=True)
    P(g, star_d(64, 80, 11, 0.5, 5, 1), "yellow", sh=False, bbox=(52, 68, 76, 92), gloss=True)
    Z(g, strk("M 54 58 Q 64 40 74 58", 5) + ln(94, 44, 94, 108, 6), "brown", bbox=(48, 38, 100, 110))


def ic_wheel(g):
    Z(g, Shape().ring(64, 72, 26, 7) + spokes(8, 64, 72, 0, 26, 4.5), "teal", bbox=(34, 42, 94, 102))
    P(g, circ(64, 72, 7), "gold", sh=False, bbox=(57, 65, 71, 79), gloss=True)


def ic_justice(g):
    Z(g, ln(38, 54, 90, 54, 5) + ln(64, 46, 64, 108, 6) + ln(46, 108, 82, 108, 6), "gold", bbox=(34, 42, 94, 112))
    for x in (38, 90):
        Z(g, strk(f"M {x} 54 L {x - 12} 78 M {x} 54 L {x + 12} 78", 3), "gold", bbox=(x - 14, 52, x + 14, 80))
        P(g, f"M {x - 14} 78 H {x + 14} C {x + 14} 94 {x - 14} 94 {x - 14} 78 Z", "gold", sh=False, bbox=(x - 14, 78, x + 14, 90), gloss=True)


def ic_hanged(g):
    Z(g, ln(40, 42, 88, 42, 6) + ln(64, 42, 64, 54, 4), "brown", bbox=(36, 38, 92, 58))
    Z(g, strk("M 64 54 V 82 M 64 82 L 52 62 M 64 82 L 76 62 M 64 62 L 46 74 M 64 62 L 82 74", 6), "blue", bbox=(40, 54, 90, 90))
    P(g, circ(64, 94, 8), "yellow", sh=False, bbox=(56, 86, 72, 102), gloss=True)


def ic_death(g):
    P(g, circ(64, 68, 22), "plum", sh=True, bbox=(42, 46, 86, 90), gloss=True)
    P(g, rr(52, 82, 24, 18, 5), "plum", sh=True, bbox=(52, 82, 76, 100), gloss=True)
    for x in (55, 73):
        P(g, circ(x, 68, 6), "pearl", sh=False, bbox=(x - 6, 62, x + 6, 74), flat=True)
    I(g, "M 58 94 V 100 M 64 94 V 100 M 70 94 V 100", "#CDD4EE", w=2.4)


def ic_temperance(g):
    P(g, "M 38 44 H 64 L 60 66 H 42 Z", "gold", sh=True, bbox=(38, 44, 64, 66), gloss=True)
    P(g, "M 64 84 H 90 L 86 106 H 68 Z", "blue", sh=True, bbox=(64, 84, 90, 106), gloss=True)
    Z(g, strk("M 52 66 C 56 80 70 70 78 84", 4), "glass", bbox=(48, 62, 82, 88))


def ic_devil(g):
    pts = [(64 + 24 * math.cos(math.radians(90 + i * 72)), 74 + 24 * math.sin(math.radians(90 + i * 72))) for i in range(5)]
    Z(g, Shape().stroke(poly_d([pts[i] for i in (0, 2, 4, 1, 3)]), 6) + Shape().ring(64, 74, 30, 5), "red", bbox=(32, 42, 96, 106))


def ic_tower(g):
    P(g, "M 48 108 V 62 H 44 V 48 H 54 V 54 H 60 V 48 H 68 V 54 H 74 V 48 H 84 V 62 H 80 V 108 Z", "brick", sh=True, bbox=(44, 48, 84, 108), gloss=True, r=1.5)
    for y in (72, 90):
        P(g, rr(60, y, 8, 10, 3), "navy", sh=False, bbox=(60, y, 68, y + 10), flat=True)
    P(g, bolt_d(88, 54, 1.0), "yellow", sh=True, bbox=(74, 38, 104, 78), gloss=True)


def ic_star(g):
    P(g, star_d(64, 70, 24, 0.45, 8, 2), "yellow", sh=False, bbox=(40, 46, 88, 94), gloss=True)
    for x, y in ((42, 98), (86, 98)):
        P(g, star_d(x, y, 8, 0.5, 5, 1), "teal", sh=False, bbox=(x - 8, y - 8, x + 8, y + 8), gloss=True)


def ic_moon(g):
    P(g, crescent_d(60, 66, 24, 78, 20), "blue", sh=False, bbox=(36, 42, 80, 90), gloss=True)
    for x, y in ((50, 100), (66, 106), (82, 98)):
        P(g, circ(x, y, 4.5), "glass", sh=False, bbox=(x - 5, y - 5, x + 5, y + 5), gloss=True)


def ic_sun(g):
    Z(g, spokes(8, 64, 72, 22, 32, 6, 22), "orange", bbox=(30, 38, 98, 106))
    ball(g, 64, 72, 17, "yellow", sh=False, crown=0.5)


def ic_judgement(g):
    P(g, "M 40 92 L 84 60 V 104 Z", "gold", sh=True, bbox=(40, 60, 84, 104), gloss=True, r=2)
    Z(g, strk(arc(84, 82, 12, -50, 50), 4) + strk(arc(84, 82, 22, -50, 50), 4), "yellow", bbox=(80, 56, 108, 108))


def ic_world(g):
    Z(g, Shape().ring(64, 72, 28, 8), "green", bbox=(32, 40, 96, 104))
    P(g, star_d(64, 72, 14, 0.45, 5, 1.5), "gold", sh=False, bbox=(50, 58, 78, 86), gloss=True)


ICONS = [ic_fool, ic_magician, ic_priestess, ic_empress, ic_emperor, ic_hierophant, ic_lovers, ic_chariot, ic_strength, ic_hermit, ic_wheel,
         ic_justice, ic_hanged, ic_death, ic_temperance, ic_devil, ic_tower, ic_star, ic_moon, ic_sun, ic_judgement, ic_world]


def tarot(g, i):
    P(g, rr(22, 6, 84, 116, 11), "pearl", hem=True, sh=True, bbox=(22, 6, 106, 122), gloss=False)
    I(g, Shape().stroke(rr_d(29, 13, 70, 102, 7), 2.4), "#C98A55", op=0.6)
    P(g, text_shape(ROMAN[i], 64, 27, 11, "cap", 0.7), "plum", sh=False, bbox=(40, 20, 88, 34), gloss=False, flat=True)
    ICONS[i](g)


for _i in range(22):
    sym(f"{0x1F0E0 + _i:x}", f"tarot {'trump ' + ROMAN[_i] if _i else 'fool'} {TAROT[_i]}: a pearl tarot card with a gold frame, a plum Roman numeral and a satin pictogram")(lambda g, i=_i: tarot(g, i))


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


def sprite(g, rows, pal, rot=0, flip=False, cell=9):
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
        if s.prims:
            P(g, s, ramp, sh=False, bbox=None, gloss=(ch == "#"), flat=(ch != "#"))


GOKART = ["..##....##..", ".##..##..##.", ".##.#oo#.##.", ".##.####.##.", "....####....", "....####....", ".....##.....", "...######...", ".##.####.##.", ".##.####.##.", ".##..##..##.", ".##......##."]
STICK_DOWN = [".....##.....", "....####....", "....####....", ".....##.....", "..########..", ".#..####..#.", ".#..####..#.", "....#..#....", "....#..#....", "....#..#....", "...##..##...", "...##..##..."]
STICK_LEFT = ["....##......", "...####.....", "...####.....", "....##......", "....##......", "...####.....", "..#.##.#....", "..#.##.#....", "....##......", "...#..#.....", "..#....#....", ".##....##..."]
SAUCER = ["....####....", "..########..", ".##########.", "############", ".#o#o#o#o##.", "..###..###.."]
SAUCER_BEAMS = SAUCER + ["..o..oo..o..", ".o...oo...o.", "o....oo....o"]
MON_OPEN = ["..#.....#..", "...#...#...", "..#######..", ".##o###o##.", "###########", "#.#######.#", "#.#.....#.#", "...##.##..."]
MON_CLOSED = ["..#.....#..", "#..#...#..#", "#.#######.#", "###o###o###", "###########", ".#########.", "..#.....#..", ".#.......#."]
SQUID_OPEN = ["....###....", "..#######..", ".#########.", "###o###o###", "###########", "..##.#.##..", ".#..#.#..#.", "#..#...#..#"]
SQUID_CLOSED = ["....###....", "..#######..", ".#########.", "###o###o###", "###########", "...##.##...", "..#..#..#..", "...#.....#."]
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
FISH_OPEN = ["............", "....####....", "..########.#", "..#e#######.", "..##########", "..#########.", "....####..#.", "............"]
BIRD = ["##........##", "###......###", ".###....###.", "..###..###..", "...######...", "..###o####..", "..########..", "...######...", "....#..#...."]
PAL = lambda c: {"#": c, "o": "pearl", "e": "plum", "f": "yellow", "r": "red"}


def sp(stem, name, rows, main, rot=0, flip=False, pal=None):
    p = pal or PAL(main)
    sym(f"{stem:x}", f"{name}: a chunky pixel-art sprite in satin {main} blocks")(lambda g: sprite(g, rows, p, rot, flip))


sp(0x1CC00, "up-pointing go-kart", GOKART, "red", pal={"#": "red", "o": "yellow"})
sp(0x1CC01, "right-pointing go-kart", GOKART, "red", rot=1, pal={"#": "red", "o": "yellow"})
sp(0x1CC02, "left-pointing stick figure", STICK_LEFT, "blue")
sp(0x1CC03, "right-pointing stick figure", STICK_LEFT, "blue", flip=True)
sp(0x1CC04, "down-pointing stick figure", STICK_DOWN, "blue")
sp(0x1CC4A, "flying saucer with beams", SAUCER_BEAMS, "purple", pal={"#": "purple", "o": "yellow"})
sp(0x1CC4B, "flying saucer without beams", SAUCER, "purple", pal={"#": "purple", "o": "yellow"})
sp(0x1CC4C, "alien monster open jaws", MON_OPEN, "green")
sp(0x1CC4D, "alien monster closed jaws", MON_CLOSED, "green")
sp(0x1CC4E, "alien squid open tentacles", SQUID_OPEN, "teal")
sp(0x1CC4F, "alien squid closed tentacles", SQUID_CLOSED, "teal")
sp(0x1CC50, "alien crab stepping right", CRAB_R, "orange")
sp(0x1CC51, "alien crab stepping left", CRAB_R, "orange", flip=True)
sp(0x1CC52, "alien spider crouching", SPIDER_C, "pink")
sp(0x1CC53, "alien spider spread", SPIDER_S, "pink")
sp(0x1CC54, "alien monster step 1", OCTO_1, "lime")
sp(0x1CC55, "alien monster step 2", OCTO_2, "lime")
for _k, _n in enumerate(("left-pointing", "up-pointing", "right-pointing", "down-pointing")):
    _r = (3, 0, 1, 2)[_k]
    sp(0x1CC56 + _k, f"{_n} rocket ship", ROCKET, "steel", rot=_r, pal={"#": "steel", "o": "red", "e": "glass", "f": "yellow"})
    sp(0x1CC60 + _k, f"{_n} atomic bomb", BOMB, "plum", rot=_r, pal={"#": "plum", "o": "yellow", "r": "red"})
    sp(0x1CC70 + _k, f"{('left', 'up', 'right', 'down')[_k]}-facing snake head with open mouth", SNAKE_OPEN, "green", rot=_r, pal={"#": "green", "e": "yellow"})
    sp(0x1CC74 + _k, f"{('left', 'up', 'right', 'down')[_k]}-facing snake head with closed mouth", SNAKE_CLOSED, "green", rot=_r, pal={"#": "green", "e": "yellow"})
sp(0x1CC64, "mushroom cloud", MUSHROOM, "orange", pal={"#": "orange", "o": "yellow"})
sp(0x1CC92, "left-facing fish", FISH, "blue", pal={"#": "blue", "e": "pearl"})
sp(0x1CC93, "right-facing fish", FISH, "blue", flip=True, pal={"#": "blue", "e": "pearl"})
sp(0x1CC94, "left-facing fish with open mouth", FISH_OPEN, "blue", pal={"#": "blue", "e": "pearl"})
sp(0x1CC95, "right-facing fish with open mouth", FISH_OPEN, "blue", flip=True, pal={"#": "blue", "e": "pearl"})
sp(0x1CC96, "flapping bird", BIRD, "teal", pal={"#": "teal", "o": "pearl"})


@sym("1cc6f", "black neutral face: a glossy plum-black ball with two pearl oval eyes and a straight pearl mouth")
def _(g):
    ball(g, 64, 64, 56, "plum", sh=False, crown=0.5)
    for x in (44, 84):
        P(g, ell(x, 52, 7, 11), "pearl", sh=False, bbox=(x - 7, 41, x + 7, 63), gloss=False, flat=True)
    Z(g, ln(42, 90, 86, 90, 8), "pearl", bbox=(38, 84, 90, 96))


for _k, (_n, _a) in enumerate((("left", 180), ("upper", 270), ("right", 0), ("lower", 90))):
    def _pac(g, a=_a):
        s = arc_pt(64, 64, 54, a + 45)
        P(g, f"M 64 64 L {s[0]:.2f} {s[1]:.2f} " + arc(64, 64, 54, a + 45, a + 315, move=False) + " Z", "yellow", sh=False, bbox=(10, 10, 118, 118), gloss=True, crown=0.6)
    sym(f"{0x1CC6B + _k:x}", f"black large circle minus {_n} quarter section: a plump yellow chomping disc with a quarter cut out of its {_n} side")(_pac)
