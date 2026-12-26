"""Asian and rice dishes (17)."""
from food.kit import *
from reg import sym
from food.bake import scatter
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
RAMPS["potatoc"] = dict(highlight="#FFF3B0", core="#FFDB7A", falloff="#EDB04A", deep="#A8662E", bounce="#FFB07A")
RAMPS["lacbowl"] = dict(highlight="#FF9A8A", core="#E8403F", falloff="#B8203F", deep="#6E1038", bounce="#FF708A")


def grains(g, pts, col="#D9D2F0", op=0.8):
    for i, (x, y) in enumerate(pts):
        I(g, Shape().fill(ell(x, y, 2.6, 1.3)).tf(R(i * 47 % 180, x, y)), col, op=op)


@sym("1f371", "bento box: a red lacquer bento box seen at a tilt with compartments holding white rice with a red pickled plum, yellow rolled omelette slices, a green broccoli floret and pink salmon")
def _(g):
    import random
    rnd = random.Random(371)
    # lacquer box: outer front wall + black-lacquer interior with red dividers into 3 compartments
    box = rr(8, 26, 112, 90, 14)
    P(g, box, "lacquer", sh=True, bbox=(8, 26, 120, 116), gloss=False, crown=0.6)
    floor = rr(14, 32, 100, 72, 9)
    P(g, floor, "nori", sh=False, bbox=(14, 32, 114, 104), gloss=False, flat=True)
    P(g, "M 61 32 H 67 V 64 H 114 V 70 H 67 V 104 H 61 Z", "lacquer", sh=False, bbox=(8, 26, 120, 116), gloss=False, flat=True)
    # left: rice with grains and an umeboshi plum, off-centre near the corner
    rice = rr(18, 36, 40, 64, 7)
    P(g, rice, "rice", sh=False, bbox=(18, 36, 58, 100), gloss=False, crown=0.8)
    gr = Shape()
    for x, y in scatter(rnd, 24, (22, 40, 54, 96), lambda x, y: math.hypot(x - 46, y - 84) > 10):
        gr = gr + Shape().fill(ell(x, y, 2.4, 1.2)).tf(R(rnd.uniform(0, 180), x, y))
    I(g, gr, "#CBC6E6", op=0.7, clip=rice)
    ball(g, 46, 84, 6.5, "umeboshi", crown=0.5, sh=True, shadow=PAPER_SHADE)
    fillet, stem = rr(70, 74, 22, 24, 5), "M 100 84 L 107 84 L 106 96 Q 103.5 98 101 96 Z"
    crown = Shape().disc(98.5, 82, 5.5).disc(102, 77, 5.5).disc(107.5, 78, 5).disc(108.5, 84, 5).disc(103, 85, 5)
    egg = [rr(x, 36, 13, 24, 3) for x in (70, 84, 98)]
    cast(g, Shape().fill(" ".join(egg + [fillet, stem])) + crown, RAMPS["nori"]["deep"], floor)
    # top right: three tamagoyaki slices (rolled omelette, swirl visible on the cut face)
    for i, x in enumerate((70, 84, 98)):
        P(g, egg[i], "butter", sh=True, bbox=(x, 36, x + 13, 60), gloss=False, crown=0.6, shadow=None)
        I(g, f"M {x + 2} 42 L {x + 11} 42 M {x + 2} 48 L {x + 11} 48 M {x + 2} 54 L {x + 11} 54", "#E0A02E", w=1.1, op=0.55)
    # bottom right: salmon fillet + broccoli
    P(g, fillet, "salmon", sh=True, bbox=(70, 74, 92, 98), gloss=False, crown=0.6, shadow=None)
    I(g, "M 73 80 L 89 84 M 73 88 L 89 92", "#FFFFFF", w=1.4, op=0.6)
    P(g, stem, "sage", sh=True, bbox=(100, 84, 107, 97), gloss=False, shadow=None)
    cast(g, crown, RAMPS["leafd"]["deep"], stem)
    P(g, crown, "leafd", sh=True, bbox=(93, 71, 114, 90), gloss=False, shadow=None)
    dots(g, [(98, 80), (103, 75.5), (108, 78), (103, 82), (108, 84), (98.5, 85)], 1.1, "#9DE86A", 0.7)
    # joint between the two tiers of the box, running round to both sides
    I(g, "M 0 110 L 128 110", "#5A1038", w=1.8, op=0.45, clip=box)


@sym("1f358", "rice cracker: a round golden-brown glazed rice cracker with a darker toasted rim and a few pale puffs, held by a square of dark nori folded over its lower edge")
def _(g):
    import random
    rnd = random.Random(3)
    g.xf = R(-14, 64, 64)
    wall = ell(64, 64.5, 52, 51.5)
    P(g, wall, "toast", bbox=(12, 13, 116, 116))
    top = ell(64, 62.25, 51, 48.75)
    P(g, top, "senbei", sh=False, bbox=(12, 13, 116, 111))
    I(g, Shape().stroke(top, 9), "#A8552E", op=0.35, clip=top)
    puffs = Shape()
    for x, y, q in ((29, 45, 7), (51, 28, 6), (82, 30, 7.5), (101, 51, 6), (25, 70, 5), (101, 77, 7), (66, 46, 4.5), (86, 49, 4), (46, 47, 3.5), (35, 91, 6)):
        ring = [(math.cos(k * math.pi / 4) * rnd.uniform(.87, 1.13), math.sin(k * math.pi / 4) * rnd.uniform(.87, 1.13)) for k in range(8)]
        puffs.fill(catmull([(x + q * u, y + q * 0.8 * v) for u, v in ring], closed=True))
    I(g, puffs, "#FFD98A", op=0.38, clip=top)
    # nori runs over the edge: the turned-down part is darker
    nori = rpoly([(43, 58), (85, 58), (85, 140), (43, 140)], 2.5)
    cast(g, nori, RAMPS["toast"]["deep"], wall)
    P(g, nori, "nori", sh=False, bbox=(40, 8, 90, 130), clip=wall)
    y = 62.25 + 48.75 * math.sqrt(1 - (21 / 51) ** 2)
    I(g, f"M 43 128 L 43 {f(y)} Q 64 113 85 {f(y)} L 85 128 Z", "#150F2E", op=0.45, clip=wall)
    g.xf = None


@sym("1f359", "rice ball: a white triangular onigiri rice ball with fine grain flecks, its lower half wrapped in a dark green nori strip")
def _(g):
    import random
    rnd = random.Random(359)
    rice = rpoly([(64, 6), (122, 112), (6, 112)], 24)
    P(g, rice, "riceball", hem="#9CA8D6", sh=True, bbox=(6, 6, 122, 112), gloss=False, crown=0.8)
    gr = Shape()
    for x, y in scatter(rnd, 24, (20, 36, 108, 99), lambda x, y: abs(x - 64) < (y - 6) * 0.547 - 9 and (abs(x - 64) > 27 or y < 66)
                        and (abs(x - 64) < 35 or y < 93)):
        gr = gr + Shape().fill(ell(x, y, 2.4, 1.2)).tf(R(rnd.uniform(0, 180), x, y))
    I(g, gr, "#B8C0E2", op=0.75, clip=rice)
    # nori: tall strip wrapping the bottom-centre, clipped to the rice silhouette
    nori = rr(42, 70, 44, 44, 4)
    soft(g, rr(42.5, 70.5, 45, 44, 4), "#4A2A66", 0.3, 1.4, clip=rice)
    P(g, nori, "nori", sh=False, bbox=(42, 70, 86, 114), gloss=False, crown=0.6, clip=rice)


@sym("1f35a", "cooked rice: a blue and white porcelain bowl with a painted band heaped with a round mound of white steamed rice with grain texture and a wisp of steam")
def _(g):
    import random
    rnd = random.Random(35)
    steam(g, 56, 22, 18, 2, 0)
    # bowl body, then its rim opening (interior), then the rice mound rising out of it, then the front lip
    P(g, "M 12 64 L 116 64 C 112 100 96 116 64 116 C 32 116 16 100 12 64 Z", "porcelain", sh=True, bbox=(12, 64, 116, 116), gloss=False, crown=0.7)
    P(g, ell(64, 64, 52, 12), "ceramic", sh=False, bbox=(12, 52, 116, 76), gloss=False, crown=0.9)
    mound = "M 17 64 C 17 40 40 28 64 28 C 88 28 111 40 111 64 " + arc(64, 64, 47, 0, 180, move=False, ry=10) + " Z"
    P(g, mound, "riceball", sh=True, bbox=(17, 28, 111, 74), gloss=False, crown=0.9)
    gr = Shape()
    for x, y in scatter(rnd, 30, (22, 32, 106, 69), lambda x, y: ((x - 64) / 42) ** 2 + ((y - 64) / (31 if y < 64 else 6)) ** 2 < 1):
        gr = gr + Shape().fill(ell(x, y, 2.4, 1.2)).tf(R(rnd.uniform(0, 180), x, y))
    I(g, gr, "#A7B2DB", op=0.75, clip=mound)
    lip = arc(64, 64, 52, 0, 180, ry=12) + " L 17 64 " + arc(64, 64, 47, 180, 0, move=False, ry=8) + " Z"
    P(g, lip, "ceramic", hem="#9CA8D6", sh=True, bbox=(12, 52, 116, 76), gloss=False)
    # painted cobalt band + small motif on the bowl
    band = "M 16 80 C 40 90 88 90 112 80 L 109 88 C 86 98 42 98 19 88 Z"
    I(g, band, "#3A62C8", op=0.85)
    for x in (40, 64, 88):
        I(g, Shape().fill(ell(x, 103, 3, 2)), "#3A62C8", op=0.7)


@sym("1f35b", "curry rice: a white plate split between a mound of white rice on the left and a wide pool of rich brown curry on the right, with two orange carrot chunks and a golden potato chunk in the sauce")
def _(g):
    import random
    rnd = random.Random(35)
    plate(g, 64, 64, 57, 40)
    sauce = catmull([(48, 34), (70, 31), (94, 38), (109, 53), (111, 70), (99, 86), (78, 95), (56, 96), (40, 88), (40, 60)], closed=True)
    P(g, sauce, "curry", bbox=(36, 32, 112, 97), shadow=PAPER_SHADE)
    rice = "M 16 64 C 14 44 34 27 54 27 C 66 27 74 34 72 44 C 69 55 58 60 57 72 C 56 84 50 92 40 90 C 26 87 17 78 16 64 Z"
    cast(g, rice, PAPER_SHADE, ell(64, 64, 57, 40))
    cast(g, rice, RAMPS["curry"]["deep"], sauce)
    P(g, rice, "riceball", shadow=None, bbox=(15, 27, 70, 92))
    gr = Shape()
    for x, y in scatter(rnd, 19, (18, 30, 68, 88), lambda x, y: ((x - 38) / 17) ** 2 + ((y - 63) / 23) ** 2 < 1 or math.hypot(x - 53, y - 45) < 13):
        gr = gr + Shape().fill(ell(x, y, 2.6, 1.3)).tf(R(rnd.uniform(0, 180), x, y))
    I(g, gr, "#A7B2DB", op=0.75, clip=rice)
    for x, y, w, r, a, ramp in ((83, 48, 19, 5, 12, "carrot"), (82, 79, 20, 5, -18, "carrot"), (99, 63, 17, 6.5, 30, "potatoc")):
        P(g, Shape().fill(rr(x - w / 2, y - 7, w, 14, r)).tf(R(a, x, y)), ramp, bbox=(x - w / 2, y - 7, x + w / 2, y + 7), shadow=RAMPS["curry"]["deep"])


@sym("1f35c", "steaming bowl: a red lacquer ramen bowl with a white rim and two darker painted lines holding wavy golden noodles, a halved egg, a pink-swirl fish cake, dark nori and green onion, with steam rising and chopsticks resting across the rim")
def _(g):
    steam(g, 34, 30, 20, 3, 0)
    bowl = "M 10 56 L 118 56 C 114 96 96 116 64 116 C 32 116 14 96 10 56 Z"
    P(g, bowl, "lacbowl", sh=True, bbox=(10, 56, 118, 116), gloss=True, crown=0.7)
    for dy, w_ in ((8, 3.4), (13.5, 1.5)):
        I(g, Shape().stroke(arc(64, 57 + dy, 56, 0, 180, ry=16), w_), "#8E1238", op=0.4, clip=bowl)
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
    dots(g, [(48, 62), (58, 52), (66, 64), (40, 52), (74, 52)], 0.8, "#D8F7B0")
    L(g, "M 54 44 L 116 20", 3.6, "wood", sh=True, flat=True)
    L(g, "M 58 51 L 118 32", 3.6, "wood", sh=True, flat=True)
    # noodles lifted out of the broth and draped over both sticks, each a closed loop with no free end
    for x, foot, sway in ((56, 61, -2), (63, 66, 2), (70, 59, -1.5), (77, 63, 2)):
        top = 44 - (x - 54) * 24 / 62
        d = f"M {x + sway} {foot} C {x - sway} {foot - 9} {x} {top + 9} {x} {top} C {x} {top - 5} {x + 3.5} {top - 6} {x + 4} {top - 1}"
        I(g, d, "#CC9440", w=4.4)
        I(g, d, "#FFE59A", w=2.6)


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
    ball(g, 64, 46 + D, 14, "roast", crown=0.5)
    rmb = random.Random(355)
    mb_d, mb_l = Shape(), Shape()
    for _ in range(18):
        a_, r_ = rmb.uniform(0, 2 * math.pi), 12 * math.sqrt(rmb.uniform(0, 0.9))
        (mb_d if rmb.random() < 0.5 else mb_l).disc(64 + r_ * math.cos(a_), 46 + D + r_ * math.sin(a_), rmb.uniform(0.8, 1.5))
    I(g, mb_d, "#4F1E26", op=0.45, clip=circ(64, 46 + D, 14))
    I(g, mb_l, "#E8A36E", op=0.6, clip=circ(64, 46 + D, 14))
    soft(g, "M 52 %d C 56 %d 72 %d 76 %d C 70 %d 58 %d 52 %d Z" % (50 + D, 60 + D, 60 + D, 50 + D, 56 + D, 56 + D, 50 + D), "#E8402E", 0.6, 1.5)
    leaf2(g, 44, 60 + D, 30, 50 + D, 4.6, "leaf", sh=False, vein=False)
    # fork held nearly level, tines to the left, so all four read as one fork against the white
    tip, ang = (26.0, 49.0), 255
    FM = mm(T(*tip), mm(R(ang, 0, 0), S(.74, .74, 0, 0)))
    g.xf = FM
    fk = Shape().fill("M -19 38 L 19 38 L 19 50 C 19 64 5 64 4.5 76 L 4.5 112 C 4.5 118 -4.5 118 -4.5 112 L -4.5 76 C -5 64 -19 64 -19 50 Z")
    for ox in (-16.7, -5.57, 5.57, 16.7):
        fk = fk + Shape().fill(rr(ox - 2.3, 0, 4.6, 50, 2.3))
    P(g, fk, "cutlery", sh=False, gloss=False, crown=0.9)
    g.xf = None
    # lifted strands: inverted loops over the tines whose two legs run down into the nest
    loops = []
    for s_, dl, dr, yl, yr, col in ((16, -8, 1, 80, 70, "#FFEDB0"), (25, -6, 6, 66, 84, "#FFF3C4"), (35, -2, 9, 76, 72, "#FFE59A")):
        x, y = apply(FM, 0, s_ / .74)
        a = y - 14.5
        d = (f"M {f(x + dl)} {yl} C {f(x + dl + 7)} {yl - 9} {f(x - 7)} {f(y + 10)} {f(x - 3)} {f(y - 4)} "
             f"C {f(x - 2)} {f(a - 1)} {f(x + 3)} {f(a - 1)} {f(x + 3)} {f(y - 4)} C {f(x + 4)} {f(y + 14)} {f(x + dr - 8)} {yr - 12} {f(x + dr)} {yr}")
        loops.append((d, 3.3, col))
    strand_layer("pasta-fork-strands", loops)


@sym("1f360", "roasted sweet potato: a plump purple-skinned sweet potato tilted diagonally split open along the top to show steaming golden-yellow flesh, with tapered ends")
def _(g):
    import random
    rnd = random.Random(360)
    g.xf = R(-28, 64, 70)
    # spindle-shaped tuber with blunt rounded ends
    body = catmull([(8, 72), (14, 62), (36, 50), (64, 45), (92, 48), (113, 59), (121, 69), (115, 80), (93, 92), (64, 97), (36, 93), (14, 82)], closed=True)
    P(g, body, "sweetp", bbox=(10, 46, 120, 96), gloss=False, crown=0.7)
    ch = Shape()
    for x, y in scatter(rnd, 10, (16, 72, 114, 92), lambda x, y: ((x - 64) / 50) ** 2 + ((y - 72) / 20) ** 2 < 1 and y > 76):
        ch = ch + Shape().fill(ell(x, y, rnd.uniform(2, 4), rnd.uniform(1, 2)))
    I(g, ch, "#2A1040", op=0.35, clip=body)
    # torn split along the top showing golden flesh, with steam-lit pale edge
    split = catmull([(26, 61), (37, 54), (49, 55), (60, 50), (73, 52), (86, 50), (101, 58), (88, 66), (70, 69), (50, 69), (36, 66)], closed=True)
    P(g, split, "flesh", sh=False, bbox=(28, 50, 98, 68), gloss=False, crown=0.8)
    # fibres run lengthwise from the ends of the tear
    for v in (((26, 62), (38, 60), (48, 62), (60, 60), 2.6), ((32, 67), (42, 65), (50, 66), (56, 65), 2),
              ((102, 57), (92, 57), (84, 59), (74, 58), 2.6), ((90, 67), (82, 64), (74, 65), (68, 64), 2)):
        I(g, taper_d(*v, 0.7), "#E8A030", op=0.5, clip=split)
    I(g, Shape().stroke(split, 1.6), "#401E5A", op=0.5)
    g.xf = None
    steam(g, 62, 34, 16, 2, 0, op=0.8)


@sym("1f362", "oden: a straight wooden skewer on the diagonal running behind a speckled grey konnyaku triangle, a round white fish cake with a pink spiral and a toasted chikuwa tube lying across it with its hollow end showing")
def _(g):
    g.xf = R(40, 64, 64)
    L(g, "M 64 -4 L 64 132", 7, "wood")
    tri = rpoly([(64, -2), (89, 41), (39, 41)], 8)
    P(g, tri, "konnyaku", bbox=(39, -2, 89, 41))
    dots(g, [(62, 15), (71, 23), (55, 26), (64, 33), (77, 34), (51, 36)], 1.9, "#3A3248", 0.65)
    ball(g, 64, 63, 20, "white", hem="#9CA8D6", gloss=False)
    spiral = [(64 + (2 + 1.32 * t) * math.cos(t), 63 + (2 + 1.32 * t) * math.sin(t)) for t in [i * 0.5 for i in range(20)]]
    I(g, Shape().stroke(catmull(spiral), 4.8), "#FF6EA6")
    tube = f"M 43 86 L 85 86 {arc(85, 100.5, 7, -90, 90, move=False, ry=14.5)} L 43 115 {arc(43, 100.5, 7, 90, 270, move=False, ry=14.5)} Z"
    P(g, tube, "crust", bbox=(36, 86, 92, 115))
    # the toasted band curves like the tube's visible end
    I(g, f"M 57 80 L 77 80 {arc(77, 100.5, 7, -90, 90, move=False, ry=20)} L 57 121 {arc(57, 100.5, 7, 90, -90, move=False, ry=20)} Z", "#A8552E", op=0.8, clip=tube)
    P(g, ell(43, 100.5, 7, 14.5), "daikon", sh=False)
    I(g, ell(43, 100.5, 3, 6.2), "#8A4E2C")
    g.xf = None


@sym("1f363", "sushi: a nigiri sushi with an oblong white rice pillow topped by a draped slice of orange-pink salmon with white fat stripes, held with a dark green nori band")
def _(g):
    P(g, rr(14, 62, 100, 46, 20), "rice", hem=True, sh=True, bbox=(14, 62, 114, 108), gloss=True, crown=0.8)
    grains(g, [(26, 94), (42, 100), (88, 98), (100, 92), (60, 102)], "#C5CCE6", 0.9)
    fish = "M 6 70 C 8 50 40 40 64 42 C 90 40 120 48 122 68 C 122 78 116 84 108 84 C 86 76 42 76 20 84 C 12 84 6 78 6 70 Z"
    P(g, fish, "salmon", sh=True, shadow=PAPER_SHADE, bbox=(6, 40, 122, 84), gloss=True, crown=0.8)
    st = Shape()
    for k in range(7):
        x = 4 + k * 18
        st = st + Shape().stroke(f"M {x} 86 C {x + 8} 72 {x + 14} 58 {x + 24} 40", 2.8)
    I(g, st, "#FFF1E6", op=0.8, clip=fish)
    # band bent over the arched slice and drawn tight where it drops onto the rice
    band = "M 53 42 Q 64 36.5 75 42 C 78 56 78 68 75 80 C 74 90 74 98 75 108 Q 64 110 53 108 C 54 98 54 90 53 80 C 50 68 50 56 53 42 Z"
    P(g, band, "nori", sh=True, bbox=(50, 39, 78, 110), gloss=False, crown=0.5)
    soft(g, Shape().stroke("M 50 80 Q 64 75 78 80", 3), "#150F2E", 0.35, 1.4, clip=band)


@sym("1f364", "fried shrimp: a curved golden tempura shrimp with a crunchy ridged batter coat and a fanned orange-red tail at the lower left, freckled with crisp crumbs")
def _(g):
    import random
    rnd = random.Random(364)
    g.xf = R(-40, 64, 64)
    # tail fan rooted well inside the batter
    for y1, rp, w in ((44, "tomato", 9), (86, "tomato", 9), (65, "salmon", 8)):
        P(g, leaf_d(34, 66, 1, y1, w), rp, sh=True, bbox=(0, 44, 34, 86), flat=True)
        I(g, taper_d((34, 66), (24, 66 + (y1 - 66) * .3), (14, 66 + (y1 - 66) * .62), (6, 66 + (y1 - 66) * .86), 2.6, 0.7), "#A8203E", op=0.4)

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
    for u, v in scatter(rnd, 42, (0, -17, 86, 17), lambda u, v: abs(v) < 0.8 * half(min(u / 78, 1))):
        t, side = u / 78, v / half(min(u / 78, 1))
        cx, cy = mid(t)
        s_ = Shape().fill(ell(cx, cy + side * half(min(t, 1)), rnd.uniform(1.4, 2.8), rnd.uniform(0.9, 1.6))).tf(R(rnd.uniform(0, 180), cx, cy + side * half(min(t, 1))))
        if rnd.random() < 0.6:
            cr = cr + s_
        else:
            cr2 = cr2 + s_
    I(g, cr2, "#A8552E", op=0.45, clip=body)
    I(g, cr, "#FFE6A0", op=0.75, clip=body)
    g.xf = None


def _scallop_d(cx, cy, rx, ry, n=14, amp=4.6):
    pts = []
    for i in range(n * 2):
        a = math.radians(i * 180.0 / n)
        dr = amp if i % 2 == 0 else -amp * 0.45
        pts.append((cx + (rx + dr) * math.cos(a), cy + (ry + dr * 0.8) * math.sin(a)))
    return catmull(pts, closed=True)


def _scallop_wall(cx, cy, rx, ry, n, amp, dy):
    """The scalloped slice of _scallop_d pushed down by dy: (outline of the wall below cy, one crease per front valley).
    From the front centre outward only points that widen the slice are kept, which is what a straight-down sweep covers."""
    num = [float(v) for v in re.findall(r"-?[\d.]+", _scallop_d(cx, cy, rx, ry, n, amp))]
    p, sides = list(zip(num[::2], num[1::2])), ([], [])
    for k in range(0, n):  # cubics of the front half, angles 0..180
        a, b, c, d = p[3 * k:3 * k + 4]
        for i in range(8):
            x, y = bez(a, b, c, d, i / 8)
            sides[0 if x > cx else 1].append((x, y + dy))
    keep, folds = [], Shape()
    for side, s in ((sides[0][::-1], 1), (sides[1], -1)):
        run, out = -1, []
        for x, y in side:
            if (x - cx) * s > run:
                if out and abs(y - out[-1][1]) > 4:  # a side lobe reappears behind the one in front of it
                    folds.stroke(f"M {f(out[-1][0])} {f(out[-1][1] - dy)} L {f(out[-1][0])} {f(out[-1][1])}", 1.6)
                    out.append((out[-1][0], y))
                run = (x - cx) * s
                out.append((x, y))
        keep.append(out)
    tip = rx + amp
    outline = [(cx - tip, cy), (cx + tip, cy), (cx + tip, cy + dy)] + keep[0][::-1] + keep[1] + [(cx - tip, cy + dy)]
    for i in range(1, n // 2 - 1):
        x, y = p[3 * (2 * i + 1)]
        folds.stroke(f"M {f(x)} {f(y)} L {f(x)} {f(y + dy + 2)}", 1.6)
    return poly_d(outline), folds


@sym("1f365", "fish cake with swirl: a round white scalloped-edge narutomaki fish cake slice at a tilt with a bold pink spiral swirl in the centre and a thick creased front wall")
def _(g):
    wall, folds = _scallop_wall(64, 60, 46, 36, 14, 4.6, 12)
    P(g, wall, "ceramic", hem="#9CA8D6", sh=True, bbox=(12, 30, 116, 114), gloss=False, crown=0.2)
    I(g, folds, "#A7B2DB", op=0.5, clip=wall)
    P(g, _scallop_d(64, 60, 46, 36, 14, 4.6), "rice", hem="#9CA8D6", sh=False, bbox=(12, 18, 116, 102), gloss=True, crown=0.9)
    # two-and-a-half-turn Archimedean spiral, foreshortened to the tilted top (ry/rx = 0.78)
    pts = [(64 + (2 + 2.05 * t) * math.cos(t), 60 + (2 + 2.05 * t) * 0.78 * math.sin(t)) for t in [i * 0.35 for i in range(0, 46)]]
    I(g, Shape().stroke(catmull(pts), 6.4), "#FF6EA6")


def _lobe(cx, cy, rx, ry, n, amp, a):
    """Point at angle a on an ellipse cut into n broad round lobes, with the notches at multiples of 360/n."""
    k = 1 - amp / rx * (1 - abs(math.sin(math.radians(n * a / 2))) ** .75)
    return cx + rx * k * math.cos(math.radians(a)), cy + ry * k * math.sin(math.radians(a))


@sym("1f96e", "moon cake: a round golden-brown moon cake at a tilt with a lobed edge and a large stamped flower inside a ring, with one wedge cut out that shows dark red bean paste and half an orange egg yolk")
def _(g):
    cx, cy, rx, ry, n, amp, h = 64, 52, 56, 38, 12, 5.5, 26
    at = lambda a: _lobe(cx, cy, rx, ry, n, amp, a)
    # the wedge spans two lobes, 30..90 degrees; its other cut face is seen edge-on
    folds, sides = Shape(), []
    for a0, a1, s in ((30, 0, 1), (90, 180, -1)):
        out, run = [], -999
        for x, y in (at(a0 + (a1 - a0) * i / 30) for i in range(31)):
            if x * s > run:
                if out and abs(y + h - out[-1][1]) > 2.5:  # a side lobe reappears behind the one in front of it
                    out.append((out[-1][0], y + h))
                run = x * s
                out.append((x, y + h))
        sides.append(out)
    for a in (120, 150):
        x, y = at(a)
        folds.stroke(f"M {f(x)} {f(y)} L {f(x)} {f(y + h)}", 1.6)
    right, left = sides
    front, corner = at(90), at(30)
    wall = poly_d([(left[-1][0], left[-1][1] - h)] + left[::-1] + [front, (cx, cy), corner] + right + [(right[-1][0], right[-1][1] - h)])
    face_at = lambda u, v: (cx + (corner[0] - cx) * u, cy + (corner[1] - cy) * u + h * v)
    face = poly_d([face_at(0, 0), face_at(1, 0), face_at(1, 1), face_at(0, 1)])
    P(g, wall, "toast", bbox=(8, cy + h - ry, 120, cy + h + ry))
    I(g, folds, "#6E2E2A", op=0.35, clip=wall)
    P(g, face, "crust", flat=True, shadow=None)
    I(g, poly_d([face_at(0, .13), face_at(.91, .13), face_at(.91, .87), face_at(0, .87)]), "#7E2A3A", clip=face)
    I(g, poly_d([face_at(.38 * math.sin(k * math.pi / 12), .5 - .33 * math.cos(k * math.pi / 12)) for k in range(13)]), "#FFB02E", clip=face)
    top = poly_d([at(a) for a in range(90, 391, 3)] + [(cx, cy)])
    P(g, top, "crust", sh=False, bbox=(8, cy - ry, 120, cy + ry))
    # stamped pattern, drawn flat and tilted as a whole
    m = mm(T(cx, cy), S(1, ry / rx, 0, 0))
    I(g, ell(cx, cy, 42.5, 42.5 * ry / rx), "#A8552E", w=3, clip=top)  # stroked: the font build fills a clipped ring
    I(g, Shape().disc(0, 0, 35).tf(m), "#B8683A", clip=top)
    petals_ = Shape()
    for k in range(6):
        petals_ = petals_ + Shape().fill(ell(19.5, 0, 12.5, 9)).tf(R(k * 60 + 30, 0, 0))
    I(g, petals_.tf(m), "#F5C172", clip=top)


@sym("1f361", "dango: a bamboo skewer at a tilt holding three round sweet dumplings in pink, white and green")
def _(g):
    g.xf = R(-32, 64, 64)
    L(g, "M 64 4 L 64 126", 4.6, "wood", sh=True, flat=False)
    for cy, rp, hm in ((30, "mochip", False), (60, "riceball", True), (90, "mochig", False)):
        oval(g, 64, cy, 18.5, 16, rp, gloss=False, crown=0.7, hem="#9CA8D6" if hm else False)
    g.xf = None


@sym("1f95f", "dumpling: a crescent pan-fried gyoza dumpling at a tilt with a row of pinched pleats along the curved top, soft white dough and a golden-brown crispy base")
def _(g):
    # one dough outline: the pleats are its own top edge and die away into both corners
    def at(t, k=1.0):
        a_ = math.radians(180 + 180 * t)
        return 64 + 58 * k * math.cos(a_), 94 + 50 * k * math.sin(a_)
    nodes = [0, .08, .162, .246, .33, .415, .5, .585, .67, .754, .838, .92, 1]
    body = "M 6 94"
    for t0, t1 in zip(nodes, nodes[1:]):
        tm = (t0 + t1) / 2
        (cx, cy), (x, y) = at(tm, 1 + 0.14 * math.sin(math.pi * tm)), at(t1)
        body += f" Q {f(cx)} {f(cy)} {f(x)} {f(y)}"
    body += " C 106 108 22 108 6 94 Z"
    P(g, body, "gyoza", hem="#B4A0C8", sh=True, bbox=(4, 34, 124, 106), gloss=False, crown=0.8)
    P(g, "M 4 90 C 30 100 98 100 124 90 L 124 110 L 4 110 Z", "toast", sh=False, bbox=(4, 90, 124, 110), gloss=False, crown=0.5, clip=body)
    # pleat folds run from each notch of the edge into the dough
    fd = Shape()
    for t in nodes[1:-1]:
        (x0, y0), (x1, y1) = at(t, 0.99), at(t + 0.035, 0.99 - 0.34 * math.sin(math.pi * t) ** 0.5)
        fd = fd + Shape().stroke(f"M {f(x0)} {f(y0)} Q {f((x0 + x1) / 2 - 3)} {f((y0 + y1) / 2 + 1)} {f(x1)} {f(y1)}", 2.4)
    I(g, fd, "#C8A47A", op=0.75, clip=body)


@sym("1f960", "fortune cookie: a crisp golden fortune cookie, one half-moon wafer bent into a crescent with a fold down the middle and both ends pointing down, with a white paper fortune with red print hanging out of the open edge at the right")
def _(g):
    whole = "M 64 18 C 98 16 120 42 121 74 C 121 93 108 102 96 94 C 84 86 76 70 63 67 C 52 71 45 88 33 96 C 20 103 7 94 7 74 C 8 42 30 16 64 18 Z"
    P(g, whole, "fcookie", bbox=(6, 16, 122, 100))
    I(g, "M 63 67 C 80 68 90 82 101 87 C 110 90 117 84 119 74 C 113 82 104 80 97 75 C 88 68 78 62 63 67 Z", "#7A3A26", clip=whole)
    # the slip hangs out of the opening; the upper edge covers its inner end
    m = R(-26, 94, 80)
    P(g, Shape().fill(rr(84, 50, 18, 64, 1.5)).tf(m), "white", hem="#9CA8D6", bbox=(80, 66, 120, 118), sh=False)
    I(g, Shape().stroke("M 89 91 H 97 M 89 97 H 97 M 89 103 H 94", 2.2).tf(m), "#E8402E", op=0.9)
    P(g, "M 63 67 C 78 60 88 65 98 73 C 106 79 114 77 119.6 63 L 128 0 L 63 0 Z", "fcookie", bbox=(6, 16, 122, 100), sh=False, clip=whole)
    # fold: a tapering crease from the notch to the top, shaded on the side that dips
    soft(g, "M 63 67 C 71 54 71 36 62 20 C 76 30 80 52 63 67 Z", "#9A5A2A", 0.55, 2.2, clip=whole)
    I(g, taper_d((63, 68), (70, 54), (69, 38), (61, 20), 3, 0.6), "#9A5A2A", op=0.75, clip=whole)
    dots(g, [(24, 70), (32, 84), (42, 56), (27, 50), (92, 42), (106, 56)], 1.5, "#A8683E", 0.45)


@sym("1f961", "takeout box: a red and white oyster-pail takeout carton with folded top flaps, a pale front panel with a small red pagoda mark, a wire handle arching over the top and two wooden chopsticks poking out")
def _(g):
    L(g, "M 58 44 L 98 10", 3.8, "wood", sh=True, flat=True)
    L(g, "M 68 46 L 110 18", 3.8, "wood", sh=True, flat=True)
    carton = "M 22 54 L 106 54 L 94 114 C 93 117 91 118 88 118 L 40 118 C 37 118 35 117 34 114 Z"
    P(g, carton, "redware", sh=True, bbox=(22, 54, 106, 118), gloss=False, crown=0.7)
    P(g, "M 38 66 L 90 66 L 84 106 L 44 106 Z", "cream2", sh=False, bbox=(38, 66, 90, 106), gloss=False, crown=0.5)
    # three-tier pagoda with upturned eaves
    for i, (w, y) in enumerate(((19, 92), (14, 83), (9, 74))):
        eave = f"M {64 - w} {y + 4} Q {64 - w + 3} {y + 1} {64 - w * 0.6} {y} L {64 + w * 0.6} {y} Q {64 + w - 3} {y + 1} {64 + w} {y + 4} L {64 + w * 0.5} {y + 4} L {64 + w * 0.5} {y + 8} L {64 - w * 0.5} {y + 8} L {64 - w * 0.5} {y + 4} Z"
        P(g, eave, "tomato", sh=False, flat=True)
    P(g, "M 62 74 L 64 68 L 66 74 Z", "tomato", sh=False, flat=True)
    # gabled folded top flaps: back flap, front flap meeting at a ridge, side folds
    front = "M 22 54 L 64 40 L 106 54 L 106 56 L 22 56 Z"
    cast(g, front, RAMPS["redware"]["deep"], carton)
    P(g, "M 22 54 L 34 36 L 94 36 L 106 54 Z", "cream2", hem=True, sh=True, bbox=(22, 36, 106, 54), gloss=False, crown=0.5, shadow=None)
    P(g, front, "white", hem=True, sh=True, bbox=(18, 40, 110, 56), gloss=False, crown=0.8, shadow=None)
    I(g, "M 64 41.6 L 64 54.8", "#C5CCE6", w=1.6, op=0.8)
    # wire runs outside the flaps and ends in a rivet on each side wall
    L(g, "M 29 68 C 10 40 26 14 64 14 C 102 14 118 40 99 68", 3.6, "tin", sh=True, flat=True)
    for x in (29, 99):
        P(g, circ(x, 68, 3.8), "tin", sh=True, flat=True)
