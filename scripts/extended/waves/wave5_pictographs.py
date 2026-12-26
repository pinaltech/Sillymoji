"""Sillymoji Extended set, wave 5 (Spec 27.2): skipped official-block pictographs, tech badges, stars & florals, retro office/webdings,
keyboard & circuit glyphs, sheet music, world currencies, I Ching trigrams and Phaistos pictographs.

Pictograph outlines come from SIL OFL fonts (see extract_fonts2.py / font_data2.py); the satin colour, tablets, coins and badges are drawn here."""
import math
import re
from waves.wave1_games import *  # noqa: F401,F403
from waves.wave1_games import INK, text_shape, rr_d
from waves.wave2_board_astro import Z, ln, strk, pol, roof_ribs  # noqa: F401
from objlib import *  # noqa: F401,F403
from reg import sym
from travel.ground import stripe
from waves import hiero
import symlib
from data import font_data2
from data import wave5_table as T
import unicodedata

symlib.GLYPHS.update(font_data2.GLYPHS)


def look(cp, what):
    return f"{unicodedata.name(chr(cp)).lower()}: {what}"


# No gloss ellipse: the art on these tablets reaches the upper-left corner and collides with it.
def tablet(g, ramp="pearl"):
    body = rr(8, 8, 112, 112, 26)
    P(g, body, ramp, hem=(ramp == "pearl"), sh=True, bbox=(8, 8, 120, 120), gloss=False, crown=0.45)
    if ramp == "plum":  # the plum edge alone is lost on #1E1F22; the 1.5px symbol hem still is at 16px
        I(g, Shape().stroke(body, 5.0), "#9C8CC4", op=0.6, clip=body)
        dark_rim(g, body)


def fglyph(g, cp, ramp, size, grow, **kw):
    Z(g, text_shape(chr(cp), 64, 64, size, "box", grow), ramp, **kw)


# ------------------------------------------------------------------------------ official-block pictographs, office & retro tech on pearl tablets
# drawn below: font outlines too fine at small sizes, open where the art is solid, or too uneven to turn as one series (rockets)
DRAWN = (0x239A, 0x1F322, 0x1F323, 0x1F66C, 0x1F66D, 0x1F66E, 0x1F66F, 0x1F6D3, 0x1F6D4, 0x1F6F2, 0x1CC10, 0x1CC11)
# (size, grow) of the freestanding marks that are not 100 / 1.4
BARE_FIT = {0x1F3F1: (106, 5.0), 0x1F3F2: (108, 1.4), 0x1F6C9: (101, 0.4), 0x1F6CA: (101, 0.4)}  # less grow keeps the legs apart


def enlarge(g, cx, cy, k):
    g.xf = symlib.mm(symlib.T(64, 64), symlib.mm(symlib.S(k), symlib.T(-cx, -cy)))


for _cp, _r in T.PICTO + T.OFFICE + T.KEYS:
    if _cp in DRAWN:
        continue

    def _pl(g, cp=_cp, r=_r):
        if cp in T.TERMINAL:
            tablet(g, "plum")
            fglyph(g, cp, r, 74, 0.8, gloss=False)
        elif cp in T.BARE:
            size, grow = BARE_FIT.get(cp, (100, 1.4))
            fglyph(g, cp, r, size, grow, **({"shine": False} if r == "gold" else {}))
            if r == "navy":
                dark_rim(g, text_shape(chr(cp), 64, 64, size, "box", grow), op=0.7, flood=True)
        else:
            tablet(g)
            fglyph(g, cp, r, 74, 0.8)
    _on = " on a plum terminal tablet" if _cp in T.TERMINAL else "" if _cp in T.BARE else " on a pearl rounded tablet"
    sym(f"{_cp:x}", look(_cp, f"a satin {_r} pictograph{_on}"))(_pl)


# Upright rocket centred on (64, 64), so a quarter turn moves only the outline. Parts are 1.5px apart.
def rocket():
    s = Shape()
    s.fill("M 62.7 13 Q 62.7 11.1 64 11.1 Q 65.3 11.1 65.3 13 V 20.3 C 68.8 22.2 71 25.4 72.9 28.8 Q 64 32 55.1 28.8 C 57 25.4 59.2 22.2 62.7 20.3 Z", 1.4)
    hull = ("M 54 31.6 Q 64 35 74 31.6 C 78.2 41 80.2 51.5 80.2 62.6 C 80.2 76 77 89.6 73.8 100.4 C 72.9 102.8 70.6 104.4 68.7 105.2 "
            "L 68.4 99 C 68.2 92.9 59.8 92.9 59.6 99 L 59.3 105.2 C 57.4 104.4 55.1 102.8 54.2 100.4 C 51 89.6 47.8 76 47.8 62.6 C 47.8 51.5 49.8 41 54 31.6 Z")
    s.fill(" ".join([hull] + [circ(64, y, 4.0) for y in (49, 63.3, 77.6)]), 1.4, eo=True)
    s.fill("M 62.3 99.5 C 62.3 96.7 65.7 96.7 65.7 99.5 L 66.1 115.3 Q 66.1 116.9 64 116.9 Q 61.9 116.9 61.9 115.3 Z", 1.4)
    fin = [(79.8, 88.3), (99, 102.3), (99, 113.9), (75.6, 105.9)]
    pad = [(96.9, 96.3), (100.5, 96.3), (100.5, 116.9), (96.9, 116.9)]
    for part, r in ((fin, 1.8), (pad, 1)):
        s.fill(rpoly(part, r), 1.4).fill(rpoly([(128 - x, y) for x, y in part], r), 1.4)
    return s


for _cp, _a, _to in ((0x1F66C, 270, "left"), (0x1F66D, 0, "up"), (0x1F66E, 90, "right"), (0x1F66F, 180, "down")):
    sym(f"{_cp:x}", look(_cp, f"a red rocket pointing {_to}, with a needle nose, three round portholes and three fins"))(
        lambda g, a=_a: Z(g, rocket().tf(R(a, 64, 64)), "red"))


@sym("1f322", look(0x1F322, "a glossy deep-blue water drop with a slender white highlight on its upper left"))
def _(g):
    # The font cuts the highlight out of the drop, which turns the shine dark on a dark background.
    outline, cut = font_data2.GLYPHS[chr(0x1F322)][1].split("M")[1:]
    drop = Shape().fill("M" + outline, 11.6).tf((0.12, 0, 0, 0.12, 23.14, 111.4))
    shine = Shape().fill("M" + cut).tf((0.1, 0, 0, 0.1, 26.8, 105.6))
    P(g, drop, "blue", sh=False, bbox=(27, 11, 101, 118))
    HL(g, shine, op=0.85, blur=0.5)


@sym("1f323", look(0x1F323, "an orange ring around a pale centre with eight tapered rays"))
def _(g):
    P(g, circ(64, 64, 28), "cream", sh=False, bbox=(36, 36, 92, 92), gloss=False)
    s = Shape().ring(64, 64, 31, 11)
    for i in range(8):
        c, n = math.cos(math.radians(i * 45)), math.sin(math.radians(i * 45))
        ray = [(64 + x * c - y * n, 64 + x * n + y * c) for x, y in ((42, -5.4), (55.8, -0.3), (55.8, 0.3), (42, 5.4))]
        s = s + Shape().fill("M " + " L ".join(f"{x:.2f} {y:.2f}" for x, y in ray) + " Z", 4.4)
    P(g, s, "orange", sh=False, bbox=(6, 6, 122, 122))


# The font's slashes touch each other and the frame.
@sym("239a", look(0x239A, "a satin blue pictograph"))
def _(g):
    kind, _d, bb, w, tf = Shape().glyphs(chr(0x239A), 64, 64, 100, mode="box", grow=1.4).prims[0]
    frame = " ".join(re.findall(r"M[^M]*", symlib.GLYPHS[chr(0x239A)][1])[:2])
    slashes = Shape().line(50, 78, 78, 50, 5.6).line(49, 66, 65, 50, 5.6).line(63, 78, 79, 62, 5.6)
    Z(g, Shape([(kind, f'd="{frame}"', bb, w, tf)]) + slashes, "blue")


# The arrowhead is over twice the leg width, or NPN and PNP look alike at 16px.
def transistor(g, npn):
    tablet(g, "plum")
    sign = Shape().fill(rr(35, 23, 12, 82, 1.5)) + ln(48, 64, 88, 24, 10)
    if npn:
        sign = sign + ln(48, 64, 76, 92, 10) + pol([(93, 109), (66.5, 100.5), (84.5, 82.5)], 1.5)
    else:
        sign = sign + ln(48, 64, 88, 104, 10) + pol([(53, 59), (61.5, 32.5), (79.5, 50.5)], 1.5)
    Z(g, sign, "lime", bbox=(22, 22, 106, 106), gloss=False)


for _cp, _npn in ((0x1CC10, True), (0x1CC11, False)):
    sym(f"{_cp:x}", look(_cp, "a satin lime pictograph on a plum terminal tablet"))(lambda g, n=_npn: transistor(g, n))


# The proportions of the Noto outline, whose 0.6px gaps cut the spire loose; the joints are shaded instead.
@sym("1f6d3", look(0x1F6D3, "a gold Buddhist stupa with a ringed spire on a pot-shaped dome, three steps and a square plinth"))
def _(g):
    def part(d):
        P(g, d, "gold", bbox=(33, 7, 95, 121), shine=False)

    def seams(d, clip):
        I(g, d, RAMPS["gold"]["deep"], w=1.5, op=0.38, clip=clip)

    def slab(y, w, h):
        d = rr(64 - w, y, 2 * w, h, 1)
        part(d)
        return d

    seams("M 30 115.8 H 98", slab(110.9, 30.9, 9.8))
    slab(93, 21.8, 18.6)
    seams("M 30 90.6 H 98", slab(86.3, 26.3, 8.4))
    for y, w in ((82.8, 22.1), (77.9, 19.4), (73.7, 16.9)):
        slab(y, w, 5)
    dome = "M 56.7 50.4 H 71.3 C 77 51 81.2 54.6 81.2 58.9 L 77.5 74.4 H 50.5 L 46.8 58.9 C 46.8 54.6 51 51 56.7 50.4 Z"
    part(dome)
    seams("M 44 58.4 Q 64 62 84 58.4", dome)
    slab(45.7, 7.3, 5.4)
    slab(41.6, 5.8, 4.8)
    spire = rpoly([(60.5, 23), (67.5, 23), (69, 42.2), (59, 42.2)], 0.8)
    part(spire)
    seams("M 56 28 H 72 M 56 32.6 H 72 M 56 37.2 H 72", spire)
    part(rpoly([(58.6, 16), (69.4, 16), (67, 20), (69.4, 24), (58.6, 24), (61, 20)], 0.8))
    part(circ(64, 12, 4.7))


# Three tiers on a 24px pitch: each roof and wall gets its own pixel rows at 16px, where five blurred into stripes.
@sym("1f6d4", look(0x1F6D4, "a red pagoda with three ribbed, upswept roofs over cream storeys with dark windows, a gold spire and a stone base"))
def _(g):
    enlarge(g, 64, 63, 1.14)
    P(g, rr(61, 14, 6, 20, 3), "gold", sh=False)
    P(g, rr(28, 104, 72, 8, 3), "rock")
    for i in (2, 1, 0):
        y, w = 40 + i * 24, 14 + i * 6
        P(g, rr(64 - w, y, 2 * w, 17, 1), "cream", flat=True, shadow=RAMPS["rock" if i == 2 else "red"]["deep"])
        for dx in ((-w * 0.5, w * 0.5) if i else (0,)):
            I(g, rr(64 + dx - 2.5, y + 6, 5, 8, 1.5), "#8E1048")
        e, t = w + 14, w - 5

        def roof(a=0):
            return (f"M {64 - e} {y + 1 + a} Q {64 - w} {y - 1} {64 - t} {y - 12 - a} H {64 + t} "
                    f"Q {64 + w} {y - 1} {64 + e} {y + 1 + a} Q 64 {y + 5 + a} {64 - e} {y + 1 + a} Z")

        P(g, roof(), "red", r=2.5, shadow=RAMPS["cream"]["deep"])
        roof_ribs(g, roof, t, y - 12, y + 4, 3 + 2 * i, RAMPS["red"]["deep"], 0.32)


@sym("1f6f2", look(0x1F6F2, "a blue diesel locomotive in side view with a stepped nose, two glass cab windows, a yellow headlight, a vented hood, a pearl stripe and four wheels on a rail"))
def _(g):
    enlarge(g, 64, 68, 1.19)
    I(g, rr(17, 91, 94, 3, 1.5), "#5C678F")
    for x in range(19, 108, 12):
        I(g, rr(x, 94, 6, 2.6, 0.8), "#6E3A26", op=0.7)
    body = rpoly([(21, 86), (21, 60), (36, 56), (39, 40), (107, 40), (107, 86)], 5)
    P(g, body, "blue", sh=False, bbox=(21, 40, 107, 86), gloss=True)
    # one pour: a hotspot in each pane reads as a pair of eyes
    P(g, Shape().fill(rpoly([(42, 56), (44, 46), (52, 46), (52, 56)], 2)).fill(rr(56, 46, 10, 10, 2)), "glass", sh=False)
    I(g, "M 71 36 V 90 M 71 44 H 112", RAMPS["blue"]["deep"], w=1.3, op=0.4, clip=body)
    stripe(g, body, 68, 6, "pearl", 21, 86)
    for x in (76, 86, 96):
        I(g, rr(x, 49, 3, 11, 0.8), "#14164F", op=0.45)
    P(g, circ(27, 63, 4), "yellow", sh=False, flat=True)
    for x in (34, 52, 76, 94):
        P(g, circ(x, 84, 7.5), "slate", sh=False)
        P(g, circ(x, 84, 3), "steel", sh=False, flat=True)


# ------------------------------------------------------------------------------ tech badges
for _cp, (_txt, _r, _sz) in T.BADGES.items():
    def _bd(g, txt=_txt, r=_r, sz=_sz):
        P(g, rr(8, 8, 112, 112, 26), r, sh=True, bbox=(8, 8, 120, 120), gloss=True, crown=0.55)
        if len(txt) == 8:  # one line of eight letters is under 3px tall at 24px
            sh = text_shape(txt[:4], 64, 45, sz, "box", 2.0) + text_shape(txt[4:], 64, 83, sz, "box", 2.0)
        elif txt == "HI-RES":  # same cap height as the two lines of LOSSLESS
            sh = text_shape("HI", 64, 45, 24, "cap", 2.0) + text_shape("RES", 64, 83, 24, "cap", 2.0)
        else:
            sh = text_shape(txt, 64, 64, sz * 1.1 if len(txt) > 3 else sz, "box", 1.6)
        P(g, sh, "pearl", sh=False, bbox=(14, 40, 114, 88), gloss=False, flat=True)
    sym(f"{_cp:x}", look(_cp, f"a {_r} rounded-square button with the pearl lettering {_txt}"))(_bd)


@sym("1f12d", "circled cd: a pearl disc with a plum ring around the letters CD")
def _(g):
    P(g, circ(64, 64, 54), "pearl", hem=True, sh=True, bbox=(10, 10, 118, 118), gloss=False)
    Z(g, Shape().ring(64, 64, 45, 8) + text_shape("CD", 64, 64, 58, "box", 2.4), "plum", bbox=(14, 14, 114, 114), gloss=False, crown=0.15)


# ------------------------------------------------------------------------------ stars, florals, ornaments
# The gloss ellipse is sized for one solid body; on thin arms and split petals it lands as a hard-edged patch.
MATTE = (0x273F, 0x2740, 0x2741, 0x2756)
REDRAWN = (0x2745, 0x2746, 0x2BE8, 0x2BE9)  # drawn below: the font's arms and tips all differ
FIVE = (0x269D, 0x272A, 0x272F)  # drawn below with the other five-armed stars
for _cp, _r, _sz, _gr in T.STARS:
    if _cp in REDRAWN or _cp in FIVE:
        continue
    sym(f"{_cp:x}", look(_cp, f"a satin {_r} ornament glyph"))(lambda g, cp=_cp, r=_r, sz=_sz, gr=_gr: fglyph(g, cp, r, sz, gr, gloss=cp not in MATTE))


def five(tip, notch, cy=69):
    return poly_d(star_pts(64, cy, tip, notch, 5))


def star_shape(*outlines, grow=1.2):
    """Nested outlines, solid and open in turn."""
    return Shape().fill(" ".join(outlines), grow, eo=True)


def turned_five(d, cx, cy, k, y, flip=False):
    """One arm in font units (absolute M, L and Q only) repeated five times about (cx, cy), which lands on (64, y)."""
    out = []
    for i in range(5):
        c, s = math.cos(math.radians(72 * i)) * k, math.sin(math.radians(72 * i)) * k
        for cmd, args in re.findall(r"([MLQZ])([^MLQZ]*)", d):
            v = [float(t) for t in re.findall(r"-?\d*\.?\d+", args)]
            pts = [((px - cx) * c - (py - cy) * s, (px - cx) * s + (py - cy) * c) for px, py in zip(v[::2], v[1::2])]
            out.append(cmd + " " + " ".join(f"{64 + (-px if flip else px):.2f} {y + py:.2f}" for px, py in pts))
    return " ".join(out)


def pinwheel():
    """The left half of every arm is open."""
    a = [math.radians(72 * i - 90) for i in range(5)]
    at = lambda r, t: (64 + r * math.cos(t), 69 + r * math.sin(t))
    return star_shape(five(52.6, 19.8), *(poly_d([at(2.4, t), at(43.7, t), at(16.4, t - math.radians(33))]) for t in a), grow=1.5)


# One arm of the interlaced pentagram: tip, long leg that passes over, inner corner, short leg that passes under.
LACE = "M 0 -508.6 L 149 -50 L 77.7 1.6 L 0 -237.6 L -17.1 -184.2 L -105.4 -184.2 Z"
# The arms of the font's stars differ by up to 4px when turned, so each star is one arm (or one radius pair) repeated.
STAR_SHAPES = {
    0x2729: star_shape(five(52.6, 21.8), five(42.2, 12.4)),
    0x272A: star_shape(circ(64, 64, 50), five(44.6, 16.8, 64), grow=1.0),
    0x272B: star_shape(five(52.6, 19.8), circ(64, 69, 14)),
    0x272C: star_shape(five(52.6, 22.3), five(46.9, 14.7)).disc(64, 69, 14.4),
    0x272D: star_shape(five(52.6, 19.8), five(41, 15), five(31.5, 11.3)),
    0x272E: star_shape(five(52.6, 23), five(36, 14.5), five(23.2, 8.1)),
    0x272F: pinwheel(),
    0x269D: Shape().fill(turned_five(re.findall(r"M[^M]*", symlib.GLYPHS["\u269d"][1])[0], 464, -320, 0.1112, 67.5), 0.3),
    0x26E5: Shape().fill(turned_five(LACE, 0, 0, 0.1034, 69), 1.2),
    0x26E6: Shape().fill(turned_five(LACE, 0, 0, 0.1034, 69, flip=True), 1.2),
}
for _cp, _r in ((0x269D, "yellow"), (0x272A, "orange"), (0x272F, "gold")):
    sym(f"{_cp:x}", look(_cp, f"a satin {_r} ornament glyph"))(
        lambda g, cp=_cp, r=_r: Z(g, STAR_SHAPES[cp], r, gloss=cp != 0x269D, **({"shine": False} if r == "gold" else {})))


def club(x1, y1, r1, x2, y2, r2):
    """Outline around two discs of different size: a club that widens towards its end."""
    a = math.atan2(y2 - y1, x2 - x1)
    b = math.acos((r1 - r2) / math.hypot(x2 - x1, y2 - y1))
    p = [(x + r * math.cos(a + s * b), y + r * math.sin(a + s * b)) for x, y, r, s in ((x1, y1, r1, 1), (x1, y1, r1, -1), (x2, y2, r2, -1), (x2, y2, r2, 1))]
    q = [f"{x:.2f} {y:.2f}" for x, y in p]
    return f"M {q[0]} A {r1} {r1} 0 0 1 {q[1]} L {q[2]} A {r2} {r2} 0 1 1 {q[3]} Z"


def sixfold(part):
    s = Shape()
    for i in range(6):
        s = s + part.tf(R(60 * i, 64, 64))
    return s


@sym("2745", look(0x2745, "six satin teal arms with an open petal between each pair"))
def _(g):
    # each petal line leaves the centre under 30 degrees from its axis, or it would cut into the next petal's opening
    petal = strk("M 64 64 C 59.5 55 54.5 46 54.5 35.5 C 54.5 29 58.5 25 64 25 C 69.5 25 73.5 29 73.5 35.5 C 73.5 46 68.5 55 64 64 Z", 5.8).tf(R(30, 64, 64))
    Z(g, sixfold(ln(64, 42, 64, 17, 8.6) + petal), "teal", bbox=(12, 12, 116, 116), gloss=False)


@sym("2746", look(0x2746, "six satin blue arms, each ending in a heavy chevron and a rounded tip"))
def _(g):
    arm = ln(64, 64, 64, 34, 6).fill(club(64, 32, 2.8, 64, 19.4, 4.9))
    for s in (-1, 1):
        arm.fill(club(64, 37, 3, 64 + s * 11.6, 28.2, 6.2))
    Z(g, sixfold(arm), "blue", bbox=(12, 12, 116, 116), gloss=False)


def half_star(open_half=False):
    """Left half of a regular star; `open_half` adds the right half as an outline."""
    big, small = ([(x, y + 5.2) for x, y in star_pts(64, 64, 54 * k, 54 * k * 0.382, 5, -90)] for k in (1, 0.74))
    if not open_half:
        return Shape().fill(poly_d([big[0], *big[5:]]), 2)
    # the 1px outline narrows the opening, so its cut starts 1px past the middle, along the same edges
    top, bottom = (y0 + (y1 - y0) * (63 - x0) / (x1 - x0) for (x0, y0), (x1, y1) in ((small[0], small[1]), (small[5], small[4])))
    cut = [(63, top), *small[1:5], (63, bottom)]
    return Shape().fill(poly_d(big) + " " + poly_d(cut), 2, eo=True)


MIRROR = (-1, 0, 0, 1, 128, 0)
sym("2be8", look(0x2BE8, "the left half of a satin gold star"))(lambda g: Z(g, half_star().tf(symlib.T(25.7, 0)), "gold", shine=False))
sym("2be9", look(0x2BE9, "the right half of a satin gold star"))(lambda g: Z(g, half_star().tf(symlib.mm(MIRROR, symlib.T(25.7, 0))), "gold", shine=False))


# ------------------------------------------------------------------------------ media triangles
for _cp, _a in zip(T.TRI, (180, 0, 270, 90)):
    def _tri(g, a=_a):
        P(g, rr(8, 8, 112, 112, 26), "blue", sh=True, bbox=(8, 8, 120, 120), gloss=True, crown=0.55)
        P(g, Shape().fill(rpoly([(46, 34), (46, 94), (98, 64)], 6)).tf(R(a, 64, 64)), "pearl", sh=False, bbox=(40, 28, 104, 100), gloss=False, flat=True)
    sym(f"{_cp:x}", look(_cp, "a pearl rounded triangle on a blue rounded-square button"))(_tri)


# ------------------------------------------------------------------------------ sheet music
NOTES = (0x1D15D, 0x1D15E, 0x1D15F, 0x1D160, 0x1D161)  # drawn: the font's stems vanish at 16px


def segno():
    """The font's upper hook and bowl, turned half a circle for the lower ones, which are narrower in the font."""
    half = ("Q 147 -507 99.5 -560.5 Q 52 -614 52 -677 Q 52 -718 72.5 -755 Q 93 -792 127.5 -815.5 Q 162 -839 204 -839 Q 252 -839 285 -811 "
            "Q 318 -783 318 -739 Q 318 -717 301.5 -704 Q 285 -691 265 -691 Q 242 -691 229.5 -700 Q 217 -709 212 -724 L 203 -752 "
            "Q 198 -768 190 -778 Q 182 -788 165 -788 Q 143 -788 128 -766.5 Q 113 -745 113 -720 Q 113 -678 150 -642 Q 187 -607 300 -560 "
            "L 482 -833 L 536 -833 L 348 -538").split()
    turned_half, i = [], 0
    for t in half:
        if t.isalpha():
            turned_half.append(t)
        else:
            turned_half.append(f"{(586 if i % 2 == 0 else -1000) - float(t):g}")
            i += 1
    k = 0.15
    m = (k, 0, 0, k, 64 - 293 * k, 64 + 500 * k)
    return Shape().fill(" ".join(["M 238 -462", *half, *turned_half, "Z"]), 1.0 / k).disc(86, -413, 49, 1.0 / k).disc(500, -587, 49, 1.0 / k).tf(m)


def coda():
    """An oval on a cross; the font's counters have flat facets."""
    ring = f"{symlib.arc(64, 64, 32.7, 0, 360, ry=39.4)} Z {symlib.arc(64, 64, 17.4, 0, 360, ry=33)} Z"
    return Shape().fill(ring, eo=True).fill(rr(60.3, 13.5, 7.4, 101, 0.5)).fill(rr(19.9, 60.3, 88.2, 7.4, 0.5))


def fermata():
    """The font's arch over a round dot, like the dots of every other sign; its own dot is a lumpy oval."""
    arch = "M" + symlib.GLYPHS[chr(0x1D110)][1].split("M")[1]
    k = 0.15
    return Shape().fill(arch, 1.0 / k).disc(378.5, -698, 52, 0).tf((k, 0, 0, k, 64 - 379 * k, 64 + 824 * k))


SIGNS = {0x1D10B: segno, 0x1D10C: coda, 0x1D110: fermata}
for _cp, _r, _sz in T.MUSIC:
    if _cp in SIGNS:
        sym(f"{_cp:x}", look(_cp, f"a satin {_r} music notation glyph"))(
            lambda g, sign=SIGNS[_cp], r=_r: Z(g, sign(), r, bbox=(14, 14, 114, 114) if sign is fermata else None, gloss=False))
    elif _cp not in NOTES:
        sym(f"{_cp:x}", look(_cp, f"a satin {_r} music notation glyph"))(
            lambda g, cp=_cp, r=_r, sz=_sz: fglyph(g, cp, r, sz, 3.0 if cp == 0x1D11E else 1.0, gloss=False))


def oval(cx, cy, rx, ry, tilt):
    k = math.cos(math.radians(tilt)), math.sin(math.radians(tilt))
    return symlib.arc(cx, cy, rx, 0, 360, ry=ry) + " Z", (k[0], k[1], -k[1], k[0], cx - k[0] * cx + k[1] * cy, cy - k[1] * cx - k[0] * cy)


def turned(*ovals):
    """One even-odd path of tilted ellipses: the second one is the hole of an open note head."""
    out = []
    for cx, cy, rx, ry, tilt in ovals:
        _, m = oval(cx, cy, rx, ry, tilt)
        k = 0.5523
        pts = [(rx, 0), (rx, ry * k), (rx * k, ry), (0, ry), (-rx * k, ry), (-rx, ry * k), (-rx, 0),
               (-rx, -ry * k), (-rx * k, -ry), (0, -ry), (rx * k, -ry), (rx, -ry * k), (rx, 0)]
        p = [symlib.apply(m, cx + x, cy + y) for x, y in pts]
        out.append(f"M {p[0][0]:.2f} {p[0][1]:.2f} " + " ".join(
            "C " + " ".join(f"{x:.2f} {y:.2f}" for x, y in p[i:i + 3]) for i in range(1, 13, 3)) + " Z")
    return Shape().fill(" ".join(out), eo=True)


@sym("1d15d", look(0x1D15D, "a broad purple oval note head with a slanted opening"))
def _(g):
    Z(g, turned((64, 64, 45, 31, 0), (64, 64, 18, 22, -38)), "purple", bbox=(19, 33, 109, 95), gloss=False)


# flags on the stem: (pitch, root height, drop of an upper flag, drop of the last flag)
FLAGS = {1: (0, 27, 0, 68), 2: (25, 16, 40, 54), 3: (18.5, 12, 33, 46), 4: (15.5, 9.8, 29, 40), 5: (13, 7.8, 26, 35)}


def note_flags(stem, n):
    """`n` flags at one pitch down a 10px stem whose top is y=7: the upper ones taper to a tip, the last one has the full tail."""
    pitch, root, short, long = FLAGS[n]
    x, s = stem, Shape()
    for i in range(n):
        y = 9 + i * pitch
        if i < n - 1:
            h = short
            s.fill(f"M {x} {y + 3:.1f} L {x + 4.2} {y + 3:.1f} C {x + 6} {y + h * .42:.1f} {x + 35} {y + h * .38:.1f} {x + 33} {y + h:.1f} L {x + 31} {y + h:.1f} "
                   f"C {x + 27} {y + root + h * .3:.1f} {x + 16} {y + root + 1:.1f} {x} {y + root:.1f} Z", 1.6)
        else:
            h = long
            s.fill(f"M {x} {y + 3:.1f} L {x + 4.2} {y + 3:.1f} C {x + 6} {y + h * .32:.1f} {x + 33} {y + h * .3:.1f} {x + 33} {y + h * .64:.1f} "
                   f"C {x + 33} {y + h * .78:.1f} {x + 30} {y + h * .9:.1f} {x + 26} {y + h:.1f} L {x + 22.5} {y + h:.1f} "
                   f"C {x + 25} {y + h * .9:.1f} {x + 26} {y + h * .8:.1f} {x + 26} {y + h * .68:.1f} "
                   f"C {x + 26} {y + h * .52:.1f} {x + 15} {y + root + 2:.1f} {x} {y + root:.1f} Z", 1.6)
    return s


def note(x, flags=0, hollow=False):
    head = [(x, 100, 24, 18, -22)] + ([(x - .5, 100, 15, 7.8, -34)] if hollow else [])  # a wider opening is cut by the stem
    s = turned(*head) + Shape().line(x + 18, 12, x + 18, 94, 10)
    return s + note_flags(x + 18, flags) if flags else s


for _cp, _x, _flags, _what in ((0x1D15E, 56, 0, "an open note head with a stem"), (0x1D15F, 56, 0, "a solid note head with a stem"),
                               (0x1D160, 44, 1, "a solid note head with a stem and one flag"), (0x1D161, 44, 2, "a solid note head with a stem and two flags")):
    def _note(g, cp=_cp, x=_x, flags=_flags):
        Z(g, note(x, flags, cp == 0x1D15E), "purple", bbox=(x - 24, 8, x + (52 if flags else 24), 120), gloss=False)
    sym(f"{_cp:x}", look(_cp, f"{_what} in satin purple"))(_note)


# ------------------------------------------------------------------------------ currencies
for _cp, _r in T.COINS:
    def _coin(g, cp=_cp, r=_r):
        ball(g, 64, 64, 56, r, sh=False, crown=0.6)
        Z(g, Shape().ring(64, 64, 47, 3.2), "pearl", bbox=(14, 14, 114, 114), op=0.5)
        P(g, text_shape(chr(cp), 64, 64, 58, "box", 1.4), "pearl", sh=False, bbox=(30, 30, 98, 98), gloss=False, flat=True)
    sym(f"{_cp:x}", look(_cp, f"a {_r} coin with a pearl currency sign"))(_coin)


# ------------------------------------------------------------------------------ I Ching trigrams
for _cp, _bits in T.TRIGRAMS.items():
    def _tg(g, bits=_bits):
        tablet(g, "plum")
        for i, yang in enumerate(bits):          # bits are bottom -> top
            y = 94 - i * 30
            if yang:
                P(g, rr(26, y - 8, 76, 16, 5), "gold", sh=False, bbox=(26, y - 8, 102, y + 8), shine=False)
            else:
                for x in (26, 70):
                    P(g, rr(x, y - 8, 32, 16, 5), "gold", sh=False, bbox=(x, y - 8, x + 32, y + 8), shine=False)
    sym(f"{_cp:x}", look(_cp, "three gold bars, solid or broken, on a plum rounded tablet"))(_tg)


# ------------------------------------------------------------------------------ Phaistos disc pictographs
# (line, size): the bow is a narrow sliver that needs the most weight
PH_FIT = {0x101DA: (8.2, 86), 0x101DB: (6.0, 80), 0x101E8: (5.4, 80), 0x101EC: (6.2, 80), 0x101EE: (5.6, 80)}
for _cp in T.PHAISTOS:
    def _ph(g, cp=_cp):
        hiero.disc(g)
        line, size = PH_FIT.get(cp, (6.8, 78))
        P(g, hiero.thick(cp, size, line, 0.3 if cp in (0x101DB, 0x101E8, 0x101EC, 0x101EE) else 2.6)[0], "plum", sh=False, bbox=(24, 24, 104, 104), gloss=False, flat=True)
    sym(f"{_cp:x}", look(_cp, "a plum stamped pictograph on a terracotta Phaistos-style disc"))(_ph)
