"""Sillymoji Extended set, wave 12 (Spec 27.2): Leibnizian operators U+1DB00-1DB1C (Unicode 18.0) and the Unicode 19.0 candidates
accepted at UTC #189: Belarusian ruble sign, calx-2, retort-2, the Leibniz letterlike and miscellaneous symbols U+1DB1D-1DB2B and the
Leibnizian Ambiguous Signs U+1DC00-1DC35 (data/wave12_table.py lists sources).

No font covers these yet.  Rectilinear signs are redrawn from stem/bar centrelines measured on the proposal charts; curved signs are
drawn by hand from the charts.  All Leibniz marks use the satin blue strokes of the wave-9 Leibnizian signs."""
import math
from waves.wave1_games import *  # noqa: F401,F403
from waves.wave1_games import text_shape
from waves.wave2_board_astro import Z, ln, strk
from food.kit import ball
from objlib import *  # noqa: F401,F403
from reg import sym
from data import wave12_table as T

W = 8.5  # Leibniz stroke weight on the 128 grid
BOX = (12, 12, 116, 116)
INK = "blue"  # drawn without the gloss ellipse: on strokes this thin it fades the upper-left ends into white


def fit(segs, extra=(), size=84):
    """Map chart-unit segments (+ extra chart-unit paths) onto the canvas; returns (Shape, to_canvas)."""
    xs = [v for s in segs for v in (s[0], s[2])]
    ys = [v for s in segs for v in (s[1], s[3])]
    x0, x1, y0, y1 = min(xs), max(xs), min(ys), max(ys)
    k = size / max(x1 - x0, y1 - y0, 1e-6)
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2

    def P_(x, y):
        return 64 + (x - cx) * k, 64 + (y - cy) * k
    sh = Shape()
    for a, b, c, d in segs:
        (X0, Y0), (X1, Y1) = P_(a, b), P_(c, d)
        sh = sh + ln(X0, Y0, X1, Y1, W)
    for pts in extra:
        q = [P_(x, y) for x, y in pts]
        d = f"M {q[0][0]:.2f} {q[0][1]:.2f} " + " ".join(f"C {q[i][0]:.2f} {q[i][1]:.2f} {q[i + 1][0]:.2f} {q[i + 1][1]:.2f} {q[i + 2][0]:.2f} {q[i + 2][1]:.2f}"
                                                         for i in range(1, len(q) - 2, 3))
        sh = sh + strk(d, W)
    return sh, P_


def snap(segs, tol=0.75):
    """The charts butt square bar ends against stems; with round caps those ends poke out as nubs, so move every end that
    stops at a crossing stroke onto that stroke's centreline.  Free ends within measuring noise are averaged."""
    hs = [list(s) for s in segs if s[1] == s[3]]
    vs = [list(s) for s in segs if s[0] == s[2]]
    h0, v0 = [tuple(h) for h in hs], [tuple(v) for v in vs]
    fixed = set()
    for i, h in enumerate(hs):
        for e in (0, 2):
            near = [v[0] for v in v0 if abs(v[0] - h[e]) < tol and v[1] - tol < h[1] < v[3] + tol]
            if near:
                h[e] = near[0]
                fixed.add((i, e))
    for v in vs:
        for e in (1, 3):
            near = [h[1] for h in h0 if abs(h[1] - v[e]) < tol and h[0] - tol < v[0] < h[2] + tol]
            if near:
                v[e] = near[0]
    for e in (0, 2):
        free = [i for i in range(len(hs)) if (i, e) not in fixed]
        mean = {i: sum(q) / len(q) for i in free for q in [[h0[j][e] for j in free if abs(h0[j][e] - h0[i][e]) < 0.25]]}
        for i, x in mean.items():
            hs[i][e] = x
    return hs + vs


def bars(g, cp, extra=(), letter=None):
    sh, to = fit(snap(T.STROKES[cp]), extra, size=92)
    Z(g, sh, INK, bbox=BOX, gloss=False)
    if letter:
        ch, x, y, size = letter
        X, Y = to(x, y)
        Z(g, text_shape(ch, X, Y, size, "box", 2.2), INK, bbox=BOX, gloss=False)


for _cp in T.STROKES:
    _letter = {0x1DB02: ("s", 7.5, 0.6, 26), 0x1DB05: ("p", 7.6, 0.6, 30), 0x1DB06: ("p", 7.4, 0.6, 30)}.get(_cp)
    sym(f"{_cp:x}", f"{T.name(_cp)}: satin blue round-capped strokes" + (f" around a small {_letter[0]}" if _letter else ""))(
        lambda g, cp=_cp, lt=_letter: bars(g, cp, letter=lt))

# hooked commensurability signs: the 1DB0C box with a curled end
_HOOK_TL = [(0.58, -9.23), (-1.6, -9.23), (-1.6, -12.6), (0.9, -12.6)]
_HOOK_BR = [(18.02, -2.45), (18.02, 1.2), (18.02, 4.6), (15.6, 4.8)]
for _cp, _ex, _what in ((0x1DB0D, [_HOOK_TL], "its top bar curling up at the left"), (0x1DB0E, [_HOOK_BR], "a tail curling down from its right stem"),
                        (0x1DB0F, [_HOOK_TL, _HOOK_BR], "a curl at the upper left and a tail at the lower right")):
    sym(f"{_cp:x}", f"{T.name(_cp)}: the satin blue offset-box commensurability strokes with {_what}")(
        lambda g, ex=_ex: Z(g, fit(snap(T.STROKES[0x1DB0C]), ex)[0], INK, bbox=BOX, gloss=False))


# ------------------------------------------------------------------------------ arched ambiguous signs
def arch_sign(g, split):
    sh = strk("M 38 108 L 38 46 " + arc(64, 46, 26, 180, 360, move=False) + " L 90 108", W)
    if split:
        for y in (46, 64, 82):
            sh = sh + ln(18, y, 55, y, W)
        for y in (46, 64):
            sh = sh + ln(73, y, 110, y, W)
    else:
        sh = sh + ln(17, 46, 111, 46, W) + ln(17, 65, 111, 65, W)
    Z(g, sh, INK, bbox=BOX, gloss=False)


sym("1dc06", f"{T.name(0x1DC06)}: a satin blue arch crossed by two long bars")(lambda g: arch_sign(g, False))
sym("1dc07", f"{T.name(0x1DC07)}: a satin blue arch with three short bars across its left leg and two across its right leg")(lambda g: arch_sign(g, True))


# ------------------------------------------------------------------------------ curved Leibnizian operators (Unicode 18.0)
def eight_open(top_open):
    loop_y, arm_y = (84, 70) if top_open else (44, 58)
    arms = strk(f"M 42 {40 if top_open else 88} C 44 {56 if top_open else 72} 60 {arm_y} 64 {arm_y}", W) + \
        strk(f"M 86 {40 if top_open else 88} C 84 {56 if top_open else 72} 68 {arm_y} 64 {arm_y}", W)
    return Shape().ring(64, loop_y, 14, W) + arms


def wave(x0, x1, y, amp, humps):
    seg = (x1 - x0) / humps
    d = f"M {x0} {y}"
    for i in range(humps):
        a = x0 + i * seg
        d += f" C {a + seg * 0.35} {y - amp} {a + seg * 0.65} {y + amp} {a + seg} {y}"
    return strk(d, W)


def traced(path, centre, k, balls=(), w=9):
    """A chart curve in chart pixels: start point, then cubic triples (commas only group), with ball terminals."""
    def at(x, y):
        return 64 + (x - centre[0]) * k, 64 + (y - centre[1]) * k
    n = [float(v) for v in path.replace(",", " ").split()]
    q = [at(*n[i:i + 2]) for i in range(0, len(n), 2)]
    d = f"M {q[0][0]:.2f} {q[0][1]:.2f}" + "".join(" C " + " ".join(f"{x:.2f} {y:.2f}" for x, y in q[i:i + 3]) for i in range(1, len(q), 3))
    sh = strk(d, w)
    for b in balls:
        sh = sh + Shape().disc(*at(*b), 6.5)
    return sh


CONGRUENCE = ("188 396, 170 415 150 424 122 424, 85 424 60 395 60 345, 60 285 95 245 148 245, 195 245 230 275 258 312, "
              "290 355 320 395 365 395, 400 395 425 365 425 318, 425 275 395 246 355 246, 310 246 278 280 255 318, "
              "235 350 230 385 230 420, 230 490 258 535 308 537, 316 537 322 533 326 528")


def congruence(bar):
    centre, k = ((238, 339), 0.265) if bar else ((238, 392), 0.286)
    # the barred form bows its tail further left, clear of the bar
    path = CONGRUENCE.replace("235 350 230 385 230 420, 230 490 258 535", "230 352 212 385 212 420, 212 490 255 542") if bar else CONGRUENCE
    sh = traced(path, centre, k, balls=[(326, 525)])
    if bar:
        x, y0, y1 = 64 + (260 - centre[0]) * k, 64 + (132 - centre[1]) * k, 64 + (505 - centre[1]) * k
        sh = sh + ln(x, y0, x, y1, W)
    return sh


def coincidence():
    k, c = 0.2745, (244, 318)
    wave_ = traced("133 370, 105 362 89 340 89 305, 89 262 115 233 150 233, 192 233 215 272 245 312, 275 352 295 380 330 380, "
                   "365 380 396 345 396 298, 396 265 382 242 360 236", c, k, balls=[(130, 370), (358, 240)])
    x0, x1, y0, y1, base = (64 + (v - c[i]) * k for v, i in ((47, 0), (440, 0), (190, 1), (445, 1), (431, 1)))
    return (wave_ + ln(x0, y0, x0, y1, W) + ln(x1, y0, x1, y1, W)
            + ln(64 + (89 - c[0]) * k, base, 64 + (398 - c[0]) * k, base, W))


def lazy_s_pair():
    c, k = (246, 931), 0.29
    upper = traced("120 892, 92 884 70 862 70 830, 70 785 95 757 135 757, 185 757 215 800 250 843, 280 880 305 906 345 906, "
                   "390 906 420 870 420 825, 420 790 402 768 376 760", c, k, balls=[(117, 891), (374, 764)])
    lower = traced("121 953, 90 972 72 997 72 1030, 72 1075 105 1106 150 1106, 195 1106 225 1070 260 1025, 290 985 310 955 345 955, "
                   "390 955 418 985 418 1030, 418 1065 400 1090 370 1111", c, k)
    return upper + lower


def similarity():
    c, k = (744, 935), 0.256
    arches = traced("557 1003, 542 1012 537 1028 537 1045, 537 1080 570 1110 612 1110, 655 1110 683 1075 683 1030, "
                    "683 990 655 950 630 905, 612 872 600 852 600 830, 600 795 630 770 668 770, 700 770 728 788 742 815, "
                    "756 788 782 770 815 770, 855 770 885 800 885 840, 885 880 862 912 840 950, 815 992 802 1010 802 1035, "
                    "802 1080 835 1110 875 1110, 915 1110 950 1080 950 1043, 950 1025 942 1012 928 1006", c, k, balls=[(556, 1001), (931, 1004)])
    drop = traced("742 815, 738 850 736 880 741 915", c, k, balls=[(741, 915)])
    return arches + drop


CURVED = {
    0x1DB10: ("an infinity loop whose left loop is open", lambda: strk(arc(48, 64, 15, -150, 150), W) + Shape().ring(80, 64, 15, W)),
    0x1DB11: ("a looped curve with open curled ends, crossing itself and dropping into a tail", lambda: congruence(False)),
    0x1DB12: ("a looped curve with open curled ends and a tail, crossed by a vertical bar", lambda: congruence(True)),
    0x1DB13: ("a figure eight whose upper loop opens into two arms", lambda: eight_open(True)),
    0x1DB14: ("a figure eight whose lower loop opens into two arms", lambda: eight_open(False)),
    0x1DB15: ("an open-topped figure eight crossed by a horizontal bar", lambda: eight_open(True) + ln(22, 70, 106, 70, W)),
    0x1DB16: ("an open-topped figure eight crossed by a horizontal and a vertical bar", lambda: eight_open(True) + ln(22, 70, 106, 70, W) + ln(64, 24, 64, 108, W)),
    0x1DB17: ("an inverted lazy s with curled ends over a base line between two vertical bars", coincidence),
    0x1DB18: ("an inverted lazy s with curled ends stacked over a lazy s", lazy_s_pair),
    0x1DB19: ("two looping arches meeting over a hanging drop, with curled feet", similarity),
    0x1DB1A: ("a double wave", lambda: wave(16, 112, 64, 24, 2)),
    0x1DB1B: ("a lazy s crossed by a vertical bar", lambda: strk("M 24 56 C 22 34 50 36 64 64 C 78 92 106 94 104 72", W) + ln(64, 24, 64, 104, W)),
    0x1DB1C: ("a long s crossed by a short bar", lambda: strk("M 84 28 C 76 14 58 20 60 42 L 66 88 C 68 108 54 114 44 102", W) + ln(48, 62, 80, 62, W)),
}

# ------------------------------------------------------------------------------ Unicode 19.0 letterlike and miscellaneous symbols
def ripple(y, amp=19, x0=12, x1=116, n=3):
    """n upright crests and troughs; starts rising from mid height and ends rising, like the chart glyph."""
    h = (x1 - x0) / (2 * n)
    d = f"M {x0} {y + 8} C {x0} {y - 8} {x0 + h * 0.15:.2f} {y - amp} {x0 + h / 2:.2f} {y - amp}"
    for i in range(2 * n - 1):
        a, b = x0 + h * (i + 0.5), x0 + h * (i + 1.5)
        ya, yb = (y - amp, y + amp) if i % 2 == 0 else (y + amp, y - amp)
        d += f" C {a + h * 0.55:.2f} {ya} {b - h * 0.55:.2f} {yb} {b:.2f} {yb}"
    d += f" C {x1 - h * 0.15:.2f} {y + amp} {x1} {y + 8} {x1} {y - 8}"
    return strk(d, 8)


def spiral(cx, cy, r0, r1, a0, turns, step=30):
    """Archimedean spiral as cubic Hermite spans (exact tangents, so no facets), winding inwards counter-clockwise from a0."""
    n = round(turns * 360 / step)
    da = -math.radians(turns * 360 / n)
    dr = (r1 - r0) / n

    def at(i):
        a, r = math.radians(a0) + i * da, r0 + i * dr
        return (cx + r * math.cos(a), cy + r * math.sin(a),
                (dr * math.cos(a) - r * da * math.sin(a)) / 3, (dr * math.sin(a) + r * da * math.cos(a)) / 3)
    x, y, tx, ty = at(0)
    d = f"M {x:.2f} {y:.2f}"
    for i in range(1, n + 1):
        X, Y, TX, TY = at(i)
        d += f" C {x + tx:.2f} {y + ty:.2f} {X - TX:.2f} {Y - TY:.2f} {X:.2f} {Y:.2f}"
        x, y, tx, ty = X, Y, TX, TY
    return d


CURVED.update({
    0x1DB1D: ("an alpha running on into a looped x with a descending hook",
              lambda: strk("M 67 24 C 58 48 44 77 29 77 C 8 77 10 22 33 22 C 54 22 66 78 92 78 C 118 78 122 22 102 22 C 80 22 76 106 46 106 C 37 106 31 102 31 96", 8)),
    0x1DB1E: ("a round o whose top opens into two curled upsilon arms",
              lambda: strk("M 42 24 C 34 16 26 22 27 32 C 29 46 50 47 64 54 C 82 62 94 70 94 84 C 94 100 80 110 63.5 110 C 46 110 33 100 33 84 C 33 68 48 60 64 54 "
                           "C 82 47 100 42 101 30 C 101.5 22 96 17 88 17", W)),
    0x1DB1F: ("two sigmas joined into one stroke, the first curling inwards and the second ending in a flag",
              lambda: strk("M 44 65 C 56 66 56 90 36 90 C 22 90 14 80 14 67 C 14 52 26 43 40 43 L 56 43 C 65 43 67 48 67 57 L 67 72 C 67 83 74 90 85 90 C 97 90 106 82 106 69 "
                           "C 106 58 99 50 86 45 L 102 45 C 109 45 113 42 114 35", 8)),
    0x1DB20: ("a D and an F sharing one stem, with a long top bar and a crossing middle bar",
              lambda: ln(14, 26, 114, 26, 8) + ln(114, 26, 114, 41, 8) + ln(46, 26, 46, 102, 8) + strk("M 46 26 L 60 26 C 108 26 108 102 60 102 L 34 102", 8)
              + ln(24, 64, 74, 64, 8) + ln(74, 55, 74, 73, 8)),
    0x1DB21: ("two interlaced Xs forming a lattice", lambda: ln(50, 15, 107, 99, 8) + ln(21, 29, 78, 113, 8) + ln(78, 15, 21, 99, 8) + ln(107, 29, 50, 113, 8)),
    0x1DB22: ("an x whose upper right arm runs into a small cup", lambda: ln(15, 34, 75, 94, W) + ln(15, 94, 75, 34, W) + strk(arc(94, 34, 19, 180, 0), W)),
    0x1DB24: ("a wide bar with one short stroke hanging from its middle", lambda: ln(14, 47, 114, 47, W) + ln(64, 47, 64, 81, W)),
    0x1DB25: ("a wide bar with two short strokes hanging from it", lambda: ln(14, 47, 114, 47, W) + ln(50.5, 47, 50.5, 81, W) + ln(77.5, 47, 77.5, 81, W)),
    0x1DB26: ("an infinity loop with a dot above and below",
              lambda: strk("M 64 64 C 74 50 82 44 92 44 C 104 44 113 53 113 64 C 113 75 104 84 92 84 C 82 84 74 78 64 64 C 54 50 46 44 36 44 C 24 44 15 53 15 64 "
                           "C 15 75 24 84 36 84 C 46 84 54 78 64 64 Z", W) + Shape().disc(64, 30, 7) + Shape().disc(64, 98, 7)),
    0x1DB27: ("a round spiral winding inwards from the lower left", lambda: strk(spiral(67, 60, 57, 10, 145, 2.0), W)),
    0x1DB2A: ("three upright waves", lambda: ripple(64)),
    0x1DB2B: ("three upright waves under a straight bar", lambda: ripple(77) + ln(14, 35, 114, 35, 8)),
})


for _cp, (_what, _fn) in CURVED.items():
    sym(f"{_cp:x}", f"{T.name(_cp)}: {_what} in satin blue strokes")(lambda g, fn=_fn: Z(g, fn(), INK, bbox=BOX, gloss=False))


def lunate_one(g):
    Z(g, Shape().ring(64, 64, 47, W) + strk(arc(82.4, 64, 47.4, 258.6, 101.4), 5.5), INK, bbox=BOX, gloss=False)
    Z(g, text_shape("1", 72, 64, 42, "cap", 2.4), INK, bbox=BOX, gloss=False)


def encircled_v(g, box):
    k = 0.72 if box else 1
    sh = strk("M 36 23 C 22 32 15 47 15 64 C 15 92 36 112 63 112 C 92 112 112 90 112 62 C 112 34 96 15 75 15 C 56 15 46 30 46 46 C 46 62 56 76 64 90 "
              "C 72 80 85 70 85 56 C 85 46 78 42 71 45", 7 / k if box else W).tf((k, 0, 0, k, 64 * (1 - k), 64 * (1 - k)))
    if box:
        sh = sh + strk(rr(14, 14, 100, 100, 6), 8)
    Z(g, sh, INK, bbox=BOX, gloss=False)


sym("1db23", f"{T.name(0x1DB23)}: a satin blue ring with a crescent along its left inner edge around the digit 1")(lunate_one)
sym("1db28", f"{T.name(0x1DB28)}: a satin blue v whose left arm sweeps round into an enclosing ring")(lambda g: encircled_v(g, False))
sym("1db29", f"{T.name(0x1DB29)}: a satin blue v whose left arm sweeps round into an enclosing ring, inside a square")(lambda g: encircled_v(g, True))


# ------------------------------------------------------------------------------ ruble, calx-2, retort-2
@sym("20c5", "belarusian ruble sign: a glossy green coin with a pearl Cyrillic Be whose bowl is crossed by a second bar reaching left past the stem")
def _(g):
    ball(g, 64, 64, 56, "green", sh=False, crown=0.6)
    Z(g, Shape().ring(64, 64, 48, 3.2), "pearl", bbox=(14, 14, 114, 114), op=0.5)
    # National Bank construction grid (L2/26-089): 9 units high, strokes 1 unit, second bar centred in the 5.25-unit bowl
    u = 7

    def q(x, y):
        return f"{64 + (x - 2.4) * u:.2f} {64 + (y - 4.5) * u:.2f}"
    be = strk(f"M {q(4.6, 0.5)} L {q(0.5, 0.5)} L {q(0.5, 8.5)} L {q(3.4, 8.5)} C {q(6.2, 8.5)} {q(6.2, 4.25)} {q(3.4, 4.25)} L {q(0.5, 4.25)}", u)
    be = be + strk(f"M {q(-0.8, 6.375)} L {q(2.8, 6.375)}", u)
    P(g, be, "pearl", sh=False, bbox=(30, 26, 98, 102), gloss=False, flat=True)


sym("1ced1", "alchemical symbol for calx-2: a satin brick half-round cup with a stem rising from its base to the rim")(
    lambda g: Z(g, strk(arc(64, 42, 44, 0, 180), 10) + ln(64, 86, 64, 42, 10), "brick", bbox=(20, 40, 108, 100)))
sym("1ced5", "alchemical symbol for retort-2: a satin teal round flask whose neck sweeps over to the right and is crossed by a short upright stroke")(
    lambda g: Z(g, strk("M 114 37 C 102 43 88 40 76 40 C 40 40 15 56 15 80 C 15 96 27 105 42 105 C 58 105 69 95 69 81 C 69 67 58 58 45 58 C 31 58 19 66 15.2 79", 9)
                + ln(94, 23, 94, 58, 9), "teal", bbox=(16, 24, 116, 108), gloss=False))
