"""Bugs and microbes (17)."""
from animals.kit import *
from reg import sym

# Custom ramps for crisp light-mode and dark-mode separation on insects
RAMP_SNAIL_BODY = dict(highlight="#FFF0BE", core="#F2C77E", falloff="#D4954E", deep="#8F542C", bounce="#FFE0A6")
RAMP_WING = dict(highlight="#EDF7FF", core="#C4E0FF", falloff="#84B2F2", deep="#4D78CC", bounce="#D6EBFF")
RAMP_FAR_GREEN = dict(highlight="#78CF8E", core="#209B6A", falloff="#0E735E", deep="#084745", bounce="#4CB88C")
RAMP_ANT_FAR = dict(highlight="#B07A62", core="#854E3A", falloff="#5E3126", deep="#3B1D19", bounce="#9E6550")
RAMP_ROACH_WING = dict(highlight="#D68758", core="#9E4E2D", falloff="#6E2E1D", deep="#421814", bounce="#B8663E")
RAMP_WEB_DEEP = dict(highlight="#A4B2E8", core="#7D8BC8", falloff="#6470AE", deep="#465288", bounce="#98A6DC")


def _rim_on(g, clip, **kw):
    """rim_all() kept to the dark parts: on yellow, red and blue the cool rim is a pale smear."""
    rim_all(g, **kw)
    cid = g.i(f"rc{g.k}")
    g.defs.append(f'<clipPath id="{cid}"><path d="{clip}" /></clipPath>')
    g.layers[-1] = g.layers[-1].replace('<g mask=', f'<g clip-path="url(#{cid})"><g mask=', 1).replace("\n  </g>", "</g>\n  </g>")


def _taper_tube(pts, w0, w1):
    return ribbon_d(pts, w0, w1)


@sym("1f40c", "snail: a brown-orange spiral shell with fine growth lines on a warm butter-tan body in left-facing side view, with two bounded eye stalks and a smiling head")
def _(g):
    # Unified warm butter-tan body + raised neck (reads crisply on #FFFFFF, zero neck seam)
    body = ("M 14 96 C 10 78 13 65 23 61 C 27.9 61.7 30.35 68.8 31 77 C 31.4 81.4 34.6 81.5 40 82.2 L 100 90 "
            "C 112 92 114 104 104 106 L 24 106 C 16.4 106 15.2 101.4 14 96 Z")
    # Stalks first: the head covers their roots
    for d in ("M 18 72 L 12.5 48", "M 25 66 L 28.5 48"):
        L(g, d, 3.6, RAMP_SNAIL_BODY, sh=False, flat=True)
    P(g, body, RAMP_SNAIL_BODY, sh=True, bbox=(10, 60, 114, 108), gloss=False, crown=0.55)
    I(g, "M 22 99.6 Q 62 102.4 105 98.6", "#A8683A", w=1.8, op=0.5)
    # Bounded light-mode-safe white_fur eye globes
    for x, dx in ((16, -3.5), (25, 3.5)):
        P(g, circ(x + dx, 46, 5.2), "white_fur", sh=True, hem=True, bbox=(x + dx - 5.2, 40.8, x + dx + 5.2, 51.2), gloss=False)
        I(g, Shape().disc(x + dx - 1.0, 46, 2.3), INKC)
        I(g, Shape().disc(x + dx - 1.7, 45.1, 0.8), "#FFFFFF")
    I(g, "M 15 80 Q 21 85 27 80", INKC, w=2.1)
    # Glossy spiral orange shell
    P(g, circ(72, 62, 36), "orange", bbox=(36, 26, 108, 98), gloss=True, crown=0.7)
    growth = []
    for t in (2.4, 3.05, 3.7, 4.35, 5.0, 5.65):
        a, r0 = 0.8 * t, (2 + 1.5 * t) * 2.2
        (x0, y0), (cx, cy), (x1, y1) = ((72 + r_ * math.cos(a + da), 62 + r_ * math.sin(a + da)) for r_, da in ((37, -0.08), ((37 + r0) / 2, 0.14), (r0, 0)))
        growth.append(f"M {f(x0)} {f(y0)} Q {f(cx)} {f(cy)} {f(x1)} {f(y1)}")
    I(g, " ".join(growth), "#C8431F", w=1.7, op=0.5, clip=circle_d(72, 62, 36))
    pts = [(72 + (2 + 1.5 * t) * math.cos(t * 0.8) * 2.2, 62 + (2 + 1.5 * t) * math.sin(t * 0.8) * 2.2) for t in range(2, 28)]
    I(g, catmull(pts), "#B82E42", w=3.6, op=0.85, clip=circle_d(72, 62, 35))


def _wing_paths(s):
    up = f"M {64 + s * 4} 60 C {64 + s * 20} 8 {64 + s * 60} 6 {64 + s * 58} 40 C {64 + s * 58} 56 {64 + s * 30} 66 {64 + s * 4} 64 Z"
    # the hindwing starts under the forewing's trailing edge, so no gap opens between them
    lo = f"M {64 + s * 4} 60 C {64 + s * 26} 51 {64 + s * 51} 58 {64 + s * 46} 84 C {64 + s * 40} 112 {64 + s * 10} 110 {64 + s * 4} 74 Z"
    return up, lo


def wing4(g, up_a, lo_a):
    for s in (-1, 1):
        P(g, Shape().fill(_wing_paths(s)[1]), lo_a, sh=True, bbox=(10, 54, 118, 110), gloss=True, crown=0.6)


def fore(g, s, ramp):
    P(g, Shape().fill(_wing_paths(s)[0]), ramp, sh=True, bbox=(4, 6, 124, 66), gloss=True, crown=0.6)


@sym("1f98b", "butterfly: a front-view butterfly with large blue upper wings and violet lower wings with tone-on-tone veins and clipped pearl spots, a slim body and two curled antennae")
def _(g):
    wing4(g, "blue", "purple")
    # Wing spots moved strictly inside wing silhouettes and clipped so ZERO pixels spill outside!
    for s in (-1, 1):
        up, lo = _wing_paths(s)
        # One path per wing: separate translucent veins add up to a dot where they meet
        I(g, " ".join(ribbon_d([(64 + s * 6, 66), (64 + s * ex * 0.55, 66 + (ey - 66) * 0.42), (64 + s * ex, ey)], 2.4, 0.9)
                      for ex, ey in ((36, 68), (38, 88), (26, 100), (13, 98))), "#4A16B0", op=0.42, clip=lo)
        for dx, y, r_ in ((22, 85, 4.8), (33, 76, 3.2)):
            I(g, ell(64 + s * dx, y, r_, r_), "#FFFFFF", op=0.9, clip=lo)
        fore(g, s, "blue")
        I(g, " ".join(ribbon_d([(64 + s * 6, 59), (64 + s * ex * 0.55, 59 + (ey - 59) * 0.42), (64 + s * ex, ey)], 2.6, 0.9)
                      for ex, ey in ((21, 24), (39, 20), (50, 30), (50, 44), (38, 55))), "#0F3FB8", op=0.45, clip=up)
        for dx, y, r_ in ((24, 38, 5.4), (40, 36, 3.8), (34, 48, 3.0)):
            I(g, ell(64 + s * dx, y, r_, r_), "#FFFFFF", op=0.9, clip=up)
    # Dark-mode-safe body and antennae with cool lavender rim
    for s in (-1, 1):
        L(g, f"M {64 + s * 3} 34 Q {64 + s * 12} 14 {64 + s * 22} 14", 2.8, "fur_dark", sh=False, flat=True)
        P(g, circ(64 + s * 22, 14, 2.8), "fur_dark", sh=False, bbox=(64 + s * 22 - 3, 11, 64 + s * 22 + 3, 17), gloss=False)
        I(g, Shape().disc(64 + s * 22 - 0.8, 13.2, 1.0), "#D6CCF5", op=0.85)
    P(g, ell(64, 68, 4.8, 26), "fur_dark", sh=True, bbox=(59, 42, 69, 94), gloss=True)
    P(g, circ(64, 38, 6.2), "fur_dark", sh=True, bbox=(57, 31, 71, 45), gloss=True)
    _rim_on(g, ell(64, 68, 4.8, 26) + " " + circ(64, 38, 6.2), op=0.45, k=(2.4, 2.8), color="#C6CEFF")


RAMP_MONARCH = dict.fromkeys(("highlight", "core", "falloff", "deep", "bounce"), "#331622")


def _margin(segs, keys, n=160):
    """Points around a wing outline as (x, y, inward normal, border width); keys are (outline position 0..1, width)."""
    line = [bez(*seg, j / n) for seg in segs for j in range(n)] + [segs[-1][3]]
    out = []
    for i, (x, y) in enumerate(line):
        (ax, ay), (cx, cy) = line[max(0, i - 1)], line[min(len(line) - 1, i + 1)]
        ln, t = math.hypot(cx - ax, cy - ay), i / (len(line) - 1)
        k = next(j for j in range(1, len(keys)) if t <= keys[j][0])
        (t0, w0), (t1, w1) = keys[k - 1], keys[k]
        out.append((x, y, (ay - cy) / ln, (cx - ax) / ln, w0 + (w1 - w0) * (t - t0) / (t1 - t0)))
    return out


def _field_d(margin, s):
    """Wing area inside the border; offset points that fold back over themselves near the root are dropped."""
    pts = [(x + nx * w, y + ny * w, w) for x, y, nx, ny, w in margin]
    keep = [(x, y) for x, y, w in pts if x > 4 and min(math.hypot(x - q[0], y - q[1]) for q in margin) > w - 0.03]
    return smooth_d([(64 + s * x, y) for x, y in keep[:-6:12] + keep[-1:]]) + " Z"  # open curve: a closed one overshoots at the root corner


def _border_spots(margin, t0, t1, n):
    """n centres on the middle line of the border, evenly spaced between two outline positions."""
    m = len(margin) - 1
    mid = [(x + nx * w / 2, y + ny * w / 2) for x, y, nx, ny, w in margin[round(t0 * m):round(t1 * m) + 1]]
    run = [0]
    for p, q in zip(mid, mid[1:]):
        run.append(run[-1] + math.hypot(q[0] - p[0], q[1] - p[1]))
    return [mid[min(range(len(mid)), key=lambda i: abs(run[i] - run[-1] * k / (n - 1)))] for k in range(n)]


@sym("1facc", "monarch butterfly: a front-view monarch with orange wings, complete black borders dotted with cream spots, slender radiating veins, and a slim body with antennae")
def _(g):
    # same outlines as _wing_paths(), measured from the body axis
    upper = _margin((((4, 60), (20, 8), (60, 6), (58, 40)), ((58, 40), (58, 56), (30, 66), (4, 64))),
                    ((0, 5), (0.22, 5.4), (0.36, 7), (0.72, 7), (0.86, 5), (1, 4.6)))
    lower = _margin((((4, 60), (26, 51), (51, 58), (46, 84)), ((46, 84), (40, 112), (10, 110), (4, 74))),
                    ((0, 4.5), (0.2, 5), (0.34, 6.8), (0.72, 6.8), (0.84, 5), (1, 4.5)))
    for hind, margin, root, veins in ((True, lower, 63, ((43, 71), (43, 85), (32, 101))), (False, upper, 59, ((52, 28), (55, 40), (50, 49)))):
        for s in (-1, 1):
            # the wing is poured dark and the orange laid inside it, so no orange fringe shows around the border
            P(g, _wing_paths(s)[hind], RAMP_MONARCH, sh=True, flat=True)
            P(g, _field_d(margin, s), "orange", sh=False, bbox=(10, 54, 118, 110) if hind else (4, 6, 124, 66), gloss=True, crown=0.6)
            I(g, " ".join(f"M {64 + s * 6} {root} Q {f(64 + s * ex * 0.55)} {f((root + ey) * (0.5 if hind else 0.49))} {64 + s * ex} {ey}" for ex, ey in veins),
              "#331622", w=2.4, clip=_wing_paths(s)[hind])
    # Body & antennae with soft dark-mode rim visibility
    for s in (-1, 1):
        L(g, f"M {64 + s * 3} 34 Q {64 + s * 12} 14 {64 + s * 22} 14", 2.8, "fur_dark", sh=False, flat=True)
        P(g, circ(64 + s * 22, 14, 2.6), "fur_dark", sh=False, bbox=(64 + s * 22 - 3, 11, 64 + s * 22 + 3, 17), gloss=False)
        I(g, Shape().disc(64 + s * 22 - 0.7, 13.2, 0.9), "#E0D4FF", op=0.8)
    P(g, ell(64, 68, 4.8, 26), "fur_dark", sh=True, bbox=(59, 42, 69, 94), gloss=True)
    P(g, circ(64, 38, 6.2), "fur_dark", sh=True, bbox=(57, 31, 71, 45), gloss=True)
    rim_all(g, op=0.45, k=(1.8, 2.1), color="#C6CEFF")
    for margin, t0, t1, n in ((lower, 0.32, 0.72, 5), (upper, 0.36, 0.76, 6)):
        spots = Shape()
        for x, y in _border_spots(margin, t0, t1, n):
            spots.disc(64 - x, y, 1.9).disc(64 + x, y, 1.9)
        I(g, spots, "#FFF3C9")


@sym("1f41b", "bug: a green caterpillar arching in left-facing side view made of five round segments with dark green side spots and a smiling head, bright orange-tipped antennae and cleanly spaced orange feet")
def _(g):
    # Cleanly spaced pairs of tiny orange feet tucked strictly behind body segments 2-5 (zero legs under head!)
    for x, y in ((54, 72), (70, 68), (86, 74), (100, 86)):
        for dx in (-4.2, 4.2):
            L(g, f"M {f(x + dx)} {f(y + 10)} L {f(x + dx)} {f(y + 20)}", 4.4, "orange", sh=False, flat=True)
    for i, (x, y) in enumerate(((100, 86), (86, 74), (70, 68), (54, 72))):
        P(g, circ(x, y, 15), "lime" if i % 2 else "green", sh=True, bbox=(x - 15, y - 15, x + 15, y + 15), gloss=True)
        I(g, Shape().fill(ell(x + 6.4, y - 4.4, 2.7, 3.5)).fill(ell(x + 7.4, y + 4.4, 1.7, 2.2)), "#0D7F5E", op=0.6)
    L(g, "M 28 58 Q 22 46 14 44 M 38 56 Q 42 44 50 40", 2.8, "green", sh=False, flat=True)
    P(g, circ(34, 76, 20), "lime", sh=True, bbox=(14, 56, 54, 96), gloss=True, crown=0.7)
    for dx in (-5, 5):
        eye(g, 30 + dx * 1.6, 72, 5)
    I(g, "M 26 86 Q 34 94 42 86", INKC, w=2.6)
    for ax, ay in ((14, 44), (50, 40)):
        P(g, circ(ax, ay, 3.6), "orange", sh=False, bbox=(ax - 4, ay - 4, ax + 4, ay + 4), gloss=True)


@sym("1f41c", "ant: a warm copper-brown ant in left-facing side view with three body segments, a banded abdomen, elbowed antennae and six jointed legs originating cleanly from the thorax")
def _(g):
    # Far-side 3 jointed legs originating from thorax (x=58..70, y=79), readable warm-brown on #1E1F22
    for d in ("M 59 80 L 46 90 L 38 104", "M 64 81 L 60 95 L 56 107", "M 70 80 L 82 91 L 89 105"):
        L(g, d, 4.6, RAMP_ANT_FAR, sh=False, flat=True)
    # Three glossy copper-brown ant segments: abdomen, thorax, head
    P(g, ell(97, 75, 22, 19), "brown", bbox=(75, 56, 119, 94), gloss=True)
    for x in (89, 99, 108):
        I(g, f"M {x} 54 Q {x + 7} 75 {x} 96", "#5E2C20", w=2.2, op=0.5, clip=ell(97, 75, 22, 19))
    for d in ("M 60 80 L 48 94 L 44 109", "M 65 82 L 66 96 L 67 110", "M 69 80 L 86 94 L 96 108"):
        L(g, d, 4.8, "brown", sh=False, flat=True)
    P(g, ell(64, 76, 13, 11), "brown", bbox=(51, 65, 77, 87), gloss=True)
    # Elbowed antennae with natural insect bend, rooted behind the head
    L(g, "M 30 61 L 21 48 L 11 53 M 37 59 L 33 44 L 22 39", 2.9, "brown", sh=False, flat=True)
    P(g, ell(39, 71, 16, 14), "brown", bbox=(23, 57, 55, 85), gloss=True)
    eye_s(g, 31, 67, 3.6)
    I(g, "M 29 77 Q 35 81 41 77", INKC, w=2)
    rim_all(g, op=0.42, k=(2.4, 2.8), color="#E0BFA8")


@sym("1f41d", "honeybee: a yellow-and-black striped bee in left-facing side view with crisp sky-periwinkle veined wings, tucked jointed legs, big glossy eyes and stinger")
def _(g):
    # Crisp sky-periwinkle translucent wings with hem & subtle veins (reads cleanly on #FFFFFF down to 16px!)
    for dx, rot in ((0, -28), (15, -12)):
        wd = ell(66 + dx, 39, 14, 26)
        g.xf = R(rot, 66 + dx, 56)
        P(g, wd, RAMP_WING, hem=True, sh=True, bbox=(50 + dx, 12, 82 + dx, 66), gloss=True, crown=0.65)
        I(g, f"M {66 + dx} 58 Q {64 + dx} 40 {66 + dx} 20 M {65 + dx} 42 L {73 + dx} 32 M {65 + dx} 46 L {58 + dx} 35", "#5C86D6", w=1.5, op=0.5, clip=wd)
        g.xf = None
    # Jointed legs tucked cleanly BEHIND abdomen underside (zero blunt caps pasted over yellow stripes!)
    for d in ("M 50 90 L 44 101 L 40 110", "M 66 93 L 62 103 L 59 112", "M 82 91 L 84 102 L 88 110"):
        L(g, d, 4.8, "fur_dark", sh=False, flat=True)
    # Pointed stinger behind abdomen
    P(g, rpoly([(102, 67), (118, 74), (102, 82)], 2), "fur_dark", sh=True, bbox=(102, 66, 118, 83))
    rim = dict(op=0.48, k=(2.4, 2.8), color="#C6CEFF")
    dark_rim(g, rpoly([(102, 67), (118, 74), (102, 82)], 2), **rim)
    # Striped yellow abdomen
    cl = ell(70, 74, 36, 25)
    P(g, cl, "yellow", bbox=(34, 49, 106, 99), gloss=True, crown=0.7)
    for x in (58, 76, 94):
        I(g, f"M {x} 46 Q {x + 6} 74 {x} 102", "#26111F", w=8, clip=cl)
    # Head, antennae & friendly expression
    L(g, "M 28 56 Q 22 40 12 36 M 38 54 Q 38 38 50 32", 2.9, "fur_dark", sh=False, flat=True)
    P(g, circ(34, 70, 16), "fur_dark", bbox=(18, 54, 50, 86), gloss=True)
    eye(g, 30, 66, 6)
    I(g, "M 26 78 Q 34 84 42 78", "#FFE03D", w=2.4)
    stripes = (f"M {x - 2.1} 57 L {x + 5.9} 57 Q {x + 8.9} 79.5 {x + 4.05} 102 L {x - 4.05} 102 Q {x + 0.8} 79.5 {x - 2.1} 57 Z" for x in (58, 76, 94))
    _rim_on(g, " ".join((circ(34, 70, 16), *stripes)), **rim)


@sym("1fab2", "beetle: a top-view metallic teal-green beetle with grooved wing covers, a clean navy pronotum shield, naturally posed jointed legs and antennae")
def _(g):
    # Naturally posed 6 jointed legs: front pair forward/up, middle outward, hind back/down (fur_dark + rim for #1E1F22!)
    for s in (-1, 1):
        L(g, f"M {64 + s * 16} 46 L {64 + s * 34} 36 L {64 + s * 42} 24", 4.4, "fur_dark", sh=False, flat=True)
        L(g, f"M {64 + s * 20} 66 L {64 + s * 40} 64 L {64 + s * 48} 76", 4.4, "fur_dark", sh=False, flat=True)
        L(g, f"M {64 + s * 18} 86 L {64 + s * 38} 96 L {64 + s * 44} 112", 4.4, "fur_dark", sh=False, flat=True)
        # Antennae & small mandibles
        L(g, f"M {64 + s * 8} 24 Q {64 + s * 16} 12 {64 + s * 28} 12", 3.0, "fur_dark", sh=False, flat=True)
        L(g, f"M {64 + s * 5} 21 L {64 + s * 9} 13", 2.6, "fur_dark", sh=False, flat=True)
    # Head
    P(g, circ(64, 29, 12.5), "fur_dark", sh=True, bbox=(51, 16, 77, 42), gloss=True)
    # Glossy teal wing covers starting cleanly below pronotum (y=50..114, zero protruding teal shoulders!)
    elytra = "M 41 52 C 38 82 48 113 64 113 C 80 113 90 82 87 52 C 82 48 46 48 41 52 Z"
    P(g, elytra, "teal", sh=True, bbox=(38, 48, 90, 114), gloss=True, crown=0.7)
    # Center elytra split strictly clipped inside elytra (zero bottom nub at y=114!)
    I(g, "M 64 51 V 111", "#0D5A5C", w=2.6, clip=elytra)
    for s in (-1, 1):
        I(g, f"M {64 + s * 8.6} 56 C {64 + s * 10.4} 76 {64 + s * 9} 94 {64 + s * 4.6} 105", "#0E7391", w=1.8, op=0.5, clip=elytra)
        I(g, f"M {64 + s * 16.4} 56 C {64 + s * 17.6} 74 {64 + s * 15.8} 90 {64 + s * 10.4} 102", "#0E7391", w=1.8, op=0.5, clip=elytra)
    # Clean separate navy pronotum shield overlapping top of elytra smoothly
    pronotum = "M 40 52 C 41 38 51 34 64 34 C 77 34 87 38 88 52 C 78 56 50 56 40 52 Z"
    P(g, pronotum, "navy", sh=True, bbox=(40, 34, 88, 56), gloss=True, crown=0.65)
    _rim_on(g, circ(64, 29, 12.5) + " " + pronotum, op=0.52, k=(2.4, 2.8), color="#C6CEFF")


@sym("1f41e", "ladybug: a top-view ladybug with a red domed shell split by a centre line and six black spots, a dark head with two white-ringed eyes, antennae and six jointed legs")
def _(g):
    # Six jointed legs & antennae in fur_dark + rim_all so they pop cleanly on #1E1F22!
    for s in (-1, 1):
        L(g, f"M {64 + s * 22} 54 L {64 + s * 40} 46 L {64 + s * 46} 36", 4.4, "fur_dark", sh=False, flat=True)
        L(g, f"M {64 + s * 32} 76 L {64 + s * 46} 76 L {64 + s * 50} 86", 4.4, "fur_dark", sh=False, flat=True)
        L(g, f"M {64 + s * 26} 96 L {64 + s * 42} 102 L {64 + s * 46} 112", 4.4, "fur_dark", sh=False, flat=True)
        L(g, f"M {64 + s * 8} 22 Q {64 + s * 16} 10 {64 + s * 26} 12", 2.9, "fur_dark", sh=False, flat=True)
    # Head with glossy eyes (white rings with cute dark glossy pupils)
    P(g, ell(64, 32, 18, 14), "fur_dark", sh=True, bbox=(46, 18, 82, 46), gloss=True)
    for ex in (56, 72):
        I(g, Shape().disc(ex, 29, 3.6), "#FFFFFF")
        I(g, Shape().disc(ex, 28.5, 1.7), "#26111F")
    # Before the shell, so the cool rim stays off the red
    rim_all(g, op=0.48, k=(2.4, 2.8), color="#C6CEFF")
    # Red domed shell with spots pulled clear of the middle-left spot
    cl = ell(64, 76, 40, 40)
    P(g, cl, "red", bbox=(24, 36, 104, 116), gloss=True, crown=0.75)
    I(g, "M 64 38 V 116", "#26111F", w=3.4, clip=cl)
    for x, y, r_ in ((46, 60, 6), (82, 60, 6), (40, 82, 6.4), (88, 82, 6.4), (52, 102, 5), (76, 102, 5)):
        I(g, ell(x, y, r_, r_), "#26111F", clip=cl)


@sym("1f997", "cricket: a green cricket in left-facing side view with a signature high-kneed jumping hind leg with a barred thigh, a segmented abdomen, jointed front/middle legs, long curved antennae and veined wing")
def _(g):
    # Long sweeping antennae
    L(g, "M 36 56 Q 20 28 8 22 M 42 54 Q 40 26 28 12", 3.4, "green", sh=False, flat=True)
    # Jointed front & middle legs with realistic knee bends
    L(g, "M 48 82 L 42 96 L 37 108", 5.0, "green", sh=False, flat=True)
    L(g, "M 62 84 L 60 97 L 66 109", 5.0, "green", sh=False, flat=True)
    # Body & folded wing with soft clipped veins
    P(g, ell(70, 74, 38, 17.5), "green", bbox=(32, 56, 108, 92), gloss=True)
    for x in (66, 77, 88, 98):
        I(g, f"M {x} 72 Q {x + 4} 82 {x - 1} 94", "#0D696B", w=1.8, op=0.42, clip=ell(70, 74, 38, 17.5))
    wd = ell(78, 67, 29, 9.5)
    g.xf = R(-7, 78, 67)
    P(g, wd, "leaf", sh=True, bbox=(49, 57, 107, 77), gloss=True)
    I(g, "M 54 66 Q 78 63 102 67 M 58 71 Q 78 69 98 71", "#0D696B", w=1.4, op=0.4, clip=wd)
    g.xf = None
    # Head & glossy eye
    P(g, circ(36, 66, 13), "green", bbox=(23, 53, 49, 79), gloss=True)
    eye_s(g, 32, 62, 3.6)
    # Signature near-side high-kneed jumping hind leg (continuous inverted-V ^: muscular femur UP to high knee (96,43), slender tibia DOWN to foot (114,108))
    femur = _taper_tube([(70, 78), (82, 60), (94, 43)], 9.5, 5.2)
    tibia = _taper_tube([(94, 43), (102, 76), (109, 106), (116, 110)], 5.8, 4.8)
    P(g, Shape().fill(femur).fill(tibia), "leaf", sh=True, bbox=(66, 40, 114, 110), gloss=True, crown=0.65)
    for k in range(4):
        x, y = 75.4 + k * 4.4, 72.6 - k * 6.2
        I(g, f"M {f(x - 5)} {f(y - 1)} L {f(x + 5)} {f(y + 2.4)}", "#0D7F5E", w=1.7, op=0.5, clip=femur)


@sym("1fab3", "cockroach: a top-view reddish-brown cockroach with long whip-like antennae, domed pronotum shield, elongated overlapping wings, rear cerci and naturally posed spined legs")
def _(g):
    # Six naturally posed jointed cockroach legs (front forward/up, middle out, hind sweeping back/down)
    for s in (-1, 1):
        L(g, f"M {64 + s * 16} 44 L {64 + s * 34} 34 L {64 + s * 42} 22", 4.8, "brown", sh=False, flat=True)
        L(g, f"M {64 + s * 20} 64 L {64 + s * 40} 64 L {64 + s * 48} 78", 4.8, "brown", sh=False, flat=True)
        L(g, f"M {64 + s * 18} 84 L {64 + s * 38} 96 L {64 + s * 44} 114", 4.8, "brown", sh=False, flat=True)
        for x, y, dx, dy in ((36.6, 30, 4.2, 1.4), (39.4, 25.8, 4.2, 1.4), (42.6, 68.6, 4.8, -1), (45.6, 73.8, 4.4, -0.8), (40.2, 102.4, 5, 0), (42.2, 108.4, 5, 0)):
            I(g, f"M {f(64 + s * (x + 1.2))} {y} l {f(s * (dx - 0.8))} {dy}", "#8F5036", w=1.9)
        # Long slender whip-like cockroach antennae sweeping wide inside safe zone
        L(g, f"M {64 + s * 6} 26 C {64 + s * 16} 10 {64 + s * 36} 8 {64 + s * 50} 18", 3.0, "wood", sh=False, flat=True)
        # Signature rear cerci prongs at abdomen tail
        L(g, f"M {64 + s * 5} 109 L {64 + s * 10} 118", 3.8, "brown", sh=False, flat=True)
    # Small tucked head peeking subtly in front of pronotum
    P(g, ell(64, 27, 9, 6.5), "brown", sh=True, bbox=(55, 20, 73, 34), gloss=False)
    # Elongated flattened oval reddish-brown wing covers (zero beetle split nub!)
    wings = ell(64, 77, 24.5, 36)
    P(g, wings, RAMP_ROACH_WING, sh=True, bbox=(39, 41, 89, 113), gloss=True, crown=0.68)
    # Subtle diagonal overlapping wing fold clipped strictly inside wings (cockroach wing overlap, not beetle split)
    I(g, "M 66 48 C 68 72 64 94 59 112", "#421814", w=2.0, op=0.62, clip=wings)
    I(g, "M 36 62.4 Q 64 69.6 92 62.4 M 36 78.4 Q 64 85.6 92 78.4 M 36 93 Q 64 102 92 93", "#421814", w=1.4, op=0.28, clip=wings)
    # Broad domed reddish-brown pronotum shield tucking over the head
    pronotum = "M 42 45 C 42 29 53 26 64 26 C 75 26 86 29 86 45 C 76 50 52 50 42 45 Z"
    P(g, pronotum, "wood", sh=True, bbox=(42, 26, 86, 50), gloss=True, crown=0.65)
    I(g, ell(64, 38, 12, 6), "#5E2B1C", op=0.45, clip=pronotum)
    rim_all(g, op=0.42, k=(2.4, 2.8), color="#E6C8B8")


@sym("1f577", "spider: a black-violet spider seen from above facing upward with forward fangs, front-edge glossy eyes, eight legs clustered at the cephalothorax and a seamless red hourglass abdomen")
def _(g):
    # All 8 legs clustered cleanly at the cephalothorax (y=44..58), fanning forward, out, and back
    for s in (-1, 1):
        for y0, x1, y1, x2, y2 in (
            (44, 30, 24, 42, 14),
            (49, 36, 40, 52, 46),
            (54, 36, 62, 52, 74),
            (58, 32, 82, 44, 102),
        ):
            L(g, f"M {64 + s * 10} {y0} L {64 + s * x1} {y1} L {64 + s * x2} {y2}", 4.5, "fur_dark", sh=False, flat=True)
    for s in (-1, 1):
        L(g, f"M {64 + s * 6} 42 Q {64 + s * 10.5} 32 {64 + s * 4} 29", 5.4, "fur_gray", sh=False, flat=True)
    # Glossy round abdomen with seamless continuous red hourglass mark
    abd = ell(64, 83, 21.5, 26.5)
    P(g, abd, "fur_dark", bbox=(42, 56, 86, 110), gloss=True, crown=0.7)
    hourglass = "M 57 74 L 71 74 L 66 84 L 71 95 L 57 95 L 62 84 Z"
    P(g, hourglass, "red", sh=False, bbox=(56, 73, 72, 96), gloss=False, clip=abd)
    # Cephalothorax head with eyes positioned cleanly along the front (top) edge facing forward!
    P(g, ell(64, 48, 15, 14), "fur_dark", bbox=(49, 34, 79, 62), gloss=True)
    for x in (57.5, 70.5):
        I(g, Shape().disc(x, 43, 4.8), "#FFFFFF")
        I(g, Shape().disc(x, 42.4, 2.6), "#26111F")
        I(g, Shape().disc(x - 1, 41.4, 0.9), "#FFFFFF")
    rim_all(g, op=0.46, k=(2.4, 2.8), color="#C6CEFF")


@sym("1f578", "spider web: a crisp unified lavender-silver spider web with eight radial threads, two well-spaced scalloped rings and four glossy dew drops")
def _(g):
    web = Shape()
    for i in range(8):
        a = math.radians(i * 45 - 90)
        web = web.stroke(f"M 64 64 L {f(64 + 54 * math.cos(a))} {f(64 + 54 * math.sin(a))}", 5.0)
    for r_ in (23, 44):
        pts = [(64 + r_ * math.cos(math.radians(i * 45 - 90)), 64 + r_ * math.sin(math.radians(i * 45 - 90))) for i in range(8)]
        d = f"M {f(pts[0][0])} {f(pts[0][1])}"
        for i in range(8):
            a = math.radians(i * 45 - 90)
            b = math.radians((i + 1) * 45 - 90)
            mx, my = 64 + r_ * 0.83 * math.cos((a + b) / 2), 64 + r_ * 0.83 * math.sin((a + b) / 2)
            nx, ny = 64 + r_ * math.cos(b), 64 + r_ * math.sin(b)
            d += f" Q {f(mx)} {f(my)} {f(nx)} {f(ny)}"
        web = web.stroke(d, 4.6)
    P(g, web, RAMP_WEB_DEEP, sh=False, bbox=(10, 10, 118, 118), gloss=False, crown=0.55)
    for r_, idx in ((44, 7), (23, 2), (44, 5), (44, 3)):
        a = math.radians(idx * 45 - 90)
        x, y = 64 + r_ * math.cos(a), 64 + r_ * math.sin(a)
        P(g, circ(x, y, 5.0), "glass", sh=False, flat=False, bbox=(x - 5, y - 5, x + 5, y + 5))
        I(g, Shape().disc(x - 1.5, y - 1.5, 1.5), "#FFFFFF", op=0.94)


@sym("1f982", "scorpion: an orange-brown scorpion seen from above with open pincer claws, cleanly fanned legs, segmented body with plate edges and a wide arched tail with poised stinger")
def _(g):
    # Cleanly fanned 8 jointed legs with distinct well-spaced foot endpoints (zero clumping or tail tangling!)
    left_legs = [
        "M 52 58 L 32 54 L 18 62",
        "M 51 67 L 28 69 L 14 78",
        "M 52 76 L 30 84 L 18 96",
        "M 54 85 L 36 98 L 28 112",
    ]
    right_legs = [
        "M 76 58 L 94 56 L 106 64",
        "M 77 67 L 94 70 L 106 78",
        "M 76 76 L 90 83 L 98 92",
        "M 74 85 L 84 94 L 88 104",
    ]
    for d in left_legs + right_legs:
        L(g, d, 4.0, "orange", sh=False, flat=True)

    # Pedipalp arms raised cleanly high (y=36..26) + genuine OPEN PINCER CLAWS!
    for s in (-1, 1):
        L(g, f"M {64 + s * 10} 50 C {64 + s * 28} 42 {64 + s * 36} 34 {64 + s * 32} 26", 6.2, "orange", sh=True, flat=False)
        cx = 64 + s * 32
        claw = (
            f"M {f(cx)} 31 "
            f"C {f(cx + s * 12)} 29 {f(cx + s * 14)} 17 {f(cx + s * 4)} 9 "
            f"C {f(cx + s * 7)} 15 {f(cx + s * 5)} 20 {f(cx + s * 1)} 21 "
            f"C {f(cx - s * 3)} 20 {f(cx - s * 6)} 15 {f(cx - s * 3)} 9 "
            f"C {f(cx - s * 12)} 17 {f(cx - s * 11)} 29 {f(cx)} 31 Z"
        )
        P(g, claw, "orange", sh=True, bbox=(min(cx - 14, cx + 14), 9, max(cx - 14, cx + 14), 32), gloss=True, crown=0.65)

    # Continuous curved orange tail core behind overlapping segments (zero gaps!) arcing wide right up to poised stinger at (104, 52) clear of both body AND pedipalp arm!
    L(g, "M 66 107 C 88 116 112 104 114 78 C 115 64 112 56 106 52", 8.4, "orange", sh=True, flat=False)
    tail_segs = [
        (69, 108, 7.2, 6.0),
        (81, 111, 7.2, 6.0),
        (93, 108, 7.0, 6.0),
        (104, 100, 6.8, 6.2),
        (111, 88, 6.4, 6.4),
        (114, 75, 6.0, 6.4),
        (113, 63, 5.6, 5.8),
        (108, 54, 5.2, 5.0),
    ]
    for tx, ty, rx, ry in tail_segs:
        P(g, ell(tx, ty, rx, ry), "orange", sh=False, bbox=(tx - rx, ty - ry, tx + rx, ty + ry), gloss=False, crown=0.55)
    # Dark poised venomous stinger bulb & sharp curved barb pointing left-upward with clean air gap from BOTH pedipalp arm and body!
    stinger = "M 107 52 C 106 45 99 45 92 50 C 97 52 101 55 106 55 Z"
    P(g, stinger, "fur_dark", sh=True, bbox=(92, 44, 108, 56), gloss=True)
    I(g, "M 103 48 Q 98 48 94 50", "#D2C4F5", w=1.5, op=0.72)

    # Segmented body & carapace
    P(g, ell(64, 61, 17, 19), "orange", sh=True, bbox=(47, 42, 81, 80), gloss=True, crown=0.68)
    for k, (rx, ry, y) in enumerate(((14.5, 6.8, 82), (12.5, 6.5, 90), (10.5, 6.2, 98), (8.6, 5.8, 105))):
        P(g, ell(64, y, rx, ry), "orange", sh=(k == 0), bbox=(64 - rx, y - ry, 64 + rx, y + ry), gloss=False, crown=0.6)
        I(g, arc(64, y, rx - 1, 200, 340, ry=ry - 1), "#B93A1C", w=1.8, op=0.55, clip=ell(64, y, rx - 0.6, ry - 0.6))
    for s in (-1, 1):
        I(g, Shape().disc(64 + s * 6, 52, 2.4), INKC)


@sym("1f99f", "mosquito: a sleek lavender-grey mosquito in left-facing side view with a slender needle proboscis, crisp sky-periwinkle wings, striped abdomen and jointed legs from the thorax")
def _(g):
    # Sleek tapered needle proboscis
    P(g, _taper_tube([(35, 65), (22, 70), (10, 76)], 5.4, 3.4), "fur_dark", sh=False, bbox=(9, 63, 36, 76), gloss=False)
    # Crisp cool sky-periwinkle translucent wings (clearly readable on #FFFFFF down to 16px!)
    for rot, dx in ((-38, 0), (-16, 9)):
        wd = ell(70 + dx, 39, 10.5, 26)
        g.xf = R(rot, 70 + dx, 64)
        P(g, wd, RAMP_WING, hem=True, sh=True, bbox=(58 + dx, 12, 82 + dx, 66), gloss=True, crown=0.65)
        I(g, f"M {70 + dx} 60 L {70 + dx} 18", "#5C86D6", w=1.4, op=0.5, clip=wd)
        g.xf = None
    # Six sleek thin jointed legs originating cleanly BEHIND thorax (x=48..64, y=72..76) — zero rear abdomen stick!
    for d in ("M 52 73 L 38 88 L 32 107", "M 60 75 L 60 93 L 56 111", "M 68 75 L 86 90 L 98 110"):
        L(g, d, 4.6, "fur_dark", sh=False, flat=True)
    # Striped slim abdomen (no stray tail stick!)
    abd = ell(82, 70, 29, 10.5)
    P(g, abd, "fur_gray", sh=True, bbox=(53, 59, 111, 81), gloss=True, crown=0.65)
    for x in (68, 80, 92, 102):
        I(g, f"M {x} 59 V 81", "#4A3B61", w=3.8, clip=abd, op=0.82)
    # Distinct humped thorax + small head
    P(g, ell(55, 66, 12, 11), "fur_gray", sh=True, bbox=(43, 55, 67, 77), gloss=True)
    P(g, circ(39, 63, 9.5), "fur_gray", sh=True, bbox=(29, 53, 49, 73), gloss=True)
    eye_s(g, 37, 60, 3.0)
    rim_all(g, op=0.52, k=(2.2, 2.6), color="#C6CEFF")


@sym("1fab0", "fly: a dark violet fly in left-facing side view with big glossy red compound eyes, swept-back veined sky-periwinkle wings, distinct thorax/abdomen and jointed thorax legs")
def _(g):
    # Swept-back tapered veined fly wings with crisp sky-periwinkle tint (unmistakable on #FFFFFF at 16px-128px!)
    for rot, dx, dy in ((-44, 0, 0), (-22, 10, 4)):
        wd = ell(74 + dx, 42 + dy, 12, 26)
        g.xf = R(rot, 66 + dx, 68 + dy)
        P(g, wd, RAMP_WING, hem=True, sh=True, bbox=(56 + dx, 14, 92 + dx, 70), gloss=True, crown=0.65)
        I(g, f"M {74 + dx} {64 + dy} Q {73 + dx} {44 + dy} {75 + dx} {20 + dy} M {73.8 + dx} {46 + dy} L {82 + dx} {35 + dy} "
             f"M {73.8 + dx} {49 + dy} L {66 + dx} {37 + dy}", "#567FD0", w=1.4, op=0.5, clip=wd)
        g.xf = None
    # Six jointed insect legs originating cleanly BEHIND thorax underside (x=52..66, y=80)
    for d in ("M 50 80 L 38 92 L 32 108", "M 61 82 L 59 97 L 53 112", "M 70 82 L 78 96 L 77 112", "M 82 86 L 98 94 L 106 108"):
        L(g, d, 4.6, "fur_dark", sh=False, flat=True)
    # Short dark-mode-safe proboscis
    L(g, "M 32 76 L 22 85", 4.8, "fur_dark", sh=False, flat=True)
    # Distinct segmented oval abdomen + separate domed thorax + head
    abd = ell(85, 76, 22, 18)
    P(g, abd, "fur_dark", sh=True, bbox=(63, 58, 107, 94), gloss=True, crown=0.65)
    for x in (78, 89, 98):
        I(g, f"M {x} 58 Q {x + 4} 76 {x} 94", "#26111F", w=2.4, op=0.55, clip=abd)
    P(g, ell(58, 70, 15.5, 14.5), "fur_dark", sh=True, bbox=(42, 55, 74, 85), gloss=True, crown=0.7)
    P(g, ell(41, 68, 12, 13), "fur_dark", sh=True, bbox=(29, 55, 53, 81), gloss=True)
    # Big glossy red compound eye
    P(g, ell(38, 65, 8.5, 9.5), "red", sh=True, bbox=(29, 55, 47, 75), gloss=True)
    I(g, Shape().disc(35, 61.5, 2.6), "#FFD9D9", op=0.85)
    rim_all(g, op=0.55, k=(2.4, 2.8), color="#C6CEFF")


@sym("1fab1", "worm: a pink earthworm curving in a unified tapered S-curve with earthworm ring segments, a smooth clitellum band and seated glossy eyes")
def _(g):
    # Unified smoothly tapering organic worm silhouette (ZERO pasted head overlap seam!)
    pts = [(26, 40), (36.6, 43.8), (46, 53), (53.4, 66), (62, 82), (76, 94), (92, 99), (108, 97)]
    worm_body = _taper_tube(pts, 27, 13)
    worm_sh = Shape().fill(worm_body)
    P(g, worm_sh, "pink", sh=True, bbox=(12, 26, 116, 110), gloss=False, crown=0.46)
    # Curved darker-rose earthworm ring segments clipped cleanly inside body
    for (x, y), a, hw in (((56, 71.4), 62, 10), ((62.4, 82.4), 55, 9.4), ((71, 91), 40, 8.8), ((82, 96.4), 23, 8.2), ((93.4, 98.8), 2, 7.6)):
        ux, uy = math.cos(math.radians(a)), math.sin(math.radians(a))
        ends = [(x - ux * 0.8 + s * uy * (hw + 2), y - uy * 0.8 - s * ux * (hw + 2)) for s in (-1, 1)]
        I(g, f"M {f(ends[0][0])} {f(ends[0][1])} Q {f(x + ux * 1.6)} {f(y + uy * 1.6)} {f(ends[1][0])} {f(ends[1][1])}", "#B82B6B", w=2.2, op=0.45, clip=worm_body)
    # Smooth lighter clitellum saddle band strictly clipped inside worm_body (no chin bump!)
    I(g, "M 58 47 Q 48 62 32 62", "#FFB4D2", w=13, clip=worm_body)
    # Eyes cleanly seated INSIDE the rounded head contour
    eye(g, 24, 38, 3.8)
    eye(g, 33, 36, 3.8)
    I(g, "M 22 46 Q 28 50 34 45", INKC, w=2.2)


@sym("1f9a0", "microbe: a green virus particle covered in evenly spaced lime spikes with round tips, some around the edge and some pointing at the viewer")
def _(g):
    body = circ(64, 64, 37)
    for i in range(12):
        a = math.radians(i * 30 + 15)
        ca, sa = math.cos(a), math.sin(a)
        L(g, f"M {f(64 + 33 * ca)} {f(64 + 33 * sa)} L {f(64 + 48 * ca)} {f(64 + 48 * sa)}", 5, "lime", sh=False, flat=True)
        P(g, circ(64 + 48 * ca, 64 + 48 * sa, 6.4), "lime", sh=False, flat=True)
    P(g, body, "green", bbox=(27, 27, 101, 101), gloss=False, crown=0.4)
    # spikes facing the viewer: the stalk foreshortens to nothing at the centre and leans outward toward the edge
    for r_, n, rot, size in ((23, 6, -15, 6.2), (0, 1, 0, 7)):
        for i in range(n):
            a = math.radians(i * 360 / n + rot)
            x, y = 64 + r_ * math.cos(a), 64 + r_ * math.sin(a)
            soft(g, circ(x + 1.6, y + 2.4, size), "#0D696B", 0.55, 1.4, clip=body)
            P(g, circ(x, y, size), "lime", sh=False, flat=True)
