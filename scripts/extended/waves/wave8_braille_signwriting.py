"""Sillymoji Extended set, wave 8 (Spec 27.2): punctuation, UI arrows, geometric targets/pies, math & science, dwarf planets, tallies and
Kaktovik numerals, Japanese square tiles, OCR icons, Roman/runic/Egyptian/Anatolian pictographs, Tai Xuan Jing, Braille and SignWriting.
Font glyph outlines (SIL OFL Noto fonts) come from extract_fonts4.py -> font_data4.py; everything else is drawn."""
import math
import re
from waves.wave1_games import *  # noqa: F401,F403
from waves.wave1_games import INK, text_shape, rr_d
from waves.wave2_board_astro import Z, ln, strk, pol  # noqa: F401
from waves.wave3_retro_xiangqi import bell
from waves import hiero
from waves.wave5_pictographs import tablet
from objlib import *  # noqa: F401,F403
from reg import sym
import symlib
from symlib import mm, S, T as TR
from data import font_data4
from data import wave8_table as T
from data.wave10_table import SERIES_SCALE
from waves.wave10_enclosed import DATES, UNITS, date_square, unit_square

symlib.GLYPHS.update(font_data4.GLYPHS)
# legs lengthened until the sign spans the 910 units of 21b0-21b3, so weight and head come out the same (21b4: wave 10)
symlib.GLYPHS["\u21b5"] = (722, "M335 25Q231 -97 115 -155V-184Q228 -241 335 -364H393Q368 -312 344 -271.5Q320 -231 296 -205H780V-885H851V-134H296"
                               "Q320 -108 344 -67.5Q368 -27 393 25Z")
N = T.name_of

# ------------------------------------------------------------------------------ font-based glyphs
# Deep matte amber: the gold tile's bloom sat behind the white characters.
MATTE_TILE = {0x337F: dict(highlight="#D9962F", core="#C07A1C", falloff="#9C5716", deep="#70401E", bounce="#E0935A")}
# (line, fill_below): lighter where stripes, spokes or zigzag gaps would close
ANA_FIT = {0x1449D: (6.2, 0.6), **{0x14400 + o: (5.2, 0.6) for o in (0x74, 0x10F, 0x13A, 0x143, 0xE3)}}
FLAT = (0x1F776, 0x1F7C2, 0x1F7C6, 0x2299)  # gold and amber used for their colour: no metal hotspot


def nudged_shape(cp, size, grow):
    """text_shape "box" for one glyph, with each contour moved by its SIGN_NUDGE offset before fitting."""
    parts = []
    for d, (dx, dy) in zip(re.findall(r"M[^M]+", symlib.GLYPHS[chr(cp)][1]), T.SIGN_NUDGE[cp], strict=True):
        parts.append((d, symlib.path_bbox(d), (1, 0, 0, 1, dx, dy)))
    x0, y0 = (min(bb[i] + m[4 + i] for _, bb, m in parts) for i in (0, 1))
    x1, y1 = (max(bb[i + 2] + m[4 + i] for _, bb, m in parts) for i in (0, 1))
    sc = size / max(x1 - x0, y1 - y0)
    fit = mm(TR(64, 64), mm(S(sc), TR(-(x0 + x1) / 2, -(y0 + y1) / 2)))
    sh = Shape()
    for d, bb, m in parts:
        sh._add("fill", f'd="{d}"', bb, grow / sc, mm(fit, m))
    return sh


for _cp, _f, _r, _st, _sz, _gr, _sub in T.ITEMS:
    if chr(_cp) not in font_data4.GLYPHS:
        continue

    def _fg(g, cp=_cp, r=_r, st=_st, sz=_sz, gr=_gr):
        ch = chr(cp)
        if st == "tab":
            tablet(g)
            size, grow = T.SIGN_FIT.get(cp, (sz, gr))
            sh = nudged_shape(cp, size, grow) if cp in T.SIGN_NUDGE else text_shape(ch, 64, 64, size, "box", grow)
            Z(g, sh, r, gloss=False, crown=0.15)  # a white bloom greys out thin dark ink
        elif st == "tile":
            P(g, rr(8, 8, 112, 112, 26), MATTE_TILE.get(cp, r), sh=True, bbox=(8, 8, 120, 120), gloss=True, crown=0.55)
            if cp in SERIES_SCALE:
                bb = symlib.path_bbox(symlib.GLYPHS[ch][1])
                sz = SERIES_SCALE[cp] * max(bb[2] - bb[0], bb[3] - bb[1])
            sh = unit_square(ch) if cp in UNITS else date_square(ch, SERIES_SCALE[cp]) if cp in DATES else text_shape(ch, 64, 64, sz, "box", gr)
            P(g, sh, "pearl", sh=False, bbox=(14, 14, 114, 114), gloss=False, flat=True)
        elif st == "egy":
            hiero.tile(g, cp)
        elif st == "rune":
            P(g, rr(8, 8, 112, 112, 26), "rock", sh=True, bbox=(8, 8, 120, 120), gloss=True)
            size, y = T.RUNE_FIT.get(cp, (sz, 64))
            Z(g, text_shape(ch, 64, y, size, "box", gr), r)
        elif st == "disc":
            P(g, circ(64, 64, 56), "terra", sh=True, bbox=(8, 8, 120, 120), gloss=True, crown=0.55)
            I(g, Shape().disc(64, 64, 49), "#FFC9A0", op=0.42)  # lighter field so the plum sign separates
            P(g, hiero.thick(cp, hiero.disc_size(cp, 82, 48), *ANA_FIT.get(cp, (6.6, 2.6)))[0], r, sh=False, bbox=(24, 24, 104, 104), gloss=False, flat=True)
        else:
            Z(g, text_shape(ch, 64, 64, sz, "box", gr), r, **({"shine": False} if cp in FLAT else {}))
    _look = {"egy": "a satin gold hieroglyph on a lapis-blue rounded tablet", "rune": "a satin yellow rune on a rounded stone",
             "disc": "a plum stamped sign on a terracotta disc with a lighter field"}.get(_st) or (f"a pearl character group on a {_r} rounded square" if _st == "tile" else None)
    sym(f"{_cp:x}", f"{N(_cp)}: " + (_look or f"a satin {_r} glyph" + (" on a tablet" if _st == "tab" else "")))(_fg)

# ------------------------------------------------------------------------------ geometric targets, pies, squares, lozenge
def disc_base(g, ramp="blue"):
    P(g, circ(64, 64, 52), "pearl", hem=True, sh=True, bbox=(12, 12, 116, 116), gloss=False)


def pie(a0, a1, r=52):
    p = arc_pt(64, 64, r, a0)
    return f"M 64 64 L {p[0]:.2f} {p[1]:.2f} " + arc(64, 64, r, a0, a1, move=False) + " Z"


def ring_(g, ramp="blue", r=52, w=9):
    Z(g, Shape().ring(64, 64, r - w / 2, w), ramp, bbox=(8, 8, 120, 120))


@sym("25ce", "bullseye: a pearl disc with two concentric blue rings and a blue centre dot")
def _(g):
    disc_base(g)
    Z(g, Shape().ring(64, 64, 46, 9) + Shape().ring(64, 64, 24, 9), "blue", bbox=(10, 10, 118, 118))
    P(g, circ(64, 64, 6), "blue", sh=False, bbox=(58, 58, 70, 70), gloss=True)


@sym("25c9", "fisheye: a blue ring around a large solid blue disc")
def _(g):
    Z(g, Shape().ring(64, 64, 48, 9), "blue", bbox=(8, 8, 120, 120))
    ball(g, 64, 64, 30, "blue", sh=False, crown=0.5)


@sym("1f78b", "round target: two concentric red rings around a solid red dot on a pearl disc")
def _(g):
    disc_base(g)
    Z(g, Shape().ring(64, 64, 45, 9) + Shape().ring(64, 64, 26, 9), "red", bbox=(14, 14, 114, 114))
    P(g, circ(64, 64, 10), "red", sh=False, bbox=(54, 54, 74, 74), gloss=True)


@sym("1f796", "square target: two nested red square outlines around a solid red square on a pearl tile")
def _(g):
    P(g, rr(14, 14, 100, 100, 18), "pearl", hem=True, sh=True, bbox=(14, 14, 114, 114), gloss=False)
    Z(g, Shape().stroke(rr_d(24, 24, 80, 80, 8), 9) + Shape().stroke(rr_d(42, 42, 44, 44, 4), 9), "red", bbox=(19, 19, 109, 109))
    P(g, rr(55, 55, 18, 18, 2), "red", sh=False, bbox=(55, 55, 73, 73), gloss=True)


@sym("1f79c", "diamond target: two nested red diamond outlines on a pearl diamond")
def _(g):
    P(g, rpoly([(64, 8), (120, 64), (64, 120), (8, 64)], 10), "pearl", hem=True, sh=True, bbox=(8, 8, 120, 120), gloss=False)
    Z(g, Shape().stroke(rpoly([(64, 20), (108, 64), (64, 108), (20, 64)], 5), 9) + Shape().stroke(rpoly([(64, 42), (86, 64), (64, 86), (42, 64)], 4), 9), "red", bbox=(16, 16, 112, 112))


for _cp, (_a0, _a1, _nm) in {0x25D0: (90, 270, "left half"), 0x25D1: (-90, 90, "right half"), 0x25D2: (0, 180, "lower half"), 0x25D3: (180, 360, "upper half"),
                             0x25D4: (-90, 0, "upper right quarter"), 0x25D5: (-90, 180 + 0, "three quarters")}.items():
    def _pc(g, a0=_a0, a1=_a1, cp=_cp):
        disc_base(g)
        if cp == 0x25D5:
            P(g, pie(-90, 180), "blue", sh=False, bbox=(12, 12, 116, 116), gloss=True)
        else:
            P(g, pie(a0, a1), "blue", sh=False, bbox=(12, 12, 116, 116), gloss=True)
        Z(g, Shape().ring(64, 64, 49, 7), "blue", bbox=(8, 8, 120, 120))
    sym(f"{_cp:x}", f"{N(_cp)}: a pearl disc with a blue ring and the {_nm} filled with satin blue")(_pc)


@sym("25cc", "dotted circle: twelve plump blue dots arranged in a circle")
def _(g):
    for i in range(12):
        a = math.radians(i * 30 - 90)
        x, y = 64 + 46 * math.cos(a), 64 + 46 * math.sin(a)
        P(g, circ(x, y, 8), "blue", sh=False, bbox=(x - 8, y - 8, x + 8, y + 8), gloss=True)


# half of the area inside the border's centre line, from corner to corner
SQ_LEFT = "M 64 18 H 32 C 24.3 18 18 24.3 18 32 V 96 C 18 103.7 24.3 110 32 110 H 64 Z"
SQ_UPPER = "M 105.9 22.1 C 103.3 19.5 99.7 18 96 18 H 32 C 24.3 18 18 24.3 18 32 V 96 C 18 99.7 19.5 103.3 22.1 105.9 Z"
for _cp, _half, _turn, _nm in ((0x25E7, SQ_LEFT, 0, "left half"), (0x25E8, SQ_LEFT, 180, "right half"),
                               (0x25E9, SQ_UPPER, 0, "upper left triangle"), (0x25EA, SQ_UPPER, 180, "lower right triangle")):
    def _sq(g, half=_half, turn=_turn):
        P(g, rr(18, 18, 92, 92, 14), "pearl", sh=False, bbox=(14, 14, 114, 114), gloss=False)
        # border and half are one shape: the pearl hem used to show outside the light half only
        Z(g, Shape().stroke(rr_d(18, 18, 92, 92, 14), 8) + Shape().fill(half).tf(R(turn, 64, 64)), "blue", bbox=(10, 10, 118, 118))
    sym(f"{_cp:x}", f"{N(_cp)}: a pearl rounded square with a blue border and its {_nm} filled")(_sq)


@sym("25ca", "lozenge: a blue diamond outline around a pearl centre")
def _(g):
    d = rpoly([(64, 8), (104, 64), (64, 120), (24, 64)], 8)
    P(g, d, "pearl", sh=False, bbox=(24, 8, 104, 120), gloss=False)
    Z(g, Shape().stroke(d, 10), "blue", bbox=(18, 4, 110, 124))


# ------------------------------------------------------------------------------ alarm bell (Unicode 17)
@sym("1fbfa", "alarm bell symbol: a gold bell with two red ringing arcs on each side")
def _(g):
    bell(g, 64, 22, 0.84)
    arcs = Shape()
    for r_, w in ((54, 7), (42, 6)):
        arcs = arcs + strk(arc(64, 58, r_, 156, 210), w) + strk(arc(64, 58, r_, -30, 24), w)
    Z(g, arcs, "red", bbox=(6, 26, 122, 90), gloss=False)


# ------------------------------------------------------------------------------ Tai Xuan Jing monograms, digrams, tetragrams  U+1D300-1D356
DIGRAMS = [(0, 2), (1, 2), (2, 0), (2, 1), (2, 2)]


def txj_line(g, y, state):
    segs = {0: [(24, 104)], 1: [(24, 54), (74, 104)], 2: [(24, 44), (54, 74), (84, 104)]}[state]
    for x0, x1 in segs:
        P(g, rr(x0, y - 6, x1 - x0, 12, 4), "gold", sh=False, bbox=(x0, y - 6, x1, y + 6), shine=False)


def txj(g, states):
    tablet(g, "plum")
    n = len(states)
    ys = {1: [64], 2: [46, 82], 4: [30, 54, 78, 102]}[n]
    for y, s in zip(ys, states):
        txj_line(g, y, s)


for _i in range(87):
    if _i == 0:
        _st, _nm = (2,), "monogram for earth"
    elif _i < 6:
        _st, _nm = DIGRAMS[_i - 1], f"digram {_i}"
    else:
        k = _i - 6
        _st, _nm = tuple((k // 3 ** p) % 3 for p in (3, 2, 1, 0)), f"tetragram {k + 1}"
    sym(f"{0x1D300 + _i:x}", f"{N(0x1D300 + _i)}: {_nm}, gold bars (solid, broken or twice-broken) stacked on a plum tablet")(lambda g, s=_st: txj(g, s))

# ------------------------------------------------------------------------------ Braille  U+2800-28FF
BRAILLE_POS = [(0, 0), (0, 1), (0, 2), (1, 0), (1, 1), (1, 2), (0, 3), (1, 3)]
for _i in range(256):
    def _br(g, v=_i):
        tablet(g, "plum")
        for bit, (c, r) in enumerate(BRAILLE_POS):
            x, y = 44 + c * 40, 28 + r * 24
            if v >> bit & 1:
                P(g, circ(x, y, 10), "yellow", sh=False, bbox=(x - 10, y - 10, x + 10, y + 10), gloss=True)
            else:
                P(g, circ(x, y, 4.5), "slate", sh=False, bbox=(x - 5, y - 5, x + 5, y + 5), gloss=False, flat=True, op=0.45)
    sym(f"{0x2800 + _i:x}", f"{N(0x2800 + _i)}: a plum tablet with a two-by-four dot cell, raised dots glowing yellow and empty positions as faint pits")(_br)
