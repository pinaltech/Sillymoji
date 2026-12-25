"""Animals & Nature kit: shared eyes, noses, ears, legs and fur ramps (front faces and left-facing bodies)."""
import math
from objlib import *
from objlib import _tok

RAMPS["eye"] = dict(zip(("deep", "falloff", "core", "highlight"), _tok.LENS), bounce=_tok.GLOW[0])
RAMPS["fur_tan"] = dict(highlight="#FFE3B0", core="#E8B26E", falloff="#C07A3E", deep="#7A3E26", bounce="#FF9E7A")
RAMPS["fur_gray"] = dict(highlight="#E6EAF8", core="#B8C2E0", falloff="#8B96BD", deep="#4A3B61", bounce="#9CA8FF")
RAMPS["fur_dark"] = dict(highlight="#8C7AA8", core="#5C4A7A", falloff="#3A2A55", deep="#1E1129", bounce="#7A4E94")
RAMPS["leaf"] = dict(highlight="#C8FA75", core="#3BD466", falloff="#12A67C", deep="#0D696B", bounce="#5CEAD4")
RAMPS["petal_white"] = dict(highlight="#FFFFFF", core="#FFF5FA", falloff="#F5D0E3", deep="#D98AB4", bounce="#FFB0D4")
# Light-mode-safe white/cream ramps with cool lavender-periwinkle depth so white animals/petals read cleanly on #FFFFFF
RAMPS["white_fur"] = dict(highlight="#FAF9FF", core="#E8ECF9", falloff="#BCC6E6", deep="#7E8DC2", bounce="#9CA8FF")
RAMPS["white_petal"] = dict(highlight="#FFFFFF", core="#F9ECF5", falloff="#DFB6D6", deep="#AD6FA3", bounce="#E89BD4")
HB = (8, 8, 120, 120)


def rim_all(g, op=0.55, k=(3.0, 3.4), color="#B3BCFF"):
    """Apply a clean internal dark-mode rim light across the current surface union without touching objlib.DARK_RIM."""
    if not g.sh:
        return
    u = Shape()
    for s_ in g.sh:
        u = u + s_
    xf, g.xf = g.xf, None
    dark_rim(g, u, op=op, k=k, color=color)
    g.xf = xf


def outside(d):
    """Clip that keeps everything outside the clockwise path d (the frame runs the other way)."""
    return "M -30 -30 L -30 160 L 160 160 L 160 -30 Z " + d


def smooth_d(pts, closed=False, move=True):
    n = len(pts)
    at = (lambda i: pts[i % n]) if closed else (lambda i: pts[max(0, min(n - 1, i))])
    d = [f"M {f(pts[0][0])} {f(pts[0][1])}"] if move else []
    for i in range(n if closed else n - 1):
        a, b, c, e = at(i - 1), at(i), at(i + 1), at(i + 2)
        d.append(f"C {f(b[0] + (c[0] - a[0]) / 6)} {f(b[1] + (c[1] - a[1]) / 6)} "
                 f"{f(c[0] - (e[0] - b[0]) / 6)} {f(c[1] - (e[1] - b[1]) / 6)} {f(c[0])} {f(c[1])}")
    return " ".join(d) + (" Z" if closed else "")


def ribbon_d(pts, w0, w1):
    """Tapering ribbon along a curve through pts. Edges are cubics and both ends are round: polygon edges facet on wide bends."""
    n = len(pts)
    at = lambda i: pts[max(0, min(n - 1, i))]
    segs = max(1, round(24 / (n - 1)))
    line = []
    for i in range(n - 1):
        a, b, c, e = at(i - 1), at(i), at(i + 1), at(i + 2)
        for j in range(segs):
            t = j / segs
            line.append(tuple(0.5 * (2 * b[q] + (c[q] - a[q]) * t + (2 * a[q] - 5 * b[q] + 4 * c[q] - e[q]) * t * t
                                     + (3 * b[q] - a[q] - 3 * c[q] + e[q]) * t ** 3) for q in (0, 1)))
    line.append(tuple(pts[-1]))
    m = len(line) - 1
    left, right = [], []
    for i, (x, y) in enumerate(line):
        a, c = line[max(0, i - 1)], line[min(m, i + 1)]
        dx, dy = c[0] - a[0], c[1] - a[1]
        ln = math.hypot(dx, dy) or 1.0
        w = (w0 + (w1 - w0) * i / m) / 2
        left.append((x - dy / ln * w, y + dx / ln * w))
        right.append((x + dy / ln * w, y - dx / ln * w))
    right.reverse()

    def cap(p, q):
        """Semicircle from p to q as two cubics (path_bbox has no arc command)."""
        cx, cy, vx, vy = (p[0] + q[0]) / 2, (p[1] + q[1]) / 2, (p[0] - q[0]) / 2, (p[1] - q[1]) / 2
        ux, uy, k = vy, -vx, 0.5523
        c = [(cx + vx + ux * k, cy + vy + uy * k), (cx + ux + vx * k, cy + uy + vy * k), (cx + ux, cy + uy),
             (cx + ux - vx * k, cy + uy - vy * k), (cx - vx + ux * k, cy - vy + uy * k), q]
        s = [f"{f(x)} {f(y)}" for x, y in c]
        return f"C {' '.join(s[:3])} C {' '.join(s[3:])}"
    return f"{smooth_d(left)} {cap(left[-1], right[0])} {smooth_d(right, move=False)} {cap(right[-1], left[0])} Z"


def bez_pts(p0, p1, p2, p3, n=12):
    return [bez(p0, p1, p2, p3, i / n) for i in range(n + 1)]


def mirror(d, r=0):
    return Shape().fill(d, r) + Shape().fill(d, r).tf(S(-1, 1, 64, 0))


def eye(g, x, y, r=7.5, catch=True):
    P(g, ell(x, y, r * 0.92, r * 1.1), "eye", sh=False, bbox=(x - r, y - r * 1.1, x + r, y + r * 1.1), crown=0.0)
    if catch:
        I(g, Shape().fill(ell(x - r * 0.3, y - r * 0.42, r * 0.36, r * 0.48)).tf(R(-22, x - r * 0.3, y - r * 0.42)), "#FFFFFF", op=0.96)
        I(g, Shape().disc(x + r * 0.34, y + r * 0.42, r * 0.17), "#FFF4EA", op=0.88)


def eyes(g, y=62, dx=18, r=7.5):
    eye(g, 64 - dx, y, r)
    eye(g, 64 + dx, y, r)


def nose(g, x, y, w=9, h=6.5, ramp="plum"):
    P(g, rpoly([(x - w, y - h / 2), (x + w, y - h / 2), (x, y + h)], h * 0.45), ramp, sh=False, bbox=(x - w, y - h, x + w, y + h), crown=0.6)


def smile(g, x, y, w=10, h=6, col=INKC, wd=3.2):
    I(g, f"M {x} {y} V {y + h * 0.5}", col, w=wd)
    I(g, arc(x - w / 2, y + h * 0.5, w / 2, 0, 160), col, w=wd)
    I(g, arc(x + w / 2, y + h * 0.5, w / 2, 20, 180), col, w=wd)


def whiskers(g, cx, y, ln=22, spread=7, gap=14, col="#26111F", op=0.6, lift=0):
    """Front-view whiskers: start at the muzzle either side of centre x=cx (gap from it) and fan outward."""
    for s in (-1, 1):
        for k in (-1, 0, 1):
            x0, y0 = cx + s * gap, y + k * 3.4
            I(g, f"M {x0} {y0} L {x0 + s * ln} {y0 + k * spread - lift}", col, w=1.8, op=op)


def whiskers_side(g, x, y, ln=13, spread=4.4, col="#4A2638", op=0.75):
    """Left-facing side-view whiskers: root on cheek/muzzle side behind nose and curve gently down-and-back."""
    for k in (-1, 0, 1):
        x0 = x + k * 0.6
        y0 = y + k * 2.5
        ex = x0 + ln * (0.96 - 0.08 * abs(k))
        ey = y0 + k * spread + 2.4 + k * 0.8
        cx = x0 + ln * 0.52
        cy = y0 + k * (spread * 0.45) - 0.6
        I(g, f"M {f(x0)} {f(y0)} Q {f(cx)} {f(cy)} {f(ex)} {f(ey)}", col, w=1.8, op=op)


def head(g, fur, cx=64, cy=70, rx=46, ry=42, **kw):
    P(g, ell(cx, cy, rx, ry), fur, bbox=(cx - rx, cy - ry, cx + rx, cy + ry), gloss=True, crown=0.7, **kw)


def blush(g, x, y, rx=7, ry=4.5, c="#FF6BA6", op=0.4, clip=None):
    soft(g, ell(x, y, rx, ry), c, op, 1.6, clip=clip)


def ear_pt(g, x, y, w, h, rot, fur, inner="rose", sh=True, base_y=None, hem=None):
    """Pointed ear (triangle with rounded tip) with base centred at (x,y), pointing along `rot` (deg from up)."""
    pts = [(x - w / 2, y), (x + w / 2, y), (x, y - h)]
    if hem is None:
        hem = (fur == "pearl")
    P(g, Shape().fill(rpoly(pts, w * 0.22)).tf(R(rot, x, y)), fur, sh=sh, hem=hem, gloss=False, bbox=(x - h, y - h, x + h, y + 4))
    if inner:
        pi = [(x - w * 0.28, y - 1), (x + w * 0.28, y - 1), (x, y - h * 0.68)]
        P(g, Shape().fill(rpoly(pi, w * 0.12)).tf(R(rot, x, y)), inner, sh=False, flat=True)


def ear_rd(g, x, y, r_, fur, inner="rose", sh=True, hem=None):
    if hem is None:
        hem = (fur == "pearl")
    P(g, circ(x, y, r_), fur, sh=sh, hem=hem, bbox=(x - r_, y - r_, x + r_, y + r_), gloss=False)
    if inner:
        P(g, circ(x, y + r_ * 0.08, r_ * 0.58), inner, sh=False, flat=True)


def muzzle(g, cx, cy, rx, ry, ramp="cream"):
    P(g, ell(cx, cy, rx, ry), ramp, sh=False, bbox=(cx - rx, cy - ry, cx + rx, cy + ry), crown=0.5)


# ----------------------------------------------------------------- side-view helpers (facing left)
def legs(g, xs, top, bot, w, fur, hoof=None, front=()):
    for i, x in enumerate(xs):
        P(g, rr(x - w / 2, top, w, bot - top, w / 2.4), fur, sh=True, bbox=(x - w / 2, top, x + w / 2, bot), crown=0.3)
        if hoof:
            P(g, rr(x - w / 2, bot - 7, w, 7, 3), hoof, sh=False, flat=True)


def body_e(g, cx, cy, rx, ry, fur, belly=None):
    P(g, ell(cx, cy, rx, ry), fur, bbox=(cx - rx, cy - ry, cx + rx, cy + ry), gloss=True, crown=0.7)
    if belly:
        P(g, ell(cx, cy + ry * 0.45, rx * 0.8, ry * 0.5), belly, sh=False, clip=ell(cx, cy, rx, ry), flat=True)


def eye_s(g, x, y, r=3.4):
    I(g, Shape().disc(x, y, r), INKC)
    I(g, Shape().disc(x - r * 0.3, y - r * 0.35, r * 0.38), "#FFFFFF")


def tail_c(g, d, w, fur):
    L(g, d, w, fur, sh=True, flat=False)


def float_on(g, y):
    """Water drawn over the lower body of a swimming bird: the surface at y hides the hull, with rings spreading from it."""
    d = (f"M 8 {y + 6} Q 20 {y - 1} 32 {y + 3} Q 46 {y + 7} 60 {y + 2} Q 76 {y - 3} 92 {y + 2} Q 106 {y + 6} 117 {y + 2.8} C 120.6 {y + 1.8} 121.8 {y + 4} 121.4 {y + 7} "
         f"C 119.8 {y + 18} 110 {y + 26} 92 {y + 28} C 74 {y + 30} 54 {y + 30} 36 {y + 28} C 16 {y + 26} 5 {y + 16} 8 {y + 6} Z")
    P(g, d, "blue", sh=False, bbox=(6, y - 2, 122, y + 30), gloss=False, crown=0.5)
    I(g, f"M 12 {y + 6} Q 21 {y + 1.5} 32 {y + 5} Q 46 {y + 9} 60 {y + 4} Q 76 {y - 1} 92 {y + 4} Q 105 {y + 7.5} 116 {y + 5}", "#E6FCFF", w=2.6, op=0.85, clip=d)
    for x0, x1, dy in ((24, 58, 13), (72, 104, 12), (42, 84, 21)):
        I(g, f"M {x0} {y + dy} Q {(x0 + x1) / 2} {y + dy + 4} {x1} {y + dy}", "#E6FCFF", w=2.2, op=0.6)


def ground(g, cx=64, w=46, y=114):
    """Retired per §12.8: no floating whole-glyph drop shadows."""
    pass
