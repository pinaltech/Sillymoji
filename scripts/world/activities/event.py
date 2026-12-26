"""Activities: events & celebrations (21) and arts & crafts (7)."""
import math
from objlib import *
from reg import sym

RAMPS["needle"] = dict(highlight="#3FB58A", core="#168066", falloff="#0C5E5C", deep="#083F48", bounce="#2FA08C")
RAMPS["needle_lit"] = dict(highlight="#5CCB9A", core="#249A78", falloff="#127468", deep="#083F48", bounce="#2FA08C")



@sym("1f383", "jack-o-lantern: an orange ribbed pumpkin with a curled, ridged green stem and a deeply framed glowing carved face of triangle eyes, a nose and a jagged grin")
def _(g):
    P(g, "M 55 40 C 59 28 57 20 61 12 Q 67 5 77 10 Q 80 13 76 16 C 70 20 71 30 75 40 Z", "green", sh=True)
    I(g, taper_d((60.4, 42), (63, 30), (60, 21), (65, 13.5), 2.6, 0.6) + " " + taper_d((68.4, 42), (65, 29), (66, 19), (72, 13), 2.4, 0.6), "#0D696B", op=0.42)
    P(g, Shape().fill(ell(36, 72, 28, 38)).fill(ell(92, 72, 28, 38)).fill(ell(53, 72, 32, 42)).fill(ell(75, 72, 32, 42)), "orange", bbox=(8, 30, 120, 114), gloss=True, crown=0.7)
    # each rib runs from the upper notch between two lobes to the lower one
    ribs = [taper_d((64 + s * 39, 72), (64 + s * 39, 72 + v * 14), (64 + s * 34, 72 + v * 27), (64 + s * 25.0, 72 + v * 37.8), 2.8, 0.8) for s in (-1, 1) for v in (-1, 1)]
    I(g, " ".join(ribs), "#C13B2E", op=0.34)
    glow(g, 64, 74, 42, "#FFE03D", 0.3)
    # Deep warm-plum carved rind cavities for bold 16px legibility
    eyes_cav = "M 35 64 L 54 64 L 45 45 Z M 74 64 L 93 64 L 83 45 Z M 64 66 L 56 80 H 72 Z"
    mouth_cav = "M 32 82 L 42 89 L 49 84 L 57 90 L 64 84 L 71 90 L 79 84 L 86 89 L 96 82 C 91 102 78 106 64 106 C 50 106 37 102 32 82 Z"
    I(g, eyes_cav, "#4A1830")
    I(g, mouth_cav, "#4A1830")
    # Bright glowing candlelit inner cores
    eyes_glow = "M 39 62 L 52 62 L 46 50 Z M 76 62 L 89 62 L 82 50 Z M 64 70 L 59 78 H 69 Z"
    mouth_glow = "M 37 86 L 44 92 L 50 88 L 57 93 L 64 88 L 71 93 L 78 88 L 84 92 L 91 86 C 86 100 76 102 64 102 C 52 102 42 100 37 86 Z"
    I(g, eyes_glow, "#FFFCE0")
    I(g, mouth_glow, "#FFFCE0")


@sym("1f384", "Christmas tree: three stacked green tiers with needle strokes and hanging pearl garlands, red, blue and gold baubles, a brown trunk and a glowing yellow star on top")
def _(g):
    P(g, rr(55, 88, 18, 31, 4), "wood", sh=True)
    I(g, taper_d((60.4, 119), (60.8, 113), (61, 108), (60.6, 103), 2.2, 0.6) + " " + taper_d((67, 119), (66.6, 115), (66.8, 112), (66.4, 108), 2, 0.6), "#6E3A26", op=0.4)
    # garlands run past both sides of their tier and are cut off by it; needle strokes keep clear of the baubles
    for y, w, h, swag, needles in ((101, 100, 46, "M 28 79 Q 64 97 100 79", (25, 54, 66, 76, 101)), (75, 80, 42, "M 36 54 Q 64 69 92 54", (34, 43, 63, 83, 92)), (50, 56, 38, None, (47, 56, 75, 82))):
        tier = rpoly([(64, y - h), (64 + w / 2, y), (64 - w / 2, y)], 7)
        P(g, tier, "green", sh=True, gloss=True)
        d = " ".join(taper_d((x, y + 0.5), (x, y - 3), (64 + (x - 64) * 0.96, y - 5), (64 + (x - 64) * 0.9, y - 8.4 - k % 2 * 2), 2.4, 0.4) for k, x in enumerate(needles))
        I(g, d, "#0D696B", op=0.42, clip=tier)
        if swag:
            I(g, swag, "#FFFFFF", w=3, op=0.85, clip=tier)
    for x, y, c in ((40, 95, "red"), (87, 94, "blue"), (62, 86, "yellow"), (72, 65, "red"), (52, 68, "blue"), (66, 42, "yellow")):
        P(g, circ(x, y, 4.8), c, sh=True, shadow=RAMPS["green"]["deep"])
    glow(g, 64, 16, 18, "#FFE03D", 0.5)
    P(g, star_d(64, 16, 13, 0.5, 5, 2), "yellow", sh=False, flat=True)


def burst(g, cx, cy, r0, r1, n, colors, w=4.4, rot=0, dot=3.2, gap=6):
    for i in range(n):
        a = math.radians(rot + i * 360 / n)
        c = colors[i % len(colors)]
        x0, y0 = cx + r0 * math.cos(a), cy + r0 * math.sin(a)
        x1, y1 = cx + r1 * math.cos(a), cy + r1 * math.sin(a)
        L(g, f"M {f(x0)} {f(y0)} L {f(x1)} {f(y1)}", w, c, sh=False, flat=True)
        P(g, circ(cx + (r1 + gap) * math.cos(a), cy + (r1 + gap) * math.sin(a), dot), c, sh=False, flat=True)


def starburst(g, cx, cy, n, r0, r1, colors, w, rot, short=1.0):
    """Rays that widen from the centre to a round tip; every other one is `short` times as long."""
    for i in range(n):
        a = math.radians(rot + i * 360 / n)
        r = r1 * (short if i % 2 else 1)
        at = lambda q: (cx + q * math.cos(a), cy + q * math.sin(a))
        x, y = at(r)
        ray = tube_outline_d([tuple(at(r0 + (r - r0) * k / 3) for k in range(4))], [(0, 1.4), (.85, w * .95), (1, w)], 6)
        P(g, Shape().fill(ray).disc(x, y, w / 2), colors[i % len(colors)], sh=False, flat=True)


@sym("1f386", "fireworks: two bursts of coloured rays that widen from the centre to round tips, a large red, orange and yellow one with long and short rays and a smaller pink and teal one, with two small sparkles")
def _(g):
    starburst(g, 50, 50, 12, 6, 42, ("red", "orange", "yellow"), 8.4, 12, 0.7)
    starburst(g, 98, 98, 7, 4, 21, ("pink", "teal"), 8, 20)
    for x, y, r in ((106, 26, 10), (24, 106, 8.6)):
        P(g, spark_d(x, y, r, 1), "yellow", sh=False, flat=True)


@sym("1f387", "sparkler: a steel wire stick held at the lower left with a shower of bright yellow, orange and red sparks bursting from its tip at the upper right")
def _(g):
    wire = dict(highlight="#D4DDF2", core="#92A0C4", falloff="#6E7AA8", deep="#4A5480", bounce="#B8C8F5")
    L(g, "M 16 113 L 80 48", 8, wire, sh=True)
    I(g, "M 15.5 110.8 L 62 63.6", "#E6EBFA", w=2.4)
    glow(g, 80, 48, 34, "#FFE03D", 0.55)
    burst(g, 80, 48, 9, 27, 9, ("orange", "yellow", "red"), 6.4, 33, 4.4, 8.2)
    P(g, star_d(80, 48, 17, 0.66, 9, 2.5, 13), "yellow", sh=False, flat=True)
    I(g, spark_d(80, 48, 11, 1.5), "#FFFCE0")
    for x, y in ((28, 36), (108, 100)):
        P(g, spark_d(x, y, 10, 1), "yellow", sh=False, flat=True)


@sym("1f9e8", "firecracker: one fat red paper firecracker with gold bands at both ends and faint wrap seams, tilted to the right, with a curved fuse coming out of its top and a big orange and yellow spark at the end of the fuse")
def _(g):
    m = R(32, 64, 64)
    g.xf = m
    x0, x1, t, b = 41, 87, 36, 116
    lid = lambda y0, y1: f"M {x0} {y0} {arc(64, y0, 23, 180, 0, move=False, ry=6)} L {x1} {y1} {arc(64, y1, 23, 0, 180, move=False, ry=6)} Z"
    P(g, f"M {x0} {t} {arc(64, t, 23, 180, 360, move=False, ry=6)} L {x1} {b} {arc(64, b, 23, 0, 180, move=False, ry=6)} Z", "gold", bbox=(x0, t, x1, b))
    paper = lid(t + 12, b - 12)
    P(g, paper, "red", bbox=(x0, t, x1, b), shadow=None)
    I(g, f"M {x0 - 2} 76 Q 64 86 {x1 + 2} 62 M {x0 - 2} 98 Q 64 108 {x1 + 2} 84", "#9C1143", w=2, op=0.35, clip=paper)
    P(g, ell(64, t, 23, 6), dict(highlight="#FFF7C2", core="#FFE07A", falloff="#F0B23C", deep="#A8601E", bounce="#FFD27A"), sh=False, flat=True)
    I(g, ell(64, t, 4.4, 2), "#7A3326")
    I(g, f"M 64 {t} C 62 24 74 22 70 9", "#C98A55", w=4.4)
    g.xf = None
    for r, ramp in ((19, "orange"), (12, "yellow")):
        ray = [(math.radians(k * 22.5 - 90), r * (.36 if k % 2 else .66 if k % 4 else 1)) for k in range(16)]
        P(g, rpoly([(98 + q * math.cos(a), 24 + q * math.sin(a)) for a, q in ray], 1.2), ramp, sh=False, flat=True)


@sym("2728", "sparkles: three glowing yellow four-pointed sparkle stars, one large and two small, with soft halos")
def _(g):
    for x, y, r_ in ((54, 70, 42), (100, 28, 20), (96, 108, 15)):
        glow(g, x, y, r_ * 1.5, "#FFE03D", 0.3)
        P(g, spark_d(x, y, r_, r_ * 0.1), "yellow", bbox=(x - r_, y - r_, x + r_, y + r_), crown=0.8)


@sym("1f388", "balloon: a red balloon gathered into a small creased knot, with a wavy pearl string")
def _(g):
    L(g, "M 64 106 C 50 112 78 116 62 126", 2.6, "steel", sh=False, flat=True)
    P(g, rpoly([(64, 96), (54, 111), (74, 111)], 3), "red", sh=True, flat=True)
    P(g, "M 64 102 C 20 90 14 4 64 4 C 114 4 108 90 64 102 Z", "red", bbox=(18, 4, 110, 102), gloss=True, crown=0.7)
    I(g, " ".join(taper_d((64 + x * 0.5, 101.4), (64 + x, 104), (64 + x * 1.4, 106), (64 + x * 1.7, 108.6), 2, 0.4) for x in (-3, 3)), "#9C1143", op=0.42)


@sym("1f389", "party popper: a yellow cone with slanted orange stripes and an open mouth at the lower left, firing a burst of coloured confetti pieces and curly streamers toward the upper right")
def _(g):
    cone = rpoly([(10, 120), (34, 46), (82, 94)], 5)
    P(g, cone, "yellow", bbox=(10, 46, 82, 120), gloss=True)
    I(g, " ".join(f"M 4 {y} Q 34 {y - 13} 74 {y - 45}" for y in (79, 98, 117)), "#FF832B", w=4.6, op=0.8, clip=cone)
    P(g, Shape().fill(ell(58, 70, 8, 32)).tf(R(-45, 58, 70)), "orange", sh=False)
    P(g, Shape().fill(ell(58.6, 69.4, 5, 27)).tf(R(-45, 58.6, 69.4)), "brick", sh=False, flat=True)
    for d, c in (("M 66 54 C 80 36 70 24 84 14", "pink"), ("M 80 66 C 100 56 100 42 116 40", "teal"), ("M 56 40 C 52 24 66 20 62 6", "purple")):
        L(g, d, 4.4, c, sh=False, flat=True)
    for x, y, c, rot in ((92, 28, "red", 30), (104, 62, "blue", 60), (69.4, 20, "green", 78), (112, 76, "yellow", 80), (88, 50, "orange", 0)):
        P(g, Shape().fill(rr(x - 5, y - 2.5, 10, 5, 1.5)).tf(R(rot, x, y)), c, sh=False, flat=True)
    for x, y, c in ((85, 38.6, "pink"), (100, 18, "teal"), (116, 62, "red")):
        P(g, circ(x, y, 3.6), c, sh=False, flat=True)


@sym("1f38a", "confetti ball: a golden ball with purple bands split into two hollow half-shells with cream insides, hanging open from a gold ring, with a blue banner dropping between them and a shower of colourful paper pieces")
def _(g):
    # The shells stay apart, their lining is cream and the banner is the only long shape: closed up over streamers they
    # read as a jellyfish, and with a rose lining as body parts.
    I(g, "M 64 17 L 51 26 M 64 17 L 77 26 M 64 17 V 34", "#E09A2B", w=2.8)
    L(g, circle_d(64, 12.8, 4.6), 3.4, "gold", sh=False)
    for s in (-1, 1):
        cx = 64 + s * 26
        g.xf = R(s * 57, cx, 48)
        dome = f"M {cx - 30} 48 {arc(cx, 48, 30, 180, 360, move=False)} Z"
        P(g, dome, "gold", bbox=(cx - 30, 18, cx + 30, 50), shine=False)
        # two latitudes of the shell, bowed like its open rim
        P(g, f"M {cx - 31} 42 Q {cx} 22 {cx + 31} 42 V 33.5 Q {cx} 14 {cx - 31} 33.5 Z", "purple", sh=False, flat=True, clip=dome, bbox=(cx - 30, 24, cx + 30, 42))
        P(g, ell(cx, 48, 30, 9.5), "orange", sh=False)
        P(g, ell(cx, 48, 25.5, 6.8), "cream", sh=False)
        g.xf = None
    P(g, "M 56 34 H 72 V 98 L 64 91 L 56 98 Z", "blue", bbox=(56, 32, 72, 98))
    P(g, rr(53, 30, 22, 6.5, 3), "gold", shadow=RAMPS["blue"]["deep"])
    for x, y, c, rot in ((25, 92, "red", 40), (104, 93, "blue", -40), (41, 107, "purple", -20), (85, 109, "green", 25), (64, 111, "orange", 65), (43, 89, "yellow", 30), (86, 90, "yellow", -50),
                         (21, 111, "teal", 60), (107, 112, "red", 10)):
        P(g, Shape().fill(rr(x - 7, y - 4, 14, 8, 2)).tf(R(rot, x, y)), c, sh=False, flat=True)


@sym("1f38b", "tanabata tree: an arching, jointed green bamboo branch with pointed, ribbed leaves and four hanging coloured paper strips on strings, in orange, pink, yellow and blue")
def _(g):
    p = ((14, 120), (18, 70), (50, 28), (114, 22))
    leaf = "M 0 0 C 8 -9 22 -8 32 0 C 22 6 8 6 0 0 Z"

    def leaves(specs):
        for t, a, s, c in specs:
            g.xf = mm(T(*bez(*p, t)), mm(R(a, 0, 0), S(s)))
            P(g, leaf, c, sh=True, flat=True, bbox=(0, -9, 32, 6))
            I(g, "M 3 -0.4 Q 14 -1.8 26 -0.8", "#0D696B", w=1.8, op=0.42)
            g.xf = None
    leaves(((0.5, 78, 0.8, "green"), (0.79, 70, 0.7, "green")))
    L(g, f"M {p[0][0]} {p[0][1]} C {p[1][0]} {p[1][1]} {p[2][0]} {p[2][1]} {p[3][0]} {p[3][1]}", 5.6, "leaf", sh=True)
    nodes = []
    for t in (0.1, 0.29, 0.48, 0.64, 0.8):
        (x0, y0), (x, y), (x1, y1) = (bez(*p, t + e) for e in (-0.01, 0, 0.01))
        ln = math.hypot(x1 - x0, y1 - y0)
        ux, uy = (x1 - x0) / ln, (y1 - y0) / ln
        nodes.append(poly_d([(x + a * ux * 0.9 - b * uy * 2.7, y + a * uy * 0.9 + b * ux * 2.7) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))]))
    I(g, " ".join(nodes), "#0A4A4D", op=0.45)
    leaves(((0.22, -118, 0.85, "green"), (0.4, -152, 0.95, "lime"), (0.42, -88, 1.0, "green"), (0.62, -128, 1.0, "lime"),
            (0.66, -62, 0.95, "green"), (0.86, -112, 0.8, "green"), (0.88, -42, 0.8, "lime"), (0.99, 28, 0.7, "green")))
    for t, dy, c in ((0.36, 13, "orange"), (0.56, 14, "pink"), (0.725, 15, "yellow"), (0.88, 13, "blue")):
        x, y = bez(*p, t)
        I(g, f"M {f(x)} {f(y)} V {f(y + dy + 3)}", "#92A0C4", w=2)
        P(g, rr(x - 7, y + dy, 14, 36, 2.5), c, sh=True, flat=True)
        I(g, f"M {f(x)} {f(y + dy + 8)} V {f(y + dy + 28)}", "#FFFFFF", w=2, op=0.7)


@sym("1f38d", "pine decoration: three bamboo stalks of different heights with slanted cut tops, wrapped in a sand straw mat with a red cord, with fans of dark blue-green pine needles and plum blossoms in front")
def _(g):
    for x, yl, yr in ((28, 56, 34), (76, 66, 44), (52, 35, 10)):
        w = 24
        P(g, poly_d([(x, yl + 1), (x + w, yr + 4), (x + w, 110), (x, 110)]), "green", sh=True, bbox=(x, yr, x + w, 110), gloss=False)
        for y in range(yl + 18, 100, 22):
            I(g, f"M {x + 1.5} {y} Q {x + w / 2} {y + 4} {x + w - 1.5} {y}", "#0D696B", w=2.4, op=0.6)
        a, h = math.degrees(math.atan2(yr - yl, w)), math.hypot(w, yr - yl) / 2
        g.xf = R(a, x + w / 2, (yl + yr) / 2)
        P(g, ell(x + w / 2, (yl + yr) / 2, h - 0.4, 8.4), "lime", sh=False, flat=True)
        P(g, ell(x + w / 2, (yl + yr) / 2, h - 3.6, 5.6), "cream", sh=False, flat=True)
        g.xf = None
    mat = rr(26, 92, 76, 28, 6)
    P(g, mat, "sand", sh=True, bbox=(26, 92, 102, 120))
    I(g, " ".join(f"M {x} 88 V 124" for x in range(32, 98, 8)), "#A8702E", w=1.6, op=0.35, clip=mat)
    P(g, rr(24, 107, 80, 6, 3), "red", sh=True, flat=True)
    for cx, cy, a0, a1 in ((36, 96, 175, 285), (92, 96, 255, 365), (64, 98, 205, 335)):
        for k in range(9):
            x, y = arc_pt(cx, cy, 25 - abs(k - 4) * 1.2, a0 + (a1 - a0) * k / 8)
            L(g, f"M {cx} {cy} L {f(x)} {f(y)}", 3.4, "needle_lit" if k % 2 else "needle", sh=False, flat=True)
    for cx, cy in ((36, 94), (64, 96), (92, 94)):
        P(g, Shape().disc(cx, cy, 3).disc(*arc_pt(cx, cy, 4.4, -90), 3.7).disc(*arc_pt(cx, cy, 4.4, -18), 3.7).disc(*arc_pt(cx, cy, 4.4, 54), 3.7)
          .disc(*arc_pt(cx, cy, 4.4, 126), 3.7).disc(*arc_pt(cx, cy, 4.4, 198), 3.7), "rose", sh=True)
        I(g, Shape().disc(cx, cy, 2.2), "#FFCF38")


def doll(g, cx, robe, hair, layer, fold, fan=False):
    d = (f"M {cx - 11} 52 C {cx - 21} 56 {cx - 25} 84 {cx - 28} 111 Q {cx - 28} 115 {cx - 24} 115 H {cx + 24} Q {cx + 28} 115 {cx + 28} 111 "
         f"C {cx + 25} 84 {cx + 21} 56 {cx + 11} 52 Z")
    P(g, d, robe, sh=True, bbox=(cx - 28, 52, cx + 28, 115), gloss=True)
    P(g, poly_d([(cx - 17.4, 50), (cx, 90), (cx + 17.4, 50)]), layer, sh=False, flat=True, clip=d)
    I(g, " ".join(f"M {cx + s * 18} 60 C {cx + s * 15} 72 {cx + s * 16} 82 {cx + s * 18.6} 92" for s in (-1, 1)) + f" M {cx + 3} 94 Q {cx + 6} 106 {cx + 11} 118", fold, w=1.8, op=0.45, clip=d)
    head, vest = Shape().disc(cx, 41, 18).tf(T(1, 1.8)), poly_d([(cx - 13, 50), (cx, 80), (cx + 13, 50)])
    soft(g, head, RAMPS[robe]["deep"], 0.22, 1.6, clip=d)
    P(g, vest, "pearl", sh=False, hem=True, clip=d)
    soft(g, head, PAPER_SHADE, 0.22, 1.6, clip=vest)
    P(g, f"M {cx - 30} 87 Q {cx} 93 {cx + 30} 87 V 95 Q {cx} 101 {cx - 30} 95 Z", "gold", sh=False, flat=True, clip=d)
    P(g, circ(cx, 41, 18), "pearl", hem=True, sh=True, shadow=None, bbox=(cx - 18, 23, cx + 18, 59))
    cap = f"M {cx - 19} 45 C {cx - 23} 13 {cx + 23} 13 {cx + 19} 45 C {cx + 17} 30 {cx + 8} 28 {cx} 28 C {cx - 8} 28 {cx - 17} 30 {cx - 19} 45 Z"
    P(g, cap, hair, sh=False, flat=True)
    dark_rim(g, cap, op=0.42, k=(0.9, -0.5))  # up and right, so the hairline over the pale face stays dark
    I(g, Shape().disc(cx - 6.4, 42, 2.2) + Shape().disc(cx + 6.4, 42, 2.2), INKC)
    I(g, Shape().disc(cx, 50, 2), "#E53650")
    if fan:
        leaf = f"M {cx} 90 L {cx - 17} 75 Q {cx} 62 {cx + 17} 75 Z"
        P(g, leaf, "red", sh=True, flat=True)
        I(g, " ".join(f"M {cx} 90 L {cx + x} {y}" for x, y in ((-9.6, 70), (-3.2, 68), (3.2, 68), (9.6, 70))), "#9C1143", w=1.1, op=0.5, clip=leaf)
        I(g, f"M {cx - 19} 79.2 Q {cx} 63.6 {cx + 19} 79.2", "#FFCF38", w=2.6, clip=leaf)


@sym("1f38e", "Japanese dolls: an emperor doll in a purple robe with a dark hat and an empress doll in a pink robe with a gold crown and a ribbed red fan, both with layered collars and gold sashes, standing side by side on a red platform")
def _(g):
    P(g, rr(6, 110, 116, 11, 4), "red", sh=True)
    P(g, rr(27, 14, 18, 18, 4), "plum", sh=False)
    dark_rim(g, rr(27, 14, 18, 18, 4), op=0.42, k=(0.9, -0.5))
    doll(g, 36, "purple", "plum", dict(highlight="#CDA6FF", core="#B583FF", falloff="#9560EA", deep="#5A2BB8", bounce="#D59BFF"), "#3F1B8C")
    doll(g, 92, "rose", "plum", "pink", "#9C1E63", fan=True)
    P(g, rpoly([(80, 25), (78, 13), (87, 18), (92, 9), (97, 18), (106, 13), (104, 25)], 1.5), "gold", sh=True, flat=True, shadow=RAMPS["plum"]["deep"])


@sym("1f38f", "a wooden pole with a gold finial and two koi windsocks tied to it one above the other, a big red carp and a smaller blue carp of the same shape, each with an open round mouth hoop, an eye, a gill line, scales and a rayed tail fin")
def _(g):
    L(g, "M 12 120 L 12 10", 5, "wood", sh=True)
    P(g, circ(12, 12, 6), "gold", sh=False)
    for y, ramp, ink, s in ((33, "red", "#9C1143", 1), (82, "blue", "#1D3FA8", 0.84)):
        I(g, f"M 12 {y} L 20 {f(y - 6 * s)} M 12 {y} L 20 {f(y + 6 * s)}", "#6E7AA8", w=2.2)
        P(g, circ(12, y, 3.2), "gold", sh=False)
        g.xf = mm(T(18, y), S(s, s, 0, 0))
        body = "M 0 -8 C 30 -24 58 -20 76 -5 C 82 -8 88 -16 94 -18 Q 98 -18 96 -13 Q 90 0 97 13 Q 99 18 94 18 C 88 16 82 11 76 9 C 58 24 30 22 0 8 Z"
        P(g, body, ramp, bbox=(0, -24, 98, 24))
        I(g, "M 25 -26 Q 33 0 25 26", ink, w=2.2, op=0.45, clip=body)
        I(g, " ".join(taper_d((99, b), (94, (a + b) / 2), (89, a), (83, a), 2.2, 0.5) for b, a in ((-11, -1), (0, 2), (11, 5))), ink, op=0.5, clip=body)
        P(g, ell(1.5, 0, 4.6, 8.6), "pearl", sh=False)
        I(g, ell(1.5, 0, 2.6, 6.2), ink)
        P(g, circ(17, -4, 6), "pearl", sh=False)
        I(g, circ(18, -3, 3), INKC)
        # one path: separate translucent arcs add up to bright dots where they meet
        I(g, " ".join(arc(x + k * 10, -3 + row * 7, 5.4, 270, 450) for row, (x, m) in enumerate(((35, 4), (40, 3), (45, 2))) for k in range(m)), "#FFFFFF", w=2, op=0.6)
        g.xf = None


@sym("1f390", "wind chime: a round clear-blue glass furin bell painted with a red goldfish, open at the bottom, with a gold clapper hanging in its mouth, a string below it carrying a narrow pink paper strip that swings to the left, and a red hanging loop on top")
def _(g):
    cx, cy, r, a0, ry = 64, 48, 31, 38, 6.5
    lip, rx = cy + r * math.sin(math.radians(a0)), r * math.cos(math.radians(a0))
    I(g, "M 64 16.5 V 20", "#E53650", w=3.6)
    L(g, circle_d(64, 10, 4.6), 3.6, "red", sh=False, flat=True)
    P(g, f"{arc(cx, cy, r, 180 - a0, 360 + a0)} {arc(cx, lip, rx, 0, 180, move=False, ry=ry)} Z", "glass", bbox=(cx - r, cy - r, cx + r, lip + ry), crown=0.8)
    P(g, "M 69 45 C 76 41 81 33 87 34 C 88 40 84 44 84 45 C 84 46 88 50 87 56 C 81 57 76 49 69 45 Z", "red", sh=False, flat=True)
    P(g, ell(60, 45, 16, 10.5), "red", sh=False, flat=True)
    I(g, circ(52, 43.2, 2.6), "#FFFFFF")
    HL(g, "M 39 51 C 38 40 44 30 54 26", 4, 0.85)
    mouth = ell(cx, lip, rx, ry)
    P(g, mouth, "blue", sh=False, flat=True)
    I(g, Shape().stroke(mouth, 3), "#E6FCFF", op=0.9, clip=mouth)
    I(g, f"M 64 {f(lip - 3)} L 58 92", "#6E7AA8", w=2.8)
    P(g, circ(63.3, lip + 3, 6), "gold", sh=False)
    g.xf = R(12, 58, 90)
    P(g, rr(50, 87, 16, 34, 2.5), "rose", shadow=None)
    I(g, "M 58 95 V 112", "#FFFFFF", w=3.6)
    g.xf = None


@sym("1f9e7", "red envelope: a red lucky-money envelope with a gold flap seam, a round gold coin emblem with a square centre and thin gold border lines on the flap and the front")
def _(g):
    env = rr(20, 8, 88, 112, 8)
    flap = "M 16 0 H 112 V 41 Q 64 77 16 41 Z"
    P(g, env, "red", bbox=(20, 8, 108, 120), gloss=True)
    I(g, "M 28 20 V 108 Q 28 112 32 112 H 96 Q 100 112 100 108 V 20", "#FFCF38", w=1.8, op=0.7)
    P(g, flap, "red", sh=False, gloss=True, crown=0.8, clip=env, bbox=(20, 8, 108, 59))
    # the border breaks at the lap: the flap has its own line, parallel to its edge
    I(g, "M 32 18 H 96 Q 100 18 100 22 V 37 Q 100 40.4 96.6 42.4 Q 64 60 31.4 42.4 Q 28 40.4 28 37 V 22 Q 28 18 32 18 Z", "#FFCF38", w=1.8, op=0.7)
    I(g, "M 16 41 Q 64 77 112 41", "#FFCF38", w=3, clip=env)
    P(g, circ(64, 76, 18), "gold", sh=True, bbox=(46, 58, 82, 94))
    I(g, Shape().ring(64, 76, 12, 2), "#A64E29", op=0.6)
    I(g, rr(60.6, 72.6, 6.8, 6.8, 1), "#A64E29", op=0.6)


def pleats(g, creases, color, op):
    """Mirrored creases that leave a bow's knot and thin out along the cloth; points are (distance from x=64, y). Draw before the knot."""
    d = " ".join(taper_d(*((64 + side * x, y) for x, y in pts), w, 0.5) for side in (-1, 1) for w, *pts in creases)
    I(g, d, color, op=op)


@sym("1f380", "ribbon: a pink bow with two loops and two short notched tails, pleated where the round centre knot gathers them")
def _(g):
    P(g, "M 62 66 C 40 40 6 28 8 62 C 8 92 40 96 62 70 Z", "pink", bbox=(8, 40, 62, 94), gloss=True)
    P(g, "M 66 66 C 88 40 122 28 120 62 C 120 92 88 96 66 70 Z", "pink", bbox=(66, 40, 120, 94), gloss=True)
    P(g, "M 56 72 L 38 118 L 48 110 L 56 118 L 66 78 Z", "rose", sh=True)
    P(g, "M 72 72 L 90 118 L 80 110 L 72 118 L 62 78 Z", "rose", sh=True)
    pleats(g, ((3, (9, 62), (18, 54), (30, 51), (41, 54)), (2.6, (9, 69), (17, 73), (25, 76), (33, 76)), (2.2, (5.5, 78), (8, 88), (12, 96), (16, 102))), "#9C1E63", 0.36)
    P(g, rr(52, 50, 24, 30, 10), "rose", sh=True, gloss=True)


@sym("1f381", "wrapped gift: a red gift box with a wider lid, a gold satin ribbon down the front and a big gold bow with two pleated loops on top")
def _(g):
    P(g, rr(16, 52, 96, 66, 6), "red", gloss=True, bbox=(16, 52, 112, 118))
    # under the lid, so the lid shades box and ribbon alike
    P(g, rr(56, 40, 16, 78, 0), "gold", sh=False, flat=True, shine=False)
    P(g, rr(10, 40, 108, 24, 6), "red", sh=True, gloss=True)
    P(g, rr(56, 40, 16, 24, 0), "gold", sh=False, flat=True, shine=False)
    P(g, "M 62 36 C 40 10 14 18 28 34 C 40 46 56 40 62 36 Z", "gold", sh=True, shine=False)
    P(g, "M 66 36 C 88 10 114 18 100 34 C 88 46 72 40 66 36 Z", "gold", sh=True, shine=False)
    pleats(g, ((2.4, (5, 35), (13, 28), (21, 24), (30, 24.5)), (2, (5, 37), (12, 37.5), (19, 36.5), (25, 34))), "#9A4A1C", 0.42)
    P(g, circ(64, 38, 8), "gold", sh=True, shine=False)


@sym("1f397", "reminder ribbon: a red awareness ribbon folded into a loop at the top with two tails crossing and spreading at the bottom")
def _(g):
    bb = (30, 4, 100, 118)
    # one stroke from tail to tail; the upper-left-to-right strand is repainted so it passes over at the crossing
    ribbon = "M 88 118 L 64 72 C 50 50 38 38 40 25 C 42 12 52 6 64 6 C 76 6 86 12 88 25 C 90 38 78 50 64 72 L 40 118"
    over = "M 82 45 C 77 52 70 62 64 72 L 40 118"
    L(g, ribbon, 14, "red", bbox=bb, sh=False)
    under = (taper_d((88, 118), (80, 102.67), (72, 87.33), (64, 72), 13.6, 13.6) + " " +
             taper_d((64, 72), (50, 50), (38, 38), (40, 25), 13.6, 13.6))
    soft(g, Shape().stroke("M 76 53 L 56 87", 18), "#6E0A2C", 0.45, 2.2, clip=under)
    L(g, over, 14, "red", bbox=bb, sh=False)


def ticket_d(x, y, w, h, r, notch):
    """Rounded ticket outline with a semicircular bite out of each short side."""
    cy = y + h / 2
    return (f"M {f(x + r)} {f(y)} H {f(x + w - r)} {arc(x + w - r, y + r, r, 270, 360, move=False)} V {f(cy - notch)} "
            f"{arc(x + w, cy, notch, 270, 90, move=False)} V {f(y + h - r)} {arc(x + w - r, y + h - r, r, 0, 90, move=False)} "
            f"H {f(x + r)} {arc(x + r, y + h - r, r, 90, 180, move=False)} V {f(cy + notch)} "
            f"{arc(x, cy, notch, 90, -90, move=False)} V {f(y + r)} {arc(x + r, y + r, r, 180, 270, move=False)} Z")


@sym("1f39f", "admission tickets: two overlapping tickets, an orange one tilted behind a pink one, each with side notches, a pearl star, a dashed tear line and two ruled text lines on the stub")
def _(g):
    def ticket(ramp, rot, cx, cy):
        g.xf = R(rot, cx, cy)
        P(g, ticket_d(cx - 50, cy - 26, 100, 52, 8, 8.5), ramp, bbox=(cx - 50, cy - 26, cx + 50, cy + 26), gloss=True)
        dashes = Shape()
        for k in range(4):
            dashes.fill(rr(cx + 16, cy - 21 + k * 12, 4, 6.5, 1.6))
        I(g, dashes, "#FFFFFF")
        I(g, " ".join(f"M {f(cx + 26)} {f(cy + y)} H {f(cx + 35.5)}" for y in (-7, 7)), "#FFFFFF", w=3, op=0.75)
        P(g, star_d(cx - 16, cy, 14, 0.46, 5, 2), "pearl", sh=False)
        g.xf = None
    ticket("orange", -14, 62, 46)
    ticket("pink", 10, 66, 86)


@sym("1f3ab", "ticket: a purple admission ticket with side notches, a yellow star, a dashed tear line and ruled text lines on the stub at the right")
def _(g):
    P(g, ticket_d(8, 28, 112, 72, 10, 11), "purple", bbox=(8, 28, 120, 100), gloss=True)
    dashes = Shape()
    for k in range(6):
        dashes.fill(rr(78, 32.5 + k * 11.2, 5, 7, 2))
    I(g, dashes, "#FFFFFF", op=0.95)
    P(g, star_d(44, 64, 22, 0.46, 5, 3), "yellow", sh=False, flat=True)
    for y in (50, 64, 78):
        I(g, f"M 89.5 {y} H 102.5", "#FFFFFF", w=4, op=0.85)


# ----------------------------------------------------------------- arts & crafts
@sym("1f3ad", "performing arts: a golden comedy mask with arched laughing eyes and a wide open grin, overlapping a blue tragedy mask with drooping eyes and a downturned open mouth, each with ribbon ties")
def _(g):
    def mask(cx, cy, ramp, deep, rot, happy, k):
        g.xf = mm(R(rot, cx, cy), mm(T(cx, cy), S(k, k, 0, 0)))
        side = -1 if happy else 1
        L(g, f"M {side * 30} -14 C {side * 42} -5 {side * 34} 9 {side * 41.5} 19 C {side * 49} 29 {side * 41} 32 {side * 46} 40", 6, "red" if happy else "purple", sh=False)
        d = "M -33 -33 C -20 -26 20 -26 33 -33 C 40 -8 34 28 0 45 C -34 28 -40 -8 -33 -33 Z"
        P(g, d, ramp, bbox=(-37, -34, 37, 46), gloss=True, crown=0.8, shadow="#1D2F9C")
        soft(g, Shape().stroke("M 0 -10 C 3 0 5 6 0 9", 4), deep, 0.45, 1.6, clip=d)
        for s in (-1, 1):
            brow = f"M {s * 6} -19 Q {s * 15} -27 {s * 25} -19" if happy else f"M {s * 5} -23 Q {s * 14} -21 {s * 26} -13"
            I(g, brow, deep, w=3.4, op=0.75)
            eye_d = (f"M {s * 5} -5 C {s * 8} -16 {s * 22} -16 {s * 25} -5 C {s * 20} -9.5 {s * 10} -9.5 {s * 5} -5 Z" if happy else
                     f"M {s * 5} -9 C {s * 11} -13 {s * 21} -8 {s * 25} 0 C {s * 18} 3 {s * 8} 0 {s * 5} -9 Z")
            I(g, Shape().fill(eye_d, 1.2), "#26111F")
        mouth = "M -19 10 C -10 15 10 15 19 10 C 19 26 10 34 0 34 C -10 34 -19 26 -19 10 Z" if happy else "M -16 32 C -15 19 -8 13 0 13 C 8 13 15 19 16 32 C 9 25 -9 25 -16 32 Z"
        I(g, Shape().fill(mouth, 1.5), "#26111F")
        # the lit thickness of the mask along the lower edge of the cut-out
        I(g, "M -15 24 C -11 31 -6 34 0 34 C 6 34 11 31 15 24" if happy else "M -13.5 28 C -8 23.5 8 23.5 13.5 28", "#FFFFFF", w=1.8, op=0.5)
        g.xf = None
    mask(89, 79, "blue", "#1D2F9C", 13, False, 0.94)
    mask(41, 47, "gold", "#A64E29", -11, True, 0.98)


@sym("1f5bc", "framed picture: a gold frame with mitred corners and an inner bevel around a landscape of a sky-blue sky, a yellow sun, violet hills and green grass")
def _(g):
    P(g, rr(12, 18, 104, 92, 8), "gold", bbox=(12, 18, 116, 110), gloss=True)
    inner = rr(24, 30, 80, 68, 3)
    # mitre joints: corner of the frame to corner of the picture
    I(g, "M 12 18 L 25 31 M 116 18 L 103 31 M 12 110 L 25 97 M 116 110 L 103 97", "#A64E29", w=1.3, op=0.5, clip=rr(12, 18, 104, 92, 8))
    P(g, inner, "glass", sh=False, crown=0.5)
    P(g, circ(84, 48, 8), "yellow", sh=False, clip=inner, flat=True)
    P(g, "M 24 84 L 48 56 L 66 76 L 80 62 L 104 88 V 98 H 24 Z", "purple", sh=False, clip=inner, flat=True)
    P(g, "M 24 98 V 88 C 50 80 80 92 104 86 V 98 Z", "green", sh=False, clip=inner, flat=True)
    I(g, Shape().stroke(rr(24, 30, 80, 68, 3), 2), "#A64E29", op=0.7)


@sym("1f3a8", "artist palette: a kidney-shaped wooden palette with faint grain, a thumb hole and blobs of red, yellow, blue, green and pink paint, with a brush laid across")
def _(g):
    d = "M 64 10 C 108 10 124 44 112 74 C 104 96 80 88 78 100 C 74 118 40 122 22 104 C 2 84 6 36 28 20 C 38 12 50 10 64 10 Z"
    P(g, Shape().fill(d + " " + circle_d(44, 86, 8), eo=True), "wood", bbox=(6, 10, 118, 118), gloss=True)
    # the hole runs the other way round, so the non-zero clip keeps the grain out of it
    I(g, "M 0 50 C 30 38 88 52 128 42 M 0 72 C 36 66 76 82 128 70 M 0 80 C 40 72 70 90 128 78 M 0 108 C 28 98 60 110 90 104", RAMPS["wood"]["deep"], w=1.2, op=0.24,
      clip=d + " " + arc(44, 86, 8, 270, -90) + " Z")
    for x, y, c in ((40, 34, "red"), (62, 27, "yellow"), (84, 35, "blue"), (94, 58, "green"), (30, 58, "pink")):
        P(g, ell(x, y, 10, 8), c, sh=True, flat=False)
    g.xf = R(17, 104, 80)
    bristle = "M 98.5 96 H 109.5 C 112 106 107 113 104 120 C 101 113 96 106 98.5 96 Z"
    P(g, bristle, "sand", sh=True, flat=True)
    P(g, "M 90 107 Q 104 103 118 107 V 124 H 90 Z", "blue", sh=False, flat=True, clip=bristle)
    L(g, "M 104 40 V 82", 6.4, "red", sh=True)
    P(g, rr(98.5, 81, 11, 17, 2.5), "steel", sh=True)
    I(g, "M 99.5 87 H 108.5", "#5C678F", w=1.6, op=0.6)
    g.xf = None


@sym("1faa1", "sewing needle: a thick steel needle pointing down to the left with a long open eye at the top, and one red thread running through the eye and trailing off on both sides")
def _(g):
    wire = dict(highlight="#FFFFFF", core="#B8C3E6", falloff="#7F8DB8", deep="#4A5480", bounce="#B8C8F5", metal=True)
    thread = (33, 8, 140, 122)  # both halves share one gradient, so the join inside the eye does not show
    L(g, "M 100.5 27.5 C 85 10 55 6.5 46 26 C 40 37 42 46 36 54", 6, "red", sh=False, bbox=thread)
    g.xf = R(45, 64, 64)
    body = "M 53.5 3 C 53.5 -11 74.5 -11 74.5 3 V 30 C 74.5 40 69.5 46 69 56 V 100 C 69 114 66 128 64 139 C 62 128 59 114 59 100 V 56 C 58.5 46 53.5 40 53.5 30 Z"
    eye = rr(59.6, -1, 8.8, 28, 4.4)
    P(g, Shape().fill(body + " " + eye, eo=True), wire, sh=True, bbox=(53.5, -8, 74.5, 139))
    I(g, "M 62 48 V 112", "#FFFFFF", w=2.2, op=0.75)
    g.xf = None
    L(g, "M 100.5 27.5 C 118 46.5 112 64 90 72 C 68 81 80 104 112 106", 6, "red", sh=True, bbox=thread, shadow=RAMPS["steel"]["deep"])


@sym("1f9f6", "yarn: a pink ball of wool wound in three overlapping bundles of parallel strands, with a loose strand trailing out at the lower right")
def _(g):
    ball_d = circle_d(58, 60, 50)
    L(g, "M 60 107 C 84 118 88 98 102 100 C 120 103 116 122 98 119", 5.4, "pink", sh=False, flat=True)
    P(g, ball_d, "pink", bbox=(8, 10, 108, 110), gloss=True, crown=0.7)

    # Bundles meet edge to edge and never cross; crossing seams made the ball read as a basketball.
    def strand(d, clip, w=2.6):
        I(g, d, "#A31D63", w=w, op=0.6, clip=clip)
    g.xf = R(-38, 58, 60)
    inside = circle_d(58, 60, 49.5)

    def cap(edge_y, sgn):
        # part of the ball beyond the bundle edge Q(-4,edge_y)(58,edge_y-22)(120,edge_y); clipPaths take a single child
        rim, edge = [], []
        for i in range(61):
            x = 58 - 49.5 + 99 * i / 60
            t = (x + 4) / 124
            y, r_ = edge_y - 44 * t * (1 - t), 60 + sgn * math.sqrt(max(0, 49.5 ** 2 - (x - 58) ** 2))
            if (r_ - y) * sgn > 0:
                rim.append((x, r_))
                edge.append((x, y))
        return poly_d(rim + edge[::-1])
    upper, lower = cap(47.5, -1), cap(86.5, 1)  # end at the outer side of the edge lines, so no strand doubles them
    for y in (49, 58, 67, 76, 85):
        strand(f"M -4 {y} Q 58 {y - 22} 120 {y}", inside, 3 if y in (49, 85) else 2.6)
    for x in (22, 34, 46, 58, 70, 82):
        x0, y0 = x, 54
        strand(f"M {x0} {y0} C {x0 + 4} 34 {x0 + 14} 18 {x0 + 26} 6", upper)
    for x in (30, 43, 56, 69, 82, 95):
        strand(f"M {x} 68 C {x - 2} 86 {x - 10} 100 {x - 22} 114", lower)
    g.xf = None
