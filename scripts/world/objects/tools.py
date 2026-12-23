"""Tools (28), science (7) and medical (7)."""
import math
from objlib import *
from reg import sym


STEEL_DARK = dict(metal=True, highlight="#DCE4F8", core="#B8C6E8", falloff="#7987B0", deep="#4D5880", bounce="#9CA8FF")


def hammer_shape(g, ramp="steel", handle="wood", hem=False):
    P(g, rr(57, 36, 14, 84, 5), handle, sh=True)
    P(g, "M 14 14 Q 14 8 22 8 H 96 Q 104 8 104 14 V 36 Q 104 42 96 42 H 22 Q 14 42 14 36 Z", ramp, hem=hem, bbox=(14, 8, 104, 42), gloss=True)
    P(g, rr(88, 6, 18, 38, 4), "slate", sh=False, flat=True)


@sym("1f528", "hammer: a steel hammer head with a dark striking face on a wooden handle, tilted diagonally")
def _(g):
    g.place = T(-9, 3)
    g.xf = mm(R(38, 64, 64), S(0.92, 0.92, 64, 64))
    hammer_shape(g)
    g.xf = None


def axe_shape(g):
    P(g, rr(60, 14, 10, 108, 4), "wood", sh=True)
    P(g, "M 64 18 H 78 C 90 18 100 13 106 6 Q 109 3 111 7 C 122 24 122 44 111 61 Q 109 65 106 62 C 100 53 90 47 78 46 H 64 Z", "steel", bbox=(64, 4, 120, 64), gloss=True)
    I(g, "M 109 4 C 122 22 122 46 109 64 L 105 60.5 C 114 44 114 24 105 7.5 Z", "#FFFFFF", op=0.6)
    P(g, rr(54, 12, 22, 40, 5), "slate", sh=True, flat=True)


@sym("1fa93", "axe: a steel axe blade with a curved sharp edge on a dark head collar mounted on a long wooden handle, tilted diagonally")
def _(g):
    g.xf = R(-32, 64, 64)
    axe_shape(g)
    g.xf = None


def pick_shape(g, span=1.0):
    P(g, rr(58, 24, 12, 94, 5), "wood", sh=True)
    # Bold curved brushed-steel pickaxe blade with proportional central collar
    blade = "M 10 47 C 32 10 96 10 118 47 L 113 51 C 94 31 80 28.5 64 28.5 C 48 28.5 34 31 15 51 Z"
    if span != 1.0:
        blade = f"M {f(64 - 54 * span)} 47 C {f(64 - 32 * span)} 10 {f(64 + 32 * span)} 10 {f(64 + 54 * span)} 47 L {f(64 + 49 * span)} 51 C {f(64 + 30 * span)} 31 {f(64 + 16 * span)} 28.5 64 28.5 C {f(64 - 16 * span)} 28.5 {f(64 - 30 * span)} 31 {f(64 - 49 * span)} 51 Z"
    P(g, blade, STEEL_DARK, hem=True, bbox=(10, 10, 118, 51), gloss=True)
    P(g, rr(56, 17, 16, 12, 4), "slate", sh=True, flat=True)


@sym("26cf", "pick: a bold curved brushed-steel double-pointed pickaxe head with a proportional dark collar on a long wooden handle, tilted diagonally")
def _(g):
    g.place = (1.23, 0, 0, 1.23, 64 - 1.23 * 73, 64 - 1.23 * 62)
    g.xf = mm(R(35, 64, 64), S(0.94, 0.94, 64, 64))
    pick_shape(g)
    g.xf = None


@sym("2692", "hammer and pick: a brushed-steel hammer and a bold steel pickaxe crossed cleanly in an X on wooden handles")
def _(g):
    g.xf = mm(T(-9, 8), mm(R(-45, 64, 68), S(0.75, 0.75, 64, 68)))
    P(g, rr(57, 34, 14, 84, 5), "wood", sh=True)
    P(g, "M 34 8 H 80 Q 86 8 86 14 V 34 Q 86 40 80 40 H 34 Z", STEEL_DARK, hem=True, bbox=(30, 8, 86, 40), gloss=True)
    P(g, rr(26, 6, 15, 36, 4), "slate", sh=False, flat=True)
    g.xf = mm(T(9, 8), mm(R(45, 64, 68), S(0.75, 0.75, 64, 68)))
    pick_shape(g, 0.78)
    g.xf = None


def wrench_shape(g):
    P(g, rr(56, 30, 16, 73, 5), "steel", sh=True, bbox=(36, 6, 92, 122), gloss=True)
    # one head: round boss with a square-ish mouth cut into the top, tapering into the shaft
    jaw = ("M 56 46 C 44 42 36 34 36 22 C 36 12 42 6 50 4 L 54 20 C 56 24 72 24 74 20 L 78 4 "
           "C 86 6 92 12 92 22 C 92 34 84 42 72 46 Z")
    P(g, jaw, "steel", bbox=(36, 4, 92, 46), gloss=True)
    P(g, Shape().fill(circle_d(64, 112, 14) + " " + circle_d(64, 112, 6), eo=True), "steel", sh=True, bbox=(46, 98, 82, 126))


@sym("1f527", "wrench: a steel open-end spanner with a rounded jaw at the top and a ring end with a hole at the bottom, tilted diagonally")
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
    I(g, "M 64 4 V 82", "#92A0C4", w=2.8, op=0.7)
    P(g, rr(30, 80, 68, 13, 6.5), ramp_guard, sh=True)
    P(g, rr(56, 91, 16, 24, 4), "brown", sh=True)
    P(g, circ(64, 118, 9), ramp_guard, sh=True)


@sym("1f5e1", "dagger: a short steel blade with a centre ridge, a gold crossguard, a brown grip and a gold pommel, pointing up and to the right")
def _(g):
    g.xf = R(45, 64, 64)
    P(g, "M 64 -2 L 78 24 L 77 74 H 51 L 50 24 Z", "steel", sh=True, bbox=(50, -2, 78, 74), gloss=True)
    I(g, "M 64 14 V 74", "#92A0C4", w=3, op=0.7)
    P(g, rr(27, 72, 74, 15, 7.5), "gold", sh=True)
    P(g, rr(54.5, 85, 19, 28, 4), "brown", sh=True)
    P(g, circ(64, 117, 11), "gold", sh=True)
    g.xf = None
    g.place = (1.14, 0, 0, 1.14, 64 - 1.14 * 62, 64 - 1.14 * 66)


@sym("2694", "crossed swords: two steel swords with gold crossguards and brown grips crossed in an X, tips pointing up")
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

@sym("1fa83", "boomerang: an orange curved V-shaped boomerang with pearl and red decorative stripes near both ends")
def _(g):
    # a true V: two equal flat arms meeting in a rounded elbow at the lower left (the old J-curve read as a hook)
    L(g, "M 22 22 C 24 54 26 80 34 94 C 48 102 74 104 106 106", 20, "orange", bbox=(4, 12, 120, 116), sh=True)
    for (x0, y0), (x1, y1) in (((13, 30), (31, 28)), ((14, 42), (32, 40)), ((96, 96), (98, 115)), ((84, 95), (86, 114))):
        I(g, f"M {x0} {y0} L {x1} {y1}", "#FFFFFF", w=4, op=0.9)


@sym("1f3f9", "bow and arrow: a curved wooden bow with a crisp periwinkle string and an arrow with a steel head and red feathers, pointing up and to the right")
def _(g):
    g.xf = R(-34, 64, 64)
    # drawn bow: the limbs bulge toward the arrowhead and the string is pulled back to the nock
    I(g, "M 46 12 L 20 64 L 46 116", "#8C99C9", w=2.6, op=0.95)
    L(g, "M 46 12 C 88 34 88 94 46 116", 8, "wood", sh=True, flat=False)
    P(g, rr(72, 51, 11, 26, 4), "brown", sh=True)
    P(g, rr(20, 61.5, 92, 5, 2.5), "sand", sh=True)
    P(g, rpoly([(124, 64), (106, 54), (106, 74)], 2), STEEL_DARK, hem=True, sh=True)
    for s in (-1, 1):
        P(g, rpoly([(x, 64 + s * y) for x, y in ((21, 1), (14, 11), (33, 11), (47, 1))], 3), "red", sh=False, flat=True)
    g.xf = None
    g.place = T(0, -10)


@sym("1f6e1", "shield: a blue heater shield with a gold border, a pearl vertical band and a gold star on the boss")
def _(g):
    d = "M 14 18 Q 40 26 64 8 Q 88 26 114 18 V 62 C 114 92 90 110 64 122 C 38 110 14 92 14 62 Z"
    P(g, d, "gold", bbox=(14, 8, 114, 122), gloss=True)
    inner = "M 24 28 Q 44 34 64 20 Q 84 34 104 28 V 62 C 104 86 84 102 64 112 C 44 102 24 86 24 62 Z"
    P(g, inner, "blue", sh=False, bbox=(24, 20, 104, 112), gloss=True)
    P(g, rr(56, 22, 16, 92, 0), "pearl", sh=False, clip=inner, flat=True)
    P(g, star_d(64, 64, 18, 0.46, 5, 3), "gold", sh=True)


@sym("1fa9a", "carpentry saw: a steel tapered blade with a row of sharp teeth along the lower edge and a red handle with a finger hole, tilted diagonally")
def _(g):
    g.xf = R(-24, 64, 64)
    teeth = "".join(f" L {x - 5} 82 L {x - 10} 91" for x in range(118, 48, -10))
    P(g, f"M 32 50 L 115 38 Q 118 38 118 41 V 91{teeth} L 43 82 H 32 Z", "steel", sh=True, bbox=(32, 38, 118, 91), gloss=True)
    P(g, Shape().fill(rr(4, 34, 34, 56, 12) + " " + rr(12, 48, 17, 26, 8), eo=True), "red", sh=True, bbox=(4, 34, 38, 90), gloss=True)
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


@sym("1f529", "nut and bolt: a steel hexagonal nut with a round hole at the upper left and a steel bolt with a hex head and threaded shaft at the lower right")
def _(g):
    hexd = lambda cx, cy, r_: rpoly([(cx + r_ * math.cos(math.radians(60 * i + 30)), cy + r_ * math.sin(math.radians(60 * i + 30))) for i in range(6)], 4)
    g.xf = R(35, 78, 82)
    P(g, rr(68, 60, 20, 54, 3), "steel", sh=True)
    for y in range(66, 112, 7):
        I(g, f"M 68 {y} L 88 {y + 3}", "#5C678F", w=1.8, op=0.8)
    P(g, hexd(78, 56, 24), "steel", sh=True, bbox=(54, 32, 102, 80), gloss=True)
    g.xf = None
    P(g, Shape().fill(hexd(37, 40, 30) + " " + circle_d(37, 40, 12.5), eo=True), "steel", sh=True, bbox=(7, 10, 67, 70), gloss=True)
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


@sym("1f5dc", "clamp: a blue C-shaped clamp frame with a steel threaded screw passing through the lower jaw, a flat pressure pad at its top and a red T-handle below")
def _(g):
    P(g, rr(72, 42, 9, 74, 2), "steel", sh=True)
    for y in range(50, 112, 6):
        I(g, f"M 72 {y + 1} L 81 {y - 1}", "#5C678F", w=1.6, op=0.7)
    P(g, rr(66, 22, 21, 9, 3), "steel", sh=True)
    L(g, "M 94 18 H 42 Q 24 18 24 36 V 76 Q 24 94 42 94 H 94", 15, "blue", sh=True, bbox=(16, 10, 102, 102))
    P(g, rr(62, 38, 29, 9, 4), "steel", sh=True)
    P(g, rr(66, 99, 21, 7, 3), "steel", sh=True)
    P(g, rr(52, 111, 49, 9, 4.5), "red", sh=True)


@sym("2696", "balance scale: a gold scale with a central pillar on a base, a horizontal beam, and two pans hanging from chains, one slightly lower")
def _(g):
    P(g, rr(36, 108, 56, 10, 5), "gold", sh=True)
    P(g, rr(58, 22, 12, 88, 4), "gold", sh=True)
    P(g, circ(64, 16, 8), "gold", sh=True)
    P(g, Shape().fill("M 14 40 L 64 28 L 114 36 L 114 44 L 64 36 L 14 48 Z"), "gold", sh=True)
    for cx, cy in ((24, 96), (104, 90)):
        I(g, f"M {cx - 14} {cy - 4} L {cx} {44 + (cy - 96) // 4 + 4} L {cx + 14} {cy - 4}", "#E38D1E", w=2.2)
        P(g, f"M {cx - 22} {cy - 4} H {cx + 22} Q {cx + 18} {cy + 12} {cx} {cy + 12} Q {cx - 18} {cy + 12} {cx - 22} {cy - 4} Z", "gold", sh=True, gloss=True)


@sym("1f9af", "white cane: a long white mobility cane with red reflective bands, a crooked grip at the top and a rounded steel tip, tilted diagonally")
def _(g):
    g.place = T(-10, 0)
    g.xf = R(32, 64, 64)
    P(g, rr(60, 14, 8, 104, 4), "pearl", hem=True, sh=True, bbox=(60, 14, 68, 118))
    for y in (50, 66, 82):
        P(g, rr(60, y, 8, 9, 0), "red", sh=False, flat=True)
    L(g, "M 64 18 C 64 0 90 0 90 20", 8, "slate", sh=True, flat=True)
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


@sym("26d3-200d-1f4a5", "broken chain: a steel chain pulled apart: its middle link has snapped into two jagged halves that fly away from each other in front of a big orange and yellow burst, with glowing sparks and metal splinters")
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
    L(g, "M 64 32 V 78 C 64 108 104 108 104 78 V 68", 12, "steel", sh=True, bbox=(52, 8, 112, 112))
    L(g, circle_d(64, 18, 9), 6, "steel", sh=True)
    P(g, "M 104 48 C 108 56 110 63 110 72 H 98 L 87 82 C 89 70 95 57 104 48 Z", "steel", sh=False, bbox=(52, 8, 112, 112))
    g.place = T(-18, 0)

@sym("1f9f0", "toolbox: a red metal toolbox with a dark carry handle, a steel latch and a pearl lid band, with a small hammer and spanner handles poking out")
def _(g):
    L(g, "M 38 40 V 24 Q 38 14 48 14 H 80 Q 90 14 90 24 V 40", 8, "slate", sh=True, flat=True)
    P(g, rr(8, 38, 112, 74, 10), "red", gloss=True)
    P(g, rr(8, 38, 112, 26, 10), "red", sh=False, gloss=True)
    P(g, rr(8, 62, 112, 7, 0), "plum", sh=False, flat=True)
    P(g, rr(52, 58, 24, 16, 4), "steel", sh=True)
    I(g, Shape().disc(64, 66, 2.6), "#5C678F")
    for x in (20, 100):
        P(g, rr(x - 4, 86, 8, 20, 3), "steel", sh=False)


@sym("1f9f2", "magnet: a red U-shaped horseshoe magnet with silver-white tips and short magnetic field lines, tilted")
def _(g):
    g.place = T(-6, -1.5)
    g.xf = R(-25, 64, 64)
    L(g, "M 34 92 V 56 C 34 10 94 10 94 56 V 92", 22, "red", bbox=(16, 12, 112, 112), sh=True)
    P(g, rr(22, 86, 24, 26, 3), "steel", sh=True)
    P(g, rr(82, 86, 24, 26, 3), "steel", sh=True)
    g.xf = None


@sym("1fa9c", "ladder: a wooden ladder with two long rails and six rungs, leaning and tilted slightly")
def _(g):
    g.xf = R(18, 64, 64)
    for x in (38, 86):
        P(g, rr(x, 4, 10, 120, 4), "wood", sh=True)
    for y in range(18, 116, 18):
        P(g, rr(38, y, 58, 8, 3), "sand", sh=True)
    g.xf = None


@sym("1fa8f", "shovel: a brushed-steel pointed spade blade with a straight wooden shaft solidly joined to a closed D-grip handle, tilted diagonally")
def _(g):
    g.xf = R(32, 64, 64)
    L(g, "M 48 14 H 80 Q 84 14 84 22 Q 84 32 72 32 H 56 Q 44 32 44 22 Q 44 14 48 14 Z", 7, "wood", sh=True, flat=False)
    P(g, rr(59.5, 30, 9, 54, 4), "wood", sh=True)
    P(g, "M 44 82 H 84 L 82 100 C 80 110 72 118 64 122 C 56 118 48 110 46 100 Z", STEEL_DARK, hem=True, sh=True, bbox=(44, 82, 84, 122), gloss=True)
    P(g, rr(54, 76, 20, 12, 4), "slate", sh=False)
    HL(g, "M 64 90 V 114", 2.6, 0.5)
    g.xf = None


# ----------------------------------------------------------------- science
@sym("2697", "alembic: a round-bottomed glass flask holding red liquid with a long neck, joined by a curved tube to a smaller glass receiver at the right")
def _(g):
    P(g, circ(40, 84, 32), "glass", sh=True, bbox=(8, 52, 72, 116), crown=0.8)
    P(g, arc(40, 84, 28, 6, 174) + " Z", "red", sh=False, flat=True)
    P(g, ell(40, 87, 27.8, 4), "red", sh=False, op=0.75)
    P(g, rr(30, 14, 20, 46, 6), "glass", sh=True, crown=0.8)
    L(g, "M 40 18 H 70 C 94 18 98 44 98 62", 8, "glass", sh=True, flat=False)
    P(g, "M 84 62 H 112 L 108 108 Q 108 118 98 118 H 98 Q 88 118 88 108 Z", "glass", sh=True, bbox=(84, 62, 112, 118))
    P(g, "M 89.5 92 H 106.5 L 105 107 Q 104.5 114.5 98 114.5 Q 91.5 114.5 91 107 Z", "orange", sh=False, flat=True)
    HL(g, "M 20 76 C 22 66 28 60 36 58", 3.6, 0.8)


@sym("1f9ea", "test tube: a tilted glass test tube with a rounded bottom, green liquid, a few bubbles and a rim lip at the top")
def _(g):
    g.place = T(-7, 2)
    g.xf = R(28, 64, 64)
    P(g, "M 46 6 H 82 V 90 C 82 126 46 126 46 90 Z", "glass", sh=True, bbox=(46, 6, 82, 118), crown=0.8)
    P(g, "M 46 56 H 82 V 90 C 82 126 46 126 46 90 Z", "green", sh=False, flat=True, clip="M 46 6 H 82 V 90 C 82 126 46 126 46 90 Z")
    P(g, rr(42, 2, 44, 10, 5), "glass", sh=True)
    for x, y, r_ in ((58, 70, 4.5), (70, 86, 3.6), (62, 98, 3)):
        P(g, circ(x, y, r_), "lime", sh=False, hem=False)
    g.xf = None


@sym("1f9eb", "petri dish: a shallow glass dish with a lid rim, pink agar inside with several round colonies in green and white and a highlight")
def _(g):
    g.place = T(0, -14)
    P(g, ell(64, 78, 56, 32), "glass", sh=True, bbox=(8, 46, 120, 110), crown=0.7)
    P(g, ell(64, 80, 46, 24), "rose", sh=False, flat=True)
    for x, y, r_ in ((48, 78, 8), (72, 70, 6), (80, 86, 7), (58, 92, 5), (92, 76, 4)):
        P(g, circ(x, y, r_), "lime" if r_ > 5 else "pearl", sh=False)
    I(g, Shape().stroke(ell(64, 78, 56, 32), 3), "#FFFFFF", op=0.7)
    HL(g, "M 24 66 C 30 56 44 52 58 52", 4, 0.8)


@sym("1f52c", "microscope: a purple curved arm solidly connecting a steel eyepiece and objective tube to a level dark tabletop base, with a horizontal stage and glass slide attached to the arm")
def _(g):
    L(g, "M 58 34 H 76 C 106 34 108 98 76 110", 13.5, "purple", sh=True, bbox=(54, 26, 112, 118))
    P(g, rr(28, 84, 68, 8, 3), "steel", hem=True, sh=True)
    P(g, rr(36, 80, 26, 4.5, 1.5), "glass", sh=False)
    P(g, rr(48, 10, 20, 46, 6), "steel", hem=True, sh=True, gloss=True)
    P(g, rr(44, 8, 28, 8, 4), "slate", sh=False, flat=True)
    P(g, rr(52, 54, 12, 22, 3), "steel", hem=True, sh=True)
    P(g, rr(48, 70, 20, 8, 3), "slate", sh=False)
    P(g, circ(94, 58, 7), "steel", hem=True, sh=True)
    P(g, rr(18, 106, 88, 13, 6), "slate", sh=True)


@sym("1f52d", "telescope: a blue tube with two gold rings and a wider front lens cap, an eyepiece at the lower end and a steel tripod mounted solidly into the barrel underside, pointing up and to the right")
def _(g):
    L(g, "M 66 68 L 32 118 M 66 68 L 98 118 M 66 68 L 66 118", 6, STEEL_DARK, hem=True, sh=True, flat=False)
    P(g, circ(66, 66, 8), "slate", sh=True)
    g.xf = R(-40, 64, 64)
    P(g, rr(18, 36, 40, 30, 6), "blue", sh=True, gloss=True)
    P(g, rr(52, 32, 46, 38, 6), "blue", sh=True, gloss=True)
    P(g, rr(94, 28, 28, 46, 7), "navy", sh=True)
    P(g, ell(122, 51, 4, 20), "glass", sh=False)
    for x in (54, 70):
        P(g, rr(x, 30, 6, 42, 3), "gold", sh=False)
    P(g, rr(8, 42, 14, 18, 4), "slate", sh=True)
    g.xf = None


@sym("1f4e1", "satellite antenna: a pearl parabolic dish tilted up with a steel feed arm and horn at its focus, mounted on a steel stand and slate base")
def _(g):
    P(g, rr(30, 104, 68, 12, 5), "slate", sh=True)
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
@sym("1f489", "syringe: a glass barrel with red liquid, a pearl plunger with a thumb rest, a finger flange and a fine steel needle, pointing down and to the left")
def _(g):
    g.xf = R(45, 64, 64)
    P(g, rr(58, 0 + 2, 12, 16, 4), "pearl", hem=True, sh=True)
    P(g, rr(48, 14, 32, 6, 3), "pearl", hem=True, sh=True)
    P(g, rr(60, 18, 8, 28, 2), "pearl", hem=True, sh=False)
    P(g, rr(50, 44, 28, 56, 6), "glass", sh=True, bbox=(50, 44, 78, 100), crown=0.8)
    P(g, rr(52, 66, 24, 32, 4), "red", sh=False, flat=True)
    for y in (54, 66, 78, 90):
        I(g, f"M 50 {y} H 60", "#2B62F0", w=1.8, op=0.7)
    P(g, rr(44, 98, 40, 6, 3), "pearl", hem=True, sh=True)
    P(g, rr(61, 102, 6, 10, 2), "steel", sh=False)
    L(g, "M 64 110 V 128", 3, "steel", sh=False)
    g.xf = None


@sym("1fa78", "drop of blood: a deep-red teardrop with a bright highlight at the upper left")
def _(g):
    P(g, drop_d(64, 76, 36), "red", bbox=(28, 0, 100, 112), gloss=True, crown=0.7)
    HL(g, "M 44 84 Q 46 98 58 104", 4, 0.75)


@sym("1f48a", "pill: a red-and-pearl capsule lying diagonally beside a round pearl tablet with a score line")
def _(g):
    g.xf = R(-40, 56, 60)
    P(g, "M 14 44 H 56 V 80 H 14 C 4 80 4 44 14 44 Z".replace("M 14 44 H 56 V 80 H 14 C 4 80 4 44 14 44 Z", "M 24 44 H 62 V 80 H 24 C 4 80 4 44 24 44 Z"), "red", bbox=(6, 44, 62, 80), gloss=True)
    P(g, "M 62 44 H 100 C 120 44 120 80 100 80 H 62 Z", "pearl", hem=True, bbox=(62, 44, 114, 80), gloss=True)
    g.xf = None
    P(g, circ(92, 96, 17), "pearl", hem=True, bbox=(75, 79, 109, 113), gloss=True)
    I(g, "M 80 96 H 104", PAGE_C, w=2.6)


PAGE_C = "#A7B2DB"


@sym("1fa79", "adhesive bandage: a tan flexible strip with a pearl absorbent pad and small dots across the strip, tilted diagonally")
def _(g):
    g.xf = R(-35, 64, 64)
    P(g, rr(4, 40, 120, 48, 24), "sand", bbox=(4, 40, 124, 88), gloss=True)
    P(g, rr(40, 40, 48, 48, 4), "pearl", hem=True, sh=False)
    for x in (16, 28, 100, 112):
        for y in (56, 72):
            I(g, Shape().disc(x, y, 2.2), "#C98A55", op=0.8)
    for x in (52, 64, 76):
        I(g, f"M {x} 48 V 80", "#E6EAF8", w=2, op=0.8)
    g.xf = None


@sym("1fa7c", "crutch: a steel underarm crutch with a padded red rest, two rails joining into one shaft, a red handgrip between them and a rubber foot, tilted")
def _(g):
    g.xf = R(18, 64, 64)
    for d in ("M 45 16 V 40 C 45 62 61 68 61 90", "M 83 16 V 40 C 83 62 67 68 67 90"):
        L(g, d, 6.5, "steel", sh=True, bbox=(40, 12, 88, 94))
    P(g, rr(57, 80, 14, 34, 5), "steel", hem=True, sh=True)
    P(g, rr(55, 107, 18, 14, 5), "slate", sh=True, flat=True)
    P(g, rr(42, 44, 44, 10, 5), "red", sh=True)
    P(g, rr(34, 6, 60, 15, 7.5), "red", sh=True, gloss=True)
    g.xf = None
    g.place = T(-9, 0)


@sym("1fa7a", "stethoscope: two angled ear tips on steel binaurals that join into one long curved plum tube ending in a round steel chest piece")
def _(g):
    for d in ("M 25 17 C 10 30 14 54 42 66", "M 59 17 C 74 30 70 54 42 66"):
        L(g, d, 7, "steel", sh=True)
    L(g, "M 42 66 C 42 92 42 116 68 116 C 100 116 96 98 96 80", 10, "slate", sh=True, flat=True)
    P(g, rr(36, 58, 12, 16, 5), "slate", sh=True, flat=True)
    for x, a in ((27, -40), (57, 40)):
        P(g, Shape().fill(ell(x, 15, 9, 6.5)).tf(R(-a, x, 15)), "slate", sh=True)
    P(g, circ(96, 70, 22), "steel", sh=True, bbox=(74, 48, 118, 92), gloss=True)
    P(g, circ(96, 70, 13), "storm", sh=False)

@sym("1fa7b", "x-ray: a deep blue film plate with white rib bones curving around a white spine, a pale pelvis shape and a small corner label")
def _(g):
    P(g, rr(14, 8, 100, 112, 8), "navy", gloss=True, bbox=(14, 8, 114, 120))
    I(g, "M 64 22 V 100", "#E6FCFF", w=6, op=0.95)
    for i, y in enumerate((36, 50, 64, 78)):
        w = 30 - i * 3
        I(g, f"M 64 {y} C {64 - w} {y - 10} {64 - w - 4} {y + 14} {64 - 12} {y + 14} M 64 {y} C {64 + w} {y - 10} {64 + w + 4} {y + 14} {64 + 12} {y + 14}", "#E6FCFF", w=5, op=0.9)
    I(g, "M 40 100 Q 64 90 88 100 Q 78 116 64 108 Q 50 116 40 100", "#E6FCFF", w=4, op=0.85)
    I(g, rr(22, 14, 16, 6, 2), "#9CA8FF", op=0.9)
