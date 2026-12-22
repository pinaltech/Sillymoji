"""Prepared meals, eggs, dishes and pantry (21)."""
from food.kit import *
from reg import sym
from food.bake import wave_ribbon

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
    # patty with charred grill texture
    pat = rr(12, 74, 104, 22, 11)
    P(g, pat, "roast", bbox=(12, 74, 116, 96), gloss=False, crown=0.6)
    tex = Shape()
    for i, x in enumerate(range(18, 114, 7)):
        y = 84 + ((i * 37) % 9) - 4
        tex = tex + Shape().fill(ell(x, y, 2.6, 1.4)).tf(R((i * 53) % 60 - 30, x, y))
    soft(g, tex, "#4F1E26", 0.5, 0.8, clip=pat)
    I(g, "M 22 79 L 106 79", "#E8A36E", w=1.8, op=0.5, clip=pat)
    # cheese slice: square seen edge-on, corners drooping over the patty
    P(g, "M 10 70 L 118 70 L 118 76 L 108 76 L 102 89 L 96 76 L 34 76 L 26 87 L 20 76 L 10 76 Z", "cheese", sh=True, bbox=(10, 68, 118, 88), gloss=False, crown=0.6)
    # tomato slice peeking, then a ruffled lettuce frill wider than the bun
    P(g, rr(16, 64, 96, 9, 4.5), "tomato", sh=False, bbox=(16, 64, 112, 73), gloss=False, crown=0.6)
    lettuce_band(g, 8, 120, 63, 4, 11, w=6)
    # domed top bun
    P(g, "M 12 58 C 12 30 34 14 64 14 C 94 14 116 30 116 58 C 116 64 112 64 106 64 L 22 64 C 16 64 12 64 12 58 Z", "crust", bbox=(12, 14, 116, 64), gloss=True, crown=0.8)
    sesame(g, [(40, 34), (58, 26), (76, 32), (92, 42), (48, 48), (68, 44), (30, 50), (84, 54)])
    I(g, "M 26 46 C 30 34 42 24 54 21", "#FFF4CC", w=3.4, op=0.6)


@sym("1f35f", "french fries: a red cardboard carton at a tilt overflowing with golden crispy french fries of different lengths and angles with a pale curved stripe on the carton")
def _(g):
    fries_r = dict(highlight="#FFF08A", core="#FFD038", falloff="#F09E20", deep="#C46A18", bounce="#FF9E6B")
    fr = [(30, 18, -10), (42, 8, 6), (54, 14, -4), (66, 6, 4), (78, 16, 10), (90, 10, -6), (100, 22, 12), (48, 24, 8), (72, 26, -8)]
    for i, (x, top, a) in enumerate(fr):
        g.xf = R(a, x, 80)
        fry = rr(x - 6.5, top, 13, 84, 2.2)
        P(g, fry, fries_r, bbox=(x - 6.5, top, x + 6.5, top + 84), gloss=False, crown=0.7)
        # square-section fry: darker right side face, toasted cut tip
        I(g, rr(x + 2.2, top, 4.3, 84, 1.6), "#E08A1E", op=0.45, clip=fry)
        I(g, rr(x - 6.5, top, 13, 4, 2), "#D88A2A", op=0.55 if i % 2 else 0.35, clip=fry)
        I(g, f"M {x - 3} {top + 6} L {x - 3} {top + 24}", "#FFFAD0", w=2.0, op=0.7)
        g.xf = None
    P(g, "M 20 60 L 108 60 C 110 60 112 62 111 65 L 100 114 C 99 117 97 118 94 118 L 34 118 C 31 118 29 117 28 114 L 17 65 C 16 62 18 60 20 60 Z", "redware", bbox=(16, 60, 112, 118), gloss=True, crown=0.7)
    P(g, "M 22 76 Q 64 92 106 76 L 102 96 Q 64 112 26 96 Z", fries_r, sh=False, flat=True, bbox=(22, 76, 106, 108))
    I(g, "M 22 66 L 106 66", "#FFFFFF", w=3, op=0.4)


@sym("1f355", "pizza: a triangular pizza slice with a thick golden crust on top, melted yellow cheese, three red pepperoni discs, green pepper bits and a basil leaf")
def _(g):
    # slice: wedge with a slightly arched back edge
    slice_ = "M 12 40 Q 64 30 116 40 L 70 116 C 67 121 61 121 58 116 Z"
    P(g, slice_, "cheese", bbox=(12, 32, 116, 120), gloss=False, crown=0.7)
    # sauce peeking along the crust edge, then the crust as a puffy arched band hugging the slice
    I(g, "M 16 42 Q 64 33 112 42", "#E8402E", w=4, op=0.7, clip=slice_)
    crust = "M 8 38 C 6 28 26 20 64 20 C 102 20 122 28 120 38 C 120 46 110 44 64 40 C 18 44 8 46 8 38 Z"
    P(g, crust, "crust", bbox=(6, 20, 122, 46), gloss=False, crown=0.7)
    I(g, "M 18 30 C 40 25 88 25 110 30", "#FFF4CC", w=2.6, op=0.6)
    # flat pepperoni discs (slight tilt) with a darker cupped rim
    for x, y, r in ((42, 54, 10), (78, 54, 10), (60, 80, 9)):
        P(g, ell(x, y, r, r * 0.86), "pepperoni", sh=True, bbox=(x - r, y - r, x + r, y + r), gloss=False, crown=0.5)
        I(g, Shape().stroke(ell(x, y, r * 0.8, r * 0.68), 1.4), "#8F1245", op=0.45)
        dots(g, [(x - 3, y - 1), (x + 3, y + 2), (x + 1, y - 4)], 1.2, "#8F1245", 0.5)
        spec(g, x - 4, y - 4, 2.6, 1.1, -20, 0.6)
    for x, y in ((58, 50), (92, 46), (48, 70), (66, 96)):
        I(g, Shape().fill(rr(x - 3.4, y - 2.0, 6.8, 4.0, 2)).tf(R(x * 3, x, y)), "#2EB85A")
    P(g, leaf_d(75, 82, 91, 69, 6), "leaf", sh=False, flat=True)
    I(g, "M 26 48 C 34 62 44 80 54 98", "#FFF6A8", w=2.6, op=0.5, clip=slice_)


@sym("1f32d", "hot dog: a glossy brown sausage sticking out of both ends of a golden soft bun, topped with a wavy line of yellow mustard, tilted diagonally")
def _(g):
    g.xf = R(-26, 64, 64)
    # split bun: one long rounded roll, the back half rising behind the sausage and the front half cradling it
    P(g, rr(12, 38, 104, 44, 22), "crust", bbox=(12, 38, 116, 82), gloss=False, crown=0.6)
    I(g, "M 28 43 C 48 40.5 72 40.5 92 42", "#FFF4CC", w=2.4, op=0.6)
    # sausage: longer than the bun, reddish, rounded ends
    P(g, rr(3, 50, 122, 24, 12), "frank", bbox=(3, 50, 125, 74), gloss=False, crown=0.8)
    I(g, "M 14 55 C 40 53 88 53 112 55", "#FFFFFF", w=2.4, op=0.4)
    # smooth wavy mustard line (no zigzag), sitting on the sausage
    wv = "M 18 62 " + " ".join(f"Q {f(24 + i * 12)} {56 if i % 2 == 0 else 68} {f(30 + i * 12)} 62" for i in range(8))
    I(g, wv, "#8A3A00", w=5.6, op=0.35)
    I(g, wv, "#FFD21F", w=4.4)
    P(g, "M 11 70 C 36 77 92 77 117 70 C 121 88 110 100 94 100 L 34 100 C 18 100 7 88 11 70 Z", "crust", bbox=(9, 66, 119, 100), gloss=False, crown=0.6)
    I(g, "M 20 77.5 C 44 82 84 82 108 77.5", "#FFF4CC", w=2.4, op=0.6)
    g.xf = None


@sym("1f96a", "sandwich: a layered sandwich seen from the side with two toasted bread slices, a ruffled lettuce leaf, a red tomato slice, pink ham and yellow cheese, held by a toothpick with a red flag")
def _(g):
    # toothpick first: the back slice covers its lower end, so it is stuck INTO the bread
    L(g, "M 66 4 L 66 60", 3.0, "wood", sh=False, flat=True)
    P(g, rpoly([(66, 4), (88, 10), (66, 17)], 2), "tomato", sh=True, flat=True)
    # back half (triangle, offset up-right), mostly hidden: just crust + bread face
    back = rpoly([(40, 18), (120, 98), (40, 98)], 7)
    P(g, back, "crust", bbox=(40, 18, 120, 98), gloss=False, crown=0.5)
    P(g, rpoly([(46, 32), (106, 92), (46, 92)], 5), "crumb", sh=False, bbox=(46, 32, 106, 92), gloss=False)
    # front half: triangle cut face showing the stacked layers
    tri = rpoly([(8, 30), (100, 118), (8, 118)], 8)
    inner = rpoly([(15, 46), (84, 112), (15, 112)], 5)
    P(g, tri, "crust", bbox=(8, 30, 100, 118), gloss=False, crown=0.6)
    P(g, inner, "crumb", sh=False, bbox=(15, 46, 84, 112), gloss=False)
    # layer bands (all clipped to the bread face), with a wavy lettuce edge
    lay = [("#3BD466", 68, 7), ("#FF4B3E", 75, 6), ("#F49AA8", 81, 7), ("#FFD84A", 88, 5)]
    for col, y, h in lay:
        I(g, rr(0, y, 128, h, 0), col, clip=inner)
    lett = "M 0 68 " + " ".join(f"Q {4 + i * 8} {64 if i % 2 else 71} {8 + i * 8} 68" for i in range(16)) + " L 128 75 L 0 75 Z"
    I(g, lett, "#2EB85A", clip=inner)
    I(g, "M 0 82.5 L 128 82.5", "#FFFFFF", w=1.2, op=0.45, clip=inner)
    I(g, "M 11.4 44 L 11.4 106", "#FFF4CC", w=2.4, op=0.55, clip=tri)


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
    for deg, rx_, ry_, _, _ in tomato_specs:
        x, y = arc_pt(deg, rx_, ry_)
        rot = 90 - deg
        gx, gy = x - 1.6, y - 1.7
        I(g, Shape().fill(ell(gx, gy, 2.1, 1.1)).tf(R(rot - 18, gx, gy)), "#FFFFFF", op=0.86)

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

    # Warm sunlit upper-left tortilla rim bevel
    I(g, "M 19 84 C 24 66 42 57 68 56", "#FFF8C2", w=3.0, op=0.68)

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


@sym("1f32f", "burrito: a tortilla wrap rolled into a cylinder lying diagonally with grill char marks, open at one end showing rice, black beans, red tomato and green lettuce")
def _(g):
    import random
    rnd = random.Random(32)
    g.xf = R(-30, 64, 64)
    # tube: rounded closed end at the left, open elliptical cut at the right (one silhouette)
    body = "M 34 38 L 104 38 C 112 38 119 50 119 64 C 119 78 112 90 104 90 L 34 90 C 22 90 12 78 12 64 C 12 50 22 38 34 38 Z"
    P(g, body, "tortilla", bbox=(12, 38, 119, 90), gloss=False, crown=0.8)
    for x in (32, 52, 72):
        I(g, f"M {x} 42 Q {x + 6} 64 {x} 86", "#A8683E", w=3.2, op=0.4, clip=body)
    I(g, "M 18 76 C 40 84 70 86 96 84", "#C28A5A", w=1.6, op=0.5, clip=body)
    # open end: tortilla lip, then densely packed fillings
    cut = ell(104, 64, 12, 23)
    P(g, ell(104, 64, 14, 25), "tortilla", sh=False, bbox=(90, 39, 118, 89), crown=0.3)
    I(g, cut, "#FFF4CC")
    bits = Shape(); beans = Shape(); tom = Shape(); lett = Shape()
    for _ in range(26):
        bits = bits + Shape().fill(ell(rnd.uniform(94, 114), rnd.uniform(44, 84), 1.8, 1.1)).tf(R(rnd.uniform(0, 180), 104, 64))
    for _ in range(7):
        beans = beans + Shape().fill(ell(rnd.uniform(96, 112), rnd.uniform(48, 82), 2.4, 1.6))
    for _ in range(5):
        x, y = rnd.uniform(96, 112), rnd.uniform(48, 80); tom = tom + Shape().fill(rr(x - 2, y - 2, 4, 4, 1))
    for _ in range(4):
        x, y = rnd.uniform(96, 112), rnd.uniform(46, 82); lett = lett + Shape().fill(ell(x, y, 3, 2)).tf(R(rnd.uniform(0, 180), x, y))
    I(g, bits, "#E8D8A8", op=0.9, clip=cut)
    I(g, lett, "#3BD466", clip=cut)
    I(g, beans, "#3A2A40", clip=cut)
    I(g, tom, "#FF4B3E", clip=cut)
    I(g, Shape().stroke(arc(104, 64, 9, 200, 470, ry=18), 1.6), "#D9A062", op=0.6)
    g.xf = None
    I(g, "M 28 70 C 34 56 46 48 58 46", "#FFFFFF", w=3, op=0.5)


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
    P(g, "M 10 82 C 30 78 66 78 91 81 C 87 88 82 91 76 92 L 24 92 C 16 92 10 88 10 82 Z", "husk", sh=True, bbox=(10, 80, 100, 92), gloss=False, crown=0.4)
    # tie at the gathered end
    L(g, "M 103 58 C 105 63 105 69 103 74", 4.2, "roast", sh=False, flat=True)
    g.xf = None


@sym("1f959", "stuffed flatbread: a round pale pita pocket opened at the top and stuffed with ruffled green lettuce, red tomato slices, purple onion rings and brown grilled meat strips")
def _(g):
    g.xf = R(-18, 64, 68)
    # back lip of the rolled flatbread
    P(g, ell(64, 34, 34, 12), "tortilla", sh=True, bbox=(30, 22, 98, 46), gloss=False, crown=0.4)
    # fillings spilling from the opening: meat strips, tomato, red onion, lettuce
    for x, y, a in ((44, 30, -30), (60, 24, 10), (78, 28, 30), (52, 36, -10), (84, 36, 40)):
        L(g, f"M {x - 7} {y + 3} Q {x} {y - 6} {x + 7} {y + 3}", 6, "roast", sh=True, flat=False)
    for cx, cy in ((40, 34), (74, 30)):
        P(g, ell(cx, cy, 9, 5.5), "tomato", sh=True, bbox=(cx - 9, cy - 6, cx + 9, cy + 6), gloss=False)
    for cx, cy in ((58, 30), (90, 34)):
        I(g, Shape().stroke(arc(cx, cy, 6.5, 180, 360), 2.8), "#B060E0")
    lett = "M 30 40 " + " ".join(f"Q {f(33 + i * 7)} {33 if i % 2 else 42} {f(37 + i * 7)} 39" for i in range(9)) + " L 96 46 L 32 46 Z"
    P(g, lett, "leaf", sh=True, bbox=(30, 33, 98, 46), gloss=False, crown=0.5)
    # rolled flatbread cone (front), toasted spots
    cone = "M 28 38 C 34 50 90 50 100 38 C 98 70 82 100 66 118 C 63 121 60 121 58 117 C 44 100 30 70 28 38 Z"
    P(g, cone, "tortilla", sh=True, bbox=(28, 38, 100, 120), gloss=False, crown=0.6)
    dots(g, [(44, 56), (66, 60), (86, 54), (56, 78), (76, 76)], 2.0, "#A8683E", 0.5)
    I(g, "M 36 46 C 46 52 60 54 74 52", "#FFF4CC", w=2.2, op=0.6, clip=cone)
    # paper wrap around the lower half
    paper = "M 36 80 C 50 88 80 88 92 78 C 86 94 76 108 66 118 C 63 121 60 121 58 117 C 50 106 42 94 36 80 Z"
    P(g, paper, "pearl", sh=True, bbox=(36, 78, 92, 120), gloss=False, crown=0.5, hem="#8FA6E8")
    I(g, "M 40 86 C 52 92 78 92 88 84", "#C8D0F0", w=1.6, op=0.8)
    g.xf = None


@sym("1f9c6", "falafel: three golden-brown fried falafel balls with crackly dark flecks and sesame seeds, one broken open to show a green herb-speckled inside")
def _(g):
    import random
    rnd = random.Random(96)

    def lumpy(cx, cy, r, n=14):
        return catmull([(cx + r * (1 + rnd.uniform(-0.05, 0.05)) * math.cos(math.radians(i * 360 / n)),
                         cy + r * (1 + rnd.uniform(-0.05, 0.05)) * math.sin(math.radians(i * 360 / n))) for i in range(n)], closed=True)

    def crumb(cx, cy, r, clip):
        lt, dk = Shape(), Shape()
        for _ in range(int(r * 1.6)):
            a_, d_ = rnd.uniform(0, 2 * math.pi), r * math.sqrt(rnd.uniform(0, 0.9))
            (lt if rnd.random() < 0.5 else dk).disc(cx + d_ * math.cos(a_), cy + d_ * math.sin(a_), rnd.uniform(0.9, 1.7))
        I(g, lt, "#F0B060", op=0.55, clip=clip)
        I(g, dk, "#5E2A22", op=0.45, clip=clip)
    for cx, cy, r in ((36, 84, 25), (92, 86, 23)):
        b_ = lumpy(cx, cy, r)
        P(g, b_, "falafel", bbox=(cx - r, cy - r, cx + r, cy + r), gloss=False, crown=0.6)
        crumb(cx, cy, r, b_)
    # broken-open falafel: lower shell + tilted herb-green cut face
    cx, cy, r = 64, 46, 26
    shell = lumpy(cx, cy, r)
    P(g, shell, "falafel", bbox=(cx - r, cy - r, cx + r, cy + r), gloss=False, crown=0.5)
    crumb(cx, cy + 10, r * 0.8, shell)
    face = ell(cx, cy - 4, r - 3, 13)
    P(g, face, "falgreen", sh=False, bbox=(cx - r, cy - 17, cx + r, cy + 9), gloss=False, crown=0.6)
    fl = Shape(); fl2 = Shape()
    for _ in range(26):
        x, y = cx + rnd.uniform(-20, 20), cy - 4 + rnd.uniform(-10, 10)
        (fl if rnd.random() < 0.6 else fl2).disc(x, y, rnd.uniform(0.8, 1.5))
    I(g, fl, "#2F6A3A", op=0.7, clip=face)
    I(g, fl2, "#E8F0A0", op=0.7, clip=face)
    I(g, Shape().stroke(ell(cx, cy - 4, r - 3, 13), 2.2), "#B8602E", op=0.6)
    sesame(g, [(26, 72), (86, 76), (98, 94), (44, 98), (70, 62)])


@sym("1f95a", "egg: a single plump sunlit pale-cream chicken egg with a smooth oval shell, subtle warm speckles, a soft periwinkle hem and a glossy highlight")
def _(g):
    E = "M 64 10 C 90 10 106 50 106 77 C 106 104 89 118 64 118 C 39 118 22 104 22 77 C 22 50 38 10 64 10 Z"
    import random
    rnd = random.Random(95)
    P(g, E, "egg", hem=True, sh=True, bbox=(22, 10, 106, 118), gloss=False, crown=0.8)
    sp = Shape()
    for _ in range(22):
        sp.disc(rnd.uniform(34, 96), rnd.uniform(44, 108), rnd.uniform(0.6, 1.2))
    I(g, sp, "#B87A58", op=0.4, clip=E)
    soft(g, ell(48, 46, 12, 20), "#FFFFFF", 0.55, 4, clip=E)
    I(g, "M 36 68 C 36 52 44 36 56 26", "#FFFFFF", w=3.6, op=0.65)


@sym("1f373", "cooking: a dark plum frying pan seen at a tilt with a long wooden handle extending to the lower right, holding a fried egg with a wobbly white and a glossy orange-yellow yolk")
def _(g):
    g.xf = R(24, 52, 66)
    L(g, "M 88 68 L 122 68", 12, "wood", sh=True, flat=False)
    P(g, rr(84, 62.5, 10, 11, 3), "pan", sh=True, bbox=(84, 62, 94, 74), gloss=False, crown=0.6)
    I(g, Shape().disc(118, 68, 2.4), "#4A222E", op=0.8)
    P(g, ell(50, 71, 43, 36), "pan", bbox=(7, 35, 93, 107), gloss=False, crown=0.2)
    P(g, ell(50, 65, 43, 36), "pan", sh=False, bbox=(7, 29, 93, 101), gloss=False, crown=0.7)
    P(g, ell(50, 66, 35, 29), "slate", sh=False, bbox=(15, 37, 85, 95), gloss=False, crown=0.2, flat=True)
    g.xf = None
    pts = [(25, 62), (33, 49), (47, 49), (60, 43), (75, 52), (76, 66), (79, 78), (64, 83), (50, 87), (37, 81), (27, 75)]
    wh = catmull(pts, closed=True)
    I(g, Shape().stroke(wh, 3), "#D9964A")  # crisp fried edge; a blurred one glowed against the pan
    P(g, wh, "white", sh=False, bbox=(26, 44, 78, 84), gloss=False, crown=0.8)
    ball(g, 52, 64, 13.5, "yolk", crown=0.7)
    spec(g, 47, 59, 4.2, 2.3, -40, 0.95)


@sym("1f958", "shallow pan of food: a wide steel paella pan with two side handles holding yellow saffron rice topped with orange shrimp, green peas, red pepper strips, a dark mussel and a lemon wedge")
def _(g):
    import random
    rnd = random.Random(958)
    for sd in (-1, 1):
        L(g, f"M {64 + sd * 52} 64 C {64 + sd * 64} 64 {64 + sd * 64} 80 {64 + sd * 52} 80", 6, "tin", sh=True, flat=False)
    P(g, ell(64, 78, 56, 36), "tin", sh=True, bbox=(8, 42, 120, 114), gloss=False, crown=0.3)
    P(g, ell(64, 70, 56, 36), "tin", sh=False, bbox=(8, 34, 120, 106), gloss=False, crown=0.9)
    rice = ell(64, 70, 47, 28)
    P(g, rice, "rice_y", sh=False, bbox=(17, 42, 111, 98), gloss=False, crown=0.5)
    gr = Shape()
    for _ in range(70):
        x, y = rnd.uniform(18, 110), rnd.uniform(44, 96)
        gr = gr + Shape().fill(ell(x, y, 2.0, 1.1)).tf(R(rnd.uniform(0, 180), x, y))
    I(g, gr, "#FFF4B0", op=0.6, clip=rice)
    soft(g, Shape().stroke(ell(64, 71, 46, 27), 4), "#C8801E", 0.4, 2, clip=rice)
    # toppings: curled shrimp, pepper strips, peas, one open mussel, lemon wedge
    for x, y, a in ((40, 60, 20), (76, 54, -20), (92, 78, 40), (54, 84, 0)):
        P(g, Shape().stroke(arc(x, y, 8, 200, 350), 6.5), "salmon", sh=True, bbox=(x - 10, y - 10, x + 10, y + 6), gloss=False)
    for x, y, a in ((60, 68, -30), (96, 62, 30), (36, 80, 15)):
        I(g, Shape().fill(rr(x - 8, y - 2.6, 16, 5.2, 2.6)).tf(R(a, x, y)), "#E8402E")
    dots(g, [(48, 52), (68, 78), (82, 66), (30, 70), (102, 72), (72, 90), (86, 50)], 2.3, "#3BD466")
    mu = Shape().fill(ell(88, 88, 10, 4.6)).tf(R(-20, 88, 88))
    P(g, mu, "nori", sh=True, bbox=(78, 82, 98, 94), gloss=True)
    I(g, Shape().fill(ell(88, 87.5, 6.5, 2.4)).tf(R(-20, 88, 87.5)), "#FFB08A")
    P(g, "M 22 62 Q 34 50 50 52 Q 40 62 22 62 Z", "lemonpeel", sh=True, bbox=(22, 50, 50, 62), gloss=False)


@sym("1f372", "pot of food: a terracotta-red stew pot with two side handles at a tilt, filled with a rich brown stew with orange carrot chunks, a green leaf and a potato, with steam rising")
def _(g):
    steam(g, 44, 30, 24, 3, 0)
    for sd in (-1, 1):
        L(g, f"M {64 + sd * 48} 66 C {64 + sd * 62} 62 {64 + sd * 62} 82 {64 + sd * 48} 80", 7, "tin", sh=True, flat=False)
    # straight-walled pot, gently tapering, flat base with rounded corners
    P(g, "M 16 60 L 112 60 L 108 104 C 107 112 100 116 92 116 L 36 116 C 28 116 21 112 20 104 Z", "terra", sh=True, bbox=(16, 60, 112, 116), gloss=False, crown=0.7)
    I(g, "M 24 72 L 26 102", "#FFC4A0", w=3.4, op=0.6)
    # thick rim lip and the stew surface inside it
    P(g, ell(64, 60, 52, 15), "terra", sh=False, bbox=(12, 45, 116, 75), gloss=False, crown=0.9)
    P(g, ell(64, 60, 45, 11), "stew", sh=False, bbox=(19, 49, 109, 71), gloss=False, crown=0.7)
    I(g, Shape().stroke(ell(64, 61, 45, 11), 2), "#6E2A33", op=0.5)
    for x, y in ((38, 58), (70, 54), (92, 62)):
        P(g, rr(x - 7, y - 4, 14, 8, 3), "carrot", sh=True, bbox=(x - 7, y - 4, x + 7, y + 4), gloss=True)
    P(g, ell(56, 64, 9, 5), "spud", sh=True, flat=True, bbox=(47, 59, 65, 69))
    dots(g, [(48, 56), (82, 64), (28, 62), (98, 58), (62, 58)], 2.4, "#3BD466")
    I(g, "M 74 62 C 78 60 84 58 88 56", "#FFFFFF", w=1.6, op=0.5)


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
    I(g, "M 38 48 C 50 44 62 46 76 44", "#FFFBD0", w=2.4, op=0.9)
    L(g, "M 110 8 L 83 34", 3.6, "tin", sh=True, flat=True)
    cube = rr(70, 18, 24, 22, 5)
    P(g, cube, "crust", sh=True, bbox=(70, 18, 94, 40), gloss=False, crown=0.8)
    P(g, rr(74, 21, 16, 9, 3), "crumb", sh=False, bbox=(74, 21, 90, 30), gloss=False)
    # cheese coats only the lower half of the cube, with two drips
    P(g, "M 69 31 C 75 29 89 29 95 31 L 95 36 C 95 40 92 41 90 41 C 89 46 87 48 86 44 L 85 41 L 78 41 C 77 50 74 50 74 45 C 72 41 69 40 69 36 Z", "cheese", sh=False, bbox=(69, 29, 95, 50), gloss=True, crown=0.8)
    I(g, "M 26 62 C 28 74 36 83 47 87", "#FFB8A0", w=3, op=0.6)


@sym("1f963", "bowl with spoon: a white ceramic bowl of milk and golden honey cereal rings seen at a tilt with a silver spoon holding a few rings resting on the right rim")
def _(g):
    P(g, "M 12 54 L 116 54 C 116 96 96 116 64 116 C 32 116 12 96 12 54 Z", "bowlblue", sh=True, bbox=(12, 54, 116, 116), gloss=True, crown=0.7)
    I(g, "M 14 66 C 40 74 88 74 114 66", "#FFFFFF", w=2.6, op=0.55)
    P(g, ell(64, 54, 52, 15), "ceramic", sh=False, bbox=(12, 39, 116, 69), gloss=False, crown=0.9)
    P(g, ell(64, 56, 45, 11), "milk", sh=False, bbox=(19, 45, 109, 67), flat=True)
    for x, y in ((40, 56), (56, 52), (74, 55), (90, 56), (48, 62), (66, 62), (82, 62), (30, 58), (62, 56)):
        P(g, Shape().fill(ring_d(x, y, 7.4, 3, 5, 2), eo=True), "honey", sh=False, bbox=(x - 8, y - 5, x + 8, y + 5), gloss=False, crown=0.8)
    L(g, "M 98 20 L 81 54", 5, "cutlery", sh=True, flat=False)
    P(g, ell(78, 58, 9, 6), "cutlery", sh=True, bbox=(69, 52, 87, 64), gloss=True)
    I(g, "M 22 78 C 26 92 36 102 48 108", "#FFFFFF", w=3, op=0.5)


@sym("1f957", "green salad: a white bowl heaped with ruffled green lettuce leaves, red cherry tomatoes, a round cucumber slice, purple onion and an orange carrot curl")
def _(g):
    import random
    rnd = random.Random(957)
    # wooden salad bowl (holds on white), rim ellipse
    P(g, "M 12 66 L 116 66 C 116 100 96 116 64 116 C 32 116 12 100 12 66 Z", "wood", sh=True, bbox=(12, 66, 116, 116), gloss=False, crown=0.7)
    P(g, ell(64, 66, 52, 12), "wood", sh=False, bbox=(12, 54, 116, 78), gloss=False, crown=0.9)
    I(g, "M 18 78 C 40 86 88 86 110 78", "#F7CE9B", w=2, op=0.5)
    # heaped ruffled lettuce: overlapping frilly mounds (back darker, front lighter)
    def frill(cx, cy, rx, ry, n=22):
        return catmull([(cx + (rx + (2.4 if i % 2 else -1.2)) * math.cos(math.radians(180 + i * 180 / (n - 1))),
                         cy + (ry + (2.4 if i % 2 else -1.2)) * math.sin(math.radians(180 + i * 180 / (n - 1)))) for i in range(n)] + [(cx + rx, cy + 6), (cx - rx, cy + 6)], closed=True)
    for cx, cy, rx, ry, rp in ((40, 64, 26, 24, "leafd2"), (88, 64, 26, 24, "leafd2"), (64, 60, 30, 30, "leafd"), (44, 70, 22, 14, "leaf"), (84, 70, 22, 14, "leaf")):
        P(g, frill(cx, cy, rx, ry), rp, sh=True, bbox=(cx - rx - 3, cy - ry - 3, cx + rx + 3, cy + 6), gloss=False, crown=0.6)
    # toppings, deliberately asymmetric (no face)
    ball(g, 32, 60, 11, "tomato", crown=0.6)
    spec(g, 28, 56, 3, 1.5, -30, 0.9)
    ball(g, 80, 46, 9, "tomato", crown=0.6)
    spec(g, 77, 43, 2.5, 1.2, -30, 0.9)
    cx, cy = 60, 50
    P(g, Shape().fill(ell(cx, cy, 13, 9)).tf(R(-20, cx, cy)), "cuke", sh=True, bbox=(cx - 13, cy - 13, cx + 13, cy + 13), gloss=False)
    I(g, Shape().fill(ell(cx, cy, 10, 6.6)).tf(R(-20, cx, cy)), "#E8FF9A")
    sd = Shape()
    for i in range(8):
        a_ = math.radians(i * 45)
        sd.disc(cx + 5 * math.cos(a_), cy + 3.2 * math.sin(a_), 0.9)
    I(g, sd.tf(R(-20, cx, cy)), "#9CC447", op=0.9)
    I(g, Shape().ring(98, 62, 6.5, 3.2), "#B060E0")
    P(g, Shape().stroke("M 52 70 C 56 62 66 66 62 74", 5), "carrot", sh=False, flat=True)
    I(g, "M 22 84 C 26 96 36 106 48 110", "#F7CE9B", w=3, op=0.6)


@sym("1f37f", "popcorn: a red and white striped cardboard popcorn bucket at a tilt overflowing with puffy cream popcorn kernels with golden butter-yellow cores")
def _(g):
    pcs = [(28, 40), (46, 28), (64, 22), (82, 28), (100, 40), (36, 56), (56, 44), (74, 44), (92, 56), (46, 66), (66, 58), (84, 68), (26, 62), (104, 66)]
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
    P(g, "M 16 64 L 112 64 L 100 118 L 28 118 Z", "white", hem=True, sh=True, bbox=(16, 64, 112, 118), gloss=False, crown=0.5)
    for i in range(5):
        x0 = 16 + i * 19.2
        x1 = 28 + i * 14.4
        if i % 2 == 0:
            P(g, f"M {f(x0)} 64 L {f(x0 + 19.2)} 64 L {f(x1 + 14.4)} 118 L {f(x1)} 118 Z", "redware", sh=False, bbox=(16, 64, 112, 118), flat=True, op=0.95)
    P(g, rr(12, 60, 104, 12, 5), "redware", sh=True, bbox=(12, 60, 116, 72), gloss=True)
    I(g, "M 20 66 L 108 66", "#FFFFFF", w=2.2, op=0.5)


@sym("1f9c8", "butter: a block of pale yellow butter at a tilt with a lit top plane and soft front face, a thin cut pat leaning in front and a half-peeled wrapper with a periwinkle stripe on one end")
def _(g):
    plate(g, 64, 92, 58, 16)
    # butter stick, 3/4 view: top (pale), long front face (mid), cut end on the left (lighter-warm), wrapper on the right
    top = [(14, 62), (78, 46), (116, 56), (52, 72)]
    front = [(14, 62), (52, 72), (52, 98), (14, 88)]
    side = [(52, 72), (116, 56), (116, 82), (52, 98)]
    P(g, rpoly(front, 3), "butterend", sh=True, bbox=(14, 62, 52, 98), gloss=False, flat=True)
    P(g, rpoly(side, 3), "butter", sh=True, bbox=(52, 56, 116, 98), gloss=False, crown=0.4)
    P(g, rpoly(top, 3), "buttertop", sh=False, bbox=(14, 46, 116, 72), gloss=False, flat=True)
    # cut-end knife marks + top highlight
    I(g, "M 20 70 L 46 77 M 20 78 L 46 85", "#E0A02E", w=1.2, op=0.4)
    I(g, "M 22 61 L 72 49", "#FFFFFF", w=2.4, op=0.75)
    # paper wrapper folded over the right end (top + side), blue band
    P(g, rpoly([(84, 48.5), (116, 56), (88, 63), (56, 55.5)], 2), "white", hem="#9CA8D6", sh=False, bbox=(56, 48, 116, 63), gloss=False, flat=True)
    P(g, rpoly([(88, 63), (116, 56), (116, 82), (88, 89)], 2), "white", hem="#9CA8D6", sh=False, bbox=(88, 56, 116, 89), gloss=False, crown=0.3)
    P(g, rpoly([(88, 72), (116, 65), (116, 72), (88, 79)], 1.2), "blue", sh=False, flat=True)


@sym("1f9c2", "salt: a glass salt shaker with a silver domed cap pierced by small holes and white salt crystals inside, with a few cubic salt grains scattered at the base")
def _(g):
    sbody = "M 34 56 L 94 56 L 100 108 C 100 114 96 116 90 116 L 38 116 C 32 116 28 114 28 108 Z"
    P(g, sbody, "glassw", hem="#8FA6E8", sh=True, bbox=(28, 56, 100, 116), gloss=False, crown=0.4, op=0.75)
    P(g, "M 38 78 L 90 78 L 94 108 C 94 112 92 112 88 112 L 40 112 C 36 112 34 112 34 108 Z", "white", sh=False, bbox=(34, 78, 94, 112), flat=True)
    I(g, "M 38 78 L 90 78", "#9CA8D6", w=1.6, op=0.75)
    dots(g, [(50, 94), (64, 90), (76, 98), (58, 104), (82, 86), (44, 104)], 1.8, "#B4BEE0", 0.95)
    I(g, sbody, "#8FA6E8", w=2.0, op=0.62)
    P(g, "M 30 58 C 30 28 44 10 64 10 C 84 10 98 28 98 58 Z", "steel", sh=True, bbox=(30, 10, 98, 58), gloss=True, crown=0.8)
    P(g, rr(26, 52, 76, 10, 5), "steel", sh=True, bbox=(26, 52, 102, 62), gloss=True)
    holes = [(64, 34)] + [(64 + 12 * math.cos(math.radians(k * 60 + 30)), 34 + 7 * math.sin(math.radians(k * 60 + 30))) for k in range(6)]
    dots(g, holes, 2.0, "#5C678F", 0.85)
    I(g, "M 44 44 C 44 32 50 22 58 16", "#FFFFFF", w=3.2, op=0.75)
    # small heap of spilled salt at the base, right of the shaker
    for x, y, a_ in ((104, 114, 10), (110, 116, -20), (114, 113, 30), (108, 110, 0), (118, 116, 15)):
        P(g, Shape().fill(rr(x - 2.6, y - 2.6, 5.2, 5.2, 1)).tf(R(a_, x, y)), "white", hem="#8FA6E8", sh=False, bbox=(x - 4, y - 4, x + 4, y + 4), gloss=False)


@sym("1f96b", "canned food: a silver tin can at a tilt with a ribbed rim, a ring pull on the lid and a red label wrapped around the body printed with a cream oval and a small red tomato")
def _(g):
    P(g, "M 22 38 L 22 100 C 22 114 106 114 106 100 L 106 38 Z", "tin", sh=True, bbox=(22, 38, 106, 112), gloss=False, crown=0.5)
    P(g, "M 22 52 L 22 94 C 22 108 106 108 106 94 L 106 52 C 106 64 22 64 22 52 Z", "redware", sh=False, bbox=(22, 50, 106, 108), gloss=True, crown=0.8)
    # label: a cream band with a big tomato and its leafy calyx (a small red dot in a cream oval read as an eye)
    P(g, rr(36, 68, 56, 28, 8), "cream2", sh=False, bbox=(36, 68, 92, 96), gloss=False, crown=0.8)
    ball(g, 64, 83, 11, "tomato", crown=0.6, sh=False)
    for a in (-60, -20, 20, 60):
        P(g, leaf_d(64, 73, 64 + 7 * math.sin(math.radians(a)), 73 - 7 * math.cos(math.radians(a)), 2.4), "leaf", sh=False, flat=True)
    P(g, ell(64, 38, 42, 14), "tin", sh=True, bbox=(22, 24, 106, 52), gloss=True, crown=0.9)
    P(g, ell(64, 38, 34, 10), "silver", sh=False, bbox=(30, 28, 98, 48), gloss=False, crown=0.5, flat=True)
    L(g, "M 54 38 C 54 30 74 30 74 38", 3.6, "steel", sh=True, flat=True)
    P(g, Shape().fill(ring_d(76, 36, 8, 5, 5, 3), eo=True), "steel", sh=True, bbox=(68, 31, 84, 41), gloss=False)
    I(g, "M 28 66 L 28 98", "#FFFFFF", w=3, op=0.55)
    # rolled rim beads (top and bottom)
    for y0 in (44, 48):
        I(g, f"M 22 {y0} C 22 {y0 + 14} 106 {y0 + 14} 106 {y0}", "#5F6C9E", w=1.2, op=0.45)
    I(g, "M 22 100 C 22 114 106 114 106 100", "#5F6C9E", w=1.2, op=0.45)
