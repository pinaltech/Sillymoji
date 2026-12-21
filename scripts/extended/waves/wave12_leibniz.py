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
INK = "blue"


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


def bars(g, cp, extra=(), letter=None):
    sh, to = fit(T.STROKES[cp], extra)
    Z(g, sh, INK, bbox=BOX)
    if letter:
        ch, x, y, size = letter
        X, Y = to(x, y)
        Z(g, text_shape(ch, X, Y, size, "box", 2.2), INK, bbox=BOX)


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
        lambda g, ex=_ex: Z(g, fit(T.STROKES[0x1DB0C], ex)[0], INK, bbox=BOX))


# ------------------------------------------------------------------------------ arched ambiguous signs
def arch_sign(g, double):
    sh = strk("M 32 104 L 32 56 " + arc(64, 56, 32, 180, 360, move=False) + " L 96 104", W) + ln(64, 24, 64, 112, W) + ln(20, 70, 108, 70, W)
    if double:
        sh = sh + ln(14, 88, 50, 88, W)
    Z(g, sh, INK, bbox=BOX)


sym("1dc06", f"{T.name(0x1DC06)}: a satin blue arch over a centre stem, crossed by one long bar")(lambda g: arch_sign(g, False))
sym("1dc07", f"{T.name(0x1DC07)}: a satin blue arch over a centre stem with a long bar and a second bar to the left")(lambda g: arch_sign(g, True))


# ------------------------------------------------------------------------------ curved Leibnizian operators (Unicode 18.0)
def lemn(y=64, r=15, dx=16):
    return Shape().ring(64 - dx, y, r, W) + Shape().ring(64 + dx, y, r, W)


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


CURVED = {
    0x1DB10: ("an infinity loop whose left loop is open", lambda: strk(arc(48, 64, 15, -150, 150), W) + Shape().ring(80, 64, 15, W)),
    0x1DB11: ("an infinity loop with a tail hooking down from its centre", lambda: lemn() + strk("M 64 66 C 68 88 58 100 46 94", W)),
    0x1DB12: ("an infinity loop with a hooked tail, crossed by a vertical bar", lambda: lemn() + strk("M 64 66 C 68 88 58 100 46 94", W) + ln(80, 26, 80, 104, W)),
    0x1DB13: ("a figure eight whose upper loop opens into two arms", lambda: eight_open(True)),
    0x1DB14: ("a figure eight whose lower loop opens into two arms", lambda: eight_open(False)),
    0x1DB15: ("an open-topped figure eight crossed by a horizontal bar", lambda: eight_open(True) + ln(22, 70, 106, 70, W)),
    0x1DB16: ("an open-topped figure eight crossed by a horizontal and a vertical bar", lambda: eight_open(True) + ln(22, 70, 106, 70, W) + ln(64, 24, 64, 108, W)),
    0x1DB17: ("a lazy-s wave over a base line between two vertical bars",
              lambda: ln(24, 38, 24, 90, W) + ln(104, 38, 104, 90, W) + wave(36, 92, 58, 18, 1) + ln(36, 82, 92, 82, W)),
    0x1DB18: ("an inverted lazy s stacked over a lazy s", lambda: wave(26, 102, 46, -22, 1) + wave(26, 102, 82, 22, 1)),
    0x1DB19: ("a curly M of two looping arches", lambda: strk("M 24 94 C 18 70 32 40 48 50 C 58 58 54 82 64 82 C 74 82 70 58 80 50 C 96 40 110 70 104 94", W)),
    0x1DB1A: ("a double wave", lambda: wave(16, 112, 64, 24, 2)),
    0x1DB1B: ("a lazy s crossed by a vertical bar", lambda: strk("M 24 56 C 22 34 50 36 64 64 C 78 92 106 94 104 72", W) + ln(64, 24, 64, 104, W)),
    0x1DB1C: ("a long s crossed by a short bar", lambda: strk("M 84 28 C 76 14 58 20 60 42 L 66 88 C 68 108 54 114 44 102", W) + ln(48, 62, 80, 62, W)),
}

# ------------------------------------------------------------------------------ Unicode 19.0 letterlike and miscellaneous symbols
CURVED.update({
    0x1DB1D: ("an alpha whose tails cross into an x", lambda: strk("M 92 30 C 72 32 62 94 40 94 C 20 94 22 46 44 44 C 62 42 72 78 98 98", W)),
    0x1DB1E: ("a small o stacked on an open cup", lambda: Shape().ring(64, 42, 13, W) + strk("M 44 64 C 44 102 84 102 84 64", W)),
    0x1DB1F: ("two small sigmas side by side", lambda: Shape().ring(40, 72, 15, W) + ln(40, 57, 60, 55, W) + Shape().ring(86, 72, 15, W) + ln(86, 57, 108, 55, W)),
    0x1DB20: ("a D with a barred stem and a top bar", lambda: ln(46, 28, 46, 100, W) + strk("M 46 28 C 108 28 108 100 46 100", W) + ln(28, 64, 62, 64, W) + ln(28, 28, 60, 28, W)),
    0x1DB21: ("two overlapping crossed Xs", lambda: ln(24, 28, 74, 100, W) + ln(74, 28, 24, 100, W) + ln(54, 28, 104, 100, W) + ln(104, 28, 54, 100, W)),
    0x1DB22: ("an x whose upper right arm ends in a small wave", lambda: ln(26, 34, 82, 98, W) + ln(82, 34, 26, 98, W) + strk("M 82 34 C 88 22 96 44 104 30", W)),
    0x1DB24: ("a wide bar with one short stroke hanging from its middle", lambda: ln(16, 54, 112, 54, W) + ln(64, 54, 64, 86, W)),
    0x1DB25: ("a wide bar with two short strokes hanging from it", lambda: ln(16, 54, 112, 54, W) + ln(50, 54, 50, 86, W) + ln(78, 54, 78, 86, W)),
    0x1DB26: ("an infinity loop with a dot above and below", lambda: lemn() + Shape().disc(64, 34, 6) + Shape().disc(64, 94, 6)),
    0x1DB27: ("a rounded spiral winding inwards", lambda: strk(spiral(64, 64, 44, 3.0), W)),
    0x1DB2A: ("a triple wave", lambda: wave(14, 114, 64, 18, 3)),
    0x1DB2B: ("a triple wave under a straight bar", lambda: wave(14, 114, 74, 16, 3) + ln(14, 40, 114, 40, W)),
})


def spiral(cx, cy, r0, turns):
    pts, n = [], int(turns * 24)
    for i in range(n + 1):
        t = i / n
        a = math.radians(-90 + t * turns * 360)
        r = r0 * (1 - 0.82 * t)
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    d = f"M {pts[0][0]:.2f} {pts[0][1]:.2f}"
    for i in range(1, len(pts) - 1, 2):
        d += f" Q {pts[i][0]:.2f} {pts[i][1]:.2f} {pts[i + 1][0]:.2f} {pts[i + 1][1]:.2f}"
    return d


for _cp, (_what, _fn) in CURVED.items():
    sym(f"{_cp:x}", f"{T.name(_cp)}: {_what} in satin blue strokes")(lambda g, fn=_fn: Z(g, fn(), INK, bbox=BOX))


def lunate_one(g):
    Z(g, Shape().ring(64, 64, 46, W) + strk(arc(64, 64, 34, 110, 250), W - 2), INK, bbox=BOX)
    Z(g, text_shape("1", 68, 64, 40, "cap", 2.4), INK, bbox=BOX)


def encircled_v(g, box):
    sh = strk("M 44 44 C 52 70 58 86 64 88 C 74 86 84 62 76 48 C 72 42 64 48 68 58", W)
    sh = sh + (strk(rr(16, 16, 96, 96, 6), W) + Shape().ring(64, 64, 38, W) if box else Shape().ring(64, 64, 46, W))
    Z(g, sh, INK, bbox=BOX)


sym("1db23", f"{T.name(0x1DB23)}: a satin blue ring with a crescent inner edge on the left around the digit 1")(lunate_one)
sym("1db28", f"{T.name(0x1DB28)}: a curly satin blue v inside a ring")(lambda g: encircled_v(g, False))
sym("1db29", f"{T.name(0x1DB29)}: a curly satin blue v inside a ring inside a square")(lambda g: encircled_v(g, True))


# ------------------------------------------------------------------------------ ruble, calx-2, retort-2
@sym("20c5", "belarusian ruble sign: a glossy green coin with a pearl Cyrillic Be whose centre carries a second bar parallel to the top")
def _(g):
    ball(g, 64, 64, 56, "green", sh=False, crown=0.6)
    Z(g, Shape().ring(64, 64, 47, 3.2), "pearl", bbox=(14, 14, 114, 114), op=0.5)
    be = ln(48, 34, 48, 94, 9) + ln(48, 34, 84, 34, 9) + strk("M 48 62 L 70 62 C 92 62 92 94 70 94 L 48 94", 9) + ln(36, 50, 76, 50, 7)
    P(g, be, "pearl", sh=False, bbox=(30, 26, 98, 102), gloss=False, flat=True)


sym("1ced1", "alchemical symbol for calx-2: a satin brick cup with a short stem standing in it")(
    lambda g: Z(g, strk(arc(64, 50, 38, 0, 180), 10) + ln(64, 88, 64, 58, 9), "brick", bbox=(20, 40, 108, 100)))
sym("1ced5", "alchemical symbol for retort-2: a satin teal round flask with a long neck rising to the right and a downturned tip")(
    lambda g: Z(g, Shape().ring(48, 76, 24, 10) + strk("M 60 55 C 72 44 88 36 104 34 L 106 48", 9), "teal", bbox=(16, 24, 116, 108)))
