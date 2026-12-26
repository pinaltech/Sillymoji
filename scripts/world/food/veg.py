"""Vegetables, nuts and fungi (20)."""
from food.kit import *
from reg import sym

RAMPS["eggplant"] = dict(highlight="#D8A8F5", core="#8A3FD0", falloff="#5A2AA6", deep="#2E1466", bounce="#C060E8")
RAMPS["aubergine"] = dict(highlight="#C99AF0", core="#6E2FB8", falloff="#4A1E8C", deep="#26104F", bounce="#A050D8")
RAMPS["pepperg"] = dict(highlight="#C8FA75", core="#34C25A", falloff="#14995A", deep="#0A6250", bounce="#4ED8C0")
RAMPS["cukedark"] = dict(highlight="#8CE070", core="#2E9A4E", falloff="#14704A", deep="#0A4440", bounce="#3AB8A8")
RAMPS["cukeflesh"] = dict(highlight="#FAFFE6", core="#E6F7B4", falloff="#C8E888", deep="#8CC05E", bounce="#D8F8C0")
RAMPS["dill"] = dict(highlight="#D8E88A", core="#86AE3C", falloff="#5A842E", deep="#2E5226", bounce="#8CC890")
RAMPS["brocc"] = dict(highlight="#A8E070", core="#3EA04C", falloff="#1E7848", deep="#0E4A40", bounce="#3AB890")
RAMPS["brocc2"] = dict(highlight="#88C860", core="#2E8A46", falloff="#176444", deep="#0B3F38", bounce="#2EA088")
RAMPS["stalkg"] = dict(highlight="#F2FFC0", core="#C2E57A", falloff="#92C85A", deep="#4E8F3A", bounce="#7CE0A8")
RAMPS["gingercut"] = dict(highlight="#FFFBD8", core="#FFF0A8", falloff="#F2D278", deep="#C89A48", bounce="#FFE0A0")
RAMPS["gill"] = dict(highlight="#D8A888", core="#A8705A", falloff="#7E4A40", deep="#4A2030", bounce="#C07A70")
RAMPS["garlic"] = dict(highlight="#FFFFFF", core="#FFFBF6", falloff="#EADCEA", deep="#B4A0D2", bounce="#E8D0F0")
RAMPS["onion"] = dict(highlight="#FFEBB4", core="#F2B866", falloff="#D5803E", deep="#8A4A3A", bounce="#F08A62")
RAMPS["ginger"] = dict(highlight="#FFE6B8", core="#E8B878", falloff="#C58A52", deep="#7A4A32", bounce="#E08A62")
RAMPS["beet"] = dict(highlight="#F6A8D0", core="#C9306E", falloff="#8C1F5A", deep="#4E1250", bounce="#F060A0")
RAMPS["pickle"] = dict(highlight="#E4F78A", core="#7CC83E", falloff="#3E9A3A", deep="#1F6A45", bounce="#5CEAD4")
RAMPS["cuke"] = dict(highlight="#D8FA8A", core="#4CCB4E", falloff="#16A070", deep="#0D6A66", bounce="#5CEAD4")
RAMPS["nut"] = dict(highlight="#E8B080", core="#A8603A", falloff="#7A3A2A", deep="#42202A", bounce="#C06A70")
RAMPS["pnut"] = dict(highlight="#FFF0C8", core="#E8C890", falloff="#C99A62", deep="#8A5A3A", bounce="#E8906A")
RAMPS["pskin"] = dict(highlight="#F0A080", core="#C2583A", falloff="#96352E", deep="#5A1A28", bounce="#E07A60")
RAMPS["bean_r"] = dict(highlight="#E8806A", core="#A8283A", falloff="#6E1A38", deep="#3A1030", bounce="#D0506A")
RAMPS["bean_p"] = dict(highlight="#FFE8C8", core="#E8B88A", falloff="#C07A58", deep="#7A3A3A", bounce="#E8806A")
RAMPS["mush"] = dict(highlight="#E8B488", core="#B8683E", falloff="#8A3E30", deep="#4A2030", bounce="#C86870")
RAMPS["chili"] = dict(highlight="#FFB090", core="#FF3B30", falloff="#D01A3C", deep="#8A1040", bounce="#FF78A8")
RAMPS["cornd"] = dict(highlight="#FFD870", core="#F0A830", falloff="#D07E22", deep="#9A5420", bounce="#FF9E6B")
RAMPS["corn"] = dict(highlight="#FFFBC0", core="#FFE040", falloff="#FFB420", deep="#D87A1E", bounce="#FF9E6B")


def spaced(rnd, n, gap, draw, avoid=()):
    """Up to n points from draw(), each at least `gap` from the others and clear of the (x, y, r) discs in `avoid`."""
    pts = []
    for _ in range(4000):
        x, y = draw()
        if all(math.hypot(x - a, y - b) >= gap for a, b in pts) and all(math.hypot(x - a, y - b) >= c for a, b, c in avoid):
            pts.append((x, y))
            if len(pts) == n:
                break
    return pts


@sym("1f951", "avocado: a halved avocado tilted with dark green rough skin, a creamy yellow-to-green flesh and a large brown pit in the lower centre")
def _(g):
    AV = "M 64 8 C 80 8 86 22 89 38 C 92 54 109 66 109 88 C 109 110 88 121 64 121 C 40 121 19 110 19 88 C 19 66 36 54 39 38 C 42 22 48 8 64 8 Z"
    bb = (14, 8, 114, 120)
    g.xf = R(-14, 64, 70)
    P(g, AV, "avoskin", bbox=bb, gloss=False, crown=0.4)
    # flesh scaled about the silhouette centroid (64,72) -> even ~6px rind all round
    g.xf = mm(R(-14, 64, 70), S(.89, .9, 64, 72))
    P(g, AV, "avo", sh=False, bbox=bb, gloss=False, crown=0.6)
    g.xf = mm(R(-14, 64, 70), S(.62, .62, 64, 84))
    P(g, AV, "flesh", sh=False, bbox=bb, flat=True, op=0.6)
    g.xf = None
    # pit seat: soft darker hollow ring, then the glossy pit
    soft(g, Shape().stroke(circ(62, 89, 20.5), 3.5), "#6A9A3E", 0.45, 1.8)
    ball(g, 62, 88, 18, "cocoshell", crown=0.6)


@sym("1f346", "eggplant: a deep purple eggplant with a long rounded body and a curved neck, tilted, capped with a green spiky calyx and a short green stem")
def _(g):
    tilt = mm(R(34, 64, 70), S(0.84, 1.16, 64, 70))
    g.xf = tilt
    # smooth curved teardrop: a long neck at the top, a round belly bending slightly left
    body = catmull([(64, 26), (73, 30), (78, 44), (84, 62), (92, 82), (92, 102), (80, 116), (60, 120), (42, 112),
                    (36, 94), (42, 74), (50, 56), (54, 40), (57, 30)], closed=True)
    P(g, body, "aubergine", bbox=(36, 26, 92, 120), gloss=True, crown=0.7)
    # calyx: five sepals drooping over the shoulders around a centred cap, then a slim curved stem
    for a_, ln in ((-70, 22), (-36, 26), (0, 24), (36, 26), (70, 22)):
        g.xf = mm(tilt, R(a_, 65, 30))
        P(g, leaf_d(65, 28, 65, 28 + ln, 6.5), "leaf", sh=False, bbox=(57, 26, 73, 28 + ln), gloss=False, flat=True)
    g.xf = tilt
    P(g, ell(65, 29, 11, 6), "leafd", sh=False, flat=True, bbox=(54, 23, 76, 35))
    stalk(g, "M 65 28 C 65 22 66 16 70 12", 6, "leafd")
    g.xf = None


@sym("1f954", "potato: a lumpy golden-brown potato with a few dark eyes and small speckles, tilted")
def _(g):
    import random
    rnd = random.Random(954)
    # oblong lumpy kidney, matte skin, tilted -16 deg
    g.xf = R(-16, 64, 66)
    pts = [(12, 66), (20, 46), (40, 36), (64, 35), (88, 32), (108, 40), (118, 60), (112, 82), (92, 97), (66, 99), (42, 100), (20, 88)]
    body = catmull(pts, closed=True)
    P(g, body, "spud", gloss=False, crown=0.6, bbox=(12, 32, 118, 100))
    # eyes: shallow oval dimples of mixed size with a lit lower lip (crescents read as smiling closed eyes)
    eyes = ((33, 66, 3.4, -30), (62, 49, 2.6, 20), (99, 60, 3.8, 50), (76, 84, 3.0, -15), (48, 87, 2.2, 10))
    for x, y, r_, a_ in eyes:
        I(g, Shape().fill(ell(x + 0.7, y + 1.1, r_ * 1.25, r_ * 0.85)).tf(R(a_, x, y)), "#FFE6B8", op=0.45, clip=body)
        I(g, Shape().fill(ell(x, y, r_ * 1.2, r_ * 0.7)).tf(R(a_, x, y)), "#7A4630", op=0.75, clip=body)
    sp = Shape()
    for x, y in spaced(rnd, 24, 9, lambda: (rnd.uniform(20, 110), rnd.uniform(43, 92)), [(x, y, r_ + 5) for x, y, r_, _ in eyes]):
        sp.disc(x, y, rnd.uniform(0.7, 1.3))
    I(g, sp, "#8A5A3A", op=0.5, clip=body)
    g.xf = None


@sym("1f955", "carrot: a long orange tapering carrot tilted diagonally with short ridge lines wrapping in from both sides, a rounded top and three feathery green leaves")
def _(g):
    base = R(38, 64, 66)
    # feathery tops: three fronds, each a thin stalk with paired leaflets and a terminal leaflet
    for a_, ln, ramp in ((-28, 30, "leafd"), (26, 28, "leafd"), (0, 34, "leaf")):
        fr = mm(base, R(a_, 64, 36))
        g.xf = fr
        L(g, f"M 64 36 L 64 {36 - ln}", 2.6, ramp, sh=False, flat=True)
        for k in range(3):
            y = 36 - ln * (0.38 + 0.22 * k)
            for sd in (-1, 1):
                P(g, leaf_d(64, y, 64 + sd * 9, y - 8, 3.4), ramp, sh=False, gloss=False, flat=True, bbox=(52, y - 10, 76, y + 2))
        P(g, leaf_d(64, 36 - ln + 2, 64, 36 - ln - 10, 4), ramp, sh=False, gloss=False, flat=True, bbox=(58, 36 - ln - 12, 70, 36 - ln + 4))
    g.xf = base
    P(g, ell(64, 34, 8, 4), "leafd", sh=False, flat=True, bbox=(56, 30, 72, 38))
    body = "M 43 46 C 43 32 53 28 64 28 C 75 28 85 32 85 46 C 85 74 74 100 66.5 121 C 65.5 124 62.5 124 61.5 121 C 54 100 43 74 43 46 Z"
    P(g, body, "carrot", bbox=(44, 28, 84, 124), gloss=True, crown=0.7)
    # ridge creases wrap in from alternating edges of the root
    half = [bez((21, 46), (21, 74), (10, 100), (2.5, 121), t / 40) for t in range(41)]
    for y, sd, w in ((47, -1, 17), (59, 1, 15), (71, -1, 13), (82, 1, 10), (93, -1, 7.5)):
        hw = min(half, key=lambda q: abs(q[1] - y))[0]
        I(g, f"M {f(64 + sd * (hw + 2))} {y - 1} q {f(-sd * (w + 2) * 0.5)} {f(1.2 + w * 0.17)} {f(-sd * (w + 2))} {f(w * 0.1)}", "#C2402E", w=2.0, op=0.5, clip=body)
    g.xf = None


@sym("1f33d", "ear of corn: a yellow corn cob packed with rows of plump kernels, wrapped in three long veined green husk leaves that reach most of the way up the cob, tilted")
def _(g):
    g.xf = R(30, 64, 66)
    cob = "M 64 6 C 88 6 94 40 92 70 C 90 96 76 108 64 108 C 52 108 38 96 36 70 C 34 40 40 6 64 6 Z"
    P(g, cob, "cornd", bbox=(34, 6, 94, 108), gloss=False, crown=0.5)
    # plump lit kernels on the darker cob; columns foreshorten toward the edges (cylinder wrap)
    ks = Shape()
    for j, y in enumerate(range(13, 108, 9)):
        t = (y - 57) / 52.0
        half = 28 * math.sqrt(max(0.0, 1 - t ** 4)) * (1 - 0.15 * max(0, t))
        if half < 8:
            continue
        for i in range(-3, 4):
            th = (i + (0.5 if j % 2 else 0)) * 0.42
            if abs(th) > 1.4:
                continue
            x = 64 + half * math.sin(th)
            w = max(2.8, 9.8 * math.cos(th) * half / 28)
            ks.fill(rr(x - w / 2, y - 4.3, w, 8.6, min(3.4, w / 2)))
    P(g, ks, "corn", sh=False, bbox=(34, 6, 94, 108), gloss=True, crown=0.7, clip=cob)
    # the husk gathers into a short stalk; the outer leaves stand clear of the cob's edges
    P(g, rr(55, 106, 18, 19, 7), "leafd", sh=True, bbox=(55, 106, 73, 125), gloss=False)
    P(g, "M 61 117 C 30 106 17 66 24 23 C 25 20 28 20 30 23 C 40 50 56 84 70 114 C 68 118 64 119 61 117 Z", "leaf", sh=True, bbox=(10, 20, 78, 124), gloss=True)
    P(g, "M 67 117 C 98 106 111 66 104 23 C 103 20 100 20 98 23 C 88 50 74 84 63.4 112 C 63 116 64.6 118.4 67 117 Z", "leafd", sh=True, bbox=(52, 20, 116, 124), gloss=True)
    # long husk veins, evenly spread between the two edges of each outer leaf and rooted at the stalk
    outer, inner = [(61, 117), (30, 106), (17, 66), (24, 23)], [(70, 114), (56, 84), (40, 50), (30, 23)]
    for sd in (1, -1):
        vn = Shape()
        for k, end in ((0.27, 0.8), (0.52, 0.88), (0.77, 0.8)):
            c = [(a + (b - a) * k, e + (h - e) * k) for (a, e), (b, h) in zip(outer, inner)]
            pts = [bez(*c, 0.05 + (end - 0.05) * j / 6) for j in range(7)]
            vn = vn + Shape().stroke(catmull([(64 + sd * (x - 64), y) for x, y in pts]), 1.3)
        I(g, vn, "#0D696B", op=0.2)
    P(g, leaf_d(64, 119, 64, 52, 14), "leaf", sh=True, bbox=(48, 52, 80, 124), gloss=True)
    I(g, "M 64 116 L 64 64", "#0D696B", w=1.3, op=0.2)
    g.xf = None


@sym("1f336", "hot pepper: a plump red chili with broad shoulders, its body sweeping down and curling up into a pointed tip at the right, capped by a scalloped green calyx with a thick curved stem")
def _(g):
    body = ("M 23 42 C 28 26 48 22 60 32 C 70 41 72 56 80 67 C 88 78 100 82 111 77 C 116 74 121 77 119 83 "
            "C 113 101 90 110 68 101 C 42 91 16 66 23 42 Z")
    P(g, body, "chili", bbox=(18, 24, 122, 106), gloss=False, crown=0.8)
    soft(g, Shape().stroke("M 34 74 C 50 94 76 104 104 92", 9), "#8A1040", 0.4, 4, clip=body)
    # calyx: one cap whose lobes grip the shoulders, then the stem growing out of it
    L(g, "M 34 30 C 30 21 30 14 38 7", 8.5, "leafd", sh=False, bbox=(24, 4, 44, 32))
    P(g, "M 17 43 C 15 29 28 20 41 21 C 55 21 66 29 64 40 C 62 44 57 43 54 38 C 53 46 45 48 42 40 C 40 49 31 50 30 42 C 27 50 18 50 17 43 Z", "leaf", bbox=(15, 20, 65, 50), gloss=True, crown=0.7)


@sym("1fad1", "bell pepper: a green bell pepper with three rounded lobes, soft vertical ridge lines and a thick bent green stem with a pale cut end on top")
def _(g):
    # dipped shoulders around the stem, three rounded lobes at the base
    body = "M 64 40 C 54 30 24 30 19 62 C 15 92 28 119 45 117 C 53 116 57 111 64 112 C 71 111 75 116 83 117 C 100 119 113 92 109 62 C 104 30 74 30 64 40 Z"
    P(g, body, "pepperg", bbox=(15, 30, 113, 119), gloss=True, crown=0.7)
    for d in ("M 46 42 C 38 66 40 96 50 114", "M 82 42 C 90 66 88 96 78 114"):
        soft(g, Shape().stroke(d, 4.5), "#0A5560", 0.35, 2.4, clip=body)
    # sunken stem cavity, flat calyx, short thick bent stem
    soft(g, ell(64, 40, 16, 6), "#0A5560", 0.45, 2.2, clip=body)
    P(g, ell(64, 39, 12, 4.6), "leafd", sh=False, flat=True, bbox=(52, 34, 76, 44))
    stem = "M 59 39 C 58 31 60 23 66 19 C 70 17 76 19 76 24 C 72 26 69 31 69 39 C 66 41 62 41 59 39 Z"
    P(g, stem, "leafd", sh=True, bbox=(58, 17, 76, 41), gloss=True)
    I(g, Shape().fill(ell(73.4, 20.6, 4.6, 2.5)).tf(R(48, 73.4, 20.6)), "#9DE86A", op=0.8, clip=stem)


@sym("1f952", "cucumber: a dark green cucumber with pale stripes and tiny bumps lying diagonally beside a cut slice showing pale green flesh, a ring of seeds and a pale rind")
def _(g):
    import random
    rnd = random.Random(952)
    g.xf = R(-38, 64, 64)
    # tapered, slightly bent body (stem end narrower), dark green with broken pale stripes
    body = catmull([(14, 66), (20, 50), (40, 44), (70, 43), (98, 46), (114, 56), (114, 72), (98, 82), (70, 84), (40, 83), (20, 80)], closed=True)
    P(g, body, "cukedark", bbox=(14, 43, 114, 84), gloss=True, crown=0.7)
    st = Shape()
    for y in (53, 63.5, 74):
        x = 22
        while x < 106:
            ln = rnd.uniform(8, 16)
            st = st + Shape().stroke(f"M {f(x)} {f(y + rnd.uniform(-0.6, 0.6))} L {f(min(106, x + ln))} {f(y)}", 1.8)
            x += ln + rnd.uniform(3, 6)
            if x > 101:
                break
    I(g, st, "#C8FA75", op=0.45, clip=body)
    bumps = Shape()
    for x, y in ((27, 58), (41, 59), (56, 57.6), (72, 58.8), (87, 58), (102, 59), (24, 69), (34, 68), (49, 69.4), (63, 68), (79, 69), (95, 68.4)):
        bumps.disc(x, y, 1.2)
    I(g, bumps, "#0A4D50", op=0.45, clip=body)
    g.xf = None
    # cut slice: thin dark skin ring, pale flesh, translucent 3-lobed seed core with radial seeds
    cx, cy = 88, 88
    ball(g, cx, cy, 31, "cukedark", crown=0.4, gloss=False)
    P(g, circ(cx, cy, 28), "cukeflesh", sh=False, bbox=(cx - 28, cy - 28, cx + 28, cy + 28), gloss=False, crown=0.5)
    core = Shape()
    for i in range(3):
        a_ = i * 120 - 90
        core = core + Shape().fill(ell(cx + 8 * math.cos(math.radians(a_)), cy + 8 * math.sin(math.radians(a_)), 7, 10)).tf(R(a_ + 90, cx + 8 * math.cos(math.radians(a_)), cy + 8 * math.sin(math.radians(a_))))
    I(g, core, "#B8E07A", op=0.55)
    sd = Shape()
    for i in range(3):
        for da in (-28, 0, 28):
            a_ = i * 120 - 90 + da
            r_ = 10 if da == 0 else 9
            x, y = cx + r_ * math.cos(math.radians(a_)), cy + r_ * math.sin(math.radians(a_))
            sd = sd + Shape().fill(ell(x, y, 1.6, 3)).tf(R(a_ + 90, x, y))
    I(g, sd, "#FAFFE0", op=0.95)


@sym("1fadd", "pickle: a whole curved dill pickle along the diagonal in brine-rich green, studded with raised warts with lit tops and dark undersides, both ends rounded")
def _(g):
    import random
    rnd = random.Random(1)
    # chubby, evenly thick curved cylinder with rounded ends (no pod-like point)
    c = [(26, 104), (36, 64), (66, 34), (104, 26)]

    def bz(t):
        u = 1 - t
        return (u ** 3 * c[0][0] + 3 * u * u * t * c[1][0] + 3 * u * t * t * c[2][0] + t ** 3 * c[3][0],
                u ** 3 * c[0][1] + 3 * u * u * t * c[1][1] + 3 * u * t * t * c[2][1] + t ** 3 * c[3][1])

    def nrm(t):
        (x0, y0), (x1, y1) = bz(max(0, t - 0.01)), bz(min(1, t + 0.01))
        nx, ny = -(y1 - y0), (x1 - x0)
        nl = math.hypot(nx, ny) or 1
        return nx / nl, ny / nl
    W = lambda t: 19.7 + 1.5 * math.sin(math.pi * t)
    Lp, Rp = [], []
    for k in range(11):
        t = k / 10
        (x, y), (nx, ny) = bz(t), nrm(t)
        Lp.append((x + nx * W(t), y + ny * W(t))); Rp.append((x - nx * W(t), y - ny * W(t)))

    def cap(t, sgn):  # semicircle from +n to -n bulging along sgn * tangent
        (x, y), (nx, ny) = bz(t), nrm(t)
        tx, ty = ny * sgn, -nx * sgn
        return [(x + W(t) * (nx * math.cos(math.radians(a_)) + tx * math.sin(math.radians(a_))),
                 y + W(t) * (ny * math.cos(math.radians(a_)) + ty * math.sin(math.radians(a_)))) for a_ in range(20, 170, 20)]
    body = catmull(Lp + cap(1, 1) + Rp[::-1] + cap(0, -1)[::-1], closed=True)
    P(g, body, "dill", bbox=(6, 6, 122, 122), gloss=True, crown=0.7)
    # small warts with lit tops and dark undersides, spread by distance so none of them touch
    def on_skin():
        t, side = rnd.uniform(0.02, 0.98), rnd.uniform(-0.78, 0.78)
        (x, y), (nx, ny) = bz(t), nrm(t)
        return x + nx * 20 * side, y + ny * 20 * side
    sh_, top = Shape(), Shape()
    for px, py in spaced(rnd, 17, 13.5, on_skin):
        k = rnd.uniform(0.8, 1.1)
        sh_.fill(ell(px + 0.8, py + 1.6, 3.4 * k, 2.8 * k))
        top.fill(ell(px, py, 3.0 * k, 2.5 * k))
    I(g, sh_, "#2E5226", op=0.5, clip=body)
    I(g, top, "#B8D86A", op=0.85, clip=body)


@sym("1f96c", "leafy green: a ruffled bunch of crisp green lettuce or kale leaves with pale midribs and branching veins in darker and lighter greens")
def _(g):
    def ruffled(cx, base, top, wmax, n=96, amp=3.0, freq=7):
        """Leaf outline from base (bottom) to top with a frilly sinusoidal edge."""
        pts = []
        for k in range(n):
            t = k / n                                     # 0..1 around the outline
            side = 1 if t < 0.5 else -1
            u = (t * 2) if t < 0.5 else (2 - t * 2)       # 0 at base -> 1 at tip -> 0
            y = base + (top - base) * u
            w = wmax * math.sin(math.pi * min(1, u * 0.98)) ** 0.6 * (0.75 + 0.35 * u) * (1 - 0.6 * u ** 6)
            w += amp * abs(math.sin(freq * math.pi * u)) * min(1, u * 4)
            pts.append((cx + side * w, y))
        return catmull(pts, closed=True)
    # five ruffled leaves fanned from a common base; darker at the back, lighter in front
    for ang, ramp, ln in ((-46, "leafd2", 78), (48, "leafd2", 74), (-22, "leafd", 90), (24, "leaf", 86), (-2, "sage", 98)):
        g.xf = R(ang, 64, 118)
        top = 118 - ln
        P(g, ruffled(64, 112, top, 21), ramp, bbox=(40, top, 88, 112), gloss=False, crown=0.6)
        L(g, f"M 64 120 L 64 {top + 12}", 4.2 if ang == 0 else 3.4, "melon", sh=False, flat=True)
        for k in range(3):
            y = 104 - (104 - top) * (0.25 + 0.2 * k)
            I(g, f"M 64 {f(y + 8)} Q 56 {f(y + 2)} 48 {f(y - 6)}", "#F4FFD0", w=1.6, op=0.55)
            I(g, f"M 64 {f(y + 8)} Q 72 {f(y + 2)} 80 {f(y - 6)}", "#F4FFD0", w=1.6, op=0.55)
        g.xf = None


@sym("1f966", "broccoli: a green broccoli crown of three bumpy florets made of tiny rounded buds on a thick pale green stalk that splits into branches")
def _(g):
    P(g, "M 52 120 L 76 120 C 74 100 78 88 92 76 L 80 68 C 74 78 70 84 64 88 C 58 84 52 78 46 68 L 36 76 C 50 88 54 100 52 120 Z", "stalkg", bbox=(36, 66, 94, 120), gloss=False)
    import random
    rnd, rnd2 = random.Random(966), random.Random(967)
    # florets: central disc + ring of bumps (scalloped silhouette), matte, with bud grain
    for cx, cy, r, ramp in ((34, 56, 23, "brocc2"), (94, 56, 23, "brocc2"), (64, 38, 27, "brocc")):
        fl = Shape().disc(cx, cy, r * 0.8)
        bumps = []
        for k in range(10):
            a_ = math.radians(k * 36 + rnd.uniform(-6, 6))
            bx, by, br = cx + r * 0.7 * math.cos(a_), cy + r * 0.7 * math.sin(a_), r * (0.34 + rnd.uniform(-0.04, 0.04))
            fl.disc(bx, by, br)
            bumps.append((bx, by, br))
        P(g, fl, ramp, bbox=(cx - r - 4, cy - r - 4, cx + r + 4, cy + r + 4), gloss=False, crown=0.6)
        shade = Shape()
        for bx, by, br in bumps:
            shade = shade + Shape().stroke(arc(bx, by, br * 0.78, 20, 120), 2.2)
        for k in range(4):
            a_ = math.radians(k * 90 + 45)
            ix, iy = cx + r * 0.32 * math.cos(a_), cy + r * 0.32 * math.sin(a_)
            shade = shade + Shape().stroke(arc(ix, iy, r * 0.26, 20, 120), 2.0)
        I(g, shade, "#0B3F38", op=0.35)
        for _ in range(int(r * 1.6) * 2):  # keeps the crown outline of the next floret, which draws from the same stream
            rnd.random()
        discs = [(cx, cy, r * 0.8)] + bumps

        def bud():
            while True:
                x, y = rnd2.uniform(cx - r, cx + r), rnd2.uniform(cy - r, cy + r)
                if any(math.hypot(x - a, y - b) < c - 2 for a, b, c in discs):
                    return x, y
        grain = Shape()
        for x, y in spaced(rnd2, int(r * 1.6), r * 0.2, bud):
            grain.disc(x, y, 0.95)
        I(g, grain, "#C8F08A", op=0.45)


@sym("1f9c4", "garlic: a plump white garlic bulb with a pointed twisted top, curved clove seams running from tip to base, faint purple streaks and a tuft of root hairs below")
def _(g):
    # root plate + short wavy root hairs
    hairs = Shape()
    for x, dx in ((52, -6), (57, -3), (62, -1), (66, 1), (71, 3), (76, 6)):
        hairs = hairs + Shape().stroke(f"M {x} 112 Q {f(x + dx * 0.3 - 1.5)} 117 {f(x + dx)} 122", 1.6)
    I(g, hairs, "#C8A878", op=0.9)
    P(g, ell(64, 112, 14, 4), "ginger", sh=False, flat=True, bbox=(50, 108, 78, 116))
    # lobed bulb: each clove bulges at the silhouette
    body = catmull([(62.9, 8.4), (61.4, 21), (54, 32), (34, 42), (20, 60), (17, 82), (26, 102), (44, 113), (64, 115),
                    (84, 113), (102, 102), (111, 82), (108, 60), (94, 42), (74, 32), (66.6, 21), (65.1, 8.4)], closed=True)
    P(g, body, "garlic", hem="#8FA6E8", bbox=(14, 8, 114, 115), gloss=True, crown=0.7)
    # clove seams rise from the root plate and thin out into the twisted neck
    for (p0, p1, p2, p3), dx in ((((63.4, 17), (62.5, 38), (22, 64), (46, 112)), 1), (((64, 15), (64, 50), (63, 90), (64, 114)), 1), (((64.6, 17), (65.5, 38), (106, 64), (82, 112)), -1)):
        soft(g, Shape().fill(taper_d(p0, p1, p2, p3, 1, 5)).tf(T(dx * 1.8, 0)), "#9C86C8", 0.5, 1.8, clip=body)
        I(g, Shape().fill(taper_d(p0, p1, p2, p3, 0.3, 1.5)).tf(T(-dx * 1.6, 0)), "#FFFFFF", op=0.8, clip=body)
    for a_, b_, c_, d_ in (((50, 114), (36, 104), (31, 86), (36, 64)), ((79, 114), (95, 104), (100, 88), (97, 72))):
        soft(g, taper_d(a_, b_, c_, d_, 6.5, 0.6), "#DF8FD0", 0.45, 2, clip=body)


@sym("1f9c5", "onion: a round golden-brown onion with papery curved layer lines, a dry curled tip at the top and a small tuft of roots at the base")
def _(g):
    hairs = Shape()
    for x, dx in ((53, -7), (57, -4), (61, -2), (64, 0), (67, 2), (71, 4), (75, 7)):
        hairs = hairs + Shape().stroke(f"M {x} 113 Q {f(x + dx * 0.3 + 1.5)} 118 {f(x + dx)} 122", 1.5)
    I(g, hairs, "#B08458", op=0.9)
    body = "M 64 16 C 66 28 72 36 84 42 C 108 54 114 78 100 98 C 90 112 76 116 64 116 C 52 116 38 112 28 98 C 14 78 20 54 44 42 C 56 36 62 28 64 16 Z"
    P(g, body, "onion", bbox=(16, 16, 112, 116), gloss=True, crown=0.7)
    # papery layer lines: soft shadow with a light edge beside it
    for (p0, p1, p2, p3), dx in ((((63.4, 22), (62.8, 42), (18, 64), (54, 114)), 1), (((63.8, 22), (62, 46), (50, 84), (62, 116)), 1),
                                 (((64.2, 22), (66, 46), (78, 84), (66, 116)), -1), (((64.6, 22), (65.2, 42), (110, 64), (74, 114)), -1)):
        soft(g, Shape().fill(taper_d(p0, p1, p2, p3, 0.6, 3.6)).tf(T(dx * 1.2, 0)), "#8A4A3A", 0.38, 1.4, clip=body)
        I(g, Shape().fill(taper_d(p0, p1, p2, p3, 0.3, 1.2)).tf(T(-dx * 1.2, 0)), "#FFE6B4", op=0.6, clip=body)
    P(g, ell(64, 113, 11, 3.5), "ginger", sh=False, flat=True, bbox=(53, 109, 75, 117), clip=body)
    # dry tip growing out of the neck and curling: its foot follows the neck outline
    P(g, "M 60.6 27 C 62 21 62 13 64 8 C 66 5 71 5 72 8 C 70 9 67 10 66.5 14 C 66.2 19 66.4 23 67.6 27 C 66 24.4 65 23.6 64.2 23.6 C 63 23.6 61.8 24.6 60.6 27 Z", "onion", sh=False, flat=True, bbox=(60, 4, 72, 27))


@sym("1f95c", "peanuts: a whole tan peanut shell with a shallow waist and short dimples, and in front of it an opened half shell holding two red-brown nuts")
def _(g):
    rel = [(-46, 0), (-42, -14), (-29, -21), (-14, -18), (0, -15), (14, -18), (29, -21), (42, -13), (46, 1), (41, 15), (28, 21.5), (14, 19), (0, 15.5), (-14, 19), (-29, 21), (-42, 14)]
    hull = catmull(rel, closed=True)
    at = lambda cx, cy, deg: mm(T(cx, cy), mm(R(deg, 0, 0), S(1.02, 1.02, 0, 0)))
    g.xf = at(47.5, 53, -58)
    P(g, hull, "pnut", bbox=(-46, -21, 46, 22))
    dimples = Shape()
    for x, y, w in ((-33, -9, 10), (-17, -11, 8), (-34, 6, 9), (-20, 3, 9), (-26, 14, 7), (18, -11, 8), (34, -8, 9), (21, 3, 9), (35, 7, 8), (24, 14, 7), (0, -5, 6), (0, 6, 6)):
        dimples.fill(rr(x - w / 2, y - 2.6, w, 5.2, 2.6))
    I(g, dimples, "#B98650", op=0.6)
    g.xf = at(76, 78, -32)
    P(g, hull, "pnut", bbox=(-46, -21, 46, 22))
    hollow = catmull([(x * .89, y * .8) for x, y in rel], closed=True)
    P(g, hollow, "crumb", sh=False, bbox=(-46, -21, 46, 22))
    soft(g, Shape().stroke(hollow, 5), "#A8703E", 0.55, 1.6, clip=hollow)
    for x in (-21.5, 21.5):
        nut = ell(x, 0, 16.5, 12.6)
        P(g, nut, "pskin", bbox=(x - 16.5, -12.6, x + 16.5, 12.6), shadow=RAMPS["pnut"]["deep"])
        # veins of the red skin run from end to end
        I(g, f"M {x - 18} -1 Q {x - 4} -6 {x + 18} 0 M {x - 18} 6 Q {x - 2} 3 {x + 18} 7", "#6E2E2A", w=1.3, op=0.35, clip=nut)
    g.xf = None


@sym("1fad8", "beans: three smooth kidney beans, red, dark brown and speckled cream, each with one hollow side and a pale hilum, lying at different angles")
def _(g):
    kidney = [("M", -30, 3), ("C", -32, -13, -21, -21, -11, -18), ("C", -4, -16, -4, -10, 0, -10), ("C", 4, -10, 4, -16, 11, -18),
              ("C", 21, -21, 32, -13, 30, 3), ("C", 28, 17, 15, 22, 0, 22), ("C", -15, 22, -28, 17, -30, 3)]

    def bean(cx, cy, ang, k, ramp):
        ca, sa = math.cos(math.radians(ang)), math.sin(math.radians(ang))
        at = lambda x, y: f"{f(cx + k * (x * ca - y * sa))} {f(cy + k * (x * sa + y * ca))}"
        d = " ".join(c[0] + " " + " ".join(at(c[i], c[i + 1]) for i in range(1, len(c), 2)) for c in kidney) + " Z"
        r = 31 * k
        P(g, d, ramp, sh=True, bbox=(cx - r, cy - r, cx + r, cy + r), gloss=False)
        return d, at
    for cx, cy, ang, k, ramp, hil in ((41, 37, 140, 1.08, "bean_r", "#FFE4D4"), (93, 63, -82, 1.08, "choc", "#F6D8C4"), (46, 93, 12, 1.12, "bean_p", "#FFF6E4")):
        d, at = bean(cx, cy, ang, k, ramp)
        if ramp == "bean_p":
            sp = Shape()
            for x, y, rx in ((-20, 4, 3), (-9, 13, 2.2), (6, 9, 3.2), (19, 3, 2.4), (14, 15, 2), (-4, 4, 1.8), (22, -8, 2), (-22, -9, 2.2)):
                px, py = map(float, at(x, y).split())
                sp = sp + Shape().fill(ell(px, py, rx * 1.1, rx * .75)).tf(R(ang + x * 2, px, py))
            I(g, sp, "#A8403A", op=0.7, clip=d)
        I(g, f"M {at(-7, -6)} Q {at(0, -2)} {at(7, -6)}", hil, w=4.6)


@sym("1f330", "chestnut: a mahogany chestnut with a rounded body, faint streaks running down from a pointed top tuft, a paler tan patch at the base, with a smaller second chestnut beside it")
def _(g):
    def nut(cx, cy, s):
        g.xf = S(s, s, cx, cy)
        body = f"M {cx} {cy - 44} C {cx + 8} {cy - 36} {cx + 30} {cy - 24} {cx + 38.8} {cy + 2} C {cx + 46} {cy + 26} {cx + 28} {cy + 42} {cx} {cy + 42} C {cx - 28} {cy + 42} {cx - 46} {cy + 26} {cx - 38.8} {cy + 2} C {cx - 30} {cy - 24} {cx - 8} {cy - 36} {cx} {cy - 44} Z"
        # the brown ends just inside the pale base: running on to the shared outline, it shows as a hairline there
        a, b, c, d = (38.8, 2), (46, 26), (28, 42), (0, 42)
        t = 0.66
        mid = lambda p, q: (p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * t)
        ab, bc, cd = mid(a, b), mid(b, c), mid(c, d)
        abc, end = mid(ab, bc), mid(mid(ab, bc), mid(bc, cd))
        at = lambda *ps: " ".join(f"{f(cx + x)} {f(cy + y)}" for x, y in ps)
        left = lambda p: (-p[0], p[1])
        brown = (f"M {at((0, -44))} C {at((8, -36), (30, -24), a)} C {at(ab, abc, end)} L {at((end[0] - 4, 36), (4 - end[0], 36), left(end))} "
                 f"C {at(left(abc), left(ab), left(a))} C {at((-30, -24), (-8, -36), (0, -44))} Z")
        P(g, brown, "nut", bbox=(cx - 46, cy - 44, cx + 46, cy + 42), gloss=True, crown=0.7)
        receive(g, body)
        # faint shell streaks run from the tip down under the base scar
        st = Shape()
        for k in (-27, -8, 16):
            st = st + Shape().stroke(f"M {cx} {cy - 43} C {f(cx + k * 0.7)} {cy - 26} {f(cx + k * 1.25)} {cy + 4} {f(cx + k * 0.8)} {cy + 36}", 1.4)
        I(g, st, "#42202A", op=0.2, clip=body)
        # matte tan base scar following the bottom curve, soft upper boundary
        P(g, ell(cx, cy + 42, 34, 13), "pnut", sh=False, bbox=(cx - 34, cy + 29, cx + 34, cy + 55), flat=True, clip=body)
        soft(g, Shape().stroke(arc(cx, cy + 42, 34, 190, 350, ry=13), 3), "#7A3A2A", 0.35, 1.4, clip=body)
        tuft = Shape()
        for dx, h in ((-2.5, 6), (0, 8), (2.5, 6)):
            tuft = tuft + Shape().stroke(f"M {cx} {cy - 42} Q {cx + dx * 0.5} {cy - 42 - h * 0.6} {cx + dx} {cy - 42 - h}", 1.6)
        I(g, tuft, "#D8A878")
        g.xf = None
    nut(46, 70, 0.86)
    nut(90, 84, 0.58)


@sym("1fada", "ginger root: a knobbly tan ginger rhizome branching into thick fingers with soft swellings, faint ring lines and one pale yellow cut end")
def _(g):
    # each finger is one smooth tube with a round end; chains of discs left small bumps along the outline
    fingers = [((22, 70), (60, 74), 16, (2,)), ((58, 72), (94, 44), 14, (3,)), ((56, 76), (72, 106), 13, (3, 5)), ((76, 70), (110, 84), 12, (2, 4)), ((40, 72), (34, 100), 10.5, (4,))]
    root, rings = Shape(), Shape()
    for i, ((x0, y0), (x1, y1), w, at_k) in enumerate(fingers):
        ease = lambda t: t * t * (3 - 2 * t)  # level at both ends, so the tube runs into its end discs without a kink
        rad = lambda t: w * (0.84 + 0.17 * math.sin(ease(t) * math.pi * 2.4 + i)) * (1 - 0.18 * ease(t))
        at = lambda t: (x0 + (x1 - x0) * t, y0 + (y1 - y0) * t)
        root.fill(tube_outline_d([(at(0), at(1 / 3), at(2 / 3), at(1))], [(k / 12, 2 * rad(k / 12)) for k in range(13)]))
        root.disc(*at(0), rad(0)).disc(*at(1), rad(1))
        a = math.atan2(y1 - y0, x1 - x0) + math.pi / 2
        for k in at_k:
            (x, y), r = at(k / 6), rad(k / 6) * 0.9
            dx, dy = math.cos(a) * r, math.sin(a) * r
            rings.stroke(f"M {f(x - dx)} {f(y - dy)} Q {f(x + 2.5 * math.sin(a))} {f(y - 2.5 * math.cos(a))} {f(x + dx)} {f(y + dy)}", 1.3)
    P(g, root, "ginger", bbox=(6, 26, 122, 124))
    I(g, rings, "#8A5A3A", op=0.35)
    # one fibrous cut end
    cx, cy = 94, 44
    P(g, Shape().fill(ell(cx, cy, 9, 7)).tf(R(-40, cx, cy)), "gingercut", sh=False, flat=True, bbox=(cx - 9, cy - 9, cx + 9, cy + 9))
    fib = Shape()
    for dx, dy, r in ((-3.6, 1.8, 0.9), (-1.4, -2.6, 0.7), (0.4, 0.6, 1), (3.8, -2.4, 0.8), (2.6, 1.6, 0.6), (-0.8, 3.6, 0.8), (-4.6, -0.8, 0.6)):
        fib.disc(cx + dx, cy + dy, r)
    I(g, fib, "#D8A040", op=0.6)
    I(g, Shape().stroke(ell(cx, cy, 9, 7), 1.6).tf(R(-40, cx, cy)), "#C58A52", op=0.8)


@sym("1fadb", "pea pod: an open curved green pod showing a row of five round green peas inside a pale lining, one long vein along the front wall, with a curling stem and a small leaf")
def _(g):
    rot = R(-22, 64, 66)
    g.xf = rot
    # slim back valve, pale lining, five peas along the seam, then the front valve cradling them
    P(g, "M 8 68 C 30 40 92 36 121 57 C 100 68 40 70 8 68 Z", "leafd2", bbox=(8, 36, 120, 68), gloss=False, crown=0.5)
    P(g, "M 14 68 C 40 56 90 52 114 60 C 96 74 42 80 14 68 Z", "melon", sh=False, flat=True, bbox=(14, 52, 114, 80))
    seam = lambda x: 66 - (x - 14) * 0.06
    for i, x in enumerate((28, 46, 64, 82, 99)):
        r = 10.2 - abs(i - 2) * 0.6
        ball(g, x, seam(x) - 1, r, "gapple", crown=0.6, sh=True)
    front = "M 8 68 C 34 66 92 62 121 57 C 112 88 44 104 8 68 Z"
    P(g, front, "leaf", bbox=(8, 58, 120, 98), gloss=True, crown=0.6)
    I(g, "M 8 68 C 40 89 96 85 121 57", "#0D696B", w=1.4, op=0.28, clip=front)
    g.xf = None
    # stem end: small calyx, curling tendril and a leaf, all at the left tip
    tx, ty = apply(rot, 9, 68)
    for a_ in (-60, -10, 40):
        g.xf = R(a_, tx, ty)
        P(g, leaf_d(tx, ty, tx - 12, ty, 3.6), "leafd", sh=False, flat=True, gloss=False, bbox=(tx - 13, ty - 4, tx, ty + 4))
    g.xf = None
    L(g, f"M {f(tx)} {f(ty)} C {f(tx - 8)} {f(ty + 8)} {f(tx - 4)} {f(ty + 20)} {f(tx + 6)} {f(ty + 18)} C {f(tx + 10)} {f(ty + 16)} {f(tx + 8)} {f(ty + 11)} {f(tx + 4)} {f(ty + 12)}", 2.6, "leafd", sh=False, flat=True)
    leaf2(g, tx - 2, ty - 2, tx + 8, ty - 30, 7, ramp="leafd")


@sym("1f344-200d-1f7eb", "brown mushroom: a mushroom with a chestnut-brown domed cap with pale oval spots, brown gills under the rim and a cream stem, standing between small tufts of grass")
def _(g):
    # a small tuft of grass blades (no flat green plate, no shadow outside the glyph)
    for x0, x1, h, ramp in ((34, 28, 22, "leafd"), (40, 44, 26, "leaf"), (88, 94, 24, "leafd"), (82, 78, 18, "leaf"), (46, 40, 16, "leafd")):
        P(g, f"M {x0 - 3} 117 Q {x0} {117 - h * 0.6} {x1} {117 - h} Q {x0 + 2} {117 - h * 0.5} {x0 + 3} 117 Z", ramp, sh=False, flat=True, gloss=False, bbox=(x0 - 4, 117 - h, x0 + 8, 117))
    # stem, slightly flared at the base
    P(g, "M 50 72 C 48 92 48 106 43 116 C 54 118 74 118 85 116 C 80 106 80 92 78 72 Z", "cream2", hem=True, bbox=(42, 70, 86, 118), crown=0.5)
    # gill underside: darker inset ellipse with radial gill lines, then the cap
    P(g, ell(64, 73, 45, 8), "gill", sh=False, bbox=(14, 66, 114, 82), flat=True)
    gills = Shape()
    for k in range(-9, 10):
        gills = gills + Shape().stroke(f"M {f(64 + k * 3.9)} 82 L {f(64 + k * 5)} 70", 1.0)
    I(g, gills, "#4A2030", op=0.4, clip=ell(64, 73, 45, 8))
    P(g, "M 10 66 C 10 30 36 10 64 10 C 92 10 118 30 118 66 C 118 74 104 74 64 72 C 24 74 10 74 10 66 Z", "mush", bbox=(10, 10, 118, 74), gloss=True, crown=0.7)
    for x, y, r in ((36, 40, 5.5), (64, 26, 5), (86, 42, 6), (54, 56, 4.4), (96, 62, 4), (24, 60, 3.6)):
        I(g, Shape().fill(ell(x, y, r, r * .75)), "#FFE3B8", op=0.85)


@sym("1fadc", "root vegetable: a round magenta-purple beet with a long curling tap root and green leaf stalks with red-pink stems and veins rising from the top")
def _(g):
    # broad leaves on curved magenta stems, fanned from the crown
    for ang, ln, ramp in ((-38, 40, "leafd2"), (36, 38, "leafd2"), (-4, 44, "leafd")):
        g.xf = R(ang, 64, 52)
        L(g, "M 64 54 C 63 46 64 38 64 30", 4.2, "beet", sh=False, flat=True)
        lf = leaf_d(64, 34, 64, 34 - ln, 14)
        P(g, lf, ramp, sh=True, gloss=False, bbox=(50, 34 - ln, 78, 34))
        vn = Shape().stroke(f"M 64 34 L 64 {36 - ln}", 1.8)
        for k in (0.3, 0.55, 0.78):
            y = 34 - ln * k
            vn = vn + Shape().stroke(f"M 64 {f(y)} L 57 {f(y - 5)} M 64 {f(y)} L 71 {f(y - 5)}", 1.1)
        I(g, vn, "#C9306E", op=0.6, clip=lf)
        g.xf = None
    # turnip-shaped beet tapering into the root
    body = catmull([(64, 48), (84, 50), (98, 64), (99, 84), (88, 102), (72, 113), (64, 116), (56, 113), (40, 102), (29, 84), (30, 64), (44, 50)], closed=True)
    # the curling tap root is one piece with the bulb, so no seam shows where it leaves
    P(g, Shape().fill(body).stroke("M 64 110 C 64 117 63 120 67 122", 3.4), "beet", bbox=(29, 48, 99, 116), gloss=True, crown=0.7)
    # short root rings wrap in from alternating edges near the tip
    I(g, "M 33 95 Q 45 104 55 103 M 95 98 Q 82 107.5 72.5 106.5 M 46 106 Q 56 112 63 111", "#8C1F5A", w=1.2, op=0.5, clip=body)
    soft(g, ell(64, 52, 14, 4), "#4E1250", 0.35, 1.8, clip=body)
