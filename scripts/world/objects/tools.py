"""Tools (28), science (7) and medical (7)."""
import math
from objlib import *
from reg import sym


STEEL_DARK = dict(metal=True, highlight="#DCE4F8", core="#B8C6E8", falloff="#7987B0", deep="#4D5880", bounce="#9CA8FF")
RIM = (1.2, 1.5)  # dark_rim offset for slate parts about 10px wide


def grain(g, part, *xs):
    """Lengthwise wood grain, clipped to a handle drawn upright."""
    I(g, " ".join(f"M {x} -10 V 138" for x in xs), RAMPS["wood"]["deep"], w=1, op=0.27, clip=part)


def wraps(g, part, ys, ramp, x0=40, x1=90):
    """Turns of a wound grip on a handle drawn upright."""
    I(g, " ".join(f"M {x0} {y - 0.14 * (x1 - x0)} L {x1} {y + 0.14 * (x1 - x0)}" for y in ys), RAMPS[ramp]["deep"], w=1.7, op=0.34, clip=part)


def hammer_shape(g, ramp="steel", handle="wood", hem=False):
    P(g, rr(57, 36, 14, 84, 5), handle, sh=True)
    grain(g, rr(57, 36, 14, 84, 5), 61.4, 66.8)
    P(g, "M 14 14 Q 14 8 22 8 H 96 Q 104 8 104 14 V 36 Q 104 42 96 42 H 22 Q 14 42 14 36 Z", ramp, hem=hem, bbox=(14, 8, 104, 42), gloss=True)
    P(g, rr(88, 6, 18, 38, 4), "slate", sh=False, flat=True)


@sym("1f528", "hammer: a steel hammer head with a dark striking face on a wooden handle with lengthwise grain, tilted diagonally")
def _(g):
    g.place = T(-9, 3)
    g.xf = mm(R(38, 64, 64), S(0.92, 0.92, 64, 64))
    hammer_shape(g)
    g.xf = None


def axe_shape(g):
    P(g, rr(60, 14, 10, 108, 4), "wood", sh=True)
    grain(g, rr(60, 14, 10, 108, 4), 63.2, 66.8)
    blade = "M 64 18 H 78 C 90 18 100 13 106 6 Q 109 3 111 7 C 122 24 122 44 111 61 Q 109 65 106 62 C 100 53 90 47 78 46 H 64 Z"
    P(g, blade, "steel", bbox=(64, 4, 120, 64), gloss=True)
    I(g, "M 105 -2 V 7.5 C 114 24 114 44 105 60.5 V 70 H 128 V -2 Z", "#FFFFFF", op=0.6, clip=blade)
    P(g, rr(54, 12, 22, 40, 5), "slate", sh=True, flat=True)


@sym("1fa93", "axe: a steel axe blade with a curved sharp edge on a dark head collar mounted on a long wooden handle with lengthwise grain, tilted diagonally")
def _(g):
    g.xf = R(-32, 64, 64)
    axe_shape(g)
    g.xf = None


def pick_head(g, w, y0, tip, th):
    """Curved steel head `th` thick at the eye; both edges run out into its two points."""
    x = lambda k: f(64 + k * w)
    d = (f"M {x(-1)} {tip} C {x(-.62)} {y0 - 2} {x(-.3)} {y0} 64 {y0} C {x(.3)} {y0} {x(.62)} {y0 - 2} {x(1)} {tip} Q {f(64 + w + .6)} {tip + 2.4} {f(62 + w)} {tip + 1.6} "
         f"C {x(.6)} {y0 + th + 4} {x(.32)} {y0 + th} 64 {y0 + th} C {x(-.32)} {y0 + th} {x(-.6)} {y0 + th + 4} {f(66 - w)} {tip + 1.6} Q {f(63.4 - w)} {tip + 2.4} {x(-1)} {tip} Z")
    P(g, d, STEEL_DARK, hem=True, bbox=(64 - w, y0, 64 + w, tip + 2), gloss=True)


@sym("26cf", "pick: a curved steel pickaxe head tapering to a point at each end, with a dark collar on a long wooden handle with lengthwise grain, tilted diagonally")
def _(g):
    g.place = mm(T(-7.9, 3), S(0.92, 0.92, 64, 64))
    g.xf = R(38, 64, 64)
    handle = rr(58, 12, 12, 122, 5)
    P(g, handle, "wood", sh=True)
    grain(g, handle, 61.7, 66.4)
    pick_head(g, 56, 2, 34, 13.5)
    P(g, rr(54.5, -0.5, 19, 18, 4), "slate", sh=True, flat=True)
    g.xf = None


@sym("2692", "hammer and pick: a steel hammer and a steel pickaxe with pointed ends, equal in length and crossed at right angles on wooden handles with lengthwise grain")
def _(g):
    g.place = mm(T(1.5, 2.4), S(0.94, 0.94, 64, 64))
    handle = rr(58, 2, 12, 132, 5)
    g.xf = R(-45, 64, 64)
    P(g, handle, "wood", sh=True)
    grain(g, handle, 61.7, 66.4)
    P(g, rr(46, 1, 34, 24, 4), STEEL_DARK, hem=True, gloss=True)
    P(g, rr(41, -1, 10, 28, 3.5), "slate", sh=False, flat=True)
    g.xf = R(45, 64, 64)
    P(g, handle, "wood", sh=True)
    grain(g, handle, 61.7, 66.4)
    pick_head(g, 40, 3, 26, 12.5)
    P(g, rr(55, 0.5, 18, 18, 4), "slate", sh=True, flat=True)
    g.xf = None


def wrench_shape(g):
    P(g, rr(56, 30, 16, 76, 4), "steel", sh=True, bbox=(36, 6, 92, 122), gloss=True)
    I(g, rr(60.5, 53, 7, 40, 3.5), "#5C678F", op=0.2)
    # one head: round boss with a square-ish mouth cut into the top, tapering into the shaft
    jaw = ("M 56 46 C 44 42 36 34 36 22 C 36 12 42 6 50 4 L 54 20 C 56 24 72 24 74 20 L 78 4 "
           "C 86 6 92 12 92 22 C 92 34 84 42 72 46 Z")
    P(g, jaw, "steel", bbox=(36, 4, 92, 46), gloss=True)
    P(g, Shape().fill(circle_d(64, 112, 14) + " " + circle_d(64, 112, 6), eo=True), "steel", sh=True, bbox=(46, 98, 82, 126))


@sym("1f527", "wrench: a steel open-end spanner with a rounded jaw at the top, a shallow channel along the shaft and a ring end with a hole at the bottom, tilted diagonally")
def _(g):
    g.xf = mm(R(40, 64, 64), S(0.94, 0.94, 64, 64))
    wrench_shape(g)
    g.xf = None


@sym("1f6e0", "hammer and wrench: a steel hammer and a steel wrench crossed in an X, with wooden and steel handles")
def _(g):
    g.xf = mm(R(-42, 64, 64), S(0.84, 0.84, 64, 64))
    hammer_shape(g)
    g.xf = mm(R(42, 64, 64), S(0.84, 0.84, 64, 64))
    wrench_shape(g)
    g.xf = None


def sword(g, ramp_guard="gold"):
    P(g, "M 64 -8 L 76 14 V 82 H 52 V 14 Z", "steel", sh=True, bbox=(52, -6, 76, 82), gloss=True)
    I(g, "M 64 -6 L 65.4 14 V 82 H 62.6 V 14 Z", "#92A0C4", op=0.7)
    P(g, rr(30, 80, 68, 13, 6.5), ramp_guard, sh=True)
    P(g, rr(56, 91, 16, 27, 4), "brown", sh=True)
    wraps(g, rr(56, 91, 16, 27, 4), (96.5, 102.5, 108.5), "brown", 52, 76)
    P(g, circ(64, 118, 9), ramp_guard, sh=True)


@sym("1f5e1", "dagger: a short steel blade with a centre ridge, a gold crossguard, a wrapped brown grip and a gold pommel, pointing up and to the right")
def _(g):
    g.xf = R(45, 64, 64)
    P(g, "M 64 -2 L 78 24 L 77 74 H 51 L 50 24 Z", "steel", sh=True, bbox=(50, -2, 78, 74), gloss=True)
    I(g, "M 64 0 L 65.5 24 V 74 H 62.5 V 24 Z", "#92A0C4", op=0.7)
    P(g, rr(27, 72, 74, 15, 7.5), "gold", sh=True)
    P(g, rr(54.5, 85, 19, 32, 4), "brown", sh=True)
    wraps(g, rr(54.5, 85, 19, 32, 4), (91.5, 97.5, 103.5), "brown", 50, 78)
    P(g, circ(64, 117, 11), "gold", sh=True)
    g.xf = None
    g.place = (1.14, 0, 0, 1.14, 64 - 1.14 * 62, 64 - 1.14 * 66)


@sym("2694", "crossed swords: two steel swords with gold crossguards and wrapped brown grips crossed in an X, tips pointing up")
def _(g):
    for a in (-38, 38):
        g.xf = mm(R(a, 64, 68), S(0.9, 0.9, 64, 68))
        sword(g)
        g.xf = None
    g.place = (1.13, 0, 0, 1.13, 64 - 1.13 * 64, 64 - 1.13 * 63)


@sym("1f4a3", "bomb: a round dark violet bomb with a steel cap, a curved sand-coloured fuse and a bright yellow-orange spark")
def _(g):
    glow(g, 105, 22, 18, "#FFB326", 0.5)
    L(g, "M 93 39 C 104 33 95 22 106 21", 5, "sand", sh=False)
    P(g, spark_d(107, 21, 11, 2), "yellow", sh=False, flat=True)
    g.xf = R(45, 58, 76)
    P(g, rr(45, 21, 26, 18, 5), "steel", sh=True)
    g.xf = None
    P(g, circ(58, 76, 44), "slate", bbox=(14, 32, 102, 120), gloss=True, crown=0.7)
    HL(g, arc(58, 76, 34, 200, 250), 5, 0.7)

@sym("1fa83", "boomerang: an orange boomerang with its elbow at the top, two arms tapering to round tips and a red painted elbow edged in cream")
def _(g):
    g.place = mm(T(-11, -4.5), S(0.96, 0.96, 64, 64))
    g.xf = mm(R(-20, 64, 64), T(0, 0))
    body = tube_outline_d([((14, 98), (26, 70), (42, 44), (56, 32)), ((56, 32), (62, 27.5), (66, 27.5), (72, 32)), ((72, 32), (86, 44), (102, 70), (114, 98))],
                          [(0, 14), (0.42, 26), (0.58, 26), (1, 14)])
    P(g, Shape().fill(body).disc(14, 98, 7).disc(114, 98, 7), "orange", bbox=(6, 14, 122, 106), sh=True)
    for w, c in ((23, "#FFF3EC"), (16, "#E23B40")):
        I(g, f"M {64 - w} 0 H {64 + w} V 90 H {64 - w} Z", c, clip=body)
    g.xf = None


@sym("1f3f9", "bow and arrow: a curved wooden bow with a wrapped brown grip, a crisp periwinkle string and an arrow with a steel head and red feathers, pointing up and to the right")
def _(g):
    g.xf = R(-34, 64, 64)
    # drawn bow: the limbs bulge toward the arrowhead and the string is pulled back to the nock
    I(g, "M 46 12 L 20 64 L 46 116", "#8C99C9", w=2.6, op=0.95)
    L(g, "M 46 12 C 88 34 88 94 46 116", 8, "wood", sh=True, flat=False)
    grip = rr(72, 51, 11, 26, 1.2)
    P(g, grip, "brown", sh=True)
    wraps(g, grip, (56, 72), "brown", 68, 87)
    P(g, rr(20, 61.5, 92, 5, 2.5), "sand", sh=True)
    P(g, rpoly([(124, 64), (106, 54), (106, 74)], 2), STEEL_DARK, hem=True, sh=True)
    for s in (-1, 1):
        P(g, rpoly([(x, 64 + s * y) for x, y in ((21, 1), (14, 11), (33, 11), (47, 1))], 3), "red", sh=False, flat=True)
    g.xf = None
    g.place = T(0, -10)


@sym("1f6e1", "shield: a blue heater shield with a riveted gold border, a pearl vertical band and a gold star at its centre")
def _(g):
    d = "M 14 18 Q 40 26 64 8 Q 88 26 114 18 V 62 C 114 92 90 110 64 122 C 38 110 14 92 14 62 Z"
    P(g, d, "gold", bbox=(14, 8, 114, 122), gloss=True)
    inner = "M 24 28 Q 44 34 64 20 Q 84 34 104 28 V 62 C 104 86 84 102 64 112 C 44 102 24 86 24 62 Z"
    P(g, inner, "blue", sh=False, bbox=(24, 20, 104, 112), gloss=True)
    P(g, rr(56, 14, 16, 104, 0), "pearl", sh=False, clip=inner, flat=True)
    P(g, star_d(64, 64, 18, 0.46, 5, 3), "gold", sh=True, shadow=RAMPS["blue"]["deep"])
    rivets = Shape()
    for x, y in ((64, 14.5), (19, 24), (109, 24), (19, 62), (109, 62), (35, 96), (93, 96), (64, 117)):
        rivets.disc(x, y, 1.9)
    I(g, rivets, RAMPS["gold"]["deep"], op=0.55)


@sym("1fa9a", "carpentry saw: a steel tapered blade with a row of sharp teeth along the lower edge and a red handle with a finger hole and two brass bolts, tilted diagonally")
def _(g):
    g.xf = R(-24, 64, 64)
    teeth = "".join(f" L {x - 5} 82 L {x - 10} 91" for x in range(118, 48, -10))
    P(g, f"M 32 50 L 115 38 Q 118 38 118 41 V 91{teeth} L 43 82 H 32 Z", "steel", sh=True, bbox=(32, 38, 118, 91), gloss=True)
    P(g, Shape().fill(rr(4, 34, 34, 56, 12) + " " + rr(12, 48, 17, 26, 8), eo=True), "red", sh=True, bbox=(4, 34, 38, 90), gloss=True)
    I(g, Shape().disc(31, 44, 2.2).disc(31, 80, 2.2), "#FFCF38")
    g.xf = None


@sym("1fa9b", "screwdriver: a red fluted handle with a steel shaft and a flat tip, pointing down and to the left")
def _(g):
    g.xf = R(45, 64, 64)
    P(g, rr(48, 4, 32, 54, 13), "red", sh=True, bbox=(48, 4, 80, 58), gloss=True)
    for x in (54, 62, 70, 78):
        I(g, f"M {x - 3} 12 V 50", "#9C1143", w=2, op=0.5)
    P(g, rr(60, 56, 8, 54, 3), "steel", sh=True)
    P(g, poly_d([(60, 106), (68, 106), (68, 122), (64, 124), (60, 122)]), "steel", sh=False)
    P(g, rr(56, 52, 16, 6, 3), "slate", sh=False, flat=True)
    g.xf = None


@sym("1f529", "nut and bolt: a steel hexagonal nut with a round hole at the upper left and a steel bolt with a hex head and threaded shaft at the lower right, both hexagons with a round chamfer line")
def _(g):
    hexd = lambda cx, cy, r_: rpoly([(cx + r_ * math.cos(math.radians(60 * i + 30)), cy + r_ * math.sin(math.radians(60 * i + 30))) for i in range(6)], 4)
    g.xf = R(35, 78, 82)
    P(g, rr(68, 60, 20, 54, 3), "steel", sh=True)
    I(g, " ".join(f"M 64 {y - 0.6} L 92 {y + 3.6}" for y in range(82, 110, 6)), "#5C678F", w=1.8, op=0.8, clip=rr(68, 60, 20, 54, 3))
    P(g, hexd(78, 56, 24), "steel", sh=True, bbox=(54, 32, 102, 80), gloss=True)
    I(g, Shape().ring(78, 56, 19.2, 1.4), "#5C678F", op=0.35)
    g.xf = None
    P(g, Shape().fill(hexd(37, 40, 30) + " " + circle_d(37, 40, 12.5), eo=True), "steel", sh=True, bbox=(7, 10, 67, 70), gloss=True)
    I(g, Shape().ring(37, 40, 24, 1.4), "#5C678F", op=0.35)
    I(g, Shape().ring(37, 40, 13, 2), "#5C678F", op=0.6)


@sym("2699", "gear: a steel cog with eight chunky teeth, a round hub hole and an inner ring, with a bright sheen at the upper left")
def _(g):
    pts = []
    for i in range(8):
        a = i * 45
        for da, R_ in ((-17, 40), (-10, 56), (10, 56), (17, 40)):
            ang = math.radians(a + da - 90)
            pts.append((64 + R_ * math.cos(ang), 64 + R_ * math.sin(ang)))
    P(g, Shape().fill(rpoly(pts, 3) + " " + circle_d(64, 64, 17), eo=True), "steel", bbox=(8, 8, 120, 120), gloss=True, crown=0.7)
    I(g, Shape().ring(64, 64, 30, 3), "#5C678F", op=0.5)
    I(g, Shape().ring(64, 64, 17.5, 2.4), "#5C678F", op=0.7)


@sym("1f5dc", "clamp: a blue C-shaped clamp frame with a shallow channel along it, a steel threaded screw passing through the lower jaw, a flat pressure pad at its top and a red T-handle below")
def _(g):
    P(g, rr(72, 42, 9, 74, 2), "steel", sh=True)
    I(g, " ".join(f"M 69 {y + 1.7} L 84 {y - 1.7}" for y in range(50, 112, 6)), "#5C678F", w=1.6, op=0.7, clip=rr(72, 42, 9, 74, 2))
    P(g, rr(66, 22, 21, 9, 3), "steel", sh=True)
    L(g, "M 94 18 H 42 Q 24 18 24 36 V 76 Q 24 94 42 94 H 94", 15, "blue", sh=True, bbox=(16, 10, 102, 102))
    I(g, "M 91 18 H 42 Q 24 18 24 36 V 76 Q 24 94 42 94 H 91", RAMPS["blue"]["deep"], w=4.5, op=0.17)
    P(g, rr(62, 38, 29, 9, 4), "steel", sh=True)
    P(g, rr(66, 99, 21, 7, 3), "steel", sh=True)
    P(g, rr(52, 111, 49, 9, 4.5), "red", sh=True)


@sym("2696", "balance scale: a gold scale with a central pillar on a base, one straight tilted beam turning on a pivot, and two pans hanging from its ends, the left one lower")
def _(g):
    P(g, rr(58, 22, 12, 94, 4), "gold", sh=True, bbox=(58, 22, 70, 110))
    P(g, rr(36, 108, 56, 10, 5), "gold", sh=True)
    P(g, circ(64, 16, 8), "gold", sh=True)
    pans = ((28, 35, 95), (100, 25, 85))
    for cx, by, cy in pans:
        I(g, f"M {cx - 15} {cy - 3} L {cx} {by} L {cx + 15} {cy - 3}", "#E38D1E", w=2.4)
    P(g, Shape().line(21, 36, 107, 24, 8.5), "gold", sh=True)
    I(g, Shape().disc(64, 30, 2.6), RAMPS["gold"]["deep"], op=0.6)
    for cx, by, cy in pans:
        P(g, f"M {cx - 19} {cy - 4} H {cx + 19} Q {cx + 21} {cy - 4} {cx + 20} {cy - 1} Q {cx + 15} {cy + 12} {cx} {cy + 12} Q {cx - 15} {cy + 12} {cx - 20} {cy - 1} Q {cx - 21} {cy - 4} {cx - 19} {cy - 4} Z", "gold", sh=True, gloss=True)


@sym("1f9af", "white cane: a long white mobility cane with red reflective bands, a crooked grip at the top and a rounded steel tip, tilted diagonally")
def _(g):
    g.place = T(-10, 0)
    g.xf = R(32, 64, 64)
    P(g, rr(60, 14, 8, 104, 4), "pearl", hem=True, sh=True, bbox=(60, 14, 68, 118))
    for y in (50, 66, 82):
        P(g, rr(60, y, 8, 9, 0), "red", sh=False, flat=True)
    # the filled block squares off the round cap where the grip meets the shaft
    grip = Shape().stroke("M 64 18 C 64 0 90 0 90 20", 8).fill(rr(60, 17, 8, 8, 0))
    P(g, grip, "slate", sh=True, flat=True)
    dark_rim(g, grip, op=0.45, k=RIM)
    P(g, circ(64, 118, 4.6), "steel", sh=False)
    g.xf = None


@sym("1f517", "link: two interlocked rounded steel chain links, one upright and one lying across it, tilted diagonally")
def _(g):
    g.xf = R(45, 64, 64)
    a, abb = rrect_d(40, 14, 34, 62, 17), (33, 7, 81, 83)
    L(g, a, 12, "steel", sh=True, bbox=abb)
    L(g, rrect_d(54, 52, 34, 62, 17), 12, "storm", sh=True, bbox=(47, 45, 95, 121))
    # weave: the first link comes back over the second at their lower crossing
    L(g, a, 12, "steel", sh=False, bbox=abb, clip=rr(38, 62, 26, 26, 0))
    g.xf = None


def chain_strand(g, x, y0, n, steel, dark):
    """Real chain: long links seen face on, joined by links seen edge on that pass round both of their ends."""
    for i in range(n):
        y = y0 + i * 40
        L(g, rrect_d(x - 10.5, y, 21, 33, 10.5), 7, steel, hem=True, sh=False, bbox=(x - 15, y - 4, x + 15, y + 37), flat=False)
        HL(g, f"M {x - 11.5} {y + 10} V {y + 23}", 1.8, 0.8, blur=0.5)
    for i in range(n - 1):
        y = y0 + i * 40 + 25
        P(g, rr(x - 4.2, y, 8.4, 23, 4.2), dark, sh=True, bbox=(x - 5, y, x + 5, y + 23))


@sym("26d3", "chains: two steel chains hanging side by side, each made of long links joined by links turned edge on")
def _(g):
    dark = dict(metal=True, highlight="#C8D3ED", core="#8E9DC8", falloff="#5C6A96", deep="#38426A", bounce="#9CA8FF")
    g.xf = R(10, 64, 64)
    chain_strand(g, 42, 6, 3, STEEL_DARK, dark)
    chain_strand(g, 86, 6, 3, STEEL_DARK, dark)
    g.xf = None


@sym("26d3-200d-1f4a5", "two steel strands pulled apart, the link between them snapped into two jagged halves that fly away from each other in front of a big orange and yellow burst, with glowing sparks and metal splinters")
def _(g):
    dark = dict(metal=True, highlight="#C8D3ED", core="#8E9DC8", falloff="#5C6A96", deep="#38426A", bounce="#9CA8FF")
    import random
    rnd = random.Random(26)

    def burst(r0, r1, n, turn):
        return rpoly([(64 + (r1 * rnd.uniform(0.82, 1.12) if k % 2 == 0 else r0) * math.cos(math.radians(turn + k * 180 / n)),
                       64 + (r1 * rnd.uniform(0.82, 1.12) if k % 2 == 0 else r0) * math.sin(math.radians(turn + k * 180 / n))) for k in range(2 * n)], 1.6)
    glow(g, 64, 64, 50, "#FF832B", 0.5)
    P(g, burst(24, 45, 11, 8), "orange", sh=False, bbox=(20, 20, 108, 108), gloss=False)
    P(g, burst(16, 31, 10, 20), "yellow", sh=False, bbox=(34, 34, 94, 94), gloss=False)
    P(g, burst(8, 17, 8, 0), "cream", sh=False, flat=True)
    for s in (-1, 1):
        # each half: whole link, edge-on link, then half of the broken link, pushed out and twisted away from the break
        g.xf = mm(R(45 if s > 0 else 225, 64, 64), R(5, 64, 30))
        half = "M 53.5 48 V 34 C 53.5 20 74.5 20 74.5 34 V 43"
        L(g, half, 7.4, STEEL_DARK, hem=True, sh=False, bbox=(49, 18, 79, 52), flat=False)
        I(g, rpoly([(49.4, 47), (51.6, 53), (53.6, 48.5), (55.6, 54), (57.6, 47)], 0.5), "#FFE9A0")
        I(g, rpoly([(70.4, 42), (72.6, 48), (74.4, 43.5), (76.6, 49), (78.6, 42)], 0.5), "#FFE9A0")
        L(g, rrect_d(53.5, -24, 21, 33, 10.5), 7.4, STEEL_DARK, hem=True, sh=False, bbox=(49, -28, 79, 13), flat=False)
        P(g, rr(59.8, 1, 8.4, 26, 4.2), dark, sh=False, bbox=(59, 1, 69, 27))
        g.xf = None
    for x, y, x1, y1 in ((36, 34, 26, 24), (94, 92, 103, 102), (28, 52, 16, 48), (100, 76, 112, 80), (50, 24, 46, 12), (78, 104, 82, 116)):
        I(g, f"M {x} {y} L {x1} {y1}", "#FFB326", w=4)
    for x, y, a in ((22, 38, 20), (106, 90, 40), (40, 14, 70)):
        P(g, Shape().fill(rpoly([(x - 4, y + 3), (x + 4, y + 2), (x + 1, y - 5)], 0.8)).tf(R(a, x, y)), dark, sh=False, flat=True)


@sym("1fa9d", "hook: a steel hook with an eye ring at the top, a straight shank and a curved barbed end")
def _(g):
    L(g, "M 64 30.6 V 78 C 64 108 104 108 104 78 V 76", 12, "steel", sh=True, bbox=(52, 8, 112, 112))
    L(g, circle_d(64, 18, 9), 6, "steel", sh=True)
    P(g, "M 104 48 C 108 56 110 63 110 72 V 78 H 98 V 72 L 87 82 C 89 70 95 57 104 48 Z", "steel", sh=False, bbox=(52, 8, 112, 112))
    g.place = T(-18, 0)

@sym("1f9f0", "toolbox: a red metal toolbox with a dark carry handle, a dark seam under the lid, a steel lock flanked by two steel catches, and two pressed grooves across the front")
def _(g):
    handle = "M 38 40 V 24 Q 38 14 48 14 H 80 Q 90 14 90 24 V 40"
    L(g, handle, 8, "slate", sh=True, flat=True)
    dark_rim(g, Shape().stroke(handle, 8), op=0.45, k=RIM)
    P(g, rr(8, 38, 112, 74, 10), "red", gloss=True)
    P(g, rr(8, 38, 112, 26, 10), "red", sh=False, gloss=True)
    P(g, rr(8, 62, 112, 7, 0), "plum", sh=False, flat=True)
    I(g, "M 0 85 H 128 M 0 97 H 128", RAMPS["red"]["deep"], w=2, op=0.3, clip=rr(8, 38, 112, 74, 10))
    P(g, rr(52, 58, 24, 16, 4), "steel", sh=True)
    I(g, Shape().disc(64, 66, 2.6), "#5C678F")
    for x in (26, 102):
        P(g, rr(x - 4, 56, 8, 18, 2.5), "steel", sh=True)


@sym("1f9f2", "magnet: a red U-shaped horseshoe magnet with silver-white tips, tilted")
def _(g):
    g.place = T(-6, -1.5)
    g.xf = R(-25, 64, 64)
    L(g, "M 34 92 V 56 C 34 10 94 10 94 56 V 92", 22, "red", bbox=(16, 12, 112, 112), sh=True)
    P(g, rr(22, 86, 24, 26, 3), "steel", sh=True)
    P(g, rr(82, 86, 24, 26, 3), "steel", sh=True)
    g.xf = None


@sym("1fa9c", "ladder: a wooden ladder with two long grained rails and six paler rungs set between them, tilted slightly")
def _(g):
    g.xf = R(18, 64, 64)
    # the rungs run into the rails
    for y in range(18, 116, 18):
        P(g, rr(44, y, 46, 8, 0), "sand", sh=True, bbox=(38, y, 96, y + 8))
    for x in (38, 86):
        P(g, rr(x, 4, 10, 120, 4), "wood", sh=True)
        grain(g, rr(x, 4, 10, 120, 4), x + 3.2, x + 6.8)
    g.xf = None


@sym("1fa8f", "shovel: a brushed-steel pointed spade blade with a straight wooden shaft with lengthwise grain solidly joined to a closed D-grip handle, tilted diagonally")
def _(g):
    g.xf = R(32, 64, 64)
    L(g, "M 48 14 H 80 Q 84 14 84 22 Q 84 32 72 32 H 56 Q 44 32 44 22 Q 44 14 48 14 Z", 7, "wood", sh=True, flat=False)
    P(g, rr(59.5, 30, 9, 54, 4), "wood", sh=True)
    grain(g, rr(59.5, 30, 9, 54, 4), 62.4, 65.6)
    P(g, "M 44 82 H 84 L 82 100 C 80 110 72 118 64 122 C 56 118 48 110 46 100 Z", STEEL_DARK, hem=True, sh=True, bbox=(44, 82, 84, 122), gloss=True)
    P(g, rr(54, 76, 20, 12, 4), "slate", sh=False)
    HL(g, "M 64 90 V 114", 2.6, 0.5)
    g.xf = None


# ----------------------------------------------------------------- science
@sym("2697", "alembic: a round-bottomed glass flask holding red liquid with a long neck, joined by a curved tube to a smaller glass receiver at the right")
def _(g):
    # back to front: tube, neck, globe, so every joint is covered by the part it grows from
    L(g, "M 40 18 H 70 C 94 18 98 44 98 62", 8, "glass", sh=False, flat=False)
    P(g, rr(30, 14, 20, 46, 6), "glass", sh=True, crown=0.8)
    P(g, circ(40, 84, 32), "glass", sh=True, bbox=(8, 52, 72, 116), crown=0.8)
    P(g, arc(40, 84, 28, 6, 174) + " Z", "red", sh=False, flat=True)
    P(g, ell(40, 87, 27.8, 4), "red", sh=False, op=0.75)
    P(g, "M 84 62 H 112 L 108 108 Q 108 118 98 118 H 98 Q 88 118 88 108 Z", "glass", sh=True, bbox=(84, 62, 112, 118))
    P(g, "M 89.5 92 H 106.5 L 105 107 Q 104.5 114.5 98 114.5 Q 91.5 114.5 91 107 Z", "orange", sh=False, flat=True)
    P(g, ell(98, 92, 8.5, 1.9), "orange", sh=False)
    HL(g, "M 20 76 C 22 66 28 60 36 58", 3.6, 0.8)


@sym("1f9ea", "test tube: a tilted glass test tube with a rounded bottom, green liquid whose surface stays level, a few bubbles and a rim lip at the top")
def _(g):
    g.place = T(-7, 2)
    g.xf = R(28, 64, 64)
    P(g, "M 46 6 H 82 V 90 C 82 126 46 126 46 90 Z", "glass", sh=True, bbox=(46, 6, 82, 118), crown=0.8)
    # the surface stays level with the ground while the tube leans 28 degrees
    liquid = "M 49.5 6 H 78.5 V 90 C 78.5 121.3 49.5 121.3 49.5 90 Z"   # inset, so a wall of glass shows all round it
    P(g, "M 40 68.7 L 88 43.2 V 130 H 40 Z", "green", sh=False, flat=True, clip=liquid, bbox=(46, 50, 82, 117))
    I(g, Shape().fill(ell(64, 56, 16.4, 3)).tf(R(-28, 64, 56)), RAMPS["green"]["highlight"], op=0.7, clip=liquid)
    P(g, rr(42, 2, 44, 10, 5), "glass", sh=True)
    for x, y, r_ in ((58, 70, 4.5), (70, 86, 3.6), (62, 98, 3)):
        P(g, circ(x, y, r_), "lime", sh=False, hem=False)
    g.xf = None


@sym("1f9eb", "petri dish: a shallow round glass dish with a bright rim and a low side wall, pink agar inside with several round colonies in green and white and a highlight")
def _(g):
    g.place = T(0, -14)
    wall = f"M 8 74 V 82 {arc(64, 82, 56, 180, 0, ry=28, move=False)} V 74 Z"
    P(g, wall, "glass", sh=True, bbox=(8, 46, 120, 110), crown=0)
    P(g, ell(64, 74, 56, 28), "glass", sh=False, bbox=(8, 46, 120, 102), crown=0.7)
    P(g, ell(64, 76, 47, 21.5), "rose", sh=False, flat=True)
    for x, y, r_ in ((48, 75, 8), (72, 67, 6), (80, 83, 7), (58, 89, 5), (92, 73, 4)):
        P(g, circ(x, y, r_), "lime" if r_ > 5 else "pearl", sh=False)
    I(g, Shape().stroke(ell(64, 74, 54.6, 26.6), 2.4), "#FFFFFF", op=0.7)
    HL(g, "M 24 66 C 30 56 44 52 58 52", 4, 0.8)


@sym("1f52c", "microscope: a purple curved arm solidly connecting a ringed steel tube and its objective to a level dark tabletop base, with a horizontal stage and glass slide attached to the arm")
def _(g):
    L(g, "M 58 34 H 76 C 106 34 108 94 79 112", 13.5, "purple", sh=True, bbox=(54, 26, 112, 118))
    P(g, rr(28, 84, 68, 8, 3), "steel", hem=True, sh=True)
    P(g, rr(36, 80, 26, 4.5, 1.5), "glass", sh=False)
    P(g, rr(48, 10, 20, 46, 6), "steel", hem=True, sh=True, gloss=True)
    I(g, "M 40 21.5 H 76 M 40 45 H 76", "#5C678F", w=1.8, op=0.45, clip=rr(48, 10, 20, 46, 6))
    P(g, rr(44, 8, 28, 8, 4), "slate", sh=False, flat=True)
    P(g, rr(52, 54, 12, 22, 3), "steel", hem=True, sh=True)
    P(g, rr(48, 70, 20, 8, 3), "slate", sh=False)
    P(g, circ(94, 58, 7), "steel", hem=True, sh=True)
    I(g, Shape().ring(94, 58, 3.6, 1.5), "#5C678F", op=0.5)
    P(g, rr(18, 106, 88, 13, 6), "slate", sh=True)
    dark_rim(g, rr(18, 106, 88, 13, 6), op=0.45, k=RIM)


@sym("1f52d", "telescope: a blue tube with two curved gold rings and a wider front lens cap, an eyepiece at the lower end and a steel tripod mounted solidly into the barrel underside, pointing up and to the right")
def _(g):
    L(g, "M 66 68 L 32 118 M 66 68 L 98 118 M 66 68 L 66 118", 6, STEEL_DARK, hem=True, sh=True, flat=False)
    P(g, circ(66, 66, 8), "slate", sh=True)
    g.xf = R(-40, 64, 64)
    P(g, rr(18, 36, 40, 30, 6), "blue", sh=True, gloss=True)
    P(g, rr(52, 32, 46, 38, 6), "blue", sh=True, gloss=True)
    P(g, rr(94, 28, 28, 46, 7), "navy", sh=True)
    P(g, ell(122, 51, 4, 20), "glass", sh=False)
    # rings bow like the rim of the lens end
    for x in (59, 74):
        P(g, f"M {x} 31.6 C {x - 3} 41 {x - 3} 61 {x} 70.4 H {x + 6} C {x + 3} 61 {x + 3} 41 {x + 6} 31.6 Z", "gold", sh=False)
    P(g, rr(8, 42, 14, 18, 4), "slate", sh=True)
    g.xf = None


@sym("1f4e1", "satellite antenna: a pearl parabolic dish tilted up, a steel feed arm with a red tip at its focus, two teal signal arcs, and a steel stand on a slate base")
def _(g):
    P(g, rr(30, 104, 68, 12, 5), "slate", sh=True)
    dark_rim(g, rr(30, 104, 68, 12, 5), op=0.45, k=RIM)
    P(g, rr(58, 74, 12, 32, 3), "steel", sh=True)
    g.xf = R(-35, 64, 66)
    P(g, "M 16 48 C 16 100 112 100 112 48 C 112 28 16 28 16 48 Z", "pearl", hem=True, sh=True, bbox=(16, 33, 112, 88), gloss=True)
    P(g, ell(64, 48, 43, 11), "storm", sh=False)
    L(g, "M 64 52 V 14", 5, "steel", sh=True, flat=False)
    P(g, circ(64, 12, 7), "red", sh=False, flat=True)
    g.xf = None
    for r_ in (14, 24):
        L(g, arc(100, 28, r_, -80, 10), 4.4, "teal", sh=False, flat=True)


# ----------------------------------------------------------------- medical
@sym("1f489", "syringe: a glass barrel with red liquid and measuring marks, a dark piston on a periwinkle plunger rod ending in a flat thumb rest, a finger flange at the top of the barrel and a tapered hub with a fine steel needle, pointing down and to the left")
def _(g):
    g.place = mm(T(-5.9, 5.5), S(0.96, 0.96, 64, 64))
    g.xf = R(45, 64, 64)
    P(g, rr(60, -2, 8, 50, 1), "storm", sh=True)
    P(g, rr(46, -10, 36, 9, 3.5), "storm", sh=True)
    L(g, "M 64 112 V 134", 3.6, "steel", sh=False)
    P(g, "M 52 92 H 76 L 69.5 108 V 116 Q 69.5 118 67.5 118 H 60.5 Q 58.5 118 58.5 116 V 108 Z", "storm", sh=True)
    barrel = rr(49, 38, 30, 58, 5)
    P(g, barrel, "glass", sh=True, crown=0.8)
    P(g, rr(60, 40, 8, 22, 0), "storm", sh=False, op=0.7)
    P(g, "M 49 62 H 79 V 91 Q 79 96 74 96 H 54 Q 49 96 49 91 Z", "red", sh=False, flat=True)
    P(g, rr(49, 55, 30, 9, 0), "slate", sh=False, flat=True)
    I(g, "M 46 72 H 60 M 46 80 H 57 M 46 88 H 60", "#8F1245", w=2.2, op=0.55, clip=barrel)
    P(g, rr(38, 32, 52, 8, 3.5), "storm", sh=True)
    g.xf = None


@sym("1fa78", "drop of blood: a deep-red teardrop with a bright curved reflection at the lower left")
def _(g):
    P(g, drop_d(64, 76, 36), "red", bbox=(28, 0, 100, 112), gloss=True, crown=0.7)
    HL(g, "M 44 84 Q 46 98 58 104", 4, 0.75)


@sym("1f48a", "pill: a red-and-pearl capsule lying diagonally beside a round pearl tablet with a score line")
def _(g):
    g.xf = R(-40, 56, 60)
    half = "M 24 44 H 62 V 80 H 24 C 4 80 4 44 24 44 Z"
    P(g, half, "red", bbox=(6, 44, 62, 80), gloss=True)
    I(g, "M 58.6 40 V 84", RAMPS["red"]["deep"], w=1.6, op=0.35, clip=half)
    P(g, "M 62 44 H 100 C 120 44 120 80 100 80 H 62 Z", "pearl", hem=True, shadow=RAMPS["red"]["deep"], bbox=(62, 44, 114, 80), gloss=True)
    g.xf = None
    P(g, circ(92, 96, 17), "pearl", hem=True, bbox=(75, 79, 109, 113), gloss=True)
    I(g, "M 70 96 H 114", PAGE_C, w=2.6, clip=circ(92, 96, 17))


PAGE_C = "#A7B2DB"


@sym("1fa79", "adhesive bandage: a tan flexible strip with a quilted pearl absorbent pad and small round vents on both ends, tilted diagonally")
def _(g):
    g.xf = R(-35, 64, 64)
    P(g, rr(4, 40, 120, 48, 24), "sand", bbox=(4, 40, 124, 88), gloss=True)
    P(g, rr(40, 40, 48, 48, 4), "pearl", hem=True, sh=False)
    for x in (16, 28, 100, 112):
        for y in (56, 72):
            I(g, Shape().disc(x, y, 2.2), "#C98A55", op=0.8)
    pad = rr(41.5, 41.5, 45, 45, 3)
    I(g, "M 52.5 36 V 92 M 64 36 V 92 M 75.5 36 V 92 M 36 52.5 H 92 M 36 64 H 92 M 36 75.5 H 92", "#DDE3F5", w=1.5, op=0.65, clip=pad)
    g.xf = None


@sym("1fa7c", "crutch: a long steel underarm crutch with a padded red rest, a red handgrip halfway down two parallel rails that join in a slim V, and one leg with adjustment holes and a rubber foot, tilted")
def _(g):
    g.place = mm(T(-5.2, 4.4), S(0.86, 0.86, 64, 64))
    g.xf = R(35, 64, 64)
    for s in (-1, 1):
        x = lambda v: f(64 + s * v)
        L(g, f"M {x(13.5)} 0 L {x(12)} 62 C {x(12)} 72 {x(3)} 76 {x(2.4)} 88", 7, "steel", hem=True, sh=True, bbox=(46, -6, 82, 92))
    P(g, rr(57.5, 76, 13, 48, 4), "steel", hem=True, sh=True)
    I(g, Shape().disc(64, 91, 2).disc(64, 101, 2), "#5C678F", op=0.8)
    foot = rr(55.5, 118, 17, 15, 5)
    P(g, foot, "slate", sh=True, flat=True)
    dark_rim(g, foot, op=0.5, k=RIM)
    P(g, rr(47.5, 33, 33, 9.5, 4.7), "red", sh=True)
    P(g, rr(43, -9, 42, 14, 7), "red", sh=True, gloss=True)
    g.xf = None


@sym("1fa7a", "stethoscope: two angled ear tips on steel binaurals that join into one long curved plum tube ending in a round steel chest piece")
def _(g):
    for d in ("M 25 17 C 10 30 14 54 42 66", "M 59 17 C 74 30 70 54 42 66"):
        L(g, d, 7, "steel", sh=True)
    L(g, "M 42 66 C 42 92 42 116 68 116 C 100 116 96 98 96 80", 10, "slate", sh=True, flat=True)
    P(g, rr(36, 58, 12, 16, 5), "slate", sh=True, flat=True)
    for x, a in ((27, -40), (57, 40)):
        P(g, Shape().fill(ell(x, 15, 9, 6.5)).tf(R(-a, x, 15)), "slate", sh=True)
    P(g, circ(96, 70, 22), "steel", sh=True, shadow=RAMPS["slate"]["deep"], bbox=(74, 48, 118, 92), gloss=True)
    P(g, circ(96, 70, 13), "storm", sh=False)

@sym("1fa7b", "x-ray: a deep blue film plate with pale rib bones curving out from a spine of stacked vertebrae, a pale pelvis shape and a small corner label")
def _(g):
    P(g, rr(14, 8, 100, 112, 8), "navy", gloss=True, bbox=(14, 8, 114, 120))
    ribs = Shape()
    for i, y in enumerate((36, 50, 64, 78)):
        w = 30 - i * 3
        for s in (-1, 1):
            ribs.stroke(f"M 64 {y} C {64 + s * w} {y - 10} {64 + s * (w + 5)} {y + 13} {64 + s * 16} {y + 11.6}", 4.8)
    I(g, ribs, "#D3E6F4")
    I(g, "M 64 22 V 100", "#E4F8FD", w=6)
    I(g, " ".join(f"M 61.7 {y} H 66.3" for y in (28.5, 42.5, 56.5, 70.5, 84.5)), RAMPS["navy"]["core"], w=1.6, op=0.75)
    I(g, "M 40 100 Q 64 90 88 100 Q 78 116 64 108 Q 50 116 40 100", "#C7D8EE", w=4)
    I(g, rr(22, 14, 16, 6, 2), "#9CA8FF", op=0.9)
