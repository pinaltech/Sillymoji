"""Sillymoji Extended set, wave 10 (Spec 27.2): fills Miscellaneous Symbols, Dingbats, Ornamental Dingbats, Miscellaneous Technical,
Arrows, Miscellaneous Symbols and Arrows, Geometric Shapes (+ Extended), Alchemical Symbols, Musical Symbols, Enclosed Alphanumerics
(+ Supplement), Enclosed CJK, CJK Compatibility and Symbols for Legacy Computing (+ Supplement).

Outlines are SIL OFL Noto glyphs (extract.py --target fonts6 -> font_data6.py); the style of each glyph comes from its Unicode name
(data/wave10_table.py).  Legacy Computing Supplement has no Noto coverage, so its block mosaics and outlined characters are drawn from
their names; its pictographs are not covered yet (T.SKIPPED)."""
from waves.wave1_games import *  # noqa: F401,F403
from waves.wave1_games import text_shape, kanji
from waves.wave2_board_astro import Z
from waves.wave5_pictographs import tablet
from food.kit import ball
from objlib import *  # noqa: F401,F403
from reg import sym
import symlib
from symlib import mm, S, T as TR
from data import font_data6
from data import wave10_table as T

# badge-text CJK must not replace outlines other waves already rely on
for _ch, _g in font_data6.GLYPHS.items():
    symlib.GLYPHS.setdefault(_ch, _g)

CELL = (22, 22, 106, 106)  # terminal-tablet character cell; Legacy Computing art is placed by font cell, not by ink box


def cell_shape(ch, grow):
    adv, d = symlib.GLYPHS[ch]
    fx0, fy0, fx1, fy1 = T.LEGACY_CELL
    sc = (CELL[2] - CELL[0]) / (fx1 - fx0)
    tf = mm(TR(CELL[0], CELL[1]), mm(S(sc), TR(-fx0, -fy0)))
    return Shape()._add("fill", f'd="{d}"', symlib.path_bbox(d), grow / sc, tf)


def badge(g, cp, style, ramp):
    t = T.badge_text(cp)
    size = 58 if len(t) == 1 else 66 if len(t) == 2 else 72
    if style in ("ball", "ball2"):
        ball(g, 64, 64, 56, ramp, sh=False, crown=0.6)
        if style == "ball2":
            Z(g, Shape().ring(64, 64, 46, 4), "pearl", bbox=(14, 14, 114, 114), op=0.8)
            size -= 8
    else:
        P(g, rr(8, 8, 112, 112, 26), ramp, sh=True, bbox=(8, 8, 120, 120), gloss=True, crown=0.55)
    kanji(g, t, 64, 64, size, "pearl", 1.8 if not any(T.is_cjk(c) for c in t) else 1.4)


def cells(g, cp):
    tablet(g, "plum")
    x0, y0, x1, y1 = CELL
    w, h = x1 - x0, y1 - y0
    s = Shape()
    for a, b, c, d, gap in T.cell_rects(cp):
        gx, gy = (3.0, 3.0) if gap else (0, 0)
        s = s + Shape().rrect(x0 + a * w + gx, y0 + b * h + gy, (c - a) * w - 2 * gx, (d - b) * h - 2 * gy, 2.0 if gap else 0.6)
    Z(g, s, "lime", bbox=CELL)


def outlined(g, ch):
    adv, d = symlib.GLYPHS[ch]
    bb = symlib.path_bbox(d)
    sc = 80 / max(bb[2] - bb[0], bb[3] - bb[1])
    tf = mm(TR(64, 64), mm(S(sc), TR(-(bb[0] + bb[2]) / 2, -(bb[1] + bb[3]) / 2)))
    Z(g, Shape()._add("stroke", f'd="{d}"', bb, 7 / sc, tf), "teal", bbox=(14, 14, 114, 114))


def draw(g, cp, style, ramp, size, grow):
    ch = chr(cp)
    if style == "bare":
        Z(g, text_shape(ch, 64, 64, size, "box", grow), ramp, bbox=(14, 14, 114, 114))
    elif style == "tab":
        tablet(g)
        Z(g, text_shape(ch, 64, 64, size, "box", grow), ramp, bbox=(24, 24, 104, 104))
    elif style == "term":
        tablet(g, "plum")
        Z(g, cell_shape(ch, grow), ramp, bbox=CELL)
    elif style == "sqglyph":
        P(g, rr(8, 8, 112, 112, 26), ramp, sh=True, bbox=(8, 8, 120, 120), gloss=True, crown=0.55)
        kanji(g, ch, 64, 64, size, "pearl", grow)
    elif style in ("ball", "ball2", "sq"):
        badge(g, cp, style, ramp)
    elif style == "cells":
        cells(g, cp)
    elif style == "outlined":
        outlined(g, T.outlined_char(cp))


LOOK = {"bare": "a satin {r} glyph", "tab": "a satin {r} glyph on a pearl tablet", "term": "{r} terminal graphics on a plum terminal tablet",
        "sqglyph": "a pearl character group on a glossy {r} rounded square", "ball": "a glossy {r} disc with bold pearl text",
        "ball2": "a glossy {r} disc with a pearl inner ring and bold pearl text", "sq": "a glossy {r} rounded square with bold pearl text",
        "cells": "a lime block mosaic on a plum terminal tablet", "outlined": "a thick satin {r} outline of the character"}

for _cp, _k, (_st, _r, _sz, _gr, _sub, _grp) in T.all_rows():
    if _k and chr(_cp) not in symlib.GLYPHS:
        continue
    sym(f"{_cp:x}", f"{T.name(_cp)}: " + LOOK[_st].format(r=_r))(
        lambda g, cp=_cp, st=_st, r=_r, sz=_sz, gr=_gr: draw(g, cp, st, r, sz, gr))
