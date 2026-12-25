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


def carve(g, name, shape):
    # clipped a little wider than the white pictogram under it: on the same edge, the white shows through as a hairline
    mid = g.i(f"{name}-in")
    g.defs.append(f'<mask id="{mid}" maskUnits="userSpaceOnUse" x="0" y="0" width="128" height="128">{g.surf[-1][0].render("#FFFFFF", grow=0.6)}</mask>')
    lit(g, name, shape, "blue", bbox=(15, 15, 113, 113), shadow=None, gloss=False, crown=0)
    head, body = g.layers[-1].split("\n", 1)
    body = body.rsplit("\n", 1)[0].strip()
    g.layers[-1] = f'{head}\n    <g mask="url(#{mid})">{body}</g>\n  </g>'


@sym("2623", "orange sphere with the plum biohazard sign: three interlocking crescents with narrow gaps at their tips, a small central hole and a ring threaded through all three")
def _(g):
    import pyclipper
    sphere(g, "orange")
    k = 1.65

    def spin(pts, turn):
        c, s = math.cos(math.radians(120 * turn)), math.sin(math.radians(120 * turn))
        return [(64 + k * (x * c - y * s), 66 + k * (x * s + y * c)) for x, y in pts]

    def box(x0, y0, x1, y1):
        return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]

    # the published construction, in its own units: circles of r15 at 11 from the centre, cut by r10.5 at 15
    def thirds(cy, r):
        return [spin(_circ(0, cy, r, 180), t) for t in range(3)]

    cuts = thirds(-15, 10.5) + [spin(_circ(0, 0, 3), 0)]
    cuts += [spin(box(*b), t) for t in range(3) for b in ((-2, -27, 2, -23), (-.5, -6, .5, -2))]
    body = _clip(_clip(thirds(-11, 15), [], pyclipper.CT_UNION), cuts, pyclipper.CT_DIFFERENCE)
    band = _clip([spin(_circ(0, 0, 13.5), 0)], [spin(_circ(0, 0, 10), 0)], pyclipper.CT_DIFFERENCE)
    band = _clip(band, thirds(-15, 9.5), pyclipper.CT_INTERSECTION)
    mark = _clip(body, band, pyclipper.CT_UNION)
    ink(g, "mark", Shape().fill(" ".join(poly_d(p) for p in mark)))


@sym("1f6c2", "blue badge with a solid white passport booklet: a spine crease, a globe emblem and two text lines")
def _(g):
    tile(g, "blue")
    pict(g, "pict", Shape().rrect(34, 27, 60, 74, 9), "blue")
    cut = Shape().line(44, 24, 44, 104, 3.4)
    cut.ring(70, 55, 14, 4).stroke(arc(70, 55, 6, -90, 270, ry=14) + " Z", 3.4).line(56, 55, 84, 55, 3.4)
    cut.line(59, 80, 81, 80, 4.6).line(63, 89.5, 77, 89.5, 4.6)
    carve(g, "cut", cut)


@sym("27bf", "free-standing orange double curly loop: a ribbon that swings through two clear teardrop loops side by side")
def _(g):
    pts = []
    n = 160
    a, b, c = 9.0, 23, 24
    for i in range(n + 1):
        t = -2.75 + (2 * math.pi + 5.5) * i / n
        pts.append((64 + a * (t - math.pi) - b * math.sin(t), 64 - c * math.cos(t)))
    lit(g, "loop", Shape().stroke(catmull(pts), 10.5), "orange", shadow_op=0.28)


@sym("303d", "orange badge with a white part-alternation mark: a short rise to a low first peak, a dip, then a tall second peak with a long fall")
def _(g):
    sh = Shape().stroke("M 29 78 L 45 50 L 58 68 L 76 34 L 99 94", 10.5)
    tile(g, "orange")
    pict(g, "pict", sh, "orange")


@sym("1f6bc", "blue badge with a white baby crawling to the left: a round head with a curl on top, a rounded back, a diaper, and an arm and knee on the floor")
def _(g):
    sh = Shape().disc(41, 47, 14.5)
    sh.stroke("M 40 31 C 40 26 47 25 48 30", 4.2)
    sh.fill("M 50 53 C 62 50 74 47 84 50 C 97 54 101 66 96 76 C 92 84 82 84 76 78 C 68 74 60 74 54 74 C 46 70 44 58 50 53 Z", r=2)
    sh.stroke("M 51 62 L 48.5 92 H 42", 9)
    sh.stroke("M 86 74 L 74 92 H 98", 9)
    tile(g, "blue")
    pict(g, "pict", sh, "blue")
    carve(g, "diaper", Shape().stroke("M 75 45 C 69.5 58 69.5 67 74.9 79.3", 3.2))


@sym("1f6b8", "yellow badge with two plum children of different heights walking hand in hand across a white crosswalk, school bag on the taller one")
def _(g):
    tile(g, "yellow")
    road = Shape()
    for x in (22.5, 44.5, 66.5, 88.5):
        road.fill(rpoly([(x + 6, 85), (x + 17, 85), (x + 15, 105), (x, 105)], 2))
    lit(g, "zebra", road, "pearl", shadow="#E8782A", shadow_op=0.35, gloss=False, flat=True)
    tall = Shape().disc(75, 31, 10)
    tall.stroke("M 76 50 L 78.8 64.5", 14)
    tall.stroke("M 76.8 64 L 70 80 L 66 96", 8.5).stroke("M 80.9 64.2 L 87 80 L 96 92", 8.5)
    tall.stroke("M 73 49 L 66 62 L 57 65", 6.4).stroke("M 80 49 L 87 59 L 93 63", 6.4)
    tall.rrect(84, 45, 12, 18, 5)
    small = Shape().disc(41, 47, 9)
    small.fill(rpoly([(36, 58), (47, 58), (53, 78), (31, 78)], 4))
    small.stroke("M 39 76 L 35 86 L 29 96", 7).stroke("M 45 76 L 49 86 L 54 96", 7)
    small.stroke("M 46 63 L 57 65", 5.8).stroke("M 37 63 L 29 72", 5.8)
    ink(g, "kids", tall + small)
