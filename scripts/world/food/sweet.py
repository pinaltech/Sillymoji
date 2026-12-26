"""Sweets and desserts (14)."""
from food.kit import *
from reg import sym

RAMPS["softserve"] = dict(highlight="#FFFFFF", core="#FFFCF4", falloff="#F2EADC", deep="#C8B8C8", bounce="#F0D8E0")
RAMPS["softswirl"] = dict(highlight="#FFFFFF", core="#FFF8E6", falloff="#F4DFC2", deep="#A89CD0", bounce="#F0CCD0")
RAMPS["snowice"] = dict(highlight="#FFFFFF", core="#F4FAFF", falloff="#D6E8F8", deep="#9CB4E0", bounce="#C8D8F8")
RAMPS["sponge"] = dict(highlight="#FFFBEA", core="#FBE6B4", falloff="#F0C888", deep="#C88A50", bounce="#FFB88A")
RAMPS["berryfill"] = dict(highlight="#FF8A9A", core="#D8203E", falloff="#A0123A", deep="#5E0A2E", bounce="#FF5E8A")
RAMPS["mint"] = dict(highlight="#F0FFF4", core="#A8F0D0", falloff="#5CD0B0", deep="#2A9A8A", bounce="#7CE8D8")
RAMPS["vanilla"] = dict(highlight="#FFFFFF", core="#FFF6DC", falloff="#FBE2B4", deep="#E0A870", bounce="#FFB88A")
RAMPS["strawice"] = dict(highlight="#FFF0F6", core="#FFB8D2", falloff="#FF7EAE", deep="#C94A86", bounce="#FFA0D0")
RAMPS["caramel"] = dict(highlight="#FFD27A", core="#D9781E", falloff="#A8421E", deep="#6A2224", bounce="#E8785E")
RAMPS["pudding"] = dict(highlight="#FFFBC8", core="#FFE680", falloff="#FFC444", deep="#E0902E", bounce="#FFA878")
RAMPS["wrap1"] = dict(highlight="#FFD4E6", core="#FF6EA6", falloff="#DE3885", deep="#9C1E63", bounce="#E87DFF")


def cone(g, top=64, bot=122, hw=30):
    d = rpoly([(64 - hw, top), (64 + hw, top), (64, bot)], 5)
    P(g, d, "crust", sh=True, bbox=(64 - hw, top, 64 + hw, bot), gloss=False, crown=0.6)
    grid = Shape()
    for k in range(-4, 5):
        x = 64 + k * 14
        grid = grid + Shape().stroke(f"M {x - 14} {top - 2} L {x + 14} {top + 56} M {x + 14} {top - 2} L {x - 14} {top + 56}", 1.8)
    net(g, grid, "#B8683E", 0.55, clip=d)


@sym("1f366", "soft ice cream: a tall swirl of creamy vanilla soft-serve in four stacked tapering curls with a curled tip, sitting in a golden waffle cone with a crosshatch pattern")
def _(g):
    cone(g, 72, 124, 26)
    swirl = ("M 30 66 C 27 58 33 52 42 51 C 35 45 38 36 49 34 C 44 28 47 22 56 20 C 64 18 68 14 66 9 C 65 5 70 3 74 6 "
             "C 83 11 85 19 79 25 C 89 27 93 34 86 40 C 97 42 101 50 92 55 C 101 57 103 66 96 71 C 84 80 44 80 32 73 C 30 71 30 69 30 66 Z")
    P(g, swirl, "softswirl", hem="#9C94CC", sh=True, bbox=(28, 4, 102, 80), gloss=False, crown=0.9)
    # three grooves climbing from notch to notch turn the stack into one twisting ribbon
    for d in ("M 93 55 C 82 68 52 73 28 65", "M 87 40 C 76 51 58 55 42 51", "M 79 25 C 72 33 61 36 49 34"):
        soft(g, Shape().stroke(d, 4.5), "#9C8CC0", 0.5, 1.6, clip=swirl)
        I(g, d, "#B4A4C8", w=1.8, op=0.9, clip=swirl)


@sym("1f367", "shaved ice: a mound of white shaved ice filling a glass dish on a short stem, with pink syrup running down its left side and blue syrup down its right, and a red spoon stuck in the side")
def _(g):
    import random
    rnd = random.Random(367)
    dome = "M 14 74 C 14 26 44 12 64 12 C 84 12 114 26 114 74 C 114 86 90 92 64 92 C 38 92 14 86 14 74 Z"
    P(g, dome, "snowice", hem="#9CA8D6", sh=True, bbox=(14, 12, 114, 74), gloss=False, crown=0.8)
    # syrups soaked in from the top: strawberry cap on the left, blue on the right, with drips
    pink = "M 64 4 C 66 26 62 34 54 36 C 50 44 46 52 42 52 C 38 52 38 44 34 46 C 30 54 28 60 23 58 C 19 56 18 49 8 50 L 8 4 Z"
    blue = "M 64 4 L 120 4 L 120 46 C 111 45 109 50 105 50 C 100 50 98 46 96 42 C 94 52 88 56 86 48 C 82 40 76 38 70 36 C 66 33 64.5 24 64 4 Z"
    I(g, pink, "#FF6EA6", op=0.8, clip=dome)
    I(g, blue, "#3DBBFF", op=0.75, clip=dome)
    # icy granular texture
    gr, done = Shape(), []
    while len(done) < 60:
        x, y = rnd.uniform(18, 110), rnd.uniform(16, 88)
        if all(math.hypot(x - a, y - b) > 6 for a, b in done):
            done.append((x, y))
            gr.disc(x, y, rnd.uniform(0.8, 1.6))
    I(g, gr, "#FFFFFF", op=0.8, clip=dome)
    # small red spoon stuck in at the upper right
    L(g, "M 88 36 L 112 12", 4, "tomato", sh=True, flat=False)
    P(g, Shape().fill(ell(86, 38, 6, 4.2)).tf(R(-45, 86, 38)), "tomato", sh=False, bbox=(80, 32, 92, 44), gloss=True)
    dish = "M 8 70 L 120 70 C 118 88 96 94 76 96 L 76 110 L 92 114 C 96 116 94 120 88 120 L 40 120 C 34 120 32 116 36 114 L 52 110 L 52 96 C 32 94 10 88 8 70 Z"
    glass_wall(g, dish, "glassw", 0.45, hem=False, bbox=(8, 70, 120, 120))
    I(g, dish, "#8FA6E8", w=1.9, op=0.55)
    I(g, "M 20 76 C 24 84 34 88 44 90", "#FFFFFF", w=3, op=0.85)


@sym("1f368", "ice cream: a clear glass sundae dish on a short stem holding three scoops of strawberry pink, mint green and chocolate brown with a red cherry on top and a wafer stick")
def _(g):
    wafer = rpoly([(80, 8), (92, 6), (110, 52), (98, 56)], 2)
    P(g, wafer, "naan", sh=True, bbox=(80, 6, 110, 56), gloss=False)
    for k in range(5):
        x, y = 86 + k * 3.6, 12 + k * 9.4
        I(g, f"M {f(x - 12)} {f(y - 2)} L {f(x + 12)} {f(y + 4)}", "#B8683E", w=1.6, op=0.5, clip=wafer)
    def scoop(cx, cy, r, ramp, onto=()):
        # matte scoop with a ruffled lower lip (scooper ridge)
        pts = []
        for k in range(28):
            a_ = math.radians(k * 360 / 28)
            rr_ = r + (2.2 if (k % 2 and math.sin(a_) > 0.3) else 0)
            pts.append((cx + rr_ * math.cos(a_), cy + rr_ * math.sin(a_)))
        sc = catmull(pts, closed=True)
        for under, rp in onto:
            cast(g, sc, RAMPS[rp]["deep"], under)
        P(g, sc, ramp, sh=True, bbox=(cx - r - 2, cy - r - 2, cx + r + 2, cy + r + 2), gloss=False, crown=0.7, shadow=None if onto else "auto")
        return sc
    choc, mint = scoop(34, 58, 22, "choc"), scoop(90, 58, 22, "mint")
    scoop(62, 44, 26, "strawice", ((choc, "choc"), (mint, "mint")))
    ball(g, 62, 18, 8, "tomato", crown=0.6)
    I(g, "M 64 11 C 66 6 70 4 74 5", "#2F7A55", w=2.4)
    cup = "M 12 62 L 116 62 C 114 86 94 96 74 98 L 74 110 L 90 114 C 96 116 94 120 88 120 L 40 120 C 34 120 32 116 38 114 L 54 110 L 54 98 C 34 96 14 86 12 62 Z"
    glass_wall(g, cup, "glassw", 0.45, hem=False, bbox=(12, 62, 116, 120))
    I(g, cup, "#7F93DE", w=2.2, op=0.75)
    I(g, "M 24 70 C 28 80 36 86 46 90", "#FFFFFF", w=3, op=0.85)


@sym("1f369", "doughnut: a golden ring doughnut at a tilt with a thick pink frosting layer with a wavy edge, scattered with multicoloured sprinkles around a shaded open central hole")
def _(g):
    # True transparent hole (eo=True) across cake and frosting, with the tilted inner cake wall shaded at the top of the opening
    hole_open = ell(64, 67, 16.5, 9.8)
    hole_top = ell(64, 62, 19.5, 12.2)
    P(g, Shape().fill(ell(64, 72, 54, 40) + " " + hole_open, eo=True), "toast", sh=False, bbox=(10, 32, 118, 112), gloss=False, crown=0.25)
    top_dough = Shape().fill(ell(64, 62, 54, 40) + " " + hole_open, eo=True)
    P(g, top_dough, "crust", sh=False, bbox=(10, 22, 118, 102), gloss=False, crown=0.55)
    # Soft caramel inner-wall shading visible inside the upper rim of the hole
    inner_wall = Shape().fill(hole_top + " " + hole_open, eo=True)
    I(g, inner_wall, "#854434", op=0.38)
    fr = "M 18 62 C 18 38 40 26 64 26 C 88 26 110 38 110 62 C 110 78 98 90 82 92 C 76 98 66 96 64 90 C 56 96 46 96 44 90 C 28 88 18 76 18 62 Z"
    P(g, Shape().fill(fr + " " + hole_top, eo=True), "pinkcake", sh=True, bbox=(18, 26, 110, 96), gloss=True, crown=0.75)
    sprinkles(g, [(34, 56), (46, 39), (62, 34), (80, 36), (94, 46), (98, 64), (88, 78), (66, 84), (42, 80), (30, 68), (82, 49), (41, 48)])


@sym("1f36a", "cookie: a round golden-baked chocolate chip cookie at a tilt with a finely pitted top, dark chocolate chunks and a big two-scalloped bite taken out of the upper right")
def _(g):
    import random
    rnd = random.Random(36)
    # bite: two circles cut from BOTH the wall and the top.  Ray-cast from the centre, so the bite edge stays clean.
    def bitten(dy):
        radii = []
        for k in range(240):
            c, s = math.cos(math.radians(k * 1.5)), math.sin(math.radians(k * 1.5))
            r = 1 / math.hypot(c / 54, s / 38)
            for bx, by, br in ((21, -37, 18), (46, -18, 21)):
                b = bx * c + by * s
                q = b * b - (bx * bx + by * by - br * br)
                if q > 0 and b > 0:
                    r = min(r, b - math.sqrt(q))
            radii.append(r)
        smooth = [sum(radii[(k + j) % 240] for j in range(-1, 2)) / 3 for k in range(240)]
        return poly_d([(64 + r * math.cos(math.radians(k * 1.5)), 64 + dy + r * math.sin(math.radians(k * 1.5))) for k, r in enumerate(smooth)])
    wall = Shape()
    for dy in (12, 11, 10, 9, 8, 7, 6, 5, 4, 3, 2, 1):   # the wall is the top swept downward, so the bite cuts through the full thickness
        wall.fill(bitten(dy))
    xm, ym = max((tuple(map(float, q.split())) for q in bitten(0)[2:-2].split(" L ")))
    wall.fill(poly_d([(xm, ym), (xm, ym + 12), (xm - 10, ym + 12), (xm - 10, ym)]))
    P(g, wall, "toast", sh=True, bbox=(10, 38, 118, 114), gloss=False, crown=0.3)
    top = bitten(0)
    P(g, top, "crust", sh=False, bbox=(10, 26, 118, 102), gloss=False, crown=0.8)
    chips = ((36, 46), (60, 44), (74, 66), (46, 80), (70, 88), (96, 82), (25, 68), (52, 62))
    pits = Shape()
    for i in range(1, 60):
        k, a = math.sqrt(i / 60) * 0.9, math.radians(i * 137.5)
        x, y = 64 + 54 * k * math.cos(a), 64 + 38 * k * math.sin(a)
        if all(math.hypot(x - cx, y - cy) > 9.5 for cx, cy in chips) and math.hypot(x - 85, y - 27) > 22 and math.hypot(x - 110, y - 46) > 25:
            pits = pits + Shape().fill(ell(x, y, 1.1 + i % 3 * 0.35, 0.8 + i % 3 * 0.25))
    I(g, pits, "#A8552E", op=0.4)
    for x, y in chips:
        pts = [(x + rnd.uniform(4, 7) * math.cos(math.radians(k * 72 + rnd.uniform(-15, 15))), y + rnd.uniform(3.5, 6) * math.sin(math.radians(k * 72 + rnd.uniform(-15, 15)))) for k in range(5)]
        P(g, rpoly(pts, 1.8), "choc", sh=True, bbox=(x - 8, y - 7, x + 8, y + 7), gloss=False, crown=0.9)


@sym("1f382", "birthday cake: a two-tier pink and cream cake with frosting drips, three striped candles with glowing flames and sprinkles, on a pale plate")
def _(g):
    P(g, ell(64, 112, 56, 9), "ceramic", hem=True, sh=True, bbox=(8, 103, 120, 121), gloss=False, crown=0.8)
    P(g, rr(12, 72, 104, 40, 12), "sponge", sh=True, shadow=PAPER_SHADE, bbox=(12, 72, 116, 112), gloss=True, crown=0.7)
    P(g, "M 12 84 C 12 77 17 72 24 72 L 104 72 C 111 72 116 77 116 84 C 116 92 108 94 104 90 C 100 98 90 98 88 90 C 84 98 72 98 70 90 C 66 98 54 98 52 90 C 48 98 36 98 34 90 C 30 96 20 96 18 90 C 14 92 12 90 12 84 Z", "pinkcake", sh=True, bbox=(12, 72, 116, 98), gloss=True, crown=0.8)
    P(g, rr(30, 44, 68, 32, 11), "sponge", sh=True, bbox=(30, 44, 98, 76), gloss=True, crown=0.7)
    P(g, "M 30 56 C 30 49 35 44 41 44 L 87 44 C 93 44 98 49 98 56 C 98 64 92 64 90 60 C 86 68 76 68 74 60 C 70 68 58 68 56 60 C 52 68 42 68 40 60 C 36 64 30 62 30 56 Z", "choc", sh=True, bbox=(30, 44, 98, 68), gloss=True, crown=0.8)
    for x, rp in ((46, "teal"), (64, "yellow"), (82, "pink")):
        I(g, f"M {x} 26 L {x} 18", "#6E2E2A", w=2.6)
        candle = rr(x - 3.5, 25, 7, 21, 2)
        P(g, candle, rp, sh=True, shadow=RAMPS["choc"]["deep"], bbox=(x - 3.5, 25, x + 3.5, 46), gloss=False)
        for y in (30, 37, 44):
            I(g, f"M {x - 6} {y + 2.6} L {x + 6} {y - 2.6}", "#FFFFFF", w=2.2, op=0.6, clip=candle)
        glow(g, x, 16, 11, "#FFB326", 0.5)
        P(g, "M {} 21 C {} 19 {} 12 {} 4 C {} 12 {} 19 {} 21 Z".format(x, x - 6, x - 4, x, x + 4, x + 6, x), "fire", sh=False, flat=True)
    sprinkles(g, [(24, 104), (44, 106), (66, 104), (88, 106), (104, 102), (40, 64), (88, 56), (62, 58)])


@sym("1f370", "shortcake: a slice of strawberry shortcake at a tilt with golden sponge layers separated by thick white whipped cream, a lit cream top plane and a red strawberry with a green leaf on top")
def _(g):
    # wedge in 3/4: tip at left-front, back arc at the right; side face shows the layers
    H = 40
    tip, bl, br = (10, 74), (74, 38), (118, 54)          # top-face corners (bl/br on the back arc)
    # only the bottom corners are rounded; the top ones meet the cream plane
    sideface = "M 10 74 L 118 54 L 118 91.6 Q 118 94 115.5 94.5 L 12.8 113.5 Q 10 114 10 111.2 Z"
    P(g, sideface, "sponge", sh=True, bbox=(10, 54, 118, 118), gloss=False, crown=0.5)
    # cream layers on the side face, with halved strawberries showing in the middle layer
    def band(t0, t1):
        y0a, y0b = tip[1] + H * t0, br[1] + H * t0
        y1a, y1b = tip[1] + H * t1, br[1] + H * t1
        return f"M {tip[0]} {f(y0a)} L {br[0]} {f(y0b)} L {br[0]} {f(y1b)} L {tip[0]} {f(y1a)} Z"
    I(g, band(0.0, 0.14), "#E2E0F4", clip=sideface)
    I(g, band(0.44, 0.62), "#E2E0F4", clip=sideface)
    slope = math.degrees(math.atan2(br[1] - tip[1], br[0] - tip[0]))
    on_side = lambda x, t: tip[1] + (br[1] - tip[1]) * (x - tip[0]) / (br[0] - tip[0]) + H * t
    # open crumb of the two sponge layers
    pores = Shape()
    for k in range(17):
        for t0, t1, dx in ((.21, .37, 0), (.70, .92, 3)):
            x = 15 + k * 6.1 + dx
            if x < 114:
                pores = pores + Shape().fill(ell(x, on_side(x, t0 + (t1 - t0) * (k * 0.618 % 1)), 0.9 + k % 3 * 0.3, 0.7 + k % 3 * 0.2))
    I(g, pores, "#C88A50", op=0.38)
    # berry halves stand on the lower sponge, tilted with the layers
    for k in range(4):
        x = 28 + k * 24
        y = on_side(x, 0.62)
        g.xf = R(slope, x, y)
        P(g, Shape().fill(f"M {x - 7} {f(y)} C {x - 7} {f(y - 10)} {x + 7} {f(y - 10)} {x + 7} {f(y)} Z"), "strawb", sh=False, bbox=(x - 7, y - 10, x + 7, y), gloss=False, flat=True)
        I(g, Shape().fill(ell(x, y - 3, 2.4, 2.7)), "#FFC0C8", op=0.8)
        g.xf = None
    # cream top face (triangle with rounded back edge)
    topf = f"M {tip[0]} {tip[1]} L {bl[0]} {bl[1]} C {bl[0] + 20} {bl[1] - 2} {br[0] - 6} {br[1] - 10} {br[0]} {br[1]} Z"
    P(g, topf, "white", hem=True, sh=False, bbox=(10, 36, 118, 74), gloss=False, crown=0.9)
    # strawberry + cream dollop on top
    P(g, "M 65 49 C 65 41 73 34 82 34 C 91 34 99 41 99 49 C 99 58 65 58 65 49 Z", "white", hem=True, sh=True, bbox=(65, 34, 99, 56), gloss=False, crown=0.9)
    ball(g, 82, 26, 13, "strawb", crown=0.7, shadow=PAPER_SHADE)
    for i in range(5):
        g.xf = R(-90 + i * 72, 82, 15)
        P(g, leaf_d(82, 15, 82, 5, 4), "leaf", sh=False, flat=True, bbox=(76, 5, 88, 15))
        g.xf = None
    seeds(g, [(76, 24), (86, 26), (80, 32), (88, 34), (74, 32)], "#FFE866", 1.1, 1.7)


@sym("1f9c1", "cupcake: a teal pleated paper liner holding a tall pink frosting swirl in three stacked curls with sprinkles and a red cherry on top")
def _(g):
    liner = rpoly([(24, 68), (104, 68), (94, 118), (34, 118)], 5)
    P(g, liner, "teal", sh=True, bbox=(24, 68, 104, 118), gloss=False, crown=0.6)
    for k in range(7):
        x0 = 30 + k * 11.6
        x1 = 38 + k * 8.6
        I(g, f"M {f(x0)} 72 L {f(x1)} 120", "#C4FFFF", w=2.2, op=0.55, clip=liner)
    # piped ridges: a few faint grooves rise from each curl's lower edge, all sweeping right, and die out below the next seam
    for cy, rx, ry, xs, rise in ((68, 40, 14, (30, 63, 92.5), 12), (50, 31, 13, (39, 61, 82), 10), (34, 22, 12, (55, 79), 8)):
        tier = ell(64, cy, rx, ry)
        P(g, tier, "strawice", sh=True, bbox=(64 - rx, cy - ry, 64 + rx, cy + ry), gloss=True, crown=0.9)
        gr = Shape()
        for x in xs:
            y = cy + ry * math.sqrt(1 - ((x - 64) / rx) ** 2) + 1.5
            gr = gr + Shape().fill(taper_d((x, y), (x + 2.2, y - rise * .3), (x + 3.8, y - rise * .65), (x + 4.4, y - rise), 3, .3))
        soft(g, gr, "#C94A86", 0.34, 0.8, clip=tier)
    ball(g, 64, 20, 9, "tomato", crown=0.6)
    I(g, "M 64 12 C 66 8 70 6 74 6", "#2F7A55", w=2.4)
    sprinkles(g, [(44, 62), (56, 70), (78, 66), (88, 72), (52, 48), (74, 44), (66, 32), (40, 74)])


@sym("1f967", "pie: a round pie in a silver tin seen at a tilt with a scalloped golden crust rim, a woven lattice of pastry strips and bright red berry filling showing through the gaps")
def _(g):
    # tin dish wall + rim
    P(g, "M 10 70 L 18 96 C 22 108 106 108 110 96 L 118 70 Z", "tin", sh=True, bbox=(10, 70, 118, 108), gloss=False, crown=0.4)
    # crimped crust rim: many small fluted bumps around the top ellipse
    rim = []
    for k in range(48):
        a_ = math.radians(k * 7.5)
        rr_ = 1 + (0.05 if k % 2 else 0)
        rim.append((64 + 54 * rr_ * math.cos(a_), 68 + 30 * rr_ * math.sin(a_)))
    P(g, catmull(rim, closed=True), "crust", sh=False, bbox=(8, 36, 120, 100), gloss=False, crown=0.8)
    crimp = Shape()
    for k in range(24):
        a_ = math.radians(k * 15 + 7.5)
        x0, y0 = 64 + 47 * math.cos(a_), 68 + 25 * math.sin(a_)
        x1, y1 = 64 + 55 * math.cos(a_), 68 + 31 * math.sin(a_)
        crimp = crimp + Shape().stroke(f"M {f(x0)} {f(y0)} L {f(x1)} {f(y1)}", 1.4)
    I(g, crimp, "#B8683E", op=0.55)
    # berry filling with a woven lattice (over/under alternates at each crossing)
    inner = ell(64, 68, 42, 23)
    P(g, inner, "berryfill", sh=False, bbox=(22, 45, 106, 91), gloss=True, crown=0.7)
    dk = Shape(); lt = Shape()
    for k in range(-3, 4):
        x = 64 + k * 16
        dk = dk + Shape().stroke(f"M {x - 12} 42 L {x + 12} 94", 8)
    for k in range(-3, 4):
        x = 64 + k * 16
        lt = lt + Shape().stroke(f"M {x + 12} 42 L {x - 12} 94", 8)
    I(g, dk, "#D99548", clip=inner)
    I(g, lt, "#EBA955", clip=inner)
    # weave: along the middle row the darker strips cross on top; a thin shade marks the edge of whichever strip is over
    n = math.hypot(24, 52)
    ax, ay = 24 / n, 52 / n
    h = 4 / (2 * ax * ay)
    over, edge = Shape(), Shape()
    for row in (-1, 0, 1):
        for k in range(-3, 4):
            x, y = 64 + 16 * k + (8 if row else 0), 68 + row * 52 / 3
            c = lambda u, v: (x + h * ax * (u - v), y + h * ay * (u + v))   # u runs along the darker strip, v along the lighter one
            if row == 0:
                over = over + Shape().fill(poly_d([c(1, 1), c(1, -1), c(-1, -1), c(-1, 1)]))
            for e in (-1, 1):
                (x0, y0), (x1, y1) = (c(-1, e), c(1, e)) if row == 0 else (c(e, -1), c(e, 1))
                edge = edge + Shape().stroke(f"M {f(x0)} {f(y0)} L {f(x1)} {f(y1)}", 1.1)
    I(g, over, "#D99548", clip=inner)
    I(g, edge, "#A8552E", op=0.5, clip=inner)


@sym("1f36b", "chocolate bar: a tilted milk chocolate bar of raised squares with its lower half still in a red banded wrapper, the torn edge of the silver foil showing above it")
def _(g):
    g.xf = mm(S(.82, .82, 64, 64), R(-24, 64, 64))
    P(g, rr(26, 8, 76, 112, 8), "choc", sh=True, bbox=(26, 8, 102, 120), gloss=False, crown=0.3)
    for j in range(4):
        for i in range(3):
            x, y = 30 + i * 24, 12 + j * 22
            I(g, rr(x + .4, y + 1.2, 20.6, 18.4, 4), "#3A1A28", op=0.4)   # moulded groove on the side away from the light
            P(g, rr(x, y, 20, 18, 4), "choc", sh=False, bbox=(x, y, x + 20, y + 18), gloss=False, crown=0.9)
    # torn foil edge, creased from each notch down to the paper
    torn = " ".join(f"L {22 + 7 * k} {83 if k % 2 == 0 else 78}" for k in range(1, 13))
    P(g, f"M 22 83 {torn} L 106 118 C 106 122 102 124 98 124 L 30 124 C 26 124 22 122 22 118 Z", "silver", sh=True, bbox=(22, 78, 106, 124), gloss=False, crown=0.7)
    for k in range(2, 12, 2):
        I(g, f"M {22 + 7 * k} 83 L {22 + 7 * k + (3 if k % 4 == 2 else -3)} 92", "#7E8CC0", w=1.4, op=0.5)
    paper = "M 22 90 L 106 90 L 106 118 C 106 122 102 124 98 124 L 30 124 C 26 124 22 122 22 118 Z"
    P(g, paper, "lacquer", sh=False, bbox=(22, 90, 106, 124), gloss=True, crown=0.7)
    I(g, "M 20 102 L 108 102", "#FFD4C0", w=3.2, op=0.8, clip=paper)
    g.xf = None


@sym("1f36c", "candy: a round pink swirl candy with its pink wrapper twisted into two pleated, fanned ends, tilted diagonally")
def _(g):
    g.xf = mm(S(.82, .82, 64, 64), R(-30, 64, 64))
    for sd in (-1, 1):
        # pinched neck, then a pleated fan with a rounded ruffled edge (concave scallops with points read as bat wings)
        P(g, rr(64 + sd * 34 - 5, 58, 10, 12, 4), "wrap1", sh=True, bbox=(0, 56, 128, 72), gloss=False, crown=0.6)
        X = lambda v: 64 + sd * v
        fan = (f"M {X(35)} 61 L {X(53)} 35 C {X(57)} 28 {X(67)} 32 {X(64)} 42 C {X(71)} 44 {X(71)} 52 {X(66)} 55 C {X(72)} 59 {X(72)} 69 {X(66)} 73 "
               f"C {X(71)} 76 {X(71)} 84 {X(64)} 86 C {X(67)} 96 {X(57)} 100 {X(53)} 93 L {X(35)} 67 Z")
        P(g, fan, "wrap1", sh=True, bbox=(0, 26, 128, 102), gloss=False, crown=0.6)
        I(g, f"M {X(40)} 62 L {X(60)} 43 M {X(40)} 64 L {X(62)} 55 M {X(40)} 64 L {X(62)} 73 M {X(40)} 66 L {X(60)} 85", "#9C1E63", w=1.4, op=0.45)
    ball(g, 64, 64, 32, "pinkcake", crown=0.8, gloss=False)
    # pinwheel swirl: six curved wedges radiating from the centre
    sw = Shape()
    for k in range(6):
        a0 = k * 60
        pts = [(64, 64)] + [(64 + r * math.cos(math.radians(a0 + r * 1.8)), 64 + r * math.sin(math.radians(a0 + r * 1.8))) for r in range(4, 41, 4)]
        pts2 = [(64 + r * math.cos(math.radians(a0 + 26 + r * 1.8)), 64 + r * math.sin(math.radians(a0 + 26 + r * 1.8))) for r in range(40, 3, -4)]
        sw = sw + Shape().fill(catmull(pts + pts2, closed=True))
    I(g, sw, "#FF4E8E", op=0.85, clip=circ(64, 64, 32))
    g.xf = None


@sym("1f36d", "lollipop: a round pink and white spiral lollipop on a white stick tilted diagonally, with a blue ribbon bow tied below the candy")
def _(g):
    g.xf = R(28, 64, 64)
    P(g, rr(61, 56, 7, 68, 3.5), "white", hem=True, sh=True, bbox=(61, 56, 68, 124), gloss=False)
    ball(g, 64, 44, 36, "pinkcake", crown=0.7, gloss=False)
    # the outer end thins to a point well inside the disc; run through the rim, it leaves dark slivers along the edge
    def swirl(w, t1, t2):
        at = lambda t, k=0: (64 + (2 + t * 2.85 + k) * math.cos(t * 1.2), 44 + (2 + t * 2.85 + k) * math.sin(t * 1.2))
        tail = [(t1 + (t2 - t1) * i / 40, w / 2 * (1 - i / 40) ** .8) for i in range(41)]
        return (Shape().stroke(catmull([at(t1 * i / 90) for i in range(91)]), w)
                + Shape().fill(poly_d([at(t, k) for t, k in tail] + [at(t, -k) for t, k in tail[-2::-1]])))
    # opacity on the group: turn and tail overlap, and separate alphas would show the joint
    for name, w, t2, col, op in (("swirl", 6.4, 10.7, "#FF3F8A", 0.9), ("swirl-core", 2, 10.2, "#FFFFFF", 0.6)):
        g.layer(name, f'<g opacity="{op}">{swirl(w, 9.4, t2).tf(g.xf).render(col)}</g>')
    P(g, rpoly([(64, 82), (44, 74), (44, 94)], 3), "blue", sh=True, flat=True)
    P(g, rpoly([(64, 82), (84, 74), (84, 94)], 3), "blue", sh=True, flat=True)
    P(g, circ(64, 83, 6), "blue", sh=False, flat=True)
    g.xf = None


@sym("1f36e", "custard: a golden vanilla flan pudding with a dark caramel cap dripping down its sides, a red cherry on top, resting on a pale plate")
def _(g):
    P(g, ell(64, 108, 56, 11), "ceramic", hem=True, sh=True, bbox=(8, 97, 120, 119), gloss=False, crown=0.8)
    # truncated cone (narrow flat top, wider base) with a flat caramel top running down in drips
    body = "M 34 50 L 94 50 L 106 104 C 106 112 22 112 22 104 Z"
    P(g, body, "pudding", sh=True, shadow=PAPER_SHADE, bbox=(22, 44, 106, 112), gloss=False, crown=0.8)
    car = "M 34 50 L 94 50 L 97 62 C 96 70 92 70 91 64 C 89 76 83 78 82 66 C 79 72 75 72 73 66 C 70 78 60 78 58 66 C 54 72 48 72 46 66 C 43 80 35 80 34 68 C 32 70 31 66 31 62 Z"
    P(g, car, "caramel", sh=True, bbox=(31, 44, 97, 80), gloss=True, crown=0.8)
    P(g, ell(64, 50, 30, 7), "caramel", sh=False, bbox=(34, 43, 94, 57), gloss=False, crown=0.95)
    ball(g, 64, 40, 9, "tomato", crown=0.6)
    I(g, "M 64 33 C 66 28 70 26 76 27", "#2F7A55", w=2.4)


@sym("1f36f", "honey pot: a round brown clay honey pot brim-full of golden honey that pours over the rim in long thick drips and pools at the foot, with the handle of a wooden dipper standing in it")
def _(g):
    P(g, "M 14 112 C 12 104 28 100 46 102 C 60 98 78 99 88 102 C 106 100 118 105 115 113 C 112 121 92 120 78 119 C 58 122 38 121 28 120 C 20 120 15 118 14 112 Z", "honey", sh=False, bbox=(12, 98, 118, 122), gloss=False, crown=0.6)
    pot = "M 26 40 C 8 52 6 90 26 110 C 32 116 40 117 50 117 L 78 117 C 88 117 96 116 102 110 C 122 90 120 52 102 40 Z"
    P(g, pot, "brown", bbox=(10, 40, 118, 117), gloss=False, crown=0.7)
    P(g, rr(20, 28, 88, 17, 8), "brown", bbox=(20, 28, 108, 45), gloss=False, crown=0.8)
    flow = ("M 24 32 C 22 22 42 18 64 18 C 86 18 106 22 104 32 C 106 40 104 52 104 60 C 104 69 93 69 93 60 C 93 52 90 49 86 50 C 82 51 82 60 82 74 L 82 90 C 82 100 68 100 68 90 L 68 70 "
            "C 68 60 64 57 60 60 C 57 62 58 70 58 76 C 58 84 47 84 47 76 L 47 60 C 47 53 43 51 40 54 C 37 57 38 78 38 98 C 38 107 26 107 26 98 L 25 52 C 24 44 25 38 24 32 Z")
    P(g, flow, "honey", bbox=(22, 18, 106, 108), gloss=False, crown=0.9)
    P(g, ell(64, 27, 35, 6.4), "honey", sh=False, bbox=(29, 10, 99, 34), gloss=False, crown=0.9)
    # the dipper goes in through the surface: dimple, stick cut off at the honey line
    I(g, ell(71, 27.5, 10, 3.4), "#B85A14", op=0.7)
    L(g, "M 92 6 L 71 28", 6.4, "wood", sh=False, flat=False, clip="M 0 0 L 128 0 L 128 27 Q 71 32 0 27 Z")
