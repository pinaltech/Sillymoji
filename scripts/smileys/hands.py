"""Hands of the smiley faces (spec 14.2): pure geometry, shared by both lanes.

A hand is a union of parts under ONE fill, with one edge line around the union. Where a digit runs over the rest of the
hand its own contour goes on as a crease that thins out to nothing, so the line never stops dead and no part looks like
a plate laid over another.
"""
import math

EDGE = "#B4611F"
# paler than any part of the face, and the skin around it is darker: at 16px the edge line is gone and only these two keep
# the hand apart from the face
SKIN = [(0, "#FFF29A"), (36, "#FFF29A"), (62, "#FFE75E"), (84, "#FFD04A"), (100, "#FFBC30")]
SHADE = "#C8741C"
# stroke widths: three narrow blurs fall off more evenly than one wide one
SPREAD = (3, 7.6, 12.2)
LINE = 2
N = 26


def _f(v):
    s = f"{v:.2f}".rstrip("0").rstrip(".")
    return "0" if s in ("-0", "") else s


def _d(pts):
    return "M " + " L ".join(f"{_f(x)} {_f(y)}" for x, y in pts) + " Z"


def smooth(pts, n=8):
    """Closed Catmull-Rom curve through pts, sampled."""
    out, m = [], len(pts)
    for i in range(m):
        p0, p1, p2, p3 = (pts[(i + k) % m] for k in (-1, 0, 1, 2))
        for k in range(n):
            t = k / n
            out.append(tuple(0.5 * (2 * p1[a] + (p2[a] - p0[a]) * t + (2 * p0[a] - 5 * p1[a] + 4 * p2[a] - p3[a]) * t * t
                                    + (3 * p1[a] - p0[a] - 3 * p2[a] + p3[a]) * t ** 3) for a in (0, 1)))
    return out


def inside(p, poly):
    hit = False
    for (x0, y0), (x1, y1) in zip(poly, poly[1:] + poly[:1]):
        if (y0 > p[1]) != (y1 > p[1]) and p[0] < x0 + (p[1] - y0) * (x1 - x0) / (y1 - y0):
            hit = not hit
    return hit


class Digit:
    """Finger or thumb from p0 to p1 (centre of the round tip), radius r0 to r1; bend moves the middle sideways, via is its
    control point instead. ease: the part of the digit over which the radius shrinks smoothly; digits that share a root
    circle then leave it without a corner."""

    def __init__(self, p0, p1, r0, r1, bend=0.0, via=None, ease=None):
        L = math.dist(p0, p1)
        u = ((p1[0] - p0[0]) / L, (p1[1] - p0[1]) / L)
        c = via or ((p0[0] + p1[0]) / 2 - u[1] * bend * 2, (p0[1] + p1[1]) / 2 + u[0] * bend * 2)
        self.sides = {1: [], -1: []}
        for k in range(N + 1):
            t = k / N
            x, y = ((1 - t) ** 2 * p0[a] + 2 * t * (1 - t) * c[a] + t * t * p1[a] for a in (0, 1))
            tx, ty = ((1 - t) * (c[a] - p0[a]) + t * (p1[a] - c[a]) for a in (0, 1))
            v = min(1.0, t / ease) if ease else t
            n, r = math.hypot(tx, ty), r0 + (r1 - r0) * (v * v * (3 - 2 * v) if ease else v)
            for s in (1, -1):
                self.sides[s].append(((x - s * ty / n * r, y + s * tx / n * r), (-s * ty / n, s * tx / n)))
        a = math.atan2(self.sides[1][-1][1][1], self.sides[1][-1][1][0])
        cap = [(math.cos(a - math.pi * k / 24), math.sin(a - math.pi * k / 24)) for k in range(1, 24)]
        self.cap = [((p1[0] + r1 * cx, p1[1] + r1 * cy), (cx, cy)) for cx, cy in cap]
        b = math.atan2(self.sides[-1][0][1][1], self.sides[-1][0][1][0])
        root = [(p0[0] + r0 * math.cos(b - math.pi * k / 10), p0[1] + r0 * math.sin(b - math.pi * k / 10)) for k in range(1, 10)]
        self.poly = [p for p, _ in self.sides[1] + self.cap + self.sides[-1][::-1]] + root


class Hand:
    """place maps local to canvas coordinates and may mirror; parts are polygons in canvas coordinates."""

    def __init__(self, place, k):
        self.pl, self.k, self.parts, self.creases = place, k, [], []

    def palm(self, pts):
        self.parts.append(smooth([self.pl(*p) for p in pts]))

    def digit(self, p0, p1, r0, r1, bend=0.0, via=None, ease=None):
        flip = -1 if getattr(self.pl, "mirror", False) else 1
        g = Digit(self.pl(*p0), self.pl(*p1), r0 * self.k, r1 * self.k, bend * self.k * flip, via and self.pl(*via), ease)
        self.parts.append(g.poly)
        g.flip = flip
        return g

    def crease(self, g, side, length, w=1.0):
        """The edge of digit g on one side (1 or -1, in local coordinates) from where it enters the hand towards the root."""
        others = [p for p in self.parts if p is not g.poly]
        s = side * g.flip
        # the notch between two fingers is often on the round tip of the shorter one, so the search starts at the tip
        tip = g.cap[:12][::-1] if s > 0 else g.cap[11:]
        line = tip + g.sides[s][::-1]
        # the outer side of the line decides: where it enters the neighbour, that finger's own edge line still covers the start
        hit = lambda q: any(inside((q[0][0] + q[1][0] * w, q[0][1] + q[1][1] * w), p) for p in others)
        k = next((i for i, q in enumerate(line) if hit(q)), None)
        if k is None:
            return
        self._sliver(line[max(0, k - 1):], length * self.k, w, lead=False)

    def web(self, g, side, size=5.0):
        """Rounds the corner where the edge of digit g runs into the palm, as skin does."""
        palm, edge = self.parts[0], [p for p, _ in g.sides[side * g.flip]]
        i = next((i for i in range(len(edge) - 1, -1, -1) if inside(edge[i], palm)), None)
        if i is None or i == len(edge) - 1:
            return
        out, wrist = edge[i + 1:], (g.sides[1][0][0][0] - g.sides[1][-1][0][0], g.sides[1][0][0][1] - g.sides[1][-1][0][1])
        j = min(range(len(palm)), key=lambda n: math.dist(palm[n], edge[i]))
        ring = [palm[(j + n) % len(palm)] for n in range(len(palm))]
        if (ring[3][0] - ring[0][0]) * wrist[0] + (ring[3][1] - ring[0][1]) * wrist[1] < 0:
            ring = ring[:1] + ring[:0:-1]

        curve = self._fillet(out, ring, edge[i], size)
        mid = ((g.sides[1][0][0][0] + g.sides[-1][0][0][0]) / 2, (g.sides[1][0][0][1] + g.sides[-1][0][0][1]) / 2)
        self.parts.append(curve + [mid])

    def valley(self, g1, g2, size=5.0):
        """The round web at the bottom of a wide V between the neighbours g1 and g2."""
        palm = self.parts[0]
        sides = [[p for p, _ in g.sides[s * g.flip]] for g, s in ((g1, 1), (g2, -1))]
        ends = [next(i for i in range(len(e) - 1, -1, -1) if inside(e[i], palm)) + 1 for e in sides]
        a, b = (e[i:] for e, i in zip(sides, ends))
        c = tuple((a[0][m] + b[0][m]) / 2 for m in (0, 1))
        root = tuple((sides[0][0][m] + sides[1][0][m]) / 2 for m in (0, 1))
        self.parts.append(self._fillet(a, b, c, size) + [root])

    def _fillet(self, line1, line2, corner, size):
        """Curve that leaves line1 and joins line2 along their tangents, both about size away from the corner they start at."""
        def walk(line):
            i = next((i for i, p in enumerate(line) if math.dist(p, corner) >= size * self.k), len(line) - 1)
            i = max(1, min(i, len(line) - 2))
            return line[i], (line[i - 1][0] - line[i + 1][0], line[i - 1][1] - line[i + 1][1])
        (a, u), (b, v) = walk(line1), walk(line2)
        reach = math.dist(a, b) * 0.4
        c, e = (tuple(p[m] + t[m] / math.hypot(*t) * reach for m in (0, 1)) for p, t in ((a, u), (b, v)))
        return [tuple((1 - t) ** 3 * a[m] + 3 * t * (1 - t) ** 2 * c[m] + 3 * t * t * (1 - t) * e[m] + t ** 3 * b[m] for m in (0, 1))
                for t in (n / 14 for n in range(15))]

    def fold(self, g, back1, back2, w=1.0):
        """A digit that lies on the hand: its contour round the tip, thinning out towards the root on both sides."""
        line = g.sides[1] + g.cap + g.sides[-1][::-1]
        if g.flip < 0:
            back1, back2 = back2, back1
        n = len(g.sides[1])
        i0, i1 = int(n * (1 - back1)), len(line) - int(n * (1 - back2))
        self._sliver(line[i0:i1], None, w, lead=True)

    def _sliver(self, line, length, w, lead):
        s = [0.0]
        for (p, _), (q, _) in zip(line, line[1:]):
            s.append(s[-1] + math.dist(p, q))
        total = min(length or s[-1], s[-1])
        out, inn = [], []
        for (p, n), a in zip(line, s):
            if a > total:
                break
            u = a / total
            h = w * (min(1.0, u * 4, (1 - u) * 4) if lead else (1 - u) ** 0.7)
            out.append((p[0] + n[0] * h, p[1] + n[1] * h))
            inn.append(p)
        self.creases.append(_d(out + inn[::-1]))

    @property
    def paths(self):
        return [_d(p) for p in self.parts]

    @property
    def box(self):
        xs, ys = [x for p in self.parts for x, _ in p], [y for p in self.parts for _, y in p]
        return min(xs), min(ys), max(xs), max(ys)


    def light(self):
        """Attributes of the gradient SKIN for this hand."""
        x0, y0, x1, y1 = self.box
        w, h = x1 - x0, y1 - y0
        return (f'gradientUnits="userSpaceOnUse" cx="{_f(x0 + w * 0.48)}" cy="{_f(y0 + h * 0.42)}" r="{_f(max(w, h))}" '
                f'fx="{_f(x0 + w * 0.26)}" fy="{_f(y0 + h * 0.14)}"')

    def shadow(self, clip, blur, color=SHADE, opacity=0.3):
        """Wide contact shadow, cut to the surface it falls on by the url(...) of clip. Belongs under eyes and mouth, or it greys them."""
        path = " ".join(self.paths)
        # the font converter reads the paint of a blurred path from the path itself, not from its group
        rings = "".join(f'<path d="{path}" fill="{color}" stroke="{color}" stroke-width="{w}" stroke-linejoin="round" opacity="{opacity}" filter="{blur}" />' for w in SPREAD)
        return f'<g clip-path="{clip}"><g transform="translate(1 1.6)">{rings}</g></g>'

    def paint(self, skin):
        """One fill and one opaque edge line for the whole hand. Takes the url(...) of the gradient."""
        paths = "".join(f'<path d="{p}" />' for p in self.paths)
        creases = "".join(f'<path d="{p}" />' for p in self.creases)
        return (f'<g fill="none" stroke="{EDGE}" stroke-width="{LINE}" stroke-linejoin="round">{paths}</g>\n    '
                f'<g fill="{skin}">{paths}</g>\n    '
                f'<g fill="{EDGE}">{creases}</g>')


# narrows to a wrist of about 60% of its width: a palm that closes in a full round reads as a mitten
PALM = [(-12.6, -3), (-14.6, 6), (-13.2, 14), (-10.4, 21), (-8.9, 27), (-8.7, 32), (-6.4, 34.6), (0, 35), (6.4, 34.6), (8.7, 32), (8.9, 27),
        (10.8, 21), (13.4, 14), (14, 6), (12, -3), (5, -8), (0, -4), (-5, -8)]


def flat(place, k, tips=(24, 28, 26.5, 20), thumb=(-19.5, 0), split=0.0, splay=1.5):
    """Flat hand, fingers up (-y), index and thumb on the -x side. thumb: its tip, None hides it. split parts the fingers
    into a V between middle and ring."""
    h = Hand(place, k)
    h.palm(PALM)
    xs, r0, r1 = (-10.4, -3.5, 3.6, 10.0), (4.5, 4.7, 4.5, 4.0), (3.7, 3.9, 3.7, 3.2)
    lean, bend = (1.7, 0.7, -0.5, -1.9), (0.7, 0.3, -0.3, -0.8)
    fingers = []
    for i in range(4):
        spread = split * (1 if i >= 2 else -1) * (1 if i in (1, 2) else splay)
        fingers.append(h.digit((xs[i], 7), (xs[i] + lean[i] + spread, -tips[i] + r1[i]), r0[i], r1[i], -bend[i]))
    th = h.digit((-4.4, 18), thumb, 6.2, 4.2, 0.9) if thumb else None
    for i in range(3):
        # a wide V ends in a round web; a crease that starts there makes a hook
        if i == 1 and split > 6:
            h.valley(fingers[1], fingers[2], 2.5)
        else:
            h.crease(fingers[i], 1, 19 if split else 23)
    if th:
        h.crease(th, 1, 11)
    h.web(th or fingers[0], -1, 8)
    h.web(fingers[3], 1, 8)
    return h


def point_fist(place, k, index_len=31):
    """Fist seen from the palm side with the index raised, three curled fingers and the thumb folded over them."""
    h = Hand(place, k)
    h.palm([(-12.8, 4), (-14, 13), (-13, 19.6), (-9.8, 24.8), (-4.8, 27.2), (2, 27.4), (8.6, 27.2), (13.6, 24.8), (16.8, 19.8), (18, 13.6), (15.2, 3), (6, -2), (-6, -2)])
    index = h.digit((-9.1, 15), (-8.9, -index_len + 4.4), 5.0, 4.4, 0.5)
    curled = [h.digit((x, 14 if x > 10 else 9), (x - 0.4, top), r, r * 0.96) for x, top, r in ((0.4, -2.6, 4.6), (8.0, -1.4, 4.3), (14.0, 1.8, 3.8))]
    h.crease(curled[0], -1, 12)
    h.crease(curled[0], 1, 12)
    h.crease(curled[1], 1, 11)
    h.fold(h.digit((-6.8, 18), (6, 11.4), 5.4, 4.5, -0.8), 0.62, 0.5)
    h.web(index, -1, 9)
    h.web(curled[2], 1, 7)
    return h


def chin_hand(place, k):
    """Thinking hand, back to the viewer: the thumb leans up the cheek, the index curls round the chin below the mouth, three
    fingers curl under it, the wrist leaves down to the left. A straight index makes it a finger gun."""
    h = Hand(place, k)
    h.palm([(-9, -7), (0, -7), (8, -5), (11, 2), (9, 10), (6, 12), (2.6, 18.2), (-4, 19.1), (-10, 20.7), (-15.4, 20.2), (-21.6, 14), (-21.4, 10.4),
            (-17.4, 6), (-14.6, 0), (-12.6, -5)])
    index = h.digit((0, -4.5), (33, -1.6), 5.0, 4.1, via=(22, -12.5))
    curled = [h.digit((-3 if y > 14 else 2, y), (x, y1), r, r * 0.96) for y, x, y1, r in ((3.6, 16.5, 3.2, 4.6), (10, 13.5, 10.6, 4.3), (15, 8, 15.7, 3.8))]
    h.crease(index, 1, 13)
    h.crease(curled[0], 1, 12)
    h.crease(curled[1], 1, 11)
    thumb = h.digit((-8.6, 3), (-10.5, -21), 6.4, 4.5, -1.2)
    h.crease(thumb, 1, 10)
    h.web(thumb, -1)
    return h


def cheek_hand(place, k):
    """Hand pressed to a cheek: wrist at the jaw, bent fingers up the cheek to the temple, thumb beside the mouth.
    Local x runs from the middle of the face outwards."""
    h = Hand(place, k)
    h.palm([(46, 90), (37, 88), (27, 90), (22, 96), (22.4, 102), (26.6, 109), (26.8, 114), (26.8, 118), (29, 120.8), (35, 121.2), (41, 120.8),
            (43.2, 118), (43.2, 114), (44.8, 108), (49.2, 99)])
    index, middle, ring = (h.digit(p0, p1, r0, r1, via=c) for p0, c, p1, r0, r1 in (
        ((27.5, 94), (34, 81), (34.4, 69.4), 4.8, 3.9), ((32.5, 94), (41.8, 76), (41.6, 59.4), 5.0, 4.0), ((39, 96), (49.6, 79), (48.9, 61.4), 5.0, 3.9)))
    little = h.digit((41, 101), (54.7, 72), 6.4, 3.6, via=(54, 90))
    thumb = h.digit((30, 103), (21, 89.4), 6.4, 4.0, via=(21.2, 99))
    for g in (index, middle, ring):
        h.crease(g, 1, 21)
    h.crease(thumb, 1, 8)
    for g in (little, thumb):
        h.web(g, -1, 7)
        h.web(g, 1, 7)
    return h
