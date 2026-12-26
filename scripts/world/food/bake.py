"""Baked goods, cheese and meats (13)."""
from food.kit import *
from reg import sym

RAMPS["naan"] = dict(highlight="#FFF6D8", core="#FBDDA2", falloff="#E8B06A", deep="#A8683E", bounce="#F09A70")
RAMPS["naanbub"] = dict(highlight="#FFFFF0", core="#FFEFC4", falloff="#F4CF8C", deep="#C8915A", bounce="#FFC890")
RAMPS["waffpock"] = dict(highlight="#D9883E", core="#B8602E", falloff="#94461C", deep="#6E2E2A", bounce="#C9604E")
RAMPS["cheesetop"] = dict(highlight="#FFFCD0", core="#FFE88A", falloff="#FFD24E", deep="#E0A02E", bounce="#FFB07A")
RAMPS["cheeserind"] = dict(highlight="#FFD27A", core="#F0A82A", falloff="#D8841E", deep="#9E4A1E", bounce="#FF9E6B")
RAMPS["bone2"] = dict(highlight="#FFFFFF", core="#F6E6D0", falloff="#DDBE9C", deep="#A87A5E", bounce="#F0C0A8")
RAMPS["friedc"] = dict(highlight="#FFD98A", core="#E0903E", falloff="#B85E2A", deep="#7A3226", bounce="#E8785E")
RAMPS["steak"] = dict(highlight="#FF9AA2", core="#E0405A", falloff="#B8243F", deep="#7A1235", bounce="#F06080")
RAMPS["steakside"] = dict(highlight="#E06070", core="#B8304A", falloff="#8C1F45", deep="#5A1030", bounce="#D0506A")
RAMPS["bacon2"] = dict(highlight="#F08A78", core="#C8384A", falloff="#9A2240", deep="#5E1030", bounce="#E0607A")
RAMPS["bacon"] = dict(highlight="#FFC0B8", core="#E8504E", falloff="#B82E40", deep="#6E1A38", bounce="#F0708A")
RAMPS["fat"] = dict(highlight="#FFFFFF", core="#FFF1E6", falloff="#FBD9C8", deep="#E0A088", bounce="#FFB8A8")
RAMPS["syrup"] = dict(highlight="#FFD27A", core="#D9701E", falloff="#A8421E", deep="#6A2224", bounce="#E8785E")
RAMPS["butter"] = dict(highlight="#FFFBD0", core="#FFEB82", falloff="#FFD046", deep="#E0A02E", bounce="#FFB07A")
RAMPS["bone"] = dict(highlight="#FFFFFF", core="#FFF8EC", falloff="#F2DEC8", deep="#CDA48E", bounce="#F0C8B8")


def wave_ribbon(cx, cy, length, amp, w, ang, phase=0.0, waves=1.5, n=24):
    """Closed polygon of a wavy strip centred at (cx, cy) running along ang (deg)."""
    a = math.radians(ang)
    ca, sa = math.cos(a), math.sin(a)
    top, bot, mid = [], [], []
    for i in range(n + 1):
        t = i / n - 0.5
        u = t * length
        v = amp * math.sin(phase + t * waves * 2 * math.pi)
        dv = amp * waves * 2 * math.pi / length * math.cos(phase + t * waves * 2 * math.pi)
        nl = math.hypot(1, dv)
        nx, ny = -dv / nl, 1 / nl
        px, py = u, v
        top.append((cx + px * ca - (py - w / 2 * ny) * sa + (-w / 2 * nx) * ca * 0, cy + px * sa + (py - w / 2 * ny) * ca))
        bot.append((cx + px * ca - (py + w / 2 * ny) * sa, cy + px * sa + (py + w / 2 * ny) * ca))
        mid.append((cx + px * ca - py * sa, cy + px * sa + py * ca))
    return top, bot, mid


def scatter(rnd, n, box, inside, tries=24):
    """n points spread evenly inside a region: each new one is the candidate farthest from those already placed."""
    pts = []
    while len(pts) < n:
        c = []
        while len(c) < tries:
            q = (rnd.uniform(box[0], box[2]), rnd.uniform(box[1], box[3]))
            if inside(*q):
                c.append(q)
        pts.append(max(c, key=lambda q: min((math.dist(q, o) for o in pts), default=0)))
    return pts


@sym("1f35e", "bread: a golden-brown loaf of bread with a domed scored top showing three pale diagonal cuts, a paler break under the dome and a visible front side wall")
def _(g):
    # loaf: front side wall (darker), then the domed top that overhangs it slightly
    wall = "M 11 74 L 12 98 C 13 106 19 110 28 110 L 100 110 C 109 110 115 106 116 98 L 117 74 Z"
    P(g, wall, "toast", bbox=(11, 74, 117, 110), gloss=False, crown=0.4)
    # the break: paler dough where the crust lifted off the wall
    soft(g, Shape().stroke("M 8 80 C 18 88 40 89 64 89 C 88 89 110 88 120 80", 6), "#F2BC6C", 0.6, 1.1, clip=wall)
    dome = "M 9 76 C 6 50 32 34 64 34 C 96 34 122 50 119 76 C 119 82 110 84 64 84 C 18 84 9 82 9 76 Z"
    P(g, dome, "crust", bbox=(6, 34, 122, 84), gloss=True, crown=0.7)
    # three diagonal scores: opened crumb with a dark lower lip
    for x in (32, 54, 76):
        cut = f"M {x} 72 C {x + 4} 60 {x + 12} 50 {x + 20} 43 C {x + 22} 45 {x + 23} 48 {x + 22} 50 C {x + 14} 57 {x + 9} 64 {x + 6} 73 C {x + 4} 74 {x + 1} 74 {x} 72 Z"
        P(g, cut, "crumb", sh=False, gloss=False, flat=True, bbox=(x, 36, x + 23, 72))
        I(g, f"M {x + 6} 73 C {x + 9} 64 {x + 14} 57 {x + 22} 50", "#854434", w=4, op=0.55, clip=cut)


@sym("1f950", "croissant: a plump golden crescent of seven overlapping rolled segments, fat in the middle and tapering to rounded tips that curl down, with flaky caramel layer lines")
def _(g):
    cx, cy = 64, 98

    def at(a, r):
        return cx + r * math.sin(math.radians(a)), cy - r * 0.94 * math.cos(math.radians(a))

    def seg(a0, r0, a1, r1, mid, bulge):
        """segment between two angles: (inner, outer) radius at each end; the outer edge swells by `bulge`"""
        am = (a0 + a1) / 2
        rin, rout = (r0[0] + r1[0]) / 2, (r0[1] + r1[1]) / 2
        q = lambda a, r: f"{f(at(a, r)[0])} {f(at(a, r)[1])}"
        e0, e1 = (r0[1] - r0[0]) / 2, (r1[1] - r1[0]) / 2
        return (f"M {q(a0, r0[1])} Q {q(am, rout + bulge)} {q(a1, r1[1])} Q {q(a1 + mid, (r1[0] + r1[1]) / 2)} {q(a1, r1[0])} "
                f"Q {q(am, rin - 3)} {q(a0, r0[0])} Q {q(a0 - mid, (r0[0] + r0[1]) / 2)} {q(a0, r0[1])} Z")
    parts = []
    for s in (-1, 1):
        parts.append((s, seg(s * 68, (38, 61), s * 100, (43, 52), s * 7, 5)))
    for s in (-1, 1):
        parts.append((s, seg(s * 40, (30, 70), s * 74, (37, 63), s * 9, 9)))
    for s in (-1, 1):
        parts.append((s, seg(s * 14, (25, 75), s * 47, (30, 69), s * 9, 9)))
    parts.append((0, seg(-23, (24, 76), 23, (24, 76), 8, 12)))
    # layer lines start at the outer edge of a segment and run beside its seam, thinning toward the inner curve
    lines = {0: ((-9, 34), (9, 36)), 1: ((37, 36),), 2: ((62, 42),)}
    for k, (s, d) in enumerate(parts):
        P(g, d, "crust", sh=True, gloss=False)
        for a, r in lines.get(3 - k // 2, ()):
            a, bow = a * (s or 1), 5 * (s or (1 if a > 0 else -1))
            I(g, taper_d(at(a * .92, 84), at(a + bow, 68), at(a + bow, 54), at(a, r), 3.8, 0.8), "#9A5228", op=0.45, clip=d)


@sym("1f956", "baguette bread: a long golden baguette lying along the diagonal with five pale slanted scoring cuts, rounded tapered ends and a crust")
def _(g):
    # long slim loaf along the diagonal: drawn horizontally (x -8..136 before rotation), tapered rounded ends
    g.xf = R(-42, 64, 64)
    body = catmull([(-12, 64), (-4, 54), (16, 48.5), (64, 47), (112, 48.5), (132, 54), (140, 64), (132, 74), (112, 80), (64, 82), (16, 80), (-4, 74)], closed=True)
    P(g, body, "crust", bbox=(-12, 47, 140, 82), gloss=True, crown=0.7)
    # scores stay well inside the crust and differ a little in length and angle
    for x, y, h, a in ((17, 64.5, 11.5, -34), (41, 63.5, 15, -28), (66, 65, 16.5, -36), (90, 63.5, 14.5, -29), (111, 64.5, 10.5, -35)):
        def lens(up, lo, dx=0, dy=0):
            return (f"M {f(x - h + dx)} {f(y + dy)} Q {f(x + dx)} {f(y - up + dy)} {f(x + h + dx)} {f(y + dy)} "
                    f"Q {f(x + dx)} {f(y + lo + dy)} {f(x - h + dx)} {f(y + dy)} Z")
        g.xf = mm(R(-42, 64, 64), R(a, x, y))
        # the raised ear: a dark crescent that shares both ends with the cut
        I(g, lens(12, 9), "#854434", op=0.7)
        P(g, lens(6, 9, dy=0.8), "crumb", sh=False, gloss=False, flat=True, bbox=(x - h, y - 6, x + h, y + 6))
    g.xf = None


@sym("1fad3", "flatbread: a soft teardrop-shaped naan flatbread seen at a tilt with puffy golden-brown blisters, charred freckles and a thick edge")
def _(g):
    import random
    rnd = random.Random(1103)
    # teardrop naan lying diagonally (narrow end upper right), thin darker underside showing at the front
    g.xf = R(-24, 64, 66)
    pts = [(6, 66), (12, 48), (30, 38), (56, 38), (84, 44), (106, 52), (119, 59), (121, 67), (114, 74), (102, 80), (84, 87), (56, 94), (30, 94), (12, 84)]
    top = catmull(pts, closed=True)
    # the wall is the front edge swept 5 down between the leftmost and rightmost points; it closes under the top, because
    # sharing the back edge would leave a dark fringe there
    segs = [[tuple(map(float, q)) for q in zip(*[iter(s.split())] * 2)] for s in top[2:-2].split(" C ")]
    a, (b, c, d) = segs[6][-1], segs[7]
    lerp = lambda p, q, t: (p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * t)
    ex = lambda t: [lerp(lerp(a, b, t), lerp(b, c, t), t), lerp(lerp(b, c, t), lerp(c, d, t), t)]
    lo, hi = 0.0, 1.0
    for _ in range(20):
        t = (lo + hi) / 2
        q = ex(t)
        lo, hi = (t, hi) if q[1][0] > q[0][0] else (lo, t)
    q0, q1 = ex(t)
    tip = lerp(q0, q1, t)
    xy = lambda ps, dy=0: " ".join(f"{f(x)} {f(y + dy)}" for x, y in ps)
    wall = f"M {xy(segs[0])} L {xy([tip])} L {xy([tip], 5)} C {xy([q1, lerp(c, d, t), d], 5)} " + " ".join(f"C {xy(s, 5)}" for s in segs[8:]) + " Z"
    P(g, wall, "toast", sh=True, bbox=(6, 43, 124, 99), gloss=False, crown=0.3)
    P(g, top, "naan", sh=False, bbox=(6, 38, 124, 94), gloss=False, crown=0.7)

    def patch(x, y, rx, ry):
        ring = [(x + rx * k * math.cos(i * math.pi / 4), y + ry * k * math.sin(i * math.pi / 4)) for i, k in ((i, rnd.uniform(.88, 1.12)) for i in range(8))]
        return catmull(ring, closed=True)
    # crisp baked blisters with scorched hearts, then a scatter of small freckles
    for x, y, rx, ry in ((32, 56, 11, 8), (64, 51, 9, 6), (91, 62, 10, 7), (48, 76, 12, 8), (78, 76, 8, 6), (20, 74, 5, 4)):
        I(g, patch(x, y, rx * .9, ry * .9), "#E8AC62", clip=top)
        I(g, patch(x + rx * .15, y + ry * .15, rx * .42, ry * .42), "#A85E2C", clip=top)
    fr = Shape()
    for x, y in ((18, 60), (46, 46), (49, 61), (76, 61), (79, 50), (105, 66), (33, 86), (63, 68), (64, 87), (92, 77), (112, 62), (14, 68), (34, 71), (62, 42)):
        fr = fr + Shape().fill(ell(x, y, rnd.uniform(1.8, 2.8), rnd.uniform(1.4, 2))).tf(R(rnd.uniform(-40, 40), x, y))
    I(g, fr, "#A8602E", clip=top)
    g.xf = None


@sym("1f968", "pretzel: a golden-brown pretzel knot with smooth continuous rounded loops and two crossed strands, sprinkled with chunky white salt crystals")
def _(g):
    W_ = 15
    bb = (6, 18, 122, 117)
    # one unbroken rope: up through the twist, round both lobes and the belly, back through the twist
    rope = catmull([(44, 99), (60, 72), (70, 52), (84, 32), (100, 26), (114, 40), (113, 64), (102, 88), (84, 104), (64, 109),
                    (44, 104), (26, 88), (15, 64), (14, 40), (28, 26), (44, 32), (58, 52), (68, 72), (84, 99)])
    P(g, Shape().stroke(rope, W_), "crust", sh=True, bbox=bb, gloss=True, crown=0.7)
    # repaint both ends along the rope's own curve with the same shading, so only their shadows show what lies on top;
    # the lower one starts inside the crossing, where the upper one hides its cap
    first, *_, s16, s17, s18 = rope.split(" C ")[1:]
    c = [float(v) for v in first.split()]
    for d in (f"M 60 72 C {f(c[2])} {f(c[3])} {f(c[0])} {f(c[1])} 44 99", f"M 58 52 C {s17} C {s18}"):
        P(g, Shape().stroke(d, W_), "crust", sh=True, bbox=bb, gloss=True, crown=0.7)
    P(g, Shape().stroke(f"M 44 32 C {s16} C {s17} C {s18}", W_), "crust", sh=False, bbox=bb)
    for x, y, a, k in ((14, 52, 20, 1), (35, 28, -30, 1.1), (101, 27, 30, .95), (113, 62, -15, 1.1), (45, 96, 20, 1), (64, 108, -10, 1.1),
                       (27, 89, 45, .95), (101, 89, -45, 1), (81, 95, 35, .95), (66, 67, -20, 1.05)):
        I(g, Shape().fill(rr(x - 3 * k, y - 2.2 * k, 6 * k, 4.4 * k, 1.2)).tf(R(a, x, y)), "#FFFFFF", op=0.95)


@sym("1f96f", "bagel: a golden ring-shaped bagel seen at a tilt with a deep central hole, a thick front wall and a scatter of pale sesame seeds")
def _(g):
    # puffy torus at a tilt: front wall, top surface with a real see-through hole, far inner wall visible inside it
    # upright sides join the two ellipses, so the outline has no kink where they cross
    wall = "M 10 62 L 10 72 " + arc(64, 72, 54, 180, 0, move=False, ry=40) + " L 118 62 " + arc(64, 62, 54, 0, -180, move=False, ry=40) + " Z"
    P(g, Shape().fill(wall + " " + ell(64, 72, 18, 10), eo=True), "toast", sh=True, bbox=(10, 32, 118, 112), gloss=False, crown=0.3)
    top = Shape().fill(ring_d(64, 62, 54, 18, 40, 10), eo=True)
    P(g, top, "crust", sh=False, bbox=(10, 22, 118, 102), gloss=True, crown=0.8)
    hole = ell(64, 62, 18, 10)
    P(g, ell(64, 56, 18, 9), "toast", sh=False, flat=True, bbox=(46, 47, 82, 65), clip=hole)
    # torus roll: dark seam around the hole, light ridge around the crown of the ring
    # and clipped to the dough: the page shows through the lower part of the hole
    xs = [(k / 20, math.sqrt(1 - (k / 20) ** 2)) for k in range(-20, 21)]
    gap = [(64 + 18 * u, max(56 + 9 * h, 72 - 10 * h), 62 + 10 * h) for u, h in xs]
    gap = [q for q in gap if q[1] < q[2]]
    through = poly_d([(x, y) for x, y, _ in gap] + [(x, y) for x, _, y in gap[::-1]])
    soft(g, Shape().stroke(ell(64, 63, 21, 12.5), 4), "#854434", 0.45, 1.8, clip="M 0 0 L 0 128 L 128 128 L 128 0 Z " + through)
    for x, y, a in ((25, 58, 20), (40, 44, -20), (60, 34, 40), (84, 38, 10), (100, 58, 60), (92, 80, -30), (70, 86, 20), (44, 84, 70), (24, 78, 0), (88, 68, 70), (36, 67, -40)):
        I(g, Shape().fill(ell(x, y, 3.6, 1.8)).tf(R(a, x, y)), "#FFF4CC", op=0.95)


@sym("1f95e", "pancakes: a stack of three fluffy golden pancakes with a yellow butter pat on top and amber maple syrup running down the sides")
def _(g):
    plate(g, 64, 104, 58, 14)

    def cake(y, shadow="auto"):
        # front wall (golden side with a pale fluffy crumb band) + caramel top
        P(g, Shape().fill(rr(14, y, 100, 18, 9)).fill(ell(64, y + 9, 50, 13)), "crust", bbox=(14, y - 4, 114, y + 22), gloss=False, crown=0.5, shadow=shadow)
        I(g, Shape().stroke(arc(64, y + 4.5, 50, 0, 180, ry=13), 3), "#FFE3A8", op=0.6, clip=rr(14, y, 100, 18, 9) + " " + ell(64, y + 9, 50, 13))
        P(g, ell(64, y, 50, 13), "toast", sh=False, bbox=(14, y - 13, 114, y + 13), gloss=False, crown=0.7)
    cake(82, PAPER_SHADE)
    cake(64)
    cake(46)
    # glossy translucent syrup pool on top with three rounded drips over the edge
    syr = ("M 22 46 C 20 36 40 31 64 32 C 88 31 108 36 106 46 C 106 52 102 56 98 58 L 98 72 C 98 77 91 77 91 72 L 91 59 "
           "C 82 61 72 62 66 62 L 66 82 C 66 87 59 87 59 82 L 59 61 C 50 61 42 59 36 57 L 36 66 C 36 71 29 71 29 66 L 29 54 C 24 52 22 49 22 46 Z")
    P(g, syr, "syrup", sh=False, bbox=(20, 31, 108, 87), gloss=True, crown=0.8)
    # butter pat: tilted cube (front face + lighter top) with a small melt pool
    soft(g, ell(66, 40, 20, 5), "#FFE89A", 0.7, 1.6)
    P(g, "M 50 30 L 80 30 L 82 38 L 52 40 Z", "butter", sh=True, bbox=(50, 30, 82, 40), gloss=False, crown=0.4)
    I(g, "M 50 30 L 80 30 L 82 38 L 52 40 Z", "#FFC02E", op=0.4)
    P(g, "M 52 22 L 78 20 L 80 30 L 50 30 Z", "butter", sh=False, bbox=(50, 20, 80, 30), gloss=False, crown=0.9)


@sym("1f9c7", "waffle: a golden square waffle with a deep grid of square pockets, a yellow butter pat in the middle and amber maple syrup pooling and dripping across the top")
def _(g):
    g.xf = R(-6, 64, 64)
    P(g, rr(16, 24, 96, 94, 16), "toast", sh=True, bbox=(16, 24, 112, 118), gloss=False, crown=0.3)
    top = rr(16, 20, 96, 92, 16)
    P(g, top, "crust", sh=False, bbox=(16, 20, 112, 112), gloss=False, crown=0.8)
    # 4x4 deep pockets: dark recessed floor, shadow under the upper/left lip, light on the lower/right inner wall
    pk, lip, lit = Shape(), Shape(), Shape()
    for j in range(4):
        for i in range(4):
            x, y = 24 + i * 21.5, 28 + j * 21
            pk.fill(rr(x, y, 16, 15, 3.5))
            lip = lip + Shape().stroke(f"M {f(x + 1)} {f(y + 13)} L {f(x + 1)} {f(y + 2)} L {f(x + 14)} {f(y + 2)}", 2.4)
            lit = lit + Shape().stroke(f"M {f(x + 2)} {f(y + 14)} L {f(x + 15)} {f(y + 14)} L {f(x + 15)} {f(y + 3)}", 1.6)
    P(g, pk, "waffpock", sh=False, bbox=(24, 28, 108, 108), flat=True)
    I(g, lip, "#6E2E2A", op=0.45, clip=top)
    I(g, lit, "#FFE3A8", op=0.6, clip=top)
    # opaque syrup pooled round the butter, running down the grid and dripping over the front edge
    syr = ("M 40 62 C 34 48 48 40 60 43 C 70 33 94 38 92 54 C 100 66 92 78 82 75 L 82 115 C 82 125 69 125 69 115 L 69 84 "
           "C 69 76 63 75 61 80 C 59 92 46 91 47 81 C 48 73 44 69 40 62 Z")
    P(g, syr, "syrup", sh=True, bbox=(36, 34, 98, 123), gloss=False, crown=0.5)
    face = "M 50 56 L 80 53 L 81 63 Q 81 66 78 66 L 54 68 Q 51 68 51 65 Z"
    P(g, face, "butter", sh=True, bbox=(50, 53, 81, 68), gloss=False, crown=0.4)
    I(g, face, "#FFC02E", op=0.4)
    P(g, "M 52 45 Q 52 43 54 43 L 74 41 Q 77 41 78 43 L 80 53 L 50 56 Z", "butter", sh=False, bbox=(50, 41, 80, 56), gloss=False, crown=0.9)
    g.xf = None


@sym("1f9c0", "cheese wedge: a yellow cheese wedge with a slanted lighter top plane, round holes in every face and a rounded rind end")
def _(g):
    # triangular prism, 3/4 view: depth vector (18,-16), steeper than the 82:44 slope so the top plane opens up
    front = rpoly([(10, 108), (10, 80), (92, 36), (92, 108)], [4, 4, 0.5, 1.5])
    # the top runs on under the front face: ending both on one line let the dark rind show through
    top = poly_d([(2, 92), (92, 44), (92, 36), (120, 12), (26, 60), (2, 74)])
    rind = poly_d([(92, 36), (120, 12), (120, 92), (92, 114)])
    # one rounded outline; both planes are cut from it, so no face can poke past a corner
    whole = rpoly([(10, 108), (10, 80), (28, 64), (110, 20), (110, 92), (92, 108)], [4, 4, 3, 7, 4, 1.5])
    P(g, whole, "cheeserind", bbox=(92, 24, 114, 108), gloss=False, crown=0.4)
    P(g, top, "cheesetop", sh=False, bbox=(10, 24, 114, 80), gloss=False, crown=0.6, clip=whole)
    P(g, front, "cheese", sh=False, bbox=(10, 36, 92, 108), gloss=False, crown=0.7)
    I(g, "M 12 79 L 92 36 L 92 107", "#E0901E", w=2, op=0.75)
    # holes: shaded inner wall at upper-left, lit floor at lower-right; one bitten into the top edge
    for x, y, rx, ry in ((30, 94, 9, 7.5), (62, 90, 7, 6), (74, 62, 8, 7), (46, 74, 5, 4.4), (101, 62, 4, 6)):
        clip = rind if x > 92 else front
        I(g, Shape().fill(ell(x, y, rx, ry)), "#C8741E", op=0.85, clip=clip)
        I(g, Shape().fill(ell(x + rx * 0.2, y + ry * 0.22, rx * 0.78, ry * 0.7)), "#FFC83E", op=0.95, clip=clip)
    I(g, Shape().fill(ell(58, 50, 5.5, 3)).tf(R(-28, 58, 50)), "#E8A030", op=0.9, clip=top)


@sym("1f356", "meat on bone: a thick roasted barrel of meat skewered on a pale bone whose rounded knobs stick out of both ends, tilted diagonally")
def _(g):
    g.xf = R(-28, 64, 64)
    bone = (Shape().fill(rr(12, 57, 104, 14, 6))
            .disc(14, 55, 8.5).disc(14, 73, 8.5)
            .disc(114, 55, 8.5).disc(114, 73, 8.5))
    P(g, bone, "bone2", sh=True, bbox=(6, 46, 122, 82), crown=0.6)
    # rounded barrel: bulging top/bottom, slightly convex ends
    body = "M 32 33 C 48 23 72 21 87 28 C 101 35 106 50 106 64 C 106 78 101 93 87 100 C 72 107 48 105 32 95 C 24 84 24 44 32 33 Z"
    P(g, body, "roast", sh=True, bbox=(24, 24, 106, 104), gloss=True, crown=0.7)
    P(g, ell(32, 64, 9, 31), "meat", sh=False, bbox=(23, 33, 41, 95), gloss=False, crown=0.6)
    # seared edge of the crust, then the paler ring in the meat
    I(g, Shape().stroke(ell(32, 64, 9, 31), 3.6), "#8A3A26", op=0.55, clip=ell(32, 64, 9, 31))
    I(g, Shape().stroke(ell(32, 64, 6, 21), 1.4), "#CF3F5A", op=0.5)
    P(g, ell(32, 64, 4.5, 9), "bone2", sh=False, bbox=(27, 55, 37, 73), crown=0.6)
    for x in (52, 68, 82):
        I(g, f"M {x} 40 C {x + 5} 56 {x + 5} 72 {x} 90", "#4F1E26", w=2.4, op=0.35)
    g.xf = None


@sym("1f357", "poultry leg: a crispy golden-brown fried drumstick with a plump teardrop of meat and a thin pale bone ending in two small knobs at the lower right")
def _(g):
    import random
    rnd = random.Random(357)
    g.xf = R(-42, 64, 66)
    # bone: shaft + two close knobs, drawn first so the meat overlaps its top
    P(g, rr(59.5, 80, 9, 30, 4), "bone2", sh=True, bbox=(59, 80, 69, 110), crown=0.5)
    P(g, circ(58.5, 112, 6.2), "bone2", sh=True, bbox=(52, 106, 65, 118), crown=0.6)
    P(g, circ(70, 112, 6.2), "bone2", sh=True, bbox=(63, 106, 77, 118), crown=0.6)
    # one smooth plump teardrop drawn into the neck around the bone
    body = ("M 64 8 C 88 8 102 24 102 44 C 102 62 89 70 79 78 C 73 83 73 88 71 90 C 67 94 61 94 57 90 C 55 88 55 83 49 78 "
            "C 39 70 26 62 26 44 C 26 24 40 8 64 8 Z")
    P(g, body, "friedc", bbox=(26, 8, 102, 93), gloss=False, crown=0.7)
    pts = scatter(rnd, 36, (32, 12, 96, 84), lambda x, y: ((x - 64) / 33) ** 2 + ((y - 44) / 31) ** 2 < 1 or (abs(x - 64) < 10 and 70 < y))
    cr = Shape()
    for x, y in pts[:21]:
        cr = cr + Shape().fill(ell(x, y, rnd.uniform(1.6, 3.4), rnd.uniform(1.2, 2.4))).tf(R(rnd.uniform(0, 180), x, y))
    I(g, cr, "#FFD98A", op=0.55, clip=body)
    cr2 = Shape()
    for x, y in pts[21:]:
        cr2.disc(x, y, rnd.uniform(1.0, 1.8))
    I(g, cr2, "#8A3A26", op=0.45, clip=body)
    g.xf = None


@sym("1f969", "cut of meat: a raw pink-red steak with a rim of creamy white fat, soft marbling veins running in from the rim and a round pale bone on one side, seen at a slight tilt with a thick front edge")
def _(g):
    import random
    rnd = random.Random(969)
    # irregular ribeye at a slight tilt: thick front edge, top face; fat cap only along the upper-left rim
    pts = [(10, 58), (20, 38), (44, 30), (66, 34), (90, 26), (110, 36), (116, 58), (106, 80), (84, 90), (62, 98), (36, 96), (16, 82)]
    P(g, catmull([(x, y + 8) for x, y in pts], closed=True), "steakside", sh=True, bbox=(12, 34, 114, 104), crown=0.2, gloss=False)
    top = catmull(pts, closed=True)
    # the fat rim is the whole top face; the lean is the same outline shrunk toward the lower right, so the rim tapers
    # smoothly from a thick upper-left cap instead of ending in a cut edge
    P(g, top, "fat", bbox=(10, 26, 116, 98), gloss=False, crown=0.6, shadow=RAMPS["steakside"]["deep"])
    lean = catmull([(90 + (x - 90) * 0.86, 78 + (y - 78) * 0.84) for x, y in pts], closed=True)
    P(g, lean, "steak", sh=False, bbox=(20, 34, 112, 96), gloss=False, crown=0.6)
    # T-bone strip along the right edge (elongated, no inner dot)
    bone = "M 92 40 C 98 36 108 44 110 52 C 112 62 108 76 102 84 C 98 88 94 84 96 78 C 100 68 100 56 94 48 C 90 44 90 42 92 40 Z"
    P(g, bone, "bone2", sh=False, bbox=(90, 36, 112, 88), gloss=False, crown=0.6, clip=top)
    # marbling: soft veins that branch off the fat rim and thin out in the lean - never crisp scribbles
    mv = Shape()
    for v in (((16, 64), (32, 56), (44, 64), (62, 57), 5.5), ((40, 60), (46, 60), (50, 68), (58, 70), 2.6),
              ((36, 97), (42, 86), (54, 86), (64, 76), 5), ((22, 82), (28, 76), (34, 77), (42, 73), 4),
              ((70, 38), (68, 48), (78, 52), (80, 62), 4.5), ((76, 96), (76, 88), (84, 84), (86, 76), 4)):
        mv = mv + Shape().fill(taper_d(*v, 0.8))
    soft(g, mv, "#FFDCD8", 0.75, 0.6, clip=lean)


@sym("1f953", "bacon: two crinkled strips of crispy bacon lying diagonally, red-brown meat bands alternating with creamy fat stripes")
def _(g):
    def strip(cx, cy, length, amp, ang, ph, n=40):
        """centreline + unit normals of a crinkled strip running along ang"""
        ca, sa = math.cos(math.radians(ang)), math.sin(math.radians(ang))
        cl = []
        for i in range(n + 1):
            u = (i / n - 0.5) * length
            v = amp * math.sin(ph + (i / n) * 3.2 * math.pi)
            cl.append((cx + u * ca - v * sa, cy + u * sa + v * ca))
        nr = []
        for i in range(n + 1):
            x0, y0 = cl[max(0, i - 1)]; x1, y1 = cl[min(n, i + 1)]
            dx, dy = x1 - x0, y1 - y0; l = math.hypot(dx, dy) or 1
            nr.append((-dy / l, dx / l))
        return cl, nr

    def band(cl, nr, o0, o1):
        a_ = [(x + nx * o0, y + ny * o0) for (x, y), (nx, ny) in zip(cl, nr)]
        b_ = [(x + nx * o1, y + ny * o1) for (x, y), (nx, ny) in zip(cl[::-1], nr[::-1])]
        # straight cut ends: repeat the corner points so the spline doesn't overshoot into hooks
        return poly_d(a_ + b_)
    for cx, cy, ph in ((62, 46, 0.0), (66, 84, 1.8)):
        cl, nr = strip(cx, cy, 108, 6, -24, ph)
        body = band(cl, nr, -13, 13)
        P(g, body, "bacon2", bbox=(6, cy - 40, 122, cy + 40), gloss=False, crown=0.6)
        # two creamy fat stripes of unequal width, plus a thin dark crisp edge on the lower side
        I(g, band(cl, nr, -8.5, -4.5), "#FFEBDC", op=0.95, clip=body)
        I(g, band(cl, nr, 3, 5.5), "#FFEBDC", op=0.9, clip=body)
        I(g, band(cl, nr, 10, 13), "#6E1A2E", op=0.4, clip=body)
        # crinkle shading: darker in the wave troughs
        for i in range(4, len(cl) - 3, 8):
            x, y = cl[i]
            soft(g, ell(x, y, 5, 14), "#5A1030", 0.25, 2.5, clip=body)
