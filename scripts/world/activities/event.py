"""Activities: events & celebrations (21) and arts & crafts (7)."""
import math
from objlib import *
from reg import sym

PAGE = "#A7B2DB"


@sym("1f383", "jack-o-lantern: a glossy orange ribbed pumpkin with a green curled stem and a deeply framed glowing carved face of triangle eyes, a nose and a jagged grin")
def _(g):
    P(g, "M 58 26 C 56 12 68 8 74 12 L 70 28 Z", "green", sh=True)
    P(g, Shape().fill(ell(36, 72, 28, 38)).fill(ell(92, 72, 28, 38)).fill(ell(53, 72, 32, 42)).fill(ell(75, 72, 32, 42)), "orange", bbox=(8, 30, 120, 114), gloss=True, crown=0.7)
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
    P(g, rr(56, 96, 16, 20, 3), "wood", sh=True)
    for y, w in ((86, 90), (60, 70), (36, 50)):
        P(g, rpoly([(64, y - 36), (64 + w / 2, y), (64 - w / 2, y)], 6), "green", sh=True, gloss=True)
    I(g, "M 40 74 Q 64 62 88 74 M 46 50 Q 64 42 82 50", "#FFFFFF", w=3, op=0.85)
    for x, y, c in ((44, 82, "#FF4545"), (84, 80, "#2EA6FF"), (60, 70, "#FFCF38"), (70, 52, "#FF4545"), (54, 46, "#2EA6FF"), (64, 100, "#FFCF38")):
        I(g, Shape().disc(x, y, 4.4), c)
    glow(g, 64, 14, 18, "#FFE03D", 0.5)
    P(g, star_d(64, 14, 12, 0.5, 5, 2), "yellow", sh=False, flat=True)


def burst(g, cx, cy, r0, r1, n, colors, w=4.4, rot=0):
    for i in range(n):
        a = math.radians(rot + i * 360 / n)
        c = colors[i % len(colors)]
        x0, y0 = cx + r0 * math.cos(a), cy + r0 * math.sin(a)
        x1, y1 = cx + r1 * math.cos(a), cy + r1 * math.sin(a)
        L(g, f"M {f(x0)} {f(y0)} L {f(x1)} {f(y1)}", w, c, sh=False, flat=True)
        P(g, circ(cx + (r1 + 6) * math.cos(a), cy + (r1 + 6) * math.sin(a), 3.2), c, sh=False, flat=True)


@sym("1f386", "fireworks: two bursts of coloured rays tipped with dots, a large red-orange-yellow one and a smaller pink-and-teal one, with small sparkles")
def _(g):
    burst(g, 48, 52, 12, 30, 14, ("red", "orange", "yellow"), 4.4)
    burst(g, 98, 88, 7, 16, 10, ("pink", "teal"), 3.6, 10)
    for x, y, r_ in ((100, 24, 7), (22, 106, 6)):
        P(g, spark_d(x, y, r_ * 1.4, 1), "yellow", sh=False, flat=True)


@sym("1f387", "sparkler: a steel wire stick held at the lower left with a shower of bright yellow, orange and white sparks bursting from its tip at the upper right")
def _(g):
    L(g, "M 20 112 L 76 56", 5, "steel", sh=True)
    glow(g, 80, 48, 32, "#FFE03D", 0.5)
    burst(g, 82, 46, 6, 28, 12, ("yellow", "orange", "pearl"), 3.4)
    for x, y in ((40, 24), (108, 90)):
        P(g, spark_d(x, y, 9, 1), "yellow", sh=False, flat=True)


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


@sym("1f388", "balloon: a glossy red balloon with a bright highlight, a small knot and a wavy pearl string")
def _(g):
    L(g, "M 64 100 C 50 108 78 114 62 124", 2.6, "steel", sh=False, flat=True)
    P(g, "M 64 100 L 56 110 H 72 Z", "red", sh=True, flat=True)
    P(g, "M 64 100 C 20 90 14 4 64 4 C 114 4 108 90 64 100 Z", "red", bbox=(18, 4, 110, 102), gloss=True, crown=0.7)
    HL(g, "M 38 36 C 38 24 46 16 56 14", 5, 0.8)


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


@sym("1f38a", "confetti ball: a golden-orange and purple celebration sphere split open into two hinged half-shells bursting with colourful confetti and curling ribbons")
def _(g):
    # Top hanging string
    L(g, "M 64 9 V 18", 3.2, "gold", sh=False)
    # Two distinct hinged hemisphere half-shells cracked open from the top hinge (64, 18)
    # Left shell: dome arcs upper-left, open circular rim faces down-right
    g.xf = R(-32, 42, 42)
    # Outer left dome (upper half-circle of r=26 centered at (44, 48))
    dome_l = f"M 18 48 {arc(44, 48, 26, 180, 360, move=False)} Z"
    P(g, dome_l, "gold", sh=True, gloss=True, bbox=(16, 20, 72, 56))
    P(g, rr(16, 36, 56, 8, 3), "purple", sh=False, flat=True, clip=dome_l)
    # Recessed open mouth ellipse along the split face
    P(g, ell(44, 48, 26, 8.5), "orange", sh=False)
    P(g, ell(44, 48, 21, 6.0), "rose", sh=False)  # lit shell lining, not dark lenses (two dark ovals read as sunglasses)
    g.xf = None

    # Right shell: dome arcs upper-right, open circular rim faces down-left
    g.xf = R(32, 86, 42)
    dome_r = f"M 58 48 {arc(84, 48, 26, 180, 360, move=False)} Z"
    P(g, dome_r, "gold", sh=True, gloss=True, bbox=(56, 20, 112, 56))
    P(g, rr(56, 36, 56, 8, 3), "purple", sh=False, flat=True, clip=dome_r)
    P(g, ell(84, 48, 26, 8.5), "orange", sh=False)
    P(g, ell(84, 48, 21, 6.0), "rose", sh=False)
    g.xf = None

    # Gold hinge bead connecting the two cracked shells at the top
    P(g, circ(64, 18, 5.2), "gold", sh=True)
    # Curling ribbons bursting out from between the two split shells
    for d, c in (
        ("M 56 54 C 42 74 58 88 42 110", "pink"),
        ("M 64 52 C 74 76 58 94 68 116", "teal"),
        ("M 72 54 C 88 74 72 90 90 110", "purple"),
        ("M 46 62 C 28 74 32 94 18 102", "orange"),
        ("M 82 62 C 100 74 96 94 110 102", "blue"),
    ):
        L(g, d, 4.2, c, sh=False, flat=True)
    # Bursting colourful confetti rectangles & dots
    for x, y, c, rot in (
        (48, 70, "yellow", 25), (80, 70, "red", -30), (64, 74, "green", 15),
        (32, 86, "blue", 55), (96, 86, "yellow", -50), (54, 96, "red", 40),
        (76, 98, "pink", -20), (30, 112, "green", 15), (96, 112, "orange", -35),
        (64, 102, "yellow", 65),
    ):
        P(g, Shape().fill(rr(x - 5, y - 2.6, 10, 5.2, 1.5)).tf(R(rot, x, y)), c, sh=False, flat=True)
    for x, y, c in ((50, 82, "teal"), (78, 82, "yellow"), (40, 100, "pink"), (88, 100, "blue"), (64, 60, "red")):
        P(g, circ(x, y, 3.4), c, sh=False, flat=True)


@sym("1f38b", "tanabata tree: a green bamboo branch with leaves and four hanging coloured paper strips with strings, in pink, yellow, blue and orange")
def _(g):
    L(g, "M 14 112 L 100 14", 6, "green", sh=True)
    for x, y, a in ((30, 92, -40), (52, 66, -30), (74, 40, -20), (94, 20, 10)):
        for s in (-1, 1):
            P(g, Shape().fill(ell(x + s * 16, y - 4, 20, 5)).tf(R(a + s * 24, x, y)), "green", sh=False, flat=True)
    for x, y, c in ((40, 82, "pink"), (62, 56, "yellow"), (82, 34, "blue"), (24, 100, "orange")):
        I(g, f"M {x} {y} V {y + 8}", "#E6EAF8", w=1.6)
        P(g, rr(x - 6, y + 8, 12, 30, 2), c, sh=True, flat=True)
        I(g, f"M {x - 2} {y + 14} V {y + 32}", "#FFFFFF", w=1.6, op=0.7)


@sym("1f38d", "pine decoration: three bamboo stalks cut at slanted tops tied with a red-and-sand straw band, standing before dark green pine boughs with a small plum sprig")
def _(g):
    for dx, top in ((-22, 22), (22, 34), (0, 4)):
        P(g, poly_d([(64 + dx - 13, 118), (64 + dx - 13, top + 10), (64 + dx + 13, top - 4), (64 + dx + 13, 118)]), "green", sh=True, gloss=True, bbox=(64 + dx - 13, top - 4, 64 + dx + 13, 118))
        P(g, ell(64 + dx, top + 3, 13, 5), "lime", sh=False, flat=True)
    for dx in (-22, 0, 22):
        I(g, f"M {64 + dx - 13} 70 H {64 + dx + 13} M {64 + dx - 13} 96 H {64 + dx + 13}", "#0D696B", w=2.4, op=0.7)
    for sgn in (-1, 1):
        for k in range(4):
            P(g, Shape().fill(ell(64 + sgn * (36 + k * 6), 100 - k * 14, 22, 4.6)).tf(R(sgn * (-30 - k * 10), 64 + sgn * 30, 108)), "green", sh=False, flat=True)
    P(g, rr(30, 100, 68, 14, 5), "sand", sh=True)
    P(g, rr(30, 104, 68, 4, 2), "red", sh=False, flat=True)
    for x in (44, 64, 84):
        P(g, circ(x, 76, 5), "rose", sh=False, flat=True)


def doll(g, cx, robe, hair, fan=False):
    P(g, "M %d 62 C %d 62 %d 118 %d 118 H %d C %d 118 %d 62 %d 62 Z".replace("%d", "{}").format(cx - 12, cx - 12, cx - 28, cx - 28, cx + 28, cx + 28, cx + 12, cx + 12), robe, sh=True, bbox=(cx - 28, 62, cx + 28, 118), gloss=True)
    P(g, poly_d([(cx - 10, 62), (cx, 84), (cx + 10, 62)]), "pearl", sh=False, hem=True)
    P(g, rr(cx - 28, 92, 56, 7, 2), "gold", sh=False, flat=True)
    P(g, circ(cx, 42, 17), "pearl", hem=True, sh=True, bbox=(cx - 17, 25, cx + 17, 59))
    P(g, "M %d 40 C %d 14 %d 14 %d 40 C %d 28 %d 28 %d 40 Z".replace("%d", "{}").format(cx - 19, cx - 19, cx + 19, cx + 19, cx + 12, cx - 12, cx - 19), hair, sh=False, flat=True)
    I(g, Shape().disc(cx - 6, 45, 1.8) + Shape().disc(cx + 6, 45, 1.8), INKC)
    I(g, Shape().disc(cx, 52, 1.6), "#E53650")
    if fan:
        P(g, Shape().fill(rpoly([(cx, 90), (cx - 15, 74), (cx + 15, 74)], 3)), "red", sh=True, flat=True)
        I(g, f"M {cx - 11} 76 Q {cx} 71 {cx + 11} 76", "#FFCF38", w=2.2)


@sym("1f38e", "Japanese dolls: an emperor doll in a purple robe with a dark hat and an empress doll in a pink-red robe with a fan, standing side by side on a red platform")
def _(g):
    P(g, rr(8, 112, 112, 8, 4), "red", sh=True)
    doll(g, 36, "purple", "plum")
    doll(g, 92, "rose", "plum", fan=True)
    P(g, rr(26, 18, 20, 12, 3), "plum", sh=False, flat=True)
    P(g, rr(80, 20, 24, 6, 3), "gold", sh=False, flat=True)


@sym("1f38f", "carp streamers: a wooden pole with a gold finial, crisp tether cords and two fluttering koi flags, a red carp and a blue carp with eyes, scales and fin tails")
def _(g):
    L(g, "M 12 120 L 12 10", 5, "wood", sh=True)
    P(g, circ(12, 12, 6), "gold", sh=False)
    for y, ramp, x1 in ((26, "red", 112), (70, "blue", 100)):
        I(g, f"M 12 {y + 7} L 20 {y + 1} M 12 {y + 7} L 20 {y + 13}", "#6E7AA8", w=2.2)
        P(g, circ(12, y + 7, 3.2), "gold", sh=False)
        body = f"M 18 {y} C 50 {y - 18} 80 {y - 16} {x1 - 16} {y + 2} L {x1} {y - 10} L {x1} {y + 26} L {x1 - 16} {y + 14} C 80 {y + 32} 50 {y + 30} 18 {y + 14} Z"
        P(g, body, ramp, bbox=(18, y - 18, x1, y + 32), gloss=True)
        P(g, circ(34, y + 2, 6), "pearl", sh=False)
        I(g, Shape().disc(35, y + 3, 3), INKC)
        for k in range(5):
            I(g, Shape().stroke(arc(52 + k * 10, y + 8, 7, 200, 340), 1.8), "#FFFFFF", op=0.6, clip=body)


@sym("1f390", "wind chime: a glass dome bell with a clapper and a long pearl paper strip, hanging from a red cord with a small ring on top")
def _(g):
    L(g, circle_d(64, 12, 5), 3.4, "red", sh=False, flat=True)
    I(g, "M 64 18 V 47", "#E53650", w=2.4)   # cord runs into the dome top (apex y~44): no floating bell
    P(g, "M 22 74 C 22 34 106 34 106 74 Z", "glass", bbox=(22, 36, 106, 74), gloss=True, crown=0.8)
    P(g, rr(18, 72, 92, 7, 3.5), "glass", sh=True)
    I(g, "M 64 76 V 90", "#92A0C4", w=2)
    P(g, circ(64, 92, 5), "red", sh=True, flat=True)
    P(g, rr(52, 96, 24, 26, 3), "pearl", hem=True, sh=True)
    I(g, "M 58 104 H 70 M 58 112 H 70", "#E53650", w=2)
    HL(g, "M 34 62 C 36 50 44 44 54 42", 4, 0.8)


@sym("1f9e7", "red envelope: a glossy red lucky-money envelope with a gold flap seam, a round gold emblem and thin gold border lines")
def _(g):
    P(g, rr(20, 8, 88, 112, 8), "red", bbox=(20, 8, 108, 120), gloss=True)
    P(g, "M 20 16 Q 20 8 28 8 H 100 Q 108 8 108 16 V 44 Q 64 74 20 44 Z", "red", sh=False, gloss=True, crown=0.8)
    I(g, "M 22 44 Q 64 74 106 44", "#FFCF38", w=3)
    P(g, circ(64, 76, 18), "gold", sh=True, bbox=(46, 58, 82, 94))
    I(g, Shape().ring(64, 76, 12, 2.4), "#A64E29", op=0.7)
    I(g, Shape().stroke(rr(28, 18, 72, 94, 4), 1.8), "#FFCF38", op=0.7)


@sym("1f380", "ribbon: a glossy pink bow with two loops, a round centre knot and two short tails with notched ends")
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
    L(g, "M 64 70 C 30 40 40 6 64 6 C 88 6 98 40 64 70 L 40 118", 14, "red", bbox=(30, 4, 100, 118), sh=True)
    L(g, "M 64 70 L 88 118", 14, "red", sh=True)
    HL(g, "M 52 22 C 44 34 48 48 58 58", 4, 0.6)


@sym("1f39f", "admission tickets: two overlapping tickets, an orange one tilted behind a pink one, each with a dashed tear line, a pearl star and side notches")
def _(g):
    def ticket(ramp, rot, cx, cy):
        g.xf = R(rot, cx, cy)
        P(g, rr(cx - 50, cy - 26, 100, 52, 8), ramp, bbox=(cx - 50, cy - 26, cx + 50, cy + 26), gloss=True)
        I(g, f"M {cx + 18} {cy - 22} V {cy + 22}", "#FFFFFF", w=2, op=0.8)
        P(g, star_d(cx - 16, cy, 14, 0.46, 5, 2), "pearl", sh=False)
        g.xf = None
    ticket("orange", -14, 62, 46)
    ticket("pink", 10, 66, 86)


@sym("1f3ab", "ticket: a purple admission ticket with a dashed perforation line, a pearl star on the left stub and ruled text lines on the right")
def _(g):
    P(g, rr(10, 28, 108, 72, 10), "purple", bbox=(10, 28, 118, 100), gloss=True)
    I(g, "M 82 32 V 96", "#FFFFFF", w=2.4, op=0.85)
    I(g, "M 82 36 V 92", "#401C8C", w=2.4, op=0.0)
    P(g, star_d(44, 64, 22, 0.46, 5, 3), "yellow", sh=False, flat=True)
    for y in (50, 64, 78):
        I(g, f"M 90 {y} H 108", "#FFFFFF", w=3, op=0.8)


# ----------------------------------------------------------------- arts & crafts
@sym("1f3ad", "performing arts: a smiling yellow comedy mask behind a frowning blue tragedy mask, each with dark eye cut-outs and ribbon ties")
def _(g):
    def mask(cx, cy, ramp, happy, rot):
        g.xf = R(rot, cx, cy)
        P(g, f"M {cx - 30} {cy - 30} C {cx - 14} {cy - 36} {cx + 14} {cy - 36} {cx + 30} {cy - 30} C {cx + 34} {cy + 10} {cx + 22} {cy + 40} {cx} {cy + 46} C {cx - 22} {cy + 40} {cx - 34} {cy + 10} {cx - 30} {cy - 30} Z", ramp, sh=True, gloss=True, bbox=(cx - 34, cy - 36, cx + 34, cy + 46))
        for s in (-1, 1):
            I(g, Shape().fill(ell(cx + s * 12, cy - 8, 7, 4.5)).tf(R(s * (-14 if happy else 14), cx + s * 12, cy - 8)), "#26111F")
        I(g, arc(cx, cy + (16 if happy else 30), 16, 20, 160) if happy else arc(cx, cy + 34, 14, 200, 340), "#26111F", w=3.6)
        g.xf = None
    mask(80, 48, "yellow", True, 14)
    mask(46, 72, "blue", False, -12)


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
    for x, y, c in ((40, 34, "red"), (62, 28, "yellow"), (84, 36, "blue"), (98, 56, "green"), (30, 58, "pink")):
        P(g, ell(x, y, 10, 8), c, sh=True, flat=False)
    g.xf = R(-30, 64, 64)
    L(g, "M 82 104 L 116 70", 5.5, "red", sh=True)
    P(g, "M 77 103 L 83 109 L 78 114 L 72 108 Z", "steel", hem=True, sh=False)
    bristle = "M 72 108 L 78 114 C 75 119 69 121 63 121 C 64 115 67 110 72 108 Z"
    P(g, bristle, "cream", hem=True, sh=True)
    P(g, "M 67 113 L 72 118 C 69 120 66 121 63 121 C 63.5 117 65 115 67 113 Z", "blue", sh=False, flat=True)
    g.xf = None


@sym("1faa1", "sewing needle: a long steel needle pointing down to the left with a flat eye near the top threaded with a looping red thread, tilted diagonally")
def _(g):
    # Back end of red thread looping into the transformed needle eye at (89.7, 33.4)
    L(g, "M 89.7 33.4 C 76 24 68 30 62 40", 3.4, "red", sh=False, flat=True)
    g.xf = R(40, 64, 64)
    L(g, "M 64 16 V 116", 5.2, "steel", hem=True, sh=True)
    P(g, ell(64, 24, 6.2, 13), "steel", hem=True, sh=False)
    P(g, ell(64, 24, 2.6, 7.5), "plum", sh=False, flat=True)
    g.xf = None
    # Front red thread passing directly through the eye at (89.7, 33.4) and looping down-right
    L(g, "M 89.7 33.4 C 116 20 120 56 88 60 C 62 64 68 92 98 104", 3.4, "red", sh=False, flat=True)


@sym("1f9f6", "yarn: a pink ball of wool wound with crossing curved strands of two shades, with a loose strand trailing out at the lower right")
def _(g):
    L(g, "M 94 92 C 120 92 120 112 100 116 C 90 118 80 112 80 108", 5, "pink", sh=False, flat=True)
    P(g, circ(60, 62, 48), "pink", bbox=(12, 14, 108, 110), gloss=True, crown=0.7)
    for d in ("M 22 50 C 50 70 80 70 100 48", "M 18 70 C 48 92 84 90 104 66", "M 30 30 C 56 50 72 82 66 108", "M 54 16 C 76 40 90 66 80 100", "M 20 84 C 40 96 70 104 92 92"):
        I(g, d, "#9C1E63", w=3, op=0.5, clip=circle_d(60, 62, 47))
        I(g, d, "#FFD4E6", w=1.2, op=0.6, clip=circle_d(60, 62, 47))


