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
RAMPS["bean_r"] = dict(highlight="#E8806A", core="#A8283A", falloff="#6E1A38", deep="#3A1030", bounce="#D0506A")
RAMPS["bean_p"] = dict(highlight="#FFE8C8", core="#E8B88A", falloff="#C07A58", deep="#7A3A3A", bounce="#E8806A")
RAMPS["mush"] = dict(highlight="#E8B488", core="#B8683E", falloff="#8A3E30", deep="#4A2030", bounce="#C86870")
RAMPS["chili"] = dict(highlight="#FFB090", core="#FF3B30", falloff="#D01A3C", deep="#8A1040", bounce="#FF78A8")
RAMPS["cornd"] = dict(highlight="#FFD870", core="#F0A830", falloff="#D07E22", deep="#9A5420", bounce="#FF9E6B")
RAMPS["corn"] = dict(highlight="#FFFBC0", core="#FFE040", falloff="#FFB420", deep="#D87A1E", bounce="#FF9E6B")


@sym("1f951", "avocado: a halved avocado tilted with dark green rough skin, a creamy yellow-to-green flesh and a large glossy brown pit in the lower centre")
def _(g):
    AV = "M 64 8 C 86 8 90 34 96 54 C 110 70 114 94 102 108 C 90 122 38 122 26 108 C 14 94 18 70 32 54 C 38 34 42 8 64 8 Z"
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
    spec(g, 55, 81, 5, 2.8, -40, 0.85)


@sym("1f346", "eggplant: a glossy deep purple eggplant with a fat rounded body and a curved neck, tilted, capped with a green spiky calyx and a short green stem")
def _(g):
    g.xf = R(30, 64, 70)
    # smooth curved teardrop: narrow neck at the top, fat round belly bending slightly left
    body = catmull([(64, 26), (73, 30), (78, 44), (84, 62), (92, 82), (92, 102), (80, 116), (60, 120), (42, 112),
                    (36, 94), (42, 74), (50, 56), (54, 40), (57, 30)], closed=True)
    P(g, body, "aubergine", bbox=(36, 26, 92, 120), gloss=True, crown=0.7)
    I(g, "M 50 74 C 46 84 46 94 50 102", "#FFFFFF", w=4, op=0.65)
    # calyx: five sepals drooping over the shoulders around a centred cap, then a slim curved stem
    for a_, ln in ((-70, 22), (-36, 26), (0, 24), (36, 26), (70, 22)):
        g.xf = mm(R(30, 64, 70), R(a_, 65, 30))
        P(g, leaf_d(65, 28, 65, 28 + ln, 6.5), "leaf", sh=False, bbox=(57, 26, 73, 28 + ln), gloss=False, flat=True)
    g.xf = R(30, 64, 70)
    P(g, ell(65, 29, 11, 6), "leafd", sh=False, flat=True, bbox=(54, 23, 76, 35))
    stalk(g, "M 65 28 C 65 22 66 16 70 12", 6, "leafd")
    g.xf = None


@sym("1f954", "potato: a lumpy golden-brown potato with a few dark eyes and small speckles, tilted, with a glossy highlight")
def _(g):
    import random
    rnd = random.Random(954)
    # oblong lumpy kidney, matte skin, tilted -16 deg
    g.xf = R(-16, 64, 66)
    pts = [(12, 66), (20, 46), (40, 36), (64, 35), (88, 32), (108, 40), (118, 60), (112, 82), (92, 97), (66, 99), (42, 100), (20, 88)]
    body = catmull(pts, closed=True)
    P(g, body, "spud", gloss=False, crown=0.6, bbox=(12, 32, 118, 100))
    soft(g, ell(46, 50, 22, 9), "#FFF0D0", 0.45, 4, clip=body)
    # eyes: tiny crescent notches with a pale lip below (no dot-over-line pairs that could read as faces)
    for x, y, a_ in ((34, 62, -10), (70, 54, 15), (96, 70, -25), (58, 82, 5)):
        I(g, Shape().stroke(arc(x, y, 3.6, 200, 340), 2.0).tf(R(a_, x, y)), "#6E3A26", op=0.8)
        I(g, Shape().stroke(arc(x, y + 1.6, 3.6, 210, 330), 1.2).tf(R(a_, x, y)), "#FFE6B8", op=0.6)
    sp = Shape()
    for _ in range(26):
        sp.disc(rnd.uniform(22, 108), rnd.uniform(44, 90), rnd.uniform(0.7, 1.3))
    I(g, sp, "#8A5A3A", op=0.5, clip=body)
    g.xf = None


@sym("1f955", "carrot: a long orange tapering carrot tilted diagonally with horizontal ridge lines, a rounded top and three feathery green leaves")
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
    body = "M 44 38 C 44 28 84 28 84 38 C 84 70 74 100 66.5 121 C 65.5 124 62.5 124 61.5 121 C 54 100 44 70 44 38 Z"
    P(g, body, "carrot", bbox=(44, 28, 84, 124), gloss=True, crown=0.7)
    # short alternating ridge creases that wrap the root
    for y, x0, w in ((48, 50, 13), (60, 64, 12), (72, 52, 10), (84, 64, 9), (96, 56, 7), (106, 64, 5)):
        I(g, f"M {f(x0 - w / 2)} {y} q {f(w / 2)} 3 {f(w)} 0", "#C2402E", w=2.0, op=0.5, clip=body)
    I(g, "M 52 44 C 52 62 56 76 60 88", "#FFFFFF", w=3.4, op=0.55)
    g.xf = None


@sym("1f33d", "ear of corn: a yellow corn cob packed with rows of plump kernels, wrapped at the base in two green husk leaves, tilted")
def _(g):
    g.xf = R(30, 64, 66)
    cob = "M 64 6 C 88 6 94 40 92 70 C 90 96 76 108 64 108 C 52 108 38 96 36 70 C 34 40 40 6 64 6 Z"
    P(g, cob, "cornd", bbox=(34, 6, 94, 108), gloss=False, crown=0.5)
    # plump lit kernels on the darker cob; columns foreshorten toward the edges (cylinder wrap)
    ks, sp = Shape(), Shape()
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
            if math.cos(th) > 0.5:
                sp.disc(x - w * 0.18, y - 1.8, 1.0)
    P(g, ks, "corn", sh=False, bbox=(34, 6, 94, 108), gloss=True, crown=0.7, clip=cob)
    I(g, sp, "#FFFFFF", op=0.7, clip=cob)
    P(g, leaf_d(64, 120, 28, 52, 16), "leaf", sh=True, bbox=(14, 52, 78, 124), gloss=True)
    P(g, leaf_d(64, 120, 100, 52, 16), "leafd", sh=True, bbox=(52, 52, 112, 124), gloss=True)
    P(g, leaf_d(64, 122, 64, 70, 11), "leaf", sh=True, bbox=(50, 70, 78, 124), gloss=True)
    I(g, "M 46 22 C 44 40 44 56 46 72", "#FFFFFF", w=3.2, op=0.65)
    g.xf = None


@sym("1f336", "hot pepper: a glossy red chili pepper curving from a green cap at the upper left down to a pointed tip at the lower right, with a curled green stem")
def _(g):
    # slender chili: outline offset from a curving centreline (cubic) with a tapering width
    c = [(34, 44), (78, 44), (104, 70), (100, 116)]

    def bz(t):
        u = 1 - t
        x = u ** 3 * c[0][0] + 3 * u * u * t * c[1][0] + 3 * u * t * t * c[2][0] + t ** 3 * c[3][0]
        y = u ** 3 * c[0][1] + 3 * u * u * t * c[1][1] + 3 * u * t * t * c[2][1] + t ** 3 * c[3][1]
        return x, y
    L_, R_ = [], []
    for k in range(13):
        t = k / 12
        (x0, y0), (x1, y1) = bz(max(0, t - 0.01)), bz(min(1, t + 0.01))
        nx, ny = -(y1 - y0), (x1 - x0)
        nl = math.hypot(nx, ny) or 1
        w = 15 * (1 - t) ** 0.75 * (0.85 + 0.15 * math.sin(math.pi * min(1, t * 2))) + 0.8
        x, y = bz(t)
        L_.append((x + nx / nl * w, y + ny / nl * w))
        R_.append((x - nx / nl * w, y - ny / nl * w))
    body = catmull(L_ + R_[::-1], closed=True)
    P(g, body, "chili", bbox=(16, 26, 118, 118), gloss=True, crown=0.7)
    hl = []
    for k in range(2, 9):
        t = k / 14
        (x0, y0), (x1, y1) = bz(max(0, t - 0.01)), bz(min(1, t + 0.01))
        nx, ny = -(y1 - y0), (x1 - x0)
        nl = math.hypot(nx, ny) or 1
        w = 15 * (1 - t) ** 0.75 * 0.5
        x, y = bz(t)
        hl.append((x - nx / nl * w, y - ny / nl * w))
    I(g, catmull(hl), "#FFFFFF", w=3.2, op=0.6, clip=body)
    # calyx cap with three sepals wrapping the shoulder, then a curled stem
    P(g, ell(32, 44, 9, 15), "leaf", sh=True, bbox=(23, 29, 41, 59), gloss=False, flat=True)
    for a_ in (-40, 0, 40):
        g.xf = R(a_, 32, 44)
        P(g, leaf_d(36, 44, 50, 44, 5), "leaf", sh=False, bbox=(36, 39, 50, 49), gloss=False, flat=True)
    g.xf = None
    L(g, "M 30 40 C 22 30 22 18 32 12", 6, "leafd", sh=True, flat=True)


@sym("1fad1", "bell pepper: a glossy green bell pepper with three rounded lobes, soft vertical ridge lines and a thick pale green stem on top")
def _(g):
    # dipped shoulders around the stem, three rounded lobes at the base
    body = "M 64 40 C 54 30 24 30 19 62 C 15 92 28 119 45 117 C 53 116 57 111 64 112 C 71 111 75 116 83 117 C 100 119 113 92 109 62 C 104 30 74 30 64 40 Z"
    P(g, body, "pepperg", bbox=(15, 30, 113, 119), gloss=True, crown=0.7)
    for d in ("M 46 42 C 38 66 40 96 50 114", "M 82 42 C 90 66 88 96 78 114"):
        soft(g, Shape().stroke(d, 4.5), "#0A5560", 0.35, 2.4, clip=body)
    I(g, "M 28 66 C 28 54 32 48 38 44", "#FFFFFF", w=4, op=0.75)
    # sunken stem cavity, flat calyx, short thick bent stem
    soft(g, ell(64, 40, 16, 6), "#0A5560", 0.45, 2.2, clip=body)
    P(g, ell(64, 39, 12, 4.6), "leafd", sh=False, flat=True, bbox=(52, 34, 76, 44))
    P(g, "M 59 39 C 58 31 60 23 66 19 C 70 17 76 19 76 24 C 72 26 69 31 69 39 C 66 41 62 41 59 39 Z", "leafd", sh=True, bbox=(58, 17, 76, 41), gloss=True)
    I(g, Shape().fill(ell(72, 21.5, 4, 2.6)).tf(R(-25, 72, 21.5)), "#9DE86A", op=0.8)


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
    I(g, st, "#C8FA75", op=0.45, clip=body)
    bumps = Shape()
    for _ in range(14):
        bumps.disc(rnd.uniform(24, 106), rnd.uniform(50, 78), 1.2)
    I(g, bumps, "#0A4D50", op=0.45, clip=body)
    I(g, "M 28 51 L 70 49", "#FFFFFF", w=3.2, op=0.6)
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
    spec(g, cx - 14, cy - 15, 5, 2.2, -40, 0.7)


@sym("1fadd", "pickle: a whole curved dill pickle along the diagonal in brine-rich green, studded with six chunky raised warts with lit tops and dark undersides, a glossy brine highlight and a small stem nub")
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
    W = lambda t: 20 + 2.5 * math.sin(math.pi * t)
    Lp, Rp = [], []
    for k in range(11):
        t = k / 10
        (x, y), (nx, ny) = bz(t), nrm(t)
        Lp.append((x + nx * W(t), y + ny * W(t))); Rp.append((x - nx * W(t), y - ny * W(t)))

    def cap(t, sgn):  # semicircle from +n to -n bulging along sgn * tangent
        (x, y), (nx, ny) = bz(t), nrm(t)
        tx, ty = ny * sgn, -nx * sgn
        return [(x + W(t) * (nx * math.cos(math.radians(a_)) + tx * math.sin(math.radians(a_))),
                 y + W(t) * (ny * math.cos(math.radians(a_)) + ty * math.sin(math.radians(a_)))) for a_ in (45, 90, 135)]
    cap1 = cap(1, 1)
    body = catmull(Lp + cap1 + Rp[::-1] + cap(0, -1)[::-1], closed=True)
    cap1 = cap1[1]
    P(g, body, "dill", bbox=(6, 6, 122, 122), gloss=True, crown=0.7)
    # small warts with lit tops and dark undersides
    sh_, top = Shape(), Shape()
    for k in range(16):
        t = 0.06 + 0.88 * (k + rnd.uniform(-0.3, 0.3)) / 15
        side = rnd.uniform(-0.75, 0.75)
        (x, y), (nx, ny) = bz(t), nrm(t)
        px, py = x + nx * 20 * side, y + ny * 20 * side
        sh_.fill(ell(px + 0.8, py + 1.6, 3.4, 2.8))
        top.fill(ell(px, py, 3.0, 2.5))
    I(g, sh_, "#2E5226", op=0.5, clip=body)
    I(g, top, "#B8D86A", op=0.85, clip=body)
    for t0, t1, off in ((0.25, 0.45, 0.35), (0.6, 0.8, -0.3)):
        pts = [(bz(t)[0] + nrm(t)[0] * 20 * off, bz(t)[1] + nrm(t)[1] * 20 * off) for t in (t0, (t0 + t1) / 2, t1)]
        I(g, catmull(pts), "#2E5226", w=1.4, op=0.35, clip=body)
    hl = [(bz(t)[0] - nrm(t)[0] * 11, bz(t)[1] - nrm(t)[1] * 11) for t in (0.12, 0.3, 0.5)]
    I(g, catmull(hl), "#FFFFFF", w=3.2, op=0.55, clip=body)
    P(g, circ(cap1[0] - 6, cap1[1] + 3, 3.4), "dill", sh=False, flat=True)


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
    I(g, "M 52 40 C 54 32 58 28 64 26", "#FFFFFF", w=3, op=0.5)


@sym("1f966", "broccoli: a green broccoli crown of three bumpy florets made of tiny rounded buds on a thick pale green stalk that splits into branches")
def _(g):
    P(g, "M 52 120 L 76 120 C 74 100 78 88 92 76 L 80 68 C 74 78 70 84 64 88 C 58 84 52 78 46 68 L 36 76 C 50 88 54 100 52 120 Z", "stalkg", bbox=(36, 66, 94, 120), gloss=False)
    I(g, "M 58 118 C 58 104 62 94 64 88", "#FFFFFF", w=2.6, op=0.5)
    import random
    rnd = random.Random(966)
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
        grain = Shape()
        for _ in range(int(r * 1.6)):
            ang, rad = rnd.uniform(0, 2 * math.pi), r * math.sqrt(rnd.uniform(0, 0.85))
            grain.disc(cx + rad * math.cos(ang), cy + rad * math.sin(ang), 0.95)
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
    body = catmull([(64, 8), (62, 22), (54, 32), (34, 42), (20, 60), (17, 82), (26, 102), (44, 113), (64, 115),
                    (84, 113), (102, 102), (111, 82), (108, 60), (94, 42), (74, 32), (66, 22)], closed=True)
    P(g, body, "garlic", hem="#8FA6E8", bbox=(14, 8, 114, 115), gloss=True, crown=0.7)
    for d, dx in (("M 62 30 C 44 50 36 82 46 112", 1), ("M 64 30 C 64 56 63 90 64 114", 1), ("M 66 30 C 84 50 92 82 82 112", -1)):
        soft(g, Shape().stroke(d, 4.5).tf(T(dx * 1.8, 0)), "#9C86C8", 0.5, 1.8, clip=body)
        I(g, Shape().stroke(d, 1.3).tf(T(-dx * 1.6, 0)), "#FFFFFF", op=0.8, clip=body)
    soft(g, Shape().stroke("M 40 78 C 38 90 44 104 52 110", 4), "#DF8FD0", 0.45, 2.2, clip=body)
    soft(g, Shape().stroke("M 94 70 C 98 84 92 100 82 108", 4), "#DF8FD0", 0.4, 2.2, clip=body)


@sym("1f9c5", "onion: a round golden-brown onion with papery curved layer lines, a dry curled tip at the top and a small tuft of roots at the base")
def _(g):
    hairs = Shape()
    for x, dx in ((53, -7), (57, -4), (61, -2), (64, 0), (67, 2), (71, 4), (75, 7)):
        hairs = hairs + Shape().stroke(f"M {x} 113 Q {f(x + dx * 0.3 + 1.5)} 118 {f(x + dx)} 122", 1.5)
    I(g, hairs, "#B08458", op=0.9)
    body = "M 64 16 C 66 28 72 36 84 42 C 108 54 114 78 100 98 C 90 112 76 116 64 116 C 52 116 38 112 28 98 C 14 78 20 54 44 42 C 56 36 62 28 64 16 Z"
    P(g, body, "onion", bbox=(16, 16, 112, 116), gloss=True, crown=0.7)
    P(g, ell(64, 113, 11, 3.5), "ginger", sh=False, flat=True, bbox=(53, 109, 75, 117))
    # papery layer lines: soft shadow with a light edge beside it
    for d, dx in (("M 64 30 C 42 50 36 84 54 114", 1), ("M 64 30 C 54 56 52 90 62 116", 1), ("M 64 30 C 76 56 78 90 66 116", -1), ("M 64 30 C 86 50 92 84 74 114", -1)):
        soft(g, Shape().stroke(d, 3.2).tf(T(dx * 1.2, 0)), "#8A4A3A", 0.38, 1.4, clip=body)
        I(g, Shape().stroke(d, 1.0).tf(T(-dx * 1.2, 0)), "#FFE6B4", op=0.6, clip=body)
    # dry tip tapering out of the neck and curling
    P(g, "M 61 22 C 62 16 62 12 64 8 C 66 5 71 5 72 8 C 70 9 67 10 66.5 14 C 66 18 66 21 67 24 Z", "ginger", sh=False, flat=True, bbox=(60, 4, 72, 24))
    I(g, "M 34 62 C 38 52 46 46 54 44", "#FFFFFF", w=3.6, op=0.7)


@sym("1f95c", "peanuts: two cleanly separated tan peanut shells with pinched waists and raised shell dimples clipped inside the hulls, with a soft highlight")
def _(g):
    def pn(cx, cy, ang, s=1.0):
        g.xf = mm(R(ang, cx, cy), S(s, s, cx, cy))
        # two lobes joined by a pinched waist, one closed path (also used as the clip for every detail)
        rel = [(-40, 0), (-36, -12), (-24, -19), (-11, -16), (0, -12), (11, -16), (24, -18.5), (36, -11), (39, 1),
               (36, 13), (24, 19.5), (11, 16.5), (0, 13), (-11, 17), (-24, 19), (-36, 12)]
        hull = outline = catmull([(cx + x, cy + y) for x, y in rel], closed=True)
        P(g, hull, "pnut", sh=True, bbox=(cx - 40, cy - 19, cx + 39, cy + 20), gloss=False, crown=0.7)
        soft(g, Shape().stroke(f"M {cx} {cy - 14} L {cx} {cy + 14}", 6), "#8A5A3A", 0.35, 2.6, clip=outline)
        # reticulated shell: curved longitudinal ridges + cross ridges, as a soft shadow/light pair
        net = Shape()
        for k in (-10, -4, 2, 8, 13):
            net = net + Shape().stroke(f"M {cx - 38} {cy + k * 0.4} Q {cx - 19} {cy + k * 1.5} {cx - 4} {cy + k * 0.7} M {cx + 4} {cy + k * 0.7} Q {cx + 19} {cy + k * 1.5} {cx + 38} {cy + k * 0.4}", 1.4)
        for x in (-32, -24, -14, 14, 24, 32):
            net = net + Shape().stroke(f"M {cx + x} {cy - 17} Q {cx + x + 2} {cy} {cx + x} {cy + 17}", 1.4)
        I(g, net.tf(T(0.8, 1.0)), "#9A6A44", op=0.45, clip=outline)
        I(g, net, "#FFF0C8", op=0.4, clip=outline)
        I(g, f"M {cx - 30} {cy - 10} Q {cx - 20} {cy - 16} {cx - 10} {cy - 12}", "#FFFFFF", w=2.6, op=0.5)
        g.xf = None
    pn(56, 50, -26, 0.95)
    pn(72, 84, -12, 0.95)


@sym("1fad8", "beans: three glossy kidney beans in deep red, pink-speckled cream and dark red-brown with white highlights, heaped together")
def _(g):
    import random
    rnd = random.Random(8)
    KID = [(-28, -2), (-22, -14), (-6, -17), (10, -16), (24, -11), (29, 0), (24, 12), (12, 15), (3, 10), (-6, 9), (-16, 14), (-26, 9)]

    def bean(cx, cy, ang, ramp, sp=False):
        g.xf = R(ang, cx, cy)
        d = catmull([(cx + x, cy + y) for x, y in KID], closed=True)
        P(g, d, ramp, bbox=(cx - 30, cy - 18, cx + 30, cy + 16), gloss=True, crown=0.7)
        if sp:  # pinto marbling: small irregular blotches (no arcs -> no accidental faces)
            bl = Shape()
            for _ in range(14):
                x, y = cx + rnd.uniform(-23, 23), cy + rnd.uniform(-12, 9)
                bl = bl + Shape().fill(ell(x, y, rnd.uniform(1.4, 3.2), rnd.uniform(1.0, 2.0))).tf(R(rnd.uniform(-40, 40), x, y))
            I(g, bl, "#A8403A", op=0.55, clip=d)
        # hilum: small pale eye on the concave belly
        I(g, Shape().fill(ell(cx - 1.5, cy + 7.5, 4.2, 1.6)).tf(R(-6, cx - 1.5, cy + 7.5)), "#FFF4E8", op=0.75)
        spec(g, cx - 10, cy - 10, 7, 2.2, -8, 0.85)
        g.xf = None
    # tight triangular heap: two beans behind, one in front
    bean(46, 62, -22, "bean_r")
    bean(84, 66, 18, "choc")
    bean(64, 92, -6, "bean_p", True)


@sym("1f330", "chestnut: a glossy mahogany chestnut with a rounded body, a pointed top tuft, a paler tan patch at the base and a bright highlight, with a smaller second chestnut beside it")
def _(g):
    def nut(cx, cy, s):
        g.xf = S(s, s, cx, cy)
        body = f"M {cx} {cy - 44} C {cx + 8} {cy - 36} {cx + 30} {cy - 24} {cx + 40} {cy + 2} C {cx + 46} {cy + 26} {cx + 28} {cy + 42} {cx} {cy + 42} C {cx - 28} {cy + 42} {cx - 46} {cy + 26} {cx - 40} {cy + 2} C {cx - 30} {cy - 24} {cx - 8} {cy - 36} {cx} {cy - 44} Z"
        P(g, body, "nut", bbox=(cx - 46, cy - 44, cx + 46, cy + 42), gloss=True, crown=0.7)
        # matte tan base scar following the bottom curve, soft upper boundary
        P(g, ell(cx, cy + 42, 34, 13), "pnut", sh=False, bbox=(cx - 34, cy + 29, cx + 34, cy + 55), flat=True, clip=body)
        soft(g, Shape().stroke(arc(cx, cy + 42, 34, 190, 350, ry=13), 3), "#7A3A2A", 0.35, 1.4, clip=body)
        I(g, f"M {cx - 6} {cy - 30} C {cx - 3} {cy - 4} {cx - 3} {cy + 20} {cx - 5} {cy + 30}", "#42202A", w=1.4, op=0.28)
        I(g, f"M {cx + 8} {cy - 28} C {cx + 12} {cy - 4} {cx + 14} {cy + 20} {cx + 12} {cy + 30}", "#42202A", w=1.4, op=0.22)
        spec(g, cx - 18, cy - 8, 5.6, 3, -60, 0.9)
        tuft = Shape()
        for dx, h in ((-2.5, 6), (0, 8), (2.5, 6)):
            tuft = tuft + Shape().stroke(f"M {cx} {cy - 42} Q {cx + dx * 0.5} {cy - 42 - h * 0.6} {cx + dx} {cy - 42 - h}", 1.6)
        I(g, tuft, "#D8A878")
        g.xf = None
    nut(46, 70, 0.86)
    nut(90, 84, 0.58)


@sym("1fada", "ginger root: a knobbly tan ginger rhizome branching into thick fingers with faint ring lines and pale yellow cut ends, a few small pink-tinged buds")
def _(g):
    # knobbly fingers: chains of overlapping discs with varying radius (mask union -> lumpy rhizome)
    fingers = [((22, 70), (60, 74), 16), ((58, 72), (94, 44), 14), ((56, 76), (72, 106), 13), ((76, 70), (110, 84), 12), ((40, 72), (34, 100), 10.5)]
    s_ = Shape()
    joints = []
    for fi, ((x0, y0), (x1, y1), w) in enumerate(fingers):
        n = 6
        for k in range(n + 1):
            t = k / n
            r = w * (0.82 + 0.22 * math.sin(t * math.pi * 2.4 + fi)) * (1 - 0.18 * t)
            x, y = x0 + (x1 - x0) * t, y0 + (y1 - y0) * t
            s_.disc(x, y, r)
            if k in (2, 4):
                joints.append((x, y, r, math.degrees(math.atan2(y1 - y0, x1 - x0))))
    P(g, s_, "ginger", bbox=(6, 26, 122, 124), gloss=True, crown=0.7)
    rings = Shape()
    for x, y, r, a_ in joints:
        dx, dy = math.cos(math.radians(a_ + 90)) * r * 0.9, math.sin(math.radians(a_ + 90)) * r * 0.9
        rings = rings + Shape().stroke(f"M {f(x - dx)} {f(y - dy)} Q {f(x + 1.5)} {f(y + 1.5)} {f(x + dx)} {f(y + dy)}", 1.2)
    I(g, rings, "#8A5A3A", op=0.3)
    # one fibrous cut end
    cx, cy = 94, 44
    P(g, Shape().fill(ell(cx, cy, 9, 7)).tf(R(-40, cx, cy)), "gingercut", sh=False, flat=True, bbox=(cx - 9, cy - 9, cx + 9, cy + 9))
    fib = Shape()
    for k in range(6):
        a_ = math.radians(k * 60 + 15)
        fib.disc(cx + 4 * math.cos(a_), cy + 3 * math.sin(a_), 0.9)
    I(g, fib, "#D8A040", op=0.6)
    I(g, Shape().stroke(ell(cx, cy, 9, 7), 1.6).tf(R(-40, cx, cy)), "#C58A52", op=0.8)
    I(g, "M 28 62 C 40 60 52 62 62 64", "#FFFFFF", w=3.2, op=0.55)
    # small pink buds at two finger tips
    for x, y in ((110, 84), (72, 106)):
        soft(g, circ(x - 1, y, 5.5), "#F28CB0", 0.55, 1.6)


@sym("1fadb", "pea pod: an open curved green pod showing a row of four round glossy green peas inside a pale lining, with a curling stem and a small leaf")
def _(g):
    rot = R(-22, 64, 66)
    g.xf = rot
    # slim back valve, pale lining, five peas along the seam, then the front valve cradling them
    P(g, "M 8 68 C 30 40 92 36 120 56 C 92 50 40 54 8 68 Z", "leafd2", bbox=(8, 36, 120, 68), gloss=False, crown=0.5)
    P(g, "M 14 68 C 40 56 90 52 114 60 C 96 74 42 80 14 68 Z", "melon", sh=False, flat=True, bbox=(14, 52, 114, 80))
    seam = lambda x: 66 - (x - 14) * 0.06
    for i, x in enumerate((28, 46, 64, 82, 99)):
        r = 10.2 - abs(i - 2) * 0.6
        ball(g, x, seam(x) - 1, r, "gapple", crown=0.6, sh=True)
        dot_spec(g, x - r * 0.35, seam(x) - 1 - r * 0.45, 1.7, 0.85)
    P(g, "M 8 68 C 34 66 92 62 120 58 C 112 88 44 104 8 68 Z", "leaf", bbox=(8, 58, 120, 98), gloss=True, crown=0.6)
    I(g, "M 22 76 C 46 84 82 82 106 70", "#C8FA75", w=2.2, op=0.5)
    g.xf = None
    # stem end: small calyx, curling tendril and a leaf, all at the left tip
    tx, ty = apply(rot, 9, 68)
    for a_ in (-60, -10, 40):
        g.xf = R(a_, tx, ty)
        P(g, leaf_d(tx, ty, tx - 12, ty, 3.6), "leafd", sh=False, flat=True, gloss=False, bbox=(tx - 13, ty - 4, tx, ty + 4))
    g.xf = None
    L(g, f"M {f(tx)} {f(ty)} C {f(tx - 8)} {f(ty + 8)} {f(tx - 4)} {f(ty + 20)} {f(tx + 6)} {f(ty + 18)} C {f(tx + 10)} {f(ty + 16)} {f(tx + 8)} {f(ty + 11)} {f(tx + 4)} {f(ty + 12)}", 2.6, "leafd", sh=False, flat=True)
    leaf2(g, tx - 2, ty - 2, tx + 8, ty - 30, 7, ramp="leafd")


@sym("1f344-200d-1f7eb", "brown mushroom: a mushroom with a glossy chestnut-brown domed cap with pale freckles and a cream stem with a periwinkle hem, tilted slightly, on a tiny grass tuft")
def _(g):
    # soft ground shadow + a small tuft of grass blades (no flat green plate)
    soft(g, ell(64, 115, 30, 4.5), "#4A2A66", 0.28, 2.6)
    for x0, x1, h, ramp in ((34, 28, 22, "leafd"), (40, 44, 26, "leaf"), (88, 94, 24, "leafd"), (82, 78, 18, "leaf"), (46, 40, 16, "leafd")):
        P(g, f"M {x0 - 3} 117 Q {x0} {117 - h * 0.6} {x1} {117 - h} Q {x0 + 2} {117 - h * 0.5} {x0 + 3} 117 Z", ramp, sh=False, flat=True, gloss=False, bbox=(x0 - 4, 117 - h, x0 + 8, 117))
    # stem, slightly flared at the base
    P(g, "M 50 72 C 48 92 48 106 43 116 C 54 118 74 118 85 116 C 80 106 80 92 78 72 Z", "cream2", hem=True, bbox=(42, 70, 86, 118), crown=0.5)
    # gill underside: darker inset ellipse with radial gill lines, then the cap
    P(g, ell(64, 74, 50, 7.5), "gill", sh=False, bbox=(14, 66, 114, 82), flat=True)
    gills = Shape()
    for k in range(-9, 10):
        x = 64 + k * 5.2
        gills = gills + Shape().stroke(f"M {f(64 + k * 1.2)} 76 L {f(x)} 71", 1.0)
    I(g, gills, "#4A2030", op=0.5, clip=ell(64, 74, 50, 7.5))
    P(g, "M 10 66 C 10 30 36 10 64 10 C 92 10 118 30 118 66 C 118 74 104 74 64 72 C 24 74 10 74 10 66 Z", "mush", bbox=(10, 10, 118, 74), gloss=True, crown=0.7)
    for x, y, r in ((36, 40, 5.5), (64, 26, 5), (86, 42, 6), (54, 56, 4.4), (96, 62, 4), (24, 60, 3.6)):
        I(g, Shape().fill(ell(x, y, r, r * .75)), "#FFE3B8", op=0.85)
    spec(g, 38, 28, 8, 3.2, -40, 0.7)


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
    # tap root: long, thin, curling
    L(g, "M 64 112 C 64 117 63 120 67 122", 3.4, "beet", sh=False, flat=True)
    # turnip-shaped beet tapering into the root
    body = catmull([(64, 48), (84, 50), (98, 64), (99, 84), (88, 102), (72, 113), (64, 116), (56, 113), (40, 102), (29, 84), (30, 64), (44, 50)], closed=True)
    P(g, body, "beet", bbox=(29, 48, 99, 116), gloss=True, crown=0.7)
    # short root rings + hairs only near the tip (no long arcs across the face of the bulb)
    I(g, "M 56 106 q 8 3 16 0 M 59 111 q 5 2 10 0", "#8C1F5A", w=1.2, op=0.45)
    I(g, "M 46 100 l -5 3 M 82 100 l 5 3", "#8C1F5A", w=1.0, op=0.5)
    soft(g, ell(64, 52, 14, 4), "#4E1250", 0.35, 1.8, clip=body)
    spec(g, 46, 64, 8, 3.4, -45, 0.85)
