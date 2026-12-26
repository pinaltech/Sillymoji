"""Sillymoji Extended set, wave 10 (Spec 27.2): fills Miscellaneous Symbols, Dingbats, Ornamental Dingbats, Miscellaneous Technical,
Arrows, Miscellaneous Symbols and Arrows, Geometric Shapes (+ Extended), Alchemical Symbols, Musical Symbols, Enclosed Alphanumerics
(+ Supplement), Enclosed CJK, CJK Compatibility and Symbols for Legacy Computing (+ Supplement).

Outlines are SIL OFL Noto glyphs (extract.py --target fonts6 -> font_data6.py); the style of each glyph comes from its Unicode name
(data/wave10_table.py).  Legacy Computing Supplement has no Noto coverage, so its block mosaics and outlined characters are drawn from
their names; its pictographs are not covered yet (T.SKIPPED)."""
import math
import re
from waves.wave1_games import *  # noqa: F401,F403
from waves.wave1_games import text_shape, kanji
from waves.wave2_board_astro import Z, badge_line
from waves.wave5_pictographs import MIRROR, STAR_SHAPES, tablet, fermata, half_star, note, note_flags, turned
from waves.wave7_badges_scripts import crosshair
from waves import wave10_enclosed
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


def bake(d, fx, fy):
    # a matrix() is printed with two decimals, which turns a 0.084 scale into 0.08
    out, cmd, i = [], "", 0
    for t in re.findall(r"[MLHVQCZ]|-?\d*\.?\d+", d):
        if t.isalpha():
            cmd, i = t, 0
            out.append(t)
        else:
            x_axis = cmd == "H" or cmd != "V" and i % 2 == 0
            out.append(symlib.f((fx if x_axis else fy)(float(t))))
            i += 1
    return " ".join(out)


def cell_shape(ch, grow):
    adv, d = symlib.GLYPHS[ch]
    fx0, fy0, fx1, fy1 = T.LEGACY_CELL
    sc = (CELL[2] - CELL[0]) / (fx1 - fx0)
    d = bake(d, lambda x: CELL[0] + (x - fx0) * sc, lambda y: CELL[1] + (y - fy0) * sc)
    return Shape()._add("fill", f'd="{d}"', symlib.path_bbox(d), grow)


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
    kanji(g, t.translate(wave10_enclosed.SQUARE_CUT), 64, 64, size, "pearl", 1.8 if not any(T.is_cjk(c) for c in t) else T.kanji_grow(t, 1.4))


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


# O's bowl with a diagonal tail 15u wide: the font's tail closes up under the 9u stroke at the shared cap height
OUTLINED_Q = ("M 58.27 35.41 Q 37.51 35.41 37.51 64.62 Q 37.51 93.84 58.27 93.84 Q 79.16 93.84 79.16 64.62 Q 79.16 35.41 58.27 35.41 Z "
              "M 58.27 111.24 Q 38.63 111.24 27.25 98.87 Q 15.88 86.5 15.88 64.62 Q 15.88 42.74 27.25 30.37 Q 38.63 18 58.27 18 "
              "Q 77.91 18 89.35 30.37 Q 100.79 42.74 100.79 64.62 Q 100.79 81.03 94.36 92.09 L 112 107 L 102.5 119 L 84.19 103.52 "
              "Q 73.79 111.24 58.27 111.24 Z")
# the font's two notches meet at the stem, where the 9u strokes weld and cut the stem off from the arms; both stop 2.7u short
OUTLINED_K_NOTCH = (("V-418Q246 -417 247 -417Q249 -417 249 -418L419 -682", "V-440H263.2L419 -682"),
                    ("L249 -342Q249 -343 247 -343Q246 -343 246 -342V-57", "L263.2 -320H246V-57"))


def outlined(g, ch):
    if ch == "Q":
        d = OUTLINED_Q
    else:
        adv, d = symlib.GLYPHS[ch]
        for old, new in OUTLINED_K_NOTCH if ch == "K" else ():
            d = d.replace(old, new)
        bb = symlib.path_bbox(d)
        sc = 92 / 740  # one cap height for the series, baseline at font y = 0
        mid = (bb[0] + bb[2]) / 2
        d = bake(d, lambda x: 64 + (x - mid) * sc, lambda y: 110 + y * sc)
    Z(g, Shape()._add("stroke", f'd="{d}"', symlib.path_bbox(d), 9), "blue", bbox=(14, 14, 114, 114))


# Compact music signs big enough for the gloss ellipse; on every other one it lands as a hard-edged patch.
SOLID_MUSIC = (0x1D147, 0x1D153, 0x1D158)


def bars(*rects):
    s = Shape()
    for x, y, w, h in rects:
        s = s.fill(rr(x, y, w, h, 1.5))
    return s


def frame(*rects):
    """Bars that cross, as one outline: overlapping rects show a hairline step where their edges blend twice."""
    return Shape().fill(union_d([(x + 1.5, y + 1.5, x + w - 1.5, y + h - 1.5) for x, y, w, h in rects]), 3)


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
    0x1D125: bars((40, 12, 16, 104), (72, 12, 16, 104)),
    0x1D126: Shape().fill(rr(40, 12, 48, 104, 1.5) + " M 48 20 H 80 V 108 H 48 Z", eo=True),
    # rests: the bars overlap by 4 so that no seam shows; the whole rest hangs from its line, the half rest stands on it
    0x1D129: bars((16, 32, 8, 56), (104, 32, 8, 56), (20, 48, 88, 24)), 0x1D13A: bars((8, 40, 112, 8), (8, 80, 112, 8), (32, 44, 64, 40)),
    0x1D13B: bars((8, 56, 112, 8), (32, 60, 64, 20)), 0x1D13C: bars((8, 64, 112, 8), (32, 48, 64, 20)),
    0x1D192: Shape().stroke("M 116 34 L 14 64 L 116 94", 8), 0x1D193: Shape().stroke("M 12 34 L 114 64 L 12 94", 8),
    0x1D1A0: bars((56, 16, 16, 96)),
    # mensural rests: one stroke, three, two and one staff spaces long
    0x1D1C1: bars((48, 8, 24, 104)), 0x1D1C2: bars((48, 24, 24, 72)), 0x1D1C3: bars((48, 40, 24, 40)),
    0x1D1C6: frame((40, 40, 48, 16), (40, 40, 16, 48)),
    # box lines and horizontal scan lines differ only by their place in the character cell
    0x23B8: bars((24, 12, 8, 104)), 0x23B9: bars((96, 12, 8, 104)),
    0x23BA: bars((16, 16, 96, 8)), 0x23BB: bars((16, 40, 96, 8)), 0x23BC: bars((16, 80, 96, 8)), 0x23BD: bars((16, 104, 96, 8)),
    # a semibrevis rest hangs from the staff line, a minima rest stands on it
    0x1D1C4: frame((8, 56, 112, 8), (56, 60, 16, 28)), 0x1D1C5: frame((8, 56, 112, 8), (56, 32, 16, 28)),
    0x1D1B6: frame((16, 80, 8, 40), (16, 88, 96, 8), (16, 104, 96, 8), (104, 8, 8, 112)),
    0x1D1B7: frame((40, 80, 8, 40), (40, 88, 48, 8), (40, 104, 48, 8), (80, 8, 8, 112)),
    0x1D1B8: frame((8, 32, 8, 56), (112, 32, 8, 56), (8, 40, 112, 8), (8, 72, 112, 8)),
    0x1D1E0: frame((40, 24, 44, 32), (40, 72, 44, 32), (80, 12, 8, 104)),
    0x1D1E1: bars((8, 36, 8, 56), (112, 36, 8, 56)) + frame((24, 36, 8, 56), (96, 36, 8, 56), (24, 40, 80, 16), (24, 72, 80, 16)),
}
# the chart form is a dashed box; an oval replaces the placeholder words, which were unreadable
_NULL = bars(*((x, y, 24, 8) for y in (16, 104) for x in (16, 52, 88)), *((x, y, 8, 24) for x in (16, 104) for y in (16, 52, 88)))
RULED[0x1D159] = _NULL + Shape().stroke(ell(64, 64, 27, 19), 10).tf(R(-20, 64, 64))


def slant(cx, w, rise, n):
    """Tremolo beams: one 16px bar at one 26px pitch, however many there are."""
    s = Shape()
    for i in range(n):
        y = 64 + (i - (n - 1) / 2) * 26
        s = s.fill(poly_d([(cx - w / 2, y + rise / 2 - 8), (cx + w / 2, y - rise / 2 - 8), (cx + w / 2, y - rise / 2 + 8), (cx - w / 2, y + rise / 2 + 8)]), 1.5)
    return s


def diagonals(cx, cy, reach, w):
    """Two crossed bars with square ends; the font's are bent and end at uneven angles."""
    s = Shape()
    for deg in (45, -45):
        s = s + Shape().fill(rr(cx - reach, cy - w / 2, 2 * reach, w, 1.5)).tf(R(deg, cx, cy))
    return s


def ripple(y0, folds, step, foot=None):
    """Arpeggio line: half waves of one height; it ends in a quarter wave, or runs straight down to `foot`."""
    k, pts = 7, [(64 + (6.5 if i % 2 == 0 else -6.5), y0 + (i + .5) * step) for i in range(folds)]
    d = f"M 64 {y0} Q 70.5 {y0 + step * .2:.2f} {pts[0][0]} {pts[0][1]:.2f}"
    for (x1, y1), (x2, y2) in zip(pts, pts[1:]):
        d += f" C {x1} {y1 + k:.2f} {x2} {y2 - k:.2f} {x2} {y2:.2f}"
    x, y = pts[-1]
    end = f" C {x} {y + 6:.2f} 64 {y + 5:.2f} 64 {y + 13:.2f} V {foot}" if foot else f" Q {x} {y + step * .3:.2f} 64 {y + step * .5:.2f}"
    return Shape().stroke(d + end, 8.5)


RULED.update({
    0x1D143: diagonals(64, 64, 64.9, 13), 0x1D145: Shape().ring(64, 64, 44.5, 12) + diagonals(64, 64, 45, 12),
    0x1D15A: Shape().fill(rr(48, 16, 32, 96, 1.5) + " " + rr(56, 24, 16, 80, .5), eo=True), 0x1D15B: bars((48, 16, 32, 96)),
    # the head is the whole note's, between two pairs of bars
    0x1D15C: bars(*((x, 32, 8, 64) for x in (8, 24, 96, 112))) + turned((64, 64, 35, 24, 0), (64, 64, 14, 17, -38)),
    0x1D162: note(44, 3), 0x1D163: note(44, 4), 0x1D164: note(44, 5),
    0x1D16A: slant(64, 88, 28, 1), 0x1D16B: slant(64, 88, 28, 2), 0x1D16C: slant(64, 88, 28, 3),
    0x1D183: ripple(14, 8, 12.5), 0x1D184: ripple(14, 5, 12.5, 92) + Shape().fill(poly_d([(51, 88), (77, 88), (64, 114)]), 3),
    0x1D195: note(44, 1).tf(S(.88, .88, 64, 64)),
    0x1D194: note(44, 1).tf(S(.88, .88, 64, 64)) + Shape().fill(rr(34, 52.5, 73, 7, 1.5)).tf(R(-30, 65, 56)),
    0x1D199: text_shape(chr(0x1D197), 64, 64, 100, "box", 1.2).fill(rr(60, 29, 8, 70, 1.5)),
})


# the font draws 1f7ad like 1f7ac; arm widths follow the steps of the chart
for _cp, _w in ((0x1F7AD, 29.4), (0x1F7AE, 34.6)):
    _half = (97.2 * math.sqrt(2) - _w) / 2
    RULED[_cp] = Shape()
    for _deg in (45, -45):
        RULED[_cp] = RULED[_cp] + Shape().fill(rr(64 - _half, 64 - _w / 2, 2 * _half, _w, 0.6)).tf(R(_deg, 64, 64))
RULED[0x2732] = Shape()
for _deg in range(0, 360, 60):  # 3.5px between neighbouring spokes
    RULED[0x2732] = RULED[0x2732] + Shape().fill(rr(56, 13.4, 16, 33.1, 1)).tf(R(_deg, 64, 64))
STAR_SHAPES[0x2738] = Shape().fill(poly_d(star_pts(64, 64, 53.2, 27.2, 8, -67.5)), 1.2)  # the font's barely differs from 2737
STAR_SHAPES[0x2713] = Shape().fill(  # slimmer than the heavy 2714
    "M 19 81 C 20.5 75.5 25 72.5 30 72 C 33 71.7 33.6 73 34.6 75.8 L 39.5 90 L 75 36 C 84 24 93 15.5 107 14.6 C 109.2 14.5 109.6 16.4 108.2 18 "
    "C 98 28 80 46 67.5 66 C 58 81 50.5 95 45.5 107.5 C 43.5 112.5 42 114 38 114 C 33 114 30.5 113.6 28.5 109.5 C 24 100 21 91 19 84 Q 18.6 82.5 19 81 Z")
# the font's ballot crosses end in ragged brush hairs; the smooth ends follow 2713
STAR_SHAPES[0x2717] = Shape().fill(
    "M 69.6 39.4 C 75.5 31.5 83.5 22.5 89.8 16 C 92.4 13.4 95.3 13 98 13.3 C 102.2 13.8 103.3 18 101 21.4 C 94 31.5 85 44 77.3 55 "
    "C 83 66 89.2 77.5 92 87.2 C 93 90.8 91.7 93 89 94.8 C 85.6 97 82 96.4 79.5 93.2 C 74 86.5 69.5 80 64.8 71.9 "
    "C 57 82 49.5 93.5 43.2 105.2 C 40.6 110.2 38 113.9 33.6 114.2 C 28.4 114.5 23.6 109.5 25 103.2 C 25.6 100.6 31.5 90 37.8 80.4 C 43.8 71.4 50 62.4 56.6 55 "
    "C 52.4 45.5 48 35.5 45.6 26.6 C 44.7 23 45.8 20.6 48.5 19.5 C 51.2 18.5 54.6 18 57 18.4 C 59.4 18.8 60.4 20.8 61.5 23 Z")
STAR_SHAPES[0x2718] = Shape().fill(
    "M 62 46.1 C 69.5 38 80 26 89 18.4 C 92.4 15.5 95.6 13.6 98.8 16 C 101.8 18.2 104.2 21.6 105.4 25 C 106.4 28 105.6 30.6 103.4 32.8 C 92.5 43 83 52.5 74.5 64 "
    "C 81 72.6 87 80.4 92.4 86.8 C 94.6 89.6 94.6 92.4 92.6 95.6 C 89.6 100.6 85.4 104.4 79.4 107 C 75.8 108.4 72.6 107.6 70 104.4 C 65 98.4 60.6 92.2 56.3 86.3 "
    "C 51 92.4 46.2 98.6 42.2 104.6 C 40.4 107.6 39.4 110.4 37.4 112.4 C 35 114.8 32 114.4 29.6 111.8 C 26 108 23.4 103.6 22.3 98.8 C 21.6 95.8 22.4 93 24.2 90.4 C 30 81.8 37 73.6 44.3 65.8 "
    "C 38.6 54.4 33.6 42 29.6 31.4 C 28.2 27.6 29 24.8 32 22.8 C 35 20.8 38 19.6 40.8 19.4 C 43.6 19.2 45.4 20.6 47 23 C 52.4 31 56.4 38.6 62 46.1 Z")


def lozenge_square():
    """One concave side turned four times; the font's sign is taller than wide."""
    outer = [(-218, -218), (-166, -190), (-108, -176), (-51, -162), (0, -162), (51, -162), (108, -176), (166, -190), (218, -218)]
    inner = [(-108, -108), (-91, -101), (-62, -95), (-33, -89), (0, -89), (33, -89), (62, -95), (91, -101), (108, -108)]
    out = []
    for side in (outer, inner):
        pts = [(c * x - s * y, s * x + c * y) for c, s in ((1, 0), (0, 1), (-1, 0), (0, -1)) for x, y in side[:-1]]
        pts = [f"{64 + x * .222:.2f} {64 + y * .222:.2f}" for x, y in pts + pts[:1]]
        out.append(f"M {pts[0]} " + " ".join(f"Q {a} {b}" for a, b in zip(pts[1::2], pts[2::2])) + " Z")
    return Shape().fill(" ".join(out), 1.4, eo=True)


def lattice():
    """Square with a diagonal crosshatch around one central opening; the font's sits off centre."""
    s = Shape().fill(rr(15.2, 15.2, 97.6, 97.6, .7) + " M 22.2 22.2 V 105.8 H 105.8 V 22.2 Z", eo=True)
    for k in (-79.5, -47.7, -15.9, 15.9, 47.7, 79.5):
        a, b = max(18.7, 18.7 + k), min(109.3, 109.3 + k)  # both ends lie inside the frame
        for flip in (IDENT, (1, 0, 0, -1, 0, 128)):
            mid = (a + b) / 2, (a + b) / 2 - k
            s = s + Shape().fill(rr(mid[0] - (b - a) * .7071, mid[1] - 3.55, (b - a) * 1.4142, 7.1, 0)).tf(mm(flip, R(45, *mid)))
    return s


RULED.update({
    0x2311: lozenge_square(), 0x25A9: lattice(), 0x23AF: bars((16, 56, 96, 8)), 0x23AE: bars((56, 16, 8, 96)), 0x23E4: bars((16, 56, 96, 12)), 0x23D0: bars((56, 16, 8, 96)),
    0x2BD0: crosshair(Shape().fill(rr(31.2, 31.2, 65.6, 65.6, 1) + " M 38.2 38.2 V 89.8 H 89.8 V 38.2 Z", eo=True)),
    0x23E6: bars((15.2, 59.2, 97.6, 9.6)) + Shape().stroke("M 25 64 C 38 41 54 41 64 64 C 74 87 90 87 103 64", 9.6),
    0x2BFB: Shape().ring(32.8, 64, 16, 7.4).ring(95.2, 64, 16, 7.4).disc(58.9, 64, 3.6).disc(69.1, 64, 3.6),
})


def mensural(flags=0, hollow=False):
    """Diamond-headed note on the stem and flags of the modern notes, 4px left of centre so the stem fills a pixel at 16px."""
    x = 60
    diamond = lambda h, r: rpoly([(x, 98 - h), (x + h, 98), (x, 98 + h), (x - h, 98)], r)
    s = Shape().fill(diamond(22, 2) + (" " + diamond(10.5, 1) if hollow else ""), eo=True).line(x, 12, x, 81, 10)
    return s + note_flags(x, flags) if flags else s


RULED.update({0x1D1BB: mensural(0, True), 0x1D1BC: mensural(), 0x1D1BD: mensural(1, True), 0x1D1BE: mensural(1),
              0x1D1BF: mensural(2, True), 0x1D1C0: mensural(2)})
# extra outline weight for traced signs whose thin strokes drop below a pixel at 16px, limited by the smallest counter
HEAVIER = {0x1D1B0: 4.5}
HEAVIER.update({c: 3 for c in (0x1D115, 0x1D12C, 0x1D12D, 0x1D1D2, 0x1D1DF, 0x1D1E8, 0x1D114, 0x1D1A6, 0x1D1A7)})
HEAVIER.update({c: 2 for c in (0x1D12B, 0x1D12E, 0x1D12F, 0x1D133, 0x1D13F, 0x1D140, 0x1D141, 0x1D142, 0x1D1E9, 0x1D1EA, 0x1D11C, 0x1D11D, 0x1D1D3, 0x1D1D5)})
HEAVIER.update({c: 1.2 for c in (0x1D130, 0x1D131, 0x1D1D7, 0x1D1DB, 0x1D138, 0x1D139, 0x1D135, 0x1D1AE)})


HEAVIER.update({0x1D1A8: 3, 0x1D1D1: 2, 0x1D1D9: 2, 0x1D1DA: 3, 0x1D1DC: 2, 0x1D1E2: 3, 0x1D1E6: 1.5})
_PETAL = "M 60 52 V 43 C 60 37 51.5 34 51.5 25.3 C 51.5 18.4 57 12.8 64 12.8 C 71 12.8 76.5 18.4 76.5 25.3 C 76.5 34 68 37 68 43 V 52 Z"
RULED[0x1D1AF] = Shape().ring(64, 64, 13, 9)
for _i in range(8):
    RULED[0x1D1AF] += Shape().fill(_PETAL).tf(R(45 * _i, 64, 64))
# signs whose traced corners and stroke ends came out uneven
RULED[0x1D19C] = Shape().fill(rpoly([(14, 77), (66.8, 24.3), (114, 72.6), (84, 103.2), (44, 64.4), (14, 94.4)], [0.6, 2.5, 2.5, 2.5, 2.5, 0.6]))
RULED[0x1D19D] = Shape().fill(rpoly([(14, 75.3), (57.3, 32), (89.5, 63.7), (114, 39.8), (114, 53.1), (71.2, 95.9), (38.4, 64.2), (14, 88.6)], [0.6, 2.5, 2.5, 0.6, 0.6, 2.5, 2.5, 0.6]))
RULED[0x1D1B3] = Shape().stroke("M 18.5 81 C 42 36 86 36 109.5 81 C 80 71.5 48 71.5 18.5 81 Z", 8)
RULED[0x1D1CF] = Shape()
for _i, _a in ((-14, 45), (14, 45), (-14, -45), (14, -45)):
    RULED[0x1D1CF] += Shape().fill(rr(59.5, 19, 9, 90, 1)).tf(mm(TR(_i, 0), R(_a, 64, 64)))
# on the canvas: offsets per contour that keep the gaps open in "Ped." and the chant neumes, and the thin line that joins the two notes of a podatus
NUDGE = {0x1D1AE: ((2.2, 0), *((-1.8, 0),) * 3), 0x1D1D1: ((-2, 0), (2, 0)), 0x1D1D7: ((-2, 0), (2.5, 2), (0.5, 0)), 0x1D1DB: ((0, 0), (-2.5, 0), (-2.5, 0), (-2, -1))}
JOIN = {0x1D1D4: (80, 54, 87.6, 74), 0x1D1D6: (95, 44, 101.6, 60), 0x1D1DB: (41, 58, 46.1, 74), 0x1D1DD: (43, 54, 49, 72)}


def neume(cp, size, grow):
    d = symlib.GLYPHS[chr(cp)][1]
    x0, y0, x1, y1 = symlib.path_bbox(d)
    k = size / max(x1 - x0, y1 - y0)
    marks = re.findall(r"M[^M]*", d)
    d = " ".join(bake(m, lambda x: 64 + (x - (x0 + x1) / 2) * k + dx, lambda y: 64 + (y - (y0 + y1) / 2) * k + dy)
                 for m, (dx, dy) in zip(marks, NUDGE.get(cp, ((0, 0),) * len(marks))))
    if cp in JOIN:
        a, b, c, e = JOIN[cp]
        d += f" M {a} {b} H {c} V {e} H {a} Z"
    return Shape()._add("fill", f'd="{d}"', symlib.path_bbox(d), grow)


def eight(cy, cx):
    return text_shape("8", cx, cy, 21, "cap", 0.4)


# extra weight that brings hollow and squiggle arrows to one stem of about 7px
ARROW_WEIGHT = {0x2B33: 1.4}
ARROW_WEIGHT.update({c: 2.8 for c in range(0x2BB0, 0x2BB8)})
ARROW_WEIGHT.update({c: 2.7 for c in (0x2B04, 0x21EE, 0x21EF, 0x21F3)})
ARROW_WEIGHT.update({c: 2.2 for c in (0x21EA, 0x21EB, 0x21EC, 0x21ED, 0x21F0)})
ARROW_WEIGHT.update({c: 1.8 for c in (0x21E6, 0x21E7, 0x21E8, 0x21E9, 0x2BB8)})
ARROW_WEIGHT.update({c: 4.4 for c in (0x2B4E, 0x2B4F)})
ARROW_WEIGHT.update({c: 1.7 for c in (0x2B00, 0x2B01, 0x2B02, 0x2B03)})
# extension bars stand under the stem of their own bracket
EXTENDS = {0x239C: 0x239B, 0x239F: 0x239E, 0x23A2: 0x23A1, 0x23A5: 0x23A4}
# a stem that straddles two pixels at 16px is half as dark as its neighbours: these move by up to 4px so that it fills one
ON_GRID = {c: (4, 0) for c in (0x239B, 0x239C, 0x239D, 0x23A1, 0x23A2, 0x23A3, 0x2772)}
ON_GRID.update({c: (-4, 0) for c in (0x239E, 0x239F, 0x23A0, 0x23A4, 0x23A5, 0x23A6, 0x2773, 0x23AA)})
ON_GRID.update({c: (0, -4) for c in (0x279B, 0x279D, 0x1F750)})
# size words count (spec 19.1): box size of the very small, small and short shapes
SMALL = {0x2B4E: 72, 0x2B4F: 72, 0x2B1D: 38, 0x2B1E: 38, 0x2B29: 60, 0x2B2A: 62, 0x2B2B: 62, 0x2B51: 68, 0x2B52: 68}

# Noto's open heads have a counter of about 8px; these are redrawn in font units with a 20px one
_HEAD_L = "M361 -39 L51 -279 L361 -519 V-315 H961 V-243 H361 Z M291 -182 V-376 L165 -279 Z"
_HEAD_R = "M651 -39 L961 -279 L651 -519 V-315 H51 V-243 H651 Z M721 -182 V-376 L847 -279 Z"
_HEAD_LR = ("M361 -39 L51 -279 L361 -519 V-315 H849 V-519 L1159 -279 L849 -39 V-243 H361 Z "
            "M291 -182 V-376 L165 -279 Z M919 -182 L1045 -279 L919 -376 Z")
REDRAWN = {0x21FD: _HEAD_L, 0x21FE: _HEAD_R, 0x21FF: _HEAD_LR}
# legs lengthened until the sign spans the 910 units of 21b0-21b3, so weight and head come out the same (21b5: wave 8)
REDRAWN[0x21B4] = ("M514 99Q456 -16 333 -121V-179Q386 -154 426.5 -130Q467 -106 493 -83V-566H-187V-637H564V-83Q616 -129 723 -179V-121"
                   "Q600 -16 543 99Z")


def contours(cp):
    return re.findall(r"M[^M]*", symlib.GLYPHS[chr(cp)][1])


# partners that differ in the font: one is the other turned or mirrored
REDRAWN[0x23B2] = bake(symlib.GLYPHS["\u23b3"][1], lambda x: x, lambda y: -y)
REDRAWN[0x2354] = bake(symlib.GLYPHS["\u234d"][1], lambda x: x, lambda y: -y)
REDRAWN[0x2321] = bake(symlib.GLYPHS["\u2320"][1], lambda x: -x, lambda y: -y)
# the black ellipses are lopsided: they take the outer contour of the white ones
REDRAWN.update({0x2B2C: contours(0x2B2D)[0], 0x2B2E: contours(0x2B2F)[0]})
for _cp in (0x2B42, 0x2B48, 0x2B4A):  # the tildes touch at this weight
    _arrow, _upper, _lower = contours(_cp)
    REDRAWN[_cp] = f"{_arrow} {_upper} {bake(_lower, lambda x: x, lambda y: y + 34)}"


def breve_d(cx, dy=0, k=1.0):
    """The font's breve with its better half on both sides, `k` wide."""
    half = [[(47, -176), (84, -199)], [(121, -222), (144.5, -260)], [(168, -298), (172, -346)], [(95, -346)], [(90, -306), (64, -281)], [(38, -256), (0, -256)]]
    starts = [(0, -176)] + [seg[-1] for seg in half]
    out = [f"M {cx} {-176 + dy}"]
    segs = [(1, seg) for seg in half] + [(-1, [*reversed(seg[:-1]), starts[i]]) for i, seg in reversed(list(enumerate(half)))]
    for side, seg in segs:
        out.append("LQ"[len(seg) - 1] + " " + " ".join(f"{cx + side * x * k:.4g} {y + dy:g}" for x, y in seg))
    return " ".join(out) + " Z"


# The chart joins bars and diamond to the frame; the font leaves a sliver under 1px. The arrows of 2b94 stand 3px apart.
_QUAD = "M79 102V-816H649V102ZM150 31H578V-745H150Z"
REDRAWN[0x2338] = f"{_QUAD} M140 -422V-493H588V-422Z M140 -221V-292H588V-221Z"
REDRAWN[0x2339] = symlib.GLYPHS["\u2339"][1].replace("M167 -322V-393H561V-322Z", "M140 -322V-393H588V-322Z")
REDRAWN[0x233A] = f"{_QUAD} M364 -135 L142 -357 L364 -579 L586 -357Z M364 -244 L477 -357 L364 -470 L251 -357Z"
# separate bars in the chart: about 3px from the frame, like the arrows of 2b94
REDRAWN[0x236F] = symlib.GLYPHS["\u236f"][1].replace("M178 -222V", "M192 -222V").replace("H178V-492", "H192V-492").replace("H550V", "H536V")
REDRAWN[0x2B94] = ("M946 -492V-581H703V-494L505 -632L703 -771V-684H1049V-492Z M190 -277 51 -475H138V-684H455V-581H242V-475H328Z "
                   "M730 -35V-138H943V-244H857L996 -442L1134 -244H1047V-35Z M482 52V-35H136V-227H239V-138H482V-225L680 -86Z")


def recycling(shift=22):
    """Each arrow and its two openings moved away from the centre."""
    out = []
    for d in contours(0x2672):
        x0, y0, x1, y1 = symlib.path_bbox(d)
        dx, dy = (0, -1) if y1 < -400 else (0.866, 0.5) if x0 > 459 else (-0.866, 0.5)
        out.append(bake(d, lambda x: x + dx * shift, lambda y: y + dy * shift))
    return " ".join(out)


REDRAWN[0x2672] = recycling()


REDRAWN.update({0x23D1: breve_d(219), 0x23D2: f"M 48 -390 V -466 H 390 V -390 Z {breve_d(219)}",
                0x23D3: f"{breve_d(219, -208)} M 48 -266 V -342 H 390 V -266 Z",
                0x23D4: f"M 51 -390 V -466 H 757 V -390 Z {breve_d(218, k=.977)} {breve_d(590, k=.977)}",
                0x23D5: f"{breve_d(218, -207, .977)} {breve_d(590, -207, .977)} M 51 -266 V -342 H 757 V -266 Z",
                0x23D6: f"{breve_d(220, k=265 / 267)} {breve_d(485, k=265 / 267)}"})


def outline_shape(parts, size, grow):
    """text_shape for hand-edited outlines: (path, mirrored) contours box-fitted together."""
    boxes = [symlib.path_bbox(d) for d, _ in parts]
    x0, y0 = (min(b[i] for b in boxes) for i in (0, 1))
    x1, y1 = (max(b[i] for b in boxes) for i in (2, 3))
    sc = size / max(x1 - x0, y1 - y0)
    tf = mm(TR(64, 64), mm(S(sc), TR(-(x0 + x1) / 2, -(y0 + y1) / 2)))
    sh = Shape()
    for (d, mirrored), bb in zip(parts, boxes):
        sh._add("fill", f'd="{d}"', bb, grow / sc, mm(tf, (-1, 0, 0, 1, bb[0] + bb[2], 0)) if mirrored else tf)
    return sh


OTTAVA = {0x1D11F: (0x1D11E, 78, 80, 18, 64), 0x1D120: (0x1D11E, 51, 80, 110.75, 66),
          0x1D123: (0x1D122, 78, 80, 18, 60), 0x1D124: (0x1D122, 49, 80, 109, 66)}


def double_sharp_d(half=50, notch=16.8, straight=20, k=0.5523):
    """One side of the square with its notch, turned four times."""
    n, y, b = notch, -half + straight, 13.2
    side = [("L", [(-n, -half)]), ("L", [(-n, y)]), ("C", [(-n, y + k * b), (-k * n, y + b), (0, y + b)]),
            ("C", [(k * n, y + b), (n, y + k * b), (n, y)]), ("L", [(n, -half)]), ("L", [(half, -half)])]
    out = [f"M {64 - half} {64 - half}"]
    for c, s in ((1, 0), (0, 1), (-1, 0), (0, -1)):
        out += [cmd + " " + " ".join(f"{64 + c * x - s * y:.2f} {64 + s * x + c * y:.2f}" for x, y in pts) for cmd, pts in side]
    return " ".join(out) + " Z"


def ottava_word(ch, size, grow):
    """Moves the letters of 15ma and 15mb off the 5, whose bowl they touch, at the scale of the font's own setting."""
    parts = re.findall(r"M[^M]*", symlib.GLYPHS[ch][1])
    x0, _, x1, _ = symlib.path_bbox(" ".join(parts))
    digits, letters = ([d for d in parts if (symlib.path_bbox(d)[0] > 470) == late] for late in (False, True))
    return outline_shape([(" ".join(digits), False), (bake(" ".join(letters), lambda x: x + 20, lambda y: y), False)],
                         size * (x1 - x0 + 20) / (x1 - x0), grow)


SPIRIT_SPLIT = 940  # font units: S and P sit to the right of this in U+1F747


# flat signs and stars that borrow the gold ramp for colour only, so they take no metal hotspot
MATTE = {0x1F73E, 0x2609, *range(0x268A, 0x2690), 0x269F, 0x26D7, 0x2729, 0x272B, 0x272C, 0x272D, 0x272E, 0x2735, 0x2736, 0x2737, 0x2738, 0x2739, 0x2742, 0x2748,
         0x1F7C0, 0x1F7C1, 0x1F7C3, 0x1F7C4, 0x1F7C5, 0x1F7D9, *range(0x1F7C7, 0x1F7D5),
         0x269E, 0x26D6, 0x1F716, 0x1F717, 0x1F736, 0x1F74E, 0x1F75E, 0x1F75F, 0x1F766, 0x2B51, 0x2B52, 0x2BEA, 0x2BEB}

# ramp, size and grow that replace the name-based row in data/wave10_table.py
TUNE = {c: {"ramp": "green"} for c in (0x2672, 0x267A, 0x267D)}
TUNE[0x26E6] = {"ramp": "pink"}
TUNE[0x1F73A] = {"ramp": "orange"}
TUNE[0x26C6] = {"ramp": "blue"}
TUNE[0x2619] = {"ramp": "green"}
# mirrored and black/white partners share one ramp, and so do the yin and yang bars
TUNE.update({c: {"ramp": "gold"} for c in (*range(0x268A, 0x2690), 0x269F, 0x26D7, 0x1F717, 0x1F75F)})
TUNE[0x26BB] = {"ramp": "orange"}
TUNE[0x26D9] = {"ramp": "teal"}
# one ink height per size word; outlined members get enough grow to keep a 8-9px stroke, "own" shades the small shape itself
for _ink, _grow, _cps in ((40, 1.2, (0x1F78C, 0x1F797, 0x1F79D)), (48, 1.2, (0x1F798, 0x1F79E)),
                          (58, 1.2, (0x25B4, 0x25B8, 0x25BE, 0x25C2, 0x25E6)), (58, 2.3, (0x25B5, 0x25B9, 0x25BF, 0x25C3)),
                          (72, 1.2, (0x1F799, 0x1F79F)), (72, 2.2, (0x26AC,)), (84, 1.2, (0x1F784, 0x1F78D))):
    TUNE.update({c: {"size": _ink - _grow, "grow": _grow, "own": True} for c in _cps})
# hairline outlines thickened to about 9px at the same outer size (base grow 1.2; grow adds that much to each stroke)
for _add, _cps in ((4.0, (0x25AD, 0x25AF, 0x25B1)), (3.0, (0x25B3, 0x25B7, 0x25BD, 0x25C1, 0x25A1, 0x25A2)),
                   (2.8, (0x25CB, 0x25E0, 0x25E1)), (2.5, (0x25BB, 0x25C5)), (2.2, (0x25C7,))):
    TUNE.update({c: {"size": 96 - _add, "grow": 1.2 + _add} for c in _cps})
TUNE[0x25EF] = {"size": 103, "grow": 5.2}
# medium: between the 72 of medium small and the 97 of the full shapes
TUNE.update({c: {"size": 84 - g, "grow": g, "own": True} for c, g in ((0x2B25, 1.6), (0x2B26, 2.6), (0x2B27, 1.6), (0x2B28, 2.6))})

# low quotation marks sit on a baseline at y=112 so they differ from their raised partners
TUNE.update({c: {"size": 68, "bottom": 112, "own": True} for c in (0x1F678, 0x275F, 0x2760)})

# traced signs whose strokes fall under a pixel at 16px; grow adds to each stroke, size gives the extent back
for _c, _sz, _gr in ((0x2701, 98, 3.0), (0x2703, 98, 3.0), (0x1F671, 96, 5.0)):
    TUNE[_c] = {"size": _sz, "grow": _gr}


def quilt_d(x0, w, cw, past=0.0):
    """The chart's woven pinwheel, `cw` wide: per corner one band runs out to the edge and under at the centre, the other the
    reverse.  Filled outlines, because round stroke caps would close the open ends."""
    k, t, h = x0 + w / 2, 64 - w / 2, cw / 2
    r, clear = t - k, w / 2 + 2 - past
    out, inn = r + h, r - h
    deg = lambda x, rad: math.degrees(math.acos(x / rad))
    over_centre = (f"{symlib.arc(k, t, out, -deg(clear, out), 0)} L {t + h} 64 L {t - h} 64 L {t - h} {t} "
                   f"{symlib.arc(k, t, inn, 0, -deg(clear, inn), move=False)} Z")
    over_edge = (f"M {k - h} {x0 - past} L {k + h} {x0 - past} L {k + h} {k} {symlib.arc(t, k, inn, 180, deg(-clear, inn), move=False)} "
                 f"L{symlib.arc(t, k, out, deg(-clear, out), 180)[1:]} Z")
    return over_centre, over_edge


def quilt(g, ramp, x0, w, core, **kw):
    """Woven bands with open ends: hollowed out to `core`, or solid with a clear cross where the four meet, as in the chart."""
    band, cut = Shape(), Shape()
    for deg in (0, 90, 180, 270):
        for d, c in zip(quilt_d(x0, w, w), quilt_d(x0, w, core or w, 1.0)):
            band, cut = band + Shape().fill(d).tf(R(deg, 64, 64)), cut + Shape().fill(c).tf(R(deg, 64, 64))
    if not core:
        cut = Shape().fill(rr(62.5, 64 - w, 3, 2 * w, 0)).fill(rr(64 - w, 62.5, 2 * w, 3, 0))
    Z(g, band, ramp, bbox=(x0, x0, 128 - x0, 128 - x0), **kw)
    mid = g.i("hollow")
    g.defs.append(f'<mask id="{mid}" maskUnits="userSpaceOnUse" x="0" y="0" width="128" height="128">'
                  f'<rect width="128" height="128" fill="#FFFFFF" />{cut.render("#020005")}</mask>')
    g.layers[-1] = f'<g mask="url(#{mid})">{g.layers[-1]}</g>'


PENCILS = {0x270E: (-45, "lower"), 0x2710: (-135, "upper")}  # rotation from a tip-down pencil


def pencil(g, deg):
    g.xf = mm(R(deg, 64, 64), S(1.12, 1.12, 64, 64))
    P(g, rr(52, 6, 24, 16, 7), "pink", sh=True)
    P(g, rr(50, 20, 28, 12, 2), "steel", sh=True)
    I(g, "M 50 24 H 78 M 50 28 H 78", "#5C678F", w=1.4, op=0.7)
    P(g, rr(52, 30, 24, 64, 2), "green", sh=True, gloss=False)
    I(g, "M 60 31 V 93 M 68 31 V 93", "#0D696B", w=1.6, op=0.55)
    P(g, poly_d([(52, 94), (76, 94), (64, 122)]), "sand", sh=True)
    P(g, poly_d([(59, 110.3), (69, 110.3), (64, 122)]), "plum", sh=False, flat=True)
    g.xf = None


def draw(g, cp, style, ramp, size, grow):
    if wave10_enclosed.draw(g, cp, style, ramp):
        return
    ch, own = chr(cp), TUNE.get(cp, {}).get("own")
    if cp in OTTAVA:  # the font's 8 is too small and touches the clef
        clef, cy, h, y8, x8 = OTTAVA[cp]
        Z(g, text_shape(chr(clef), 64, cy, h, "box", 2.6 if clef == 0x1D11E else 1.0) + eight(y8, x8), ramp, bbox=(24, 8, 104, 120), gloss=False)
        return
    if cp in PENCILS:
        pencil(g, PENCILS[cp][0])
        return
    if cp == 0x1F73A:
        sh = Shape().ring(29, 64, 15, 12).ring(99, 64, 15, 12).fill(rr(40, 58, 48, 12, 1.5))
        Z(g, sh, "orange", bbox=(7, 34, 121, 94), gloss=False)
        return
    if cp == 0x26C6:  # the font has about 40 hairline dashes
        sh = Shape()
        for y, xs in ((17, (45, 77, 109)), (53, (31, 63, 95)), (89, (45, 77, 109))):
            for x in xs:
                sh = sh.line(x, y, x - 13, y + 22, 10)
        Z(g, sh, ramp, bbox=(14, 14, 114, 114), gloss=False, shine=False)
        return
    if cp in (0x1F668, 0x1F66A):
        quilt(g, ramp, 8, 15, 4 if cp == 0x1F668 else 0, gloss=False)
        return
    if cp in (0x1F669, 0x1F66B):
        P(g, rr(8, 8, 112, 112, 3), ramp, sh=False, bbox=(8, 8, 120, 120))
        quilt(g, "pearl", 10, 16, 5 if cp == 0x1F669 else 0, gloss=False, flat=True)
        return
    if cp in RULED:
        Z(g, RULED[cp], ramp, bbox=(14, 14, 114, 114), gloss=False)
        return
    if cp in (0x2BEA, 0x2BEB):
        sh = half_star(open_half=True)
        Z(g, sh if cp == 0x2BEA else sh.tf(MIRROR), ramp, bbox=(14, 14, 114, 114), shine=False)
        return
    if cp == 0x1D111:
        Z(g, fermata().tf((1, 0, 0, -1, 0, 128)), ramp, bbox=(14, 14, 114, 114), gloss=False)
        return
    if cp == 0x1D12A:  # the font's four notches all differ
        Z(g, Shape().fill(double_sharp_d(), 1.2), ramp, bbox=(14, 14, 114, 114), gloss=False)
        return
    if cp in (0x1D138, 0x1D139):
        Z(g, ottava_word(ch, size, grow + HEAVIER[cp]), ramp, bbox=(14, 14, 114, 114), gloss=False)
        return
    if cp in NUDGE or cp in JOIN:
        Z(g, neume(cp, size, grow + HEAVIER.get(cp, 0)), ramp, bbox=(14, 14, 114, 114), gloss=False)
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
    if cp in REDRAWN:
        Z(g, outline_shape([(REDRAWN[cp], False)], size, grow), ramp, bbox=(14, 14, 114, 114))
        return
    if cp == 0x2B49:  # Noto repeats 2B41's reverse tilde here
        tilde, arrow = re.findall(r"M[^M]*", symlib.GLYPHS[ch][1])
        Z(g, outline_shape([(tilde, True), (arrow, False)], size, grow), ramp, bbox=(14, 14, 114, 114))
        return
    if cp == 0x2619:  # "reversed rotated": the drawing of 2767, mirrored
        Z(g, text_shape("\u2767", 64, 64, 104, "box", 1.6).tf((-1, 0, 0, 1, 128, 0)), ramp, bbox=(10, 10, 118, 118))
        return
    if style == "bare":
        size = SMALL.get(cp, size)
        half = size / 2 + 4 if cp in SMALL else 50
        sh = STAR_SHAPES.get(cp) or text_shape(ch, 64, 64, size, "box", grow + ARROW_WEIGHT.get(cp, 0))
        if cp in EXTENDS:
            box = symlib.path_bbox(symlib.GLYPHS[chr(EXTENDS[cp])][1])
            own_box = symlib.path_bbox(symlib.GLYPHS[ch][1])
            sh = sh.tf(TR(size / (box[3] - box[1]) * (own_box[0] + own_box[2] - box[0] - box[2]) / 2, 0))
        if cp in ON_GRID:
            sh = sh.tf(TR(*ON_GRID[cp]))
        if "bottom" in TUNE.get(cp, {}):
            sh = sh.tf((1, 0, 0, 1, 0, TUNE[cp]["bottom"] - sh.bbox()[3]))
        Z(g, sh, ramp, bbox=None if own else (64 - half, 64 - half, 64 + half, 64 + half), shine=False if cp in MATTE else None)
    elif style == "squared":
        P(g, rr(8, 8, 112, 112, 26), ramp, sh=True, bbox=(8, 8, 120, 120), gloss=True, crown=0.55)
        t = T.SQUARED[cp][0]
        P(g, text_shape(t, 64, 64, 40 if len(t) == 2 else 31, "cap", 1.8) if len(t) != 3 else text_shape(t, 64, 64, 76, "box", 1.6), "pearl", sh=False, bbox=(30, 30, 98, 98), gloss=False, flat=True)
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


LOOK = {"bare": "a satin {r} glyph", "squared": "a pearl abbreviation on a {r} rounded square", "term": "{r} terminal graphics on a plum terminal tablet",
        "sqglyph": "a pearl character group on a {r} rounded square", "ball": "a {r} disc with bold pearl text",
        "ball2": "a {r} disc with a pearl inner ring and bold pearl text", "sq": "a {r} rounded square with bold pearl text",
        "dingnum": "a {r} ring around a {r} sans-serif number", "dingneg": "a {r} disc with a pearl sans-serif number",
        "sqnum": "a pearl disc with a {r} number on a {r} rounded square", "italic": "a {r} disc with a slanted pearl letter",
        "xsq": "a {r} rounded square with a pearl P and four diagonal strokes from its corners",
        "cells": "a lime block mosaic on a plum terminal tablet", "outlined": "a thick satin {r} outline of the character"}

for _cp, _k, (_st, _r, _sz, _gr, _sub, _grp) in T.all_rows():
    if _k and chr(_cp) not in symlib.GLYPHS or _cp in (0x26C9, 0x26CA):   # turned shogi pieces live in wave 2
        continue
    _t = TUNE.get(_cp, {})
    if _cp in T.SERIES_SCALE:
        _bb = symlib.path_bbox(symlib.GLYPHS[chr(_cp)][1])
        _sz = T.SERIES_SCALE[_cp] * max(_bb[2] - _bb[0], _bb[3] - _bb[1])
    _r, _sz, _gr = _t.get("ramp", _r), _t.get("size", _sz), _t.get("grow", _gr)
    _look = (f"a green hexagonal pencil with a pink eraser, a steel ferrule and a sharpened wood tip, pointing {PENCILS[_cp][1]} right"
             if _cp in PENCILS else LOOK[_st].format(r=_r))
    sym(f"{_cp:x}", f"{T.name(_cp)}: {_look}")(
        lambda g, cp=_cp, st=_st, r=_r, sz=_sz, gr=_gr: draw(g, cp, st, r, sz, gr))
