"""Sillymoji Extended set, wave 10 (Spec 27.2): fills Miscellaneous Symbols, Dingbats, Ornamental Dingbats, Miscellaneous Technical,
Arrows, Miscellaneous Symbols and Arrows, Geometric Shapes (+ Extended), Alchemical Symbols, Musical Symbols, Enclosed Alphanumerics
(+ Supplement), Enclosed CJK, CJK Compatibility and Symbols for Legacy Computing (+ Supplement).

Outlines are SIL OFL Noto glyphs (extract.py --target fonts6 -> font_data6.py); the style of each glyph comes from its Unicode name
(data/wave10_table.py).  Legacy Computing Supplement has no Noto coverage, so its block mosaics and outlined characters are drawn from
their names; its pictographs are not covered yet (T.SKIPPED)."""
import re
from waves.wave1_games import *  # noqa: F401,F403
from waves.wave1_games import text_shape, kanji
from waves.wave2_board_astro import Z, badge_line
from waves.wave5_pictographs import tablet
from food.kit import ball
from objlib import *  # noqa: F401,F403
from reg import sym
import symlib
from symlib import mm, poly_d, S, T as TR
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
    size, k = 58 if len(t) == 1 else 66 if len(t) == 2 else 72, 1.0
    if style in ("ball", "ball2"):
        ball(g, 64, 64, 56, ramp, sh=False, crown=0.6)
        if style == "ball2":
            Z(g, Shape().ring(64, 64, 46, 4), "pearl", bbox=(14, 14, 114, 114), op=0.8)
            size, k = size - 8, 0.86
    else:
        P(g, rr(8, 8, 112, 112, 26), ramp, sh=True, bbox=(8, 8, 120, 120), gloss=True, crown=0.55)
    if t.isascii() and (len(t) == 1 or t.isdigit()):
        P(g, badge_line(t, k), "pearl", sh=False, bbox=(30, 30, 98, 98), gloss=False, flat=True)
        return
    kanji(g, t, 64, 64, size, "pearl", 1.8 if not any(T.is_cjk(c) for c in t) else 1.4)


def union_d(rects):
    """One outline around touching cells; separate rects leave an antialiased hairline along every shared edge."""
    xs = sorted({v for r in rects for v in (r[0], r[2])})
    ys = sorted({v for r in rects for v in (r[1], r[3])})
    edges = {}
    for i in range(len(xs) - 1):
        for j in range(len(ys) - 1):
            mx, my = (xs[i] + xs[i + 1]) / 2, (ys[j] + ys[j + 1]) / 2
            if any(r[0] < mx < r[2] and r[1] < my < r[3] for r in rects):
                q = [(xs[i], ys[j]), (xs[i + 1], ys[j]), (xs[i + 1], ys[j + 1]), (xs[i], ys[j + 1])]
                for a, b in zip(q, q[1:] + q[:1]):
                    if b in edges.get(a, ()) or a in edges.get(b, ()):
                        edges[b].remove(a)
                    else:
                        edges.setdefault(a, []).append(b)
    out = []
    while any(edges.values()):
        p = start = next(a for a, bs in edges.items() if bs)
        d, loop = None, []
        while True:
            # turning right where two cells meet corner to corner keeps them separate loops
            nxt = max(edges[p], key=lambda b: 0 if d is None else d[0] * (b[1] - p[1]) - d[1] * (b[0] - p[0]))
            edges[p].remove(nxt)
            nd = (nxt[0] - p[0], nxt[1] - p[1])
            if d is None or d[0] * nd[1] - d[1] * nd[0]:
                loop.append(p)
            p, d = nxt, nd
            if p == start:
                break
        out.append(poly_d(loop))
    return " ".join(out)


def cells(g, cp):
    tablet(g, "plum")
    x0, y0, x1, y1 = CELL
    w, h = x1 - x0, y1 - y0
    rects = T.cell_rects(cp)
    if rects[0][4]:
        s = Shape()
        for a, b, c, d, _ in rects:
            s = s + Shape().rrect(x0 + a * w + 3, y0 + b * h + 3, (c - a) * w - 6, (d - b) * h - 6, 2.0)
    else:
        s = Shape().fill(union_d([(x0 + a * w, y0 + b * h, x0 + c * w, y0 + d * h) for a, b, c, d, _ in rects]))
    Z(g, s, "lime", bbox=CELL, gloss=False)


def outlined(g, ch):
    adv, d = symlib.GLYPHS[ch]
    bb = symlib.path_bbox(d)
    sc = 80 / max(bb[2] - bb[0], bb[3] - bb[1])
    tf = mm(TR(64, 64), mm(S(sc), TR(-(bb[0] + bb[2]) / 2, -(bb[1] + bb[3]) / 2)))
    Z(g, Shape()._add("stroke", f'd="{d}"', bb, 7 / sc, tf), "teal", bbox=(14, 14, 114, 114))


# Compact music signs big enough for the gloss ellipse; on every other one it lands as a hard-edged patch.
SOLID_MUSIC = (0x1D147, 0x1D153, 0x1D158)


def bars(*rects):
    s = Shape()
    for x, y, w, h in rects:
        s = s.fill(rr(x, y, w, h, 1.5))
    return s


def staff(ys):
    return bars(*((8, y, 112, 8) for y in ys))


# Straight-line signs are drawn, not traced: the font's strokes are half a pixel wide at 16px.  Every bar is 8px or more
# with its edges on multiples of 8, so it fills whole pixels at 16px even where that puts the sign 4px off centre.
RULED = {
    0x1D100: bars((56, 12, 8, 104)), 0x1D101: bars((48, 12, 8, 104), (72, 12, 8, 104)),
    0x1D102: bars((40, 12, 8, 104), (64, 12, 24, 104)), 0x1D103: bars((40, 12, 24, 104), (80, 12, 8, 104)),
    0x1D104: bars(*((56, y, 8, 16) for y in range(8, 120, 24))), 0x1D105: bars((56, 36, 8, 56)),
    0x1D106: bars((24, 12, 24, 104), (64, 12, 8, 104)).disc(92, 50, 9).disc(92, 78, 9),
    0x1D107: bars((80, 12, 24, 104), (56, 12, 8, 104)).disc(36, 50, 9).disc(36, 78, 9),
    0x1D116: staff((56,)), 0x1D117: staff((48, 72)), 0x1D118: staff((32, 56, 80)), 0x1D119: staff((24, 48, 72, 96)),
    0x1D11A: staff((8, 32, 56, 80, 104)), 0x1D11B: staff((16, 32, 48, 64, 80, 96)),
    0x1D125: bars((40, 12, 16, 104), (72, 12, 16, 104)), 0x1D126: Shape().stroke(rrect_d(44, 16, 40, 96, 1), 8),
    0x1D192: Shape().stroke("M 116 34 L 14 64 L 116 94", 8), 0x1D193: Shape().stroke("M 12 34 L 114 64 L 12 94", 8),
    0x1D1A0: bars((56, 12, 12, 104)), 0x1D1C1: bars((56, 12, 10, 104)), 0x1D1C2: bars((56, 29, 10, 70)),
}
# extra outline weight for traced signs whose thin strokes drop below a pixel at 16px, limited by the smallest counter
HEAVIER = {0x1D1B0: 4.5, 0x1D1B6: 4.5, 0x1D1B7: 4.5, 0x1D1BB: 3.5, 0x1D1BD: 3, 0x1D1BF: 3}
HEAVIER.update({c: 3 for c in (0x1D115, 0x1D12C, 0x1D12D, 0x1D1B8, 0x1D1D2, 0x1D1DF, 0x1D1E8, 0x1D114, 0x1D183, 0x1D184, 0x1D1A6, 0x1D1A7,
                               0x1D1BC, 0x1D1BE, 0x1D1C0)})
HEAVIER.update({c: 2 for c in (0x1D12B, 0x1D12E, 0x1D12F, 0x1D133, 0x1D13F, 0x1D140, 0x1D141, 0x1D142, 0x1D162, 0x1D194,
                               0x1D195, 0x1D1E9, 0x1D1EA, 0x1D11C, 0x1D11D, 0x1D1D3, 0x1D1D5)})
HEAVIER.update({c: 1.2 for c in (0x1D130, 0x1D131, 0x1D1D7, 0x1D1DB, 0x1D138, 0x1D139, 0x1D163, 0x1D164, 0x1D1AE)})


def eight(cy, cx):
    return text_shape("8", cx, cy, 21, "cap", 0.4)


OTTAVA = {0x1D11F: (0x1D11E, 78, 80, 18, 64), 0x1D120: (0x1D11E, 51, 76, 110, 66),
          0x1D123: (0x1D122, 78, 80, 18, 60), 0x1D124: (0x1D122, 49, 80, 109, 66)}


SPIRIT_SPLIT = 940  # font units: S and P sit to the right of this in U+1F747


def draw(g, cp, style, ramp, size, grow):
    ch = chr(cp)
    if cp in OTTAVA:  # the font's 8 is too small and touches the clef
        clef, cy, h, y8, x8 = OTTAVA[cp]
        Z(g, text_shape(chr(clef), 64, cy, h, "box", 2.6 if clef == 0x1D11E else 1.0) + eight(y8, x8), ramp, bbox=(24, 8, 104, 120), gloss=False)
        return
    if cp in RULED:
        Z(g, RULED[cp], ramp, bbox=(14, 14, 114, 114), gloss=False)
        return
    if 0x1D100 <= cp <= 0x1D1FF:
        Z(g, text_shape(ch, 64, 64, size, "box", grow + HEAVIER.get(cp, 0)), ramp, bbox=(14, 14, 114, 114), gloss=cp in SOLID_MUSIC)
        return
    if cp == 0x1F747:  # side by side, the font's letters are 3px tall at 16px, so they go below the mark
        marks = re.findall(r"M[^M]*", symlib.GLYPHS[ch][1])
        letters = [d for d in marks if symlib.path_bbox(d)[0] >= SPIRIT_SPLIT]
        sh = Shape()
        for part, cy, w in (([d for d in marks if d not in letters], 36, 92), (letters, 86, 74)):
            d = " ".join(part)
            bb = symlib.path_bbox(d)
            k = w / (bb[2] - bb[0])
            sh = sh._add("fill", f'd="{d}"', bb, 2.0 / k, mm(TR(64, cy), mm(S(k), TR(-(bb[0] + bb[2]) / 2, -(bb[1] + bb[3]) / 2))))
        Z(g, sh, ramp, bbox=(14, 14, 114, 114))
        return
    if style == "bare":
        Z(g, text_shape(ch, 64, 64, size, "box", grow), ramp, bbox=(14, 14, 114, 114))
    elif style == "squared":
        P(g, rr(8, 8, 112, 112, 26), ramp, sh=True, bbox=(8, 8, 120, 120), gloss=True, crown=0.55)
        t = T.SQUARED[cp][0]
        P(g, text_shape(t, 64, 64, {2: 40, 3: 34}.get(len(t), 31), "cap", 1.8), "pearl", sh=False, bbox=(30, 30, 98, 98), gloss=False, flat=True)
    elif style == "term":
        tablet(g, "plum")
        Z(g, cell_shape(ch, grow), ramp, bbox=CELL, gloss=False)
    elif style == "sqglyph":
        P(g, rr(8, 8, 112, 112, 26), ramp, sh=True, bbox=(8, 8, 120, 120), gloss=True, crown=0.55)
        kanji(g, ch, 64, 64, size, "pearl", grow)
    elif style in ("ball", "ball2", "sq"):
        badge(g, cp, style, ramp)
    elif style == "cells":
        cells(g, cp)
    elif style == "outlined":
        outlined(g, T.outlined_char(cp))


LOOK = {"bare": "a satin {r} glyph", "squared": "a pearl abbreviation on a glossy {r} rounded square", "term": "{r} terminal graphics on a plum terminal tablet",
        "sqglyph": "a pearl character group on a glossy {r} rounded square", "ball": "a glossy {r} disc with bold pearl text",
        "ball2": "a glossy {r} disc with a pearl inner ring and bold pearl text", "sq": "a glossy {r} rounded square with bold pearl text",
        "cells": "a lime block mosaic on a plum terminal tablet", "outlined": "a thick satin {r} outline of the character"}

for _cp, _k, (_st, _r, _sz, _gr, _sub, _grp) in T.all_rows():
    if _k and chr(_cp) not in symlib.GLYPHS:
        continue
    sym(f"{_cp:x}", f"{T.name(_cp)}: " + LOOK[_st].format(r=_r))(
        lambda g, cp=_cp, st=_st, r=_r, sz=_sz, gr=_gr: draw(g, cp, st, r, sz, gr))
