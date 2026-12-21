"""Second-pass redraws of weak Symbols (see spec 19.4)."""
import math
from symlib import *
from pics import *
from reg import sym


def crescent(cx, cy, R_, a0, a1, th, n=28):
    outer, inner = [], []
    for i in range(n + 1):
        t = i / n
        a = math.radians(a0 + (a1 - a0) * t)
        r_in = R_ - th * math.sin(math.pi * t) ** 0.8
        outer.append((cx + R_ * math.cos(a), cy + R_ * math.sin(a)))
        inner.append((cx + r_in * math.cos(a), cy + r_in * math.sin(a)))
    return poly_d(outer + inner[::-1])


def _circ(cx, cy, r, n=96):
    return [(cx + r * math.cos(2 * math.pi * k / n), cy + r * math.sin(2 * math.pi * k / n)) for k in range(n)]


def _clip(subj, clip, op):
    import pyclipper
    sc = 1000
    pc = pyclipper.Pyclipper()
    for poly, kind in ((subj, pyclipper.PT_SUBJECT), (clip, pyclipper.PT_CLIP)):
        for pl in poly:
            pc.AddPath([(int(round(x * sc)), int(round(y * sc))) for x, y in pl], kind, True)
    res = pc.Execute(op, pyclipper.PFT_NONZERO, pyclipper.PFT_NONZERO)
    return [[(x / sc, y / sc) for x, y in pl] for pl in res]


@sym("2623", "orange sphere with a plum biohazard sign: three overlapping claws, each a thick crescent opening outward around a small dot, joined round a clear gap with a small centre ring")
def _(g):
    import pyclipper
    sphere(g, "orange")
    cx, cy = 64, 64
    R, r, off, dist = 22.0, 17.0, 6.5, 21.5
    claws = []
    for k in range(3):
        a = math.radians(-90 + 120 * k)
        ux, uy = math.cos(a), math.sin(a)
        ccx, ccy = cx + dist * ux, cy + dist * uy
        outer = [_circ(ccx, ccy, R)]
        hole = [_circ(ccx + off * ux, ccy + off * uy, r)]
        claws += _clip(outer, hole, pyclipper.CT_DIFFERENCE)
    # union the three crescents, then clear a ring-shaped gap around the centre and add the little centre ring
    body = _clip(claws[:1], claws[1:], pyclipper.CT_UNION)
    body = _clip(body, [_circ(cx, cy, 11.5)], pyclipper.CT_DIFFERENCE)
    sh = Shape()
    for poly in body:
        sh.fill(poly_d(poly), r=1.2)
    sh.ring(cx, cy, 6.6, 4.2)
    for k in range(3):
        a = math.radians(-90 + 120 * k)
        sh.disc(cx + (dist + off + 1.5) * math.cos(a), cy + (dist + off + 1.5) * math.sin(a), 4.2)
    ink(g, "mark", center(sh, 64, 64, 1.1))


@sym("1f6c2", "blue badge with a white passport booklet showing a globe emblem with meridians above two text lines, and a ribbon bookmark at the bottom")
def _(g):
    sh = Shape().stroke(rrect_d(41.5, 26.5, 45, 74, 8), 7)
    sh.ring(64, 52, 11, 4.4)
    sh.stroke("M 64 41 V 63 M 53 52 H 75", 3.4)
    sh.line(52, 78, 76, 78, 4.6).line(56, 88, 72, 88, 4.6)
    tile(g, "blue")
    pict(g, "pict", sh, "blue")


@sym("27bf", "free-standing glossy orange double curly loop: a ribbon that swings through two clear round loops side by side")
def _(g):
    pts = []
    n = 160
    a, b, c = 7.2, 21, 20
    for i in range(n + 1):
        t = -2.5 + (2 * math.pi + 5.0) * i / n
        pts.append((64 + a * (t - math.pi) - b * math.sin(t), 56 - c * math.cos(t) + 0))
    lit(g, "loop", Shape().stroke(catmull(pts), 9.5), "orange", shadow_op=0.28)


@sym("303d", "orange badge with a hand-drawn white part-alternation mark: a bold rounded double-peak zigzag whose strokes rise and fall like a musical-notation chevron")
def _(g):
    sh = Shape().stroke("M 29 89 L 46.5 39 L 64 76 L 81.5 39 L 99 89", 11.5)
    tile(g, "orange")
    pict(g, "pict", sh, "orange")


@sym("1f6bc", "blue badge with a white crawling baby in left-facing side view: a round head with a curl on top, a diaper-bulged body, one reaching arm and two bent knees on the floor")
def _(g):
    sh = Shape().disc(36, 50, 13)
    sh.stroke("M 30 37 Q 34 30 41 34", 4.4)
    sh.fill(rrect_d(46, 54, 44, 24, 12))
    sh.stroke("M 52 60 L 40 78 L 34 90", 8.4)
    sh.stroke("M 62 62 L 60 82 L 58 92", 8.4)
    sh.stroke("M 84 70 L 96 86 L 90 94 L 76 94", 8.4)
    sh.stroke("M 30 94 H 96", 5)
    tile(g, "blue")
    pict(g, "pict", center(sh, 64, 66, 1.0), "blue")


def kid(cx, top, s):
    sh = Shape().disc(cx, top + 9 * s, 9.2 * s)
    sh.fill(rpoly([(cx - 8 * s, top + 22 * s), (cx + 8 * s, top + 22 * s), (cx + 11 * s, top + 44 * s), (cx - 11 * s, top + 44 * s)], 4 * s))
    sh.stroke(f"M {cx - 4 * s} {top + 44 * s} V {top + 58 * s} M {cx + 4 * s} {top + 44 * s} V {top + 58 * s}", 6 * s)
    return sh


@sym("1f6b8", "yellow badge with two plum children, big-headed and holding hands, walking across white zebra-crossing stripes at the bottom")
def _(g):
    tile(g, "yellow")
    st = Shape()
    for i in range(5):
        st.fill(rrect_d(24.5 + i * 17, 89, 11, 13.5, 3))
    lit(g, "zebra", st, "pearl", shadow=None, gloss=False, flat=True)
    sh = kid(43, 25.5, 0.94) + kid(85, 25.5, 0.94)
    sh.stroke("M 51.5 50 Q 64 58.5 76.5 50", 4.8)
    sh.stroke("M 34.5 48 L 28.5 60", 4.8).stroke("M 93.5 48 L 99.5 60", 4.8)
    ink(g, "kids", sh)
