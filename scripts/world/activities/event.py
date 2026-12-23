"""Activities: events & celebrations (21) and arts & crafts (7)."""
import math
from objlib import *
from reg import sym

PAGE = "#A7B2DB"


@sym("1f383", "jack-o-lantern: an orange ribbed pumpkin with a green curled stem and a deeply framed glowing carved face of triangle eyes, a nose and a jagged grin")
def _(g):
    P(g, "M 55 40 C 59 28 57 20 61 12 Q 67 5 77 10 Q 80 13 76 16 C 70 20 71 30 75 40 Z", "green", sh=True)
    P(g, Shape().fill(ell(36, 72, 28, 38)).fill(ell(92, 72, 28, 38)).fill(ell(53, 72, 32, 42)).fill(ell(75, 72, 32, 42)), "orange", bbox=(8, 30, 120, 114), gloss=True, crown=0.7)
    I(g, "M 37 38 C 20 54 20 90 37 106 M 91 38 C 108 54 108 90 91 106", "#C13B2E", w=2.6, op=0.3)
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


@sym("1f384", "Christmas tree: three stacked green tiers with a pearl garland, red, blue and gold baubles, a brown trunk and a glowing yellow star on top")
def _(g):
    P(g, rr(55, 88, 18, 31, 4), "wood", sh=True)
    for y, w, h in ((101, 100, 46), (75, 80, 42), (50, 56, 38)):
        P(g, rpoly([(64, y - h), (64 + w / 2, y), (64 - w / 2, y)], 7), "green", sh=True, gloss=True)
    I(g, "M 38 88 Q 64 74 90 88 M 45 63 Q 64 53 83 63", "#FFFFFF", w=3, op=0.85)
    for x, y, c in ((40, 95, "red"), (87, 94, "blue"), (62, 86, "yellow"), (72, 65, "red"), (52, 68, "blue"), (66, 42, "yellow")):
        P(g, circ(x, y, 4.8), c, sh=True)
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


@sym("1f386", "fireworks: two bursts of coloured rays tipped with dots, a large red-orange-yellow one and a smaller pink-and-teal one, with small sparkles")
def _(g):
    # ray angles leave a gap on the diagonal between the two bursts so no tips touch
    burst(g, 48, 49, 13, 29, 9, ("red", "orange", "yellow"), 6.6, 24, 4.7, 8.6)
    burst(g, 97, 96, 7, 14, 8, ("pink", "teal"), 5.6, 21.5, 3.7, 7.1)
    for x, y, r_ in ((104, 24, 7), (24, 105, 6)):
        P(g, spark_d(x, y, r_ * 1.4, 1), "yellow", sh=False, flat=True)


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


@sym("1f9e8", "firecracker: three red paper firecracker tubes bound together with a pearl band and gold end caps, with a twisted fuse and a bright yellow spark on top")
def _(g):
    L(g, "M 64 30 C 58 18 70 14 66 6", 3.6, "sand", sh=False, flat=True)
    glow(g, 66, 8, 16, "#FFB326", 0.55)
    P(g, spark_d(66, 8, 8, 1), "yellow", sh=False, flat=True)
    for x in (34, 64, 94):
        P(g, rr(x - 14, 30, 28, 86, 6), "red", sh=True, gloss=True)
        P(g, rr(x - 14, 30, 28, 8, 4), "gold", sh=False, flat=True)
        P(g, rr(x - 14, 108, 28, 8, 4), "gold", sh=False, flat=True)
    P(g, rr(18, 62, 92, 14, 4), "pearl", hem=True, sh=True)
    I(g, "M 26 69 H 102", PAGE, w=2, op=0.0)


@sym("2728", "sparkles: three glowing yellow four-pointed sparkle stars, one large and two small, with soft halos")
def _(g):
    for x, y, r_ in ((54, 70, 42), (100, 28, 20), (96, 108, 15)):
        glow(g, x, y, r_ * 1.5, "#FFE03D", 0.3)
        P(g, spark_d(x, y, r_, r_ * 0.1), "yellow", bbox=(x - r_, y - r_, x + r_, y + r_), crown=0.8)


@sym("1f388", "balloon: a red balloon with a small knot and a wavy pearl string")
def _(g):
    L(g, "M 64 106 C 50 112 78 116 62 126", 2.6, "steel", sh=False, flat=True)
    P(g, rpoly([(64, 96), (54, 111), (74, 111)], 3), "red", sh=True, flat=True)
    P(g, "M 64 102 C 20 90 14 4 64 4 C 114 4 108 90 64 102 Z", "red", bbox=(18, 4, 110, 102), gloss=True, crown=0.7)


@sym("1f389", "party popper: a yellow-and-orange striped cone at the lower left firing a burst of coloured confetti pieces and curly streamers toward the upper right")
def _(g):
    cone = "M 10 120 L 34 46 L 82 94 Z"
    P(g, rpoly([(10, 120), (34, 46), (82, 94)], 5), "yellow", bbox=(10, 46, 82, 120), gloss=True)
    I(g, "M 20 92 L 50 68 M 14 110 L 66 76", "#FF832B", w=4, op=0.8, clip=cone)
    P(g, Shape().fill(ell(58, 70, 8, 32)).tf(R(-45, 58, 70)), "orange", sh=False)
    for d, c in (("M 66 54 C 80 36 70 24 84 14", "pink"), ("M 80 66 C 100 56 100 42 116 40", "teal"), ("M 56 40 C 52 24 66 20 62 6", "purple")):
        L(g, d, 4.4, c, sh=False, flat=True)
    for x, y, c, rot in ((92, 28, "red", 30), (104, 54, "blue", 60), (74, 22, "green", 10), (112, 76, "yellow", 80), (88, 50, "orange", 0)):
        P(g, Shape().fill(rr(x - 5, y - 2.5, 10, 5, 1.5)).tf(R(rot, x, y)), c, sh=False, flat=True)
    for x, y, c in ((78, 38, "pink"), (100, 18, "teal"), (116, 62, "red")):
        P(g, circ(x, y, 3.6), c, sh=False, flat=True)


@sym("1f38a", "confetti ball: a golden ball with purple bands split into two separate half-shells hanging open from a gold ring, with a blue banner dropping between them and colourful confetti falling out")
def _(g):
    # The shells stay apart and the banner is the only long shape: joined shells over a row of streamers read as a jellyfish.
    I(g, "M 64 13 L 51 24 M 64 13 L 77 24 M 64 13 V 34", "#E09A2B", w=2.8)
    L(g, circle_d(64, 10, 4.6), 3.4, "gold", sh=False)
    for s in (-1, 1):
        cx = 64 + s * 26
        g.xf = R(s * 57, cx, 48)
        dome = f"M {cx - 30} 48 {arc(cx, 48, 30, 180, 360, move=False)} Z"
        P(g, dome, "gold", sh=True, gloss=False, bbox=(cx - 30, 18, cx + 30, 50))
        P(g, rr(cx - 32, 30, 64, 9, 0), "purple", sh=False, flat=True, clip=dome)
        P(g, ell(cx, 48, 30, 9.5), "orange", sh=False)
        P(g, ell(cx, 48, 24.5, 6.4), "rose", sh=False)  # lit shell lining, not dark lenses (two dark ovals read as sunglasses)
        g.xf = None
    for d, c in (("M 40 64 C 27 76 50 84 37 99", "teal"), ("M 89 62 C 101 72 78 80 92 92", "pink")):
        L(g, d, 4.8, c, sh=False, flat=True)
    banner = "M 58 32 H 70 Q 72 32 72 34 V 96 L 64 89 L 56 96 V 34 Q 56 32 58 32 Z"
    P(g, banner, "blue", sh=True, bbox=(56, 32, 72, 96))
    P(g, rr(53, 30, 22, 6.5, 3), "gold", sh=True)
    I(g, Shape().disc(64, 47, 3.2).disc(64, 60, 3.2).disc(64, 73, 3.2), "#FFE03D")
    for x, y, c, rot in ((20, 90, "red", 50), (108, 85, "yellow", -60), (50, 88, "yellow", 70), (54, 108, "purple", 20), (79, 103, "green", -35),
                         (28, 113, "orange", -25), (104, 106, "red", 15)):
        P(g, Shape().fill(rr(x - 6, y - 3.2, 12, 6.4, 1.8)).tf(R(rot, x, y)), c, sh=False, flat=True)
    for x, y, c in ((68, 116, "pink"), (15, 106, "green"), (90, 115, "teal"), (79, 86, "orange"), (42, 104, "red")):
        P(g, circ(x, y, 3.9), c, sh=False, flat=True)


@sym("1f38b", "tanabata tree: an arching green bamboo branch with pointed leaves and four hanging coloured paper strips on strings, in orange, pink, yellow and blue")
def _(g):
    p = ((14, 120), (18, 70), (50, 28), (114, 22))
    leaf = "M 0 0 C 8 -9 22 -8 32 0 C 22 6 8 6 0 0 Z"

    def leaves(specs):
        for t, a, s, c in specs:
            g.xf = mm(T(*bez(*p, t)), mm(R(a, 0, 0), S(s)))
            P(g, leaf, c, sh=True, flat=True, bbox=(0, -9, 32, 6))
            g.xf = None
    leaves(((0.5, 78, 0.8, "green"), (0.79, 70, 0.7, "green")))
    L(g, f"M {p[0][0]} {p[0][1]} C {p[1][0]} {p[1][1]} {p[2][0]} {p[2][1]} {p[3][0]} {p[3][1]}", 5.6, "leaf", sh=True)
    leaves(((0.22, -118, 0.85, "green"), (0.4, -152, 0.95, "lime"), (0.42, -88, 1.0, "green"), (0.62, -128, 1.0, "lime"),
            (0.66, -62, 0.95, "green"), (0.86, -112, 0.8, "green"), (0.88, -42, 0.8, "lime"), (0.99, 28, 0.7, "green")))
    for t, dy, c in ((0.36, 13, "orange"), (0.56, 14, "pink"), (0.725, 15, "yellow"), (0.88, 13, "blue")):
        x, y = bez(*p, t)
        I(g, f"M {f(x)} {f(y)} V {f(y + dy + 3)}", "#92A0C4", w=2)
        P(g, rr(x - 7, y + dy, 14, 36, 2.5), c, sh=True, flat=True)
        I(g, f"M {f(x)} {f(y + dy + 8)} V {f(y + dy + 28)}", "#FFFFFF", w=2, op=0.7)


@sym("1f38d", "pine decoration: three bamboo stalks of different heights with slanted cut tops, wrapped in a sand straw mat with a red cord, with fans of green pine needles and plum blossoms in front")
def _(g):
    for x, yl, yr in ((28, 54, 34), (76, 64, 44), (52, 32, 10)):
        w = 24
        P(g, poly_d([(x, yl), (x + w, yr), (x + w, 110), (x, 110)]), "green", sh=True, bbox=(x, yr, x + w, 110), gloss=False)
        for y in range(yl + 16, 100, 22):
            I(g, f"M {x + 1.5} {y} Q {x + w / 2} {y + 4} {x + w - 1.5} {y}", "#0D696B", w=2.4, op=0.6)
            I(g, f"M {x + 2.5} {y + 3} Q {x + w / 2} {y + 7} {x + w - 2.5} {y + 3}", "#C8FFB0", w=1.6, op=0.6)
        a, h = math.degrees(math.atan2(yr - yl, w)), math.hypot(w, yr - yl) / 2
        g.xf = R(a, x + w / 2, (yl + yr) / 2)
        P(g, ell(x + w / 2, (yl + yr) / 2, h - 0.4, 6), "lime", sh=False, flat=True)
        P(g, ell(x + w / 2, (yl + yr) / 2, h - 4, 3.4), "cream", sh=False, flat=True)
        g.xf = None
    P(g, rr(26, 92, 76, 28, 6), "sand", sh=True, bbox=(26, 92, 102, 120))
    for x in range(34, 98, 8):
        I(g, f"M {x} 95 V 117", "#A8702E", w=1.6, op=0.35)
    P(g, rr(24, 107, 80, 6, 3), "red", sh=True, flat=True)
    for cx, cy, a0, a1 in ((36, 96, 175, 285), (92, 96, 255, 365), (64, 98, 205, 335)):
        for k in range(9):
            x, y = arc_pt(cx, cy, 25 - abs(k - 4) * 1.2, a0 + (a1 - a0) * k / 8)
            L(g, f"M {cx} {cy} L {f(x)} {f(y)}", 3.4, "leaf" if k % 2 else "green", sh=False, flat=True)
    for cx, cy in ((36, 94), (64, 96), (92, 94)):
        P(g, Shape().disc(cx, cy, 3).disc(*arc_pt(cx, cy, 4.4, -90), 3.7).disc(*arc_pt(cx, cy, 4.4, -18), 3.7).disc(*arc_pt(cx, cy, 4.4, 54), 3.7)
          .disc(*arc_pt(cx, cy, 4.4, 126), 3.7).disc(*arc_pt(cx, cy, 4.4, 198), 3.7), "rose", sh=True)
        I(g, Shape().disc(cx, cy, 2.2), "#FFCF38")


def doll(g, cx, robe, hair, fan=False):
    d = (f"M {cx - 11} 52 C {cx - 21} 56 {cx - 25} 84 {cx - 28} 111 Q {cx - 28} 115 {cx - 24} 115 H {cx + 24} Q {cx + 28} 115 {cx + 28} 111 "
         f"C {cx + 25} 84 {cx + 21} 56 {cx + 11} 52 Z")
    P(g, d, robe, sh=True, bbox=(cx - 28, 52, cx + 28, 115), gloss=True)
    P(g, poly_d([(cx - 13, 50), (cx, 80), (cx + 13, 50)]), "pearl", sh=False, hem=True, clip=d)
    P(g, f"M {cx - 30} 87 Q {cx} 93 {cx + 30} 87 V 95 Q {cx} 101 {cx - 30} 95 Z", "gold", sh=False, flat=True, clip=d)
    P(g, circ(cx, 41, 18), "pearl", hem=True, sh=True, bbox=(cx - 18, 23, cx + 18, 59))
    P(g, f"M {cx - 19} 45 C {cx - 23} 13 {cx + 23} 13 {cx + 19} 45 C {cx + 17} 30 {cx + 8} 28 {cx} 28 C {cx - 8} 28 {cx - 17} 30 {cx - 19} 45 Z", hair, sh=False, flat=True)
    I(g, Shape().disc(cx - 6.4, 42, 2.2) + Shape().disc(cx + 6.4, 42, 2.2), INKC)
    I(g, Shape().disc(cx, 50, 2), "#E53650")
    if fan:
        P(g, f"M {cx} 90 L {cx - 17} 75 Q {cx} 62 {cx + 17} 75 Z", "red", sh=True, flat=True)
        I(g, f"M {cx - 14} 76 Q {cx} 66 {cx + 14} 76", "#FFCF38", w=2.6)


@sym("1f38e", "Japanese dolls: an emperor doll in a purple robe with a dark hat and an empress doll in a pink-red robe with a fan, standing side by side on a red platform")
def _(g):
    P(g, rr(6, 110, 116, 11, 4), "red", sh=True)
    P(g, rr(27, 14, 18, 18, 4), "plum", sh=False)
    doll(g, 36, "purple", "plum")
    doll(g, 92, "rose", "plum", fan=True)
    P(g, rpoly([(80, 25), (78, 13), (87, 18), (92, 9), (97, 18), (106, 13), (104, 25)], 1.5), "gold", sh=True, flat=True)


@sym("1f38f", "carp streamers: a wooden pole with a gold finial, crisp tether cords and two fluttering koi flags, a red carp and a blue carp with eyes, scales and fin tails")
def _(g):
    L(g, "M 12 120 L 12 10", 5, "wood", sh=True)
    P(g, circ(12, 12, 6), "gold", sh=False)
    for y, ramp, x1, n in ((26, "red", 112, 4), (70, "blue", 100, 3)):
        I(g, f"M 12 {y + 7} L 20 {y + 1} M 12 {y + 7} L 20 {y + 13}", "#6E7AA8", w=2.2)
        P(g, circ(12, y + 7, 3.2), "gold", sh=False)
        body = f"M 18 {y} C 50 {y - 18} 80 {y - 16} {x1 - 16} {y + 2} L {x1 - 2} {y - 9} Q {x1 + 1} {y - 10} {x1} {y - 6} Q {x1 - 5} {y + 8} {x1} {y + 22} Q {x1 + 1} {y + 26} {x1 - 2} {y + 25} L {x1 - 16} {y + 14} C 80 {y + 32} 50 {y + 30} 18 {y + 14} Z"
        P(g, body, ramp, bbox=(18, y - 18, x1, y + 32), gloss=True)
        P(g, circ(34, y + 2, 6), "pearl", sh=False)
        I(g, Shape().disc(35, y + 3, 3), INKC)
        for row, (x, m) in enumerate(((52, n), (57, n - 1), (62, n - 2))):
            for k in range(m):
                I(g, Shape().stroke(arc(x + k * 10, y + 4 + row * 7, 5.4, 270, 450), 2), "#FFFFFF", op=0.6)


@sym("1f390", "wind chime: a round glass furin bell painted with a red goldfish and blue waves, its open lip showing the clapper, with a long pink paper strip on a string below and a red hanging loop on top")
def _(g):
    L(g, circle_d(64, 11, 4.8), 3.6, "red", sh=False, flat=True)
    bell = "M 29 62 C 27 34 42 20 64 20 C 86 20 101 34 99 62 C 86 68 42 68 29 62 Z"
    I(g, "M 64 16 V 24", "#E53650", w=3.6)
    I(g, "M 64 62 V 82", "#6E7AA8", w=3.2)
    P(g, ell(64, 62, 35, 7), "blue", sh=False, flat=True)
    I(g, ell(64, 62.5, 29, 4.4), "#1D3FA8")
    I(g, "M 64 62 V 74", "#C5CCE6", w=3.2)
    P(g, circ(64, 73, 6.5), "gold", sh=True)
    P(g, bell, "glass", bbox=(28, 20, 100, 66), gloss=True, crown=0.8)
    I(g, "M 24 55 Q 34 47 44 55 Q 54 63 64 55 Q 74 47 84 55 Q 94 63 104 55", "#FFFFFF", w=4.2, clip=bell)
    I(g, "M 24 63 Q 34 55 44 63 Q 54 71 64 63 Q 74 55 84 63 Q 94 71 104 63", "#2B78F0", w=4.2, clip=bell)
    P(g, poly_d([(68, 40), (82, 31), (79, 40), (82, 49)]), "red", sh=False, flat=True)
    P(g, ell(60, 40, 13, 8.5), "red", sh=False, flat=True)
    I(g, circ(53.5, 38, 2), "#FFFFFF")
    I(g, "M 64 79 V 84", "#6E7AA8", w=3.2)
    P(g, rr(54, 80, 20, 42, 3), "rose", sh=True)
    I(g, "M 64 89 V 96 M 64 103 V 113", "#FFFFFF", w=4.4)
    HL(g, "M 37 45 C 38 35 45 28 55 26", 4, 0.85)


@sym("1f9e7", "red envelope: a red lucky-money envelope with a gold flap seam, a round gold emblem and thin gold border lines")
def _(g):
    P(g, rr(20, 8, 88, 112, 8), "red", bbox=(20, 8, 108, 120), gloss=True)
    P(g, "M 20 16 Q 20 8 28 8 H 100 Q 108 8 108 16 V 44 Q 64 74 20 44 Z", "red", sh=False, gloss=True, crown=0.8)
    I(g, "M 22 44 Q 64 74 106 44", "#FFCF38", w=3)
    P(g, circ(64, 76, 18), "gold", sh=True, bbox=(46, 58, 82, 94))
    I(g, Shape().ring(64, 76, 12, 2.4), "#A64E29", op=0.7)
    I(g, Shape().stroke(rr(28, 18, 72, 94, 4), 1.8), "#FFCF38", op=0.7)


@sym("1f380", "ribbon: a pink bow with two loops, a round centre knot and two short tails with notched ends")
def _(g):
    P(g, "M 62 66 C 40 40 6 28 8 62 C 8 92 40 96 62 70 Z", "pink", bbox=(8, 40, 62, 94), gloss=True)
    P(g, "M 66 66 C 88 40 122 28 120 62 C 120 92 88 96 66 70 Z", "pink", bbox=(66, 40, 120, 94), gloss=True)
    P(g, "M 56 72 L 38 118 L 48 110 L 56 118 L 66 78 Z", "rose", sh=True)
    P(g, "M 72 72 L 90 118 L 80 110 L 72 118 L 62 78 Z", "rose", sh=True)
    P(g, rr(52, 50, 24, 30, 10), "rose", sh=True, gloss=True)
    I(g, "M 22 62 Q 38 56 54 66 M 106 62 Q 90 56 74 66", "#9C1E63", w=2, op=0.4)


@sym("1f381", "wrapped gift: a red gift box with a darker lid, a gold ribbon crossing both ways and a big gold bow with two loops on top")
def _(g):
    P(g, rr(16, 52, 96, 66, 6), "red", gloss=True, bbox=(16, 52, 112, 118))
    P(g, rr(10, 40, 108, 24, 6), "red", sh=True, gloss=True)
    P(g, rr(56, 40, 16, 78, 0), "gold", sh=False, flat=True)
    P(g, rr(56, 40, 16, 24, 0), "gold", sh=False, flat=True)
    P(g, "M 62 36 C 40 10 14 18 28 34 C 40 46 56 40 62 36 Z", "gold", sh=True, gloss=True)
    P(g, "M 66 36 C 88 10 114 18 100 34 C 88 46 72 40 66 36 Z", "gold", sh=True, gloss=True)
    P(g, circ(64, 38, 8), "gold", sh=True)


@sym("1f397", "reminder ribbon: a red awareness ribbon folded into a loop at the top with two tails crossing and spreading at the bottom")
def _(g):
    bb = (30, 4, 100, 118)
    # one stroke from tail to tail; the upper-left-to-right strand is repainted so it passes over at the crossing
    ribbon = "M 88 118 L 64 72 C 50 50 38 38 40 25 C 42 12 52 6 64 6 C 76 6 86 12 88 25 C 90 38 78 50 64 72 L 40 118"
    over = "M 82 45 C 77 52 70 62 64 72 L 50 99"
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


@sym("1f39f", "admission tickets: two overlapping tickets, an orange one tilted behind a pink one, each with a dashed tear line, a pearl star and side notches")
def _(g):
    def ticket(ramp, rot, cx, cy):
        g.xf = R(rot, cx, cy)
        P(g, ticket_d(cx - 50, cy - 26, 100, 52, 8, 8.5), ramp, bbox=(cx - 50, cy - 26, cx + 50, cy + 26), gloss=True)
        dashes = Shape()
        for k in range(4):
            dashes.fill(rr(cx + 16, cy - 21 + k * 12, 4, 6.5, 1.6))
        I(g, dashes, "#FFFFFF")
        P(g, star_d(cx - 16, cy, 14, 0.46, 5, 2), "pearl", sh=False)
        g.xf = None
    ticket("orange", -14, 62, 46)
    ticket("pink", 10, 66, 86)


@sym("1f3ab", "ticket: a purple admission ticket with a dashed perforation line, a pearl star on the left stub and ruled text lines on the right")
def _(g):
    P(g, ticket_d(8, 28, 112, 72, 10, 11), "purple", bbox=(8, 28, 120, 100), gloss=True)
    dashes = Shape()
    for k in range(6):
        dashes.fill(rr(78, 32.5 + k * 11.2, 5, 7, 2))
    I(g, dashes, "#FFFFFF", op=0.95)
    P(g, star_d(44, 64, 22, 0.46, 5, 3), "yellow", sh=False, flat=True)
    for y in (50, 64, 78):
        I(g, f"M 91 {y} H 105", "#FFFFFF", w=4, op=0.85)


# ----------------------------------------------------------------- arts & crafts
@sym("1f3ad", "performing arts: a golden comedy mask with arched laughing eyes and a wide open grin, overlapping a blue tragedy mask with drooping eyes and a downturned open mouth, each with ribbon ties")
def _(g):
    def mask(cx, cy, ramp, deep, rot, happy, k):
        g.xf = mm(R(rot, cx, cy), mm(T(cx, cy), S(k, k, 0, 0)))
        side = -1 if happy else 1
        L(g, f"M {side * 30} -14 C {side * 42} -6 {side * 34} 10 {side * 44} 20 C {side * 48} 26 {side * 42} 34 {side * 46} 40", 6, "red" if happy else "purple", sh=False)
        d = "M -33 -33 C -20 -26 20 -26 33 -33 C 40 -8 34 28 0 45 C -34 28 -40 -8 -33 -33 Z"
        P(g, d, ramp, bbox=(-37, -34, 37, 46), gloss=True, crown=0.8)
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


@sym("1f5bc", "framed picture: a gold frame with an inner bevel around a landscape of a sky-blue sky, a yellow sun, violet hills and green grass")
def _(g):
    P(g, rr(12, 18, 104, 92, 8), "gold", bbox=(12, 18, 116, 110), gloss=True)
    inner = rr(24, 30, 80, 68, 3)
    P(g, inner, "glass", sh=False, crown=0.5)
    P(g, circ(84, 48, 8), "yellow", sh=False, clip=inner, flat=True)
    P(g, "M 24 84 L 48 56 L 66 76 L 80 62 L 104 88 V 98 H 24 Z", "purple", sh=False, clip=inner, flat=True)
    P(g, "M 24 98 V 88 C 50 80 80 92 104 86 V 98 Z", "green", sh=False, clip=inner, flat=True)
    I(g, Shape().stroke(rr(24, 30, 80, 68, 3), 2), "#A64E29", op=0.7)


@sym("1f3a8", "artist palette: a wooden kidney-shaped palette with a thumb hole and blobs of red, yellow, blue, green and pink paint, with a brush laid across")
def _(g):
    d = "M 64 10 C 108 10 124 44 112 74 C 104 96 80 88 78 100 C 74 118 40 122 22 104 C 2 84 6 36 28 20 C 38 12 50 10 64 10 Z"
    P(g, Shape().fill(d + " " + circle_d(44, 86, 8), eo=True), "wood", bbox=(6, 10, 118, 118), gloss=True)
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


@sym("1faa1", "sewing needle: a thick steel needle pointing down to the left with a long open eye near the top, threaded with a single loop of red thread, tilted diagonally")
def _(g):
    wire = dict(highlight="#FFFFFF", core="#B8C3E6", falloff="#7F8DB8", deep="#4A5480", bounce="#B8C8F5", metal=True)
    L(g, "M 100.5 27.5 C 88 8 56 8 46 26 C 40 37 42 46 36 54", 6, "red", sh=False, flat=True)
    g.xf = R(45, 64, 64)
    body = "M 53.5 3 C 53.5 -11 74.5 -11 74.5 3 V 30 C 74.5 40 69.5 46 69 56 V 100 C 69 114 66 128 64 139 C 62 128 59 114 59 100 V 56 C 58.5 46 53.5 40 53.5 30 Z"
    eye = rr(59.6, -1, 8.8, 28, 4.4)
    P(g, Shape().fill(body + " " + eye, eo=True), wire, sh=True, bbox=(53.5, -8, 74.5, 139))
    I(g, "M 62 48 V 112", "#FFFFFF", w=2.2, op=0.75)
    g.xf = None
    L(g, "M 100.5 27.5 C 122 46 110 64 90 72 C 68 81 80 104 112 106", 6, "red", sh=True)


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
    upper, lower = cap(49, -1), cap(85, 1)
    for y in (49, 58, 67, 76, 85):
        strand(f"M -4 {y} Q 58 {y - 22} 120 {y}", inside, 3 if y in (49, 85) else 2.6)
    for x in (22, 34, 46, 58, 70, 82):
        x0, y0 = x, 54
        strand(f"M {x0} {y0} C {x0 + 4} 34 {x0 + 14} 18 {x0 + 26} 6", upper)
    for x in (30, 43, 56, 69, 82, 95):
        strand(f"M {x} 68 C {x - 2} 86 {x - 10} 100 {x - 22} 114", lower)
    g.xf = None
