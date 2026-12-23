"""Sillymoji Extended set, wave 5 (Spec 27.2): skipped official-block pictographs, tech badges, stars & florals, retro office/webdings,
keyboard & circuit glyphs, sheet music, world currencies, I Ching trigrams and Phaistos pictographs.

Pictograph outlines come from SIL OFL fonts (see extract_fonts2.py / font_data2.py); the satin colour, tablets, coins and badges are drawn here."""
import math
from waves.wave1_games import *  # noqa: F401,F403
from waves.wave1_games import INK, text_shape, rr_d
from waves.wave2_board_astro import Z, ln, strk, pol  # noqa: F401
from objlib import *  # noqa: F401,F403
from reg import sym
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
DRAWN = (0x1F6D4, 0x1F6F2, 0x1CC10, 0x1CC11)  # font outlines too fine at small sizes; drawn below
# (size, grow) of the freestanding marks that are not 100 / 1.4
BARE_FIT = {0x1F322: (108, 1.4), 0x1F323: (112, 2.0), 0x1F3F1: (106, 5.0), 0x1F3F2: (108, 1.4), 0x1F66C: (109, 1.4), 0x1F66D: (109, 1.4),
            0x1F66E: (109, 1.4), 0x1F66F: (109, 1.4), 0x1F6D3: (112, 1.4)}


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


# The arrowhead is over twice the leg width, or NPN and PNP look alike at 16px.
def transistor(g, npn):
    tablet(g, "plum")
    sign = Shape().fill(rr(35, 23, 12, 82, 1.5)) + ln(43, 69, 88, 24, 10)
    if npn:
        sign = sign + ln(43, 59, 76, 92, 10) + pol([(93, 109), (66.5, 100.5), (84.5, 82.5)], 1.5)
    else:
        sign = sign + ln(43, 59, 88, 104, 10) + pol([(53, 59), (61.5, 32.5), (79.5, 50.5)], 1.5)
    Z(g, sign, "lime", bbox=(22, 22, 106, 106), gloss=False)


for _cp, _npn in ((0x1CC10, True), (0x1CC11, False)):
    sym(f"{_cp:x}", look(_cp, "a satin lime pictograph on a plum terminal tablet"))(lambda g, n=_npn: transistor(g, n))


# Three tiers on a 24px pitch: each roof and wall gets its own pixel rows at 16px, where five blurred into stripes.
@sym("1f6d4", look(0x1F6D4, "a red pagoda with three upswept roofs and a gold spire"))
def _(g):
    enlarge(g, 64, 63, 1.14)
    P(g, rr(61, 14, 6, 20, 3), "gold", sh=False)
    P(g, rr(28, 104, 72, 8, 3), "rock", sh=False)
    for i in (2, 1, 0):
        y, w = 40 + i * 24, 14 + i * 6
        P(g, rr(64 - w, y, 2 * w, 17, 1), "cream", sh=False, flat=True)
        for dx in ((-w * 0.5, w * 0.5) if i else (0,)):
            I(g, rr(64 + dx - 2.5, y + 6, 5, 8, 1.5), "#8E1048")
        e, t = w + 14, w - 5
        P(g, f"M {64 - e} {y + 1} Q {64 - w} {y - 1} {64 - t} {y - 12} H {64 + t} Q {64 + w} {y - 1} {64 + e} {y + 1} Q 64 {y + 5} {64 - e} {y + 1} Z", "red", r=2.5, sh=False, gloss=True)


@sym("1f6f2", look(0x1F6F2, "a blue diesel locomotive with a stepped nose, glass cab windows and four wheels on a rail"))
def _(g):
    enlarge(g, 64, 68, 1.19)
    P(g, rr(17, 91, 94, 5, 2.5), "rock", sh=False)
    P(g, rpoly([(21, 86), (21, 60), (36, 56), (39, 40), (107, 40), (107, 86)], 5), "blue", sh=False, bbox=(21, 40, 107, 86), gloss=True)
    P(g, Shape().fill(rpoly([(42, 56), (44, 46), (52, 46), (52, 56)], 2)).fill(rr(56, 46, 10, 10, 2)), "navy", sh=False, flat=True)
    P(g, rr(21, 66, 86, 6, 1), "pearl", sh=False, flat=True)
    for x in (76, 86, 96):
        I(g, ln(x, 47, x, 57, 3), "#14164F", op=0.45)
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
FLAT = (0x272F, 0x2BE8, 0x2BE9)  # gold used for its colour: no metal hotspot
MATTE = (0x269D, 0x273F, 0x2740, 0x2741, 0x2745, 0x2746, 0x2756)
for _cp, _r, _sz, _gr in T.STARS:
    sym(f"{_cp:x}", look(_cp, f"a satin {_r} ornament glyph"))(lambda g, cp=_cp, r=_r, sz=_sz, gr=_gr: fglyph(g, cp, r, sz, gr, gloss=cp not in MATTE, **({"shine": False} if cp in FLAT else {})))


# ------------------------------------------------------------------------------ media triangles
for _cp, _a in zip(T.TRI, (180, 0, 270, 90)):
    def _tri(g, a=_a):
        P(g, rr(8, 8, 112, 112, 26), "blue", sh=True, bbox=(8, 8, 120, 120), gloss=True, crown=0.55)
        P(g, Shape().fill(rpoly([(46, 34), (46, 94), (98, 64)], 6)).tf(R(a, 64, 64)), "pearl", sh=False, bbox=(40, 28, 104, 100), gloss=False, flat=True)
    sym(f"{_cp:x}", look(_cp, "a pearl rounded triangle on a blue rounded-square button"))(_tri)


# ------------------------------------------------------------------------------ sheet music
NOTES = (0x1D15D, 0x1D15E, 0x1D15F, 0x1D160, 0x1D161)  # drawn: the font's stems vanish at 16px
for _cp, _r, _sz in T.MUSIC:
    if _cp not in NOTES:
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


for _cp, _x, _flags, _what in ((0x1D15E, 56, 0, "an open note head with a stem"), (0x1D15F, 56, 0, "a solid note head with a stem"),
                               (0x1D160, 44, 1, "a solid note head with a stem and one flag"), (0x1D161, 44, 2, "a solid note head with a stem and two flags")):
    def _note(g, cp=_cp, x=_x, flags=_flags):
        ovals = [(x, 100, 24, 18, -22)] + ([(x, 100, 16, 8, -34)] if cp == 0x1D15E else [])
        stem = x + 18
        s = turned(*ovals) + Shape().line(stem, 12, stem, 94, 10)
        for i in range(flags):
            y, h, w = 13 + i * 30, 46 if flags == 1 else 36, 11 if flags == 1 else 10
            s.stroke(f"M {stem} {y} C {stem + 4} {y + h * .4:.1f} {stem + 34} {y + h * .44:.1f} {stem + 27} {y + h}", w)
        Z(g, s, "purple", bbox=(x - 24, 8, x + (52 if flags else 24), 120), gloss=False)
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
            y = 88 - i * 30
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
        P(g, circ(64, 64, 56), "terra", hem=False, sh=True, bbox=(8, 8, 120, 120), gloss=True, crown=0.55)
        Z(g, Shape().ring(64, 64, 52, 2.6), "plum", bbox=(10, 10, 118, 118), op=0.35)
        line, size = PH_FIT.get(cp, (6.8, 78))
        P(g, hiero.thick(cp, size, line, 0.3 if cp in (0x101DB, 0x101E8, 0x101EC, 0x101EE) else 2.6)[0], "plum", sh=False, bbox=(24, 24, 104, 104), gloss=False, flat=True)
    sym(f"{_cp:x}", look(_cp, "a plum stamped pictograph on a terracotta Phaistos-style disc"))(_ph)
