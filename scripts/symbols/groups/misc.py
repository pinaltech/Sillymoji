"""Gender, math, punctuation, currency and other symbols."""
import math
from symlib import *
from pics import *
from reg import sym
from groups.fix import _clip


def badge(g, sh, ramp, op=0.4, bbox=None):
    slate_tile(g) if ramp == "slate" else tile(g, ramp)
    pict(g, "pict", sh, ramp, op=op, bbox=bbox)


# ----------------------------------------------------------------- gender
@sym("2640", "a pink badge with a white ring over a cross")
def _(g):
    # same stroke and round ends as the male sign
    sh = Shape().ring(64, 51.5, 18.5, 12.5).line(64, 70, 64, 95, 12.5).line(52.5, 86.25, 75.5, 86.25, 12.5)
    badge(g, center(sh), "pink")


@sym("2642", "a blue badge with a white ring and an arrow at the upper right")
def _(g):
    sh = Shape().ring(55, 73, 21, 12.5).line(70, 58, 93, 35, 12.5).stroke("M 71 34 H 94 V 57", 12.5)
    badge(g, center(sh), "blue")


@sym("26a7", "purple badge with the white transgender sign combining ring, arrow, cross and bar")
def _(g):
    sh = Shape().ring(64, 64, 14, 7.5)
    sh.line(64, 78, 64, 102, 7.5).line(53.5, 91, 74.5, 91, 7.5)
    for s in (-1, 1):
        sh.line(64 + s * 10, 54, 64 + s * 31, 33, 7).stroke(f"M {64 + s * 19} 31.5 H {64 + s * 32.5} V 45", 7)
    sh.line(41, 53, 53, 41, 6)
    badge(g, sh.tf(T(0, 0.4)), "purple")


# ----------------------------------------------------------------- math
@sym("2716", "plum badge with a bold white multiplication cross")
def _(g):
    badge(g, Shape().line(40, 40, 88, 88, 14).line(88, 40, 40, 88, 14), "slate")


@sym("2795", "green badge with a bold white plus with rounded ends")
def _(g):
    badge(g, Shape().line(38.5, 64, 89.5, 64, 17).line(64, 38.5, 64, 89.5, 17), "green")


@sym("2796", "orange badge with a bold white minus bar")
def _(g):
    badge(g, Shape().rrect(30, 55.5, 68, 17, 8.5), "orange")


@sym("2797", "a blue badge with a white bar between two dots")
def _(g):
    badge(g, Shape().rrect(30, 55.5, 68, 17, 8.5).disc(64, 36, 9.5).disc(64, 92, 9.5), "blue", bbox=(30, 26.5, 98, 128))   # the bounce would tint the lower dot only


@sym("1f7f0", "teal badge with two stacked white equals bars")
def _(g):
    badge(g, Shape().rrect(30, 41, 68, 15, 7.5).rrect(30, 72, 68, 15, 7.5), "teal")


@sym("267e", "purple badge with a white infinity loop")
def _(g):
    pts = []
    for i in range(80):
        t = 2 * math.pi * i / 80
        den = 1 + math.sin(t) ** 2
        pts.append((64 + 34.5 * math.cos(t) / den, 64 + 34.5 * math.sin(t) * math.cos(t) / den * 1.32))
    badge(g, Shape().stroke(catmull(pts, closed=True), 11.5), "purple")


# ----------------------------------------------------------------- punctuation
# bang() and quest() share the cap line, the dot, the baseline and the 11px gap above the dot
def bang(cx=64, top=9.5):
    sh = Shape().fill(rpoly([(cx - 7, top + 5), (cx + 7, top + 5), (cx + 2.5, top + 71), (cx - 2.5, top + 71)], 3), r=10)
    return sh.disc(cx, top + 98, 11)


def quest(cx=64, top=9.5):
    sh = Shape().stroke(arc(cx, top + 32, 24, 168, 450) + f" V {f(top + 68)}", 16)
    return sh.disc(cx, top + 98, 11)


def scaled(sh, sc, cx, cy, ox=0, oy=0):
    return sh.tf(mm(T(ox, oy), S(sc, sc, cx, cy)))


@sym("2757", "free-standing red exclamation mark with a tapered stem and a round dot")
def _(g):
    lit(g, "mark", bang(), "red", shadow_op=0.28)


@sym("2755", "free-standing pearl-white exclamation mark with a periwinkle hem")
def _(g):
    lit(g, "mark", bang(), "pearl", hem="#7E8BC4")
    dark_rim(g, bang(), op=0.8, k=(3.6, 4.0), color="#7E8BC4")   # wide lower-right band: the only thing that holds the mark on #FFFFFF at 16px


@sym("2753", "free-standing red question mark with a round hook and dot")
def _(g):
    lit(g, "mark", quest(), "red", shadow_op=0.28)


@sym("2754", "free-standing pearl-white question mark with a periwinkle hem")
def _(g):
    lit(g, "mark", quest(), "pearl", hem="#7E8BC4")
    dark_rim(g, quest(), op=0.8, k=(3.6, 4.0), color="#7E8BC4")   # wide lower-right band: the only thing that holds the mark on #FFFFFF at 16px


@sym("203c", "two free-standing red exclamation marks side by side")
def _(g):
    lit(g, "mark-l", scaled(bang(), 0.8, 64, 64, -23, 0), "red", shadow_op=0.28)
    lit(g, "mark-r", scaled(bang(), 0.8, 64, 64, 23, 0), "red", shadow_op=0.28)


@sym("2049", "a red exclamation mark beside a red question mark")
def _(g):
    lit(g, "mark-l", scaled(bang(), 0.8, 64, 64, -32, 0), "red", shadow_op=0.28)
    lit(g, "mark-r", scaled(quest(), 0.8, 64, 64, 16, 0), "red", shadow_op=0.28)


@sym("3030", "purple badge with a bold white wavy dash")
def _(g):
    # arcs wide enough to keep a round inside at this stroke, mirrored about the badge centre
    crests = [arc(64 + dx, 64 + s * 1.4, 9.8, s * 90 - 66 * d, s * 90 + 66 * d)
              for dx, s, d in ((-22.7, -1, 1), (0, 1, -1), (22.7, -1, 1))]
    badge(g, Shape().stroke("M 29.9 64 " + " ".join(c.replace("M", "L") for c in crests) + " L 98.1 64", 11.5), "purple")


# ----------------------------------------------------------------- currency
@sym("1f4b1", "green badge with a large white dollar sign and yen sign on a diagonal, joined by two short bent exchange arrows")
def _(g):
    top = Shape().stroke("M 68 33 H 83 " + arc(83, 40, 7, -90, 0, move=False) + " V 42", 6) + head_at(90, 54, 90, hl=13, hw=10, r=5)
    badge(g, word("$", 43, 47, 38, grow=1) + word("¥", 85, 81, 38, grow=1) + top + top.tf(R(180)), "green")


@sym("1f4b2", "green badge with a large bold white dollar sign")
def _(g):
    badge(g, Shape().glyphs("$", 64, 64, 56, grow=2.6), "green")


# ----------------------------------------------------------------- other symbols
def _grown(polys, d):
    import pyclipper
    sc = 1000
    off = pyclipper.PyclipperOffset(2, 20)
    for pl in polys:
        off.AddPath([(round(x * sc), round(y * sc)) for x, y in pl], pyclipper.JT_ROUND, pyclipper.ET_CLOSEDPOLYGON)
    # drops the vertices within 0.012px of a straight run, which otherwise double the file
    return [[(x / sc, y / sc) for x, y in pl] for pl in pyclipper.CleanPolygons(off.Execute(d * sc), 12)]


def _filleted(polys, r):
    """Every inner corner tighter than r becomes an arc of radius r; outer edges stay where they are."""
    return _grown(_grown(polys, r), -r)


def _serpent(pts, widths, n=12):
    """Tapered round-ended band along a Catmull-Rom path, one width per control point."""
    mid, rad = [], []
    for i in range(len(pts) - 1):
        p0, p1, p2, p3 = pts[max(i - 1, 0)], pts[i], pts[i + 1], pts[min(i + 2, len(pts) - 1)]
        for j in range(n + (i == len(pts) - 2)):
            t = j / n
            mid.append(tuple(0.5 * (2 * p1[k] + (p2[k] - p0[k]) * t + (2 * p0[k] - 5 * p1[k] + 4 * p2[k] - p3[k]) * t * t
                                    + (3 * p1[k] - p0[k] - 3 * p2[k] + p3[k]) * t ** 3) for k in (0, 1)))
            rad.append((widths[i] + (widths[i + 1] - widths[i]) * t) / 2)
    left, right = [], []
    for i, ((x, y), r) in enumerate(zip(mid, rad)):
        (ax, ay), (bx, by) = mid[max(i - 1, 0)], mid[min(i + 1, len(mid) - 1)]
        d = math.hypot(bx - ax, by - ay)
        nx, ny = -(by - ay) / d * r, (bx - ax) / d * r
        left.append((x + nx, y + ny))
        right.append((x - nx, y - ny))

    def cap(c, start, r):
        a0 = math.atan2(start[1] - c[1], start[0] - c[0])
        return [(c[0] + r * math.cos(a0 - math.pi * k / 8), c[1] + r * math.sin(a0 - math.pi * k / 8)) for k in range(1, 8)]

    return left + cap(mid[-1], left[-1], rad[-1]) + right[::-1] + cap(mid[0], right[0], rad[0])


@sym("2695", "a teal badge with the white staff of Asclepius, a serpent wound round a rod, passing in front and behind, its head with an eye at the upper right")
def _(g):
    import pyclipper

    def box(x0, y0, x1, y1):
        return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]

    rod = [[(64 + 3.4 * math.cos(math.pi * k / 8), y + 3.4 * math.sin(math.pi * k / 8))
            for y, ks in ((101.5, range(9)), (26, range(8, 17))) for k in ks]]
    rod = _clip(rod, [[(64 + 5.6 * math.cos(2 * math.pi * k / 48), 25 + 5.6 * math.sin(2 * math.pi * k / 48)) for k in range(48)]], pyclipper.CT_UNION)
    body = [_serpent([(78, 46.5), (66, 41.5), (52, 43.5), (46, 52.5), (52, 60.5), (64, 65), (77, 69.5), (82, 77.5), (76, 84.5), (64, 88),
                      (53, 91.5), (51, 97.5), (56, 102)],
                     [8, 8.6, 9.4, 10, 10.2, 10.2, 10.2, 10, 9.4, 8.4, 7, 5, 2.6])]
    head = [(80 + 10 * math.cos(t) * c - 7 * math.sin(t) * s_, 48 + 10 * math.cos(t) * s_ + 7 * math.sin(t) * c)
            for c, s_ in [(math.cos(math.radians(14)), math.sin(math.radians(14)))] for t in [2 * math.pi * k / 48 for k in range(48)]]
    snake = _filleted(_clip(body, [head], pyclipper.CT_UNION), 2.4)

    # the gap is cut from whichever of the two passes behind at each crossing
    front = _clip(_grown(snake, 2.2), [box(30, 32.5, 100, 52.5), box(30, 76.5, 100, 98.5)], pyclipper.CT_INTERSECTION)
    behind = _clip(_grown(rod, 2.2), [box(30, 54.5, 100, 76.5)], pyclipper.CT_INTERSECTION)
    rod = _clip(rod, front, pyclipper.CT_DIFFERENCE)
    snake = _clip(snake, behind, pyclipper.CT_DIFFERENCE)
    snake = _clip(snake, [[(82 + 2.3 * math.cos(2 * math.pi * k / 24), 46 + 2.3 * math.sin(2 * math.pi * k / 24)) for k in range(24)]],
                 pyclipper.CT_DIFFERENCE)
    badge(g, Shape().fill(" ".join(poly_d([(x, y + 1.9) for x, y in p]) for p in rod + snake)), "teal")   # centred in the badge's height


@sym("267b", "a green badge with three white bent arrows chasing in a triangle")
def _(g):
    # one arrow turned by 120 degrees twice about the badge centre: the font glyph is not symmetric and sat off centre
    c, s = 0.5, 0.866
    k = 1.16
    at = lambda x, y, side, t, h: (x + side * c * t + side * s * h, y + s * t - c * h)      # t down the side, h outward
    P1, P2 = (-8, -27), (8, -27)
    out = [at(*P1, -1, 12, 6), (-11.5, -33), (11.5, -33), at(*P2, 1, 8.5, 6), at(*P2, 1, 8.5, 12), at(*P2, 1, 21.5, 0),
           at(*P2, 1, 8.5, -12), at(*P2, 1, 8.5, -6), (4.5, -21), (-4.5, -21), at(*P1, -1, 12, -6)]
    sh = Shape()
    for a in (0, 120, 240):
        sh = sh + Shape().fill(rpoly([(64 + x * k, 65 + y * k) for x, y in out], [2.4, 3, 3, 0.8, 2, 2, 2, 0.8, 1, 1, 2.4])).tf(R(a, 64, 65))
    badge(g, sh, "green")


@sym("269c", "a glossy gold lily with a tall centre petal, two curling side petals and a band around the stems")
def _(g):
    left = "M 59 78 C 58 62 50 38 32 37 C 17 37 10 52 15 64 C 18 73 29 74 32 66 C 33 60 38 57 43 61 C 48 66 49 72 49 78 Z"
    foot = "M 60 82 C 59 95 52 104.5 42 104.5 C 30 104.5 29 90.5 40 90.5 C 45 90.5 49 88 49 82 Z"
    sides = Shape().fill(left, r=3).fill(foot, r=3)
    sides = sides + sides.tf(S(-1, 1, 64, 0))
    lit(g, "sides", sides, "gold", bbox=(10, 12, 118, 118), shadow_op=0.3)
    lit(g, "centre", Shape().fill("M 64 12 C 70 24 82 36 82 51 C 82 64 73 70 71 80 L 69 98 C 68 106 66 111 64 114 C 62 111 60 106 59 98 L 57 80 C 55 70 46 64 46 51 C 46 36 58 24 64 12 Z", r=3), "gold", shadow_op=0.45)
    lit(g, "band", Shape().rrect(39, 73, 50, 12, 6), "gold", shadow_op=0.5)


@sym("1f531", "free-standing glossy gold trident with three barbed prongs")
def _(g):
    sh = Shape()
    sh.stroke("M 64 26 V 108", 9)
    sh.stroke("M 38 36 V 56 C 38 72 50 78 64 78 C 78 78 90 72 90 56 V 36", 8.5)
    for cx, y in ((38, 22), (64, 14), (90, 22)):
        sh.fill(rpoly([(cx, y - 5), (cx + 8, y + 15), (cx - 8, y + 15)], 3), r=4)
    lit(g, "fork", sh, "gold", shadow_op=0.3)


@sym("1f4db", "red tulip-shaped Japanese name badge with three rounded petals and a clean pearl-white label window inside")
def _(g):
    # Iconic Japanese kindergarten tulip-shaped name badge (nafuda)
    tulip = (
        "M 64 18 "
        "C 70 18 76 34 81 42 "
        "C 83 45 86 44 89 39 "
        "C 94 31 99 20 104 22 "
        "C 110 24 113 42 112 62 "
        "C 111 88 94 110 64 110 "
        "C 34 110 17 88 16 62 "
        "C 15 42 18 24 24 22 "
        "C 29 20 34 31 39 39 "
        "C 42 44 45 45 47 42 "
        "C 52 34 58 18 64 18 Z"
    )
    lit(g, "badge", Shape().fill(tulip), "red", bbox=(16, 18, 112, 110), shadow_op=0.28, shadow_off=(1.0, 2.0))
    pict(g, "label", Shape().rrect(32, 60, 64, 29, 9), "red", op=0.35)


@sym("1f530", "a rounded V-shaped shield split down the middle, yellow on the left half and green on the right")
def _(g):
    whole = Shape().fill(rpoly([(22, 20), (64, 40), (106, 20), (106, 72), (64, 114), (22, 72)], [9, 5, 9, 9, 8, 9]))
    lit(g, "left", whole, "yellow", bbox=(22, 20, 106, 114), shadow_op=0.26)
    lit(g, "right", whole, "green", bbox=(22, 20, 106, 114), shadow_op=0.26)
    # one silhouette for both halves keeps the bottom tip a single point; yellow runs 0.5px under green to hide the seam
    for i, (name, x, w) in enumerate((("half-l", 0, 64.5), ("half-r", 64, 64))):
        half = g.once(name, f'<clipPath id="{g.i(name)}"><rect x="{x}" y="0" width="{w}" height="128" /></clipPath>')
        g.layers[i] = f'  <g clip-path="url(#{half})">\n{g.layers[i]}\n  </g>'


@sym("2b55", "hollow red ring")
def _(g):
    lit(g, "ring", Shape().ring(64, 64, 47, 17), "red", bbox=(8, 8, 120, 120), shadow_op=0.28)


@sym("2705", "green badge with a bold white check mark")
def _(g):
    badge(g, Shape().stroke(check_d(63.5, 64, 1.55), 14), "green")


@sym("2611", "pearl-white badge with a periwinkle hem and a bold blue check mark")
def _(g):
    tile(g, "pearl", name="tile", hem="#7E8BC4")
    dark_rim(g, shape_rrect(15, 15, 98, 98, 22), op=0.5, color="#7E8BC4")
    lit(g, "check", Shape().stroke(check_d(63.5, 64, 1.55), 14), "blue", shadow_op=0.3)


@sym("2714", "heavy violet-plum check mark")
def _(g):
    # a mid value: in the plum of the black shapes it vanished on #1E1F22, and a rim strong enough to hold it reads as an outline
    lit(g, "check", Shape().stroke(check_d(64, 66, 2.0), 20),
        dict(highlight="#9C7AB8", core="#8A66A8", falloff="#6E4A8E", deep="#4E2F6B", bounce="#A98BE0"), shadow=None)


@sym("274c", "free-standing red cross mark")
def _(g):
    sh = Shape().line(30, 30, 98, 98, 19).line(98, 30, 30, 98, 19)
    lit(g, "cross", sh, "red", shadow_op=0.28)


@sym("274e", "green badge with a bold white cross")
def _(g):
    badge(g, Shape().line(40, 40, 88, 88, 14).line(88, 40, 40, 88, 14), "green")


def loop_pts(a, b, c, lo, hi, cx=64, cy=64, k=0.0, n=70, ky=1.0):
    pts = []
    for i in range(n + 1):
        t = lo + (hi - lo) * i / n
        pts.append((cx + a * t - b * math.sin(t), cy - c * math.cos(t) * ky))
    return pts


@sym("27b0", "a free-standing orange ribbon that rises, loops once and falls away")
def _(g):
    pts = loop_pts(15, 30, 26, -3.0, 3.0, cy=62)
    lit(g, "loop", Shape().stroke(catmull(pts), 11), "orange", shadow_op=0.28)


@sym("2733", "green badge with a white eight-spoked asterisk")
def _(g):
    sh = Shape()
    for a in range(4):
        sh.line(64 + 34 * math.cos(math.radians(a * 45)), 64 + 34 * math.sin(math.radians(a * 45)),
                64 - 34 * math.cos(math.radians(a * 45)), 64 - 34 * math.sin(math.radians(a * 45)), 11)
    badge(g, sh, "green")


@sym("2734", "orange badge with a white eight-pointed star")
def _(g):
    sh = Shape().fill(rpoly(star_pts(64, 64, 42, 22, 8), 2), r=3)
    badge(g, sh, "orange")


@sym("2747", "green badge with a white four-pointed sparkle and four small diagonal dots")
def _(g):
    sh = Shape().fill("M 64 27 Q 64 64 101 64 Q 64 64 64 101 Q 64 64 27 64 Q 64 64 64 27 Z", r=5.5)
    for a in (45, 135, 225, 315):
        x, y = arc_pt(64, 64, 30.5, a)
        sh.dot(x, y, 8.5)
    badge(g, sh, "green")


def ring_mark(g, letter):
    badge(g, Shape().ring(64, 64, 37.5, 5.5) + letter, "slate")


@sym("a9", "dark plum badge with the white copyright sign: a thin ring around a large open letter C")
def _(g):
    ring_mark(g, Shape().stroke(arc(65, 64, 17, 45, 315), 8.6))


@sym("ae", "dark plum badge with the white registered sign: a thin ring around a large letter R with an open bowl")
def _(g):
    ring_mark(g, Shape().stroke("M 53 82 V 46.5 H 66 " + arc(66, 55.5, 9, -90, 90, move=False) + " H 53", 8.6).line(66, 66, 76, 82, 8.6))


@sym("2122", "dark plum badge with the white trade mark letters TM")
def _(g):
    badge(g, word("TM", 64, 64, 36, maxw=74, gap=4.0, grow=2.0), "slate")


@sym("1fadf", "a round blob of purple paint throwing out uneven drips with bulbous ends, and flying droplets")
def _(g):
    import pyclipper
    cx, cy = 62, 65

    def circle(x, y, r, n=72):
        return [arc_pt(x, y, r, 360 * k / n) for k in range(n)]

    def quad(a, b, c, n=14):
        return [tuple((1 - t) ** 2 * a[i] + 2 * t * (1 - t) * b[i] + t * t * c[i] for i in (0, 1)) for t in [k / n for k in range(n + 1)]]

    parts = [circle(cx, cy, 27)]
    # angle, reach of the bulb centre, bulb radius; each drip leaves the blob along its tangent so there is no kink
    for a, reach, r in ((-100, 44, 6.5), (-52, 39, 8), (-12, 46, 5.5), (28, 39, 7), (68, 43, 8), (112, 38, 5.5), (150, 44, 7.5),
                        (-158, 40, 6)):
        m = mm(T(cx, cy), R(a, 0, 0))
        nk = r * 0.62
        bx, by = arc_pt(0, 0, 27, 29)
        kx = bx + (by - nk) * math.tan(math.radians(29))
        P = [apply(m, x, y) for x, y in ((bx, -by), (kx, -nk), (reach, -nk), (reach, nk), (kx, nk), (bx, by))]
        parts += [quad(*P[:3]) + quad(*P[3:]), circle(*apply(m, reach, 0), r)]
    # wet paint has no creases where a drip meets its bulb or its neighbour
    sh = Shape().fill(" ".join(poly_d(p) for p in _filleted(_clip(parts, [], pyclipper.CT_UNION), 4)))
    for a, d, r in ((-76, 50, 4), (-32, 57, 5.5), (8, 55, 3.5), (47, 56, 5), (131, 54, 5), (-128, 51, 5.5)):
        sh.disc(*arc_pt(cx, cy, d, a), r)
    lit(g, "splat", sh, "purple", shadow_op=0.28)