"""Activities: games (24)."""
import math
from objlib import *
from reg import sym
from animals.kit import ground


@sym("1f3af", "bullseye: a target of five alternating red and pearl rings with a steel dart with a ringed grip and blue flights stuck into the centre from the upper right")
def _(g):
    for r_, ramp in ((54, "red"), (43, "pearl"), (32, "red"), (21, "pearl"), (10, "red")):
        P(g, circ(60, 68, r_), ramp, sh=(r_ == 54), hem=(ramp == "pearl"), bbox=(60 - r_, 68 - r_, 60 + r_, 68 + r_), flat=(r_ < 54))
    g.xf = R(40, 60, 68)
    P(g, rpoly([(60, 68), (57.4, 50), (62.6, 50)], 0.8), "slate", sh=True)
    barrel = rr(56.8, 6, 6.4, 48, 2.5)
    P(g, barrel, "steel", sh=True)
    I(g, "M 55 37 Q 60 38.4 65 37 M 55 41 Q 60 42.4 65 41 M 55 45 Q 60 46.4 65 45", "#5C678F", w=1.3, op=0.7, clip=barrel)
    for s in (-1, 1):
        P(g, rpoly([(60 + s * 1.5, 26), (60 + s * 12, 15), (60 + s * 12, -1), (60 + s * 1.5, 9)], 2), "blue", sh=True)
    g.xf = None


@sym("1fa80", "yo-yo: a red yo-yo turned to show its white-ringed face with a gold centre and the gap between its two halves, wound with white string that runs straight up to a gold finger ring")
def _(g):
    g.xf = R(18, 64, 78)
    ry = 38
    I(g, "M 66 17 V 60", "#7E88B5", w=3.2)
    L(g, circle_d(66, 11, 6), 3.6, "gold", sh=False)

    def half(x0, x1, shadow):
        d = f"M {x0} {80 - ry} L {x1} {80 - ry} {arc(x1, 80, 18, -90, 90, move=False, ry=ry)} L {x0} {80 + ry} {arc(x0, 80, 18, 90, 270, move=False, ry=ry)} Z"
        P(g, d, "red", bbox=(x0 - 18, 80 - ry, x1 + 18, 80 + ry), shadow=shadow)
    half(74, 82, None)
    P(g, ell(72, 80, 15, 27), "pearl", shadow=RAMPS["red"]["deep"])
    half(46, 58, PAPER_SHADE)
    P(g, ell(46, 80, 18, ry), "red", sh=False)
    I(g, Shape().stroke(ell(46, 80, 12, 25), 3.2), "#FFFFFF", op=0.92)
    P(g, ell(46, 80, 5, 10), "gold", sh=False)
    g.xf = None


@sym("1fa81", "kite: a diamond kite quartered in red, yellow, blue and pink with a sewn hem, crossed white sticks and a long curving tail tied with small coloured bows")
def _(g):
    # Tail starts under the kite's bottom corner, (64, 80) after the tilt.
    s1, s2 = ((73, 78), (62, 96), (94, 92), (87, 107)), ((87, 107), (82, 118), (66, 104), (54, 118))
    I(g, "M 73 78 C 62 96 94 92 87 107 C 82 118 66 104 54 118", "#7E88B5", w=2.6)
    for seg, t, c in ((s1, 0.42, "blue"), (s1, 0.94, "yellow"), (s2, 0.62, "pink")):
        x, y = bez(*seg, t)
        (xa, ya), (xb, yb) = bez(*seg, t - 0.05), bez(*seg, t + 0.05)
        g.xf = mm(T(x, y), R(math.degrees(math.atan2(yb - ya, xb - xa)) + 90, 0, 0))
        P(g, Shape().fill(rpoly([(1.5, 0), (-9, -6), (-9, 6)], 2)).fill(rpoly([(-1.5, 0), (9, -6), (9, 6)], 2)), c, sh=False, flat=True)
        P(g, circ(0, 0, 2.6), c, sh=False)
        g.xf = None
    g.xf = R(-14, 64, 40)
    pts = [(64, 6), (110, 40), (64, 84), (18, 40)]
    # red stops at the sticks: under the other panels it would tint their outer edge
    P(g, poly_d([(64, 6), (64, 40), (18, 40)]), "red", sh=False, bbox=(18, 6, 110, 84), clip=rpoly(pts, 4), gloss=True)
    P(g, poly_d([(64, 6), (110, 40), (64, 40)]), "yellow", sh=False, clip=rpoly(pts, 4), flat=True)
    P(g, poly_d([(64, 40), (18, 40), (64, 84)]), "blue", sh=False, clip=rpoly(pts, 4), flat=True)
    P(g, poly_d([(64, 40), (110, 40), (64, 84)]), "pink", sh=False, clip=rpoly(pts, 4), flat=True)
    I(g, rpoly([(64, 9.8), (105.3, 40), (64, 79.8), (22.7, 40)], 1.5), INKC, w=1.1, op=0.13)
    I(g, "M 64 6 V 84 M 18 40 H 110", "#FFFFFF", w=2.2, op=0.9, clip=rpoly(pts, 4))
    g.xf = None


@sym("1f3b1", "pool 8 ball: a near-black violet sphere with a pearl circle patch holding a bold black number 8")
def _(g):
    P(g, circ(64, 64, 56), "plum", bbox=(8, 8, 120, 120), gloss=True, crown=0.7)
    dark_rim(g, circ(64, 64, 56))
    P(g, circ(60, 54, 24), "pearl", sh=False, hem=True)
    I(g, Shape().glyphs("8", 60, 54, 28, grow=2.2), INKC)


@sym("1f52e", "crystal ball: a purple glass sphere with a glowing band of violet mist and small stars inside, resting on a gold stand with a moulded base")
def _(g):
    P(g, "M 30 112 L 40 94 H 88 L 98 112 Z", "gold", sh=True)
    slab = rr(26, 106, 76, 10, 4)
    P(g, slab, "gold", sh=True)
    I(g, "M 24 112 H 104", "#A64E29", w=1.3, op=0.4, clip=slab)
    P(g, circ(64, 56, 46), "purple", bbox=(18, 10, 110, 102), gloss=True, crown=0.8)
    soft(g, "M 22 76 C 44 40 78 84 106 50 C 82 100 50 56 22 76 Z", "#E6BAFF", 0.6, 3, clip=circle_d(64, 56, 45))
    for x, y, r_ in ((48, 54, 7), (80, 44, 5), (70, 72, 6), (56, 36, 4)):
        P(g, spark_d(x, y, r_, 1), "yellow", sh=False, flat=True)
    HL(g, arc(64, 56, 36, 200, 250), 5, 0.8)


@sym("1fa84", "magic wand: a plum wand with white tips tilted diagonally, a glowing yellow star at the top right and little sparkles")
def _(g):
    g.xf = R(40, 64, 64)
    shaft = dict(highlight="#B98ACF", core="#85549C", falloff="#643C7A", deep="#43244F", bounce="#B65BD0")
    stick = "M 58 37.6 Q 64 40 70 37.6 V 109.4 Q 64 111.8 58 109.4 Z"
    P(g, stick, shaft, bbox=(58, 28, 70, 120), sh=True)
    dark_rim(g, stick, op=0.6, k=(1.4, 1.7))
    white = dict(RAMPS["pearl"], core="#F1F3FC", falloff="#C5CCE6", bounce="#D3DAF5")
    # each white cap meets the shaft in the same shallow curve, so it wraps the rod
    P(g, "M 58 38 Q 64 40.4 70 38 V 33 C 70 30.2 67.8 28 65 28 H 63 C 60.2 28 58 30.2 58 33 Z", white, bbox=(58, 28, 70, 40), sh=False)
    P(g, "M 58 109 Q 64 111.4 70 109 V 115 C 70 117.8 67.8 120 65 120 H 63 C 60.2 120 58 117.8 58 115 Z", white, bbox=(58, 109, 70, 120), sh=False)
    g.xf = None
    glow(g, 98, 28, 28, "#FFE03D", 0.5)
    P(g, star_d(98, 28, 20, 0.46, 5, 3), "yellow", sh=False, bbox=(78, 8, 118, 48), crown=0.8)
    for x, y, r_ in ((112, 66, 7), (66, 10, 6), (118, 100, 5)):
        P(g, spark_d(x, y, r_, 1), "yellow", sh=False, flat=True)


@sym("1f3ae", "a slate gamepad controller with two grips, steel bumpers, a dark touch pad in the middle, a pearl cross D-pad on the left, four coloured action buttons on the right, and two thumbsticks below them")
def _(g):
    # shoulder humps with a slight centre dip and bumpers behind them; a flat top edge read as cropped by the canvas
    body = "M 28 36 C 42 29 54 33 64 35 C 74 33 86 29 100 36 C 118 42 124 78 116 102 C 110 116 94 116 88 101 C 85 95 78 93 64 93 C 50 93 43 95 40 101 C 34 116 18 116 12 102 C 4 78 10 42 28 36 Z"
    for x in (24, 78):
        P(g, rr(x, 27, 26, 12, 5), "steel", sh=False, bbox=(x, 27, x + 26, 39), gloss=True, crown=0.6)
    P(g, body, "slate", bbox=(6, 29, 122, 116), gloss=True)
    dark_rim(g, body, op=0.45)
    I(g, rpoly([(49.5, 28), (77, 28), (74, 48), (52.5, 48)], [0, 0, 4, 4]), "#2E1E3D", op=0.45, clip=body)
    # D-pad and face buttons sit high and outward to leave the lower middle to the thumbsticks
    P(g, Shape().fill(rr(18, 51, 24, 8, 3)).fill(rr(26, 43, 8, 24, 3)), "pearl", sh=True, shadow=RAMPS["slate"]["deep"])
    for x, y, c in ((95.5, 43, "yellow"), (95.5, 64, "green"), (85, 53.5, "blue"), (106, 53.5, "red")):
        P(g, circ(x, y, 6), c, sh=True, flat=False, shadow=RAMPS["slate"]["deep"])
    # the dish is shaded opposite to the cap, dark at the upper left, so it reads as hollow
    for x in (48, 80):
        P(g, circ(x, 77, 11.5), "plum", sh=False, flat=True)
        P(g, circ(x, 75.5, 9), "steel", sh=True, gloss=True, shadow=RAMPS["plum"]["deep"])
        I(g, circ(x, 75.5, 6.2), "#8E9ACB")
        I(g, circ(x + 0.9, 76.4, 5.1), "#C5CCE6")


@sym("1f579", "joystick: a slate base with a red ball on a short stick, two small coloured buttons in dark sockets and rounded ends")
def _(g):
    P(g, rr(14, 76, 100, 38, 14), "slate", gloss=True)
    P(g, ell(64, 78, 24, 6), "plum", sh=False, flat=True)
    P(g, rr(59, 38, 10, 42, 4), "steel", sh=True, shadow=RAMPS["slate"]["deep"])
    P(g, circ(64, 30, 22), "red", bbox=(42, 8, 86, 52), gloss=True, crown=0.7, shadow=RAMPS["steel"]["deep"])
    for x, c in ((28, "yellow"), (100, "green")):
        P(g, circ(x, 90, 8), "plum", sh=False, flat=True)
        P(g, circ(x, 90, 6), c, sh=True, flat=False, shadow=RAMPS["plum"]["deep"])


@sym("1f3b0", "slot machine: a red cabinet with a gold top lamp, a pearl window showing three red sevens, a coin tray and a steel side lever with a red ball knob")
def _(g):
    L(g, "M 96 70 H 110 V 40", 5.4, "steel", sh=True)
    P(g, circ(110, 36, 9.5), "red", sh=True, gloss=True, shadow=RAMPS["steel"]["deep"])
    cabinet = rr(14, 12, 84, 104, 10)
    P(g, cabinet, "red", bbox=(14, 12, 98, 116), gloss=True)
    I(g, "M 12 27 H 100 M 12 108.5 H 100", "#8C0F45", w=1.5, op=0.45, clip=cabinet)
    P(g, rr(96, 62, 8, 16, 3), "gold", sh=True, shadow=RAMPS["steel"]["deep"])
    P(g, rr(26, 8, 60, 12, 6), "gold", sh=True)
    P(g, rr(22, 34, 68, 38, 5), "pearl", hem=True, sh=False)
    for x in (26, 47, 68):
        I(g, rr(x, 38, 18, 30, 2.5), "#E6EAF8")
        I(g, Shape().glyphs("7", x + 9, 53, 19, grow=1.4), "#E53650")
    P(g, rr(30, 88, 52, 14, 4), "slate", sh=False, flat=True)
    P(g, circ(56, 80, 4), "gold", sh=False)


@sym("1f3b2", "game die: a pearl cube in three-quarter view showing five pips on the front face, three on the top and one on the right side, with rounded edges")
def _(g):
    hull = rpoly([(18, 44), (48, 24), (112, 24), (112, 90), (82, 112), (18, 112)], 7)
    P(g, poly_d([(18, 44), (82, 44), (82, 112), (18, 112)]), "pearl", hem=True, bbox=(18, 44, 82, 112), gloss=True, clip=hull)
    P(g, poly_d([(82, 44), (112, 24), (112, 90), (82, 112)]), "storm", sh=False, bbox=(82, 24, 112, 112), clip=hull)
    P(g, poly_d([(18, 44), (48, 24), (112, 24), (82, 44)]), "pearl", sh=False, hem=True, bbox=(18, 24, 112, 44), clip=hull)
    for x, y in ((32, 59), (68, 59), (50, 78), (32, 97), (68, 97)):
        I(g, Shape().disc(x, y, 6), INKC)
    for x, y in ((44, 39), (65, 34), (86, 29)):
        I(g, ell(x, y, 4.4, 2.5), INKC)
    # Opposite faces add up to 7, so 2 can never sit beside 5.
    I(g, Shape().fill(ell(97, 68, 4.6, 7.4)), INKC)


@sym("1f9e9", "puzzle piece: a teal jigsaw piece with round knobs sticking out of the top and right sides and matching round dents on the left and bottom, its board edge showing along the lower right")
def _(g):
    # one contour: knobs bulge out, the dents are real bites out of the left and bottom edges (no outline strokes)
    def bend(*a):
        return arc(*a).replace("M", "L", 1)
    piece = " ".join(["M 34 36", bend(62, 28, 14, 145.1, 394.9), "L 90 36", bend(90, 46, 10, -90, 0), bend(106, 74, 14, 244.6, 475.4),
                      bend(90, 102, 10, 0, 90), bend(62, 112, 13, 0, -180), bend(34, 102, 10, 90, 180),
                      bend(24, 74, 13, 90, -90), bend(34, 46, 10, 180, 270), "Z"])
    P(g, piece, "teal", bbox=(24, 14, 120, 112), gloss=True, crown=0.7)
    dark_rim(g, piece, op=0.4, k=(1.5, 2.0), color="#123F9E")


@sym("1f9f8", "teddy bear: a brown bear sitting front-on with round ears with pink inner ears, a sewn seam down the forehead, a sand muzzle, dark eyes and nose, a red bow tie, arms and feet pads")
def _(g):
    for x in (30, 98):
        P(g, circ(x, 28, 14), "brown", sh=True)
        P(g, circ(x, 28, 7), "rose", sh=False, flat=True)
    P(g, ell(64, 88, 30, 30), "brown", bbox=(34, 58, 94, 118), gloss=True)
    P(g, ell(64, 92, 18, 20), "sand", sh=False)
    for s in (-1, 1):
        # the straight chord fills the dent the curve's offset leaves at the inner elbow
        arm = Shape().stroke(f"M {64 + s * 27} 77 C {64 + s * 35} 80 {64 + s * 39} 86 {64 + s * 37} 94", 19).stroke(f"M {64 + s * 27} 77 L {64 + s * 37} 94", 19)
        P(g, arm, "brown", sh=True)
    for x in (36, 92):
        P(g, circ(x, 110, 13), "brown", sh=True)
        P(g, circ(x, 112, 6.5), "sand", sh=False, flat=True)
    P(g, circ(64, 40, 32), "brown", bbox=(32, 8, 96, 72), gloss=True, crown=0.7)
    I(g, "M 64 6 V 44", "#54222D", w=1.4, op=0.32, clip=circ(64, 40, 32))
    P(g, ell(64, 50, 15, 12), "sand", sh=False)
    for x in (52, 76):
        I(g, Shape().disc(x, 38, 3.9), INKC)
        I(g, Shape().disc(x - 1.1, 36.8, 1.2), "#FFFFFF")
    P(g, ell(64, 46, 5.5, 4), "plum", sh=False, flat=True)
    I(g, "M 64 50 V 54 M 58 56 Q 64 60 70 56", INKC, w=2)
    P(g, Shape().fill(rpoly([(67, 72), (45, 63), (45, 81)], 4)).fill(rpoly([(61, 72), (83, 63), (83, 81)], 4)), "red", sh=True, flat=False)
    P(g, rr(58.5, 66.5, 11, 11, 4), "red", sh=True)


@sym("1faa9", "mirror ball: a silver sphere covered in a grid of shiny square mirror tiles with bright white sparkle stars and a small gold cap on top")
def _(g):
    L(g, circle_d(64, 9, 4), 2.8, "gold", sh=False, flat=True)
    cx, cy, R_, tilt = 64, 70, 49, math.radians(18)

    def project(lat, lon):
        x, y, z = math.cos(lat) * math.sin(lon), -math.sin(lat), math.cos(lat) * math.cos(lon)
        return x, y * math.cos(tilt) + z * math.sin(tilt), z * math.cos(tilt) - y * math.sin(tilt)

    P(g, circ(cx, cy, R_), dict(highlight="#92A0C4", core="#6E7AA8", falloff="#5C678F", deep="#3F4670", bounce="#9CA8FF"), bbox=(15, 21, 113, 119), sh=False)
    shades = ("#7B88B6", "#92A0C4", "#AAB6DA", "#C5CCE6", "#DCE2F8", "#F1F4FF")
    cl = circle_d(cx, cy, R_ - 0.8)
    step_lat, step_lon = 22.5, 22.5
    for i in range(-4, 4):
        lat0, lat1 = math.radians(i * step_lat), math.radians((i + 1) * step_lat)
        for j in range(-6, 6):
            lon0, lon1 = math.radians(j * step_lon + 8), math.radians((j + 1) * step_lon + 8)
            mid = project((lat0 + lat1) / 2, (lon0 + lon1) / 2)
            if mid[2] < 0.12:
                continue
            edge = []
            for k in range(4):
                edge.append((lat0, lon0 + (lon1 - lon0) * k / 4))
            for k in range(4):
                edge.append((lat0 + (lat1 - lat0) * k / 4, lon1))
            for k in range(4):
                edge.append((lat1, lon1 - (lon1 - lon0) * k / 4))
            for k in range(4):
                edge.append((lat1 - (lat1 - lat0) * k / 4, lon0))
            pts = [project(*e) for e in edge]
            mx, my = sum(p[0] for p in pts) / len(pts), sum(p[1] for p in pts) / len(pts)
            pts = [(cx + R_ * (mx + (p[0] - mx) * 0.88), cy + R_ * (my + (p[1] - my) * 0.88)) for p in pts]
            light = -0.45 * mid[0] - 0.55 * mid[1] + 0.7 * mid[2]
            level = int(max(0, min(1, light)) * 4.2) + (1 if (i + j) % 2 else -1)
            color = shades[max(0, min(5, level))]
            if (i, j) == (-2, 0):
                color = "#FFFFFF"
            elif (i, j) in ((-1, -3), (2, 0), (0, 1)):
                color = "#9BEBFF"
            elif (i, j) in ((1, 1), (-2, -2)):
                color = "#FFA3C4"
            I(g, poly_d(pts), color, clip=cl)
    P(g, rr(55, 13, 18, 13, 4), "gold", sh=True)
    I(g, spark_d(45, 52, 15, 1.2), "#FFFFFF")
    for x, y, r_ in ((107, 27, 13), (17, 106, 10)):
        P(g, spark_d(x, y, r_, 1), "yellow", sh=False, flat=True)


@sym("1fa86", "nesting dolls: a large red matryoshka with a round scarfed head, a pearl face and a flowered apron beside a smaller blue one and a tiny yellow one")
def _(g):
    d = ("M -18 0 C -28 -5 -32 -20 -31 -34 C -30 -48 -20 -53 -17 -62 C -27 -76 -21 -101 0 -101 C 21 -101 27 -76 17 -62 "
         "C 20 -53 30 -48 31 -34 C 32 -20 28 -5 18 0 Q 0 3 -18 0 Z")
    for cx, s, robe, scarf, apron, behind in ((38, 1.08, "red", "yellow", "sand", "red"), (83, 0.8, "blue", "pink", "cream", "red"), (109, 0.52, "yellow", "teal", "cream", "blue")):
        g.xf = mm(T(cx, 118), S(s))
        # the robe starts just under the scarf; its colour would tint the scarf's outer edge
        P(g, d, robe, sh=True, gloss=False, bbox=(-31, -101, 31, 0), clip="M -40 -57.5 H 40 V 10 H -40 Z", shadow=RAMPS[behind]["deep"])
        P(g, "M -40 -110 H 40 V -56 Q 0 -44 -40 -56 Z", scarf, sh=False, clip=d, bbox=(-24, -101, 24, -50))
        P(g, circ(0, -78, 15), "pearl", hem=True, sh=True, shadow=RAMPS[scarf]["deep"])
        I(g, "M -15 -78 C -14 -98 14 -98 15 -78 C 9 -80 3 -85 0 -89 C -3 -85 -9 -80 -15 -78 Z", "#7A3B26")
        I(g, Shape().disc(-5.4, -76, 2.2) + Shape().disc(5.4, -76, 2.2), INKC)
        I(g, Shape().disc(-9, -71, 2.4) + Shape().disc(9, -71, 2.4), "#FF6BA6", op=0.45)
        I(g, "M -3 -70 Q 0 -67.5 3 -70", "#E53650", w=2)
        P(g, Shape().fill(rpoly([(1, -58), (-11, -63), (-10, -51)], 2.5)).fill(rpoly([(-1, -58), (11, -63), (10, -51)], 2.5)), scarf, sh=True)
        P(g, circ(0, -58, 3.4), scarf, sh=True)
        P(g, ell(0, -26, 17, 19), apron, sh=False)
        petals = Shape()
        for k in range(5):
            petals.disc(*arc_pt(0, -26, 6.2, -90 + 72 * k), 4.6)
        P(g, petals, "red" if robe != "yellow" else "pink", sh=False)
        I(g, Shape().disc(0, -26, 3), "#FFCF38")
        g.xf = None


def suit(g, kind):
    if kind == "heart":
        lit(g, "s", Shape().fill(heart_d(64, 62, 52)), "red", bbox=(12, 10, 116, 116), shadow=None, gloss=True)
    elif kind == "diamond":
        lit(g, "s", Shape().fill(rpoly([(64, 8), (112, 64), (64, 120), (16, 64)], 10)), "red", bbox=(16, 8, 112, 120), shadow=None, gloss=True)
    elif kind == "spade":
        sh_ = Shape().fill(heart_d(64, 71, 45)).tf(S(1, -1, 64, 64)) + Shape().fill("M 64 72 C 64 98 58 108 44 118 H 84 C 70 108 64 98 64 72 Z")
        lit(g, "s", sh_, "plum", bbox=(16, 12, 112, 118), shadow=None, gloss=True, hem="#B7A9D9")
        dark_rim(g, sh_)
    else:
        # the stem starts inside the top lobe and fills the gap between the side lobes, so all four parts are one piece
        sh_ = Shape().disc(64, 36, 25).disc(36, 74, 25).disc(92, 74, 25).fill("M 50 50 L 57 80 C 58 98 55 108 44 118 H 84 C 73 108 70 98 71 80 L 78 50 Z")
        lit(g, "s", sh_, "plum", bbox=(10, 10, 118, 118), shadow=None, gloss=True, hem="#B7A9D9")
        dark_rim(g, sh_)


sym("2660", "spade suit: a dark plum spade with an upturned heart shape and a flared stem, edged with a lilac rim light")(lambda g: suit(g, "spade"))
sym("2665", "heart suit: a red playing-card heart")(lambda g: suit(g, "heart"))
sym("2666", "diamond suit: a red playing-card diamond with softly rounded corners")(lambda g: suit(g, "diamond"))
sym("2663", "club suit: a dark plum club made of three round lobes and a flared stem, edged with a lilac rim light")(lambda g: suit(g, "club"))


@sym("265f", "chess pawn: a dark plum pawn with a round head, a flat collar, a tapering body and a wide base, edged with a lilac rim light")
def _(g):
    sh_ = Shape().disc(64, 30, 20).fill(rr(42, 48, 44, 12, 6)).fill("M 50 58 C 52 78 46 90 36 100 H 92 C 82 90 76 78 78 58 Z").fill(rr(28, 98, 72, 18, 8))
    lit(g, "p", sh_, "plum", bbox=(28, 10, 100, 116), shadow=None, gloss=True, hem="#B7A9D9")
    dark_rim(g, sh_, op=0.8, k=(1.8, 2.1), flood=True)


def jester(g, hat, middle, suit, skin="skin"):
    """Jester's head in a two-horned cap (left horn `hat`, right horn `middle`) over a zigzag ruff (`suit`)."""
    ruff = rpoly([(37, 93), (50, 86), (78, 86), (91, 93), (96, 103), (84, 102), (78, 112), (71, 104), (64, 115), (57, 104), (50, 112), (44, 102), (32, 103)], 2.2)
    face = "M 45 58 H 83 V 75 C 83 88 75 95 64 95 C 53 95 45 88 45 75 Z"
    # each horn rises beside the centre seam, curves out and droops to its bell, with a flap in front of the ear
    left = "M 64 63 C 56 63 50 66.5 47.5 76 C 45 82 41 80 41 74 C 41 65 38 61 34 67 C 29 74 21 69 22 59 C 24 36 48 22 64 42 Z"
    right = "M 64 63 C 72 63 78 66.5 80.5 76 C 83 82 87 80 87 74 C 87 65 90 61 94 67 C 99 74 107 69 106 59 C 104 36 80 22 64 42 Z"
    bells = [circ(28, 74, 6), circ(100, 74, 6)]
    # one shade on the pearl card, under the whole figure: a red one stains the card
    shade = Shape()
    for d in (ruff, left, right, *bells):
        shade.fill(d)
    soft(g, shade.tf(T(1, 1.8)), PAPER_SHADE, 0.22, 1.6)
    P(g, ruff, suit, shadow=None)
    soft(g, Shape().fill(face).tf(T(1, 1.8)), RAMPS[suit]["deep"], 0.3, 1.6, clip=ruff)
    P(g, face, skin, bbox=(45, 60, 83, 95), shadow=None)
    soft(g, Shape().fill(left).fill(right).tf(T(1, 1.8)), RAMPS[skin]["deep"], 0.4, 1.6, clip=face)
    for horn, ramp in ((left, hat), (right, middle)):
        P(g, horn, ramp, shadow=None)
    for bell in bells:
        P(g, bell, "gold", shadow=None)
    I(g, Shape().disc(57, 76, 2.8) + Shape().disc(71, 76, 2.8), INKC)
    I(g, "M 56 85 Q 64 91.5 72 85", "#E53650", w=2.8)


def joker_card(g, hat, middle, suit, ink):
    P(g, rr(26, 6, 76, 116, 9), "pearl", hem=True, bbox=(26, 6, 102, 122), gloss=True)
    g.xf = mm(T(0, -6), S(0.8, 0.8, 64, 72))
    jester(g, hat, middle, suit)
    g.xf = None
    I(g, Shape().glyphs("J", 35, 19, 14, grow=0.35), ink)
    I(g, Shape().glyphs("J", 93, 109, 14, grow=0.35).tf(R(180, 93, 109)), ink)


@sym("1f0cf", "a pearl playing card with a periwinkle edge showing the smiling head of a jester in a cap with one purple and one red drooping horn, gold bells at the tips and a purple zigzag ruff, with crisp J corner indices")
def _(g):
    joker_card(g, "purple", "red", "purple", "#E53650")


# The green back as one wall: tangent to the face corners at the upper right and lower left, and tucked under the face elsewhere.
TILE_WALL = ("M 100.32 12.45 " + arc(96, 24, 10, -33.69, 0).replace("M", "L", 1) + " " + arc(96, 110, 10, 0, 90).replace("M", "L", 1)
             + " " + arc(36, 110, 10, 90, 153.43).replace("M", "L", 1) + " L 23.06 106.47 L 32 102 L 92 18 Z")


@sym("1f004", "a pearl tile with a green edge showing the bold red character zhong")
def _(g):
    P(g, TILE_WALL, "green", bbox=(26, 14, 106, 120), gloss=True)
    P(g, rr(22, 8, 80, 104, 10), "pearl", hem=True, bbox=(22, 8, 102, 112), gloss=True, shadow=RAMPS["green"]["deep"])
    I(g, Shape().glyphs("中", 62, 60, 62, mode="box", grow=2.6), "#E53650")


@sym("1f3b4", "flower playing cards: a red-bordered hanafuda card with a cream face showing a dark plum branch with two large pink blossoms and a bud, and a blue poem ribbon hanging from the branch")
def _(g):
    P(g, rr(26, 6, 76, 116, 7), "red", bbox=(26, 6, 102, 122), gloss=True)
    face = rr(33, 13, 62, 102, 3)
    P(g, face, dict(RAMPS["cream"], falloff="#FBE6BC", deep="#EBC58E"), sh=False, crown=0.4)
    I(g, "M 42 118 C 44 94 58 86 60 64 C 61 47 73 36 90 26 M 56 80 C 48 72 46 62 45 48", "#54222D", w=5.6, clip=face)
    P(g, "M 70 44 C 76 60 80 74 77 100 L 84 94.5 L 90 101 C 94 74 88 56 80 38 Z", "blue", flat=True, shadow="#C98A55")
    for cx, cy, r, rot in ((73, 41, 13, 0), (52, 78, 12.4, 20)):
        petals = Shape()
        for k in range(5):
            petals.disc(*arc_pt(cx, cy, r * 0.86, rot - 90 + 72 * k), r * 0.6)
        P(g, petals.disc(cx, cy, r * 0.6), "pink", sh=True)
        I(g, circ(cx, cy, r * 0.36), "#FFCF38")
    P(g, circ(45, 46, 5), "pink", sh=False)


@sym("1f52b", "a simple semi-automatic handgun in left-facing side view with a brushed steel slide with rear serrations, front and rear sights and an ejection port, a dark frame with a trigger guard and trigger, and a textured dark grip raked gently back")
def _(g):
    # guard and trigger grow from under the frame and grip; the guard carries its own rim so the frame's stays unbroken
    guard = Shape().stroke("M 52 62 C 50 90 74 92 84 80", 6)
    P(g, guard, "slate", sh=False, bbox=(47, 62, 83, 92))
    dark_rim(g, guard, op=0.5, k=(1.6, 1.8), flood=True)
    P(g, rpoly([(64, 60), (71, 60), (69, 80), (66, 80)], 2), "steel", sh=False, flat=True)
    grip = rpoly([(78, 62), (110, 58), (114, 112), (84, 116)], [3, 6, 6, 6])
    P(g, grip, "slate", bbox=(78, 58, 114, 116), gloss=True, crown=0.6)
    for k in range(5):
        y = 72 + k * 9
        I(g, f"M {76 + (y - 62) * 0.11} {y + 1.3} L {114 + (y - 58) * 0.074} {y - 1.3}", "#1E1129", w=1.6, op=0.55, clip=grip)
    P(g, rr(24, 52, 88, 14, 4), "slate", sh=True, bbox=(24, 52, 112, 66), gloss=False)
    slide = rr(10, 30, 104, 24, 7)
    P(g, slide, "steel", bbox=(10, 30, 114, 54), gloss=True, crown=0.7, shadow=RAMPS["slate"]["deep"])
    I(g, Shape().disc(17, 42, 3.4), "#26111F", op=0.9)
    P(g, rr(16, 25, 7, 7, 2), "steel", sh=True)
    P(g, rr(100, 25, 10, 7, 2), "steel", sh=True)
    P(g, rr(46, 37, 22, 7, 2.5), "slate", sh=False, flat=True)
    for x in range(86, 106, 4):
        I(g, f"M {x} 35 V 50", "#5C678F", w=1.8, op=0.8)
    I(g, "M 8 51 H 116", "#5C678F", w=1.6, op=0.5, clip=slide)
