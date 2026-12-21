"""Sweets and desserts (14)."""
from food.kit import *
from reg import sym

RAMPS["softserve"] = dict(highlight="#FFFFFF", core="#FFFCF4", falloff="#F2EADC", deep="#C8B8C8", bounce="#F0D8E0")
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
    for k in range(-3, 4):
        x = 64 + k * 14
        I(g, f"M {x - 30} {top - 6} L {x + 30 - 60 * 0 + (64 - x) * 0.0 + 30} {top + 66}", "#A8683E", w=1.8, op=0.0)
    for k in range(-4, 5):
        x = 64 + k * 14
        I(g, f"M {x - 14} {top - 2} L {x + 14} {top + 56}", "#B8683E", w=1.8, op=0.55, clip=d)
        I(g, f"M {x + 14} {top - 2} L {x - 14} {top + 56}", "#B8683E", w=1.8, op=0.55, clip=d)


@sym("1f366", "soft ice cream: a tall swirl of creamy vanilla soft-serve in four stacked tapering curls with a curled tip, sitting in a golden waffle cone with a crosshatch pattern")
def _(g):
    cone(g, 72, 124, 26)
    # spiral soft-serve: tapering tiers, each tilted alternately so the swirl climbs diagonally
    for cy, rx, ry, rot in ((62, 34, 12, -6), (46, 27, 11, 6), (32, 19, 10, -6)):
        tier = Shape().fill(ell(64, cy, rx, ry)).tf(R(rot, 64, cy))
        P(g, tier, "softserve", hem="#B8B4D8", sh=True, bbox=(64 - rx, cy - ry - 3, 64 + rx, cy + ry + 3), gloss=False, crown=0.9)
        I(g, Shape().stroke(arc(64, cy + 2, rx * 0.86, 20, 160, ry=ry * 0.7), 1.8).tf(R(rot, 64, cy)), "#C8B8D8", op=0.6)
    P(g, "M 54 26 C 52 14 64 6 78 12 C 72 12 66 16 70 24 Z", "softserve", hem="#B8B4D8", sh=True, bbox=(52, 6, 78, 26), gloss=False, crown=0.8)
    I(g, "M 38 58 C 44 52 52 50 60 50", "#FFFFFF", w=2.6, op=0.85)


@sym("1f367", "shaved ice: a mound of white shaved ice in a glass dish on a short stem, drizzled with ribbons of pink, blue and yellow syrup, with a red spoon stuck in the side")
def _(g):
    import random
    rnd = random.Random(367)
    dome = "M 14 74 C 14 26 44 12 64 12 C 84 12 114 26 114 74 Z"
    P(g, dome, "snowice", hem="#9CA8D6", sh=True, bbox=(14, 12, 114, 74), gloss=False, crown=0.8)
    # syrups soaked in from the top: strawberry cap on the left, blue on the right, with drips
    pink = "M 22 46 C 26 24 46 12 64 12 C 66 26 62 34 54 36 C 50 44 46 52 42 52 C 38 52 38 44 34 46 C 30 54 26 58 22 46 Z"
    blue = "M 64 12 C 82 12 102 24 106 44 C 102 50 98 46 96 42 C 94 52 88 56 86 48 C 82 40 76 38 70 36 C 64 32 62 24 64 12 Z"
    I(g, pink, "#FF6EA6", op=0.8, clip=dome)
    I(g, blue, "#3DBBFF", op=0.75, clip=dome)
    # icy granular texture
    gr = Shape()
    for _ in range(60):
        x, y = rnd.uniform(18, 110), rnd.uniform(16, 72)
        gr.disc(x, y, rnd.uniform(0.8, 1.6))
    I(g, gr, "#FFFFFF", op=0.8, clip=dome)
    I(g, "M 22 66 C 26 40 40 26 54 22", "#FFFFFF", w=3, op=0.7, clip=dome)
    # small red spoon stuck in at the upper right
    L(g, "M 88 36 L 112 12", 4, "tomato", sh=True, flat=False)
    P(g, Shape().fill(ell(86, 38, 6, 4.2)).tf(R(-45, 86, 38)), "tomato", sh=False, bbox=(80, 32, 92, 44), gloss=True)
    dish = "M 8 70 L 120 70 C 118 88 96 94 76 96 L 76 110 L 92 114 C 96 116 94 120 88 120 L 40 120 C 34 120 32 116 36 114 L 52 110 L 52 96 C 32 94 10 88 8 70 Z"
    glass_wall(g, dish, "glassw", 0.45, hem=False, bbox=(8, 70, 120, 120))
    I(g, dish, "#8FA6E8", w=1.9, op=0.55)
    I(g, "M 20 76 C 24 84 34 88 44 90", "#FFFFFF", w=3, op=0.85)


@sym("1f368", "ice cream: a clear glass sundae dish on a short stem holding three scoops of strawberry pink, mint green and chocolate brown with a red cherry on top and a wafer stick")
def _(g):
    P(g, rpoly([(80, 8), (92, 6), (110, 52), (98, 56)], 2), "naan", sh=True, bbox=(80, 6, 110, 56), gloss=False)
    for k in range(4):
        I(g, f"M {86 + k * 5} {12 + k * 10} L {98 + k * 5 - 4} {10 + k * 10 + 4}", "#B8683E", w=1.6, op=0.5)
    def scoop(cx, cy, r, ramp):
        # matte scoop with a ruffled lower lip (scooper ridge)
        pts = []
        for k in range(28):
            a_ = math.radians(k * 360 / 28)
            rr_ = r + (2.2 if (k % 2 and math.sin(a_) > 0.3) else 0)
            pts.append((cx + rr_ * math.cos(a_), cy + rr_ * math.sin(a_)))
        sc = catmull(pts, closed=True)
        P(g, sc, ramp, sh=True, bbox=(cx - r - 2, cy - r - 2, cx + r + 2, cy + r + 2), gloss=False, crown=0.7)
    scoop(34, 58, 22, "choc")
    scoop(90, 58, 22, "mint")
    scoop(62, 44, 26, "strawice")
    I(g, "M 44 34 C 50 26 60 22 70 22", "#FFFFFF", w=3.2, op=0.85)
    ball(g, 62, 18, 8, "tomato", crown=0.6)
    I(g, "M 64 11 C 66 6 70 4 74 5", "#2F7A55", w=2.4)
    spec(g, 59, 14, 2.6, 1.4, -30, 0.9)
    glass_wall(g, "M 12 62 L 116 62 C 114 86 94 96 74 98 L 74 110 L 90 114 C 96 116 94 120 88 120 L 40 120 C 34 120 32 116 38 114 L 54 110 L 54 98 C 34 96 14 86 12 62 Z", "glassw", 0.6, bbox=(12, 62, 116, 120))
    I(g, "M 24 70 C 28 80 36 86 46 90", "#FFFFFF", w=3, op=0.85)


@sym("1f369", "doughnut: a golden ring doughnut at a tilt with a thick glossy pink frosting layer with a wavy edge, scattered with multicoloured sprinkles around a shaded open central hole")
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
    sprinkles(g, [(34, 56), (46, 39), (62, 34), (80, 36), (94, 46), (98, 64), (88, 78), (66, 84), (42, 80), (30, 68), (82, 49), (46, 51)])
    I(g, "M 26 54 C 30 44 40 36 52 32", "#FFFFFF", w=3.2, op=0.8)


@sym("1f36a", "cookie: a round golden-baked chocolate chip cookie at a tilt with a slightly bumpy edge, dark chocolate chunks and a bite taken out of the upper right")
def _(g):
    import random
    rnd = random.Random(36)
    # bite: three overlapping circles cut from BOTH the wall and the top (consistent silhouette)
    def bitten(dy):
        pts = []
        for k in range(48):
            a_ = math.radians(k * 7.5)
            x, y = 64 + 54 * math.cos(a_), 64 + dy + 38 * math.sin(a_)
            for bx, by, br in ((112, 36 + dy, 14), (118, 54 + dy, 12), (104, 26 + dy, 10)):
                d = math.hypot(x - bx, y - by)
                if d < br:
                    x, y = bx + (x - bx) * br / d, by + (y - by) * br / d
            pts.append((x, y))
        return catmull(pts, closed=True)
    P(g, bitten(12), "toast", sh=True, bbox=(10, 38, 118, 114), gloss=False, crown=0.3)
    top = bitten(0)
    P(g, top, "crust", sh=False, bbox=(10, 26, 118, 102), gloss=False, crown=0.8)
    cr = Shape()
    for _ in range(9):
        x, y = rnd.uniform(24, 96), rnd.uniform(36, 92)
        cr = cr + Shape().stroke(f"M {f(x)} {f(y)} l {f(rnd.uniform(-7, 7))} {f(rnd.uniform(-3, 3))} l {f(rnd.uniform(-5, 5))} {f(rnd.uniform(2, 4))}", 1.2)
    I(g, cr, "#A8683E", op=0.45, clip=top)
    for x, y in ((36, 52), (62, 40), (82, 62), (46, 78), (70, 86), (96, 76), (26, 72), (58, 62)):
        pts = [(x + rnd.uniform(4, 7) * math.cos(math.radians(k * 72 + rnd.uniform(-15, 15))), y + rnd.uniform(3.5, 6) * math.sin(math.radians(k * 72 + rnd.uniform(-15, 15)))) for k in range(5)]
        P(g, rpoly(pts, 1.8), "choc", sh=True, bbox=(x - 8, y - 7, x + 8, y + 7), gloss=False, crown=0.9)
    I(g, "M 22 56 C 26 44 36 36 48 32", "#FFF4CC", w=3, op=0.7, clip=top)


@sym("1f382", "birthday cake: a two-tier pink and cream cake with glossy frosting drips, three striped candles with glowing flames and sprinkles, on a pale plate")
def _(g):
    P(g, ell(64, 112, 56, 9), "ceramic", hem=True, sh=True, bbox=(8, 103, 120, 121), gloss=False, crown=0.8)
    P(g, rr(12, 72, 104, 40, 12), "sponge", sh=True, bbox=(12, 72, 116, 112), gloss=True, crown=0.7)
    P(g, "M 12 84 C 12 74 20 72 28 72 L 100 72 C 108 72 116 74 116 84 C 116 92 108 94 104 90 C 100 98 90 98 88 90 C 84 98 72 98 70 90 C 66 98 54 98 52 90 C 48 98 36 98 34 90 C 30 96 20 96 18 90 C 14 92 12 90 12 84 Z", "pinkcake", sh=True, bbox=(12, 72, 116, 98), gloss=True, crown=0.8)
    P(g, rr(30, 44, 68, 32, 11), "sponge", sh=True, bbox=(30, 44, 98, 76), gloss=True, crown=0.7)
    P(g, "M 30 56 C 30 46 38 44 44 44 L 84 44 C 92 44 98 46 98 56 C 98 64 92 64 90 60 C 86 68 76 68 74 60 C 70 68 58 68 56 60 C 52 68 42 68 40 60 C 36 64 30 62 30 56 Z", "choc", sh=True, bbox=(30, 44, 98, 68), gloss=True, crown=0.8)
    for x, rp in ((46, "teal"), (64, "yellow"), (82, "pink")):
        P(g, rr(x - 3.5, 24, 7, 22, 2), rp, sh=True, bbox=(x - 3.5, 24, x + 3.5, 46), gloss=False)
        glow(g, x, 16, 11, "#FFB326", 0.5)
        P(g, "M {} 22 C {} 14 {} 10 {} 4 C {} 10 {} 14 {} 22 Z".format(x, x - 5, x - 3, x, x + 3, x + 5, x), "fire", sh=False, flat=True)
    sprinkles(g, [(24, 104), (44, 106), (66, 104), (88, 106), (104, 102), (40, 64), (88, 56), (62, 58)])


@sym("1f370", "shortcake: a slice of strawberry shortcake at a tilt with golden sponge layers separated by thick white whipped cream, a lit cream top plane and a glossy red strawberry with a green leaf on top")
def _(g):
    # wedge in 3/4: tip at left-front, back arc at the right; side face shows the layers
    H = 40
    tip, bl, br = (10, 74), (74, 38), (118, 54)          # top-face corners (bl/br on the back arc)
    side = [(tip[0], tip[1]), (br[0], br[1]), (br[0], br[1] + H), (tip[0], tip[1] + H)]
    sideface = rpoly(side, 3)
    P(g, sideface, "sponge", sh=True, bbox=(10, 54, 118, 118), gloss=False, crown=0.5)
    # cream layers on the side face, with halved strawberries showing in the middle layer
    def band(t0, t1):
        y0a, y0b = tip[1] + H * t0, br[1] + H * t0
        y1a, y1b = tip[1] + H * t1, br[1] + H * t1
        return f"M {tip[0]} {f(y0a)} L {br[0]} {f(y0b)} L {br[0]} {f(y1b)} L {tip[0]} {f(y1a)} Z"
    I(g, band(0.0, 0.14), "#FFFFFF", clip=sideface)
    I(g, band(0.44, 0.62), "#FFFFFF", clip=sideface)
    for k in range(4):
        x = 28 + k * 24
        y = tip[1] + (br[1] - tip[1]) * (x - tip[0]) / (br[0] - tip[0]) + H * 0.53
        P(g, Shape().fill(f"M {x - 7} {f(y + 3)} C {x - 7} {f(y - 7)} {x + 7} {f(y - 7)} {x + 7} {f(y + 3)} Z"), "strawb", sh=False, bbox=(x - 7, y - 7, x + 7, y + 3), gloss=False, flat=True)
        I(g, Shape().fill(ell(x, y, 2.4, 3)), "#FFC0C8", op=0.8)
    # cream top face (triangle with rounded back edge)
    topf = f"M {tip[0]} {tip[1]} L {bl[0]} {bl[1]} C {bl[0] + 20} {bl[1] - 2} {br[0] - 6} {br[1] - 10} {br[0]} {br[1]} Z"
    P(g, topf, "white", hem=True, sh=False, bbox=(10, 36, 118, 74), gloss=False, crown=0.9)
    # strawberry + cream dollop on top
    P(g, Shape().disc(82, 46, 9).disc(76, 42, 6).disc(88, 42, 6), "white", hem=True, sh=True, bbox=(70, 34, 94, 55), gloss=False, crown=0.9)
    ball(g, 82, 26, 13, "strawb", crown=0.7)
    for i in range(5):
        g.xf = R(-90 + i * 72, 82, 15)
        P(g, leaf_d(82, 15, 82, 5, 4), "leaf", sh=False, flat=True, bbox=(76, 5, 88, 15))
        g.xf = None
    seeds(g, [(76, 24), (86, 26), (80, 32), (88, 34), (74, 32)], "#FFE866", 1.1, 1.7)
    spec(g, 76, 20, 3, 1.5, -30, 0.85)


@sym("1f9c1", "cupcake: a teal pleated paper liner holding a tall pink frosting swirl in three stacked curls with sprinkles and a glossy red cherry on top")
def _(g):
    P(g, rpoly([(24, 68), (104, 68), (94, 118), (34, 118)], 5), "teal", sh=True, bbox=(24, 68, 104, 118), gloss=False, crown=0.6)
    for k in range(7):
        x0 = 30 + k * 11.6
        x1 = 38 + k * 8.6
        I(g, f"M {f(x0)} 72 L {f(x1)} 116", "#C4FFFF", w=2.2, op=0.55)
    for cy, rx, ry in ((68, 40, 14), (50, 31, 13), (34, 22, 12)):
        P(g, ell(64, cy, rx, ry), "strawice", sh=True, bbox=(64 - rx, cy - ry, 64 + rx, cy + ry), gloss=True, crown=0.9)
        I(g, f"M {64 - rx + 6} {cy + 2} Q 64 {cy - 6} {64 + rx - 6} {cy + 2}", "#C94A86", w=1.8, op=0.4)
    ball(g, 64, 20, 9, "tomato", crown=0.6)
    spec(g, 61, 16, 2.6, 1.4, -30, 0.9)
    I(g, "M 64 12 C 66 8 70 6 74 6", "#2F7A55", w=2.4)
    sprinkles(g, [(44, 62), (56, 70), (78, 66), (88, 72), (52, 48), (74, 44), (66, 32), (40, 74)])


@sym("1f967", "pie: a round pie in a silver tin seen at a tilt with a scalloped golden crust rim, a crisscross lattice of pastry strips and bright red berry filling showing through the gaps")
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
    hl = Shape()
    for k in range(-3, 4):
        x = 64 + k * 16
        hl = hl + Shape().stroke(f"M {x + 10} 42 L {x - 14} 94", 1.6)
    I(g, hl, "#FFE3A8", op=0.7, clip=inner)
    I(g, "M 18 62 C 22 52 32 44 46 40", "#FFF4CC", w=2.6, op=0.65)


@sym("1f36b", "chocolate bar: a tilted milk chocolate bar of glossy raised squares with the lower half peeled out of a red wrapper with a silver foil lining")
def _(g):
    g.xf = mm(S(.82, .82, 64, 64), R(-24, 64, 64))
    P(g, rr(26, 8, 76, 112, 8), "choc", sh=True, bbox=(26, 8, 102, 120), gloss=False, crown=0.3)
    for j in range(4):
        for i in range(3):
            x, y = 30 + i * 24, 12 + j * 22
            P(g, rr(x, y, 20, 18, 4), "choc", sh=False, bbox=(x, y, x + 20, y + 18), gloss=False, crown=0.9)
            I(g, f"M {x + 3} {y + 4} L {x + 12} {y + 4}", "#E0A890", w=2, op=0.6)
    P(g, "M 22 78 L 106 78 L 106 118 C 106 122 102 124 98 124 L 30 124 C 26 124 22 122 22 118 Z", "silver", sh=True, bbox=(22, 78, 106, 124), gloss=False, crown=0.7)
    P(g, "M 22 90 L 106 90 L 106 118 C 106 122 102 124 98 124 L 30 124 C 26 124 22 122 22 118 Z", "lacquer", sh=False, bbox=(22, 90, 106, 124), gloss=True, crown=0.7)
    I(g, "M 22 78 L 36 90 L 50 78 L 64 90 L 78 78 L 92 90 L 106 78", "#FFFFFF", w=2.4, op=0.7)
    I(g, "M 34 102 L 94 102", "#FFD4C0", w=3.2, op=0.8)
    g.xf = None


@sym("1f36c", "candy: a round pink swirl candy wrapped in a clear striped wrapper twisted into two fanned ends, tilted diagonally with a glossy highlight")
def _(g):
    g.xf = mm(S(.82, .82, 64, 64), R(-30, 64, 64))
    for sd in (-1, 1):
        # pinched neck, then a pleated fan flaring out
        P(g, rr(64 + sd * 34 - 5, 58, 10, 12, 4), "wrap1", sh=True, bbox=(0, 56, 128, 72), gloss=False, crown=0.6)
        fan = "M {} 64 L {} 28 Q {} 36 {} 44 Q {} 54 {} 64 Q {} 74 {} 84 Q {} 92 {} 100 Z".format(
            64 + sd * 36, 64 + sd * 60, 64 + sd * 54, 64 + sd * 60, 64 + sd * 54, 64 + sd * 60, 64 + sd * 54, 64 + sd * 60, 64 + sd * 54, 64 + sd * 60)
        P(g, fan, "wrap1", sh=True, bbox=(0, 26, 128, 102), gloss=False, crown=0.6)
        I(g, f"M {64 + sd * 37} 64 L {64 + sd * 58} 44 M {64 + sd * 37} 64 L {64 + sd * 58} 64 M {64 + sd * 37} 64 L {64 + sd * 58} 84", "#9C1E63", w=1.4, op=0.45)
    ball(g, 64, 64, 32, "pinkcake", crown=0.8, gloss=False)
    # pinwheel swirl: six curved wedges radiating from the centre
    sw = Shape()
    for k in range(6):
        a0 = k * 60
        pts = [(64, 64)] + [(64 + r * math.cos(math.radians(a0 + r * 1.8)), 64 + r * math.sin(math.radians(a0 + r * 1.8))) for r in range(4, 32, 4)]
        pts2 = [(64 + r * math.cos(math.radians(a0 + 26 + r * 1.8)), 64 + r * math.sin(math.radians(a0 + 26 + r * 1.8))) for r in range(28, 3, -4)]
        sw = sw + Shape().fill(catmull(pts + pts2, closed=True))
    I(g, sw, "#FF4E8E", op=0.85, clip=circ(64, 64, 32))
    g.xf = None
    spec(g, 48, 46, 7, 3, -50, 0.9)
    I(g, Shape().stroke(arc(64, 64, 26, 200, 250), 2.4), "#FFFFFF", op=0.7)


@sym("1f36d", "lollipop: a round pink and white spiral lollipop on a white stick tilted diagonally, with a blue ribbon bow tied below the candy")
def _(g):
    g.xf = R(28, 64, 64)
    P(g, rr(61, 56, 7, 68, 3.5), "white", hem=True, sh=True, bbox=(61, 56, 68, 124), gloss=False)
    ball(g, 64, 44, 36, "pinkcake", crown=0.7, gloss=False)
    sp = [(64 + (2 + t * 3.1) * math.cos(t * 1.2), 44 + (2 + t * 3.1) * math.sin(t * 1.2)) for t in [i * 0.5 for i in range(0, 21)]]
    I(g, Shape().stroke(catmull(sp), 6.4), "#FF3F8A", op=0.9)
    I(g, Shape().stroke(catmull(sp), 2), "#FFFFFF", op=0.6)
    P(g, rpoly([(64, 82), (44, 74), (44, 94)], 3), "blue", sh=True, flat=True)
    P(g, rpoly([(64, 82), (84, 74), (84, 94)], 3), "blue", sh=True, flat=True)
    P(g, circ(64, 83, 6), "blue", sh=False, flat=True)
    g.xf = None
    spec(g, 44, 32, 7, 3, -45, 0.9)


@sym("1f36e", "custard: a golden vanilla flan pudding with a dark glossy caramel cap dripping down its sides, a red cherry on top, resting on a pale plate")
def _(g):
    P(g, ell(64, 108, 56, 11), "ceramic", hem=True, sh=True, bbox=(8, 97, 120, 119), gloss=False, crown=0.8)
    # truncated cone (narrow flat top, wider base) with a flat caramel top running down in drips
    body = "M 34 50 L 94 50 L 106 104 C 106 112 22 112 22 104 Z"
    P(g, body, "pudding", sh=True, bbox=(22, 44, 106, 112), gloss=False, crown=0.8)
    I(g, "M 30 64 L 26 98", "#FFFBC8", w=3, op=0.6, clip=body)
    car = "M 34 50 L 94 50 L 97 62 C 96 70 92 70 91 64 C 89 76 83 78 82 66 C 79 72 75 72 73 66 C 70 78 60 78 58 66 C 54 72 48 72 46 66 C 43 80 35 80 34 68 C 32 70 31 66 31 62 Z"
    P(g, car, "caramel", sh=True, bbox=(31, 44, 97, 80), gloss=True, crown=0.8)
    P(g, ell(64, 50, 30, 7), "caramel", sh=False, bbox=(34, 43, 94, 57), gloss=False, crown=0.95)
    I(g, "M 42 48 C 52 46 64 45 76 46", "#FFD27A", w=2.2, op=0.75)
    ball(g, 64, 40, 9, "tomato", crown=0.6)
    I(g, "M 64 33 C 66 28 70 26 76 27", "#2F7A55", w=2.4)
    spec(g, 61, 36, 2.6, 1.4, -30, 0.9)


@sym("1f36f", "honey pot: an amber glass honey jar with a round belly and a small hexagon label, honey overflowing and dripping down the rim, with a wooden dipper loaded with honey resting beside it")
def _(g):
    # Classic ribbed/grooved wooden honey dipper at a jaunty angle beside the jar
    g.xf = R(22, 93, 56)
    L(g, "M 93 36 L 93 108", 5.2, "wood", sh=True, flat=False)
    for y, w_, h_ in ((12, 22, 5.2), (18, 30, 5.8), (24.5, 30, 5.8), (31, 22, 5.2)):
        P(g, rr(93 - w_ / 2, y, w_, h_, h_ / 2), "wood", sh=True, bbox=(77, 10, 109, 38), gloss=True, crown=0.7)
    for y in (17.5, 24.0, 30.5):
        I(g, f"M 81 {y} L 105 {y}", "#6E3A26", w=1.4, op=0.7)
    P(g, "M 80 24 C 80 34 87 38 93 38 C 99 38 106 34 106 24 C 101 28 85 28 80 24 Z", "honey", sh=False, bbox=(80, 24, 106, 38), gloss=True, crown=0.8)
    g.xf = None
    P(g, drop_d(107, 52, 4.0), "honey", sh=True, bbox=(103, 46, 111, 58), gloss=True)
    I(g, Shape().disc(105.8, 51, 1.1), "#FFFFFF", op=0.9)
    # Amber glass honey jar shifted slightly left to frame the dipper cleanly
    P(g, "M 14 68 C 14 50 28 46 32 38 L 32 34 L 78 34 L 78 38 C 82 46 96 50 96 68 C 96 98 82 116 55 116 C 28 116 14 98 14 68 Z", "honey", sh=True, bbox=(14, 34, 96, 116), gloss=True, crown=0.8)
    P(g, rr(28, 26, 54, 14, 6), "wood", sh=True, bbox=(28, 26, 82, 40), gloss=False)
    P(g, "M 30 38 C 28 50 34 50 36 58 L 36 70 C 36 76 44 76 44 70 L 44 54 C 44 48 48 48 50 40 Z", "honey", sh=False, bbox=(28, 36, 52, 78), gloss=True)
    P(g, rpoly([(55, 62), (69, 70), (69, 86), (55, 94), (41, 86), (41, 70)], 4), "cream2", sh=False, hem=True, bbox=(41, 62, 69, 94), gloss=False)
    I(g, Shape().stroke(rpoly([(55, 70), (62, 74), (62, 82), (55, 86), (48, 82), (48, 74)], 1.5), 2), "#E8801E", op=0.9)
    I(g, "M 22 72 C 22 86 28 98 38 106", "#FFFFFF", w=3.4, op=0.7)
    I(g, "M 28 54 C 28 46 32 42 36 40", "#FFFFFF", w=2.6, op=0.7)
