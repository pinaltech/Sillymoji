"""Prepared meals, eggs, dishes and pantry (21)."""
from food.kit import *
from reg import sym
from food.bake import scatter, wave_ribbon

RAMPS["pepperoni"] = dict(highlight="#FF8A7A", core="#E03A3A", falloff="#B82238", deep="#7A1030", bounce="#FF6A80")
RAMPS["frank"] = dict(highlight="#F0A08A", core="#C8503E", falloff="#9A3030", deep="#5E1A26", bounce="#E8706E")
RAMPS["husk"] = dict(highlight="#FBEBC0", core="#E2C584", falloff="#C4A060", deep="#86602E", bounce="#E8B880")
RAMPS["masa"] = dict(highlight="#FFFDF0", core="#FBEFC8", falloff="#EED69A", deep="#C8A060", bounce="#FFD8A8")
RAMPS["falafel"] = dict(highlight="#E8A36E", core="#C0702E", falloff="#924A26", deep="#5E2A22", bounce="#D0705E")
RAMPS["falgreen"] = dict(highlight="#D8E8A0", core="#8CB45A", falloff="#5E8A3E", deep="#2F5A30", bounce="#A8D890")
RAMPS["bowlblue"] = dict(highlight="#E8F0FF", core="#9CB4F2", falloff="#6A84DA", deep="#3E52A8", bounce="#B8C8F5")
RAMPS["buttertop"] = dict(highlight="#FFFCD8", core="#FFF0A0", falloff="#FFE278", deep="#F0C850", bounce="#FFE0A0")
RAMPS["butterend"] = dict(highlight="#FFF4B0", core="#FFE070", falloff="#F8C840", deep="#D89A28", bounce="#FFC890")
RAMPS["egg"] = dict(highlight="#FFF8E8", core="#F7D9B4", falloff="#E8B088", deep="#B87A58", bounce="#F0907A")
RAMPS["yolk"] = dict(highlight="#FFF09A", core="#FFC21F", falloff="#FF8A1F", deep="#D4502A", bounce="#FF8A6A")
RAMPS["white"] = dict(highlight="#FFFFFF", core="#FFFDFE", falloff="#F1EDF8", deep="#CFC8E8", bounce="#E3DCF8")
RAMPS["pan"] = dict(highlight="#8A7CB0", core="#54447A", falloff="#352554", deep="#1E1129", bounce="#7A4E94")
RAMPS["redware"] = dict(highlight="#FFB8A0", core="#F0453F", falloff="#C21F45", deep="#7A1038", bounce="#FF7A9A")
RAMPS["tortilla"] = dict(highlight="#FFF1CC", core="#F5D294", falloff="#DDA966", deep="#A8683E", bounce="#F09A70")
RAMPS["shell"] = dict(highlight="#FFF08A", core="#FFD13A", falloff="#F2A02A", deep="#B8601E", bounce="#FF9E6B")
RAMPS["stew"] = dict(highlight="#F0A060", core="#C9602E", falloff="#98381F", deep="#5A1E26", bounce="#D86A58")
RAMPS["rice_y"] = dict(highlight="#FFF4A8", core="#FFD84A", falloff="#F0A82A", deep="#B8661E", bounce="#FF9E6B")


def lettuce_band(g, x0, x1, y, amp=5, n=7, ramp="leaf", w=9, sh=True):
    step = (x1 - x0) / n
    d = f"M {x0} {y}"
    for i in range(n):
        xa = x0 + i * step
        d += f" Q {f(xa + step / 2)} {f(y + amp * 2)} {f(xa + step)} {f(y)}"
    d += f" C {f(x1 + 3)} {f(y - 1)} {f(x1 + 3)} {f(y - w + 1)} {f(x1 - 2)} {f(y - w)} L {f(x0 + 2)} {f(y - w)} C {f(x0 - 3)} {f(y - w + 1)} {f(x0 - 3)} {f(y - 1)} {x0} {y} Z"
    P(g, d, ramp, sh=sh, bbox=(x0 - 3, y - w, x1 + 3, y + amp * 1.2), gloss=False, crown=0.5)


def sesame(g, pts):
    for i, (x, y) in enumerate(pts):
        I(g, Shape().fill(ell(x, y, 3.4, 1.8)).tf(R(-25 + i * 28, x, y)), "#FFF4CC", op=0.95)


@sym("1f354", "hamburger: a stacked hamburger with a domed sesame bun, a ruffled green lettuce frill, a drooping yellow cheese slice, a juicy brown patty, a red tomato slice and a bottom bun")
def _(g):
    # bottom bun
    P(g, "M 14 102 C 14 94 22 92 34 92 L 94 92 C 106 92 114 94 114 102 C 114 112 106 116 96 116 L 32 116 C 22 116 14 112 14 102 Z", "crust", bbox=(14, 92, 114, 116), gloss=False, crown=0.6)
    # coarse ground-meat patty
    pat = rr(12, 74, 104, 22, 11)
    P(g, pat, "roast", bbox=(12, 74, 116, 96), gloss=False, crown=0.6)
    for x, y, rx_, a in ((20, 88, 2.4, -20), (37, 90, 3.0, 12), (43, 82, 2.6, -15), (52, 88, 3.4, 8), (60, 81, 2.8, 14), (68, 90, 2.6, -12),
                         (75, 83, 3.4, -8), (84, 89, 3.0, 16), (90, 83, 2.2, -10), (110, 87, 2.6, 24)):
        I(g, Shape().fill(ell(x, y, rx_, rx_ * 0.6)).tf(R(a, x, y)), "#5E1F22", op=0.5)
    # cheese slice with soft corners drooping over the patty
    P(g, "M 16 69 L 112 69 C 120 69 120 76 112 76 L 109 77 C 107 84 106 90 101.5 90 C 97 90 95 82 90 76 L 38 76 C 34 81 31 88 27 88 "
         "C 23 88 22 81 19 77 L 16 76 C 8 76 8 69 16 69 Z", "cheese", sh=True, bbox=(10, 68, 118, 90), gloss=False, crown=0.6)
    # tomato slice peeking, then a ruffled lettuce frill wider than the bun
    P(g, rr(16, 64, 96, 9, 4.5), "tomato", sh=False, bbox=(16, 64, 112, 73), gloss=False, crown=0.6)
    lettuce_band(g, 8, 120, 63, 4, 11, w=6)
    # domed top bun
    P(g, "M 12 58 C 12 30 34 14 64 14 C 94 14 116 30 116 58 C 116 64 112 64 106 64 L 22 64 C 16 64 12 64 12 58 Z", "crust", bbox=(12, 14, 116, 64), gloss=True, crown=0.8)
    sesame(g, [(40, 34), (58, 26), (76, 32), (92, 42), (48, 48), (68, 44), (30, 50), (84, 54)])


@sym("1f35f", "french fries: a red cardboard carton at a tilt packed with two rows of golden crispy french fries of different lengths and angles with a golden curved stripe on the carton")
def _(g):
    fries_r = dict(highlight="#FFF08A", core="#FFD038", falloff="#F09E20", deep="#C46A18", bounce="#FF9E6B")
    back = [(24, 28, -13), (34, 15, -8), (45, 8, -3), (56, 13, 3), (67, 5, -2), (78, 11, 4), (89, 7, 7), (99, 17, 10), (107, 30, 14)]
    front = [(29, 38, -7), (40, 30, 4), (50, 24, -5), (61, 29, 2), (72, 22, -4), (83, 28, 6), (93, 25, -3), (102, 39, 8)]
    for i, (x, top, a) in enumerate(back + front):
        x, ln = 64 + (x - 64) * 0.82, 96 - top   # the fan closes toward the base and every fry ends inside the carton
        g.xf = R(a, x, 80)
        fry = rr(x - 6.5, top, 13, ln, 2.2)
        P(g, fry, fries_r, bbox=(x - 6.5, top, x + 6.5, top + ln), gloss=False, crown=0.7)
        # square-section fry: darker right side face, toasted cut tip
        I(g, rr(x + 2.2, top, 4.3, ln, 1.6), "#E08A1E", op=0.45, clip=fry)
        I(g, rr(x - 6.5, top, 13, 4, 2), "#D88A2A", op=0.55 if i % 2 else 0.35, clip=fry)
        g.xf = None
    P(g, "M 20 60 L 108 60 C 110 60 112 62 111 65 L 100 114 C 99 117 97 118 94 118 L 34 118 C 31 118 29 117 28 114 L 17 65 C 16 62 18 60 20 60 Z", "redware", bbox=(16, 60, 112, 118), gloss=True, crown=0.7)
    P(g, "M 22 76 Q 64 92 106 76 L 102 96 Q 64 112 26 96 Z", fries_r, sh=False, flat=True, bbox=(22, 76, 106, 108))


@sym("1f355", "pizza: a triangular pizza slice with a thick golden crust with toasted spots on top, a line of red sauce, melted yellow cheese, three red pepperoni discs, green pepper bits and a basil leaf")
def _(g):
    # slice: wedge with a slightly arched back edge
    slice_ = "M 12 40 Q 64 30 116 40 L 70 116 C 67 121 61 121 58 116 Z"
    P(g, slice_, "cheese", bbox=(12, 32, 116, 120), gloss=False, crown=0.7)
    # sauce peeking along the crust edge, then the crust as a puffy arched band hugging the slice
    I(g, "M 10 44.5 C 28 43 44 40.5 64 40.5 C 84 40.5 100 43 118 44.5", "#E8402E", w=4, op=0.7, clip="M 12.8 40 Q 64 30 115.2 40 L 69 116 L 59 116 Z")
    crust = "M 8 38 C 6 28 26 20 64 20 C 102 20 122 28 120 38 C 120 40.8 118.77 42.37 115.2 43.05 C 106 44.8 86 40.5 64 40.5 C 42 40.5 22 44.8 12.8 43.05 C 9.23 42.37 8 40.8 8 38 Z"
    P(g, crust, "crust", bbox=(6, 20, 122, 46), gloss=False, crown=0.7)
    for x, y, rx_, a in ((23, 32, 4.0, -18), (41, 27, 3.0, -8), (56, 33, 4.4, 4), (76, 27, 3.6, 6), (91, 34, 3.0, 8), (106, 32, 3.8, 20)):
        soft(g, Shape().fill(ell(x, y, rx_, rx_ * 0.55)).tf(R(a, x, y)), "#854434", 0.5, 0.7, clip=crust)
    # flat pepperoni discs (slight tilt) with a darker cupped rim
    for x, y, r in ((42, 54, 10), (78, 54, 10), (60, 80, 9)):
        P(g, ell(x, y, r, r * 0.86), "pepperoni", sh=True, bbox=(x - r, y - r, x + r, y + r), gloss=False, crown=0.5)
        I(g, Shape().stroke(ell(x, y, r * 0.8, r * 0.68), 1.4), "#8F1245", op=0.45)
        dots(g, [(x - 3, y - 1), (x + 3, y + 2), (x + 1, y - 4)], 1.2, "#8F1245", 0.5)
    for x, y in ((58, 50), (95, 51), (48, 70), (66, 96)):
        I(g, Shape().fill(rr(x - 3.4, y - 2.0, 6.8, 4.0, 2)).tf(R(x * 3, x, y)), "#2EB85A")
    P(g, leaf_d(75, 82, 91, 69, 6), "leaf", sh=False, flat=True)


@sym("1f32d", "hot dog: a brown sausage sticking out of both ends of a golden soft bun split to show its pale crumb, topped with a wavy line of yellow mustard, tilted diagonally")
def _(g):
    g.xf = R(-26, 64, 64)
    # split bun: one long rounded roll, the back half rising behind the sausage and the front half cradling it
    P(g, rr(12, 38, 104, 44, 22), "crust", bbox=(12, 38, 116, 82), gloss=False, crown=0.6)
    # sausage: longer than the bun, reddish, rounded ends
    P(g, rr(3, 50, 122, 24, 12), "frank", bbox=(3, 50, 125, 74), gloss=False, crown=0.8)
    # smooth wavy mustard line (no zigzag), sitting on the sausage
    wv = "M 18 62 " + " ".join(f"Q {f(24 + i * 12)} {56 if i % 2 == 0 else 68} {f(30 + i * 12)} 62" for i in range(8))
    I(g, wv, "#8A3A00", w=5.6, op=0.35)
    I(g, wv, "#FFD21F", w=4.4)
    front = "M 11 70 C 36 77 92 77 117 70 C 121 88 110 100 94 100 L 34 100 C 18 100 7 88 11 70 Z"
    P(g, front, "crust", bbox=(9, 66, 119, 100), gloss=False, crown=0.6)
    I(g, "M 11 70 C 36 77 92 77 117 70 C 92 81.5 36 81.5 11 70 Z", "#FFE3A8", op=0.8, clip=front)
    g.xf = None


@sym("1f96a", "sandwich: a thick square sandwich in three-quarter view, two slices of toasted bread with a ruffled lettuce leaf, red tomato, yellow cheese with a drooping corner and pink ham stacked between them")
def _(g):
    A, B, C, D = (9, 40), (80, 58), (119, 30), (50, 14)     # corners of the top slice: left, near, right, far

    def band(y0, y1, out=0.0):
        """One layer seen along the two near sides of the square, y0..y1 below the top face."""
        a, b, c = (A[0] - out, A[1]), (B[0], B[1] + out * 0.7), (C[0] + out, C[1])
        return [(a[0], a[1] + y0), (b[0], b[1] + y0), (c[0], c[1] + y0), (c[0], c[1] + y1), (b[0], b[1] + y1), (a[0], a[1] + y1)]
    bb = lambda y0, y1: (A[0], C[1] + y0, C[0], B[1] + y1)

    def lettuce(y0, y1):
        a, _, _, c, b, a1 = band(y0, y1, 1.5)
        top = band(y0, y1, -0.5)[:3]
        pts = []
        for (p, q), n in (((c, b), 4), ((b, a1), 7)):
            for k in range(n):
                for t, dy in ((k / n, -2.5), ((k + 0.5) / n, 3.5)):
                    pts.append((p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * t + dy))
        P(g, "M " + " L ".join(f"{f(x)} {f(y)}" for x, y in top) + " " + catmull(pts + [a1]).replace("M", "L", 1) + " Z", "leaf", r=3, bbox=bb(y0, y1), gloss=False, crown=0.5)

    def bread(y0, y1, top=False):
        # the top slice is outlined together with its face, so both share the left and right corners
        d = rpoly([A, D, C, (C[0], C[1] + y1), (B[0], B[1] + y1), (A[0], A[1] + y1)], [3, 8, 3, 4, 4, 4]) if top else rpoly(band(y0, y1), 4)
        P(g, d, "crust", bbox=bb(y0, y1), gloss=False, crown=0.4)
        P(g, rpoly([(B[0], B[1] + y0), (C[0], C[1] + y0), (C[0], C[1] + y1), (B[0], B[1] + y1)], 2), "toast", sh=False, bbox=bb(y0 - 20, y1 + 20), clip=d, op=0.45)
    P(g, rpoly(band(10, 50), 3), "leafd", sh=False, flat=True)   # behind the layers, so no gap shows between them
    bread(46, 62)
    lettuce(38, 47)
    P(g, rpoly(band(31, 40, 1.5), 3.5), "meat", bbox=bb(31, 40), gloss=False, crown=0.5)
    P(g, rpoly(band(26, 32, 2), 1.5), "cheese", bbox=bb(26, 32), gloss=False, crown=0.5)
    P(g, rpoly([(68, 82), (B[0], 86), (92, 78), (B[0] - 1, 104)], [1, 1, 1, 3]), "cheese", sh=True, bbox=(60, 74, 100, 104), gloss=False, crown=0.4)
    P(g, rpoly(band(19, 27, 1), 3), "tomato", bbox=bb(19, 27), gloss=False, crown=0.6)
    lettuce(12, 20)
    bread(0, 14, top=True)
    P(g, rpoly([A, B, C, D], [3, 4, 3, 8]), "crust", bbox=(9, 14, 119, 58), gloss=False, crown=0.6)
    P(g, rpoly([(19, 39), (79, 53.5), (109, 31), (51, 18.5)], 6), "crumb", sh=False, bbox=(19, 18, 109, 54), gloss=False)
    dots(g, [(40, 34), (54, 27), (62, 40), (76, 32), (84, 43), (90, 31), (68, 24)], 1.5, "#E2B06A", 0.65)


@sym("1f32e", "taco: a golden folded corn taco shell with a curved crescent opening wrapping ruffled green lettuce, seasoned brown meat, diced red tomato and shredded yellow cheese inside the shell")
def _(g):
    shell_back = dict(highlight="#FFE38A", core="#F2B438", falloff="#D47E26", deep="#96481E", bounce="#E8845A")
    shell_front = dict(highlight="#FFF4A3", core="#FFD23F", falloff="#F29E26", deep="#B85E1E", bounce="#FF9A68")
    beef = dict(highlight="#D67C46", core="#A64A26", falloff="#7A2E1E", deep="#4D1920", bounce="#B85648")
    cheddar = dict(highlight="#FFF8B8", core="#FFE14A", falloff="#F2AE24", deep="#BF6D1A", bounce="#FFA86B")

    # Back tortilla wall curving continuously into the folded lower corners
    back_d = "M 10 96 C 10 42 34 22 64 22 C 94 22 118 42 118 96 C 118 107 108 112 96 112 L 32 112 C 20 112 10 107 10 96 Z"
    P(g, back_d, shell_back, sh=False, bbox=(10, 22, 118, 112), gloss=False, crown=0.32)

    # Recessed toasted interior pocket shadow inside the back wall
    I(g, "M 14 94 C 15 48 37 29 64 29 C 91 29 113 48 114 94 Z", "#8C3E1C", op=0.26)

    def arc_pt(deg, rx, ry):
        a = math.radians(deg)
        return 64 + rx * math.cos(a), 96 - ry * math.sin(a)

    # Outer ruffled lettuce crescent tucked cleanly inside the back tortilla rim
    lett_back = Shape()
    for deg, r in (
        (165, 6.2), (153, 7.6), (139, 8.8), (124, 9.6), (108, 10.2),
        (90, 10.4), (72, 10.2), (56, 9.6), (41, 8.8), (27, 7.6), (15, 6.2),
    ):
        x, y = arc_pt(deg, 44.0, 60.5)
        lett_back.disc(x, y, r)
    P(g, lett_back, "leafd", sh=True, bbox=(14, 24, 114, 94), gloss=False, crown=0.4)

    # Brighter inner lettuce ruffles wrapping along the curve
    lett_mid = Shape()
    for deg, r in (
        (161, 5.4), (147, 7.0), (132, 8.0), (116, 8.8), (99, 9.2),
        (81, 9.2), (64, 8.8), (48, 8.0), (33, 7.0), (19, 5.4),
    ):
        x, y = arc_pt(deg, 42.5, 56.0)
        lett_mid.disc(x, y, r)
    P(g, lett_mid, "leaf", sh=True, bbox=(16, 30, 112, 94), gloss=False, crown=0.58)

    # Seasoned taco beef mound wrapping inside the shell behind the front lip
    meat = Shape()
    for deg, rx_, ry_, r in (
        (163, 41.5, 48.5, 6.4), (150, 41.5, 49.5, 7.8), (135, 41.5, 51.0, 8.6), (120, 41.5, 51.5, 9.0),
        (104, 41.5, 52.0, 9.2), (88, 41.5, 52.0, 9.4), (72, 41.5, 51.5, 9.0), (56, 41.5, 51.0, 8.6),
        (41, 41.5, 49.5, 7.8), (28, 41.5, 48.5, 7.0), (17, 41.5, 47.5, 6.0),
    ):
        x, y = arc_pt(deg, rx_, ry_)
        meat.disc(x, y, r)
    P(g, meat, beef, sh=True, bbox=(16, 34, 112, 94), gloss=False, crown=0.3)

    # Chunky caramelized beef crumb accents following the curve
    for deg, rx_, ry_, rad in (
        (146, 40.5, 48.5, 3.0), (127, 40.5, 49.5, 3.5), (109, 40.0, 49.5, 3.3), (91, 40.0, 50.0, 3.6),
        (73, 40.5, 49.5, 3.4), (54, 40.5, 48.5, 3.3), (34, 40.5, 47.5, 2.8),
    ):
        x, y = arc_pt(deg, rx_, ry_)
        I(g, Shape().fill(ell(x, y, rad, rad * 0.78)), "#5A1B1A", op=0.48)

    # Diced red tomato cubes nestled along the curved opening
    tomato_specs = (
        (152, 42.5, 55.5, 9.2, 7.4),
        (129, 42.5, 57.0, 10.6, 8.4),
        (104, 42.0, 57.0, 11.0, 8.6),
        (76, 42.5, 57.5, 10.8, 8.4),
        (50, 42.5, 56.5, 10.2, 8.0),
        (28, 42.5, 55.0, 9.0, 7.2),
    )
    tomatoes = Shape()
    for deg, rx_, ry_, w_, h_ in tomato_specs:
        x, y = arc_pt(deg, rx_, ry_)
        rot = 90 - deg
        tomatoes = tomatoes + Shape().fill(rr(x - w_ / 2, y - h_ / 2, w_, h_, 2.2)).tf(R(rot, x, y))
    P(g, tomatoes, "tomato", sh=True, bbox=(16, 32, 112, 86), gloss=False, crown=0.18)

    # Shredded cheddar cheese ribbons curving along the arch tangent
    cheese_shreds = Shape()
    for deg, rx_, ry_, length, tilt in (
        (158, 41.5, 51.0, 10.0, -8),
        (141, 42.0, 54.5, 12.0, 8),
        (117, 42.0, 55.5, 13.0, -10),
        (91, 42.0, 56.0, 13.4, 7),
        (63, 42.0, 55.5, 12.4, -9),
        (38, 42.0, 53.5, 11.5, 10),
        (22, 41.5, 50.0, 9.8, -6),
        (103, 40.5, 49.0, 11.2, 14),
        (60, 40.5, 49.0, 10.8, -14),
    ):
        x, y = arc_pt(deg, rx_, ry_)
        rot = (90 - deg) + tilt
        cheese_shreds = cheese_shreds + Shape().fill(rr(x - length / 2, y - 2.0, length, 4.0, 2.0)).tf(R(rot, x, y))
    P(g, cheese_shreds, cheddar, sh=True, bbox=(18, 34, 110, 86), gloss=False, crown=0.22)

    # Soft caramel cavity crease behind the front tortilla edge for pocket depth
    I(g, "M 13 94 C 15 63 36 51 64 51 C 92 51 113 63 115 94", "#7A2E1E", w=4.4, op=0.32)

    # Front folded corn tortilla shell wrapping cleanly over the fillings
    front_d = "M 10 96 C 12 64 34 52 64 52 C 94 52 116 64 118 96 C 118 107 108 112 96 112 L 32 112 C 20 112 10 107 10 96 Z"
    P(g, front_d, shell_front, sh=False, bbox=(10, 52, 118, 112), gloss=False, crown=0.52)


    # Organic toasted corn-tortilla blister speckles (caramel only, no cool gray)
    for x, y, rx_, ry_, a, op_ in (
        (26, 86, 3.4, 2.0, -22, 0.36),
        (36, 75, 2.0, 1.5, 14, 0.32),
        (48, 88, 3.8, 2.2, -10, 0.34),
        (61, 72, 2.6, 1.7, 8, 0.30),
        (76, 84, 3.5, 2.1, 18, 0.36),
        (93, 76, 2.3, 1.6, -16, 0.32),
        (100, 92, 3.2, 1.9, -12, 0.35),
        (35, 100, 2.8, 1.7, 10, 0.34),
        (64, 99, 2.4, 1.5, -6, 0.30),
        (84, 101, 3.2, 1.9, 12, 0.34),
    ):
        I(g, Shape().fill(ell(x, y, rx_, ry_)).tf(R(a, x, y)), "#B85E1E", op=op_)


@sym("1f32f", "burrito: a plump flour tortilla wrap with toasted spots and an overlapping flap, leaning to the right, its lower half in crumpled silver foil with a torn edge, and lettuce, tomato, beans, rice and seasoned beef heaped out of the open top")
def _(g):
    g.xf = R(30, 64, 64)
    P(g, ell(64, 34, 28, 12), "tortilla", bbox=(36, 22, 92, 46), gloss=False, crown=0.5)
    I(g, ell(64, 34, 24, 8.6), "#8A4A2A", op=0.6)
    # the filling heaps over the rim: a flat cut face with a ring of bits reads as sushi
    greens = catmull([(40, 37), (37, 28), (42, 22), (47, 23), (49, 14), (57, 14), (62, 8), (69, 12), (76, 10), (80, 18), (87, 20), (88, 28), (91, 35), (64, 46)], closed=True)
    P(g, greens, "leaf", bbox=(37, 8, 91, 46), gloss=False, crown=0.5)
    for x, y, r in ((50, 33, 8.6), (64, 28, 9.4), (78, 32, 8.6)):
        ball(g, x, y, r, "roast", gloss=False)
    for x, y, w, a in ((55.5, 22, 11, -18), (75.5, 21.5, 11.5, 14), (65, 37, 11, 6)):
        P(g, Shape().fill(rr(x - w / 2, y - w / 2, w, w, 2.8)).tf(R(a, x, y)), "tomato", bbox=(x - w, y - w, x + w, y + w), gloss=False, crown=0.4, shadow=RAMPS["roast"]["deep"])
    for x, y, a in ((46, 27, 60), (67, 19, -10), (86, 30, 70), (57, 34, 20), (74, 34, -30)):
        I(g, Shape().fill(ell(x, y, 4.2, 2.9)).tf(R(a, x, y)), "#4A2338")
    for x, y, a in ((61, 26.5, 35), (71, 27.5, -40), (50, 34, -20), (81, 27, 20), (52, 29, 80)):
        I(g, Shape().fill(ell(x, y, 3.4, 1.7)).tf(R(a, x, y)), "#FFF4CC")
    body = "M 36 34 C 40 46 88 46 92 34 C 93 58 91 84 88 106 C 86 117 79 121 64 121 C 49 121 42 117 40 106 C 37 84 35 58 36 34 Z"
    P(g, body, "tortilla", bbox=(36, 34, 92, 121), gloss=False, crown=0.7)
    for x, y, rx, a in ((49, 55, 5, 15), (58, 68, 3.4, -10), (83, 52, 3.8, -20), (43, 67, 2.8, 10), (70, 52, 2.6, 0)):
        soft(g, Shape().fill(ell(x, y, rx, rx * 0.66)).tf(R(a, x, y)), "#A8683E", 0.55, 0.8, clip=body)
    # the flap laps the front and runs down into the foil
    soft(g, Shape().stroke("M 69 43 C 71 54 67 70 55 84", 3.4), "#8A4A2A", 0.42, 1.2, clip=body)
    I(g, "M 71.2 43 C 73 55 69 71 57 85", "#FFE9BE", w=1.8, op=0.8, clip=body)
    edge = "L 45 71 L 52 79 L 60 72 L 68 80 L 76 71 L 83 78 L 91.5 69"
    foil = f"M 36.5 77 {edge} C 91 82 90 95 88.4 106 C 86.4 117.4 79 121.6 64 121.6 C 49 121.6 41.6 117.4 39.6 106 C 38 95 37 86 36.5 77 Z"
    P(g, foil, "silver", bbox=(36, 69, 92, 122), gloss=False, crown=0.7, shadow="#8A4A2A")
    # each crease starts at a notch or point of the torn edge
    for d, c in (("M 52 79 L 57 96 L 49 121 L 40 112 L 39 84 L 45 71 Z", "#FFFFFF"), ("M 68 80 L 62 98 L 72 122 L 82 118 L 78 95 L 83 78 L 76 71 Z", "#FFFFFF"),
                 ("M 60 72 L 57 96 L 49 121 L 72 122 L 62 98 L 68 80 Z", "#7E8CB8"), ("M 83 78 L 78 95 L 82 118 L 96 108 L 92 69 Z", "#6E7CAB")):
        I(g, d, c, op=0.26 if c == "#FFFFFF" else 0.3, clip=foil)
    # the lit side would fade into a white page
    soft(g, Shape().stroke("M 36 74 C 37 88 38 96 39.6 106 C 42 118 50 122 64 122", 5), "#8E9CCB", 0.85, 1.1, clip=foil)
    g.xf = None


@sym("1fad4", "tamale: a plump cream-yellow masa tamale log lying diagonally on an opened straw-coloured corn husk with lengthwise ribs, striped with red sauce, the husk tied with string at one end and fanning out beyond it")
def _(g):
    g.xf = R(-28, 64, 66)
    # straw corn husk boat: blunt folded end at the left, pinched by the string and fanned out again at the right
    husk = ("M 10 50 C 10 44 16 40 24 40 L 76 40 C 90 42 97 54 103 59 C 109 54 115 49 122 48 C 126 48 125 52 123 56 C 120 63 120 69 123 76 "
            "C 125 80 126 84 122 84 C 115 83 109 78 103 73 C 97 78 90 90 76 92 L 24 92 C 16 92 10 88 10 82 Z")
    P(g, husk, "husk", bbox=(10, 40, 126, 92), gloss=False, crown=0.6)
    rib = Shape()
    for dy in (-20, -12, -4, 4, 12, 20):
        rib = rib + Shape().stroke(f"M 12 {66 + dy} C 50 {66 + dy * 1.05} 88 {66 + dy * 0.9} 103 {f(66 + dy * 0.2)} L 124 {f(66 + dy * 0.7)}", 1.4)
    I(g, rib, "#A8803E", op=0.55, clip=husk)
    # matte masa log nestled in the opened husk
    masa = rr(22, 50, 64, 32, 14)
    P(g, masa, "masa", sh=True, bbox=(22, 50, 86, 82), gloss=False, crown=0.6)
    I(g, "M 29 69 Q 38 62 48 67 Q 58 72 67 66 Q 73 62 79 64", "#D8402E", w=3.6, op=0.85, clip=masa)
    # husk edge folding over the masa's near side
    fold = "M 10 82 C 30 78 66 78 91 81 C 87 88 82 91 76 92 L 24 92 C 16 92 10 88 10 82 Z"
    P(g, fold, "husk", sh=True, bbox=(10, 80, 100, 92), gloss=False, crown=0.4)
    I(g, "M 9 85.5 C 32 82.5 64 82.5 90 84.5 M 12 89 C 34 87 62 87 86 88.5", "#A8803E", w=1.4, op=0.55, clip=fold)
    # tie at the gathered end
    L(g, "M 103 58 C 105 63 105 69 103 74", 4.2, "roast", sh=False, flat=True)
    g.xf = None


@sym("1f959", "stuffed flatbread: a tilted half-moon pita pocket with a pale cut edge and toasted spots, filled with ruffled lettuce, two falafel and two red tomato slices that stick out of the opening")
def _(g):
    g.xf = R(-16, 64, 64)
    P(g, "M 12 57 C 14 44 36 40 64 40 C 92 40 114 44 116 57 C 100 74 28 74 12 57 Z", "tortilla", bbox=(12, 40, 116, 110))
    I(g, "M 18 56 C 24 47 40 45 64 45 C 88 45 104 47 110 56 C 98 70 30 70 18 56 Z", "#8A4A2A", op=0.55)
    leafy = catmull([(14, 58), (11, 47), (17, 38), (27, 38), (31, 27), (42, 28), (49, 18), (59, 24), (68, 16), (77, 24), (88, 19), (94, 29), (105, 30), (108, 41), (117, 46), (114, 58), (64, 72)], closed=True)
    P(g, leafy, "leaf", bbox=(12, 16, 116, 68))
    for x, y in ((33, 50), (97, 50)):
        P(g, circ(x, y, 14), "tomato", bbox=(x - 14, y - 14, x + 14, y + 14), shadow=RAMPS["leaf"]["deep"])
        I(g, Shape().ring(x, y, 9.2, 1.8), "#FFC9B0", op=0.75)
    for x, y, r in ((53, 46, 14), (78, 45, 14.5)):
        ball(g, x, y, r, "roast", gloss=False)
        dots(g, [(x + r * dx, y + r * dy) for dx, dy in ((-0.4, -0.3), (0.35, -0.45), (0.05, -0.05), (0.5, 0.05), (-0.1, -0.7))], 1.4, "#F0B060", 0.7)
    front = "M 11 56 C 28 63 46 65 64 65 C 82 65 100 63 117 56 C 122 58 122 64 121 68 C 116 96 93 115 64 115 C 35 115 12 96 7 68 C 6 64 6 58 11 56 Z"
    P(g, front, "tortilla", bbox=(6, 56, 122, 115))
    I(g, "M 0 56 C 20 66 46 68.5 64 68.5 C 82 68.5 108 66 128 56", "#FFF4CC", w=4, op=0.9, clip=front)
    for x, y, rx, a in ((30, 82, 7, 25), (52, 97, 6, -8), (78, 86, 8.5, -12), (101, 80, 5.5, -30), (55, 78, 4, 6), (82, 104, 4.5, -14)):
        soft(g, Shape().fill(ell(x, y, rx, rx * 0.62)).tf(R(a, x, y)), "#A8683E", 0.6, 0.9, clip=front)
    g.xf = None


@sym("1f9c6", "falafel: three golden-brown fried falafel balls with crackly dark flecks and sesame seeds, one broken open to show a green herb-speckled inside")
def _(g):
    import random
    rnd, fr = random.Random(96), random.Random(49)

    def lumpy(cx, cy, r, n=14):
        return catmull([(cx + r * (1 + rnd.uniform(-0.05, 0.05)) * math.cos(math.radians(i * 360 / n)),
                         cy + r * (1 + rnd.uniform(-0.05, 0.05)) * math.sin(math.radians(i * 360 / n))) for i in range(n)], closed=True)

    seeds = [(26, 72), (86, 76), (98, 94), (44, 98), (70, 62)]

    def flecks(n, nl, cx, cy, r, light, dark, inside, sizes):
        pts = scatter(fr, n, (cx - r, cy - r, cx + r, cy + r), inside, 80)
        # the first points are already evenly spread, so splitting by order keeps both tints even
        for part, (color, op) in ((pts[:nl], light), (pts[nl:], dark)):
            s = Shape()
            for x, y in part:
                s.disc(x, y, fr.uniform(*sizes))
            I(g, s, color, op=op)

    # crust flecks keep clear of the outline, the sesame seeds and the `bare` ellipse (cx, cy, rx, ry)
    def crumb(n, cx, cy, r, bare):
        bx, by, rx, ry = bare
        flecks(n, n // 2, cx, cy, r, ("#F0B060", 0.55), ("#5E2A22", 0.45),
               lambda x, y: math.hypot(x - cx, y - cy) < r * 0.95 - 2.6 and ((x - bx) / rx) ** 2 + ((y - by) / ry) ** 2 > 1
               and all(math.hypot(x - u, y - v) > 5.4 for u, v in seeds), (0.9, 1.7))
    for cx, cy, r in ((36, 84, 25), (92, 86, 23)):
        P(g, lumpy(cx, cy, r), "falafel", bbox=(cx - r, cy - r, cx + r, cy + r), gloss=False, crown=0.6)
        crumb(int(r * 1.4), cx, cy, r, (64, 46, 30, 30))
        for _ in range(4 * int(r * 1.6)):   # the outlines depend on this position in the random stream
            rnd.random()
    # broken-open falafel: lower shell + tilted herb-green cut face
    cx, cy, r = 64, 46, 26
    shell = lumpy(cx, cy, r)
    P(g, shell, "falafel", bbox=(cx - r, cy - r, cx + r, cy + r), gloss=False, crown=0.5)
    # the strip behind the hollow stays bare: it only has room for a row of flecks
    crumb(13, cx, cy, r, (cx, cy - 16, 40, 29))
    face = ell(cx, cy - 4, r - 3, 13)
    P(g, face, "falgreen", sh=False, bbox=(cx - r, cy - 17, cx + r, cy + 9), gloss=False, crown=0.6)
    flecks(24, 7, cx, cy - 4, r, ("#E8F0A0", 0.7), ("#2F6A3A", 0.7), lambda x, y: ((x - cx) / (r - 6)) ** 2 + ((y - cy + 4) / 10) ** 2 < 1, (0.8, 1.5))
    I(g, Shape().stroke(ell(cx, cy - 4, r - 3, 13), 2.2), "#B8602E", op=0.6)
    sesame(g, seeds)


@sym("1f95a", "egg: a single plump sunlit pale-cream chicken egg with a smooth oval shell, subtle warm speckles, a soft periwinkle hem")
def _(g):
    E = "M 64 10 C 90 10 106 50 106 77 C 106 104 89 118 64 118 C 39 118 22 104 22 77 C 22 50 38 10 64 10 Z"
    import random
    rnd = random.Random(95)
    P(g, E, "egg", hem=True, sh=True, bbox=(22, 10, 106, 118), gloss=False, crown=0.8)
    sp = Shape()
    for x, y in scatter(rnd, 22, (28, 16, 100, 112), lambda x, y: ((x - 64) / 35) ** 2 + ((y - 77) / (58 if y < 77 else 33)) ** 2 < 1):
        sp.disc(x, y, rnd.uniform(0.6, 1.2))
    I(g, sp, "#B87A58", op=0.4, clip=E)


@sym("1f373", "cooking: a round frying pan with a raised steel rim, a dark non-stick base and a long wooden handle running to the lower right, a fried egg with a wobbly white and a yolk lying well inside it")
def _(g):
    rot = R(38, 52, 56)
    g.xf = rot
    P(g, rr(90, 49, 18, 14, 4), "steel", bbox=(90, 49, 108, 63), gloss=False)
    P(g, rr(102, 47.5, 36, 17, 8), "wood", bbox=(102, 47, 138, 65), gloss=True, crown=0.7)
    I(g, Shape().disc(130.5, 56, 2.8), "#4A222E", op=0.85)
    g.xf = None
    # outside wall, rolled rim, inside wall, flat base: four rings that make the pan a vessel with a floor
    P(g, ell(52, 60, 47, 46), "pan", bbox=(5, 14, 99, 106), gloss=False, crown=0.2)
    P(g, ell(52, 56, 47, 45), "steel", bbox=(5, 11, 99, 101), gloss=False, crown=0.8, shadow=RAMPS["pan"]["deep"])
    P(g, ell(52, 56.5, 43.4, 41.4), "pan", sh=False, bbox=(9, 15, 96, 98), gloss=False, crown=0.2)
    P(g, ell(52, 60, 37, 35), "slate", sh=False, bbox=(15, 25, 89, 95), gloss=False, crown=0.7)
    I(g, "M 14.5 44 C 19 29 31 19.5 46 17.6", "#FFFFFF", w=2.6, op=0.5)
    wh = catmull([(27, 60), (30, 46), (42, 44), (51, 36), (64, 40), (75, 48), (74, 60), (79, 71), (68, 80), (55, 78), (44, 85), (32, 76)], closed=True)
    P(g, wh, "white", bbox=(27, 36, 79, 85), gloss=False, crown=0.8, shadow=RAMPS["slate"]["deep"])
    I(g, Shape().stroke(wh, 1.8), "#E0A050", op=0.75)
    ball(g, 53, 60, 13, "yolk", crown=0.7, shadow=PAPER_SHADE)


@sym("1f958", "shallow pan of food: a wide dark paella pan with a visible side wall, a bright steel rim and two red loop handles, full of yellow saffron rice topped with orange shrimp, green peas, red pepper strips, a dark mussel and a lemon wedge")
def _(g):
    import random
    rnd = random.Random(958)
    for sd in (-1, 1):
        x = lambda v: 64 + sd * v
        L(g, f"M {x(49)} 58 C {x(57)} 50 {x(64)} 56 {x(63)} 68 C {x(62)} 80 {x(54)} 84 {x(47)} 80", 6.5, "redware", sh=False, bbox=(0, 50, 128, 86))
    P(g, "M 10 64 C 10 92 24 110 44 112 L 84 112 C 104 110 118 92 118 64 Z", "pan", bbox=(10, 60, 118, 112), gloss=False, crown=0.3)
    I(g, "M 17 82 C 22 96 32 104 44 106", "#C9A8E8", w=3, op=0.55)
    P(g, ell(64, 65, 55, 33), "steel", bbox=(9, 32, 119, 98), gloss=False, crown=0.9, shadow=RAMPS["pan"]["deep"])
    P(g, ell(64, 65.6, 50.5, 29.4), "pan", sh=False, bbox=(13, 36, 115, 95), gloss=False, crown=0.2)
    lifted = lambda m: (*m[:5], m[5] - 3)
    g.xf = lifted(R(0))
    rice = ell(64, 70, 47, 28)
    P(g, rice, "rice_y", sh=False, bbox=(17, 42, 111, 98), gloss=False, crown=0.5)
    gr = Shape()
    shrimp = ((40, 60, 20), (76, 54, -20), (92, 78, 40), (54, 84, 0))
    pepper = ((60, 68, -30), (96, 62, 30), (36, 80, 15))
    peas = [(48, 52), (68, 78), (82, 66), (46, 70), (102, 72), (72, 90), (86, 50)]
    # grains lie between the toppings, so none shows as a sliver; each topping is a few discs (x, y, radius)
    at = lambda x, y, a, d: (x + d * math.cos(math.radians(a)), y + d * math.sin(math.radians(a)))
    tops = [(*at(x, y, a + t, 8), 3.3) for x, y, a in shrimp for t in range(200, 351, 25)]
    tops += [(*at(x, y, a, d), 2.6) for x, y, a in pepper for d in (-5.4, -1.8, 1.8, 5.4)]
    tops += [(*at(88, 88, -20, d), 4) for d in (-6, 0, 6)] + [(x, y, 2.3) for x, y in peas]
    tops += [(26, 67, 7), (32, 65, 8), (38, 62, 7)]
    clear = lambda x, y: ((x - 64) / 43.5) ** 2 + ((y - 70) / 24.5) ** 2 < 1 and all(math.hypot(x - u, y - v) > w + 2.3 for u, v, w in tops)
    for x, y in scatter(rnd, 36, (20, 45, 108, 95), clear, 60):
        gr = gr + Shape().fill(ell(x, y, 2.0, 1.1)).tf(R(rnd.uniform(0, 180), x, y))
    I(g, gr, "#FFF4B0", op=0.6, clip=rice)
    soft(g, Shape().stroke(ell(64, 71, 46, 27), 4), "#C8801E", 0.4, 2, clip=rice)
    # toppings: curled shrimp, pepper strips, peas, one open mussel, lemon wedge
    for x, y, a in shrimp:
        g.xf = lifted(R(a, x, y))
        P(g, Shape().stroke(arc(x, y, 8, 200, 350), 6.5), "salmon", sh=True, bbox=(x - 10, y - 10, x + 10, y + 6), gloss=False)
        for t in (232, 262, 292, 322):
            c_, s_ = math.cos(math.radians(t)), math.sin(math.radians(t))
            I(g, f"M {f(x + 4.9 * c_)} {f(y + 4.9 * s_)} L {f(x + 11.1 * c_)} {f(y + 11.1 * s_)}", "#A8283E", w=1.1, op=0.4)
        g.xf = lifted(R(0))
    for x, y, a in pepper:
        I(g, Shape().fill(rr(x - 8, y - 2.6, 16, 5.2, 2.6)).tf(R(a, x, y)), "#E8402E")
    dots(g, peas, 2.3, "#3BD466")
    mu = Shape().fill(ell(88, 88, 10, 4.6)).tf(R(-20, 88, 88))
    P(g, mu, "nori", sh=True, bbox=(78, 82, 98, 94), gloss=True)
    I(g, Shape().fill(ell(88, 87.5, 6.5, 2.4)).tf(R(-20, 88, 87.5)), "#FFB08A")
    # lemon wedge: peel below, pale pith, then the cut face with its segment walls
    g.xf = lifted(R(-24, 31, 62))
    P(g, "M 18 59 L 44 59 C 44 67 38 72 31 72 C 24 72 18 67 18 59 Z", "lemonpeel", sh=True, bbox=(18, 59, 44, 72), gloss=False)
    I(g, "M 19.5 59 L 42.5 59 C 42 65.5 37 69.5 31 69.5 C 25 69.5 20 65.5 19.5 59 Z", "#FFFFF0")
    I(g, "M 21.5 60 L 40.5 60 C 39.6 65 36 67.8 31 67.8 C 26 67.8 22.4 65 21.5 60 Z", "#FFE03D")
    I(g, "M 31 59 L 31 68.5 M 31 59 L 24.5 66.8 M 31 59 L 37.5 66.8", "#FFFFF0", w=1.1)
    g.xf = None


@sym("1f372", "pot of food: a terracotta-red stew pot with a grooved band and two side handles at a tilt, filled with a rich brown stew with orange carrot chunks, green peas and a potato, with steam rising")
def _(g):
    steam(g, 44, 30, 24, 3, 0)
    for sd in (-1, 1):
        L(g, f"M {64 + sd * 48} 66 C {64 + sd * 62} 62 {64 + sd * 62} 82 {64 + sd * 48} 80", 7, "tin", sh=True, flat=False)
    # straight-walled pot, gently tapering, flat base with rounded corners
    P(g, "M 16 60 L 112 60 L 108 104 C 107 112 100 116 92 116 L 36 116 C 28 116 21 112 20 104 Z", "terra", sh=True, bbox=(16, 60, 112, 116), gloss=False, crown=0.7)
    I(g, "M 14 80 C 34 94 94 94 114 80 M 14 85 C 34 99 94 99 114 85", "#6E2A33", w=1.6, op=0.28, clip="M 16 60 L 112 60 L 108 104 L 20 104 Z")
    # thick rim lip and the stew surface inside it
    P(g, ell(64, 60, 52, 15), "terra", sh=False, bbox=(12, 45, 116, 75), gloss=False, crown=0.9)
    P(g, ell(64, 60, 45, 11), "stew", sh=False, bbox=(19, 49, 109, 71), gloss=False, crown=0.7)
    I(g, Shape().stroke(ell(64, 61, 45, 11), 2), "#6E2A33", op=0.5)
    for x, y in ((38, 58), (70, 54), (92, 62)):
        P(g, rr(x - 7, y - 4, 14, 8, 3), "carrot", sh=True, bbox=(x - 7, y - 4, x + 7, y + 4), gloss=True)
    P(g, ell(56, 64, 9, 5), "spud", sh=True, flat=True, bbox=(47, 59, 65, 69))
    dots(g, [(48, 56), (82, 64), (28, 62), (98, 58), (62, 58)], 2.4, "#3BD466")


@sym("1fad5", "fondue: a red enamel fondue pot on a small flame burner, filled with melted golden cheese, with a long fork dipping a cube of bread coated in dripping cheese")
def _(g):
    # Steel burner stand base & legs raising the pot so the flame is clearly visible beneath
    L(g, "M 39 84 L 36 115 M 89 84 L 92 115", 5.2, "tin", sh=True, flat=False)
    P(g, rr(30, 113, 68, 7, 3.5), "tin", sh=True, bbox=(30, 113, 98, 120), gloss=True)
    P(g, rr(53, 108, 22, 7, 3), "tin", sh=False, bbox=(53, 108, 75, 115), gloss=False)
    glow(g, 64, 101, 16, "#FF832B", 0.45)
    P(g, "M 64 89 C 54 98 55 109 64 110 C 73 109 74 98 64 89 Z", "fire", sh=False, flat=True)
    I(g, "M 64 96 C 59 101 60 107 64 108 C 68 107 69 101 64 96 Z", "#FFFCE0")
    L(g, "M 12 60 L 28 64", 8, "wood", sh=True, flat=False)
    P(g, "M 24 48 L 104 48 C 104 82 90 92 64 92 C 38 92 24 82 24 48 Z", "redware", sh=True, bbox=(24, 48, 104, 92), gloss=True, crown=0.7)
    P(g, ell(64, 48, 40, 12), "redware", sh=False, bbox=(24, 36, 104, 60), gloss=False, crown=0.9)
    P(g, ell(64, 49, 35, 9), "cheese", sh=False, bbox=(29, 40, 99, 58), gloss=False)
    L(g, "M 110 8 L 83 34", 3.6, "tin", sh=True, flat=True)
    cube = rr(70, 18, 24, 22, 5)
    P(g, cube, "crust", sh=True, bbox=(70, 18, 94, 40), gloss=False, crown=0.8)
    P(g, rr(74, 21, 16, 9, 3), "crumb", sh=False, bbox=(74, 21, 90, 30), gloss=False)
    # cheese coats only the lower half of the cube, with two drips
    P(g, "M 69 31 C 75 29 89 29 95 31 L 95 36 C 95 40 92 41 90 41 C 89 46 87 48 86 44 L 85 41 L 78 41 C 77 50 74 50 74 45 C 72 41 69 40 69 36 Z", "cheese", sh=False, bbox=(69, 29, 95, 50), gloss=True, crown=0.8)


@sym("1f963", "bowl with spoon: a blue ceramic bowl of milk and golden honey cereal rings seen at a tilt, with a silver spoon dipping in among the rings")
def _(g):
    P(g, "M 12 54 L 116 54 C 116 96 96 116 64 116 C 32 116 12 96 12 54 Z", "bowlblue", sh=True, bbox=(12, 54, 116, 116), gloss=True, crown=0.7)
    P(g, ell(64, 54, 52, 15), "ceramic", sh=False, bbox=(12, 39, 116, 69), gloss=False, crown=0.9)
    P(g, ell(64, 56, 45, 11), "milk", sh=False, bbox=(19, 45, 109, 67), flat=True)
    for x, y in ((40, 56), (56, 52), (74, 55), (90, 56), (48, 62), (66, 62), (82, 62), (30, 58), (62, 56)):
        P(g, Shape().fill(ring_d(x, y, 7.4, 3, 5, 2), eo=True), "honey", sh=False, bbox=(x - 8, y - 5, x + 8, y + 5), gloss=False, crown=0.8)
    L(g, "M 98 20 L 81 54", 5, "cutlery", sh=True, flat=False)
    P(g, ell(78, 58, 9, 6), "cutlery", sh=True, bbox=(69, 52, 87, 64), gloss=True)


@sym("1f957", "green salad: a wooden bowl heaped with ruffled green lettuce leaves, red cherry tomatoes, a round cucumber slice, purple onion and an orange carrot curl")
def _(g):
    import random
    rnd = random.Random(957)
    # wooden salad bowl (holds on white), rim ellipse
    P(g, "M 12 66 L 116 66 C 116 100 96 116 64 116 C 32 116 12 100 12 66 Z", "wood", sh=True, bbox=(12, 66, 116, 116), gloss=False, crown=0.7)
    P(g, ell(64, 66, 52, 12), "wood", sh=False, bbox=(12, 54, 116, 78), gloss=False, crown=0.9)
    # turned groove and wood grain running round the bowl
    wall = "M 12 66 L 116 66 C 116 100 96 116 64 116 C 32 116 12 100 12 66 Z"
    I(g, "M 10 75 C 36 87 92 87 118 75", "#8A4E2C", w=2, op=0.45, clip=wall)
    I(g, "M 11 84 C 37 96 79 97 117 85 M 16 93 C 42 105 88 104 112 93", "#8A4E2C", w=1.3, op=0.25, clip=wall)
    # heaped ruffled lettuce: overlapping frilly mounds (back darker, front lighter)
    def frill(cx, cy, rx, ry, n=22, feet=(6, 6)):
        return catmull([(cx + (rx + (2.4 if i % 2 else -1.2)) * math.cos(math.radians(180 + i * 180 / (n - 1))),
                         cy + (ry + (2.4 if i % 2 else -1.2)) * math.sin(math.radians(180 + i * 180 / (n - 1)))) for i in range(n)] + [(cx + rx, cy + feet[1]), (cx - rx, cy + feet[0])], closed=True)
    for cx, cy, rx, ry, rp, feet in ((40, 64, 26, 24, "leafd2", (6, 6)), (88, 64, 26, 24, "leafd2", (6, 6)), (64, 60, 30, 30, "leafd", (6, 6)),
                                     (44, 70, 22, 14, "leaf", (1, 7)), (84, 70, 22, 14, "leaf", (7, 1))):
        P(g, frill(cx, cy, rx, ry, feet=feet), rp, sh=True, bbox=(cx - rx - 3, cy - ry - 3, cx + rx + 3, cy + 6), gloss=False, crown=0.6)
    # front lip of the bowl, so the leaves sit inside it
    P(g, "M 12 66 A 52 12 0 0 0 116 66 A 52 8 0 0 1 12 66 Z", "wood", sh=True, bbox=(12, 54, 116, 78), gloss=False, crown=0.9)
    # toppings, deliberately asymmetric (no face)
    ball(g, 32, 60, 11, "tomato", crown=0.6)
    ball(g, 80, 46, 9, "tomato", crown=0.6)
    cx, cy = 60, 50
    P(g, Shape().fill(ell(cx, cy, 13, 9)).tf(R(-20, cx, cy)), "cuke", sh=True, bbox=(cx - 13, cy - 13, cx + 13, cy + 13), gloss=False)
    I(g, Shape().fill(ell(cx, cy, 10, 6.6)).tf(R(-20, cx, cy)), "#E8FF9A")
    sd = Shape()
    for i in range(8):
        a_ = math.radians(i * 45)
        sd.disc(cx + 5 * math.cos(a_), cy + 3.2 * math.sin(a_), 0.9)
    I(g, sd.tf(R(-20, cx, cy)), "#9CC447", op=0.9)
    I(g, Shape().ring(98, 62, 6.5, 3.2), "#B060E0")
    P(g, Shape().stroke("M 52 67 C 56 59 66 63 62 71", 5), "carrot", sh=False, flat=True)


@sym("1f37f", "popcorn: a red and white striped cardboard popcorn bucket at a tilt overflowing with puffy cream popcorn kernels with golden butter-yellow cores")
def _(g):
    # a dome of kernels, back to front, with a solid heap behind it so no gap shows between them
    P(g, "M 14 68 C 12 44 34 18 64 14 C 94 18 116 44 114 68 Z", "cheese", sh=False, bbox=(14, 14, 114, 68), flat=True)
    pcs = [(64, 15), (49, 19), (80, 20), (36, 28), (94, 29), (64, 30), (51, 34), (78, 34), (26, 41), (103, 42), (39, 45), (90, 46), (64, 46),
           (20, 55), (109, 56), (52, 57), (77, 57), (33, 60), (96, 60), (64, 64), (25, 61), (104, 63), (45, 70), (84, 70)]
    import random
    rnd = random.Random(37)
    for i, (x, y) in enumerate(pcs):
        r = 12 + (i % 3)
        lobes = Shape()
        for k in range(5):
            a_ = math.radians(k * 72 + rnd.uniform(-20, 20))
            lobes.disc(x + r * 0.42 * math.cos(a_), y + r * 0.42 * math.sin(a_), r * rnd.uniform(0.42, 0.58))
        P(g, lobes, "crumb", sh=True, bbox=(x - r, y - r, x + r, y + r), gloss=False, crown=0.8)
        bx, by = x + rnd.uniform(-4, 4), y + rnd.uniform(2, 6)
        soft(g, ell(bx, by, 5, 3.5), "#FFC838", 0.55, 1.6)
        I(g, Shape().fill(ell(x + rnd.uniform(-3, 3), y + rnd.uniform(-1, 4), 1.6, 1.0)), "#A8683E", op=0.6)
    stripe = {**RAMPS["redware"], "highlight": RAMPS["redware"]["core"]}   # flat accents start at the highlight, which washed the left stripe out
    bucket, rim, reds = "M 16 70 L 112 70 L 100 120 L 28 120 Z", rr(12, 66, 104, 11, 5), []
    # spec 12.10: the paper ends under the red stripe at each side
    P(g, "M 18 70 H 110 L 98 120 H 30 Z", "white", hem=True, sh=True, bbox=(16, 70, 112, 120), gloss=False, crown=0.5)
    cast(g, rim, PAPER_SHADE, bucket)
    for i in range(5):
        x0 = 16 + i * 19.2
        x1 = 28 + i * 14.4
        if i % 2 == 0:
            reds.append(f"M {f(x0)} 70 L {f(x0 + 19.2)} 70 L {f(x1 + 14.4)} 120 L {f(x1)} 120 Z")
            P(g, reds[-1], stripe, sh=False, bbox=(16, 70, 112, 120), flat=True)
    cast(g, rim, RAMPS["redware"]["deep"], " ".join(reds))
    P(g, rim, "redware", sh=True, bbox=(12, 66, 116, 77), gloss=True, shadow=None)


@sym("1f9c8", "butter: a solid block of golden butter on a pale dish, one thick pat sliced off and standing in front of it")
def _(g):
    plate(g, 64, 98, 59, 18)

    def block(x, y, w, dx, dy, h, onto=None):
        """Brick in three-quarter view: front face w wide and h high, depth (dx, -dy) to the upper right."""
        front = [(x, y), (x + w, y), (x + w, y + h), (x, y + h)]
        side = [(x + w, y), (x + w + dx, y - dy), (x + w + dx, y - dy + h), (x + w, y + h)]
        top = [(x, y), (x + dx, y - dy), (x + w + dx, y - dy), (x + w, y)]
        whole = [(x, y), (x + dx, y - dy), (x + w + dx, y - dy), (x + w + dx, y - dy + h), (x + w, y + h), (x, y + h)]
        body = rpoly(whole, 3.5)
        if onto:
            cast(g, body, RAMPS["butter"]["deep"], onto)
        P(g, body, "butterend", bbox=(x, y - dy, x + w + dx, y + h), gloss=False, flat=True, shadow=None if onto else PAPER_SHADE)
        P(g, poly_d(front), "butter", sh=False, bbox=(x, y, x + w, y + h), clip=body, crown=0.6)
        P(g, poly_d(side), "honey", sh=False, bbox=(x + w - 20, y - dy, x + w + dx + 20, y + h + 20), clip=body, op=0.55)
        P(g, poly_d(top), "buttertop", sh=False, flat=True, clip=body)
        return body
    cast(g, rpoly([(12, 74), (38, 61), (48, 61), (48, 93), (22, 106), (12, 106)], 3.5), PAPER_SHADE, ell(64, 98, 59, 18))
    big = block(34, 48, 56, 24, 16, 40)
    block(12, 74, 10, 26, 13, 32, onto=big)


@sym("1f9c2", "salt: a tall glass salt shaker with a steel-blue domed cap pierced by dark holes, two thirds full of white salt")
def _(g):
    body = "M 45 36 L 83 36 L 91 111 C 91.5 118 88 120 83 120 L 45 120 C 40 120 36.5 118 37 111 Z"
    P(g, body, "glassw", hem="#8FA6E8", bbox=(37, 36, 91, 120), op=0.8)
    P(g, "M 44.6 58 Q 64 52 83.4 58 L 87 111 C 87 115 85 116.5 82 116.5 L 46 116.5 C 43 116.5 41 115 41 111 Z",
      dict(highlight="#FFFFFF", core="#FFFFFF", falloff="#E4E9F8", deep="#9CA8D6", bounce="#D3DBF2"), sh=False, bbox=(41, 52, 87, 117))
    I(g, "M 45.4 58 Q 64 52 82.6 58", "#8C9BD0", w=2)
    dots(g, [(54, 71), (67, 67), (77, 79), (60, 85), (51, 98), (72, 95), (63, 108), (80, 107)], 1.7, "#A7B2DB", 0.95)
    I(g, body, "#6F86D6", w=2.8, op=0.75)
    I(g, "M 47.8 66 L 45.6 100", "#FFFFFF", w=3.4, op=0.9)
    cap = dict(highlight="#DCE4F8", core="#9AA8D2", falloff="#6272A6", deep="#3E4A7C", bounce="#8FA0D6", metal=True)
    P(g, "M 43 34 C 43 15 51 7 64 7 C 77 7 85 15 85 34 Z", cap, bbox=(43, 7, 85, 34), crown=0.7)
    P(g, rr(39.5, 29, 49, 12, 4), cap, bbox=(39, 29, 89, 41))
    I(g, "M 48 32.5 V 37.5 M 56 32.5 V 37.5 M 64 32.5 V 37.5 M 72 32.5 V 37.5 M 80 32.5 V 37.5", "#3E4A7C", w=1.5, op=0.5)
    dots(g, [(64, 12.6), (56, 16.4), (72, 16.4), (64, 20.4), (56.4, 24.4), (71.6, 24.4)], 2.1, "#2E3866")


@sym("1f96b", "canned food: a silver tin can at a tilt with a ribbed rim, a ring pull on the lid and a red label wrapped around the body printed with a cream panel and a big red tomato")
def _(g):
    P(g, "M 22 38 L 22 100 C 22 114 106 114 106 100 L 106 38 Z", "tin", sh=True, bbox=(22, 38, 106, 112), gloss=False, crown=0.5)
    P(g, "M 22 52 L 22 94 C 22 108 106 108 106 94 L 106 52 C 106 64 22 64 22 52 Z", "redware", sh=False, bbox=(22, 50, 106, 108), gloss=True, crown=0.8)
    # label: a cream band with a big tomato and its leafy calyx (a small red dot in a cream oval read as an eye)
    P(g, "M 40 67.5 C 54 71 74 71 88 67.5 Q 92 66.5 92 70.5 L 92 91.5 Q 92 95 88 96 C 74 99.5 54 99.5 40 96 Q 36 95 36 91.5 L 36 70.5 Q 36 66.5 40 67.5 Z",
      "cream2", sh=False, bbox=(36, 67, 92, 99), gloss=False, crown=0.8)
    ball(g, 64, 83, 11, "tomato", crown=0.6, sh=False)
    for a in (-60, -20, 20, 60):
        P(g, leaf_d(64, 73, 64 + 7 * math.sin(math.radians(a)), 73 - 7 * math.cos(math.radians(a)), 2.4), "leaf", sh=False, flat=True)
    P(g, ell(64, 38, 42, 14), "tin", sh=True, bbox=(22, 24, 106, 52), gloss=True, crown=0.9)
    P(g, ell(64, 38, 34, 10), "silver", sh=False, bbox=(30, 28, 98, 48), gloss=False, crown=0.5, flat=True)
    # ring pull: a tab riveted to the lid at one end, its finger ring at the other
    I(g, ell(75, 37.5, 8, 4.6), "#5F6C9E", op=0.45)
    tab = Shape().fill(rr(49, 33, 22, 9, 4.4)) + Shape().fill(ring_d(75, 37.5, 10.5, 6.6, 6, 3.4), eo=True)
    P(g, tab, "steel", sh=True, bbox=(49, 31, 86, 44), gloss=False)
    I(g, ell(54.5, 37.5, 2.2, 1.4), "#5F6C9E", op=0.35)
    I(g, "M 28 66 L 28 98", "#FFFFFF", w=3, op=0.55)
    # rolled rim beads (top and bottom)
    can = "M 22 38 L 22 100 C 22 114 106 114 106 100 L 106 38 Z"
    for y0 in (44, 48, 97):
        I(g, f"M 22 {y0} C 22 {y0 + 14} 106 {y0 + 14} 106 {y0}", "#5F6C9E", w=1.2, op=0.45, clip=can)
