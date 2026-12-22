"""Second-pass redraws of weak Objects / Travel / Activities glyphs (spec 20.4, 21.3)."""
import math
from objlib import *
from reg import sym
from animals.kit import ground, eye_s, blush

PAGE = "#A7B2DB"


# ----------------------------------------------------------------- sky
@sym("1f30a", "water wave: a big glossy blue curling wave whose crest overhangs in a hollow concave ocean barrel, a teal underlayer, a pearl foam lip along the crest and flying spray droplets")
def _(g):
    body = ("M 8 118 C 8 64 34 18 78 18 C 106 18 122 36 118 60 "
            "C 110 46 92 42 78 52 C 56 66 56 96 84 104 C 98 108 110 112 120 118 Z")
    P(g, body, "blue", bbox=(8, 18, 120, 118), gloss=True, crown=0.6)
    P(g, "M 8 118 C 14 82 36 50 68 42 C 54 62 52 94 82 104 C 98 108 110 112 120 118 Z", "teal", sh=False, clip=body, flat=False, bbox=(8, 42, 120, 118), op=0.8)
    P(g, "M 8 102 C 30 92 52 106 76 102 C 96 98 108 106 120 114 V 118 H 8 Z", "glass", sh=False, clip=body, flat=False, bbox=(8, 92, 120, 118), op=0.85)
    L(g, "M 14 84 C 18 46 42 22 78 20 C 102 20 116 34 114 54", 8.5, "pearl", hem=True, sh=False)
    L(g, "M 84 48 C 96 44 108 48 114 58", 6.5, "pearl", hem=True, sh=False)
    for x, y, r_ in ((106, 32, 5.8), (116, 54, 4.8), (94, 16, 4.4), (68, 14, 3.8), (20, 62, 4.2)):
        P(g, circ(x, y, r_), "pearl", sh=False, hem=True)
    for x, y in ((118, 28), (84, 9), (108, 10)):
        P(g, drop_d(x, y + 4, 3.2), "glass", sh=False)
    HL(g, "M 22 98 C 24 72 38 48 60 36", 4, 0.5)


@sym("1f320", "shooting star: a bright yellow star with a halo at the upper right, pulling one curved comet tail that glows cream beside the star, deepens through gold and orange and tapers to a pink tip at the lower left, with sparkles")
def _(g):
    # one swept tail in nested layers that all leave from behind the star and follow the same curve
    tail = ((92, 38), (74, 72), (44, 100), (9, 117))
    for ramp, w, end, op in (("pink", 38, 1.0, 0.95), ("orange", 29, 0.86, 1), ("yellow", 19, 0.68, 1), ("cream", 9, 0.48, 0.95)):
        q = [bez(*tail, t) for t in [end * k / 16 for k in range(17)]]
        L_, R_ = [], []
        for k, (x, y) in enumerate(q):
            (x0, y0), (x1, y1) = q[max(0, k - 1)], q[min(16, k + 1)]
            ln = math.hypot(x1 - x0, y1 - y0)
            h = w / 2 * (1 - k / 16) ** 0.8 * min(1, 0.5 + 0.17 * k) + 0.6
            L_.append((x - (y1 - y0) / ln * h, y + (x1 - x0) / ln * h))
            R_.append((x + (y1 - y0) / ln * h, y - (x1 - x0) / ln * h))
        P(g, catmull(L_ + R_[::-1], closed=True), ramp, sh=(ramp == "pink"), bbox=(9, 30, 104, 118), crown=0.3, op=op)
    for x0, y0, x1, y1 in ((60, 42, 40, 66), (88, 84, 66, 104)):
        I(g, f"M {x0} {y0} L {x1} {y1}", "#FFB326", w=3.4, op=0.9)
    glow(g, 90, 38, 38, "#FFE03D", 0.45)
    P(g, star_d(91, 37, 28, 0.5, 5, 6), "yellow", bbox=(62, 9, 120, 66), gloss=True, crown=0.8)
    for x, y, r_ in ((24, 34, 9), (50, 14, 6), (113, 92, 8)):
        P(g, spark_d(x, y, r_ * 1.3, 1), "yellow", sh=False, flat=True)


def wrap_streak_d(cx, cy, r, tip, bulge=0.14):
    """Smooth teardrop envelope wrapping around circle (cx, cy, r) and tapering to tip (cubic-only for symlib)."""
    tx, ty = tip
    dx, dy = tx - cx, ty - cy
    dist = math.hypot(dx, dy)
    ux, uy = dx / dist, dy / dist
    ang_u = math.atan2(uy, ux)
    alpha = math.acos(min(0.98, r / dist))
    # Walk the long way around the leading edge of the circle from ang_u + alpha to ang_u + 2*pi - alpha
    a_start = ang_u + alpha
    a_end = ang_u + 2 * math.pi - alpha
    segs = 3
    step = (a_end - a_start) / segs
    k = (4.0 / 3.0) * math.tan(step / 4.0)

    def pt(a):
        return (cx + r * math.cos(a), cy + r * math.sin(a))

    p1 = pt(a_start)
    p2 = pt(a_end)
    nx, ny = -uy, ux
    c1 = (p1[0] + (tx - p1[0]) * 0.42 + nx * r * bulge, p1[1] + (ty - p1[1]) * 0.42 + ny * r * bulge)
    c2 = (p2[0] + (tx - p2[0]) * 0.42 - nx * r * bulge, p2[1] + (ty - p2[1]) * 0.42 - ny * r * bulge)

    arc_cmds = []
    for i in range(segs):
        a0 = a_start + i * step
        a1 = a0 + step
        x0, y0 = pt(a0)
        x1, y1 = pt(a1)
        cx0, cy0 = x0 - k * r * math.sin(a0), y0 + k * r * math.cos(a0)
        cx1, cy1 = x1 + k * r * math.sin(a1), y1 - k * r * math.cos(a1)
        arc_cmds.append(f"C {f(cx0)} {f(cy0)} {f(cx1)} {f(cy1)} {f(x1)} {f(y1)}")

    return (
        f"M {f(tx)} {f(ty)} "
        f"Q {f(c1[0])} {f(c1[1])} {f(p1[0])} {f(p1[1])} "
        + " ".join(arc_cmds)
        + f" Q {f(c2[0])} {f(c2[1])} {f(tx)} {f(ty)} Z"
    )


@sym("2604", "comet: an icy cyan-white head wrapped inside a luminous teardrop coma and curved trailing glassy blue streaks tapering toward the upper left, with ice sparkles")
def _(g):
    cx, cy = 86, 86
    glow(g, cx, cy, 34, "#8CE6FF", 0.34)
    # Outer sky-cyan coma wrapping smoothly around the entire head + curved flanking ion streams
    P(g, wrap_streak_d(cx, cy, 26.5, (10, 10), bulge=0.06), "teal", sh=False, flat=True, op=0.84, bbox=(10, 10, 113, 113))
    P(g, wrap_streak_d(cx + 3, cy - 3, 17.5, (30, 8), bulge=-0.04), "teal", sh=False, flat=True, op=0.72, bbox=(28, 8, 108, 102))
    P(g, wrap_streak_d(cx - 3, cy + 3, 17.5, (8, 30), bulge=-0.04), "teal", sh=False, flat=True, op=0.72, bbox=(8, 28, 102, 108))
    P(g, wrap_streak_d(cx, cy, 22.5, (15, 15), bulge=0.03), "glass", sh=False, flat=True, op=0.92, bbox=(15, 15, 109, 109))
    # Bright inner ion coma hugging the comet nucleus
    P(g, wrap_streak_d(cx, cy, 19.5, (23, 23), bulge=0.0), "pearl", sh=False, flat=True, op=0.84, bbox=(23, 23, 106, 106))
    # Icy comet head + glowing white nucleus
    P(g, circ(cx, cy, 17.0), "glass", sh=False, bbox=(cx - 17, cy - 17, cx + 17, cy + 17), gloss=True, crown=0.85)
    P(g, circ(cx, cy, 9.8), "pearl", sh=False, flat=True)
    # Leading bow-shock glint curving around the front-bottom-right edge
    I(g, "M 72 104 C 84 111 101 106 106 92 C 109 83 107 74 102 68", "#E6FCFF", w=2.6, op=0.78)
    for x, y in ((24, 68), (104, 28), (52, 102)):
        P(g, spark_d(x, y, 7, 1), "glass", sh=False, flat=True)


@sym("1fa8b", "meteor: a dark violet cratered rock core embedded inside a blazing sunset fireball whose layered red, orange and yellow flames wrap around the front and sweep toward the upper left, with flying embers")
def _(g):
    cx, cy = 84, 84
    glow(g, cx, cy, 36, "#FF832B", 0.34)
    # Multi-layered fireball wrapping around the leading nose and sides of the meteor
    P(g, wrap_streak_d(cx, cy, 27.0, (9, 9), bulge=0.08), "flame", sh=False, flat=True, op=0.92, bbox=(9, 9, 112, 112))
    P(g, wrap_streak_d(cx + 3, cy - 4, 19.5, (28, 7), bulge=-0.05), "flame", sh=False, flat=True, op=0.86, bbox=(26, 7, 107, 100))
    P(g, wrap_streak_d(cx - 4, cy + 3, 19.5, (7, 28), bulge=-0.05), "flame", sh=False, flat=True, op=0.86, bbox=(7, 26, 100, 107))
    P(g, wrap_streak_d(cx, cy, 23.0, (16, 16), bulge=0.04), "orange", sh=False, flat=True, op=0.95, bbox=(16, 16, 108, 108))
    P(g, wrap_streak_d(cx, cy, 19.8, (27, 27), bulge=0.0), "fire", sh=False, flat=True, op=0.98, bbox=(27, 27, 104, 104))
    # Cratered dark slate-violet meteor core embedded inside the fireball
    P(g, circ(cx, cy, 16.5), "rock", sh=False, bbox=(cx - 17, cy - 17, cx + 17, cy + 17), gloss=True, crown=0.55)
    for x, y, r_ in ((79, 80, 4.4), (91, 89, 3.2), (88, 76, 2.7)):
        I(g, ell(x, y, r_, r_ * 0.82), "#3C3258", op=0.52)
    # Hot plasma bow-shock rim hugging the leading lower-right edge around the rock
    I(g, "M 69 101 C 82 109 99 103 104 89 C 107 80 105 71 99 65", "#FFF09A", w=2.8, op=0.82)
    for x, y in ((22, 54), (56, 20), (106, 54)):
        P(g, circ(x, y, 3.5), "yellow", sh=False, flat=True)


# ----------------------------------------------------------------- places
@sym("1f3da", "derelict house: a leaning house falling apart: the roof has collapsed into a dark hole with bare snapped rafters, the upper right corner of the wall is gone, the door hangs off its hinge behind a crossed board, both windows are smashed, cracks run up the wall and planks and bricks lie on the ground")
def _(g):
    for x, y, a, w in ((15, 114, 14, 22), (110, 113, -12, 20), (98, 117, 6, 18), (31, 117, -20, 16)):
        P(g, Shape().fill(rr(x - w / 2, y - 3, w, 6, 1.5)).tf(R(a, x, y)), "wood", sh=True, flat=False)
    for x, y in ((92, 111), (116, 105), (23, 108)):
        P(g, Shape().fill(rr(x - 5, y - 3.4, 10, 6.8, 1.5)).tf(R(x, x, y)), "brick", sh=True)
    g.xf = R(-6, 64, 114)
    # chimney with its top broken off
    P(g, "M 88 60 L 88 26 L 92 30 L 95 22 L 99 28 L 103 24 L 103 60 Z", "brick", sh=True)
    I(g, "M 88 38 H 103 M 88 47 H 103 M 95 30 V 38 M 92 47 V 56", "#7A1E2E", w=1.4, op=0.5)
    # dark interior first; the wall in front of it has lost its corner
    P(g, "M 24 58 L 104 50 L 104 114 L 24 114 Z", "plum", sh=False, flat=True)
    L(g, "M 90 56 V 92 M 101 60 V 96", 3.4, "wood", sh=False)
    wall = "M 22 60 L 82 58 L 79 66 L 87 70 L 83 78 L 92 82 L 90 90 L 99 94 L 97 100 L 106 104 L 106 114 L 22 114 Z"
    P(g, wall, "sand", bbox=(22, 56, 106, 114), crown=0.4)
    for x, y in ((78, 92), (68, 100), (28, 104)):
        I(g, rr(x, y, 9, 4.6, 1), "#C1563A", op=0.8)
        I(g, rr(x + 5, y + 6, 9, 4.6, 1), "#C1563A", op=0.65)
    I(g, "M 84 78 L 76 84 L 79 90 L 73 97 M 24 70 L 31 77 L 28 84", "#6E3A26", w=2, op=0.75, clip=wall)
    # roof: the two ends still stand, the middle has caved in
    P(g, "M 38 56 L 48 34 L 84 40 L 96 58 Z", "plum", sh=False, flat=True)
    L(g, "M 50 58 L 56 28 M 64 60 L 64 38 M 78 60 L 71 34 M 47 46 L 74 52", 3.4, "wood", sh=False)
    P(g, "M 4 68 L 42 24 L 46 31 L 52 28 L 50 40 L 56 46 L 48 50 L 51 59 L 40 57 L 34 66 Z", "brown", gloss=False, bbox=(4, 22, 124, 70))
    P(g, "M 124 70 L 104 44 L 98 47 L 95 41 L 88 45 L 91 53 L 84 56 L 90 63 L 100 61 Z", "brown", gloss=False, bbox=(4, 22, 124, 70))
    I(g, "M 14 63 L 34 58 M 22 53 L 42 48 M 31 43 L 46 39 M 98 53 L 110 56 M 100 60 L 118 65", "#6E3A26", w=1.8, op=0.45)
    # door off its top hinge, a board nailed across the opening
    P(g, "M 48 114 V 82 H 70 V 114 Z", "plum", sh=False, flat=True)
    P(g, Shape().fill(rr(49, 83, 17, 32, 1.5)).tf(R(13, 50, 114)), "brown", sh=True, bbox=(48, 82, 74, 116))
    for a, y in ((-16, 95), (12, 103)):
        P(g, Shape().fill(rr(43, y - 2.6, 33, 5.2, 1.2)).tf(R(a, 59, y)), "wood", sh=True)
    P(g, rr(27, 72, 16, 17, 1.5), "navy", sh=False)
    I(g, "M 28 74 L 34 80 L 30 87 M 42 73 L 37 79 L 42 85", "#E6EAF8", w=2, op=0.9)
    P(g, Shape().fill(rr(24, 78, 22, 4.6, 1)).tf(R(-14, 35, 80)), "wood", sh=True)
    g.xf = None


@sym("1f6d8", "landslide: a rounded green hillside torn open by a wide brown soil scar with tumbling grey-violet boulders, loose flying rocks and a puffy pearl-lavender dust cloud at the foot")
def _(g):
    hill = ("M 22 116 C 10 116 8 106 8 92 V 44 C 8 32 16 26 28 28 "
            "C 56 32 84 58 112 88 C 118 94 118 102 116 108 C 114 114 106 116 96 116 Z")
    P(g, hill, "green", bbox=(8, 26, 118, 116))
    P(g, "M 28 38 C 54 46 80 68 104 92 L 90 106 C 66 88 42 72 22 60 Z", "wood", sh=False, bbox=(22, 38, 104, 106), flat=False, clip=hill)
    for x, y, r_ in ((42, 52, 8.5), (58, 60, 11), (74, 74, 12.5), (88, 86, 9.5), (64, 88, 7.5), (48, 74, 6.5), (94, 96, 7.5), (78, 96, 6)):
        P(g, rpoly([(x - r_, y + r_ * 0.4), (x - r_ * 0.5, y - r_), (x + r_ * 0.8, y - r_ * 0.7), (x + r_, y + r_ * 0.5), (x, y + r_)], r_ * 0.35), "rock", sh=True, gloss=True)
    for x, y, r_ in ((36, 32, 4.5), (24, 48, 3.8), (106, 72, 4.5)):
        P(g, circ(x, y, r_), "rock", sh=True)
    dust = (Shape().disc(62, 108, 11).disc(78, 105, 13.5).disc(95, 104, 12.5)
            .disc(107, 106, 9.5).disc(86, 96, 10))
    P(g, dust, "storm", hem=True, sh=True, bbox=(50, 86, 117, 119), crown=0.6)


# ----------------------------------------------------------------- objects
@sym("1f9ec", "DNA: a thick double helix of a blue strand and a pink strand twisting round each other with five vivid colour-coded base-pair rungs between them, tilted diagonally")
def _(g):
    g.xf = R(32, 64, 64)
    n = 40
    pa = [(64 + 24 * math.sin(i / n * 3 * math.pi), 10 + i / n * 108) for i in range(n + 1)]
    pb = [(64 - 24 * math.sin(i / n * 3 * math.pi), 10 + i / n * 108) for i in range(n + 1)]
    rung_ramps = ("gold", "red", "teal", "lime", "orange")
    for idx, i in enumerate((4, 12, 20, 28, 36)):
        xa, ya = pa[i]
        xb, yb = pb[i]
        L(g, f"M {f(xa)} {f(ya)} L {f(xb)} {f(yb)}", 6.4, rung_ramps[idx], sh=False)
    L(g, catmull(pb), 13.5, "pink", sh=True, flat=False, bbox=(30, 6, 98, 122))
    L(g, catmull(pa), 13.5, "blue", sh=True, flat=False, bbox=(30, 6, 98, 122))
    HL(g, catmull(pa[:20]), 3.0, 0.5)
    g.xf = None


@sym("1fa8d", "net with handle: a honey-wood handle extending down-left from a silver ferrule to a coral hoop with a billowing mint-glass mesh bag of clipped white lattice curves")
def _(g):
    # Wooden handle extending cleanly downward-left outside the hoop and bag
    L(g, "M 16 112 L 54 74", 10, "wood", sh=True)
    # Silver ferrule connecting handle to coral hoop
    g.xf = R(45, 54, 74)
    P(g, rr(48, 66, 12, 14, 3), "steel", sh=True)
    g.xf = None
    # Translucent billowing mesh bag hanging cleanly to the right/down-right, completely clear of the handle
    g.xf = R(-40, 74, 48)
    bag = "M 42 46 C 44 82 58 106 74 110 C 90 106 104 82 106 46 Z"
    P(g, bag, "glass", sh=False, flat=False, op=0.58, bbox=(42, 46, 106, 110))
    for d in (
        "M 52 46 C 54 74 62 94 74 108",
        "M 64 46 C 64 72 68 92 74 108",
        "M 84 46 C 84 72 80 92 74 108",
        "M 96 46 C 94 74 86 94 74 108",
        "M 43 65 Q 74 78 105 65",
        "M 48 84 Q 74 96 100 84",
        "M 56 98 Q 74 106 92 98",
    ):
        I(g, d, "#FFFFFF", w=2.8, op=0.95, clip=bag)
    L(g, ell(74, 46, 32, 13), 8.5, "rose", sh=True, bbox=(38, 28, 110, 64))
    HL(g, "M 50 40 Q 64 34 80 35", 2.8, 0.6)
    g.xf = None


# ----------------------------------------------------------------- clothing
@sym("1fa71", "one-piece swimsuit: a blue swimsuit in front view with two shoulder straps, a scooped neckline, a ruched waist band and strongly high-cut leg openings curving up to the hips, with a white side stripe")
def _(g):
    d = "M 42 6 H 52 L 56 34 Q 64 44 72 34 L 76 6 H 86 L 92 42 C 94 56 90 64 96 76 C 98 90 86 104 72 114 H 56 C 42 104 30 90 32 76 C 38 64 34 56 36 42 Z"
    P(g, d, "blue", bbox=(30, 6, 98, 114), gloss=True, crown=0.7)
    I(g, "M 56 34 Q 64 44 72 34", "#E6FCFF", w=2.6, op=0.95)
    for y in range(58, 76, 5):
        I(g, f"M 48 {y} Q 64 {y + 6} 80 {y}", "#2D32A6", w=1.8, op=0.5, clip=d)
    I(g, "M 38 50 C 36 66 38 76 46 90", "#FFFFFF", w=2.6, op=0.85, clip=d)
    I(g, "M 90 50 C 92 66 90 76 82 90", "#FFFFFF", w=2.6, op=0.85, clip=d)


@sym("1f45a", "woman's blouse: a lilac short-sleeved blouse with unified puffed sleeves, a smooth scalloped pearl collar, a centre button placket with pearl buttons and a gently fitted waist")
def _(g):
    # Unified blouse silhouette combining puffed short sleeves seamlessly into fitted bodice
    blouse = ("M 42 18 Q 64 26 86 18 L 100 22 C 114 24 118 40 112 52 C 108 58 100 58 96 54 "
              "C 94 76 96 96 98 114 Q 64 118 30 114 C 32 96 34 76 32 54 "
              "C 28 58 20 58 16 52 C 10 40 14 24 28 22 Z")
    P(g, blouse, "purple", bbox=(12, 18, 116, 118), gloss=True, crown=0.7)
    # Subtle sleeve gather creases
    I(g, "M 32 54 Q 34 38 30 24 M 96 54 Q 94 38 98 24", "#5C249C", w=2.0, op=0.35, clip=blouse)
    # Centre placket and pearl buttons
    P(g, rr(60, 32, 8, 84, 0), "storm", sh=False, flat=True, clip=blouse)
    for y in (46, 62, 78, 94):
        I(g, Shape().disc(64, y, 2.6), "#FFFFFF")
    # Unified single-shape scalloped Peter Pan collar (hem traces outer silhouette only)
    collar = ("M 42 18 Q 64 26 86 18 L 90 26 C 88 34 80 38 74 34 C 70 38 66 36 64 32 "
              "C 62 36 58 38 54 34 C 48 38 40 34 38 26 Z")
    P(g, collar, "pearl", hem=True, sh=True, bbox=(38, 18, 90, 38))


def shoe_sole(g, d, ramp="plum"):
    P(g, d, ramp, sh=True, flat=True)


@sym("1f45e", "man's shoe: a glossy brown leather oxford in left-facing side view with a toe cap seam, three pairs of laces over a tongue, a dark oval opening at the collar, a stitched welt, a dark sole and a heel block")
def _(g):
    P(g, rpoly([(82, 90), (111, 90), (109, 111), (84, 111)], 3), "plum", sh=True, flat=True)
    P(g, "M 8 92 C 6 74 20 68 36 66 L 56 59 Q 63 56 66 49 C 70 40 78 36 88 36 H 99 C 105 36 107 39 107 44 C 106 57 112 66 110 80 V 92 Z", "brown", bbox=(6, 36, 110, 92), gloss=True, crown=0.7)
    P(g, "M 81 38 C 88 35 101 34 106 41 C 102 47 88 46 81 38 Z", "plum", sh=False, flat=True)
    I(g, "M 38 66 C 36 80 38 88 40 90", "#54222D", w=2.4)
    I(g, "M 66 60 C 74 64 82 70 92 72", "#54222D", w=2.2, op=0.7)
    for x, y in ((65, 53), (72, 47), (80, 44)):
        I(g, f"M {x} {y} L {x + 8} {y + 8}", "#FFE3C7", w=3)
    welt = rr(6, 88, 106, 9, 4)
    P(g, welt, "plum", sh=True, flat=True)
    dark_rim(g, Shape().fill(welt).fill(rpoly([(82, 90), (111, 90), (109, 111), (84, 111)], 3)), op=0.5)
    I(g, "M 9 92 H 109", "#F2BE8A", w=1.4, op=0.6)
    HL(g, "M 14 80 Q 22 72 36 70", 3.4, 0.7)


@sym("1f461", "woman's sandal: a sculpted tan wooden wedge sandal in side view with a dark sole, graceful pink toe and instep straps and a buckled ankle strap anchored into the heel and instep")
def _(g):
    # Back ankle collar strap behind foot
    L(g, "M 92 48 H 108", 7, "rose", sh=False)
    P(g, "M 102 44 H 112 V 66 H 102 Z", "rose", sh=False)
    # Sculpted wooden wedge platform sole
    wedge = "M 10 86 C 18 82 40 82 60 78 C 80 74 96 66 112 58 L 114 104 Q 114 110 106 110 H 22 C 12 110 8 102 10 92 Z"
    P(g, wedge, "wood", bbox=(8, 58, 114, 110), gloss=True)
    P(g, "M 12 100 H 114 V 106 Q 114 110 106 110 H 20 C 14 110 11 106 12 100 Z", "plum", sh=False, flat=True)
    # Clean arching toe strap and diagonal instep strap anchored into footbed
    P(g, "M 22 86 C 24 64 44 62 52 82 L 42 84 C 38 72 30 72 28 86 Z", "pink", sh=True, gloss=True)
    P(g, "M 54 80 C 60 58 80 54 90 70 L 80 74 C 74 64 64 66 62 79 Z", "pink", sh=True, gloss=True)
    # Side vertical strap anchoring the front ankle strap cleanly down into the instep/heel
    P(g, "M 86 48 L 94 48 L 90 72 L 81 70 Z", "pink", sh=True, gloss=True)
    # Front ankle strap and crisp gold buckle
    P(g, rr(84, 44, 30, 9, 4), "pink", sh=True, gloss=True)
    P(g, rr(94, 42, 9, 13, 2.5), "gold", sh=True)
    I(g, rr(96.5, 45, 4, 7, 1), "#A64E29", op=0.6)


@sym("1f97f", "flat shoe: a red ballet flat in left-facing side view with a recessed dark shoe opening inside the collar, a crisp pink toe bow and a slim dark sole")
def _(g):
    shoe = "M 10 86 C 10 66 28 60 48 64 C 66 66 72 52 78 44 H 108 C 114 54 114 72 110 86 Z"
    P(g, shoe, "red", bbox=(10, 44, 114, 86), gloss=True, crown=0.7)
    # Dark opening tucked cleanly inside the collar silhouette
    P(g, "M 50 64 C 64 66 72 54 78 46 H 104 C 102 58 84 68 50 64 Z", "plum", sh=False, flat=True, clip=shoe)
    P(g, "M 56 64 C 68 65 76 58 84 52 H 100 C 96 60 80 66 56 64 Z", "rose", sh=False, flat=True, clip=shoe)
    P(g, rr(8, 84, 104, 7, 3.5), "plum", sh=True, flat=True)
    # Crisp, distinct two-loop bow with center knot on the vamp
    P(g, rpoly([(28, 66), (17, 57), (17, 73)], 2.5), "pink", sh=True)
    P(g, rpoly([(28, 66), (39, 57), (39, 73)], 2.5), "pink", sh=True)
    P(g, circ(28, 65, 4.4), "gold", sh=True)
    HL(g, "M 16 76 Q 26 70 42 70", 2.8, 0.55)


# ----------------------------------------------------------------- activities
@sym("1f3f8", "badminton: a red-framed racket with a clipped string grid and wrapped pearl grip, tilted beside a pearl feather shuttlecock with an orange cork head")
def _(g):
    g.xf = R(-32, 48, 66)
    L(g, "M 48 74 V 88", 6, "red", sh=False)
    P(g, rr(42, 84, 12, 37, 5), "pearl", hem=True, sh=True)
    for y in (91, 100, 109):
        I(g, f"M 43.5 {y} L 52.5 {y + 3}", "#A7B2DB", w=1.8, op=0.8)
    head = ell(48, 42, 24, 31)
    for k in (-2, -1, 0, 1, 2):
        I(g, f"M {48 + k * 7.5} 10 V 74", "#A7B2DB", w=2.0, op=0.95, clip=head)
        I(g, f"M 22 {42 + k * 9.5} H 74", "#A7B2DB", w=2.0, op=0.95, clip=head)
    L(g, ell(48, 42, 25, 32), 8.5, "red", bbox=(19, 6, 77, 78), sh=True)
    g.xf = R(18, 92, 90)
    skirt = "M 82 84 L 74 54 Q 78 49 83 53 Q 87.5 48 92 53 Q 96.5 48 101 53 Q 106 49 110 54 L 102 84 Z"
    P(g, skirt, "pearl", hem=True, sh=True, gloss=True)
    for dx in (-5.6, 0, 5.6):
        I(g, f"M {92 + dx * 0.7} 83 L {92 + dx * 1.62} 54", "#A7B2DB", w=1.8)
    I(g, "M 74 67 H 110", "#A7B2DB", w=1.6, op=0.75, clip=skirt)
    P(g, circ(92, 92, 11), "orange", sh=True, bbox=(81, 81, 103, 103), gloss=True)
    P(g, rr(81, 80.5, 22, 5.5, 2.5), "red", sh=False, flat=True)
    g.xf = None


@sym("1fa85", "pinata: a left-facing donkey pinata made of layered fringed paper bands in pink, yellow, teal and orange over its body, head, ears and legs, with a pale mouth patch, a glossy eye, a tail tassel and a rope tied to a stick above")
def _(g):
    L(g, "M 68 8 H 116", 5, "wood", sh=True)
    L(g, "M 88 8 V 44", 3, "steel", sh=False, flat=True)
    P(g, rr(84.5, 4, 7, 8.5, 2.5), "steel", sh=False, flat=True)
    for x in (48, 59, 87, 98):
        leg = rr(x - 5.5, 74, 11, 37, 4.5)
        P(g, leg, "pink", sh=True, flat=False)
        for k in range(4):
            I(g, f"M {x - 8} {84 + k * 7} h 16", "#FFE03D" if k % 2 else "#29D4E8", w=2.8, clip=leg)
    L(g, "M 104 58 C 118 58 122 70 117 86", 9, "orange", sh=True, bbox=(100, 54, 124, 90))
    I(g, "M 113 78 L 122 80", "#FFE03D", w=2.8)
    body = ell(74, 64, 36, 26)
    P(g, body, "pink", bbox=(38, 38, 110, 90), gloss=True)
    for k, c in enumerate(("yellow", "teal", "orange", "purple", "yellow")):
        y = 46 + k * 9
        P(g, f"M 34 {y} Q 54 {y + 8} 74 {y} Q 94 {y + 8} 114 {y} V {y + 8} Q 94 {y + 16} 74 {y + 8} Q 54 {y + 16} 34 {y + 8} Z", c, sh=False, clip=body, flat=True)
    head = "M 34 56 C 22 36 28 16 44 14 C 58 14 62 28 56 40 C 50 50 44 56 34 56 Z"
    for x, rot in ((44, -14), (54, 12)):
        P(g, Shape().fill(ell(x, 10, 5.6, 14)).tf(R(rot, x, 18)), "orange", sh=True, gloss=True)
    P(g, head, "pink", sh=True, bbox=(24, 12, 62, 58), gloss=True)
    for k, c in enumerate(("yellow", "teal")):
        P(g, f"M 28 {26 + k * 12} Q 42 {32 + k * 12} 58 {26 + k * 12} V {32 + k * 12} Q 42 {38 + k * 12} 28 {32 + k * 12} Z", c, sh=False, clip=head, flat=True)
    P(g, ell(28, 49, 11, 9), "cream", sh=True, flat=False)
    eye_s(g, 38, 30, 3.6)
    I(g, Shape().disc(23, 47, 2), "#26111F")


@sym("1f9f5", "thread: a wooden spool with round discs top and bottom and a hole ring, tightly wound with glossy red thread in visible rows, a loose thread end hanging off the side and a steel needle threaded and stuck in the thread")
def _(g):
    P(g, rr(32, 22, 64, 84, 6), "red", bbox=(32, 22, 96, 106), gloss=True)
    for y in range(26, 104, 6):
        I(g, f"M 34 {y} Q 64 {y + 4} 94 {y}", "#9C1143", w=1.8, op=0.5)
        I(g, f"M 34 {y + 2.4} Q 64 {y + 6.4} 94 {y + 2.4}", "#FF9A8A", w=1.2, op=0.45)
    P(g, rr(22, 8, 84, 15, 6), "wood", sh=True, gloss=True)
    P(g, rr(22, 105, 84, 15, 6), "wood", sh=True, gloss=True)
    I(g, ell(64, 15, 9, 3.2), "#6E3A26", op=0.8)
    L(g, "M 92 80 C 110 80 116 88 112 97 C 109 105 118 108 115 118", 3.6, "red", sh=False, flat=True)
    # Back loop of red thread entering the transformed needle eye at (56, 44.3)
    L(g, "M 56 44.3 C 62 34 74 38 72 52", 2.8, "rose", sh=False, flat=True)
    g.xf = R(-30, 72, 72)
    L(g, "M 72 36 V 78", 4.4, "steel", hem=True, sh=True)
    I(g, ell(72, 41, 1.6, 4), "#5C678F")
    g.xf = None
    # Front thread passes through the transformed needle eye (56, 44.3) and falls down the spool
    L(g, "M 56 44.3 C 42 38 38 52 44 62 C 49 72 42 78 40 84", 2.8, "rose", sh=False, flat=True)


@sym("1f391", "moon viewing: a large golden full moon with soft craters behind a pyramid of six pearl rice dumplings on a wooden stand, with tall sand-coloured pampas grass arching at the left")
def _(g):
    # Moon off-centre and golden: a cream moon centred over the dumplings read as a mushroom at 16px.
    glow(g, 76, 48, 56, "#FFE98A", 0.4)
    P(g, circ(76, 48, 42), dict(highlight="#FFFCE0", core="#FFE98A", falloff="#F9C349", deep="#D98A3A", bounce="#FFB07A"), bbox=(34, 6, 118, 90), gloss=True)
    for x, y, r_ in ((62, 28, 6), (90, 24, 5), (100, 46, 8), (104, 66, 4)):
        I(g, ell(x, y, r_, r_ * 0.9), "#D98A3A", op=0.3)
    for x0, x1, x2, top in ((34, 34, 40, 34), (28, 24, 12, 16)):
        L(g, f"M {x0} 118 Q {x1} 70 {x2} {top + 22}", 3.4, "wood", sh=False, flat=True)
        lean = -1 if x2 < x0 else 1
        for k in range(6):
            side = 1 if k % 2 else -1
            y = top + 34 - k * 5
            g.xf = R(lean * 8 + side * (30 - k * 4), x2, y)
            P(g, f"M {x2} {y + 4} C {x2 - 7} {y - 6} {x2 - 5} {y - 18} {x2} {y - 25} C {x2 + 5} {y - 18} {x2 + 7} {y - 6} {x2} {y + 4} Z", "sand", sh=True, flat=True)
            g.xf = None
    P(g, rpoly([(52, 104), (100, 104), (105, 121), (47, 121)], 3), "wood", sh=True)
    I(g, Shape().disc(76, 113, 4), "#6E3A26", op=0.8)
    P(g, rr(38, 98, 76, 9, 3), "wood", sh=True)
    for y, xs in ((87, (54, 76, 98)), (69, (65, 87)), (51, (76,))):
        for x in xs:
            P(g, circ(x, y, 11.6), "pearl", hem=True, sh=True, bbox=(x - 11.6, y - 11.6, x + 11.6, y + 11.6), gloss=True)


@sym("1f3d0", "volleyball: a pearl sphere with a crisp periwinkle hem divided into three non-overlapping curved panels in blue, yellow and pearl with clean curved leather seams")
def _(g):
    cl = circle_d(64, 64, 56)
    P(g, cl, "pearl", hem=True, bbox=(8, 8, 120, 120), gloss=True, crown=0.7)
    # One sector is drawn three times by 120-degree rotation, so the seams and the panel lines clipped to them always agree.
    top, br = arc_pt(64, 64, 58, -90), arc_pt(64, 64, 58, 30)
    c0 = (52, 34)
    c1 = apply(R(120), *c0)
    seam = f"M 64 64 Q {f(c0[0])} {f(c0[1])} {f(top[0])} {f(top[1])}"
    sector = f"{seam} {arc(64, 64, 58, -90, 30, move=False)} Q {f(c1[0])} {f(c1[1])} 64 64 Z"
    (tx, ty), (bx, by) = arc_pt(64, 64, 56, -90), arc_pt(64, 64, 56, 30)
    panel = f"M 64 64 Q {f(c0[0])} {f(c0[1])} {f(tx)} {f(ty)} {arc(64, 64, 56, -90, 30, move=False)} Q {f(c1[0])} {f(c1[1])} 64 64 Z"
    for rot, ramp in ((0, "blue"), (120, "yellow")):
        P(g, Shape().fill(sector).tf(R(rot)), ramp, sh=False, clip=cl, bbox=(8, 8, 120, 120), gloss=True)
    for rot, col in ((0, "#1D46B8"), (120, "#D49312"), (240, "#8F9CC9")):
        g.xf = R(rot)
        I(g, "M 82 4 C 72 30 76 50 88 74 M 102 10 C 90 32 94 54 108 78", col, w=2.4, op=0.65, clip=panel)
        g.xf = None
    for rot in (0, 120, 240):
        g.xf = R(rot)
        I(g, seam, "#5C678F", w=2.8, op=0.85, clip=cl)
        g.xf = None
    HL(g, arc(64, 64, 46, 200, 250), 5, 0.65)


@sym("1faa2", "knot: a thick twisted sand-coloured rope tied in an overhand trefoil knot whose strands visibly pass over and under each other, with diagonal twist ticks and two loose ends bound in red whipping at the lower corners")
def _(g):
    def pt(t):
        return (64 + 10.23 * (math.sin(t) + 2 * math.sin(2 * t)), 54 + 10.23 * (math.cos(t) - 2 * math.cos(2 * t)))

    def run(a, b, n):
        return [pt(a + (b - a) * i / n) for i in range(n + 1)]

    def rope(ps, core=None):
        d = catmull(ps)
        I(g, d, "#A8702E", w=19)
        I(g, catmull(core or ps), "#F2C877", w=15.4)
        I(g, catmull(core or ps), "#FFF3C9", w=5, op=0.65)
        for (x0, y0), (x1, y1) in list(zip(core or ps, (core or ps)[1:]))[::2]:
            a = math.atan2(y1 - y0, x1 - x0) + 0.75
            I(g, f"M {f(x0 - 5.6 * math.cos(a))} {f(y0 - 5.6 * math.sin(a))} L {f(x0 + 5.6 * math.cos(a))} {f(y0 + 5.6 * math.sin(a))}", "#A8702E", w=1.9, op=0.5)
    for s in (-1, 1):
        end = [bez((64 + s * 53, 113), (64 + s * 43, 100), (64 + s * 34, 92), (64 + s * 22, 82), i / 10) for i in range(11)]
        rope(end)
        (x0, y0), (x1, y1) = end[1], end[2]
        a = math.atan2(y1 - y0, x1 - x0) + math.pi / 2
        I(g, f"M {f(x0 - 7.4 * math.cos(a))} {f(y0 - 7.4 * math.sin(a))} L {f(x0 + 7.4 * math.cos(a))} {f(y0 + 7.4 * math.sin(a))}", "#C13B2E", w=5)
    tau = 2 * math.pi
    rope(run(0, tau, 72))
    # The loop is laid once, then only the "over" strand is repainted at each crossing. The core runs past the outline
    # so the repaint has no visible end caps.
    n = 180
    P_ = [pt(tau * i / n) for i in range(n)]
    hits = []
    for i in range(n):
        for j in range(i + 12, n):
            if n - (j - i) > 12 and math.dist(P_[i], P_[j]) < 1.4 and all(math.dist(P_[i], h[2]) > 8 for h in hits):
                hits.append((i, j, P_[i]))
    for i, j, _p in hits:
        t = max((tau * i / n, tau * j / n), key=lambda v: -math.sin(3 * v))
        rope(run(t - 0.2, t + 0.2, 8), run(t - 0.36, t + 0.36, 12))


def slipper(g, ox, oy, sc, ramp):
    g.xf = mm(T(ox, oy), S(sc, sc, 64, 64))
    # Graceful ankle ribbons arching up and looping
    L(g, "M 74 68 C 82 46 94 34 108 38 C 118 42 114 56 102 58", 4.2, "rose", sh=False)
    L(g, "M 86 64 C 98 52 110 56 116 70", 3.8, "pink", sh=False)
    # Sleek satin pointe slipper silhouette
    body = ("M 10 86 C 10 74 22 68 42 70 C 56 72 68 68 82 62 C 94 58 104 66 102 78 "
            "C 100 94 86 98 66 98 H 24 C 14 98 10 92 10 86 Z")
    P(g, body, ramp, bbox=(10, 60, 104, 98), gloss=True, crown=0.8)
    # Recessed dark opening cleanly inside the upper edge
    P(g, "M 48 72 C 62 72 74 68 86 64 C 92 66 92 74 82 78 C 68 80 56 78 48 72 Z", "plum", sh=False, flat=True, clip=body)
    P(g, "M 54 73 C 66 73 76 70 84 67 C 88 70 86 74 80 76 C 68 78 58 76 54 73 Z", "rose", sh=False, flat=True, clip=body)
    # Subtle sole line & vamp sheen
    I(g, "M 16 93 C 40 97 70 97 94 92", "#9C1E63", w=2.0, op=0.45)
    HL(g, "M 18 78 Q 30 74 44 76", 2.8, 0.65)
    g.xf = None


@sym("1fa70", "ballet shoes: a pair of graceful pink satin ballet slippers with sleek toes, recessed openings and looping satin ankle ribbons")
def _(g):
    slipper(g, -4, -22, 0.88, "rose")
    slipper(g, 4, 14, 0.94, "pink")


@sym("1f460", "high-heeled shoe: a glossy red pump in left-facing side view whose sole slopes up from a pointed toe at the left to a raised heel seat at the right, with a dipped throat, a back counter, a slim stiletto post and a thin dark sole")
def _(g):
    # stiletto first, so the heel seat covers its top
    P(g, "M 94 70 L 110 64 L 107 118 H 101 Z", "red", sh=True, bbox=(94, 64, 110, 118))
    # pump: rounded toe box at the left, low dipped throat, tall back counter at the right
    upper = ("M 8 104 C 4 88 18 80 32 79 C 44 78 52 80 58 78 C 74 72 88 62 98 50 L 108 48 C 116 54 116 62 110 68 "
             "C 84 86 50 102 16 110 C 12 111 8 109 8 104 Z")
    P(g, upper, "red", bbox=(6, 32, 116, 111), gloss=True, crown=0.7)
    P(g, "M 58 78 C 74 72 88 62 98 50 L 108 48 C 104 58 96 64 88 68 C 76 74 66 78 58 78 Z", "rose", sh=False, flat=True)
    P(g, "M 12 108 C 46 100 82 86 110 66 L 111 72 C 84 92 48 106 14 113 Z", "plum", sh=True, flat=True)
    HL(g, "M 14 96 Q 22 88 36 87", 3.2, 0.6)
    HL(g, "M 106 54 Q 109 58 107 64", 2.6, 0.55)


@sym("1f94d", "lacrosse: a long wooden shaft ending in a red oval scoop head strung with a wide pearl mesh of thick crossing cords, and a lime rubber ball beside it, tilted diagonally")
def _(g):
    g.xf = R(-30, 64, 68)
    P(g, rr(59, 60, 10, 62, 5), "wood", sh=True)
    P(g, rpoly([(52, 66), (76, 66), (70, 54), (58, 54)], 3), "steel", sh=False)
    # shield head: wide scoop at the top narrowing to the throat on the shaft, strung with a diamond mesh;
    # the old oval with lines through one centre read as a spoked wheel
    head = "M 64 62 C 52 56 42 42 42 24 C 42 10 52 4 64 4 C 76 4 86 10 86 24 C 86 42 76 56 64 62 Z"
    P(g, head, "pearl", sh=False, flat=True, op=0.35)
    # Cords run at 45 degrees, one full direction above the other, so the weave keeps the same order everywhere.
    for sg in (-1, 1):
        for k in range(-5, 6):
            x0 = 64 + k * 11
            d = f"M {x0 - sg * 40} -6 L {x0 + sg * 40} 74"
            I(g, d, "#92A0C4", w=3.6, op=0.9, clip=head)
            I(g, d, "#FFFFFF", w=1.8, clip=head)
    L(g, head, 7.5, "red", sh=True, bbox=(38, 0, 90, 66))
    g.xf = None
    P(g, circ(90, 40, 13.5), "lime", bbox=(76.5, 26.5, 103.5, 53.5), gloss=True)


@sym("1f97b", "sari: a draped saffron-orange and magenta sari garment with a scooped blouse neckline, crisp pleated skirt with a gold hem border and a diagonal draped pallu sash with gold trim")
def _(g):
    # Trailing end of the draped pallu behind the left shoulder
    P(g, "M 26 26 L 44 18 L 42 74 L 18 68 Z", "orange", sh=True, gloss=True)
    I(g, "M 23 64 L 40 70", "#FFCF38", w=3.2)
    # Fitted magenta-pink choli blouse with scooped neckline (garment only, no head/figure)
    blouse = "M 36 16 H 50 Q 64 28 78 16 H 92 L 106 34 L 96 48 L 88 42 V 54 H 40 V 42 L 32 48 L 22 34 Z"
    P(g, blouse, "pink", bbox=(22, 16, 106, 54), gloss=True)
    I(g, "M 48 16 Q 64 30 80 16", "#FFCF38", w=3.0)
    # Flowing pleated saffron-orange sari skirt
    skirt = "M 38 52 H 90 L 108 116 Q 64 120 20 116 Z"
    P(g, skirt, "orange", bbox=(20, 52, 108, 120), gloss=True, crown=0.6)
    for k in range(7):
        I(g, f"M {44 + k * 6.6} 56 L {30 + k * 11.4} 114", "#B82E42", w=2.0, op=0.45, clip=skirt)
        I(g, f"M {46.5 + k * 6.6} 56 L {33 + k * 11.4} 114", "#FFE082", w=1.4, op=0.5, clip=skirt)
    # Rich gold border along skirt hem
    P(g, rr(18, 105, 92, 11, 2), "gold", sh=False, flat=True, clip=skirt)
    # Diagonal draped pallu sash sweeping from right waist up over left shoulder
    pallu = "M 36 16 L 54 16 C 64 38 78 52 94 64 L 88 80 C 66 66 48 48 34 30 Z"
    P(g, pallu, "orange", sh=True, gloss=True, bbox=(34, 16, 94, 80))
    I(g, "M 37 28 C 52 46 68 62 88 76", "#FFCF38", w=3.2, op=0.95)
    I(g, "M 51 19 C 62 39 76 53 92 66", "#FFCF38", w=2.2, op=0.85)


@sym("1fa72", "briefs: red underwear in front view with a pearl waistband carrying a stitched stripe, curved leg openings meeting a proper gusset width at the bottom, and clean front seams")
def _(g):
    d = "M 14 30 H 114 V 50 C 106 60 94 70 86 84 C 81 94 78 104 75 110 H 53 C 50 104 47 94 42 84 C 34 70 22 60 14 50 Z"
    P(g, d, "red", bbox=(14, 30, 114, 110), gloss=True, crown=0.7)
    P(g, rr(12, 24, 104, 14, 5), "pearl", hem=True, sh=True)
    I(g, "M 16 31 H 112", "#A7B2DB", w=1.8, op=0.9)
    I(g, "M 32 46 C 40 62 48 78 54 96 M 96 46 C 88 62 80 78 74 96", "#9C1143", w=2, op=0.4)
    I(g, "M 64 42 V 76", "#9C1143", w=1.8, op=0.4)
    I(g, "M 22 54 C 36 66 48 82 54 104 M 106 54 C 92 66 80 82 74 104", "#FF9A8A", w=1.6, op=0.55)


@sym("1f32c", "wind face: a round pale-blue face with a swirl of cloud-white hair swept back, knitted brows, closed eyes, a bulging cheek and puckered lips at the right that blow three long curling streams of wind")
def _(g):
    # hair: one cloud behind the head, trailing away from the blow and ending in a curl
    L(g, "M 26 88 C 14 88 8 98 13 106 C 18 112 27 107 24 100", 8, "pearl", hem="#8E9CD6", sh=False, bbox=(4, 14, 90, 114))
    P(g, Shape().disc(44, 30, 14).disc(29, 32, 15).disc(17, 45, 13).disc(12, 62, 11).disc(18, 78, 12), "pearl", hem="#8E9CD6", sh=False, bbox=(1, 10, 90, 114))
    head_ = "M 48 20 C 66 18 78 30 81 46 C 83 54 85 57 90 60 C 95 63 95 69 90 72 C 94 76 92 82 87 83 C 84 98 70 108 52 108 C 30 108 16 90 16 66 C 16 40 28 22 48 20 Z"
    P(g, head_, "glass", bbox=(14, 14, 100, 118), gloss=False, crown=1.0)
    P(g, Shape().disc(33, 33, 13).disc(50, 26, 14).disc(67, 30, 11), "pearl", hem="#8E9CD6", bbox=(20, 10, 82, 48), gloss=False)
    soft(g, circ(68, 80, 12), "#FFFFFF", 0.4, 3, clip=head_)
    blush(g, 66, 81, 9, 7, op=0.55)
    I(g, "M 33 64 Q 40 70 47 64 M 60 61 Q 67 67 74 61", INKC, w=3.8)
    I(g, "M 31 51 L 46 54.5 M 76 48.5 L 62 53", INKC, w=3.6)
    # lips pushed forward round the opening
    P(g, Shape().fill(ell(90.5, 67.4, 5.6, 5)).fill(ell(89.5, 77, 5, 4.6)).fill(ell(87, 72, 4, 6)), "rose", bbox=(82, 62, 98, 82), gloss=False)
    I(g, ell(92.6, 72.2, 3.2, 2.7), INKC)
    for d, w in (("M 101 65 C 108 60 118 50 115 38 C 112 29 101 32 104 40", 6.5), ("M 102 73 H 122", 6.5), ("M 101 81 C 110 84 120 92 117 104 C 114 113 102 110 105 102", 6.5)):
        L(g, d, w, "teal", sh=False, bbox=(96, 26, 124, 114))


@sym("1f9ff", "nazar amulet: a teardrop-shaped glass talisman with a gold loop on top and concentric rings of deep blue, white, light blue and a black pupil with a bright highlight, with a glossy rim light")
def _(g):
    L(g, circle_d(64, 10, 6), 4.6, "gold", sh=True)
    td = "M 64 14 C 100 44 112 72 98 96 C 90 112 76 120 64 120 C 52 120 38 112 30 96 C 16 72 28 44 64 14 Z"
    P(g, td, "navy", bbox=(18, 14, 110, 120), gloss=True, crown=0.7)
    P(g, circ(64, 78, 36), "pearl", sh=False, bbox=(28, 42, 100, 114))
    P(g, circ(64, 78, 28), "glass", sh=False, bbox=(36, 50, 92, 106), crown=0.9)
    P(g, circ(64, 78, 17), "plum", sh=False, flat=True)
    I(g, Shape().disc(58, 71, 5), "#FFFFFF", op=0.9)
    I(g, Shape().disc(70, 86, 2), "#E6FCFF", op=0.8)
    HL(g, "M 36 56 C 40 44 50 32 62 24", 4, 0.6)
