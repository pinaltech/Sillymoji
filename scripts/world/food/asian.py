"""Asian and rice dishes (17)."""
from food.kit import *
from reg import sym
from food.meal import lettuce_band

RAMPS["lacquer"] = dict(highlight="#FF9A8A", core="#D4303F", falloff="#9C1D45", deep="#5A1038", bounce="#F0607A")
RAMPS["umeboshi"] = dict(highlight="#FF9AAA", core="#D8304A", falloff="#A01C3E", deep="#5E0E2E", bounce="#FF6A8A")
RAMPS["senbei"] = dict(highlight="#FFD98A", core="#E09A48", falloff="#B8682E", deep="#7A3A22", bounce="#E8785E")
RAMPS["riceball"] = dict(highlight="#FFFFFF", core="#FBFAFF", falloff="#E6E4F4", deep="#B4B4D8", bounce="#E3DCF8")
RAMPS["konnyaku"] = dict(highlight="#D8D0E0", core="#9C92A8", falloff="#6E6480", deep="#3A3248", bounce="#B0A0C8")
RAMPS["daikon"] = dict(highlight="#FFF8E0", core="#F6DCA8", falloff="#E0B070", deep="#A8683E", bounce="#FFC890")
RAMPS["panko"] = dict(highlight="#FFE0A0", core="#E8A24E", falloff="#C2742E", deep="#7A3A22", bounce="#E8785E")
RAMPS["mooncake"] = dict(highlight="#F0B060", core="#D08A40", falloff="#B06A2E", deep="#7A3A22", bounce="#E8785E")
RAMPS["mochip"] = dict(highlight="#FFE8F0", core="#FFA8C8", falloff="#F27AA6", deep="#C24A7E", bounce="#FF9AC8")
RAMPS["mochig"] = dict(highlight="#F0FFC8", core="#B8E07A", falloff="#86C25A", deep="#4E8F3A", bounce="#9CF0B0")
RAMPS["gyoza"] = dict(highlight="#FFFFFF", core="#FFF4E0", falloff="#EAD0A8", deep="#B88A5E", bounce="#FFC8A0")
RAMPS["fcookie"] = dict(highlight="#FFEAA8", core="#F2BE62", falloff="#D8913E", deep="#9A5A2A", bounce="#F0A070")
RAMPS["sweetp"] = dict(highlight="#E8A8E8", core="#A83E9A", falloff="#7A2A7A", deep="#401E5A", bounce="#D060D0")
RAMPS["porcelain"] = dict(highlight="#FFFFFF", core="#E6F0FF", falloff="#9CC4F5", deep="#3A62C8", bounce="#8CA8FF")
RAMPS["broth"] = dict(highlight="#FFD28A", core="#E8A248", falloff="#C26A2E", deep="#7A3326", bounce="#E8785E")
RAMPS["curry"] = dict(highlight="#E8A24E", core="#B8661E", falloff="#8A3E1E", deep="#4F1E26", bounce="#C9604E")
RAMPS["lacbowl"] = dict(highlight="#FF9A8A", core="#E8403F", falloff="#B8203F", deep="#6E1038", bounce="#FF708A")


def grains(g, pts, col="#D9D2F0", op=0.8):
    for i, (x, y) in enumerate(pts):
        I(g, Shape().fill(ell(x, y, 2.6, 1.3)).tf(R(i * 47 % 180, x, y)), col, op=op)


@sym("1f371", "bento box: a red lacquer bento box seen at a tilt with compartments holding white rice with a red pickled plum, yellow rolled omelette slices, a green broccoli floret and pink salmon")
def _(g):
    import random
    rnd = random.Random(371)
    # lacquer box: outer front wall + black-lacquer interior with red dividers into 3 compartments
    P(g, rr(8, 30, 112, 86, 14), "lacquer", sh=True, bbox=(8, 30, 120, 116), gloss=False, crown=0.6)
    P(g, rr(14, 26, 100, 76, 10), "nori", sh=False, bbox=(14, 26, 114, 102), gloss=False, flat=True)
    P(g, rr(61, 26, 6, 76, 2), "lacquer", sh=False, bbox=(61, 26, 67, 102), gloss=False, flat=True)
    P(g, rr(64, 61, 50, 6, 2), "lacquer", sh=False, bbox=(64, 61, 114, 67), gloss=False, flat=True)
    # left: rice with grains and an umeboshi plum, off-centre near the corner
    rice = rr(18, 30, 40, 68, 7)
    P(g, rice, "rice", sh=False, bbox=(18, 30, 58, 98), gloss=False, crown=0.8)
    gr = Shape()
    for _ in range(26):
        x, y = rnd.uniform(20, 56), rnd.uniform(32, 96)
        gr = gr + Shape().fill(ell(x, y, 2.4, 1.2)).tf(R(rnd.uniform(0, 180), x, y))
    I(g, gr, "#CBC6E6", op=0.7, clip=rice)
    ball(g, 46, 82, 6.5, "umeboshi", crown=0.5, sh=True)
    # top right: three tamagoyaki slices (rolled omelette, swirl visible on the cut face)
    for i, x in enumerate((70, 84, 98)):
        P(g, rr(x, 31, 13, 26, 3), "butter", sh=True, bbox=(x, 31, x + 13, 57), gloss=False, crown=0.6)
        I(g, f"M {x + 2} 38 L {x + 11} 38 M {x + 2} 44 L {x + 11} 44 M {x + 2} 50 L {x + 11} 50", "#E0A02E", w=1.1, op=0.55)
    # bottom right: salmon fillet + broccoli
    P(g, rr(70, 72, 22, 24, 5), "salmon", sh=True, bbox=(70, 72, 92, 96), gloss=False, crown=0.6)
    I(g, "M 73 78 L 89 82 M 73 86 L 89 90", "#FFFFFF", w=1.4, op=0.6)
    for x, y, r in ((102, 84, 9), (106, 76, 6)):
        ball(g, x, y, r, "leafd", crown=0.6, gloss=False)
    I(g, "M 14 110 L 114 110", "#FFB8A0", w=2.4, op=0.5)


@sym("1f358", "rice cracker: a round golden-brown glazed rice cracker with fine curved ridges and shiny soy glaze, wrapped across the middle with a dark green nori strip")
def _(g):
    import random
    rnd = random.Random(358)
    g.xf = R(-14, 64, 64)
    # flat disc at a tilt: thin toasted edge + glazed top
    P(g, ell(64, 72, 54, 32), "toast", sh=True, bbox=(10, 40, 118, 104), gloss=False, crown=0.3)
    top = ell(64, 64, 54, 32)
    P(g, top, "senbei", sh=False, bbox=(10, 32, 118, 96), gloss=False, crown=0.8)
    # puffed rice texture: small irregular darker toasted spots and lighter blisters
    dk, lt = Shape(), Shape()
    for _ in range(40):
        x, y = rnd.uniform(14, 114), rnd.uniform(36, 92)
        (dk if rnd.random() < 0.5 else lt).fill(ell(x, y, rnd.uniform(1.2, 2.6), rnd.uniform(0.8, 1.6)))
    I(g, dk, "#854434", op=0.4, clip=top)
    I(g, lt, "#FFE0A0", op=0.5, clip=top)
    # soy-glaze sheen as a crisp wet streak
    I(g, "M 26 50 C 38 42 56 38 74 38", "#FFFFFF", w=3, op=0.65)
    # nori strip lying flat across the top and wrapping over the front edge
    nori = "M 50 32.5 L 74 32.5 L 74 104 L 50 104 Z"
    P(g, nori, "nori", sh=True, bbox=(50, 32, 74, 104), gloss=False, crown=0.5, clip=ell(64, 68, 54.5, 36.5))
    I(g, "M 52 40 L 52 96", "#8A86B8", w=1.6, op=0.5, clip=ell(64, 68, 54.5, 36.5))
    g.xf = None


@sym("1f359", "rice ball: a white triangular onigiri rice ball with a soft pearly sheen and fine grain flecks, its lower half wrapped in a glossy dark green nori strip")
def _(g):
    import random
    rnd = random.Random(359)
    rice = rpoly([(64, 6), (122, 112), (6, 112)], 24)
    P(g, rice, "riceball", hem="#9CA8D6", sh=True, bbox=(6, 6, 122, 112), gloss=False, crown=0.8)
    gr = Shape()
    for _ in range(34):
        x, y = rnd.uniform(24, 104), rnd.uniform(30, 104)
        gr = gr + Shape().fill(ell(x, y, 2.4, 1.2)).tf(R(rnd.uniform(0, 180), x, y))
    I(g, gr, "#B8C0E2", op=0.75, clip=rice)
    I(g, "M 40 52 C 44 42 50 32 58 26", "#FFFFFF", w=3, op=0.85, clip=rice)
    # nori: tall strip wrapping the bottom-centre, clipped to the rice silhouette
    nori = rr(42, 70, 44, 44, 4)
    soft(g, rr(42.5, 70.5, 45, 44, 4), "#4A2A66", 0.3, 1.4, clip=rice)
    P(g, nori, "nori", sh=False, bbox=(42, 70, 86, 114), gloss=False, crown=0.6, clip=rice)
    I(g, "M 46 76 L 46 106", "#8A86B8", w=1.6, op=0.5, clip=rice)


@sym("1f35a", "cooked rice: a blue and white porcelain bowl with a painted band heaped with a round mound of glossy white steamed rice with grain texture and a wisp of steam")
def _(g):
    import random
    rnd = random.Random(35)
    steam(g, 56, 22, 18, 2, 0)
    # bowl body, then its rim opening (interior), then the rice mound rising out of it, then the front lip
    P(g, "M 12 64 L 116 64 C 112 100 96 116 64 116 C 32 116 16 100 12 64 Z", "porcelain", sh=True, bbox=(12, 64, 116, 116), gloss=False, crown=0.7)
    P(g, ell(64, 64, 52, 12), "ceramic", sh=False, bbox=(12, 52, 116, 76), gloss=False, crown=0.9)
    mound = "M 18 66 C 18 40 40 28 64 28 C 88 28 110 40 110 66 C 96 72 32 72 18 66 Z"
    P(g, mound, "riceball", sh=True, bbox=(18, 28, 110, 72), gloss=False, crown=0.9)
    gr = Shape()
    for _ in range(30):
        x, y = rnd.uniform(24, 104), rnd.uniform(34, 68)
        gr = gr + Shape().fill(ell(x, y, 2.4, 1.2)).tf(R(rnd.uniform(0, 180), x, y))
    I(g, gr, "#A7B2DB", op=0.75, clip=mound)
    I(g, "M 32 50 C 38 40 48 34 58 32", "#FFFFFF", w=2.6, op=0.8, clip=mound)
    I(g, "M 12 64 C 12 72 116 72 116 64", "#C5CCF2", w=2.4, op=0.8)
    # painted cobalt band + small motif on the bowl
    band = "M 16 80 C 40 90 88 90 112 80 L 109 88 C 86 98 42 98 19 88 Z"
    I(g, band, "#3A62C8", op=0.85)
    for x in (40, 64, 88):
        I(g, Shape().fill(ell(x, 103, 3, 2)), "#3A62C8", op=0.7)


@sym("1f35b", "curry rice: a plate with a white mound of rice on the left and a rich brown curry sauce on the right with orange carrot and golden potato chunks and a red pickle on the rim")
def _(g):
    plate(g, 64, 66, 56, 36)
    P(g, catmull([(54, 40), (74, 40), (98, 54), (100, 74), (82, 90), (56, 90), (40, 72), (42, 52)], closed=True), "curry", sh=True, bbox=(40, 40, 100, 90), gloss=True, crown=0.8)
    for x, y in ((74, 62), (88, 74), (64, 78)):
        P(g, rr(x - 7, y - 5, 14, 10, 4), "carrot", sh=False, bbox=(x - 7, y - 5, x + 7, y + 5), gloss=True)
    P(g, ell(80, 52, 8, 6), "spud", sh=False, bbox=(72, 46, 88, 58), gloss=True)
    import random
    rnd = random.Random(35)
    mound = "M 20 70 C 18 50 32 40 48 40 C 64 40 78 50 76 70 C 70 80 26 80 20 70 Z"
    P(g, mound, "riceball", sh=True, bbox=(18, 40, 78, 80), gloss=False, crown=0.9)
    gr = Shape()
    for _ in range(18):
        x, y = rnd.uniform(24, 72), rnd.uniform(44, 74)
        gr = gr + Shape().fill(ell(x, y, 2.4, 1.2)).tf(R(rnd.uniform(0, 180), x, y))
    I(g, gr, "#A7B2DB", op=0.75, clip=mound)
    I(g, "M 30 56 C 34 48 40 44 48 43", "#FFFFFF", w=2.4, op=0.8, clip=mound)
    # fukujinzuke: small heap of red chopped pickle at the rim
    for x, y, a, col in ((103, 60, -30, "#C22A3E"), (109, 62, 35, "#C22A3E"), (104, 66, 15, "#E8402E"), (110, 68, -25, "#E8402E"), (106, 71, 40, "#FF6A4E")):
        I(g, Shape().fill(rr(x - 4, y - 2, 8, 4, 2)).tf(R(a, x, y)), col)
    I(g, "M 74 82 C 84 86 92 84 98 76", "#FFC4A0", w=2.6, op=0.5)


@sym("1f35c", "steaming bowl: a red lacquer ramen bowl with a white rim holding wavy golden noodles, a halved egg, a pink-swirl fish cake, dark nori and green onion, with steam rising and chopsticks resting across the rim")
def _(g):
    steam(g, 34, 30, 20, 3, 0)
    P(g, "M 10 56 L 118 56 C 114 96 96 116 64 116 C 32 116 14 96 10 56 Z", "lacbowl", sh=True, bbox=(10, 56, 118, 116), gloss=True, crown=0.7)
    P(g, ell(64, 56, 54, 16), "ceramic", sh=False, bbox=(10, 40, 118, 72), gloss=False, crown=0.9)
    P(g, ell(64, 57, 47, 12), "broth", sh=False, bbox=(17, 45, 111, 69), gloss=False, crown=0.5)
    broth = ell(64, 57, 47, 12)
    for y0, x0, col in ((50, 14, "#F2C860"), (56, 8, "#FFE08A"), (62, 14, "#FFF0A8")):
        I(g, Shape().stroke(f"M {x0} {y0} " + " ".join(f"Q {x0 + 6 + i * 12} {y0 + (4 if i % 2 else -4)} {x0 + 12 + i * 12} {y0}" for i in range(9)), 3.2), col, op=0.95, clip=broth)
    # nori sheet standing at the back left, halved egg (tilted, large) front right, small fish cake back right
    P(g, rpoly([(24, 34), (40, 38), (38, 60), (22, 58)], 2), "nori", sh=True, bbox=(22, 34, 40, 60), gloss=False)
    P(g, Shape().fill(ell(86, 62, 13, 7.5)).tf(R(-14, 86, 62)), "white", hem=True, sh=True, bbox=(73, 54, 99, 70), gloss=False)
    I(g, Shape().fill(ell(88, 62, 6, 4)).tf(R(-14, 88, 62)), "#FF9A1F")
    P(g, ell(96, 49, 7, 4.5), "white", hem=True, sh=True, bbox=(89, 44, 103, 54), gloss=False)
    I(g, Shape().stroke(arc(96, 49, 2.6, 0, 300, ry=1.8), 1.6), "#FF6EA6")
    dots(g, [(48, 62), (58, 52), (66, 64), (40, 52), (74, 52)], 1.9, "#3BD466")
    # Lifted noodle strands + chopsticks resting gracefully across rim toward center
    for dx in (-4, 0, 4):
        I(g, f"M {62 + dx} 38 Q {60 + dx} 47 {63 + dx} 56", "#FFE59A", w=3.2, op=0.95)
    L(g, "M 54 44 L 116 20", 3.6, "wood", sh=True, flat=True)
    L(g, "M 58 51 L 118 32", 3.6, "wood", sh=True, flat=True)
    I(g, "M 18 78 C 22 92 32 104 44 108", "#FFC4B0", w=3, op=0.6)


@sym("1f35d", "spaghetti: a white plate at a tilt with a deep twirled nest of about thirty bold, varied golden spaghetti strands, bright red tomato sauce, a textured meatball and basil on top, and a silver fork with four tines lifting noodles that hang between the tines")
def _(g):
    plate(g, 64, 82, 56, 32)
    import random
    rnd = random.Random(11)
    soft(g, ell(64, 90, 44, 14), "#7E88B5", 0.3, 4)

    def strand_layer(name, items):
        """All strands of one pass in ONE semantic group (spec 12.9): caramel contour stroke, then the cream core."""
        xml = ""
        for d, w_, col in items:
            xml += Shape().stroke(d, w_ + 2.0).render("#CC9440") + Shape().stroke(d, w_).render(col)
        g.layer(name, xml)

    strands = []
    for i in range(28):
        r = 0.3 + 0.7 * rnd.random()
        th0 = rnd.uniform(0, 360)
        sweep = rnd.uniform(120, 250) * rnd.choice((-1, 1))
        n = 5
        pts = []
        for k in range(n):
            th = math.radians(th0 + sweep * k / (n - 1))
            rr_ = r * rnd.uniform(0.86, 1.08)
            cy = 88 - 44 * (1 - rr_)
            pts.append((64 + 46 * rr_ * math.cos(th) + rnd.uniform(-2, 2), cy + 27 * rr_ * math.sin(th) + rnd.uniform(-2, 2)))
        w_ = rnd.uniform(4.2, 6.4)
        col = rnd.choice(("#FFEDB0", "#FFE59A", "#FFF3C4", "#F8D878"))
        strands.append((sum(p[1] for p in pts) / n, catmull(pts), w_, col))
    strands.sort(key=lambda t: t[0])
    strand_layer("pasta-strands", [(d, w_, col) for _, d, w_, col in strands])
    D = 26
    P(g, catmull([(x, y + D) for x, y in ((38, 58), (44, 46), (64, 40), (84, 46), (90, 58), (78, 64), (64, 61), (50, 64))], closed=True), "tomato", sh=True, bbox=(38, 40 + D, 90, 64 + D), gloss=True, crown=0.7)
    spec(g, 48, 48 + D, 5, 1.8, -20, 0.8)
    ball(g, 64, 46 + D, 14, "roast", crown=0.5)
    rmb = random.Random(355)
    mb_d, mb_l = Shape(), Shape()
    for _ in range(18):
        a_, r_ = rmb.uniform(0, 2 * math.pi), 12 * math.sqrt(rmb.uniform(0, 0.9))
        (mb_d if rmb.random() < 0.5 else mb_l).disc(64 + r_ * math.cos(a_), 46 + D + r_ * math.sin(a_), rmb.uniform(0.8, 1.5))
    I(g, mb_d, "#4F1E26", op=0.45, clip=circ(64, 46 + D, 14))
    I(g, mb_l, "#E8A36E", op=0.6, clip=circ(64, 46 + D, 14))
    soft(g, "M 52 %d C 56 %d 72 %d 76 %d C 70 %d 58 %d 52 %d Z" % (50 + D, 60 + D, 60 + D, 50 + D, 56 + D, 56 + D, 50 + D), "#E8402E", 0.6, 1.5)
    spec(g, 58, 39 + D, 4.6, 2.2, -35, 0.9)
    leaf2(g, 44, 60 + D, 30, 50 + D, 4.6, "leaf", sh=False, vein=False)
    FM = mm(R(282, 46, 38), mm(T(46, 38), S(.6, .6, 0, 0)))
    W = lambda lx, ly: apply(FM, lx, ly)
    rnd2 = random.Random(5)
    hang = []
    for lx in (-11.1, 0, 11.1):
        p1, p2 = W(lx, 30), W(lx, 4)
        p3 = (p2[0] + rnd2.uniform(-5, 5), p2[1] + 12)
        p4 = (p3[0] + rnd2.uniform(-5, 5), 66)
        hang.append((catmull([p1, p2, p3, p4]), 3.4, "#FFEDB0"))
    strand_layer("pasta-fork-strands", hang)
    g.xf = FM
    fk = Shape().fill("M -19 38 L 19 38 L 19 50 C 19 64 5 64 4.5 76 L 4.5 112 C 4.5 118 -4.5 118 -4.5 112 L -4.5 76 C -5 64 -19 64 -19 50 Z")
    for ox in (-16.7, -5.57, 5.57, 16.7):
        fk = fk + Shape().fill(rr(ox - 2.3, 0, 4.6, 50, 2.3))
    P(g, fk, "cutlery", sh=False, gloss=False, crown=0.9)
    g.xf = None
    wraps = []
    for ly, sw in ((14, 1), (30, -1)):
        pts = [W(-21, ly + 2 * sw), W(-8, ly - 2 * sw), W(8, ly + 2 * sw), W(21, ly - 2 * sw)]
        wraps.append((catmull(pts), 3.2, "#FFEDB0"))
    strand_layer("pasta-fork-wraps", wraps)


@sym("1f360", "roasted sweet potato: a plump purple-skinned sweet potato tilted diagonally split open along the top to show steaming golden-yellow flesh, with tapered ends")
def _(g):
    import random
    rnd = random.Random(360)
    g.xf = R(-28, 64, 70)
    # spindle-shaped tuber with blunt rounded ends
    body = catmull([(8, 72), (14, 62), (36, 50), (64, 45), (92, 48), (113, 59), (121, 69), (115, 80), (93, 92), (64, 97), (36, 93), (14, 82)], closed=True)
    P(g, body, "sweetp", bbox=(10, 46, 120, 96), gloss=False, crown=0.7)
    ch = Shape()
    for _ in range(10):
        x, y = rnd.uniform(18, 110), rnd.uniform(70, 92)
        ch = ch + Shape().fill(ell(x, y, rnd.uniform(2, 4), rnd.uniform(1, 2)))
    I(g, ch, "#2A1040", op=0.35, clip=body)
    # torn split along the top showing golden flesh, with steam-lit pale edge
    split = catmull([(26, 61), (37, 54), (49, 55), (60, 50), (73, 52), (86, 50), (101, 58), (88, 66), (70, 69), (50, 69), (36, 66)], closed=True)
    P(g, split, "flesh", sh=False, bbox=(28, 50, 98, 68), gloss=False, crown=0.8)
    I(g, "M 38 59 C 52 56 72 56 88 58", "#FFFFFF", w=1.8, op=0.7)
    I(g, Shape().stroke(split, 1.6), "#401E5A", op=0.5)
    I(g, "M 14 74 C 18 66 26 60 36 58", "#E8A8E8", w=2.6, op=0.6)
    g.xf = None
    steam(g, 62, 34, 16, 2, 0, op=0.8)


@sym("1f362", "oden: a wooden skewer standing at a slight tilt in a pool of amber dashi broth, packed with three large glazed pieces: a warm dashi-glazed konnyaku triangle, a round white fish cake with a pink spiral and a thick brown daikon round, with a wisp of steam")
def _(g):
    P(g, ell(64, 111, 44, 10), "ceramic", hem=True, sh=True, bbox=(20, 101, 108, 121), gloss=False, crown=0.8)
    P(g, ell(64, 110, 38, 7.5), "broth", sh=False, bbox=(26, 102, 102, 118), gloss=False, crown=0.8)
    I(g, Shape().stroke(arc(64, 110, 26, 200, 340, ry=3.2), 1.8), "#FFD28A", op=0.85)
    g.xf = mm(S(.9, .9, 64, 62), R(4, 64, 62))
    L(g, "M 64 4 L 64 116", 5.2, "wood", sh=True, flat=False)
    # konnyaku triangle (grey with dark flecks)
    tri = rpoly([(64, 12), (92, 46), (36, 46)], 7)
    P(g, tri, "konnyaku", sh=True, bbox=(36, 12, 92, 46), gloss=True, crown=0.8)
    dots(g, [(58, 30), (70, 34), (52, 40), (65, 41), (75, 40), (63, 24)], 1.2, "#3A3248", 0.6)
    # fish cake (white, pink spiral)
    ball(g, 64, 64, 17, "white", hem=True, crown=0.75)
    soft(g, circ(64, 67, 13), "#F2A648", 0.22, 2.2, clip=circ(64, 64, 17))
    I(g, Shape().stroke(arc(64, 64, 10, 0, 300), 3.8), "#FF7EB0")
    I(g, Shape().stroke(arc(64, 64, 4.4, 40, 340), 3.0), "#FF7EB0")
    # daikon round: short cylinder (front wall + broth-stained top)
    P(g, "M 40 86 L 40 102 C 40 110 88 110 88 102 L 88 86 Z", "daikon", sh=True, bbox=(40, 84, 88, 110), gloss=False, crown=0.5)
    P(g, ell(64, 86, 24, 7), "broth", sh=False, bbox=(40, 79, 88, 93), gloss=True, crown=0.8)
    spec(g, 54, 84, 5, 1.6, -6, 0.85)
    spec(g, 56, 56, 3.2, 1.6, -40, 0.9)
    spec(g, 54, 28, 3.2, 1.4, -40, 0.85)
    g.xf = None
    steam(g, 92, 44, 18, 2, 0, op=0.8, w=3.2)


@sym("1f363", "sushi: a nigiri sushi with an oblong white rice pillow topped by a draped slice of orange-pink salmon with white fat stripes, held with a dark green nori band")
def _(g):
    P(g, rr(14, 62, 100, 46, 20), "rice", hem=True, sh=True, bbox=(14, 62, 114, 108), gloss=True, crown=0.8)
    grains(g, [(26, 94), (42, 100), (88, 98), (100, 92), (60, 102)], "#C5CCE6", 0.9)
    fish = "M 6 70 C 8 50 40 40 64 42 C 90 40 120 48 122 68 C 122 78 116 84 108 84 C 86 76 42 76 20 84 C 12 84 6 78 6 70 Z"
    P(g, fish, "salmon", sh=True, bbox=(6, 40, 122, 84), gloss=True, crown=0.8)
    st = Shape()
    for k in range(7):
        x = 4 + k * 18
        st = st + Shape().stroke(f"M {x} 86 C {x + 8} 72 {x + 14} 58 {x + 24} 40", 2.8)
    I(g, st, "#FFF1E6", op=0.8, clip=fish)
    P(g, rr(54, 42, 20, 66, 4), "nori", sh=True, bbox=(54, 42, 74, 108), gloss=False, crown=0.5)
    I(g, "M 58 48 L 58 102", "#8A86B8", w=1.8, op=0.5)
    spec(g, 30, 52, 8, 2.4, -14, 0.8)


@sym("1f364", "fried shrimp: a curved golden tempura shrimp with a crunchy ridged batter coat and a fanned orange-red tail at the lower left, glistening with crisp specks")
def _(g):
    import random
    rnd = random.Random(364)
    g.xf = R(-40, 64, 64)
    # tail fan rooted well inside the batter
    for y1, rp, w in ((44, "tomato", 9), (86, "tomato", 9), (65, "salmon", 8)):
        P(g, leaf_d(34, 66, 1, y1, w), rp, sh=True, bbox=(0, 44, 34, 86), flat=True)

    # batter coat along an arched centre-line: slim at the tail, fat and round at the far end, soft uneven lumps
    def mid(t):
        return 24 + 78 * t, 68 - 13 * math.sin(math.pi * t)

    def half(t):
        return 10 + 10 * t ** 0.7
    up, lo = [], []
    for k in range(9):
        t = k / 8
        x, y = mid(t)
        up.append((x, y - half(t) - (2.0 if k % 2 else 0) - rnd.uniform(0, 1)))
        lo.append((x, y + half(t) + (0 if k % 2 else 1.8) + rnd.uniform(0, 1)))
    x, y = mid(1)
    end = [(x + half(1) * math.cos(math.radians(a)), y + half(1) * math.sin(math.radians(a))) for a in (-62, -32, 0, 32, 62)]
    body = catmull(up + end + lo[::-1] + [(19, 68)], closed=True)
    P(g, body, "panko", bbox=(18, 36, 124, 92), gloss=False, crown=0.7)
    # crisp crumbs: scattered light flakes over a few darker fried pits
    cr, cr2 = Shape(), Shape()
    for k in range(44):
        t, side = (k + rnd.random()) / 40, rnd.uniform(-0.85, 0.85)
        cx, cy = mid(t)
        s_ = Shape().fill(ell(cx, cy + side * half(min(t, 1)), rnd.uniform(1.4, 2.8), rnd.uniform(0.9, 1.6))).tf(R(rnd.uniform(0, 180), cx, cy + side * half(min(t, 1))))
        if rnd.random() < 0.6:
            cr = cr + s_
        else:
            cr2 = cr2 + s_
    I(g, cr2, "#A8552E", op=0.45, clip=body)
    I(g, cr, "#FFE6A0", op=0.75, clip=body)
    I(g, "M 34 56 C 50 47 72 42 92 46", "#FFF6D0", w=3, op=0.55, clip=body)
    g.xf = None


def _scallop_d(cx, cy, rx, ry, n=14, amp=4.6):
    pts = []
    for i in range(n * 2):
        a = math.radians(i * 180.0 / n)
        dr = amp if i % 2 == 0 else -amp * 0.45
        pts.append((cx + (rx + dr) * math.cos(a), cy + (ry + dr * 0.8) * math.sin(a)))
    return catmull(pts, closed=True)


@sym("1f365", "fish cake with swirl: a round white scalloped-edge narutomaki fish cake slice at a tilt with a bold pink spiral swirl in the centre and a thick front wall")
def _(g):
    P(g, _scallop_d(64, 72, 46, 36, 14, 4.6), "ceramic", hem="#9CA8D6", sh=True, bbox=(12, 30, 116, 114), gloss=False, crown=0.2)
    P(g, _scallop_d(64, 60, 46, 36, 14, 4.6), "rice", hem="#9CA8D6", sh=False, bbox=(12, 18, 116, 102), gloss=True, crown=0.9)
    # two-and-a-half-turn Archimedean spiral, foreshortened to the tilted top (ry/rx = 0.78)
    pts = [(64 + (2 + 2.05 * t) * math.cos(t), 60 + (2 + 2.05 * t) * 0.78 * math.sin(t)) for t in [i * 0.35 for i in range(0, 46)]]
    I(g, Shape().stroke(catmull(pts), 6.4), "#FF6EA6")
    I(g, Shape().stroke(catmull(pts), 1.8), "#FFD0E4", op=0.7)
    I(g, "M 26 48 C 30 38 40 32 52 30", "#FFFFFF", w=3, op=0.75)


@sym("1f96e", "moon cake: a round golden-brown moon cake pastry at a tilt with a scalloped rim, an embossed flower medallion in the centre ringed by carved radial lines, and a glossy egg-wash sheen")
def _(g):
    cx, top_y, bot_y, rx, ry = 64, 54, 80, 52, 26
    # fluted side wall: scalloped bottom silhouette + vertical flutes
    wall = _scallop_d(cx, bot_y, rx, ry, 16, 3.6)
    P(g, wall, "toast", sh=True, bbox=(8, bot_y - ry - 4, 120, bot_y + ry + 4), gloss=False, crown=0.3)
    P(g, rr(cx - rx - 1, top_y, 2 * rx + 2, bot_y - top_y, 0), "toast", sh=False, bbox=(10, top_y, 118, bot_y), gloss=False, crown=0.3)
    fl = Shape()
    for i in range(15):
        a_ = math.radians(10 + i * 160 / 14)
        x = cx - rx * math.cos(a_)
        yb = bot_y + ry * math.sin(a_)
        fl = fl + Shape().stroke(f"M {f(x)} {f(top_y + ry * math.sin(a_))} L {f(x)} {f(yb)}", 1.6)
    I(g, fl, "#6E2E2A", op=0.35, clip=wall)
    # top face: scalloped raised rim, inner field with embossed flower medallion
    topf = _scallop_d(cx, top_y, rx, ry, 16, 3.6)
    P(g, topf, "crust", sh=False, bbox=(8, top_y - ry - 4, 120, top_y + ry + 4), gloss=False, crown=0.8)
    P(g, ell(cx, top_y, rx - 10, ry - 6), "mooncake", sh=False, bbox=(cx - rx, top_y - ry, cx + rx, top_y + ry), gloss=False, flat=True)
    emb_l, emb_d = Shape(), Shape()
    for i in range(8):
        a_ = math.radians(i * 45)
        px, py = cx + 18 * math.cos(a_), top_y + 9.5 * math.sin(a_)
        emb_l = emb_l + Shape().fill(ell(px - 0.8, py - 0.8, 6, 3.4)).tf(R(i * 45, px, py))
        emb_d = emb_d + Shape().fill(ell(px + 0.8, py + 0.8, 6, 3.4)).tf(R(i * 45, px, py))
    I(g, emb_d, "#854434", op=0.45)
    I(g, emb_l, "#FFD98A", op=0.85)
    I(g, Shape().fill(ell(cx + 0.8, top_y + 0.8, 7, 4)), "#854434", op=0.45)
    I(g, Shape().fill(ell(cx, top_y, 7, 4)), "#FFE3A8")
    I(g, "M 20 46 C 26 38 38 32 52 30", "#FFFFFF", w=2.8, op=0.6)


@sym("1f361", "dango: a bamboo skewer at a tilt holding three round sweet dumplings in pink, white and green, with a soft glossy sheen and tiny highlights")
def _(g):
    g.xf = R(-32, 64, 64)
    L(g, "M 64 4 L 64 126", 4.6, "wood", sh=True, flat=False)
    for cy, rp, hm in ((30, "mochip", False), (60, "riceball", True), (90, "mochig", False)):
        oval(g, 64, cy, 18.5, 16, rp, gloss=False, crown=0.7, hem="#9CA8D6" if hm else False)
        soft(g, ell(58, cy - 7, 5, 3.4), "#FFFFFF", 0.65, 1.6)
    g.xf = None


@sym("1f95f", "dumpling: a crescent pan-fried gyoza dumpling at a tilt with a row of pinched pleats along the curved top, soft white dough and a golden-brown crispy base")
def _(g):
    # crescent body (flat-ish bottom, pointed ends) with the pleated crest along the top
    body = "M 6 94 C 12 58 38 38 64 38 C 90 38 116 58 122 94 C 106 108 22 108 6 94 Z"
    P(g, body, "gyoza", hem="#B4A0C8", sh=True, bbox=(6, 38, 122, 106), gloss=False, crown=0.8)
    # crispy golden base
    P(g, "M 4 90 C 30 100 98 100 124 90 L 124 110 L 4 110 Z", "toast", sh=False, bbox=(4, 90, 124, 110), gloss=False, crown=0.5, clip=body)
    # crest: a row of pinched scallops sitting on the seam
    crest = []
    for k in range(21):
        t = k / 20
        a_ = math.radians(198 + t * 144)
        x, y = 64 + 54 * math.cos(a_), 96 + 56 * math.sin(a_)
        out = 5.5 if k % 2 else 1.0
        crest.append((x + out * math.cos(a_), y + out * math.sin(a_)))
    inner = [(64 + 50 * math.cos(math.radians(198 + t * 144)), 96 + 52 * math.sin(math.radians(198 + t * 144))) for t in [k / 20 for k in range(21)]]
    cr = catmull(crest + inner[::-1], closed=True)
    P(g, cr, "gyoza", hem="#B4A0C8", sh=True, bbox=(4, 34, 124, 96), gloss=False, crown=0.9)
    # pleat folds hanging down from each crest peak
    fd = Shape()
    for k in range(1, 20, 2):
        t = k / 20
        a_ = math.radians(198 + t * 144)
        x0, y0 = 64 + 52 * math.cos(a_), 96 + 54 * math.sin(a_)
        x1, y1 = 64 + 38 * math.cos(a_), 96 + 38 * math.sin(a_)
        fd = fd + Shape().stroke(f"M {f(x0)} {f(y0)} Q {f((x0 + x1) / 2 + 2)} {f((y0 + y1) / 2)} {f(x1)} {f(y1)}", 1.8)
    I(g, fd, "#C8A47A", op=0.6, clip=body)
    I(g, "M 26 78 C 34 68 46 62 58 60", "#FFFFFF", w=2.6, op=0.7, clip=body)


@sym("1f960", "fortune cookie: a crisp golden fortune cookie folded into two plump lobes that pinch together at a deep notch below, a dark crease between them and a white paper fortune with red print hanging out of the open edge at the right")
def _(g):
    # far lobe, its open mouth and the slip coming out of it, then the near lobe folded across
    far = "M 58 26 C 84 14 116 32 120 60 C 122 80 110 94 95 91 C 82 88 76 74 64 66 Z"
    P(g, far, "fcookie", bbox=(56, 18, 122, 92), gloss=False, crown=0.6)
    mouth = "M 66 67 C 78 73 84 87 96 90 C 108 92 116 82 118 70 C 113 79 105 82 97 79 C 86 75 78 66 66 62 Z"
    P(g, mouth, "choc", sh=False, flat=True, bbox=(66, 62, 118, 92))
    P(g, "M 64 65 C 77 69 84 82 97 85 C 108 87 116 80 119 69 C 122 84 110 96 95 93 C 80 90 74 77 64 65 Z", "fcookie", bbox=(56, 40, 122, 92), gloss=False, crown=0.2)
    # the slip hangs out of the mouth over the lower edge; the upper edge covers its inner end
    out = "M 66 62 C 78 66 86 75 97 79 C 105 82 113 79 118 70 L 128 70 V 128 H 60 Z"
    m = R(-24, 97, 82)
    P(g, Shape().fill(rr(87.5, 60, 19, 50, 1.5)).tf(m), "white", hem="#9CA8D6", sh=False, bbox=(84, 72, 122, 116), gloss=False, crown=0.8, clip=out)
    I(g, Shape().stroke("M 92.5 91 H 101.5 M 92.5 96.5 H 101.5 M 92.5 102 H 98", 2.2).tf(m), "#E8402E", op=0.9)
    near = "M 68 24 C 44 10 12 30 8 62 C 5 88 20 108 39 105 C 56 102 58 82 66 66 C 72 52 76 36 68 24 Z"
    P(g, near, "fcookie", bbox=(6, 16, 74, 106), gloss=False, crown=0.9)
    soft(g, Shape().stroke("M 69 28 C 74 40 68 56 62 70 C 57 84 54 98 40 102", 5), "#9A5A2A", 0.55, 2.0, clip=near)
    dots(g, [(24, 74), (34, 86), (42, 62), (28, 54), (50, 46)], 1.5, "#A8683E", 0.45)
    I(g, "M 17 60 C 21 44 32 32 47 28", "#FFFBD0", w=4.4, op=0.85)
    I(g, "M 86 28 C 98 31 108 40 111 51", "#FFFBD0", w=3, op=0.65)


@sym("1f961", "takeout box: a red and white oyster-pail takeout carton with folded top flaps, a pale front panel with a small red pagoda mark, a wire handle arching over the top and two wooden chopsticks poking out")
def _(g):
    L(g, "M 58 44 L 98 10", 3.8, "wood", sh=True, flat=True)
    L(g, "M 68 46 L 110 18", 3.8, "wood", sh=True, flat=True)
    P(g, "M 22 54 L 106 54 L 94 114 C 93 117 91 118 88 118 L 40 118 C 37 118 35 117 34 114 Z", "redware", sh=True, bbox=(22, 54, 106, 118), gloss=False, crown=0.7)
    P(g, "M 38 66 L 90 66 L 84 106 L 44 106 Z", "cream2", sh=False, bbox=(38, 66, 90, 106), gloss=False, crown=0.5)
    # three-tier pagoda with upturned eaves
    for i, (w, y) in enumerate(((19, 92), (14, 83), (9, 74))):
        eave = f"M {64 - w} {y + 4} Q {64 - w + 3} {y + 1} {64 - w * 0.6} {y} L {64 + w * 0.6} {y} Q {64 + w - 3} {y + 1} {64 + w} {y + 4} L {64 + w * 0.5} {y + 4} L {64 + w * 0.5} {y + 8} L {64 - w * 0.5} {y + 8} L {64 - w * 0.5} {y + 4} Z"
        P(g, eave, "tomato", sh=False, flat=True)
    P(g, "M 62 74 L 64 68 L 66 74 Z", "tomato", sh=False, flat=True)
    # gabled folded top flaps: back flap, front flap meeting at a ridge, side folds
    P(g, "M 22 54 L 34 36 L 94 36 L 106 54 Z", "cream2", hem=True, sh=True, bbox=(22, 36, 106, 54), gloss=False, crown=0.5)
    P(g, "M 18 56 L 64 40 L 110 56 Z", "white", hem=True, sh=True, bbox=(18, 40, 110, 56), gloss=False, crown=0.8)
    I(g, "M 64 40 L 64 56", "#C5CCE6", w=1.6, op=0.8)
    L(g, "M 24 46 C 24 10 104 10 104 46", 3.6, "tin", sh=True, flat=True)
