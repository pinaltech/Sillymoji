"""Sillymoji Extended set, wave 8 (Spec 27.2): punctuation, UI arrows, geometric targets/pies, math & science, dwarf planets, tallies and
Kaktovik numerals, Japanese square tiles, OCR icons, Roman/runic/Egyptian/Anatolian pictographs, Tai Xuan Jing, Braille and SignWriting.
Font glyph outlines (SIL OFL Noto fonts) come from extract_fonts4.py -> font_data4.py; everything else is drawn."""
import math
from waves.wave1_games import *  # noqa: F401,F403
from waves.wave1_games import INK, text_shape, rr_d
from waves.wave2_board_astro import Z, ln, strk, pol  # noqa: F401
from waves.wave3_retro_xiangqi import bell
from waves.wave5_pictographs import tablet
from objlib import *  # noqa: F401,F403
from reg import sym
import symlib
from data import font_data4
from data import wave8_table as T

symlib.GLYPHS.update(font_data4.GLYPHS)
N = T.name_of

# ------------------------------------------------------------------------------ font-based glyphs
for _cp, _f, _r, _st, _sz, _gr, _sub in T.ITEMS:
    if chr(_cp) not in font_data4.GLYPHS:
        continue

    def _fg(g, cp=_cp, r=_r, st=_st, sz=_sz, gr=_gr):
        ch = chr(cp)
        if st == "tab":
            tablet(g)
            Z(g, text_shape(ch, 64, 64, sz, "box", gr), r)
        elif st == "tile":
            P(g, rr(8, 8, 112, 112, 26), r, sh=True, bbox=(8, 8, 120, 120), gloss=True, crown=0.55)
            P(g, text_shape(ch, 64, 64, sz, "box", gr), "pearl", sh=False, bbox=(14, 14, 114, 114), gloss=False, flat=True)
        elif st == "egy":
            P(g, rr(12, 12, 104, 104, 26), "navy", sh=True, bbox=(12, 12, 116, 116), gloss=True)
            Z(g, text_shape(ch, 64, 64, sz, "box", gr), "gold")
        elif st == "rune":
            P(g, rr(12, 8, 104, 112, 30), "rock", sh=True, bbox=(12, 8, 116, 120), gloss=True)
            Z(g, text_shape(ch, 64, 64, sz, "box", gr), r)
        elif st == "disc":
            P(g, circ(64, 64, 56), "terra", sh=True, bbox=(8, 8, 120, 120), gloss=True, crown=0.55)
            Z(g, Shape().ring(64, 64, 48, 2.6), "plum", bbox=(14, 14, 114, 114), op=0.35)
            P(g, text_shape(ch, 64, 64, sz, "box", gr), r, sh=False, bbox=(24, 24, 104, 104), gloss=False, flat=True)
        else:
            Z(g, text_shape(ch, 64, 64, sz, "box", gr), r)
    sym(f"{_cp:x}", f"{N(_cp)}: a satin {_r} glyph" + (" on a tablet" if _st in ("tab", "egy", "rune", "tile") else ""))(_fg)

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


@sym("1f78b", "round target: a red ring with crosshair ticks and a red centre dot over a pearl disc")
def _(g):
    disc_base(g)
    Z(g, Shape().ring(64, 64, 44, 9) + ln(64, 8, 64, 34, 8) + ln(64, 94, 64, 120, 8) + ln(8, 64, 34, 64, 8) + ln(94, 64, 120, 64, 8), "red", bbox=(4, 4, 124, 124))
    P(g, circ(64, 64, 7), "red", sh=False, bbox=(57, 57, 71, 71), gloss=True)


@sym("1f796", "square target: a red rounded-square ring with crosshair ticks and a red centre dot")
def _(g):
    P(g, rr(14, 14, 100, 100, 18), "pearl", hem=True, sh=True, bbox=(14, 14, 114, 114), gloss=False)
    Z(g, Shape().stroke(rr_d(21, 21, 86, 86, 12), 9) + ln(64, 8, 64, 34, 8) + ln(64, 94, 64, 120, 8) + ln(8, 64, 34, 64, 8) + ln(94, 64, 120, 64, 8), "red", bbox=(4, 4, 124, 124))
    P(g, circ(64, 64, 7), "red", sh=False, bbox=(57, 57, 71, 71), gloss=True)


@sym("1f79c", "diamond target: a red diamond ring with crosshair ticks and a red centre dot")
def _(g):
    P(g, rpoly([(64, 8), (120, 64), (64, 120), (8, 64)], 10), "pearl", hem=True, sh=True, bbox=(8, 8, 120, 120), gloss=False)
    Z(g, Shape().stroke(rpoly([(64, 26), (102, 64), (64, 102), (26, 64)], 6), 9) + ln(64, 8, 64, 22, 7) + ln(64, 106, 64, 120, 7) + ln(8, 64, 22, 64, 7) + ln(106, 64, 120, 64, 7), "red", bbox=(4, 4, 124, 124))
    P(g, circ(64, 64, 7), "red", sh=False, bbox=(57, 57, 71, 71), gloss=True)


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


@sym("25cc", "dotted circle: twelve plump grey-blue dots arranged in a circle")
def _(g):
    for i in range(12):
        a = math.radians(i * 30 - 90)
        x, y = 64 + 46 * math.cos(a), 64 + 46 * math.sin(a)
        P(g, circ(x, y, 8), "slate", sh=False, bbox=(x - 8, y - 8, x + 8, y + 8), gloss=True)


def sq_base(g):
    P(g, rr(14, 14, 100, 100, 18), "pearl", hem=True, sh=True, bbox=(14, 14, 114, 114), gloss=False)


for _cp, _clip, _nm in ((0x25E7, "M 14 14 H 64 V 114 H 14 Z", "left half"), (0x25E8, "M 64 14 H 114 V 114 H 64 Z", "right half"),
                        (0x25E9, "M 14 14 H 114 L 14 114 Z", "upper left triangle"), (0x25EA, "M 114 14 V 114 H 14 Z", "lower right triangle")):
    def _sq(g, clip=_clip):
        sq_base(g)
        P(g, rr(14, 14, 100, 100, 18), "blue", sh=False, bbox=(14, 14, 114, 114), gloss=True, clip=clip)
        Z(g, Shape().stroke(rr_d(18.5, 18.5, 91, 91, 14), 8), "blue", bbox=(10, 10, 118, 118))
    sym(f"{_cp:x}", f"{N(_cp)}: a pearl rounded square with a blue border and its {_nm} filled")(_sq)


@sym("25ca", "lozenge: a blue diamond outline around a pearl centre")
def _(g):
    d = rpoly([(64, 8), (104, 64), (64, 120), (24, 64)], 8)
    P(g, d, "pearl", sh=False, bbox=(24, 8, 104, 120), gloss=False)
    Z(g, Shape().stroke(d, 10), "blue", bbox=(18, 4, 110, 124))


# ------------------------------------------------------------------------------ alarm bell (Unicode 17)
@sym("1fbfa", "alarm bell symbol: a gold bell with a red ringing arcs on both sides")
def _(g):
    bell(g, 64, 8, 1.0)
    for a0, a1 in ((150, 210), (-30, 30)):
        Z(g, strk(arc(64, 60, 56, a0, a1), 8), "red", bbox=(4, 20, 124, 100))
    Z(g, strk(arc(64, 60, 44, 152, 208), 6) + strk(arc(64, 60, 44, -28, 28), 6), "red", bbox=(14, 24, 114, 96))


# ------------------------------------------------------------------------------ Tai Xuan Jing monograms, digrams, tetragrams  U+1D300-1D356
DIGRAMS = [(0, 2), (1, 2), (2, 0), (2, 1), (2, 2)]


def txj_line(g, y, state):
    segs = {0: [(24, 104)], 1: [(24, 54), (74, 104)], 2: [(24, 44), (54, 74), (84, 104)]}[state]
    for x0, x1 in segs:
        P(g, rr(x0, y - 6, x1 - x0, 12, 4), "gold", sh=False, bbox=(x0, y - 6, x1, y + 6), gloss=True)


def txj(g, states):
    P(g, rr(8, 8, 112, 112, 26), "plum", sh=True, bbox=(8, 8, 120, 120), gloss=True, crown=0.5)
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
        P(g, rr(8, 8, 112, 112, 26), "plum", sh=True, bbox=(8, 8, 120, 120), gloss=True, crown=0.5)
        for bit, (c, r) in enumerate(BRAILLE_POS):
            x, y = 44 + c * 40, 28 + r * 24
            if v >> bit & 1:
                P(g, circ(x, y, 10), "yellow", sh=False, bbox=(x - 10, y - 10, x + 10, y + 10), gloss=True)
            else:
                P(g, circ(x, y, 4.5), "slate", sh=False, bbox=(x - 5, y - 5, x + 5, y + 5), gloss=False, flat=True, op=0.45)
    sym(f"{0x2800 + _i:x}", f"{N(0x2800 + _i)}: a plum tablet with a two-by-four dot cell, raised dots glowing yellow and empty positions as faint pits")(_br)
