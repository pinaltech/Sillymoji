"""Sillymoji Extended set, wave 18 (Spec 27.2): the rest of Currency Symbols, Number Forms, Supplemental Arrows-A, Runic and Counting Rod
Numerals, plus a hand-picked second set of Egyptian hieroglyphs.  Each family reuses the look of its siblings from earlier waves.

Outlines are SIL OFL Noto glyphs (extract.py --target fonts9 -> font_data9.py); the four newest currency signs are drawn from the 18.0 chart."""
from waves.wave1_games import *  # noqa: F401,F403
from waves.wave1_games import text_shape
from waves.wave2_board_astro import Z, ln, pol, strk
from waves import hiero
from waves.wave5_pictographs import tablet
from objlib import *  # noqa: F401,F403
from reg import sym
import symlib
from data import font_data9
from data import wave18_table as T

for _ch, _g in font_data9.GLYPHS.items():
    symlib.GLYPHS.setdefault(_ch, _g)


def coin(g, ramp, sign):
    ball(g, 64, 64, 56, ramp, sh=False, crown=0.6)
    Z(g, Shape().ring(64, 64, 47, 3.2), "pearl", bbox=(14, 14, 114, 114), op=0.5)
    P(g, sign, "pearl", sh=False, bbox=(30, 30, 98, 98), gloss=False, flat=True)


# Shapes below are in a 400-unit box measured on the code chart.
def riyal():
    return (pol([(128, 30), (167, 0), (167, 292), (134, 340), (0, 368), (10, 326), (128, 300)], 6) + pol([(30, 222), (357, 153), (349, 198), (20, 266)], 6)
            + pol([(210, 52), (250, 20), (250, 262), (356, 240), (347, 285), (210, 312)], 6) + pol([(222, 354), (356, 326), (348, 370), (212, 398)], 6))


def rufiyaa():
    return strk("M 30 225 C 90 215 130 185 205 140 C 240 118 250 95 280 76 L 382 18", 54) + strk("M 168 112 L 268 152 M 240 60 L 338 102", 50)


def dirham():
    return ln(75, 20, 75, 335, 54) + strk("M 18 14 H 150 C 265 14 322 90 322 178 C 322 266 265 341 150 341 H 18", 42) + ln(14, 136, 386, 136, 38) + ln(14, 219, 386, 219, 38)


def omani():
    return strk("M 238 100 C 205 55 175 28 135 30 C 70 34 38 100 42 190 C 48 270 100 335 190 366", 48) + pol([(0, 200), (263, 200), (263, 264), (0, 264)], 6) \
        + pol([(0, 335), (263, 335), (263, 399), (0, 399)], 6)


def boxed(shape, size):
    x0, y0, x1, y1 = shape.bbox()
    k = size / max(x1 - x0, y1 - y0)
    return shape.tf(mm(T_(64, 64), mm(S(k), T_(-(x0 + x1) / 2, -(y0 + y1) / 2))))


T_ = symlib.T
for _cp, _r in T.COINS.items():
    sym(f"{_cp:x}", f"{T.name(_cp)}: a {_r} coin with a pearl currency sign")(lambda g, cp=_cp, r=_r: coin(g, r, text_shape(chr(cp), 64, 64, 58, "box", 1.4)))
for _cp, _fn in zip(T.COINS_DRAWN, (riyal, rufiyaa, dirham, omani)):
    _r = T.COINS_DRAWN[_cp][1]
    sym(f"{_cp:x}", f"{T.name(_cp)}: a {_r} coin with a pearl currency sign")(lambda g, r=_r, fn=_fn: coin(g, r, boxed(fn(), 60)))


def bare(cps, ramp, size, grow, what):
    for cp in cps:
        sym(f"{cp:x}", f"{T.name(cp)}: a satin {ramp} {what}")(
            lambda g, cp=cp: Z(g, text_shape(chr(cp), 64, 64, size, "box", grow), ramp, bbox=(12, 12, 116, 116), gloss=False))


bare(T.FRACTIONS, "orange", 104, 1.6, "fraction")
bare(T.ROMAN_UPPER, "purple", 100, 1.0, "Roman numeral")
bare(T.ROMAN_LOWER, "blue", 100, 1.0, "Roman numeral")
bare(T.TURNED, "teal", 96, 1.0, "digit")

def long_arrow(left, right, bar):
    """Drawn: the font's long arrows have hairline shafts and heads too small for 16px."""
    s = ln(14, 64, 114, 64, 11)
    for on, x, k in ((left, 14, 1), (right, 114, -1)):
        if on:
            s = s + strk(f"M {x + k * 24} 40 L {x} 64 L {x + k * 24} 88", 11)
        elif bar:
            s = s + ln(x, 44, x, 84, 11)
    return s


for _cp, (_a, _b, _c) in T.SINGLE.items():
    sym(f"{_cp:x}", f"{T.name(_cp)}: a satin blue arrow")(lambda g, s=long_arrow(_a, _b, _c): Z(g, s, "blue", bbox=(8, 34, 120, 94), gloss=False))
bare([c for c in T.ARROWS if c not in T.SINGLE and c != 0x27FF], "blue", 102, 3.8, "arrow")


def squiggle():
    """Drawn: the font's six teeth fuse into a saw band at 24px."""
    d, x, w, a = "M 13 64", 13.0, 15.4, 20
    for i in range(5):
        y = 64 - a if i % 2 == 0 else 64 + a
        d += f" C {x + w * .36:.1f} {y} {x + w * .64:.1f} {y} {x + w:.1f} 64"
        x += w
    return Shape().stroke(d + " L 113 64", 11) + Shape().stroke("M 92 40 L 116 64 L 92 88", 11)


sym("27ff", f"{T.name(0x27FF)}: a satin blue arrow with a wavy shaft")(lambda g: Z(g, squiggle(), "blue", bbox=(8, 34, 120, 94), gloss=False))

# (size, centre y): punctuation and the short-twig staves would otherwise be blown up to the height of a full letter
RUNE_FIT = {0x16EB: (24, 64), 0x16EC: (52, 64), 0x16ED: (40, 64), 0x16CC: (34, 48), 0x16CD: (40, 51), 0x16E7: (34, 80)}
for _cp in T.RUNES:
    def _rune(g, cp=_cp):
        P(g, rr(12, 8, 104, 112, 30), "rock", sh=True, bbox=(12, 8, 116, 120), gloss=True)
        size, y = RUNE_FIT.get(cp, (66, 64))
        Z(g, text_shape(chr(cp), 64, y, size, "box", 2.0), "yellow")
    sym(f"{_cp:x}", f"{T.name(_cp)}: a satin yellow rune on a rounded stone")(_rune)

# Every rod edge sits on the 8px grid, so digits stay countable at 16px.
# count -> (thickness, first edge, pitch) across the 80px span 24..104
ROD_STACK = {1: (16, 56, 0), 2: (16, 40, 32), 3: (16, 32, 24), 4: (8, 24, 24), 5: (8, 24, 16)}
# parallel rods under or beside the five-rod of 6-9 -> (thickness, far edge, pitch)
ROD_UNDER = {1: (16, 104, 0), 2: (16, 104, 24), 3: (8, 104, 16), 4: (8, 104, 16)}


def rods(tens, digit):
    """(x, y, w, h) per rod: unit digits lie flat, tens digits are the same count stood upright."""
    if digit <= 5:
        t, first, pitch = ROD_STACK[digit]
        flat = [(24, first + i * pitch, 80, t) for i in range(digit)]
        return [(y, x, h, w) for x, y, w, h in flat] if tens else flat
    n = digit - 5
    if tens:  # five-rod on top, upright rods below it
        t, first, pitch = ROD_STACK[n]
        return [(24, 24, 80, 16)] + [(first + i * pitch, 40, t, 64) for i in range(n)]
    t, edge, pitch = ROD_UNDER[n]
    top = edge - t - (n - 1) * pitch
    return [(56, 24, 16, top - 24)] + [(24, edge - t - i * pitch, 80, t) for i in range(n)]


for _i, _cp in enumerate(T.RODS):
    def _rod(g, tens=_i >= 9, digit=_i % 9 + 1):
        tablet(g)
        s = Shape()
        for x, y, w, h in rods(tens, digit):
            s = s + Shape().fill(rr(x, y, w, h, 3))
        Z(g, s, "navy", bbox=(24, 24, 104, 104), gloss=False, crown=0.15)
    sym(f"{_cp:x}", f"{T.name(_cp)}: satin navy rods on a pearl tablet")(_rod)

for _cp in T.HIEROGLYPHS:
    def _hi(g, cp=_cp):
        P(g, rr(12, 12, 104, 104, 26), "navy", sh=True, bbox=(12, 12, 116, 116), gloss=True)
        if cp in (0x13216, 0x13250):  # water and house signs: few long lines that already read
            Z(g, text_shape(chr(cp), 64, 64, 76, "box", 3.0), "gold", bbox=(26, 26, 102, 102))
        else:
            hiero.sign(g, cp)
    sym(f"{_cp:x}", f"{T.name(_cp)}: a satin gold hieroglyph on a lapis-blue rounded tablet")(_hi)
