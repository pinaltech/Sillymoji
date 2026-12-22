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
        cx, cy = arc_pt(64, 64, 52, a)
        I(g, pent(cx, cy, 17, a + 180), INKC, clip=BALL)
    I(g, pent(64, 64, 18, -90), INKC)
    HL(g, arc(64, 64, 46, 200, 250), 4, 0.6)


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
    HL(g, arc(64, 64, 46, 200, 250), 4, 0.6)


@sym("1f94e", "softball: an optic-yellow sphere with two curved red-stitched seams")
def _(g):
    ball(g, "yellow")   # yellow, so it no longer reads as the green tennis ball next to it
    stitches(g, [(26, 18), (52, 42), (52, 86), (26, 110)], "#E53650", n=8, clip=BALL)
    stitches(g, [(102, 18), (76, 42), (76, 86), (102, 110)], "#E53650", n=8, clip=BALL)


@sym("1f3c0", "basketball: an orange sphere with a vertical and a horizontal plum seam and two curved side seams")
def _(g):
    ball(g, "orange")
    for d in ("M 64 8 V 120", "M 8 64 H 120", "M 22 18 C 50 40 50 88 22 110", "M 106 18 C 78 40 78 88 106 110"):
        I(g, d, "#54222D", w=4.2, clip=BALL, op=0.9)
    HL(g, arc(64, 64, 46, 205, 250), 4, 0.5)


def oval_ball(g, rot, ramp, rx=56, ry=34):
    g.xf = R(rot, 64, 64)
    P(g, ell(64, 64, rx, ry), ramp, bbox=(64 - rx, 64 - ry, 64 + rx, 64 + ry), gloss=True)


@sym("1f3c8", "american football: a brown pointed-oval ball tilted diagonally with two pearl bands near the ends and a row of pearl laces in the middle")
def _(g):
    g.xf = R(-35, 64, 64)
    d = "M 7 61.5 C 43 25 85 25 121 61.5 Q 123 64 121 66.5 C 85 103 43 103 7 66.5 Q 5 64 7 61.5 Z"
    P(g, d, "brown", bbox=(6, 32, 122, 96), gloss=True)
    I(g, "M 34 26 Q 26 64 34 102 M 94 26 Q 102 64 94 102", "#FFFFFF", w=5, op=0.95, clip=d)
    I(g, "M 46 64 H 82", "#FFFFFF", w=3.4)
    for x in (52, 60, 68, 76):
        I(g, f"M {x} 56 V 72", "#FFFFFF", w=3)
    g.xf = None


@sym("1f3c9", "rugby ball: a rounded brown-orange oval ball tilted diagonally with pearl stripes across it and a pearl lace seam")
def _(g):
    g.xf = R(-35, 64, 64)
    d = "M 7 64 C 7 44 32 28 64 28 C 96 28 121 44 121 64 C 121 84 96 100 64 100 C 32 100 7 84 7 64 Z"
    P(g, d, "orange", bbox=(7, 28, 121, 100), gloss=True)
    I(g, "M 32 24 Q 22 64 32 104 M 47 24 Q 39 64 47 104 M 81 24 Q 89 64 81 104 M 96 24 Q 106 64 96 104", "#FFFFFF", w=4, op=0.9, clip=d)
    I(g, "M 53 64 H 75", "#FFFFFF", w=3)
    g.xf = None


@sym("1f3be", "tennis ball: a bright lime sphere with two curved pearl seams bulging toward the centre")
def _(g):
    ball(g, "lime")
    I(g, "M 22 16 C 56 42 56 86 22 112", "#FFFFFF", w=6, op=0.95, clip=BALL)
    I(g, "M 106 16 C 72 42 72 86 106 112", "#FFFFFF", w=6, op=0.95, clip=BALL)
    HL(g, arc(64, 64, 46, 200, 250), 4, 0.6)


@sym("1f94f", "flying disc: a blue frisbee seen at a slant with a raised rim, a lighter inner ring and a pearl star-ring marking")
def _(g):
    g.xf = R(-14, 64, 64)
    hull = f"{arc(64, 62, 54, 180, 360, ry=23)} L 118 70 {arc(64, 70, 54, 0, 180, ry=23, move=False)} Z"
    P(g, hull, "blue", bbox=(10, 39, 118, 93))
    P(g, ell(64, 62, 54, 23), dict(RAMPS["blue"], falloff=RAMPS["blue"]["core"]), sh=False, gloss=True)
    P(g, ell(64, 62, 39, 15), "teal", sh=False, flat=True)
    I(g, Shape().stroke(ell(64, 62, 25, 8.5), 2.4), "#FFFFFF", op=0.9)
    g.xf = None


def pin(g, x, y, s=1.0):
    d = (f"M {x} {y - 40 * s} C {x + 8 * s} {y - 40 * s} {x + 9 * s} {y - 24 * s} {x + 6 * s} {y - 16 * s} C {x + 3 * s} {y - 8 * s} {x + 14 * s} {y + 6 * s} {x + 14 * s} {y + 24 * s} "
         f"C {x + 14 * s} {y + 36 * s} {x + 8 * s} {y + 40 * s} {x} {y + 40 * s} C {x - 8 * s} {y + 40 * s} {x - 14 * s} {y + 36 * s} {x - 14 * s} {y + 24 * s} "
         f"C {x - 14 * s} {y + 6 * s} {x - 3 * s} {y - 8 * s} {x - 6 * s} {y - 16 * s} C {x - 9 * s} {y - 24 * s} {x - 8 * s} {y - 40 * s} {x} {y - 40 * s} Z")
    P(g, d, "pearl", hem=True, bbox=(x - 14 * s, y - 40 * s, x + 14 * s, y + 40 * s), gloss=True)
    P(g, rr(x - 8 * s, y - 12 * s, 16 * s, 5 * s, 2 * s), "red", sh=False, flat=True)


@sym("1f3b3", "bowling: a glossy purple bowling ball with three finger holes in front of two pearl pins with red neck stripes")
def _(g):
    pin(g, 30, 52, 1.1)
    pin(g, 58, 42, 1.0)
    P(g, circ(86, 86, 34), "purple", bbox=(52, 52, 120, 120), gloss=True, crown=0.7)
    for x, y in ((78, 74), (92, 70), (86, 86)):
        I(g, Shape().disc(x, y, 3.6), "#2D1236")


@sym("1f3cf", "cricket: a wooden cricket bat with a pale blade and a red-wrapped handle crossed with a red leather ball with a pearl seam")
def _(g):
    g.xf = R(40, 64, 64)
    P(g, rr(56, 4, 16, 36, 5), "red", sh=True)
    P(g, rr(52, 34, 24, 86, 8), "sand", sh=True, gloss=True)
    I(g, "M 64 40 V 116", "#C98A55", w=2, op=0.6)
    g.xf = None
    P(g, circ(98, 98, 18), "red", bbox=(80, 80, 116, 116), gloss=True)
    I(g, "M 84 90 C 92 98 92 108 86 114", "#FFFFFF", w=2.2)


@sym("1f3d1", "field hockey: a blue curved hockey stick with a hooked head, wrapped pearl grip tape aligned along the shaft and a pearl ball resting beside it")
def _(g):
    L(g, "M 102 13 L 56 98 Q 50 112 34 112 H 18", 12, "blue", sh=True, bbox=(10, 6, 110, 120), flat=False)
    L(g, "M 102 13 L 86 43", 13.4, "pearl", hem=True, sh=False, flat=False)
    for t in (0.28, 0.56, 0.84):
        cx = 102 - 16 * t
        cy = 13 + 30 * t
        I(g, f"M {f(cx - 5.4)} {f(cy - 2.9)} L {f(cx + 5.4)} {f(cy + 2.9)}", "#A7B2DB", w=1.8, op=0.85)
    P(g, circ(98, 108, 11), "pearl", hem=True, bbox=(87, 97, 109, 119), gloss=True)


@sym("1f3d2", "ice hockey: a wooden hockey stick with pearl tape on the blade and grip and a flat black puck in front")
def _(g):
    L(g, "M 100 10 L 60 88 Q 55 98 44 98 H 18", 12, "wood", sh=True, bbox=(12, 4, 106, 104))
    L(g, "M 38 98 H 24", 12.6, "pearl", hem=True, sh=False)
    I(g, "M 27 93 L 25 103 M 33 93 L 31 103 M 39 93 L 37 103", "#A7B2DB", w=1.8, op=0.85)
    L(g, "M 100 10 L 91 27.5", 12.6, "pearl", hem=True, sh=False)
    puck = f"M 70 102 V 111 {arc(94, 111, 24, 180, 0, ry=7, move=False)} V 102 Z"
    P(g, puck, "plum", sh=True, bbox=(70, 96, 118, 118))
    P(g, ell(94, 102, 24, 7), "slate", sh=False)
    dark_rim(g, puck, op=0.5, k=(2, 2.4))


@sym("1f3d3", "ping pong: a red round paddle with a rubber face, a wooden handle and a pearl ball near it")
def _(g):
    g.xf = R(40, 64, 64)
    P(g, rr(56, 66, 16, 50, 6), "wood", sh=True)
    P(g, circ(64, 44, 38), "red", bbox=(26, 6, 102, 82), gloss=True)
    I(g, Shape().ring(64, 44, 32, 2), "#FFB58A", op=0.6)
    g.xf = None
    P(g, circ(98, 98, 14), "pearl", hem=True, bbox=(84, 84, 112, 112), gloss=True)


@sym("1f94a", "boxing glove: a glossy red boxing glove with a rounded fist, a thumb folded across the side and a pearl cuff band with lace lines")
def _(g):
    fist = "M 44 100 C 43 90 37 78 37 56 C 35 24 48 8 74 8 C 102 8 118 26 116 50 C 114 72 99 82 95 100 Z"
    P(g, fist, "red", bbox=(36, 8, 116, 100), gloss=True, crown=0.7)
    L(g, "M 27 51 C 27 66 42 76 62 73", 25, "red", sh=True, bbox=(14, 38, 78, 88))
    I(g, "M 39.5 52 C 41 58 50 62 62 60.5", "#9C1143", w=2.4, op=0.45)
    P(g, rr(39, 92, 61, 27, 8), "pearl", hem=True, sh=True)
    I(g, "M 53 99 L 67 112 M 67 99 L 53 112 M 74 99 L 88 112 M 88 99 L 74 112", "#A7B2DB", w=2.4)
    HL(g, "M 62 19 C 78 15 96 23 103 38", 4, 0.5)


@sym("1f94b", "martial arts uniform: a white karate jacket with a wide collar band wrapped left over right and wide sleeves, tied with a knotted plum black belt")
def _(g):
    body = rpoly([(44, 10), (84, 10), (114, 25), (122, 86), (99, 91), (94, 56), (95, 114), (33, 114), (34, 56), (29, 91), (6, 86), (14, 25)],
                 [3, 3, 9, 5, 5, 2, 5, 5, 2, 5, 5, 9])
    P(g, body, "pearl", hem=True, bbox=(6, 10, 122, 114), gloss=True)
    P(g, "M 46 10 H 82 L 66 46 Z", "storm", sh=False, clip=body)
    band = dict(RAMPS["pearl"], deep="#A7B2DB")
    for d in ("M 83 9 L 53 77", "M 45 9 L 77 77"):
        I(g, d, "#A7B2DB", w=12, clip=body)
        L(g, d, 9, band, sh=False, clip=body)
    I(g, "M 74 88 L 80 113", "#A7B2DB", w=2.4, clip=body)
    P(g, rr(31, 75, 66, 12, 4), "plum", sh=True)
    P(g, rpoly([(57, 82), (66, 82), (59, 112), (49, 110)], 2.5), "plum", sh=True)
    P(g, rpoly([(62, 82), (71, 82), (79, 108), (70, 111)], 2.5), "plum", sh=True)
    P(g, rr(56, 73, 16, 16, 5), "plum", sh=True, gloss=True)


@sym("1f945", "goal net: a pearl goal frame standing on grass with a deep periwinkle net behind it, its white mesh running back from the posts to a recessed rear panel")
def _(g):
    recess = dict(highlight="#C3CEF7", core="#93A2E2", falloff="#6C7BC6", deep="#4A4F94", bounce="#8FD8B8")
    P(g, rr(6, 100, 116, 16, 8), "green", sh=True)
    outer = poly_d([(14, 20), (114, 20), (114, 108), (14, 108)])
    P(g, outer, recess, sh=False, bbox=(14, 20, 114, 108), crown=0.3)
    P(g, poly_d([(14, 108), (30, 94), (98, 94), (114, 108)]), "green", sh=False, flat=True)
    mesh = Shape()
    for k in range(7):
        x = 30 + k * 68 / 6
        mesh.stroke(f"M {f(x)} 34 V 94", 1.9)
        mesh.stroke(f"M {f(x)} 34 L {f(14 + k * 100 / 6)} 20", 1.9)
    for k in range(6):
        y, yo = 34 + k * 12, 20 + k * 17.6
        mesh.stroke(f"M 14 {f(yo)} L 30 {f(y)} H 98 L 114 {f(yo)}", 1.9)
    I(g, mesh, "#FFFFFF", op=0.9, clip=outer)
    for d in (rr(8, 12, 112, 10, 5), rr(8, 12, 10, 98, 5), rr(110, 12, 10, 98, 5)):
        P(g, d, "pearl", hem=True, sh=True)
    P(g, rr(9.5, 13.5, 109, 7, 3.5), "pearl", sh=False)


@sym("26f3", "flag in hole: a red triangular flag on a pearl pole standing in a dark golf hole on a green mound with a pearl golf ball beside it")
def _(g):
    P(g, ell(64, 104, 56, 14), "green", bbox=(8, 90, 120, 118))
    P(g, ell(64, 102, 12, 4), "plum", sh=False, flat=True)
    P(g, rr(62, 14, 4, 90, 2), "pearl", hem=True, sh=True)
    P(g, rpoly([(66, 14), (110, 30), (66, 46)], 3), "red", sh=True, gloss=True)
    P(g, circ(96, 102, 7), "pearl", hem=True, sh=True)


@sym("26f8", "ice skate: a pearl boot in left-facing side view with blue laces, a cuff, a dark sole, twin stanchions and a steel blade curling upward at the front")
def _(g):
    boot = "M 22 94 C 10 92 12 70 28 68 C 42 66 56 60 62 50 V 10 H 104 V 86 Q 104 94 96 94 Z"
    P(g, boot, "pearl", hem=True, bbox=(10, 10, 104, 94), gloss=True)
    P(g, rr(58, 6, 50, 14, 6), "blue", sh=True)
    I(g, "M 58 30 H 80 M 58 41 H 80 M 56 52 L 77 55 M 46 60 L 60 69", "#2B62F0", w=3.4, clip=boot)
    P(g, rr(30, 92, 11, 17, 2), "storm", hem=True, sh=False)
    P(g, rr(82, 92, 12, 17, 2), "storm", hem=True, sh=False)
    P(g, rr(14, 88, 92, 9, 4.5), "slate", sh=True)
    L(g, "M 110 110 H 26 Q 12 110 9 97", 6.5, "steel", hem=True, sh=True)


@sym("1f3a3", "fishing pole: a wooden rod slanting up to the right with a steel reel, a fishing line dropping from the tip to a steel hook in the mouth of a glossy orange fish")
def _(g):
    L(g, "M 14 110 Q 56 54 96 14", 6.8, "wood", sh=True)
    P(g, circ(35, 88, 10), "steel", sh=True)
    P(g, circ(35, 88, 4), "slate", sh=False, flat=True)
    L(g, "M 35 88 L 25 98", 3, "steel", sh=True)
    P(g, circ(24, 99, 4), "red", sh=True)
    I(g, "M 96 14 C 103 32 100 44 97 56", "#92A0C4", w=2.0)
    P(g, rpoly([(96, 99), (82, 117), (96, 112), (110, 117)], 3), "red", sh=False)
    P(g, rpoly([(88, 82), (73, 92), (89, 99)], 3), "red", sh=False, flat=True)   # fin root hidden under the body
    P(g, "M 90 66 Q 96 62 102 66 C 113 76 112 94 96 105 C 80 94 79 76 90 66 Z", "orange", sh=True, bbox=(80, 62, 112, 105), gloss=True)
    I(g, ell(96, 68, 4.6, 2.8), "#7A1E2E")
    I(g, Shape().disc(89, 79, 3), INKC)
    I(g, Shape().disc(88.1, 78, 1), "#FFFFFF")
    L(g, "M 97 56 V 67", 3.2, "steel", sh=False)


@sym("1f93f", "diving mask: a blue-framed scuba mask with a big sky-glass lens, a plum strap and an orange snorkel tube with a mouthpiece along its side")
def _(g):
    P(g, rr(4, 48, 108, 18, 6), "slate", sh=False, flat=True)
    P(g, "M 12 44 Q 12 34 22 34 H 98 Q 108 34 108 44 V 74 Q 108 96 87 96 H 78 Q 71 96 67 84 H 53 Q 49 96 42 96 H 33 Q 12 96 12 74 Z", "blue", bbox=(12, 34, 108, 96), gloss=True)
    P(g, "M 22 56 Q 22 47 31 47 H 89 Q 98 47 98 56 V 72 Q 98 86 85 86 H 80 Q 75 86 73 76 H 47 Q 45 86 40 86 H 35 Q 22 86 22 72 Z", "glass", sh=False, crown=0.8)
    HL(g, "M 31 56 H 54", 3.4, 0.8)
    L(g, "M 88 109 H 100 Q 114 109 114 94 V 12", 9, "orange", sh=True, bbox=(84, 8, 119, 114))
    P(g, rr(107.5, 6, 13, 13, 4), "red", sh=True)
    P(g, rr(80, 103, 11, 12, 4), "slate", sh=True)
    P(g, rr(107, 51, 14, 9, 3), "slate", sh=True)


@sym("1f3bd", "running shirt: a blue sleeveless athletic vest with wide armholes, a sky edge trim and a bold white number on the chest")
def _(g):
    d = ("M 36 8 H 47 Q 50 8 51 11 C 55 28 73 28 77 11 Q 78 8 81 8 H 92 Q 95 8 94 12 C 91 32 98 46 100 62 L 97 111 Q 96.5 117 90 117 "
         "H 38 Q 31.5 117 31 111 L 28 62 C 30 46 37 32 34 12 Q 33 8 36 8 Z")
    P(g, d, "blue", bbox=(28, 8, 100, 117), gloss=True)
    I(g, "M 34 6 C 38 30 30 46 28 64 M 94 6 C 90 30 98 46 100 64 M 50 6 C 54 28 74 28 78 6", "#BFE9FF", w=7, clip=d)
    I(g, "M 30 110 H 98", "#BFE9FF", w=3, op=0.7, clip=d)
    I(g, Shape().glyphs("1", 64, 72, 30, grow=2.6), "#FFFFFF")


@sym("1f3bf", "skis: a red ski and a blue ski with narrow waists and pointed upturned tips crossed in an X, with two steel poles with plum grips and round baskets")
def _(g):
    # Poles stay outside the skis so their baskets show; hidden baskets made the poles read as loose sticks.
    for a, cx in ((-9, 21), (9, 107)):
        g.xf = R(a, cx, 64)
        P(g, rr(cx - 2.5, 12, 5, 104, 2.5), "steel", sh=True)
        P(g, rr(cx - 4.5, 8, 9, 22, 4), "plum", sh=False)
        P(g, ell(cx, 103, 8, 3), "slate", sh=False, flat=True)
        g.xf = None
    ski = "M 55 22 C 55 8 61 -2 64 -2 C 67 -2 73 8 73 22 C 73 44 69 52 70 72 C 71 92 74 104 73 116 Q 72 122 64 122 Q 56 122 55 116 C 54 104 57 92 58 72 C 59 52 55 44 55 22 Z"
    for a, ramp in ((-29, "red"), (29, "blue")):
        g.xf = R(a, 64, 62)
        P(g, ski, ramp, sh=True, gloss=False, bbox=(54, -2, 74, 122))
        I(g, "M 50 21 Q 64 27 78 21", RAMPS[ramp]["deep"], w=2.4, op=0.5, clip=ski)
        P(g, ell(64, 11, 4.5, 8), dict(RAMPS[ramp], core=RAMPS[ramp]["highlight"]), sh=False, flat=True, op=0.6)
        I(g, "M 50 33 H 78 M 50 104 H 78", "#FFFFFF", w=3.4, op=0.9, clip=ski)
        P(g, rr(57, 70, 14, 21, 4), "slate", sh=True)
        P(g, rr(59, 74, 10, 4, 2), "steel", sh=False, flat=True)
        g.xf = None


@sym("1f6f7", "sled: a wooden sled with three long planks on steel struts, steel runners curling up to meet the front of the deck and a red pull rope")
def _(g):
    L(g, "M 24 66 C 4 50 2 82 15 92", 3.4, "red", sh=False, flat=True)
    far = dict(RAMPS["steel"], highlight="#D4DDF2", core="#92A0C4", falloff="#6E7AA8")
    L(g, "M 118 92 H 46", 5, far, sh=False)
    for x in (62, 106):
        P(g, rr(x, 70, 6, 23, 2), far, sh=False)
    for x in (44, 92):
        P(g, rr(x, 74, 8, 34, 3), "steel", hem=True, sh=False)
    L(g, "M 112 108 H 36 C 10 108 6 80 26 71", 7, "steel", hem=True, sh=True, bbox=(8, 68, 116, 112))
    for x, y in ((40, 45), (32, 57), (24, 69)):
        P(g, rr(x, y, 82, 11, 5), "wood", sh=True, gloss=True)
    for x, y in ((40, 45), (32, 57), (24, 69)):
        for dx in (22, 66):
            I(g, Shape().disc(x + dx, y + 5.5, 1.7), "#6E3A26", op=0.7)


@sym("1f94c", "curling stone: a polished violet-grey granite stone with a smooth rounded body, a lighter running band and a red handle on top")
def _(g):
    # gooseneck handle: the stem is drawn after the stone so it visibly stands on the top, the grip arches over it
    P(g, "M 12 96 C 12 60 30 52 64 52 C 98 52 116 60 116 96 C 116 108 100 114 64 114 C 28 114 12 108 12 96 Z", "rock", bbox=(12, 52, 116, 114), gloss=True, crown=0.7)
    P(g, "M 12 96 C 14 108 30 112 64 112 C 98 112 114 108 116 96 V 100 C 112 112 98 118 64 118 C 30 118 16 112 12 100 Z", "storm", sh=False)
    HL(g, "M 28 74 C 34 64 50 60 66 60", 4, 0.6)
    P(g, ell(64, 58, 16, 5), "slate", sh=False, flat=True)
    P(g, rr(57, 38, 14, 22, 4), "slate", sh=True)
    P(g, rr(34, 30, 60, 15, 7), "red", sh=True, gloss=True)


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
        P(g, poly_d([(34, 4), (62, 4), (82, 52), (54, 52)]), "red", sh=True)
        P(g, poly_d([(66, 4), (94, 4), (74, 52), (46, 52)]), "blue", sh=True)
    P(g, circ(64, 82, 36), ramp, bbox=(28, 46, 100, 118), gloss=True, crown=0.7)
    I(g, Shape().ring(64, 82, 28, 3), "#FFFFFF", op=0.45)
    if text:
        I(g, Shape().glyphs(text, 64, 82, 30, grow=2.4), {"gold": "#A64E29", "silver": "#5C678F", "bronze": "#6E3420"}[ramp])
    if star:
        raised_star(g, 64, 83, 20)


sym("1f396", "military medal: a red-and-pearl striped ribbon bar with a gold clasp above a round gold medal with a raised star")(lambda g: ribbon_medal(g, "gold", star=True, military=True))
sym("1f3c5", "sports medal: a red and blue crossed ribbon above a round gold medal with a raised star")(lambda g: ribbon_medal(g, "gold", star=True))
sym("1f947", "first place medal: a red and blue ribbon above a glossy gold medal with the number 1")(lambda g: ribbon_medal(g, "gold", "1"))
sym("1f948", "second place medal: a red and blue ribbon above a glossy silver medal with the number 2")(lambda g: ribbon_medal(g, "silver", "2"))
sym("1f949", "third place medal: a red and blue ribbon above a glossy bronze medal with the number 3")(lambda g: ribbon_medal(g, "bronze", "3"))


@sym("1f3c6", "trophy: a glossy gold cup with a rolled rim, two curved handles, a raised pale star emblem, a short stem and a dark plum base block")
def _(g):
    for sgn in (-1, 1):
        L(g, f"M {64 + sgn * 32} 26 C {64 + sgn * 64} 20 {64 + sgn * 62} 64 {64 + sgn * 24} 66", 8, "gold", sh=True, flat=False)
    P(g, "M 27 12 H 101 C 102 56 90 82 64 86 C 38 82 26 56 27 12 Z", "gold", bbox=(26, 12, 102, 86), gloss=True, crown=0.7)
    P(g, rr(54, 82, 20, 22, 4), "gold", sh=True)
    P(g, rr(34, 100, 60, 10, 4), "gold", sh=True)
    P(g, rr(30, 108, 68, 12, 4), "plum", sh=True)
    P(g, rr(22, 8, 84, 10, 5), "gold", sh=True)
    raised_star(g, 64, 48, 18)
    HL(g, "M 37 26 C 38 46 45 62 52 71", 4.4, 0.7)
