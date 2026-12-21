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
    for k in range(5):
        a = math.radians(-90 + 72 * k)
        x0, y0 = 64 + 17 * math.cos(a), 64 + 17 * math.sin(a)
        x1, y1 = 64 + 34 * math.cos(a), 64 + 34 * math.sin(a)
        I(g, f"M {f(x0)} {f(y0)} L {f(x1)} {f(y1)}", "#A7B2DB", w=3, clip=BALL)
        b = math.radians(-90 + 36 + 72 * k)
        I(g, pent(64 + 52 * math.cos(b), 64 + 52 * math.sin(b), 17, -90 + 36 + 72 * k + 180), INKC, clip=BALL)
    I(g, pent(64, 64, 17, -90), INKC)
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
    P(g, "M 6 64 C 22 22 106 22 122 64 C 106 106 22 106 6 64 Z", "brown", bbox=(6, 26, 122, 102), gloss=True)
    for x in (30, 98):
        I(g, f"M {x} 30 V 98", "#FFFFFF", w=5, op=0.95, clip="M 6 64 C 22 22 106 22 122 64 C 106 106 22 106 6 64 Z")
    I(g, "M 46 64 H 82", "#FFFFFF", w=3.4)
    for x in (52, 60, 68, 76):
        I(g, f"M {x} 56 V 72", "#FFFFFF", w=3)
    g.xf = None


@sym("1f3c9", "rugby ball: a rounded brown-orange oval ball tilted diagonally with pearl stripes across it and a pearl lace seam")
def _(g):
    g.xf = R(-35, 64, 64)
    d = "M 8 64 C 14 18 114 18 120 64 C 114 110 14 110 8 64 Z"
    P(g, d, "orange", bbox=(8, 22, 120, 106), gloss=True)
    for x in (28, 44, 84, 100):
        I(g, f"M {x} 26 V 102", "#FFFFFF", w=4, op=0.9, clip=d)
    I(g, "M 52 64 H 76", "#FFFFFF", w=3)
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
    P(g, ell(64, 70, 52, 24), "blue", bbox=(12, 46, 116, 94), gloss=True)
    P(g, ell(64, 64, 52, 22), "blue", sh=False, gloss=True)
    P(g, ell(64, 64, 38, 14), "teal", sh=False, flat=True)
    I(g, Shape().stroke(ell(64, 64, 25, 8), 2.4), "#FFFFFF", op=0.9)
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


@sym("1f3d2", "ice hockey: a wooden hockey stick with a plum taped blade and a flat black puck in front")
def _(g):
    L(g, "M 100 8 L 56 94", 11, "wood", sh=True)
    P(g, rr(18, 86, 48, 16, 5), "wood", sh=True, gloss=True)
    P(g, rr(18, 92, 48, 6, 2), "pearl", sh=False, flat=True)
    P(g, ell(94, 112, 24, 6), "plum", sh=True)
    P(g, rr(70, 100, 48, 12, 0), "plum", sh=False, flat=True)
    P(g, ell(94, 100, 24, 7), "slate", sh=False)


@sym("1f3d3", "ping pong: a red round paddle with a rubber face, a wooden handle and a pearl ball near it")
def _(g):
    g.xf = R(40, 64, 64)
    P(g, rr(56, 66, 16, 50, 6), "wood", sh=True)
    P(g, circ(64, 44, 38), "red", bbox=(26, 6, 102, 82), gloss=True)
    I(g, Shape().ring(64, 44, 32, 2), "#FFB58A", op=0.6)
    g.xf = None
    P(g, circ(98, 98, 14), "pearl", hem=True, bbox=(84, 84, 112, 112), gloss=True)


@sym("1f94a", "boxing glove: a glossy red boxing glove with a rounded fist, a thumb along the side and a pearl cuff band with lace lines")
def _(g):
    P(g, "M 40 26 C 40 8 96 4 104 36 C 110 62 100 84 84 90 L 78 112 H 40 Z", "red", bbox=(34, 6, 108, 112), gloss=True, crown=0.7)
    P(g, "M 30 52 C 22 52 22 70 36 74 C 44 76 56 74 62 66 C 54 60 44 62 38 52 Z", "red", sh=True, gloss=True)
    P(g, rr(36, 94, 48, 24, 5), "pearl", hem=True, sh=True)
    I(g, "M 46 100 L 60 112 M 60 100 L 46 112 M 64 100 L 78 112 M 78 100 L 64 112", "#A7B2DB", w=2)
    HL(g, "M 54 20 C 70 16 88 22 96 36", 4, 0.5)


@sym("1f94b", "martial arts uniform: a white karate jacket with crossed collar lines and wide sleeves, tied with a plum black belt with two hanging ends")
def _(g):
    body = "M 44 10 L 64 40 L 84 10 L 116 28 L 122 88 L 98 92 L 94 50 V 112 H 34 V 50 L 30 92 L 6 88 L 12 28 Z"
    P(g, body, "pearl", hem=True, bbox=(6, 10, 122, 112), gloss=True)
    I(g, "M 44 10 L 78 80 M 84 10 L 52 80", "#A7B2DB", w=3)
    P(g, rr(34, 76, 60, 11, 3), "plum", sh=True)
    P(g, Shape().fill(rr(56, 86, 9, 28, 2)).fill(rr(68, 86, 9, 24, 2)), "plum", sh=False)


@sym("1f945", "goal net: a pearl goal frame with a crossbar and two posts and a recessed periwinkle net grid tucked cleanly inside the posts")
def _(g):
    net = poly_d([(16, 24), (112, 24), (112, 106), (100, 96), (28, 96), (16, 106)])
    P(g, net, "storm", hem=True, sh=True, bbox=(16, 24, 112, 106), crown=0.3)
    for x in range(28, 106, 12):
        I(g, f"M {x} 24 L {x} 98", "#FFFFFF", w=1.6, op=0.82, clip=net)
    for y in (42, 60, 78, 94):
        I(g, f"M 16 {y} H 112", "#FFFFFF", w=1.6, op=0.82, clip=net)
    I(g, "M 16 106 L 28 96 H 100 L 112 106", "#7E88B5", w=2.0, op=0.75)
    P(g, rr(12, 16, 104, 10, 5), "pearl", hem=True, sh=True)
    for x in (10, 108):
        P(g, rr(x, 16, 10, 96, 5), "pearl", hem=True, sh=True)


@sym("26f3", "flag in hole: a red triangular flag on a pearl pole standing in a dark golf hole on a green mound with a pearl golf ball beside it")
def _(g):
    P(g, ell(64, 104, 56, 14), "green", bbox=(8, 90, 120, 118))
    P(g, ell(64, 102, 12, 4), "plum", sh=False, flat=True)
    P(g, rr(62, 14, 4, 90, 2), "pearl", hem=True, sh=True)
    P(g, rpoly([(66, 14), (110, 30), (66, 46)], 3), "red", sh=True, gloss=True)
    P(g, circ(96, 102, 7), "pearl", hem=True, sh=True)


@sym("26f8", "ice skate: a pearl boot in left-facing side view with blue laces, a cuff, a dark heel block, twin stanchions and a steel blade curling upward at the front")
def _(g):
    P(g, "M 22 94 C 10 92 12 70 28 68 C 42 66 56 60 62 50 V 10 H 104 V 92 Z", "pearl", hem=True, bbox=(10, 10, 104, 94), gloss=True)
    P(g, rr(60, 6, 48, 14, 6), "blue", sh=False, flat=True)
    for y in (30, 44, 58):
        I(g, f"M 64 {y} H 94", "#2B62F0", w=3)
    P(g, rr(28, 91, 10, 18, 2), "storm", hem=True, sh=False)
    P(g, rr(80, 93, 12, 16, 2), "storm", hem=True, sh=False)
    P(g, rr(74, 90, 28, 8, 2), "slate", sh=False)
    L(g, "M 108 110 H 26 Q 12 110 10 95", 6.5, "steel", hem=True, sh=True)


@sym("1f3a3", "fishing pole: a wooden rod slanting up to the right with a steel reel, a fishing line dropping from the tip to a steel hook catching a glossy orange fish")
def _(g):
    L(g, "M 14 110 Q 56 54 96 14", 6.8, "wood", sh=True)
    P(g, circ(34, 86, 10), "steel", sh=True)
    P(g, rr(22, 92, 14, 6, 3), "red", sh=False, flat=True)
    I(g, "M 96 14 C 102 32 98 48 96 62", "#92A0C4", w=2.0)
    # Orange fish hanging directly on the hook at (96, 68)
    P(g, rpoly([(96, 100), (84, 116), (108, 116)], 3), "orange", sh=False)
    P(g, rpoly([(90, 83), (75, 91), (90, 99)], 2.5), "red", sh=False, flat=True)   # fin root hidden under the body
    P(g, "M 96 66 C 110 74 112 94 96 104 C 80 94 82 74 96 66 Z", "orange", sh=True, bbox=(82, 66, 110, 104), gloss=True)
    I(g, Shape().disc(91, 78, 2.4), INKC)
    I(g, Shape().disc(90.3, 77.2, 0.8), "#FFFFFF")
    L(g, "M 96 60 V 70 Q 96 76 90 74", 3.2, "steel", sh=False)


@sym("1f93f", "diving mask: a blue-framed scuba mask with a big sky-glass lens, a plum strap and an orange snorkel tube along its side")
def _(g):
    L(g, "M 100 52 C 118 44 118 14 104 10", 8, "orange", sh=True)
    P(g, rr(98, 4, 14, 10, 4), "orange", sh=False)
    P(g, rr(2, 50, 124, 18, 6), "plum", sh=False, flat=True)
    P(g, "M 14 46 Q 14 36 24 36 H 104 Q 114 36 114 46 V 76 Q 114 98 92 98 H 82 Q 74 98 70 86 H 58 Q 54 98 46 98 H 36 Q 14 98 14 76 Z", "blue", bbox=(14, 36, 114, 98), gloss=True)
    P(g, "M 24 50 H 104 V 74 Q 104 88 90 88 H 84 Q 78 88 76 78 H 52 Q 50 88 44 88 H 38 Q 24 88 24 74 Z", "glass", sh=False, crown=0.8)
    HL(g, "M 32 58 H 60", 3.4, 0.8)


@sym("1f3bd", "running shirt: a blue sleeveless athletic vest with wide armholes, a white edge trim and a bold white number on the chest")
def _(g):
    P(g, "M 34 8 H 50 C 54 28 74 28 78 8 H 94 C 90 30 98 46 100 64 L 96 116 H 32 L 28 64 C 30 46 38 30 34 8 Z", "blue", bbox=(28, 8, 100, 116), gloss=True)
    I(g, "M 34 8 C 38 30 30 46 28 64 M 94 8 C 90 30 98 46 100 64", "#FFFFFF", w=3.6, op=0.9)
    I(g, Shape().glyphs("1", 64, 72, 30, grow=2.6), "#FFFFFF")


@sym("1f3bf", "skis: a red ski and a blue ski with upturned tips crossed in an X, with two steel poles with plum grips and round baskets")
def _(g):
    # poles first (behind): a steep X, grips at the top corners, ring baskets near the tips (v1.3.12; the old vertical
    # poles hanging off the ski tails read as a slingshot)
    # each pole leans OUTWARD past its ski (grip at the outer top corner, tip toward the centre bottom), so most of the
    # shaft shows beside the skis; the basket is a filled disc near the tip, never an open ring (read as scissor loops)
    for a, cx in ((-24, 36), (24, 92)):
        g.xf = R(a, cx, 64)
        P(g, rr(cx - 3, 12, 6, 104, 3), "steel", sh=True)
        P(g, rr(cx - 5, 6, 10, 22, 4), "plum", sh=False)
        P(g, ell(cx, 100, 8, 2.8), "slate", sh=False, flat=True)
        g.xf = None
    for a, ramp in ((-28, "red"), (28, "blue")):
        g.xf = R(a, 64, 64)
        P(g, "M 52 6 C 56 -2 70 -2 74 6 V 112 Q 74 122 63 122 Q 52 122 52 112 Z", ramp, sh=True, gloss=True)
        P(g, rr(54, 70, 20, 14, 3), "slate", sh=False, flat=True)
        g.xf = None


@sym("1f6f7", "sled: a wooden sled with three slats anchored onto two steel runner struts, curled steel runners and a red pull rope")
def _(g):
    L(g, "M 22 52 C 6 54 6 70 12 82", 3.2, "red", sh=False, flat=True)
    for x in (34, 92):
        P(g, rr(x, 48, 7, 52, 2.5), "storm", hem=True, sh=False)
    for y in (46, 62, 78):
        P(g, rr(20, y, 94, 11, 5), "wood", sh=True)
    L(g, "M 22 98 H 104 Q 118 98 118 84", 6, "steel", hem=True, sh=True)
    L(g, "M 22 98 Q 8 98 8 84", 6, "steel", hem=True, sh=False)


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
def ribbon_medal(g, ramp, text=None, star=False, military=False):
    if military:
        P(g, rr(40, 4, 48, 34, 3), "red", sh=True)
        for x in (50, 74):
            P(g, rr(x, 4, 8, 34, 0), "pearl", sh=False, flat=True)
        P(g, rr(36, 34, 56, 10, 3), "gold", sh=True)
    else:
        P(g, poly_d([(34, 4), (62, 4), (82, 52), (54, 52)]), "red", sh=True)
        P(g, poly_d([(66, 4), (94, 4), (74, 52), (46, 52)]), "blue", sh=True)
    P(g, circ(64, 82, 36), ramp, bbox=(28, 46, 100, 118), gloss=True, crown=0.7)
    I(g, Shape().ring(64, 82, 28, 3), "#FFFFFF", op=0.45)
    if text:
        I(g, Shape().glyphs(text, 64, 82, 30, grow=2.4), {"gold": "#A64E29", "silver": "#5C678F", "bronze": "#6E3420"}[ramp])
    if star:
        P(g, star_d(64, 84, 22, 0.48, 5, 3), "gold", sh=False, flat=True)


sym("1f396", "military medal: a red-and-pearl striped ribbon bar with a gold clasp above a round gold medal with a raised star")(lambda g: ribbon_medal(g, "gold", star=True, military=True))
sym("1f3c5", "sports medal: a red and blue crossed ribbon above a round gold medal with a raised star")(lambda g: ribbon_medal(g, "gold", star=True))
sym("1f947", "first place medal: a red and blue ribbon above a glossy gold medal with the number 1")(lambda g: ribbon_medal(g, "gold", "1"))
sym("1f948", "second place medal: a red and blue ribbon above a glossy silver medal with the number 2")(lambda g: ribbon_medal(g, "silver", "2"))
sym("1f949", "third place medal: a red and blue ribbon above a glossy bronze medal with the number 3")(lambda g: ribbon_medal(g, "bronze", "3"))


@sym("1f3c6", "trophy: a glossy gold cup with two curved handles, a star emblem, a short stem and a dark plum base block")
def _(g):
    for sgn in (-1, 1):
        L(g, f"M {64 + sgn * 38} 22 C {64 + sgn * 62} 22 {64 + sgn * 62} 62 {64 + sgn * 34} 64", 8, "gold", sh=True, flat=False)
    P(g, "M 26 12 H 102 C 102 56 90 82 64 86 C 38 82 26 56 26 12 Z", "gold", bbox=(26, 12, 102, 86), gloss=True, crown=0.7)
    P(g, rr(54, 82, 20, 22, 4), "gold", sh=True)
    P(g, rr(34, 100, 60, 10, 4), "gold", sh=True)
    P(g, rr(30, 108, 68, 12, 4), "plum", sh=True)
    P(g, star_d(64, 44, 16, 0.48, 5, 2), "yellow", sh=False, flat=True)
    HL(g, "M 36 22 C 36 44 44 62 52 72", 4.4, 0.7)
