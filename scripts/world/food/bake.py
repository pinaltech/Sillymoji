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


@sym("1f35e", "bread: a golden-brown loaf of bread with a domed scored top showing three pale diagonal cuts and a visible front side wall")
def _(g):
    # loaf: front side wall (darker), then the domed top that overhangs it slightly
    wall = "M 11 74 L 12 98 C 13 106 19 110 28 110 L 100 110 C 109 110 115 106 116 98 L 117 74 Z"
    P(g, wall, "toast", bbox=(11, 74, 117, 110), gloss=False, crown=0.4)
    dome = "M 9 76 C 6 50 32 34 64 34 C 96 34 122 50 119 76 C 119 82 110 84 64 84 C 18 84 9 82 9 76 Z"
    P(g, dome, "crust", bbox=(6, 34, 122, 84), gloss=True, crown=0.7)
    # three diagonal scores: opened crumb with a dark lower lip and a light upper lip
    for x in (32, 54, 76):
        cut = f"M {x} 72 C {x + 4} 60 {x + 12} 50 {x + 20} 43 C {x + 22} 45 {x + 23} 48 {x + 22} 50 C {x + 14} 57 {x + 9} 64 {x + 6} 73 C {x + 4} 74 {x + 1} 74 {x} 72 Z"
        P(g, cut, "crumb", sh=False, gloss=False, flat=True, bbox=(x, 36, x + 23, 72))
        I(g, f"M {x + 6} 73 C {x + 9} 64 {x + 14} 57 {x + 22} 50", "#854434", w=1.8, op=0.55)
        I(g, f"M {x} 72 C {x + 4} 60 {x + 12} 50 {x + 20} 43", "#FFE3A8", w=1.4, op=0.8)
    I(g, "M 18 64 C 20 54 28 46 40 42", "#FFFFFF", w=3.2, op=0.55)


@sym("1f950", "croissant: a golden flaky crescent croissant of overlapping buttery segments with caramel fold lines, the fat middle ringed by smaller tapering side segments curling to two tips")
def _(g):
    # one tapered crescent (width profile along an arc centreline), bands shown as wrap creases
    acx, acy, ar, sq = 64, 112, 46, 0.92
    a0, a1 = -172, -8

    def C(t):
        th = math.radians(a0 + (a1 - a0) * t)
        return acx + ar * math.cos(th), acy + ar * math.sin(th) * sq, th
    Wd = lambda t: 3.5 + 20 * math.sin(math.pi * t) ** 0.9
    out_, in_ = [], []
    for k in range(25):
        t = k / 24
        x, y, th = C(t)
        nx, ny = math.cos(th), math.sin(th) * sq
        nl = math.hypot(nx, ny)
        out_.append((x + nx / nl * Wd(t), y + ny / nl * Wd(t)))
        in_.append((x - nx / nl * Wd(t) * 0.8, y - ny / nl * Wd(t) * 0.8))
    body = catmull(out_ + in_[::-1], closed=True)
    P(g, body, "crust", bbox=(8, 40, 120, 118), gloss=True, crown=0.7)
    # wrap creases: curved bands bowing toward the middle, caramel shadow + light ridge
    cr, lt = Shape(), Shape()
    for t in (0.14, 0.27, 0.4, 0.6, 0.73, 0.86):
        x, y, th = C(t)
        nx, ny = math.cos(th), math.sin(th) * sq
        nl = math.hypot(nx, ny); nx, ny = nx / nl, ny / nl
        tx, ty = -ny, nx
        bow = (6 if t < 0.5 else -6) * math.sin(math.pi * t)
        w = Wd(t)
        p0 = (x + nx * w * 1.1, y + ny * w * 1.1); p2 = (x - nx * w * 0.9, y - ny * w * 0.9)
        p1 = (x + tx * bow, y + ty * bow)
        cr = cr + Shape().stroke(f"M {f(p0[0])} {f(p0[1])} Q {f(p1[0])} {f(p1[1])} {f(p2[0])} {f(p2[1])}", 2.2)
        o = 2.6 if t < 0.5 else -2.6
        lt = lt + Shape().stroke(f"M {f(p0[0] + tx * o)} {f(p0[1] + ty * o)} Q {f(p1[0] + tx * o)} {f(p1[1] + ty * o)} {f(p2[0] + tx * o)} {f(p2[1] + ty * o)}", 1.4)
    soft(g, cr, "#854434", 0.55, 1.0, clip=body)
    I(g, lt, "#FFE3A8", op=0.55, clip=body)
    I(g, "M 46 58 C 54 50 66 48 78 51", "#FFF4CC", w=3.4, op=0.7, clip=body)


@sym("1f956", "baguette bread: a long golden baguette lying along the diagonal with five pale slanted scoring cuts, rounded tapered ends and a glossy crust")
def _(g):
    # long slim loaf along the diagonal: drawn horizontally (x -8..136 before rotation), tapered rounded ends
    g.xf = R(-42, 64, 64)
    body = catmull([(-12, 64), (-4, 54), (16, 48.5), (64, 47), (112, 48.5), (132, 54), (140, 64), (132, 74), (112, 80), (64, 82), (16, 80), (-4, 74)], closed=True)
    P(g, body, "crust", bbox=(-12, 47, 140, 82), gloss=True, crown=0.7)
    # five overlapping diagonal scores (grigne): opened crumb, dark lower lip, light upper lip
    for x in (14, 40, 66, 92, 118):
        cut = f"M {x - 12} 72 C {x - 6} 62 {x + 4} 55 {x + 14} 53 C {x + 15} 55 {x + 14} 57 {x + 12} 58 C {x + 4} 61 {x - 4} 67 {x - 8} 74 C {x - 10} 75 {x - 12} 74 {x - 12} 72 Z"
        P(g, cut, "crumb", sh=False, gloss=False, flat=True, bbox=(x - 12, 53, x + 15, 75))
        I(g, f"M {x - 8} 74 C {x - 4} 67 {x + 4} 61 {x + 12} 58", "#854434", w=1.6, op=0.55)
        I(g, f"M {x - 12} 72 C {x - 6} 62 {x + 4} 55 {x + 14} 53", "#FFE3A8", w=1.2, op=0.8)
    I(g, "M 0 58 C 20 51 44 50 64 50", "#FFFFFF", w=2.6, op=0.5, clip=body)
    g.xf = None


@sym("1fad3", "flatbread: a round soft pita or naan flatbread seen at a tilt with puffy golden-brown blisters, charred freckles and a thick edge")
def _(g):
    import random
    rnd = random.Random(1103)
    # teardrop naan lying diagonally (narrow end upper right), thin darker underside showing at the front
    g.xf = R(-24, 64, 66)
    pts = [(6, 66), (12, 48), (30, 38), (56, 38), (84, 44), (108, 54), (124, 64), (108, 76), (84, 86), (56, 94), (30, 94), (12, 84)]
    under = catmull([(x, y + 5) for x, y in pts], closed=True)
    top = catmull(pts, closed=True)
    P(g, under, "toast", sh=True, bbox=(6, 43, 124, 99), gloss=False, crown=0.3)
    P(g, top, "naan", sh=False, bbox=(6, 38, 124, 94), gloss=False, crown=0.7)
    # low soft puffs (light) with soft shade beneath - no discrete discs
    for x, y, rx, ry in ((30, 58, 14, 8), (60, 54, 16, 8), (90, 62, 12, 6), (44, 78, 14, 7), (74, 80, 12, 6)):
        soft(g, ell(x + 1, y + 4, rx, ry * 0.7), "#C8915A", 0.35, 3, clip=top)
        soft(g, ell(x, y, rx * 0.8, ry * 0.6), "#FFFCEA", 0.7, 2.6, clip=top)
    # leopard char: scattered irregular soft blotches, denser on the puffs
    ch = Shape()
    for _ in range(26):
        x, y = rnd.uniform(16, 112), rnd.uniform(44, 90)
        ch = ch + Shape().fill(ell(x, y, rnd.uniform(1.2, 3.6), rnd.uniform(0.9, 2.2))).tf(R(rnd.uniform(-40, 40), x, y))
    soft(g, ch, "#7A3A22", 0.65, 0.7, clip=top)
    I(g, "M 16 64 C 18 54 26 47 38 44", "#FFFFFF", w=2.6, op=0.45, clip=top)
    g.xf = None


@sym("1f968", "pretzel: a glossy golden-brown twisted pretzel knot with smooth continuous rounded loops and a braided central twist, sprinkled with chunky white salt crystals")
def _(g):
    W_ = 15
    # main rope: right lobe -> belly -> left lobe (the two arms are drawn separately so they cross at the twist)
    loop = catmull([(70, 52), (84, 32), (100, 26), (114, 40), (113, 64), (102, 88), (84, 104), (64, 109), (44, 104), (26, 88), (15, 64), (14, 40), (28, 26), (44, 32), (58, 52)])
    P(g, Shape().stroke(loop, W_), "crust", sh=True, bbox=(6, 18, 122, 117), gloss=True, crown=0.7)
    # arm A (under): from the right lobe down to rest on the belly at lower left
    L(g, catmull([(70, 52), (60, 70), (50, 86), (44, 98)]), W_, "crust", sh=True, bbox=(36, 44, 78, 106), gloss=True, crown=0.6)
    # arm B (over): from the left lobe down to rest on the belly at lower right
    L(g, catmull([(58, 52), (68, 70), (78, 86), (84, 98)]), W_, "crust", sh=True, bbox=(50, 44, 92, 106), gloss=True, crown=0.6)
    for d in ("M 22 70 C 16 52 20 34 32 28", "M 90 30 C 100 26 108 32 110 44", "M 58 58 C 64 66 70 76 76 86"):
        I(g, Shape().stroke(d, 2.8), "#FFF4CC", op=0.5)
    for x, y, a in ((14, 52, 20), (35, 28, -30), (101, 27, 30), (113, 62, -15), (50, 104, 20), (78, 105, -25), (27, 89, 45), (101, 89, -45), (55, 78, 10), (67, 68, -20)):
        I(g, Shape().fill(rr(x - 3, y - 2.2, 6, 4.4, 1.2)).tf(R(a, x, y)), "#FFFFFF", op=0.95)


@sym("1f96f", "bagel: a glossy golden ring-shaped bagel seen at a tilt with a deep central hole, a thick front wall and a scatter of pale sesame seeds")
def _(g):
    # puffy torus at a tilt: front wall, top surface with a real see-through hole, far inner wall visible inside it
    P(g, Shape().fill(ring_d(64, 72, 54, 18, 40, 10), eo=True), "toast", sh=True, bbox=(10, 32, 118, 112), gloss=False, crown=0.3)
    top = Shape().fill(ring_d(64, 62, 54, 18, 40, 10), eo=True)
    P(g, top, "crust", sh=False, bbox=(10, 22, 118, 102), gloss=True, crown=0.8)
    hole = ell(64, 62, 18, 10)
    P(g, ell(64, 56, 18, 9), "toast", sh=False, flat=True, bbox=(46, 47, 82, 65), clip=hole)
    # torus roll: dark seam around the hole, light ridge around the crown of the ring
    soft(g, Shape().stroke(ell(64, 63, 21, 12.5), 4), "#854434", 0.45, 1.8)
    soft(g, Shape().stroke(ell(64, 60, 37, 25), 6), "#FFE3A8", 0.45, 3)
    for x, y, a in ((28, 62, 20), (40, 44, -20), (60, 34, 40), (84, 38, 10), (100, 58, 60), (92, 80, -30), (70, 86, 20), (44, 84, 70), (24, 78, 0), (84, 66, 10), (46, 66, -40)):
        I(g, Shape().fill(ell(x, y, 3.6, 1.8)).tf(R(a, x, y)), "#FFF4CC", op=0.95)
    I(g, "M 22 54 C 26 42 36 34 48 30", "#FFFFFF", w=3.2, op=0.55)


@sym("1f95e", "pancakes: a stack of three fluffy golden pancakes with a yellow butter pat on top and glossy amber maple syrup running down the sides")
def _(g):
    plate(g, 64, 104, 58, 14)

    def cake(y):
        # front wall (golden side with a pale fluffy crumb band) + caramel top
        P(g, Shape().fill(rr(14, y, 100, 18, 9)).fill(ell(64, y + 9, 50, 13)), "crust", bbox=(14, y - 4, 114, y + 22), gloss=False, crown=0.5)
        I(g, f"M 18 {y + 5} Q 64 {y + 12} 110 {y + 5}", "#FFF4CC", w=2.6, op=0.75)
        P(g, ell(64, y, 50, 13), "toast", sh=False, bbox=(14, y - 13, 114, y + 13), gloss=False, crown=0.7)
    for y in (82, 64, 46):
        cake(y)
    # glossy translucent syrup pool on top with three rounded drips over the edge
    syr = ("M 22 46 C 20 36 40 31 64 32 C 88 31 108 36 106 46 C 106 52 102 56 98 58 L 98 72 C 98 77 91 77 91 72 L 91 59 "
           "C 82 61 72 62 66 62 L 66 82 C 66 87 59 87 59 82 L 59 61 C 50 61 42 59 36 57 L 36 66 C 36 71 29 71 29 66 L 29 54 C 24 52 22 49 22 46 Z")
    P(g, syr, "syrup", sh=False, bbox=(20, 31, 108, 87), gloss=True, crown=0.8)
    spec(g, 40, 40, 9, 2.2, -6, 0.9)
    for x, y0, y1 in ((95, 62, 70), (62.5, 66, 80), (32.5, 58, 64)):
        I(g, f"M {x - 1.4} {y0} L {x - 1.4} {y1}", "#FFFFFF", w=1.6, op=0.7)
    # butter pat: tilted cube (front face + lighter top) with a small melt pool
    soft(g, ell(66, 40, 20, 5), "#FFE89A", 0.7, 1.6)
    P(g, "M 50 30 L 80 30 L 82 38 L 52 40 Z", "butter", sh=True, bbox=(50, 30, 82, 40), gloss=False, crown=0.4)
    P(g, "M 52 22 L 78 20 L 80 30 L 50 30 Z", "butter", sh=False, bbox=(50, 20, 80, 30), gloss=False, crown=0.9)
    I(g, "M 54 23.5 L 74 22", "#FFFFFF", w=1.6, op=0.7)


@sym("1f9c7", "waffle: a golden square waffle with a deep grid of square pockets, a yellow butter pat in the middle and glossy amber maple syrup pooling and dripping across the top")
def _(g):
    g.xf = R(-6, 64, 64)
    P(g, rr(16, 24, 96, 94, 16), "toast", sh=True, bbox=(16, 24, 112, 118), gloss=False, crown=0.3)
    top = rr(16, 20, 96, 92, 16)
    P(g, top, "crust", sh=False, bbox=(16, 20, 112, 112), gloss=False, crown=0.8)
    I(g, "M 20 60 L 20 38 C 20 30 24 25 32 24", "#FFF4CC", w=2.6, op=0.6, clip=top)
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
    # one glossy syrup pool upper-right that runs down a pocket column, butter cube off-centre upper-left
    syr = catmull([(60, 40), (68, 30), (84, 28), (98, 32), (104, 44), (98, 52), (100, 62), (93, 66), (92, 84), (88, 89), (84, 84), (84, 68), (74, 64), (66, 66), (60, 58), (62, 50)], closed=True)
    P(g, syr, "syrup", sh=False, bbox=(58, 26, 106, 90), gloss=False, crown=0.5, op=0.82)
    I(g, "M 70 36 C 76 32 86 31 94 34", "#FFFFFF", w=2.2, op=0.75)
    I(g, "M 87 70 L 87 82", "#FFFFFF", w=1.4, op=0.6)
    P(g, "M 34 44 L 58 42 L 60 50 L 36 53 Z", "butter", sh=True, bbox=(34, 42, 60, 53), gloss=False, crown=0.4)
    P(g, "M 36 36 L 56 34 L 58 42 L 34 44 Z", "butter", sh=False, bbox=(34, 34, 58, 44), gloss=False, crown=0.9)
    I(g, "M 38 37.5 L 53 36", "#FFFFFF", w=1.5, op=0.7)
    g.xf = None


@sym("1f9c0", "cheese wedge: a yellow cheese wedge with a slanted lighter top plane, a front face with three round holes and a rounded rind end")
def _(g):
    # triangular prism, 3/4 view: depth vector (18,-16), steeper than the 82:44 slope so the top plane opens up
    front = rpoly([(10, 108), (10, 80), (92, 36), (92, 108)], [4, 4, 0.5, 1.5])
    top = rpoly([(10, 80), (92, 36), (110, 20), (28, 64)], [1.5, 0.5, 3, 4])
    rind = rpoly([(92, 36), (110, 20), (110, 92), (92, 108)], [0.5, 3, 4, 1.5])
    P(g, rind, "cheeserind", bbox=(92, 24, 114, 108), gloss=False, crown=0.4)
    P(g, top, "cheesetop", sh=False, bbox=(10, 24, 114, 80), gloss=False, crown=0.6)
    P(g, front, "cheese", sh=False, bbox=(10, 36, 92, 108), gloss=False, crown=0.7)
    # holes: shaded inner wall at upper-left, lit floor at lower-right; one bitten into the top edge
    for x, y, rx, ry in ((30, 94, 9, 7.5), (62, 90, 7, 6), (74, 62, 8, 7), (46, 74, 5, 4.4), (101, 62, 4, 6)):
        clip = rind if x > 92 else front
        I(g, Shape().fill(ell(x, y, rx, ry)), "#C8741E", op=0.85, clip=clip)
        I(g, Shape().fill(ell(x + rx * 0.2, y + ry * 0.22, rx * 0.78, ry * 0.7)), "#FFC83E", op=0.95, clip=clip)
    I(g, Shape().fill(ell(58, 50, 5.5, 3)).tf(R(-28, 58, 50)), "#E8A030", op=0.9, clip=top)
    I(g, "M 16 78 L 88 39", "#FFFBD0", w=2.4, op=0.85)
    I(g, "M 14 90 L 14 100", "#FFFFFF", w=2.6, op=0.5)


@sym("1f356", "meat on bone: a thick glazed roasted barrel of meat skewered on a pale bone whose rounded knobs stick out of both ends, tilted diagonally")
def _(g):
    g.xf = R(-28, 64, 64)
    bone = (Shape().fill(rr(12, 57, 104, 14, 6))
            .disc(14, 55, 8.5).disc(14, 73, 8.5)
            .disc(114, 55, 8.5).disc(114, 73, 8.5))
    P(g, bone, "bone2", sh=True, bbox=(6, 46, 122, 82), crown=0.6)
    # rounded barrel: bulging top/bottom, slightly convex ends
    P(g, "M 32 32 C 48 23 72 21 87 28 C 101 35 106 50 106 64 C 106 78 101 93 87 100 C 72 107 48 105 32 96 C 24 84 24 44 32 32 Z", "roast", sh=True, bbox=(24, 24, 106, 104), gloss=True, crown=0.7)
    P(g, ell(32, 64, 9, 31), "meat", sh=False, bbox=(23, 33, 41, 95), gloss=False, crown=0.6)
    I(g, Shape().stroke(ell(32, 64, 6, 21), 1.4), "#CF3F5A", op=0.5)
    P(g, ell(32, 64, 4.5, 9), "bone2", sh=False, bbox=(27, 55, 37, 73), crown=0.6)
    for x in (52, 68, 82):
        I(g, f"M {x} 40 C {x + 5} 56 {x + 5} 72 {x} 90", "#4F1E26", w=2.4, op=0.35)
    g.xf = None
    spec(g, 52, 42, 7.5, 2.8, -32, 0.8)


@sym("1f357", "poultry leg: a crispy golden-brown fried drumstick with a plump teardrop of meat and a thin pale bone ending in two small knobs at the lower left")
def _(g):
    import random
    rnd = random.Random(357)
    g.xf = R(-42, 64, 66)
    # bone: shaft + two close knobs, drawn first so the meat overlaps its top
    P(g, rr(59.5, 80, 9, 30, 4), "bone2", sh=True, bbox=(59, 80, 69, 110), crown=0.5)
    P(g, circ(58.5, 112, 6.2), "bone2", sh=True, bbox=(52, 106, 65, 118), crown=0.6)
    P(g, circ(70, 112, 6.2), "bone2", sh=True, bbox=(63, 106, 77, 118), crown=0.6)
    # plump teardrop drumstick tapering into a short neck, with a crispy bumpy outline
    base = [(64, 8), (84, 12), (98, 28), (100, 50), (92, 68), (78, 80), (70, 88), (58, 88), (50, 80), (36, 68), (28, 50), (30, 28), (44, 12)]
    pts = []
    for i, (x, y) in enumerate(base):
        if 1 <= i <= 4 or 9 <= i <= 12:
            dx, dy = x - 64, y - 46
            k = 1 + rnd.uniform(-0.03, 0.04)
            pts.append((64 + dx * k, 46 + dy * k))
        else:
            pts.append((x, y))
    body = catmull(pts, closed=True)
    P(g, body, "friedc", bbox=(28, 8, 100, 88), gloss=False, crown=0.7)
    cr = Shape()
    for _ in range(22):
        x, y = rnd.uniform(36, 94), rnd.uniform(16, 78)
        cr = cr + Shape().fill(ell(x, y, rnd.uniform(1.6, 3.4), rnd.uniform(1.2, 2.4))).tf(R(rnd.uniform(0, 180), x, y))
    I(g, cr, "#FFD98A", op=0.55, clip=body)
    cr2 = Shape()
    for _ in range(16):
        x, y = rnd.uniform(36, 94), rnd.uniform(20, 80)
        cr2.disc(x, y, rnd.uniform(1.0, 1.8))
    I(g, cr2, "#8A3A26", op=0.45, clip=body)
    I(g, "M 38 40 C 40 28 50 20 62 18", "#FFF0C8", w=4, op=0.6, clip=body)
    g.xf = None


@sym("1f969", "cut of meat: a raw pink-red steak with a rim of creamy white fat, white marbling streaks and a round pale bone on one side, seen at a slight tilt with a thick front edge")
def _(g):
    import random
    rnd = random.Random(969)
    # irregular ribeye at a slight tilt: thick front edge, top face; fat cap only along the upper-left rim
    pts = [(10, 58), (20, 38), (44, 30), (66, 34), (90, 26), (110, 36), (116, 58), (106, 80), (84, 90), (62, 98), (36, 96), (16, 82)]
    P(g, catmull([(x, y + 8) for x, y in pts], closed=True), "steakside", sh=True, bbox=(12, 34, 114, 104), crown=0.2, gloss=False)
    top = catmull(pts, closed=True)
    # the fat rim is the whole top face; the lean is the same outline shrunk toward the lower right, so the rim tapers
    # smoothly from a thick upper-left cap instead of ending in a cut edge
    P(g, top, "fat", bbox=(10, 26, 116, 98), gloss=False, crown=0.6)
    lean = catmull([(90 + (x - 90) * 0.86, 78 + (y - 78) * 0.84) for x, y in pts], closed=True)
    P(g, lean, "steak", sh=False, bbox=(20, 34, 112, 96), gloss=False, crown=0.6)
    # T-bone strip along the right edge (elongated, no inner dot)
    bone = "M 92 40 C 98 36 108 44 110 52 C 112 62 108 76 102 84 C 98 88 94 84 96 78 C 100 68 100 56 94 48 C 90 44 90 42 92 40 Z"
    P(g, bone, "bone2", sh=False, bbox=(90, 36, 112, 88), gloss=False, crown=0.6, clip=top)
    # marbling: a few long soft flowing streaks (blurred, low contrast) - never crisp scribbles
    mv = Shape()
    for d in ("M 28 62 C 40 56 52 60 64 54 C 72 50 80 52 88 48", "M 36 80 C 48 74 58 78 70 72", "M 58 88 C 66 84 76 84 86 76", "M 30 72 C 34 70 40 70 44 66"):
        mv = mv + Shape().stroke(d, 2.6)
    soft(g, mv, "#FFE0E0", 0.6, 1.0, clip=lean)
    spec(g, 40, 50, 6, 2.0, -25, 0.55)


@sym("1f953", "bacon: two crinkled strips of crispy bacon lying diagonally, red-brown meat bands alternating with creamy fat stripes and glossy highlights")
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
        I(g, catmull([(x - nx * 10, y - ny * 10) for (x, y), (nx, ny) in list(zip(cl, nr))[4:16]]), "#FFFFFF", w=2, op=0.5, clip=body)
