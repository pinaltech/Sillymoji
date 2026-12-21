"""Water & air transport, hotel items (25)."""
import math
from objlib import *
from reg import sym
from travel.ground import plane_up, ground, wheel


def sea(g, y=100, h=18, x=4, w=120):
    P(g, rr(x, y, w, h, 8), "blue", sh=False, bbox=(x, y, x + w, y + h), crown=0.3)
    for xx in range(x + 10, x + w - 14, 30):
        I(g, f"M {xx} {y + 6} q 7 -5 14 0", "#E6FCFF", w=2.2, op=0.75)


@sym("1f6d9", "lighthouse: a tapering red-and-pearl striped tower on a violet rock base with a glass lantern room, a red cap and golden light beams")
def _(g):
    glow(g, 64, 34, 50, "#FFE03D", 0.25)
    for sgn in (-1, 1):
        soft(g, poly_d([(64, 34), (64 + sgn * 58, 22), (64 + sgn * 58, 46)]), "#FFE03D", 0.55, 2.4)
    tw = "M 46 104 L 53 42 H 75 L 82 104 Z"
    P(g, tw, "pearl", hem=True, bbox=(46, 42, 82, 104))
    for y0, y1 in ((44, 58), (72, 86)):
        P(g, poly_d([(40, y0), (88, y0), (88, y1), (40, y1)]), "red", sh=False, clip=tw, flat=True)
    P(g, rr(46, 40, 36, 5, 2), "slate", sh=True)
    P(g, rr(52, 24, 24, 17, 3), "glass", sh=False, crown=0.6)
    P(g, rpoly([(48, 26), (80, 26), (64, 8)], 3), "red", gloss=True)
    P(g, "M 18 118 C 24 98 40 96 52 100 H 82 C 98 96 108 104 112 118 Z", "rock", bbox=(18, 96, 112, 118))


@sym("2693", "anchor: a steel anchor with a ring at the top, a stock bar, a long shaft and a curved base ending in two pointed flukes")
def _(g):
    L(g, circle_d(64, 22, 8), 5, "steel", sh=False, bbox=(52, 10, 76, 34))
    L(g, "M 64 30 V 102", 9, "steel", sh=True)
    L(g, "M 44 44 H 84", 7, "steel", sh=False)
    L(g, "M 22 76 Q 26 108 64 108 Q 102 108 106 76", 9, "steel", sh=True)
    P(g, rpoly([(14, 78), (32, 78), (23, 60)], 3), "steel", sh=False)
    P(g, rpoly([(96, 78), (114, 78), (105, 60)], 3), "steel", sh=False)


@sym("1f6df", "ring buoy: a red lifebuoy ring with four pearl quarters and short rope loops, floating on a blue wave")
def _(g):
    cx, cy, r0, r1 = 64, 58, 22, 48
    def sector(a0, a1):
        p0 = arc_pt(cx, cy, r1, a0)
        p2 = arc_pt(cx, cy, r0, a1)
        return (f"M {f(p0[0])} {f(p0[1])} " + arc(cx, cy, r1, a0, a1, move=False) +
                f" L {f(p2[0])} {f(p2[1])} " + arc(cx, cy, r0, a1, a0, move=False) + " Z")
    for a0, ramp in ((-45, "red"), (45, "pearl"), (135, "red"), (225, "pearl")):
        P(g, sector(a0, a0 + 90), ramp, sh=(ramp == "red"), hem=(ramp == "pearl"), bbox=(cx - r1, cy - r1, cx + r1, cy + r1), gloss=(ramp == "red"))
    # Warm sand grab-rope looping gracefully outside each quadrant and tucked under 4 seam straps
    for a in (0, 90, 180, 270):
        p0 = arc_pt(cx, cy, r1 + 1, a - 45)
        pm = arc_pt(cx, cy, r1 + 10, a)
        p1 = arc_pt(cx, cy, r1 + 1, a + 45)
        L(g, f"M {f(p0[0])} {f(p0[1])} Q {f(pm[0])} {f(pm[1])} {f(p1[0])} {f(p1[1])}", 3.6, "sand", sh=False, flat=True)
    for a in (45, 135, 225, 315):
        pa = arc_pt(cx, cy, r0 - 1, a)
        pb = arc_pt(cx, cy, r1 + 2, a)
        L(g, f"M {f(pa[0])} {f(pa[1])} L {f(pb[0])} {f(pb[1])}", 4.2, "storm", hem=True, sh=False, flat=True)
    sea(g, 97, 19, x=6, w=116)


@sym("26f5", "sailboat: a red hull with two pearl triangular sails on a wooden mast, a little yellow pennant and a blue sea")
def _(g):
    P(g, rr(61, 12, 5, 84, 2), "wood", sh=True)
    P(g, "M 68 14 V 86 H 112 Z", "pearl", hem=True, sh=True)
    P(g, "M 59 28 V 86 H 18 Z", "pearl", hem=True, sh=True)
    P(g, rpoly([(66, 8), (80, 12), (66, 16)], 1.5), "yellow", sh=False, flat=True)
    P(g, "M 14 92 H 114 Q 108 110 90 110 H 38 Q 20 110 14 92 Z", "red", gloss=True)
    sea(g, 108, 12)


@sym("1f6f6", "canoe: an orange curved canoe floating on blue water with a wooden paddle laid across it")
def _(g):
    P(g, "M 6 70 C 30 108 98 108 122 70 C 98 82 30 82 6 70 Z", "orange", gloss=True, bbox=(6, 70, 122, 102))
    P(g, "M 14 72 C 36 84 92 84 114 72 C 92 78 36 78 14 72 Z", "brown", sh=False, flat=True)
    g.xf = R(-24, 64, 68)
    L(g, "M 24 68 H 98", 5, "wood", sh=True)
    P(g, rr(90, 58, 24, 20, 8), "wood", sh=True)
    g.xf = None
    sea(g, 92, 24, x=6, w=116)


@sym("1f6a4", "speedboat: a white-and-blue hull in left-facing side view with a raised bow, a glass windscreen, a white wake spraying behind it and a blue sea")
def _(g):
    for x, y, r_ in ((108, 92, 8), (96, 95, 6), (116, 84, 5)):
        P(g, circ(x, y, r_), "pearl", hem=True, sh=False)
    P(g, "M 8 62 H 74 L 92 48 H 108 Q 118 48 116 58 L 104 92 Q 102 98 94 98 H 36 Q 14 96 8 62 Z", "pearl", hem=True, gloss=True, bbox=(8, 48, 116, 98))
    P(g, "M 16 76 H 102 L 98 88 Q 96 94 88 94 H 34 Q 22 92 16 76 Z", "blue", sh=False, flat=True)
    P(g, rpoly([(60, 62), (74, 40), (92, 42), (92, 62)], 3), "glass", sh=True)
    P(g, rr(96, 30, 6, 20, 2), "steel", hem=True, sh=False)
    sea(g, 90, 26, x=6, w=116)


@sym("1f6f3", "passenger ship: a big navy hull with three tiers of white decks and rows of glass windows, a red funnel and a blue sea")
def _(g):
    P(g, rr(46, 18, 22, 24, 4), "red", sh=True)
    P(g, rr(46, 24, 22, 5, 1), "pearl", sh=False)
    P(g, rr(24, 40, 78, 18, 4), "pearl", hem=True, sh=True)
    P(g, rr(14, 56, 100, 20, 4), "pearl", hem=True, sh=True)
    windows(g, grid(30, 45, 6, 1, 8, 7, 11, 0) + grid(22, 61, 8, 1, 8, 8, 11, 0))
    P(g, "M 4 76 H 124 L 110 104 Q 106 110 98 110 H 30 Q 22 110 18 104 Z", "navy", gloss=True, bbox=(4, 76, 124, 110))
    P(g, rr(14, 82, 100, 4, 2), "red", sh=False, flat=True)
    sea(g, 108, 12)


@sym("26f4", "ferry: a wide red hull with a white two-deck superstructure, glass windows, a blue funnel with a white stripe and a lowered bow ramp")
def _(g):
    P(g, rr(78, 18, 18, 22, 4), "blue", sh=True)
    P(g, rr(78, 24, 18, 5, 1), "pearl", sh=False)
    P(g, rr(30, 38, 78, 22, 4), "pearl", hem=True, sh=True)
    P(g, rr(18, 58, 96, 20, 4), "pearl", hem=True, sh=True)
    windows(g, grid(38, 44, 7, 1, 8, 9, 10, 0) + grid(26, 64, 8, 1, 8, 8, 11, 0))
    P(g, "M 4 78 H 124 L 112 104 Q 108 110 100 110 H 30 Q 22 110 14 104 Z", "red", gloss=True, bbox=(4, 78, 124, 110))
    P(g, poly_d([(4, 78), (16, 78), (10, 100), (4, 90)]), "steel", sh=False)
    sea(g, 108, 12)


@sym("1f6e5", "motor boat: a sleek white yacht in left-facing side view with a teal stripe, a glass cabin with a pearl roof, a small flag and a white wake")
def _(g):
    for x, y, r_ in ((112, 98, 7), (100, 102, 5)):
        P(g, circ(x, y, r_), "pearl", hem=True, sh=False)
    P(g, "M 6 64 H 90 Q 118 64 120 80 L 112 96 Q 108 100 100 100 H 36 Q 12 96 6 64 Z", "pearl", hem=True, gloss=True, bbox=(6, 64, 120, 100))
    P(g, "M 12 82 H 114 L 110 92 Q 108 96 100 96 H 38 Q 22 94 12 82 Z", "teal", sh=False, flat=True)
    P(g, rr(36, 40, 56, 26, 8), "pearl", hem=True, sh=True)
    P(g, Shape().fill(rr(42, 46, 18, 14, 4)).fill(rr(64, 46, 20, 14, 4)), "glass", sh=False)
    I(g, "M 98 64 V 34", "#5C678F", w=2.4)
    P(g, rpoly([(98, 34), (112, 38), (98, 43)], 1.5), "red", sh=False, flat=True)
    sea(g, 100, 18)


@sym("1f6a2", "cargo ship: a red hull with a pearl bridge and funnel at the stern and stacks of coloured containers on deck, on a blue sea")
def _(g):
    cols = ("orange", "blue", "green", "yellow", "purple", "red")
    for i in range(3):
        for j in range(2):
            P(g, rr(14 + i * 24, 52 - j * 16, 22, 14, 2), cols[(i + j * 2) % 6], sh=True, flat=True)
    P(g, rr(88, 38, 28, 34, 3), "pearl", hem=True, sh=True)
    P(g, rr(92, 24, 20, 16, 3), "pearl", hem=True, sh=True)
    P(g, rr(96, 14, 12, 12, 2), "red", sh=False)
    windows(g, [(92, 28, 12, 8), (92, 46, 8, 7), (104, 46, 8, 7)])
    P(g, "M 4 70 H 122 L 108 100 Q 105 106 97 106 H 28 Q 20 106 16 100 Z", "red", gloss=True, bbox=(4, 70, 122, 106))
    P(g, rr(10, 76, 108, 5, 2), "pearl", sh=False, flat=True)
    sea(g, 106, 14)


# ----------------------------------------------------------------- air
@sym("1fa82", "parachute: a red-and-pearl panelled canopy dome over a tiny plum skydiver hanging from white cords")
def _(g):
    dome = "M 8 64 C 8 22 34 8 64 8 C 94 8 120 22 120 64 Q 104 54 92 64 Q 78 54 64 64 Q 50 54 36 64 Q 22 54 8 64 Z"
    P(g, dome, "red", bbox=(8, 8, 120, 64), gloss=True)
    for i, (x0, x1) in enumerate(((22, 50), (78, 106))):
        P(g, poly_d([(64, 6), (x1, 66), (x0, 66)]), "pearl", sh=False, clip=dome, flat=True)
    for x in (12, 36, 64, 92, 116):
        I(g, f"M {x} 60 L 64 96", "#6E7AA8", w=2.0, op=0.95)
    P(g, circ(64, 98, 6.5), "skin", sh=True)
    P(g, rr(57, 104, 14, 14, 5), "plum", sh=True)


@sym("1f4ba", "seat: a blue airline seat from the front with a headrest, a tall padded back, a cushion and two armrests on a steel base")
def _(g):
    # 3/4 view so it reads as a seat: back in front-view, seat cushion as a tilted top plane, armrests attached to the
    # sides of the back, legs on a steel rail (the front-on version read as a blob with stubs)
    P(g, rr(18, 104, 92, 8, 4), "steel", sh=True)
    for x in (38, 84):
        P(g, rr(x, 90, 6, 18, 3), "steel", sh=False)
    for x0 in (16, 88):
        P(g, rr(x0 + 4, 62, 6, 44, 3), "steel", sh=False)
        P(g, rr(x0, 54, 24, 11, 5.5), "slate", sh=True, bbox=(x0, 54, x0 + 24, 65))
    P(g, rr(34, 10, 60, 68, 16), "blue", sh=True, gloss=True, bbox=(34, 10, 94, 78))
    P(g, rr(42, 10, 44, 14, 6), "pearl", sh=False, hem=True)
    for k in range(2):
        I(g, f"M {44 + k * 0} {36 + k * 18} Q 64 {40 + k * 18} 84 {36 + k * 18}", "#2D32A6", w=2.0, op=0.35)
    P(g, "M 30 72 C 30 66 98 66 98 72 L 102 88 C 102 96 26 96 26 88 Z", "blue", sh=True, gloss=True, bbox=(26, 66, 102, 96))
    # armrests: drawn before the back so they grow out from behind its sides, padded top and a post down to the rail
    pass


@sym("1f681", "helicopter: a red helicopter in left-facing side view with a glass bubble canopy, a long tail boom, a spinning rotor on top and steel skids")
def _(g):
    L(g, "M 12 22 H 100", 5, "steel", sh=False)
    I(g, "M 64 22 V 40", "#5C678F", w=4)
    P(g, ell(46, 66, 36, 24), "red", bbox=(10, 42, 82, 90), gloss=True)
    P(g, "M 70 58 L 116 54 L 118 66 L 74 76 Z", "red", sh=True)
    P(g, rpoly([(110, 38), (122, 38), (120, 68), (112, 62)], 3), "red", sh=False)
    L(g, "M 116 36 V 68", 3.5, "steel", sh=False)
    P(g, Shape().fill(ell(30, 64, 18, 15)).tf(R(-8, 30, 64)), "glass", sh=False)
    L(g, "M 26 98 H 84 M 40 90 V 98 M 66 90 V 98", 5, "steel", sh=True)


@sym("1f69f", "suspension railway: a pearl train car hanging from an overhead steel rail on two arms, with a purple stripe, glass windows and a rounded nose at the left")
def _(g):
    P(g, rr(6, 10, 116, 10, 5), "steel", hem=True, sh=True)
    for x in (34, 94):
        P(g, rr(x - 3.5, 18, 7, 30, 2), "storm", hem=True, sh=False)
        P(g, circ(x, 14, 5), "slate", sh=False)
    P(g, rr(8, 44, 112, 52, 18), "pearl", hem=True, gloss=True)
    P(g, rr(10, 72, 108, 8, 3), "purple", sh=False, flat=True)
    P(g, sum((Shape().fill(rr(18 + i * 19, 52, 15, 16, 4)) for i in range(5)), Shape()), "glass", sh=False)


def cabin(g, ramp, x, y, w=40, h=30):
    P(g, rr(x - 3, y - 14, 6, 14, 2), "steel", sh=False)
    P(g, rr(x - w / 2, y, w, h, 8), ramp, sh=True, gloss=True)
    P(g, Shape().fill(rr(x - w / 2 + 5, y + 6, (w - 14) / 2, h - 14, 3)).fill(rr(x + 2, y + 6, (w - 14) / 2, h - 14, 3)), "glass", sh=False)


@sym("1f6a0", "mountain cableway: a red gondola cabin with glass windows hanging from a steel cable that climbs diagonally past a violet mountain")
def _(g):
    P(g, "M 4 118 L 52 50 L 78 84 L 94 66 L 124 118 Z", "rock", sh=True)
    P(g, "M 52 50 L 42 66 L 48 62 L 54 70 L 60 62 Z", "pearl", hem=True, sh=False)
    I(g, "M 4 54 L 124 8", "#5C678F", w=3.2)
    I(g, "M 4 62 L 124 16", "#5C678F", w=3.2)
    g.xf = R(-21, 64, 40)
    cabin(g, "red", 64, 54, 44, 34)
    g.xf = None


@sym("1f6a1", "aerial tramway: a big blue cabin with wide glass windows hanging from a steel cable running across the sky between two supports")
def _(g):
    P(g, rr(6, 40, 8, 78, 2), "steel", sh=True)
    P(g, rr(114, 40, 8, 78, 2), "steel", sh=True)
    I(g, "M 8 30 H 120 M 8 38 H 120", "#5C678F", w=3)
    P(g, rr(58, 16, 12, 28, 3), "steel", sh=False)
    P(g, rr(24, 44, 80, 50, 14), "blue", sh=True, gloss=True)
    P(g, Shape().fill(rr(32, 52, 20, 22, 4)).fill(rr(56, 52, 16, 22, 4)).fill(rr(76, 52, 20, 22, 4)), "glass", sh=False)
    P(g, rr(26, 80, 76, 5, 2), "pearl", sh=False, flat=True)


@sym("1f6f0", "satellite: a gold body with a steel dish and two blue solar-panel wings with white grid lines, tilted diagonally")
def _(g):
    g.xf = R(-35, 64, 64)
    for sgn in (-1, 1):
        x = 64 + sgn * 38
        P(g, rr(x - 22, 44, 44, 40, 3), "blue", sh=True, bbox=(x - 22, 44, x + 22, 84))
        I(g, f"M {x - 7} 44 V 84 M {x + 7} 44 V 84 M {x - 22} 57 H {x + 22} M {x - 22} 71 H {x + 22}", "#E6FCFF", w=1.4, op=0.8)
    P(g, rr(40, 62, 48, 5, 2), "steel", sh=False)
    P(g, rr(46, 48, 36, 32, 8), "gold", sh=True, gloss=True)
    P(g, Shape().fill("M 52 84 Q 64 110 76 84 Z"), "steel", sh=True)
    L(g, "M 64 96 V 108", 4, "steel", sh=False)
    P(g, circ(64, 110, 4), "red", sh=False, flat=True)
    L(g, "M 64 48 V 30", 3.5, "steel", sh=False)
    P(g, circ(64, 28, 4), "red", sh=False, flat=True)
    g.xf = None


@sym("1f680", "rocket: a pearl rocket with a red nose cone and fins and a round glass porthole, blasting off diagonally up and to the right on a fiery flame")
def _(g):
    g.xf = mm(R(45, 64, 64), S(0.9, 0.9, 64, 64))
    glow(g, 64, 112, 40, "#FF832B", 0.4)
    P(g, "M 64 124 C 54 112 52 100 56 92 H 72 C 76 100 74 112 64 124 Z", "flame", sh=False, flat=True)
    P(g, "M 64 116 C 58 108 58 100 60 94 H 68 C 70 100 70 108 64 116 Z", "fire", sh=False, flat=True)
    P(g, "M 46 100 C 38 96 34 84 34 70 L 50 78 Z", "red", sh=True)
    P(g, "M 82 100 C 90 96 94 84 94 70 L 78 78 Z", "red", sh=True)
    P(g, "M 64 4 C 86 20 86 60 82 100 H 46 C 42 60 42 20 64 4 Z", "pearl", hem=True, gloss=True, bbox=(42, 4, 86, 100))
    P(g, "M 64 4 C 74 12 80 22 82 32 H 46 C 48 22 54 12 64 4 Z", "red", sh=False)
    P(g, circ(64, 54, 11), "steel", sh=False)
    P(g, circ(64, 54, 8), "glass", sh=False, crown=0.8)
    P(g, rr(52, 90, 24, 8, 3), "steel", sh=False)
    g.xf = None


@sym("1f6f8", "flying saucer: a steel disc with a glass dome, a ring of yellow rim lights and a soft lime-green tractor beam beaming down")
def _(g):
    soft(g, poly_d([(44, 70), (84, 70), (106, 118), (22, 118)]), "#B6EB3F", 0.55, 3)
    P(g, "M 38 54 C 38 22 90 22 90 54 Z", "glass", bbox=(38, 26, 90, 54), crown=0.7, sh=True)
    P(g, ell(64, 62, 58, 17), "steel", bbox=(6, 45, 122, 79), gloss=True)
    P(g, ell(64, 70, 36, 7), "slate", sh=False, flat=True)
    for x in (20, 36, 52, 76, 92, 108):
        I(g, Shape().disc(x, 63 + (4 if 40 < x < 88 else 0) * 0 + (2 if x in (36, 92) else 0), 3.3), "#FFE03D")
    glow(g, 64, 62, 56, "#FFE03D", 0.12)


@sym("1f6ce", "bellhop bell: a polished gold dome bell with a round knob on top, a gold plate base and a tiny call button")
def _(g):
    P(g, rr(58, 24, 12, 12, 3), "gold", sh=False)
    P(g, circ(64, 21, 6), "gold", sh=True)
    P(g, "M 18 92 C 18 52 38 38 64 38 C 90 38 110 52 110 92 Z", "gold", bbox=(18, 38, 110, 92), gloss=True, crown=0.7)
    P(g, rr(8, 90, 112, 14, 7), "gold", sh=True)
    P(g, ell(64, 112, 44, 5), "wood", sh=False)
    HL(g, "M 34 80 C 34 62 42 52 54 48", 5, 0.7)


@sym("1f9f3", "luggage: a brown suitcase with gold corner caps and latches, two wooden-tan straps, a dark carry handle and small wheels")
def _(g):
    P(g, rr(52, 18, 24, 6, 3), "slate", sh=False)
    L(g, "M 46 40 V 28 Q 46 20 54 20 H 74 Q 82 20 82 28 V 40", 6, "slate", sh=True, flat=True)
    P(g, rr(18, 38, 92, 74, 12), "brown", gloss=True, bbox=(18, 38, 110, 112))
    for x in (38, 84):
        P(g, rr(x, 38, 8, 74, 2), "wood", sh=False, flat=True)
    P(g, rr(56, 60, 16, 12, 3), "gold", sh=True)
    I(g, Shape().disc(64, 66, 2), "#A64E29")
    for x in (28, 90):
        P(g, circ(x + 6, 117, 4.5), "slate", sh=False)
