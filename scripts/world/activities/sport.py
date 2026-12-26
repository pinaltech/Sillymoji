"""Activities: sports (27) and awards (6)."""
import math
from objlib import *
from reg import sym

BALL = circle_d(64, 64, 56)
BB = (8, 8, 120, 120)
RAMPS["bronze"] = dict(highlight="#FFD7A8", core="#E39A58", falloff="#B8602E", deep="#6E3420", bounce="#FF8C6B")


def ball(g, ramp, r_=56, cx=64, cy=64, hem=False):
    P(g, circ(cx, cy, r_), ramp, hem=hem, bbox=(cx - r_, cy - r_, cx + r_, cy + r_), gloss=True, crown=0.7)


def pent(cx, cy, r_, rot):
    return rpoly([(cx + r_ * math.cos(math.radians(rot + 72 * i)), cy + r_ * math.sin(math.radians(rot + 72 * i))) for i in range(5)], 2.5)


@sym("26bd", "soccer ball: a pearl sphere with a plum pentagon in the middle, five plum pentagons around the rim and seam lines joining them")
def _(g):
    ball(g, "pearl", hem=True)
    # Truncated icosahedron: each corner of the centre patch points at a rim patch, so every seam ends on a patch corner.
    for k in range(5):
        a = -90 + 72 * k
        (x0, y0), (x1, y1) = arc_pt(64, 64, 16, a), arc_pt(64, 64, 37, a)
        I(g, f"M {f(x0)} {f(y0)} L {f(x1)} {f(y1)}", "#A7B2DB", w=3, clip=BALL)
        (x0, y0), (x1, y1) = arc_pt(64, 64, 49, a + 17), arc_pt(64, 64, 49, a + 55)
        I(g, f"M {f(x0)} {f(y0)} L {f(x1)} {f(y1)}", "#A7B2DB", w=3, clip=BALL)
    for k in range(5):
        a = -90 + 72 * k
        cx, cy = arc_pt(64, 64, 52, a)
        I(g, pent(cx, cy, 17, a + 180), INKC, clip=BALL)
    I(g, pent(64, 64, 18, -90), INKC)


def stitches(g, d_pts, color="#E53650", n=7, tick=7, w=2.8, clip=None):
    """Draw a cubic curve with perpendicular stitch ticks."""
    (x0, y0), (x1, y1), (x2, y2), (x3, y3) = d_pts
    I(g, f"M {x0} {y0} C {x1} {y1} {x2} {y2} {x3} {y3}", color, w=w, clip=clip)
    for i in range(1, n):
        t = i / n
        mt = 1 - t
        x = mt**3 * x0 + 3 * mt * mt * t * x1 + 3 * mt * t * t * x2 + t**3 * x3
        y = mt**3 * y0 + 3 * mt * mt * t * y1 + 3 * mt * t * t * y2 + t**3 * y3
        dx = 3 * mt * mt * (x1 - x0) + 6 * mt * t * (x2 - x1) + 3 * t * t * (x3 - x2)
        dy = 3 * mt * mt * (y1 - y0) + 6 * mt * t * (y2 - y1) + 3 * t * t * (y3 - y2)
        L_ = math.hypot(dx, dy)
        nx, ny = -dy / L_, dx / L_
        I(g, f"M {f(x - nx * tick / 2)} {f(y - ny * tick / 2)} L {f(x + nx * tick / 2)} {f(y + ny * tick / 2)}", color, w=w, clip=clip)


@sym("26be", "baseball: a pearl sphere with two curved red-stitched seams bulging toward the centre from each side")
def _(g):
    ball(g, "pearl", hem=True)
    stitches(g, [(26, 18), (52, 42), (52, 86), (26, 110)], n=8, clip=BALL)
    stitches(g, [(102, 18), (76, 42), (76, 86), (102, 110)], n=8, clip=BALL)


@sym("1f94e", "softball: an optic-yellow sphere with two curved red-stitched seams")
def _(g):
    ball(g, "yellow")   # yellow, so it no longer reads as the green tennis ball next to it
    stitches(g, [(26, 18), (52, 42), (52, 86), (26, 110)], "#E53650", n=8, clip=BALL)
    stitches(g, [(102, 18), (76, 42), (76, 86), (102, 110)], "#E53650", n=8, clip=BALL)


@sym("1f3c0", "basketball: an orange sphere with a vertical and a horizontal plum seam and two curved side seams")
def _(g):
    ball(g, "orange")
    for d in ("M 64 8 V 120", "M 8 64 H 120", "M 22 18 C 50 40 50 88 22 110", "M 106 18 C 78 40 78 88 106 110"):
        I(g, d, "#652E28", w=4.2, clip=BALL)  # opaque: translucent seams darken where they cross


def oval_ball(g, rot, ramp, rx=56, ry=34):
    g.xf = R(rot, 64, 64)
    P(g, ell(64, 64, rx, ry), ramp, bbox=(64 - rx, 64 - ry, 64 + rx, 64 + ry), gloss=True)


@sym("1f3c8", "american football: a brown pointed-oval ball tilted diagonally with two pearl bands near the ends and a row of pearl laces closing the dark seam that runs from tip to tip")
def _(g):
    g.xf = R(-35, 64, 64)
    d = "M 7 61.5 C 43 25 85 25 121 61.5 Q 123 64 121 66.5 C 85 103 43 103 7 66.5 Q 5 64 7 61.5 Z"
    P(g, d, "brown", bbox=(6, 32, 122, 96), gloss=True)
    I(g, "M 4 64 H 124", RAMPS["brown"]["deep"], w=2, op=0.5, clip=d)
    I(g, "M 34 26 Q 26 64 34 102 M 94 26 Q 102 64 94 102", "#FFFFFF", w=5, op=0.95, clip=d)
    I(g, "M 46 64 H 82", "#FFFFFF", w=3.4)
    for x in (52, 60, 68, 76):
        I(g, f"M {x} 56 V 72", "#FFFFFF", w=3)
    g.xf = None


@sym("1f3c9", "a rounded brown-orange oval ball tilted diagonally with pearl stripes across it and a panel seam running from tip to tip")
def _(g):
    g.xf = R(-35, 64, 64)
    d = "M 7 64 C 7 44 32 28 64 28 C 96 28 121 44 121 64 C 121 84 96 100 64 100 C 32 100 7 84 7 64 Z"
    P(g, d, "orange", bbox=(7, 28, 121, 100), gloss=True)
    I(g, "M 7 64 Q 64 44 121 64", "#A8321E", w=3.6, op=0.85, clip=d)
    I(g, "M 32 24 Q 22 64 32 104 M 47 24 Q 39 64 47 104 M 81 24 Q 89 64 81 104 M 96 24 Q 106 64 96 104", "#FFFFFF", w=4, op=0.9, clip=d)
    g.xf = None


@sym("1f3be", "a bright lime ball with two curved pearl seams bulging toward the centre")
def _(g):
    ball(g, "lime")
    I(g, "M 22 16 C 56 42 56 86 22 112", "#FFFFFF", w=6, op=0.95, clip=BALL)
    I(g, "M 106 16 C 72 42 72 86 106 112", "#FFFFFF", w=6, op=0.95, clip=BALL)


@sym("1f94f", "flying disc: a blue frisbee seen at a slant with a raised rim, two fine flight rings moulded into its shoulder, a lighter teal centre and a pearl ring marking")
def _(g):
    g.xf = R(-14, 64, 64)
    hull = f"{arc(64, 62, 54, 180, 360, ry=23)} L 118 70 {arc(64, 70, 54, 0, 180, ry=23, move=False)} Z"
    P(g, hull, "blue", bbox=(10, 39, 118, 93))
    P(g, ell(64, 62, 54, 23), dict(RAMPS["blue"], falloff=RAMPS["blue"]["core"]), sh=False, gloss=True)
    I(g, Shape().stroke(ell(64, 62, 49.6, 20.4), 1.2).stroke(ell(64, 62, 45, 17.9), 1.2), "#1D46B8", op=0.28)
    P(g, ell(64, 62, 39, 15), "teal", sh=False, flat=True)
    I(g, Shape().stroke(ell(64, 62, 25, 8.5), 2.4), "#FFFFFF", op=0.9)
    g.xf = None


def pin(g, x, y, s=1.0):
    d = (f"M {x} {y - 40 * s} C {x + 8 * s} {y - 40 * s} {x + 9 * s} {y - 24 * s} {x + 6 * s} {y - 16 * s} C {x + 3 * s} {y - 8 * s} {x + 14 * s} {y + 6 * s} {x + 14 * s} {y + 24 * s} "
         f"C {x + 14 * s} {y + 36 * s} {x + 8 * s} {y + 40 * s} {x} {y + 40 * s} C {x - 8 * s} {y + 40 * s} {x - 14 * s} {y + 36 * s} {x - 14 * s} {y + 24 * s} "
         f"C {x - 14 * s} {y + 6 * s} {x - 3 * s} {y - 8 * s} {x - 6 * s} {y - 16 * s} C {x - 9 * s} {y - 24 * s} {x - 8 * s} {y - 40 * s} {x} {y - 40 * s} Z")
    P(g, d, "pearl", hem=True, bbox=(x - 14 * s, y - 40 * s, x + 14 * s, y + 40 * s), gloss=True)
    for dy in (-15.6, -10.2):
        I(g, f"M {f(x - 12 * s)} {f(y + (dy - 1) * s)} Q {f(x)} {f(y + (dy + 1) * s)} {f(x + 12 * s)} {f(y + (dy - 1) * s)}", RAMPS["red"]["falloff"], w=3 * s, clip=d)


@sym("1f3b3", "bowling: a purple bowling ball with two finger holes and a thumb hole at its upper right in front of two pearl pins with two red stripes around each neck")
def _(g):
    pin(g, 30, 52, 1.1)
    pin(g, 58, 42, 1.0)
    P(g, circ(86, 86, 34), "purple", bbox=(52, 52, 120, 120), gloss=True, crown=0.7)
    # turned away and grouped to one side: two level holes over a third made a face
    for x, y, rx, ry, a in ((96, 64, 3.9, 3.3, 35), (106, 73, 3.9, 3.1, 48), (89, 79, 4.4, 4.2, 40)):
        I(g, Shape().fill(ell(x, y, rx, ry)).tf(R(a, x, y)), "#2D1236")


def stick(p0, p1):
    """Point s along the axis from p0 to p1 and t across it."""
    n = math.dist(p0, p1)
    ux, uy = (p1[0] - p0[0]) / n, (p1[1] - p0[1]) / n
    return lambda s, t: (p0[0] + ux * s + uy * t, p0[1] + uy * s - ux * t)


def tape(at, end, hw):
    """Grip tape: round over the butt of the stick, cut straight across at the other end."""
    return rpoly([at(-hw, -hw), at(-hw, hw), at(end, hw), at(end, -hw)], [hw, hw, 1, 1])


def wraps(g, part, at, hw, steps, color, op):
    for s in steps:
        (x0, y0), (x1, y1) = at(s - 1, -hw - 3), at(s + 4.5, hw + 3)
        I(g, f"M {f(x0)} {f(y0)} L {f(x1)} {f(y1)}", color, w=1.8, op=op, clip=part)


@sym("1f3cf", "a wooden cricket bat with a long straight-grained blade with square shoulders and a flat toe, a handle spliced into it in a V and a wrapped red grip, beside a red leather ball with a double white stitched seam")
def _(g):
    g.xf = R(40, 64, 64)
    grip = rr(57, -2, 14, 36, 5)
    blade = rpoly([(50, 34), (57, 29), (71, 29), (78, 34), (78, 124), (64, 126.5), (50, 124)], [4, 3, 3, 4, 3.5, 10, 3.5])
    P(g, grip, "red", sh=True)
    wraps(g, grip, stick((64, 0), (64, 1)), 7, (4, 11, 18, 25), RAMPS["red"]["deep"], 0.38)
    P(g, blade, "sand", sh=True, gloss=True)
    I(g, "M 55 20 V 130 M 64 55 V 130 M 73 20 V 130", RAMPS["sand"]["deep"], w=1.2, op=0.35, clip=blade)
    I(g, "M 57 28 H 71 L 64 56 Z", RAMPS["wood"]["core"], op=0.7, clip=blade)
    g.xf = None
    leather = circ(98, 99, 19)
    P(g, leather, "red", bbox=(79, 80, 117, 118))
    I(g, "M 91 78 C 99 90 99 108 91 120 M 97 78 C 105 90 105 108 97 120", "#FFFFFF", w=2, clip=leather)
    for t in (0.2, 0.4, 0.6, 0.8):
        x, y = bez((91, 78), (99, 90), (99, 108), (91, 120), t)
        I(g, f"M {f(x)} {f(y)} L {f(x + 6)} {f(y)}", "#FFFFFF", w=1.6)


@sym("1f3d1", "field hockey: a blue hockey stick ending in a rounded J hook with the toe turned up, wrapped pearl grip tape aligned along the shaft and a pearl ball resting beside it")
def _(g):
    # the curve leaves the shaft on its own tangent and turns the toe back up
    L(g, "M 102 12 L 59 91.5 C 52 104.4 44 112 33 111 C 21 110 16 99 21 87", 13, "blue", sh=True, bbox=(10, 6, 110, 120), flat=False)
    at = stick((102, 12), (59, 91.5))
    grip = tape(at, 35.4, 7.2)
    P(g, grip, "pearl", hem=True, sh=False)
    wraps(g, grip, at, 7.2, (1.5, 11.5, 21.5), "#A7B2DB", 0.85)
    P(g, circ(98, 108, 11), "pearl", hem=True, bbox=(87, 97, 109, 119), gloss=True)


@sym("1f3d2", "ice hockey: a wooden hockey stick with lengthwise grain, pearl tape wound around the blade and grip, and a flat black puck in front")
def _(g):
    L(g, "M 100 10 L 60 88 Q 55 98 44 98 H 18", 12, "wood", sh=True, bbox=(12, 4, 106, 104))
    # both grain lines run from tape to tape
    I(g, "M 101.1 10.6 L 61.1 88.6 Q 55.5 99.2 44 99.2 H 30 M 97.3 8.6 L 57.3 86.6 Q 53.2 95 44 95 H 30", RAMPS["wood"]["deep"], w=1, op=0.3)
    bound = rr(19, 91.7, 24, 12.6, 1)
    P(g, bound, "pearl", hem=True, sh=False)
    I(g, "M 26 88 L 23 108 M 32 88 L 29 108 M 38 88 L 35 108", "#A7B2DB", w=1.8, op=0.85, clip=bound)
    P(g, tape(stick((100, 10), (60, 88)), 23.5, 6.3), "pearl", hem=True, sh=False)
    puck = f"M 70 102 V 111 {arc(94, 111, 24, 180, 0, ry=7, move=False)} V 102 Z"
    P(g, puck, "plum", sh=True, bbox=(70, 96, 118, 118))
    P(g, ell(94, 102, 24, 7), "slate", sh=False)
    dark_rim(g, Shape().fill(puck).fill(ell(94, 102, 24, 7)), op=0.5, k=(1.2, 1.8))


@sym("1f3d3", "ping pong: a red round paddle with a rubber face, a wooden handle with lengthwise grain and a pearl ball near it")
def _(g):
    g.xf = R(40, 64, 64)
    handle = rr(56, 66, 16, 50, 6)
    P(g, handle, "wood", sh=True)
    I(g, "M 60.4 70 V 120 M 66 70 V 120", RAMPS["wood"]["deep"], w=1, op=0.3, clip=handle)
    P(g, circ(64, 44, 38), "red", bbox=(26, 6, 102, 82), gloss=True)
    I(g, Shape().ring(64, 44, 32, 2), "#FFB58A", op=0.6)
    g.xf = None
    P(g, circ(98, 98, 14), "pearl", hem=True, bbox=(84, 84, 112, 112), gloss=True)


@sym("1f94a", "boxing glove: a red boxing glove with a big rounded fist, a thumb rising from the wrist and folded up against its side, a seam around the fist and a pearl cuff with crossed laces")
def _(g):
    fist = "M 42 100 C 36 84 29 70 29 46 C 29 20 48 6 74 6 C 102 6 118 24 117 50 C 116 72 102 84 97 100 Z"
    thumb = "M 45 100 C 32 90 18 78 18 61 C 18 50 25 43 35 43 C 47 43 52 54 53 66 C 55 78 62 85 71 92 C 73 97 69 100 65 100 Z"
    P(g, fist, "red", bbox=(29, 6, 117, 100), sh=True)
    I(g, "M 86 102 C 90 84 104 72 105 50 C 106 30 93 17 74 17 C 55 17 41 28 40 48", RAMPS["red"]["deep"], w=2, op=0.26, clip=fist)
    g.xf = T(3, -0.5)
    soft(g, thumb, "#7A0E2E", 0.55, 2.4, clip="M 39 100 C 33 84 26 70 26 46 C 26 20 45 6 71 6 C 99 6 115 24 114 50 C 113 72 99 84 94 100 Z")
    g.xf = None
    P(g, thumb, "red", bbox=(18, 36, 86, 104), sh=False)
    P(g, rr(37, 95, 64, 26, 8), "pearl", hem=True, sh=True, shadow=RAMPS["red"]["deep"])
    # Joined crossings: two separate X marks read as a pair of eyes.
    I(g, "M 48 102.5 L 62 113.5 L 76 102.5 L 90 113.5 M 48 113.5 L 62 102.5 L 76 113.5 L 90 102.5", "#A7B2DB", w=2.6)


@sym("1f94b", "martial arts uniform: a white karate jacket with a wide collar band wrapped left over right and wide sleeves with stitched hems, tied with a knotted plum black belt")
def _(g):
    body = rpoly([(44, 10), (84, 10), (114, 25), (122, 86), (99, 91), (94, 56), (95, 114), (33, 114), (34, 56), (29, 91), (6, 86), (14, 25)],
                 [3, 3, 9, 5, 5, 2, 5, 5, 2, 5, 5, 9])
    P(g, body, "pearl", hem=True, bbox=(6, 10, 122, 114), gloss=True)
    P(g, "M 46 10 H 82 L 66 46 Z", "storm", sh=False, clip=body)
    band = dict(RAMPS["pearl"], deep="#A7B2DB")
    for d in ("M 83 9 L 53 77", "M 45 9 L 77 77"):
        I(g, d, "#A7B2DB", w=12, clip=body)
        L(g, d, 9, band, sh=False, clip=body)
    I(g, "M 74 88 L 81.2 118", "#A7B2DB", w=2.4, clip=body)
    I(g, "M 3 79.5 L 31.5 85.7 M 125 79.5 L 96.5 85.7", "#A7B2DB", w=1.8, op=0.8, clip=body)
    P(g, rr(31, 75, 66, 12, 4), "plum", sh=True)
    P(g, rpoly([(57, 82), (66, 82), (59, 112), (49, 110)], 2.5), "plum", sh=True)
    P(g, rpoly([(62, 82), (71, 82), (79, 108), (70, 111)], 2.5), "plum", sh=True)
    P(g, rr(56, 73, 16, 16, 5), "plum", sh=True, gloss=True)


@sym("1f945", "goal net: a wide football goal with thick pearl posts and crossbar standing on grass, a periwinkle net with white mesh running back to a rear panel")
def _(g):
    back = dict(highlight="#C3CEF7", core="#A9B6EE", falloff="#93A2E2", deep="#6C7BC6", bounce="#8FD8B8")
    side = dict(highlight="#93A2E2", core="#7B8AD2", falloff="#6C7BC6", deep="#4A4F94", bounce="#8FD8B8")
    P(g, Shape().fill(rr(4, 94, 120, 18, 9)).fill(poly_d([(10, 103), (28, 91), (100, 91), (118, 103)])), "green", sh=True, bbox=(4, 91, 124, 112))
    outer = poly_d([(10, 36), (118, 36), (118, 103), (100, 92), (28, 92), (10, 103)])
    P(g, outer, side, sh=False, flat=True)
    panel = poly_d([(28, 49), (100, 49), (100, 92), (28, 92)])
    P(g, panel, back, sh=False, flat=True)
    # diamond mesh: a square grid read as a window
    mesh = Shape()
    for k in range(-2, 6):
        x = 28 + k * 18
        mesh.stroke(f"M {x} 49 L {x + 43} 92", 2.2)
        mesh.stroke(f"M {x + 43} 49 L {x} 92", 2.2)
    I(g, mesh, "#FFFFFF", op=0.95, clip=panel)
    edges = "M 10 36 L 28 49 H 100 L 118 36 M 10 103 L 28 92 V 49 M 118 103 L 100 92 V 49 M 10 58 L 28 71 M 10 80 L 28 92 M 118 58 L 100 71 M 118 80 L 100 92 M 46 36 L 55 49 M 82 36 L 73 49"
    I(g, edges, "#FFFFFF", w=2.4, op=0.95, clip=outer)
    frame = f"M 5 101 V 36 {arc(11, 36, 6, 180, 270, move=False)} H 117 {arc(117, 36, 6, 270, 360, move=False)} V 101 {arc(117, 101, 6, 0, 180, move=False)} V 42 H 17 V 101 {arc(11, 101, 6, 0, 180, move=False)} Z"
    P(g, frame, "pearl", hem=True, sh=True, bbox=(5, 30, 123, 107), shadow=RAMPS["green"]["deep"])


@sym("26f3", "flag in hole: a red triangular flag with a stitched hoist on a steel pole standing in a dark golf hole on a green mound with a pearl golf ball beside it")
def _(g):
    P(g, ell(64, 104, 56, 14), "green", bbox=(8, 90, 120, 118))
    P(g, ell(64, 102, 12, 4), "plum", sh=False, flat=True)
    pole = dict(RAMPS["steel"], highlight="#D4DDF2", core="#92A0C4", falloff="#6E7AA8", deep="#4A5480")
    flag = rpoly([(64.2, 10.3), (116, 30), (64.2, 50.7)], [0, 3.5, 0])
    P(g, flag, "red", sh=True, gloss=True, bbox=(66, 11, 116, 50))
    I(g, "M 73 5 V 56", RAMPS["red"]["deep"], w=1.8, op=0.35, clip=flag)
    P(g, rr(60.5, 9, 7, 95, 3.5), pole, sh=True)
    P(g, circ(96, 102, 7), "pearl", hem=True, sh=True, shadow=RAMPS["green"]["deep"])


@sym("26f8", "ice skate: a pearl boot in left-facing side view with blue laces on a stitched panel, a heel seam, a blue cuff, a dark sole, twin stanchions and a steel blade curling upward at the front")
def _(g):
    boot = "M 22 94 C 10 92 12 70 28 68 C 42 66 56 60 62 50 V 10 H 104 V 86 Q 104 94 96 94 Z"
    P(g, boot, "pearl", hem=True, bbox=(10, 10, 104, 94), gloss=True)
    I(g, "M 87 16 V 44 C 87 62 75 77 60 77 C 50 77 44 71 42 62 M 82 92 C 82 78 92 70 108 69", "#A7B2DB", w=1.8, op=0.7, clip=boot)
    P(g, rr(58, 6, 50, 14, 6), "blue", sh=True)
    I(g, "M 58 30 H 80 M 58 41 H 80 M 56 52 L 77 55 M 46 60 L 60 69", "#2B62F0", w=3.4, clip=boot)
    P(g, rr(30, 92, 11, 17, 2), "storm", hem=True, sh=False)
    P(g, rr(82, 92, 12, 17, 2), "storm", hem=True, sh=False)
    P(g, rr(14, 88, 92, 9, 4.5), "slate", sh=True)
    L(g, "M 110 110 H 26 Q 12 110 9 97", 6.5, "steel", hem=True, sh=True)


def cross_band(p0, p1, p2, t, w, h):
    """Band of length h across a w-wide stroke along a quadratic, cut flush with both edges."""
    x, y = ((1 - t) ** 2 * a + 2 * t * (1 - t) * b + t * t * c for a, b, c in zip(p0, p1, p2))
    dx, dy = ((1 - t) * (b - a) + t * (c - b) for a, b, c in zip(p0, p1, p2))
    n = math.hypot(dx, dy)
    ux, uy = dx / n * h / 2, dy / n * h / 2
    vx, vy = -dy / n * w / 2, dx / n * w / 2
    return poly_d([(x - ux - vx, y - uy - vy), (x + ux - vx, y + uy - vy), (x + ux + vx, y + uy + vy), (x - ux + vx, y - uy + vy)])


@sym("1f3a3", "fishing pole: a wooden rod with a steel reel, its tip bent over by an orange fish that hangs head up from a taut line, with a steel hook in its lip, a gill line, red fins and a forked tail")
def _(g):
    cx, top, ln, w = 94, 42, 58, 36
    segs = [((15, 112), (31, 84), (45, 58), (60, 36)), ((60, 36), (72, 19), (84, 10), (cx, 16))]
    rod = tube_outline_d(segs, [(0, 9), (.2, 8), (1, 3.8)])
    P(g, Shape().fill(rod).disc(15, 112, 4.5).disc(cx, 16, 1.9), "wood", bbox=(10, 10, 100, 116))
    for t in (.34, .72):
        x, y = bez(*segs[0], t)
        I(g, f"M {f(x + 7.6)} {f(y + 4.7)} L {f(x - 7.6)} {f(y - 4.7)}", RAMPS["wood"]["deep"], w=3, op=0.6, clip=rod)
    P(g, circ(39, 88, 11), "steel")
    P(g, circ(39, 88, 4.5), "slate", sh=False, flat=True)
    L(g, "M 39 88 L 28 99", 3.2, "steel")
    P(g, circ(27, 100, 4.4), "red")
    at = lambda *ps: " ".join(f"{f(cx + x * w)} {f(top + y * ln)}" for x, y in ps)
    b = top + ln
    P(g, f"M {cx - 3} {b - 6} C {cx - 6} {b + 3} {cx - 17} {b + 7} {cx - 18} {b + 16} C {cx - 12} {b + 18} {cx - 5} {b + 14} {cx} {b + 10} "
         f"C {cx + 5} {b + 14} {cx + 12} {b + 18} {cx + 18} {b + 16} C {cx + 17} {b + 7} {cx + 6} {b + 3} {cx + 3} {b - 6} Z", "red", flat=True, r=1.6)
    P(g, f"M {at((.3, .22))} C {at((.62, .28), (.86, .44), (.8, .62))} C {at((.66, .62), (.5, .68), (.2, .8))} Z", "red", flat=True, r=2.4)
    P(g, f"M {at((-.3, .6))} C {at((-.6, .62), (-.78, .76), (-.7, .86))} C {at((-.5, .84), (-.3, .82), (0, .86))} Z", "red", flat=True, r=2.4)
    body = (f"M {cx - 1} {top} C {cx + 5} {top} {at((.5, .2), (.5, .44))} C {at((.5, .72), (.14, .84), (.11, .97))} Q {at((0, 1.08), (-.11, .97))} "
            f"C {at((-.14, .84), (-.5, .72), (-.5, .44))} C {at((-.5, .2))} {cx - 7} {top} {cx - 1} {top} Z")
    P(g, body, "orange", bbox=(cx - w / 2, top, cx + w / 2, b))
    I(g, f"M {at((-.6, .5))} Q {at((.1, .6), (.6, .4))}", "#C8451E", w=2.2, op=0.55, clip=body)
    I(g, f"M {cx - 14} {top + 2} Q {cx - 4} {top + 10} {cx + 1} {top + 7}", "#7A1E2E", w=2.6, clip=body)
    ex, ey = cx - 7.2, top + 19
    I(g, circ(ex, ey, 4), INKC)
    I(g, circ(ex - 1.2, ey - 1.4, 1.3), "#FFFFFF")
    I(g, f"M {cx} 16 V {top - 6}", "#7E8DBC", w=2.8)
    L(g, f"M {cx} {top - 9} V {top + 4} C {cx} {top + 9} {cx - 9} {top + 9} {cx - 9} {top + 1}", 2.8, "steel", sh=False)


@sym("1f93f", "diving mask: a blue-framed scuba mask with a big sky-glass lens, a plum strap and an orange snorkel tube with a ribbed bend and a mouthpiece along its side")
def _(g):
    P(g, rr(4, 48, 108, 18, 6), "slate", sh=False, flat=True)
    P(g, "M 12 44 Q 12 34 22 34 H 98 Q 108 34 108 44 V 74 Q 108 96 87 96 H 78 Q 71 96 67 84 H 53 Q 49 96 42 96 H 33 Q 12 96 12 74 Z", "blue", bbox=(12, 34, 108, 96), gloss=True)
    lens = "M 22 56 Q 22 47 31 47 H 89 Q 98 47 98 56 V 72 Q 98 86 85 86 H 80 Q 75 86 73 76 H 47 Q 45 86 40 86 H 35 Q 22 86 22 72 Z"
    I(g, lens, RAMPS["blue"]["deep"], w=3.6, op=0.35)
    P(g, lens, "glass", sh=False, crown=0.8)
    HL(g, "M 31 56 H 54", 3.4, 0.8)
    L(g, "M 88 109 H 100 Q 114 109 114 94 V 12", 9, "orange", sh=True, bbox=(84, 8, 119, 114))
    for t in (0.14, 0.38, 0.62, 0.86):
        I(g, cross_band((100, 109), (114, 109), (114, 94), t, 9, 1.8), RAMPS["orange"]["deep"], op=0.45)
    P(g, rr(107.5, 6, 13, 13, 4), "red", sh=True)
    P(g, rr(80, 103, 11, 12, 4), "slate", sh=True)
    P(g, rr(107, 51, 14, 9, 3), "slate", sh=True)


@sym("1f3bd", "running shirt: a blue sleeveless athletic vest with wide armholes, a sky edge trim and a bold white number on the chest")
def _(g):
    d = ("M 36 8 H 47 Q 50 8 51 11 C 55 28 73 28 77 11 Q 78 8 81 8 H 92 Q 95 8 94 12 C 91 32 98 46 100 62 L 97 111 Q 96.5 117 90 117 "
         "H 38 Q 31.5 117 31 111 L 28 62 C 30 46 37 32 34 12 Q 33 8 36 8 Z")
    # The trim lies beside the blue cloth and laps 1.5px under it, so no blue shows outside the pale edge (spec 12.10).
    def inset(pts, w):
        return [(x - (y1 - y0) / math.dist((x0, y0), (x1, y1)) * w, y + (x1 - x0) / math.dist((x0, y0), (x1, y1)) * w)
                for (x, y), (x0, y0), (x1, y1) in zip(pts, pts[:1] + pts, pts[1:] + pts[-1:])]

    def mirror(pts):
        return [(128 - x, y) for x, y in pts]

    arm = [(33.1, 6)] + [bez((34, 12), (37, 32), (30, 46), (28, 62), i / 24) for i in range(25)]
    neck = [(49.8, 6)] + [bez((51, 11), (55, 28), (73, 28), (77, 11), i / 32) for i in range(33)] + [(78.2, 6)]
    left = arm + inset(arm, -5)[::-1]
    for edge in (left, mirror(left), neck + inset(neck, 5)[::-1]):
        I(g, poly_d(edge), "#BFE9FF", clip=d)
    seam = inset(arm, -3.6)
    cloth = "L ".join(f"{f(x)} {f(y)} " for x, y in inset(neck, 3.6) + mirror(seam))
    cloth = f"M {cloth}L 100 62 L 97 111 Q 96.5 117 90 117 H 38 Q 31.5 117 31 111 L 28 62 L " + "L ".join(f"{f(x)} {f(y)} " for x, y in seam[::-1]) + "Z"
    P(g, cloth, "blue", bbox=(28, 8, 100, 117), sh=False, clip=d)
    I(g, "M 30 110 H 98", "#BFE9FF", w=3, op=0.7, clip=d)
    I(g, Shape().glyphs("1", 64, 72, 30, grow=2.6), "#FFFFFF")


@sym("1f3bf", "skis: a red ski and a blue ski with narrow waists and pointed upturned tips crossed in an X, with two steel poles with plum grips and round baskets")
def _(g):
    # Poles stay outside the skis so their baskets show; hidden baskets made the poles read as loose sticks.
    shaft = dict(highlight="#E6ECFA", core="#A9B5D6", falloff="#6F7DAE", deep="#4A5480", bounce="#9FAEDC", metal=True)
    for a, cx in ((-9, 21), (9, 107)):
        g.xf = R(a, cx, 64)
        P(g, rr(cx - 2.5, 12, 5, 104, 2.5), shaft, sh=True)
        P(g, rr(cx - 4.5, 8, 9, 22, 4), "plum", sh=False)
        P(g, ell(cx, 103, 8, 3), "slate", sh=False, flat=True)
        g.xf = None
    ski = "M 55 22 C 55 8 61 -2 64 -2 C 67 -2 73 8 73 22 C 73 44 69 52 70 72 C 71 92 74 104 73 116 Q 72 122 64 122 Q 56 122 55 116 C 54 104 57 92 58 72 C 59 52 55 44 55 22 Z"
    for a, ramp, under in ((-29, "red", RAMPS["steel"]["deep"]), (29, "blue", RAMPS["blue"]["deep"])):
        g.xf = R(a, 64, 62)
        P(g, ski, ramp, sh=True, gloss=False, bbox=(54, -2, 74, 122), shadow=under)
        I(g, "M 50 21 Q 64 27 78 21", RAMPS[ramp]["deep"], w=2.4, op=0.5, clip=ski)
        I(g, "M 50 33 H 78 M 50 112 H 78", "#FFFFFF", w=3.4, op=0.9, clip=ski)
        # well below the crossing: side by side there, the two bindings read as sunglasses
        P(g, rr(57, 86, 14, 18, 4), "slate", sh=True)
        P(g, rr(59, 90, 10, 4, 2), "steel", sh=False, flat=True)
        g.xf = None


@sym("1f6f7", "sled: a low wooden sled seen from the side and a little above, with a deck of three slats on short struts, two steel runners that curl up at the front, a wooden bar joining the curls and a slack red pull rope tied to it that hangs in front")
def _(g):
    far = dict(highlight="#D4DDF2", core="#92A0C4", falloff="#6E7AA8", deep="#4A5480", bounce="#B8C8F5", metal=True)
    near = dict(highlight="#FFFFFF", core="#B8C3E6", falloff="#7F8DB8", deep="#4A5480", bounce="#B8C8F5", metal=True)
    dark = dict(highlight="#D9A062", core="#AE6B38", falloff="#8A4E2C", deep="#5A2E1E", bounce="#C9704E")
    runner = "M 104 106 H 34 C 16 106 8 92 10 78 C 11 68 24 65 27 75"
    dx, dy = 17, -23   # the far side of the sled lies this much up and right of the near side
    g.xf = T(dx, dy)
    L(g, runner, 6.5, far, sh=False)
    g.xf = None
    L(g, "M 14 69 L 31 46", 6, dark)
    for x in (37, 81):
        P(g, rr(x, 80, 9, 25, 2.5), "wood", sh=False)
    L(g, runner, 7.5, near)
    at = lambda x, u, d=0: (x + dx * u, 80 + dy * u + d)
    # one dark board carries the slats: it is their thickness at the front and right, and shows in the gaps
    P(g, rpoly([at(25, 1), at(105, 1), at(105, 1, 5), at(105, 0, 5), at(25, 0, 5), at(25, 0)], [2.5, 2, 2, 2.5, 2.5, 1]), dark, flat=True)
    for a, b in ((1, .71), (.62, .38), (.29, 0)):
        P(g, rpoly([at(25, a), at(105, a), at(105, b), at(25, b)], 1.6), "wood", sh=False, flat=True)
    L(g, "M 31 46 C 17 50 0 62 -4 80 C -7 97 5 99 14 69", 2.6, "red", flat=True)
    g.place = mm(T(11.8, 4), S(0.9, 0.9))


@sym("1f94c", "curling stone: a wide flat polished granite stone with fine light and dark flecks, a pale running band and a red gooseneck handle that rises from the middle and bends over to a grip")
def _(g):
    stone = "M 6 86 C 6 67 30 59 64 59 C 98 59 122 67 122 86 V 91 C 122 108 100 116 64 116 C 28 116 6 108 6 91 Z"
    P(g, stone, "rock", bbox=(6, 59, 122, 116))
    I(g, "M 0 83 Q 64 101 128 83 V 95 Q 64 113 0 95 Z", "#DDE3F3", clip=stone)
    flecks = ((68, 80, 1.1), (15, 82, 1.1), (112, 80, 1.5), (89, 108, 1.2), (44, 110, 1.1), (41, 82, 1.3), (93, 66, 1.3), (67, 112, 1.7), (88, 87, 1.3),
              (20, 103, 1.3), (104, 104, 1.7), (55, 88, 1.5), (24, 70, 1.3), (31, 108, 1.3), (28, 82, 1.2), (100, 77, 1.1), (79, 79, 1.3), (48, 78, 1.4),
              (78, 107, 1.1), (98, 86, 1.3), (74, 87, 1.1), (53, 109, 1.4), (33, 74, 1.2), (109, 72, 1.5), (88, 76, 1.5), (57, 80, 1.3))
    for i, (x, y, r_) in enumerate(flecks):
        I(g, Shape().disc(x, y, r_), "#C4BDE0" if i % 2 else "#54497A", op=0.8)
    P(g, ell(58, 66, 25, 7.5), "slate", sh=False)
    L(g, "M 54 58 V 44 C 54 30 64 27 78 27 H 98", 15, "red", sh=True, bbox=(46, 18, 106, 68))
    P(g, rr(43, 59, 22, 8, 4), "red", sh=True, shadow=RAMPS["slate"]["deep"])


# ----------------------------------------------------------------- awards
def raised_star(g, cx, cy, Ro):
    # Pale fill over a bronze rim: a gold star on gold vanished below 48px.
    I(g, star_d(cx, cy + 1, Ro + 2.4, 0.5, 5, 3), "#A64E29", op=0.75)
    P(g, star_d(cx, cy, Ro, 0.5, 5, 2.5), dict(highlight="#FFFFFF", core="#FFF8CF", falloff="#FFE07A", deep="#E2A93A", bounce="#FFC98A"), sh=False, flat=True)


def ribbon_medal(g, ramp, text=None, star=False, military=False):
    if military:
        P(g, rr(40, 4, 48, 34, 3), "red", sh=True)
        for x in (50, 74):
            P(g, rr(x, 4, 8, 34, 0), "pearl", sh=False, flat=True)
        P(g, rr(55, 38, 18, 16, 4), "gold", sh=True)
        P(g, rr(36, 34, 56, 10, 3), "gold", sh=True)
    else:
        for x, dx, cloth in ((34, 20, "red"), (66, -20, "blue")):
            band = poly_d([(x, 4), (x + 28, 4), (x + 28 + dx, 52), (x + dx, 52)])
            P(g, band, cloth, sh=True)
            I(g, f"M {x + 4} 4 L {x + 4 + dx} 52 M {x + 24} 4 L {x + 24 + dx} 52", RAMPS[cloth]["deep"], w=1.6, op=0.35, clip=band)
    P(g, circ(64, 82, 36), ramp, bbox=(28, 46, 100, 118), gloss=True, crown=0.7)
    I(g, Shape().ring(64, 82, 28, 3), "#FFFFFF", op=0.45)
    if text:
        I(g, Shape().glyphs(text, 64, 82, 30, grow=2.4), {"gold": "#A64E29", "silver": "#5C678F", "bronze": "#6E3420"}[ramp])
    if star:
        raised_star(g, 64, 83, 20)


sym("1f396", "military medal: a red-and-pearl striped ribbon bar with a gold clasp above a round gold medal with a raised star")(lambda g: ribbon_medal(g, "gold", star=True, military=True))
sym("1f3c5", "sports medal: a red and blue crossed ribbon above a round gold medal with a raised star")(lambda g: ribbon_medal(g, "gold", star=True))
sym("1f947", "a red and blue ribbon above a glossy gold medal with the number 1")(lambda g: ribbon_medal(g, "gold", "1"))
sym("1f948", "a red and blue ribbon above a glossy silver medal with the number 2")(lambda g: ribbon_medal(g, "silver", "2"))
sym("1f949", "a red and blue ribbon above a bronze medal with the number 3")(lambda g: ribbon_medal(g, "bronze", "3"))


@sym("1f3c6", "trophy: a glossy gold cup with a rolled rim, two curved handles, a raised pale star emblem, a short stem and a dark plum base block with a gold plate")
def _(g):
    for sgn in (-1, 1):
        L(g, f"M {64 + sgn * 32} 26 C {64 + sgn * 64} 20 {64 + sgn * 62} 64 {64 + sgn * 24} 66", 8, "gold", sh=True, flat=False)
    P(g, "M 27 12 H 101 C 102 56 90 82 64 86 C 38 82 26 56 27 12 Z", "gold", bbox=(26, 12, 102, 86), gloss=True, crown=0.7)
    P(g, rr(54, 82, 20, 22, 4), "gold", sh=True)
    P(g, rr(34, 100, 60, 10, 4), "gold", sh=True)
    P(g, rr(30, 108, 68, 12, 4), "plum", sh=True)
    P(g, rr(51, 111, 26, 6, 1.6), "gold", sh=False, flat=True)
    P(g, rr(22, 8, 84, 10, 5), "gold", sh=True)
    raised_star(g, 64, 48, 18)
    HL(g, "M 37 26 C 38 46 45 62 52 71", 4.4, 0.7)
