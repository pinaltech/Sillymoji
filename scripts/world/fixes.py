"""Second-pass redraws of weak Objects / Travel / Activities glyphs (spec 20.4, 21.3)."""
import math
from objlib import *
from reg import sym
from animals.kit import ground, eye_s, blush

PAGE = "#A7B2DB"


# ----------------------------------------------------------------- sky
@sym("1f30a", "water wave: a big blue curling wave with flow lines up its teal face and a scalloped foam crest that thickens into fingers at the curl, with flying spray drops")
def _(g):
    body = "M 8 118 C 8 64 34 18 78 18 C 106 18 122 36 118 60 C 110 46 92 42 78 52 C 56 66 56 96 84 104 C 98 108 110 112 120 118 Z"
    P(g, body, "blue", bbox=(8, 18, 120, 118), gloss=True, crown=0.6)
    P(g, "M 8 118 C 14 82 36 50 68 42 C 54 62 52 94 82 104 C 98 108 110 112 120 118 Z", "teal", sh=False, clip=body, bbox=(8, 42, 120, 118), op=0.8)
    # water drawn up the face: rooted under the foam at the foot, thinning toward the lip
    for q in (((22, 106), (28, 80), (42, 60), (61, 49)), ((42, 106), (38, 84), (45, 65), (60, 53))):
        I(g, taper_d(*q, 3.6, 0.8), "#1B7FE0", op=0.4)
    P(g, "M 8 102 C 30 92 52 106 76 102 C 96 98 108 106 120 114 V 118 H 8 Z", "glass", sh=False, clip=body, bbox=(8, 92, 120, 118), op=0.85)
    foam = ("M 12 90 C 14 48 42 12 80 12 C 108 12 125 33 122 60 Q 121 71 110 74 Q 117 64 108 56 Q 106 68 95 68 Q 103 58 94 48 "
            "Q 89 57 79 55 Q 86 45 77 36 C 66 28 55 29 47 34 Q 46 43 37 43 Q 37 53 28 55 Q 28 67 20 69 Q 22 82 12 90 Z")
    P(g, foam, dict(highlight="#FFFFFF", core="#F2F5FF", falloff="#BFC9EF", deep="#8F9FDC", bounce="#9CA8FF"), hem="#8494D6", sh=True, bbox=(12, 12, 123, 90), shadow=RAMPS["blue"]["deep"])
    for x, y, r_ in ((100, 89, 4.6), (114, 92, 3.2)):
        P(g, drop_d(x, y, r_), "glass", sh=False)
    for x, y, r_ in ((22, 36, 4.2), (36, 18, 3.4)):
        P(g, circ(x, y, r_), "glass", sh=False)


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
            h = w / 2 * (1 - k / 16) ** 0.8 * (1 - 0.5 * max(0, 1 - k / 5) ** 2) + 0.6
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


@sym("2604", "comet: a glowing white-blue head with a soft halo, trailing one broad glassy blue tail toward the upper left, with ice sparkles")
def _(g):
    cx, cy = 86, 86
    glow(g, cx, cy, 36, "#8CE6FF", 0.45)
    tail = wrap_streak_d(cx, cy, 26.0, (9, 9), bulge=0.06)
    P(g, Shape().fill(tail).fill(wrap_streak_d(cx + 3, cy - 3, 17.5, (32, 8), bulge=-0.04)).fill(wrap_streak_d(cx - 3, cy + 3, 17.5, (8, 32), bulge=-0.04)),
      "teal", sh=False, flat=True, op=0.9, bbox=(8, 8, 113, 113))
    P(g, wrap_streak_d(cx, cy, 22.5, (20, 20), bulge=0.03), "glass", sh=False, flat=True, bbox=(20, 20, 109, 109))
    soft(g, wrap_streak_d(cx, cy, 17.0, (36, 36), bulge=0.0), "#E6FCFF", 0.9, 2.4)
    P(g, circ(cx, cy, 18.0), "glass", sh=False, bbox=(cx - 18, cy - 18, cx + 18, cy + 18), crown=0.85)
    soft(g, circ(cx - 2, cy - 2, 11), "#FFFFFF", 1.0, 3.2)
    for x, y in ((24, 68), (104, 28), (52, 102)):
        P(g, spark_d(x, y, 8, 1), "glass", sh=False, flat=True)


@sym("1fa8b", "meteor: a dark violet cratered rock embedded in a blazing fireball whose red, orange and yellow flames sweep toward the upper left, with flying embers")
def _(g):
    cx, cy = 84, 84
    glow(g, cx, cy, 36, "#FF832B", 0.34)
    flame = Shape().fill(wrap_streak_d(cx, cy, 27.0, (9, 9), bulge=0.08))
    flame.fill(wrap_streak_d(cx + 3, cy - 4, 19.5, (32, 7), bulge=-0.05)).fill(wrap_streak_d(cx - 4, cy + 3, 19.5, (7, 32), bulge=-0.05))
    P(g, flame, "flame", sh=False, flat=True, bbox=(7, 7, 112, 112))
    P(g, wrap_streak_d(cx, cy, 23.0, (20, 20), bulge=0.04), "orange", sh=False, flat=True, bbox=(20, 20, 108, 108))
    soft(g, wrap_streak_d(cx, cy, 20.0, (32, 32), bulge=0.0), "#FFE03D", 0.95, 2.2)
    P(g, circ(cx, cy, 16.5), "rock", sh=False, bbox=(cx - 17, cy - 17, cx + 17, cy + 17), crown=0.55)
    for x, y, r_ in ((79, 80, 4.4), (91, 89, 3.2), (88, 76, 2.7)):
        I(g, ell(x, y, r_, r_ * 0.82), "#3C3258", op=0.52)
    for x, y in ((18, 60), (56, 20), (106, 54)):
        P(g, circ(x, y, 3.5), "yellow", sh=False, flat=True)


# ----------------------------------------------------------------- places
@sym("1f3da", "derelict house: an old house with a sagging, holed roof, a broken chimney, one boarded window, a crooked door and a large crack down the wall")
def _(g):
    wall_ramp = dict(highlight="#F0DDBE", core="#D2B48C", falloff="#AC8768", deep="#76544A", bounce="#C98A8A")
    P(g, rr(8, 108, 112, 12, 6), "green", sh=False)
    P(g, "M 84 44 V 16 L 89 21 L 92 13 L 97 20 L 101 16 V 52 Z", "brick", sh=True)
    wall = "M 20 56 L 108 56 L 106 113 L 22 114 Z"
    P(g, wall, wall_ramp, bbox=(20, 56, 108, 114))
    for x, y in ((92, 100), (26, 101), (31, 108)):
        I(g, rr(x, y, 10, 5, 1), "#8A4A3A", op=0.75)
    I(g, "M 96 56 L 104 56 L 98.5 71 L 106 80 L 98.5 90 L 99 98 L 93.5 90 L 100 81 L 94.5 75 L 88 79 L 92 70 Z", "#5A3830")
    roof = "M 7 64 Q 5 60 9 57 L 38 22 Q 41 19 45 21 Q 62 34 82 26 Q 87 24 90 28 L 119 58 Q 123 63 118 66 Q 64 55 10 67 Z"
    P(g, roof, "brown", bbox=(6, 20, 122, 68), sh=True)
    for y in (42, 52):
        I(g, f"M 0 {y + 7.4} Q 64 {y - 3.4} 128 {y + 7.4}", "#6E3A26", w=2.4, op=0.45, clip=roof)
    hole = "M 52 34 L 62 38 L 69 33 L 73 42 L 83 43 L 77 50 L 68 48 L 60 54 L 57 46 L 47 44 L 54 40 Z"
    I(g, hole, "#3B1A2E", r=1.5)
    L(g, "M 57 52 L 66 37", 3.6, "wood", sh=False, flat=True)
    P(g, rr(29, 70, 25, 23, 2), "navy", sh=False, flat=True)
    for a, y in ((-20, 77), (16, 86)):
        P(g, Shape().fill(rr(24, y - 3.6, 35, 7.2, 1.5)).tf(R(a, 41.5, y)), "wood", sh=True)
    P(g, rr(62, 74, 25, 40, 2), "plum", sh=False, flat=True)
    P(g, Shape().fill(rr(62, 77, 21, 37, 2)).tf(R(9, 62, 114)), "brown", sh=True, bbox=(56, 74, 85, 116))
    I(g, Shape().disc(75, 98, 2.4), "#FFE082")
    for x, s in ((17, 1.0), (108, 0.85)):
        P(g, f"M {x - 10 * s} 114 Q {x - 7 * s} {106 - 4 * s} {x - 6 * s} {100} Q {x} 106 {x} 110 Q {x + 3} {102 - 4 * s} {x + 8 * s} {99} Q {x + 7 * s} 108 {x + 10 * s} 114 Z", "green", sh=False)


@sym("1f6d8", "landslide: a green hillside broken open by a brown earth scar, with a dense pile of tumbling rocks spilling to the foot in warm dust")
def _(g):
    hill = "M 6 108 V 30 Q 6 14 22 14 C 42 14 52 24 64 40 C 80 60 100 74 116 86 Q 122 92 122 102 V 106 Q 122 118 110 118 H 18 Q 6 118 6 108 Z"
    P(g, hill, "green", bbox=(6, 14, 122, 118))
    scar_edge = "M 30 14 L 42 24 L 44 34 L 58 40 L 66 54 L 82 62 L 92 76 L 110 82 L 126 100"
    scar = scar_edge + " V 120 H 40 L 46 98 L 34 88 L 40 72 L 26 60 L 34 46 L 24 34 Z"
    P(g, scar, "brown", sh=False, bbox=(24, 14, 122, 118), clip=hill)
    I(g, scar_edge + " L 122 101 L 107.6 84.4 L 89.8 78 L 80 64.2 L 63.8 56 L 56 42.2 L 41.6 36 L 39.6 25.4 L 29.4 16.9 Z", "#6E3A26", op=0.55, clip=hill)
    stone = dict(highlight="#C9B8C4", core="#9A8298", falloff="#715874", deep="#4A3452", bounce="#B0708A")

    def boulder(x, y, r_, turn):
        pts = [(x + r_ * k * math.cos(math.radians(turn + a)), y + r_ * k * math.sin(math.radians(turn + a)))
               for a, k in ((0, 1.0), (62, 0.92), (128, 1.05), (196, 0.95), (275, 1.0))]
        P(g, rpoly(pts, r_ * 0.3), stone, sh=True)

    for x, y, r_, t in ((48, 34, 6, 10), (58, 54, 9, 40), (74, 68, 11, 5), (58, 76, 8, 55), (90, 86, 13, 25), (68, 92, 12, 60),
                        (48, 98, 9, 15), (106, 105, 11, 45), (82, 108, 10, 0), (62, 111, 7.5, 30), (101, 62, 5, 20), (114, 74, 3.6, 50), (86, 46, 4, 0)):
        boulder(x, y, r_, t)
    bank = Shape().disc(20, 109, 8).disc(32, 103, 12).disc(45, 108, 10).disc(57, 112, 7).fill(rr(14, 106, 46, 13, 6.5))
    P(g, bank, dict(highlight="#FFF0D4", core="#EFCF9C", falloff="#D5A674", deep="#A9764E", bounce="#FF9E7A"), hem="#B9875A", sh=True, bbox=(12, 91, 64, 119))


# ----------------------------------------------------------------- objects
@sym("1f9ec", "DNA: a thick double helix of a blue strand and a pink strand passing alternately in front of each other with colour-coded base-pair rungs, tilted diagonally")
def _(g):
    g.xf = R(32, 64, 64)
    n = 60
    pa = [(64 + 24 * math.sin(i / n * 3 * math.pi), 10 + i / n * 108) for i in range(n + 1)]
    pb = [(64 - 24 * math.sin(i / n * 3 * math.pi), 10 + i / n * 108) for i in range(n + 1)]
    rung_ramps = ("gold", "red", "teal", "lime", "orange")
    for idx, i in enumerate((6, 10, 14, 26, 30, 34, 46, 50, 54)):
        L(g, f"M {f(pa[i][0])} {f(pa[i][1])} L {f(pb[i][0])} {f(pb[i][1])}", 5.4, rung_ramps[idx % 5], sh=False)
    box = (30, 6, 98, 122)
    L(g, catmull(pb), 13.5, "pink", sh=True, flat=False, bbox=box)
    L(g, catmull(pa), 13.5, "blue", sh=True, flat=False, bbox=box)
    # redraw the other strand over one crossing so the two take turns in front
    L(g, catmull(pb[34:47]), 13.5, "pink", sh=False, flat=False, bbox=box)
    g.xf = None

@sym("1fa8d", "net with handle: a grained wooden handle at the lower left, a silver ferrule, a pink hoop and a billowing pale blue bag of white crossing cords")
def _(g):
    # Wooden handle extending cleanly downward-left outside the hoop and bag
    L(g, "M 16 112 L 54 74", 10, "wood", sh=True)
    I(g, "M 14.4 111.4 L 54 71.8 M 17.4 113 L 57 73.4", RAMPS["wood"]["deep"], w=1, op=0.27)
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
    g.xf = None


# ----------------------------------------------------------------- clothing
@sym("1fa71", "one-piece swimsuit: a blue swimsuit in front view with two shoulder straps, a scooped neckline, a ruched waist and strongly high-cut leg openings curving up to the hips, with a white stripe down each side")
def _(g):
    d = "M 42 6 H 52 L 56 34 Q 64 44 72 34 L 76 6 H 86 L 92 42 C 94 56 90 64 96 76 C 98 90 86 104 72 114 H 56 C 42 104 30 90 32 76 C 38 64 34 56 36 42 Z"
    P(g, d, "blue", bbox=(30, 6, 98, 114), gloss=True, crown=0.7)
    I(g, "M 56 34 Q 64 44 72 34", "#E6FCFF", w=2.6, op=0.95)
    I(g, " ".join(f"M 42 {y} Q 64 {y + 7} 86 {y}" for y in (57, 63, 69)), "#2D32A6", w=1.6, op=0.4)
    I(g, "M 32 42 C 42 50 43 62 41 75 C 40 83 38 90 32 100 M 96 42 C 86 50 85 62 87 75 C 88 83 90 90 96 100", "#FFFFFF", w=2.6, op=0.9, clip=d)


@sym("1f45a", "woman's blouse: a lilac short-sleeved blouse with unified puffed sleeves, a smooth scalloped pearl collar, a pale centre placket with periwinkle buttons, a gently fitted waist and a seamed hem")
def _(g):
    # Unified blouse silhouette combining puffed short sleeves seamlessly into fitted bodice
    blouse = ("M 42 18 Q 64 26 86 18 L 100 22 C 114 24 118 40 112 52 C 108 58 100 58 96 54 "
              "C 94 76 96 96 98 114 Q 64 118 30 114 C 32 96 34 76 32 54 "
              "C 28 58 20 58 16 52 C 10 40 14 24 28 22 Z")
    # spec 12.10: at the neckline the purple ends under the collar
    P(g, blouse.replace("M 42 18 Q 64 26 86 18", "M 42 18 L 43 20 Q 64 27.8 85 20 L 86 18"), "purple", bbox=(12, 18, 116, 118), gloss=True, crown=0.7)
    # Subtle sleeve gather creases
    I(g, "M 32 54 Q 34 38 29 18 M 96 54 Q 94 38 99 18 M 26 107.5 Q 64 111.5 102 107.5", "#5C249C", w=2.0, op=0.35, clip=blouse)
    # Centre placket and pearl buttons
    P(g, rr(60, 32, 8, 84, 0), "storm", sh=False, flat=True, clip=blouse)
    for y in (46, 62, 78, 94):
        I(g, Shape().disc(64, y, 2.4), "#7F8BBE")
    # Unified single-shape scalloped Peter Pan collar (hem traces outer silhouette only)
    collar = ("M 42 18 Q 64 26 86 18 L 90 26 C 88 34 80 38 74 34 C 70 38 66 36 64 32 "
              "C 62 36 58 38 54 34 C 48 38 40 34 38 26 Z")
    P(g, collar, "pearl", hem=True, sh=True, shadow=RAMPS["purple"]["deep"], bbox=(38, 18, 90, 38))


def shoe_sole(g, d, ramp="plum"):
    P(g, d, ramp, sh=True, flat=True)


@sym("1f45e", "man's shoe: a brown leather lace-up oxford in left-facing side view with a toe cap seam, three laces, a low collar, a pale welt line and a slim dark sole that runs into a low heel")
def _(g):
    # the ball of the foot and the heel stand on one ground line (y=105), so the arch is the only gap
    upper = ("M 10 95 C 6 80 15 72 31 70 C 47 67 55 63 63 55 L 72 46 Q 77 42 82 47 Q 96 58 110 49 Q 114 52 113 60 "
             "C 115 71 115 82 113 93 C 96 93 84 95 72 97 C 54 101 28 101 10 95 Z")
    P(g, upper, "brown", bbox=(8, 43, 115, 100), sh=True, gloss=True)
    I(g, "M 82 47 Q 96 58 110 49 Q 94 50 82 47 Z", "#54222D")
    I(g, "M 35 69.5 C 30 77 30 87 32 97", "#54222D", w=2.6, clip=upper)
    I(g, "M 59 59 C 71 65 81 74 85 92", "#54222D", w=2.6, clip=upper)
    for x, y in ((61, 57), (67.5, 51), (74, 45.5)):
        I(g, f"M {x} {y} L {x + 9} {y + 9}", "#FFE3C7", w=3.4)
    sole = ("M 8.5 92.5 C 28 98.5 54 98.5 70 94.5 C 84 91.5 98 90 113.5 90 Q 116 90 115.8 92.5 L 114.8 102 Q 114.5 105 111.5 105 "
            "H 90 Q 87 105 86.5 102 L 86 99.5 C 75 99.5 66 105 50 105 H 26 C 14 105 7 100.5 6.5 94.5 Q 6.4 91.8 8.5 92.5 Z")
    P(g, sole, "plum", sh=True, flat=True)
    I(g, "M 11 95 C 29 100 54 100 70.5 96 C 84 93 98 91.8 112 91.8", "#F2BE8A", w=2, op=0.85)
    g.place = T(3, -10)

@sym("1f461", "woman's sandal: a sculpted tan wooden wedge sandal with a few grain lines in side view with a dark sole, graceful pink toe and instep straps and a buckled ankle strap anchored into the heel and instep")
def _(g):
    wedge = "M 10 86 C 18 82 40 82 60 78 C 80 74 96 66 112 58 L 114 104 Q 114 110 106 110 H 22 C 12 110 8 102 10 92 Z"
    # straps are drawn first so the wedge covers their ends
    L(g, "M 92 48 H 108", 7, "rose", sh=False)
    P(g, "M 102 44 H 112 V 72 H 102 Z", "rose", sh=False)
    P(g, "M 85 48 L 94 48 L 90 80 L 80 80 Z", "pink", sh=True, gloss=True)
    L(g, "M 20 90 C 18 56 52 52 53 88", 9, "pink", sh=True, bbox=(14, 58, 58, 92))
    L(g, "M 59 88 C 52 46 90 36 95 74", 9, "pink", sh=True, bbox=(54, 46, 100, 90))
    # spec 12.10: the wood ends 1.5px under the dark sole
    P(g, "M 10 86 C 18 82 40 82 60 78 C 80 74 96 66 112 58 L 113.89 101.5 H 10.1 C 9.34 98.76 9.3 95.5 10 92 Z", "wood", bbox=(8, 58, 114, 110), gloss=True)
    I(g, "M 4 94 C 40 92 76 88 118 76 M 4 98.5 C 44 97.5 80 95.5 118 88", RAMPS["wood"]["deep"], w=1.2, op=0.28, clip=wedge)
    I(g, "M 11 87 C 19 83 40 83 60 79 C 80 75 96 67 111 59.5", "#FFE3C7", w=3.2)
    P(g, "M 4 100 H 120 V 114 H 4 Z", "plum", sh=False, flat=True, bbox=(8, 100, 114, 110), clip=wedge)
    P(g, rr(84, 44, 30, 9, 4), "pink", sh=True, gloss=True)
    P(g, rr(94, 42, 9, 13, 2.5), "gold", sh=True)
    I(g, rr(96.5, 45, 4, 7, 1), "#A64E29", op=0.6)
    g.place = T(0, -12)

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


# ----------------------------------------------------------------- activities
@sym("1f3f8", "badminton: a red-framed racket with a clipped string grid and wrapped pearl grip, tilted beside a pearl feather shuttlecock with an orange cork head")
def _(g):
    g.xf = R(-32, 48, 66)
    L(g, "M 48 74 V 88", 6, "red", sh=False)
    grip = "M 43 84 H 53 Q 54 84 54 85 V 116 A 5 5 0 0 1 49 121 H 47 A 5 5 0 0 1 42 116 V 85 Q 42 84 43 84 Z"
    P(g, grip, "pearl", hem=True, sh=True, bbox=(42, 84, 54, 121))
    for y in (90, 99, 108):
        I(g, f"M 39 {y} L 57 {y + 7}", "#A7B2DB", w=1.8, op=0.85, clip=grip)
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


def scallops(y, n=6, h=2.8):
    # lower edge of a paper band: rounded tabs of one width hanging from the band's wave (its x is linear in t)
    def wave(x):
        t = ((x - 34) % 40) / 40
        return y + 16 * t * (1 - t)

    w = 40 / n
    xs = [34 + k * w for k in range(2 * n + 1)]
    return f"M 34 {f(wave(34))} " + " ".join(f"C {f(a)} {f(wave(a) + h * 4 / 3)} {f(b)} {f(wave(b) + h * 4 / 3)} {f(b)} {f(wave(b))}" for a, b in zip(xs, xs[1:]))


@sym("1fa85", "pinata: a left-facing donkey pinata with overlapping paper bands in pink, yellow, teal, orange and purple around its body, each with a scalloped fringe along its lower edge, plain bands on its head and legs, orange ears, a pale mouth patch, a glossy eye, a banded tail and a rope tied to a stick above")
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
    # flat ends on the tail's own edges
    I(g, poly_d([(114.6, 74.6), (123.4, 76.4), (122.6, 80), (113.8, 78)]), "#FFE03D")
    body = ell(74, 64, 36, 26)
    P(g, body, "pink", bbox=(38, 38, 110, 90), gloss=True)
    for k, c in enumerate(("yellow", "teal", "orange", "purple", "yellow")):
        y = 46 + k * 9
        # each band starts at the fringe of the one above and runs on under the next
        P(g, f"{scallops(y)} V {y + 17} H 34 Z", c, sh=False, clip=body, flat=True, bbox=(34, y, 114, y + 16))
    head = "M 34 56 C 22 36 28 16 44 14 C 58 14 62 28 56 40 C 50 50 44 56 34 56 Z"
    for x, rot in ((44, -14), (54, 12)):
        P(g, Shape().fill(ell(x, 10, 5.6, 14)).tf(R(rot, x, 18)), "orange", sh=True, gloss=True)
    P(g, head, "pink", sh=True, bbox=(24, 12, 62, 58), gloss=True)
    for k, c in enumerate(("yellow", "teal")):
        P(g, f"M 22 {23 + k * 12} Q 42 {35 + k * 12} 64 {23 + k * 12} V {29 + k * 12} Q 42 {41 + k * 12} 22 {29 + k * 12} Z", c, sh=False, clip=head, flat=True)
    P(g, ell(28, 49, 11, 9), "cream", sh=True, flat=False)
    eye_s(g, 38, 30, 3.6)
    I(g, Shape().disc(23, 47, 2), "#26111F")


@sym("1f9f5", "thread: a wooden spool with a rimmed disc at each end and a hole in the top, tightly wound with rows of red thread, and a steel needle stuck in the winding whose thread hangs off the side")
def _(g):
    winding = rr(32, 22, 64, 84, 6)
    P(g, winding, "red", bbox=(32, 22, 96, 106), gloss=True)
    I(g, " ".join(f"M 30 {y} Q 64 {y + 4.4} 98 {y}" for y in range(26, 102, 6)), "#9C1143", w=1.8, op=0.5, clip=winding)
    for y in (8, 105):
        P(g, rr(22, y, 84, 15, 6), "wood", sh=True, gloss=True)
        # the edge between the flat face of the disc and its rim
        I(g, f"M 20 {y + 7.6} Q 64 {y + 12.4} 108 {y + 7.6}", RAMPS["wood"]["deep"], w=1.4, op=0.4, clip=rr(22, y, 84, 15, 6))
    I(g, ell(64, 13, 8.5, 2.6), "#6E3A26", op=0.8)
    # one thread: out of the needle eye, across the winding, over the side and hanging free
    I(g, "M 58.6 48 C 41 40.4 33.6 72.4 49.6 88.4 C 63.6 101.4 81.6 86.4 97.6 84.4", "#7A0E2E", w=3.8, op=0.55, clip=winding)
    I(g, ell(77.4, 81.4, 4, 2), "#7A0E2E", op=0.8)
    g.xf = R(-30, 72, 72)
    P(g, f"M 69.5 36 {arc(72, 36, 2.5, 180, 360, move=False)} L 73.3 81.4 Q 72 83.4 70.7 81.4 Z", "steel", hem=True, sh=True, shadow=RAMPS["red"]["deep"])
    I(g, ell(72, 41, 1.3, 4), "#5C678F")
    g.xf = None
    I(g, "M 56.6 45.4 C 38 38 32 70 48 86 C 62 99 80 84 96 82 C 110 81 116 90 112 98 C 108 106 118 108 115 117", "#FF6B68", w=3.8)


@sym("1f391", "moon viewing: a large golden full moon with soft craters behind a pyramid of six pearl rice dumplings on a wooden stand, with tall feathery tan pampas grass plumes drooping from arching stems at the left")
def _(g):
    # Moon off-centre and golden: a cream moon centred over the dumplings read as a mushroom at 16px.
    glow(g, 76, 48, 56, "#FFE98A", 0.4)
    P(g, circ(76, 48, 42), dict(highlight="#FFFCE0", core="#FFE98A", falloff="#F9C349", deep="#D98A3A", bounce="#FFB07A"), bbox=(34, 6, 118, 90), gloss=True)
    for x, y, r_ in ((62, 28, 6), (90, 24, 5), (100, 46, 8), (104, 66, 4)):
        I(g, ell(x, y, r_, r_ * 0.9), "#D98A3A", op=0.3)
    # susuki: arching stems, each ending in long tassels that all sweep left and droop, like a horse tail
    def tassel(shape, c, w):
        pts = [bez(*c, i / 24) for i in range(25)]  # drawn 0.6 slimmer and grown back with round joins, so tips are not cut square
        left, right = [], []
        for i, (x, y) in enumerate(pts):
            (x0, y0), (x1, y1) = pts[max(0, i - 1)], pts[min(24, i + 1)]
            ln = math.hypot(x1 - x0, y1 - y0)
            h = (1.6 + (w - 1.6) * math.sin(math.pi * (i / 24) ** 0.75)) / 2 - 0.6
            left.append((x - (y1 - y0) / ln * h, y + (x1 - x0) / ln * h))
            right.append((x + (y1 - y0) / ln * h, y - (x1 - x0) / ln * h))
        shape.fill(poly_d(left + right[::-1]), 1.2)

    for stem, (tx, ty), k in ((((34, 119), (34, 80), (30.6, 46), (39.6, 27)), (42, 22), 1.0), (((24, 119), (24, 100), (19, 84), (26, 72)), (28, 68), 0.82)):
        L(g, "M {} {} C {} {} {} {} {} {}".format(*(v for pt in stem for v in pt)), 3.8, "wood", sh=False, flat=True)
        for tone, strands in ((0, (((-4, -18), (-26, -18), (-38, 2), 6.4), ((-4, -8), (-18, -6), (-26, 22), 6.4), ((-2, 0), (-8, 10), (-9, 36), 5.6))),
                              (1, (((-6, -13), (-24, -12), (-34, 13), 6), ((-3, -4), (-13, 3), (-18, 32), 6), ((2, -12), (-8, -20), (-21, -17), 5)))):
            plume = Shape()
            for c1, c2, end, w in strands:
                tassel(plume, [(tx + x * k, ty + y * k) for x, y in ((0, 1), c1, c2, end)], w)
            ramp = (dict(highlight="#E9BC6C", core="#C98F42", falloff="#A8702E", deep="#80491F", bounce="#E8955A"),
                    dict(highlight="#FFEBB8", core="#EBC478", falloff="#CF9A4C", deep="#A8702E", bounce="#FFB07A"))[tone]
            P(g, plume, ramp, bbox=(tx - 38 * k, ty - 16 * k, tx + 2, ty + 38 * k), sh=False, flat=True)
    P(g, rpoly([(52, 104), (100, 104), (105, 121), (47, 121)], 3), "wood", sh=True)
    I(g, Shape().disc(76, 113, 4), "#6E3A26", op=0.8)
    P(g, rr(38, 98, 76, 9, 3), "wood", sh=True)
    # the rice balls shade the tray in its own brown; on each other they keep the pearl one
    shade = Shape()
    for x in (54, 76, 98):
        shade.disc(x, 87, 11.6)
    soft(g, shade.tf(T(1, 1.8)), RAMPS["wood"]["deep"], 0.22, 1.6, clip=rr(38, 98, 76, 9, 3))
    for y, xs in ((87, (54, 76, 98)), (69, (65, 87)), (51, (76,))):
        for x in xs:
            P(g, circ(x, y, 11.6), "pearl", hem=True, sh=True, shadow=None if y == 87 else "auto", bbox=(x - 11.6, y - 11.6, x + 11.6, y + 11.6), gloss=True)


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
        I(g, "M 82 4 C 72 30 76 50 88 74 M 102 10 C 90 32 92 56 104 88", col, w=2.4, op=0.65, clip=panel)
        g.xf = None
    # one path, so the three seams don't add up to a dark dot where they meet
    ends = [(apply(R(rot), *c0), apply(R(rot), *top)) for rot in (0, 120, 240)]
    I(g, " ".join(f"M 64 64 Q {f(q[0])} {f(q[1])} {f(e[0])} {f(e[1])}" for q, e in ends), "#5C678F", w=2.8, op=0.85, clip=cl)


@sym("1faa2", "knot: a thick sand-coloured rope tied in a loose overhand knot whose strands pass over and under each other, with broad twist grooves and two ends bound in red whipping")
def _(g):
    k, turn = 13.6, math.radians(-32)

    def place(x, y):
        return (64 + x * math.cos(turn) - y * math.sin(turn), 66 + x * math.sin(turn) + y * math.cos(turn))

    def trefoil(t):
        return (k * (math.sin(t) + 2 * math.sin(2 * t)), k * (math.cos(t) - 2 * math.cos(2 * t)))

    # an overhand knot is a trefoil cut open at one lobe, with the two cut ends pulled apart
    cut = 1.0
    ts = [math.pi + cut + (2 * math.pi - 2 * cut) * i / 160 for i in range(161)]
    loop = [trefoil(t) for t in ts]

    def tail(t, way, end):
        p0, q = trefoil(t), trefoil(t + 0.01)
        dx, dy = (q[0] - p0[0]) / 0.01 * way, (q[1] - p0[1]) / 0.01 * way
        ln = math.hypot(dx, dy)
        c1 = (p0[0] + dx / ln * 20, p0[1] + dy / ln * 20)
        c2 = (end[0] - math.copysign(20, end[0]), end[1] + 2)
        return [bez(p0, c1, c2, end, i / 40) for i in range(1, 41)]

    first = tail(math.pi + cut, -1, (58, -20))[::-1]
    last = tail(math.pi - cut, 1, (-58, -20))
    pts = [place(*p) for p in first + loop + last]
    arc_len = [0]
    for p, q in zip(pts, pts[1:]):
        arc_len.append(arc_len[-1] + math.dist(p, q))
    hits = []
    for i in range(len(pts)):
        for j in range(i + 1, len(pts)):
            if arc_len[j] - arc_len[i] > 24 and math.dist(pts[i], pts[j]) < 2.2 and all(math.dist(pts[i], h[2]) > 12 for h in hits):
                hits.append((i, j, pts[i]))
    visits = sorted(v for h in hits for v in h[:2])
    over = visits[::2]
    W_ = 17.0

    def line(ps, dx=0, dy=0):
        return "M " + " L ".join(f"{f(x + dx)} {f(y + dy)}" for x, y in ps)

    def normal(i):
        (x0, y0), (x1, y1) = pts[max(0, i - 2)], pts[min(len(pts) - 1, i + 2)]
        ln = math.hypot(x1 - x0, y1 - y0)
        return (x1 - x0) / ln, (y1 - y0) / ln

    def rope(spans, marks, reach):
        for (a, b), dx, dy, w, c in zip(spans, (0, -0.8, -1.6), (0, -1.1, -2.3), (W_, W_ - 3.4, W_ * 0.34), ("#A8672E", "#DDA455", "#FBDC9A")):
            I(g, line(pts, dx, dy), c, w=w) if (a, b) == (0, len(pts) - 1) else I(g, outline(a, b, w, dx, dy), c)
        twist = []
        for i in marks:
            (x, y), (ux, uy) = pts[i], normal(i)
            nx, ny = -uy, ux
            h = W_ / 2 - 0.6
            twist.append(f"M {f(x - nx * h - ux * 3.6)} {f(y - ny * h - uy * 3.6)} Q {f(x + ux * 1.8)} {f(y + uy * 1.8)} {f(x + nx * h + ux * 3.6)} {f(y + ny * h + uy * 3.6)}")
        I(g, " ".join(twist), "#A8672E", w=2.4, op=0.6, clip=outline(*reach, W_ - 0.6))

    def outline(a, b, w, dx=0, dy=0):
        left, right = [], []
        for n in range(a, b + 1):
            (x, y), (ux, uy) = pts[n], normal(n)
            left.append((x + dx - uy * w / 2, y + dy + ux * w / 2))
            right.append((x + dx + uy * w / 2, y + dy - ux * w / 2))
        return poly_d(left + right[::-1])

    def span(i, reach):
        a = next(n for n, v in enumerate(arc_len) if v >= arc_len[i] - reach)
        b = next((n for n, v in enumerate(arc_len) if v >= arc_len[i] + reach), len(pts) - 1)
        return a, b

    marks = [next(n for n, v in enumerate(arc_len) if v >= 9 + 12.5 * k) for k in range(int((arc_len[-1] - 15) / 12.5) + 1)]
    # Each repaint ends its dark layer first and its light one last, so each end lands on its own colour and leaves no seam.
    # The order keeps one repaint from running into the crossing or the shadow of another.
    repaint = {i: [span(i, reach) for reach in (18, 23, 29)] for i in (over[0], over[2], over[1])}
    near = {i: [m for m in marks if m in range(*span(i, 35))] for i in repaint}
    rope([(0, len(pts) - 1)] * 3, [m for m in marks if not any(m in v for v in near.values())], (0, len(pts) - 1))
    for i, spans in repaint.items():
        under = next(h[0] + h[1] - i for h in hits if i in h[:2])
        a, b = span(i, 11)
        soft(g, Shape().stroke(line(pts[a:b + 1], 0.8, 1.2), W_ + 5), "#5A2E1E", 0.55, 1.6, clip=outline(*span(under, 26), W_ - 0.6))
        rope(spans, near[i], span(i, 41))
    for i, way in ((0, 1), (len(pts) - 1, -1)):
        n = next(n for n, v in enumerate(arc_len) if v >= abs((0 if way > 0 else arc_len[-1]) - 6))
        (x, y), (ux, uy) = pts[n], normal(n)
        h = W_ / 2 + 0.7
        at = lambda u, v: (x + ux * u - uy * v, y + uy * u + ux * v)
        P(g, rpoly([at(-3.6, -h), at(3.6, -h), at(3.6, h), at(-3.6, h)], 1.6), "red", sh=False, flat=True)
        I(g, " ".join("M {} {} L {} {}".format(*map(f, (*at(u, -h), *at(u, h)))) for u in (-1.2, 1.2)), "#9C1143", w=0.9, op=0.45, clip=rpoly([at(-3.6, -h), at(3.6, -h), at(3.6, h), at(-3.6, h)], 1.6))


def pointe_shoe(g, cx, deg, ramp):
    """Pointe slipper seen from above: rounded heel, narrow waist, flat squared toe box, ribbons from both sides."""
    g.xf = R(deg, cx, 80)
    x = lambda v: cx + v
    body = (f"M {x(0)} 40 C {x(14)} 40 {x(19)} 52 {x(18)} 64 C {x(17)} 78 {x(15)} 92 {x(13)} 112 Q {x(12)} 118 {x(7)} 118 "
            f"H {x(-7)} Q {x(-12)} 118 {x(-13)} 112 C {x(-15)} 92 {x(-17)} 78 {x(-18)} 64 C {x(-19)} 52 {x(-14)} 40 {x(0)} 40 Z")
    P(g, body, ramp, bbox=(cx - 19, 40, cx + 19, 118), sh=True, gloss=True)
    P(g, f"M {x(0)} 46 C {x(11)} 46 {x(13)} 56 {x(12)} 64 C {x(11)} 76 {x(6)} 88 {x(0)} 93 C {x(-6)} 88 {x(-11)} 76 {x(-12)} 64 C {x(-13)} 56 {x(-11)} 46 {x(0)} 46 Z",
      "cream", sh=False, flat=True)
    I(g, f"M {x(-18)} 107 Q {x(0)} 100 {x(18)} 107", "#9C1E63", w=2, op=0.5, clip=body)
    for s in (-1, 1):
        L(g, f"M {x(s * 15)} 72 C {x(s * 6)} 56 {x(-s * 12)} 46 {x(-s * 15)} 24 C {x(-s * 16)} 14 {x(-s * 8)} 10 {x(-s * 4)} 16", 5, "rose", sh=True)
    g.xf = None


@sym("1fa70", "ballet shoes: a pair of pink satin pointe slippers with squared toe boxes, lined openings and crossed satin ribbons")
def _(g):
    pointe_shoe(g, 42, 16, "pink")
    pointe_shoe(g, 86, -6, "pink")

@sym("1f460", "high-heeled shoe: a red pump in left-facing side view whose sole slopes up from a pointed toe at the left to a raised heel seat at the right, with a dipped throat, a back counter, a slim stiletto post and a thin dark sole")
def _(g):
    # stiletto first, so the heel seat covers its top
    P(g, "M 94 70 L 110 64 L 107 118 H 101 Z", "red", sh=True, bbox=(94, 64, 110, 118))
    # pump: rounded toe box at the left, low dipped throat, tall back counter at the right
    upper = ("M 8 104 C 4 88 18 80 32 79 C 44 78 52 80 58 78 C 75 73.8 89.4 63.8 99.2 51.4 L 107.2 49.9 L 108 48 C 116 54 116 62 110 68 "
             "C 84 86 50 102 16 110 C 12 111 8 109 8 104 Z")
    # spec 12.10: the red ends 1.5px under the pale lining
    P(g, upper, "red", bbox=(6, 32, 116, 111), gloss=True, crown=0.7)
    P(g, "M 58 78 C 74 72 88 62 98 50 L 108 48 C 104 58 96 64 88 68 C 76 74 66 78 58 78 Z", "rose", sh=False, flat=True)
    sole = "M 12 108 C 46 100 80 87 107 68 L 108 70 C 84 90 48 106 14 113 Z"
    P(g, sole, "plum", sh=True, flat=True)
    dark_rim(g, sole, op=0.5, k=(1.1, 1.3))
    g.place = T(3, -19)


@sym("1f94d", "lacrosse: a long wooden shaft with lengthwise grain ending in a red oval scoop head strung with a wide diamond mesh of crossing cords, and a lime rubber ball beside it, tilted diagonally")
def _(g):
    g.xf = R(-30, 64, 68)
    shaft = rr(59, 60, 10, 62, 5)
    P(g, shaft, "wood", sh=True)
    I(g, "M 61.9 60 V 124 M 65.2 60 V 124", RAMPS["wood"]["deep"], w=1, op=0.3, clip=shaft)
    # shield head: wide scoop at the top narrowing to the throat on the shaft, strung with a diamond mesh;
    # the old oval with lines through one centre read as a spoked wheel
    head = "M 64 62 C 52 56 42 42 42 24 C 42 10 52 4 64 4 C 76 4 86 10 86 24 C 86 42 76 56 64 62 Z"
    # one net: both directions in one path and one colour, so the crossings merge; coarser and diagonal where 1f3f8 is square; the start height keeps cords from grazing the rim
    I(g, " ".join(f"M {64 + k * 14 - sg * 42} -11 L {64 + k * 14 + sg * 42} 109" for sg in (-1, 1) for k in range(-6, 7)), "#92A0C4", w=2.2, clip=head)
    socket = "M 54 56 Q 59 63 58 70 V 74 Q 58 78 62 78 H 66 Q 70 78 70 74 V 70 Q 69 63 74 56 Z"
    P(g, Shape().stroke(head, 7.5).fill(socket), "red", sh=True, bbox=(38, 0, 90, 78))
    g.xf = None
    P(g, circ(90, 40, 13.5), "lime", bbox=(76.5, 26.5, 103.5, 53.5), gloss=True)


@sym("1f97b", "sari: a draped saffron-orange and magenta sari garment with a scooped blouse neckline, crisp pleated skirt with a gold hem border and a diagonal draped pallu sash with gold trim")
def _(g):
    # Trailing end of the draped pallu behind the left shoulder
    tail = "M 26 26 L 44 18 L 42 74 L 18 68 Z"
    P(g, tail, "orange", sh=True, gloss=True)
    I(g, "M 12 62 L 48 71", "#FFCF38", w=3.2, clip=tail)
    # Fitted magenta-pink choli blouse with scooped neckline (garment only, no head/figure)
    blouse = "M 36 16 H 50 Q 64 28 78 16 H 92 L 106 34 L 96 48 L 88 42 V 54 H 40 V 42 L 32 48 L 22 34 Z"
    P(g, blouse, "pink", bbox=(22, 16, 106, 54), gloss=True)
    I(g, "M 47 12 L 50 16 Q 64 28 78 16 L 81 12", "#FFCF38", w=5, clip=blouse)
    # Flowing pleated saffron-orange sari skirt
    # spec 12.10: the orange cloth ends 1.5px under the gold border
    P(g, "M 38 52 H 90 L 105.5 107 Q 64 111 22.5 107 Z", "orange", bbox=(20, 52, 108, 120), gloss=True, crown=0.6)
    folds = "M 0 52 H 128 V 105.5 Q 64 109.5 0 105.5 Z"
    for k in range(7):
        I(g, f"M {44 + k * 6.6} 50 L {30 + k * 11.4} 116", "#B82E42", w=2.0, op=0.45, clip=folds)
        I(g, f"M {46.5 + k * 6.6} 50 L {33 + k * 11.4} 116", "#FFE082", w=1.4, op=0.5, clip=folds)
    # Rich gold border along skirt hem
    P(g, "M 22.95 105.5 Q 64 109.5 105.05 105.5 L 108 116 Q 64 120 20 116 Z", "gold", sh=False, shine=False)
    # Diagonal draped pallu sash sweeping from right waist up over left shoulder
    pallu = "M 36 16 L 54 16 C 64 38 78 52 94 64 L 88 80 C 66 66 48 48 34 30 Z"
    P(g, pallu, "orange", sh=True, gloss=True, bbox=(34, 16, 94, 80))
    I(g, "M 31 20 L 37 28 C 52 46 68 62 88 76 L 96 81.6", "#FFCF38", w=3.2, op=0.95, clip=pallu)
    I(g, "M 47 11 L 51 19 C 62 39 76.5 52 93.2 65 L 98 69", "#FFCF38", w=2.2, op=0.85, clip=pallu)


@sym("1fa72", "briefs: red underwear in front view with a pearl waistband carrying a stitched stripe, curved leg openings with narrow bindings that meet a proper gusset width at the bottom, and two curved front seams from waistband to gusset")
def _(g):
    d = "M 14 30 H 114 V 50 C 106 60 94 70 86 84 C 81 94 78 104 75 110 H 53 C 50 104 47 94 42 84 C 34 70 22 60 14 50 Z"
    P(g, d, "red", bbox=(14, 30, 114, 110), gloss=True, crown=0.7)
    I(g, "M 12 46 L 14 50 C 22 60 34 70 42 84 C 47 94 50 104 53 110 L 54 114 M 116 46 L 114 50 C 106 60 94 70 86 84 C 81 94 78 104 75 110 L 74 114", "#9C1143", w=6.4, op=0.3, clip=d)
    I(g, "M 38 32 C 42 56 54 80 58.5 114 M 90 32 C 86 56 74 80 69.5 114", "#9C1143", w=1.8, op=0.4, clip=d)
    band = rr(12, 24, 104, 14, 5)
    P(g, band, "pearl", hem=True, sh=True, shadow=RAMPS["red"]["deep"])
    I(g, "M 8 31 H 120", "#A7B2DB", w=1.8, op=0.9, clip=band)


def lobes_d(discs):
    """Outline of overlapping discs as one path: hems drawn disc by disc leave a notch at every crossing."""
    arcs = []
    for i, (x, y, r) in enumerate(discs):
        cuts = []
        for j, (x1, y1, r1) in enumerate(discs):
            q = math.hypot(x1 - x, y1 - y)
            if j != i and abs(r - r1) < q < r + r1:
                base, a = math.atan2(y1 - y, x1 - x), math.acos((r * r - r1 * r1 + q * q) / (2 * q * r))
                cuts += [(base - a) % (2 * math.pi), (base + a) % (2 * math.pi)]
        cuts.sort()
        for a0, a1 in zip(cuts, cuts[1:] + [cuts[0] + 2 * math.pi]):
            mx, my = x + r * math.cos((a0 + a1) / 2), y + r * math.sin((a0 + a1) / 2)
            if all(k == i or math.hypot(mx - u, my - v) > s for k, (u, v, s) in enumerate(discs)):
                arcs.append((x, y, r, a0, a1))
    end = lambda s, k: (s[0] + s[2] * math.cos(s[k]), s[1] + s[2] * math.sin(s[k]))
    path = [max(arcs, key=lambda s: s[2] * (s[4] - s[3]))]
    while math.dist(end(path[-1], 4), end(path[0], 3)) > 0.01:
        path.append(min(arcs, key=lambda s: math.dist(end(s, 3), end(path[-1], 4))))
    return " ".join(arc(x, y, r, math.degrees(a0), math.degrees(a1), move=(k == 0)) for k, (x, y, r, a0, a1) in enumerate(path)) + " Z"


@sym("1f32c", "wind face: a round pale-blue face with a swirl of cloud-white hair swept back, knitted brows, closed eyes, a bulging cheek and puckered lips at the right that blow three long curling streams of wind")
def _(g):
    # hair: one cloud behind the head, trailing away from the blow and ending in a curl
    L(g, "M 26 88 C 14 88 8 98 13 106 C 18 112 27 107 24 100", 8, "pearl", hem="#8E9CD6", sh=False, bbox=(4, 14, 90, 114))
    P(g, lobes_d(((44, 30, 14), (29, 32, 15), (17, 45, 13), (12, 62, 11), (18, 78, 12))), "pearl", hem="#8E9CD6", sh=False, bbox=(1, 10, 90, 114))
    head_ = "M 48 20 C 66 18 78 30 81 46 C 83 54 85 57 90 60 C 95 63 95 69 90 72 C 94 76 92 82 87 83 C 84 98 70 108 52 108 C 30 108 16 90 16 66 C 16 40 28 22 48 20 Z"
    P(g, head_, "glass", bbox=(14, 14, 100, 118), gloss=False, crown=1.0)
    P(g, lobes_d(((33, 33, 13), (50, 26, 14), (67, 30, 11))), "pearl", hem="#8E9CD6", bbox=(20, 10, 82, 48), gloss=False, shadow=RAMPS["glass"]["deep"])
    soft(g, circ(68, 80, 12), "#FFFFFF", 0.4, 3, clip=head_)
    blush(g, 66, 81, 9, 7, op=0.55)
    I(g, "M 33 64 Q 40 70 47 64 M 60 61 Q 67 67 74 61", INKC, w=3.8)
    I(g, "M 31 51 L 46 54.5 M 76 48.5 L 62 53", INKC, w=3.6)
    # lips pushed forward round the opening
    P(g, Shape().fill(ell(90.5, 67.4, 5.6, 5)).fill(ell(89.5, 77, 5, 4.6)).fill(ell(87, 72, 4, 6)), "rose", bbox=(82, 62, 98, 82), gloss=False, shadow=RAMPS["glass"]["deep"])
    I(g, ell(92.6, 72.2, 3.2, 2.7), INKC)
    for d, w in (("M 101 65 C 108 60 118 50 115 38 C 112 29 101 32 104 40", 6.5), ("M 102 73 H 122", 6.5), ("M 101 81 C 110 84 120 92 117 104 C 114 113 102 110 105 102", 6.5)):
        L(g, d, w, "teal", sh=False, bbox=(96, 26, 124, 114))


@sym("1f9ff", "nazar amulet: a teardrop-shaped glass talisman with a gold loop on top and concentric rings of deep blue, white, light blue and a black pupil with a bright highlight, with a rim light")
def _(g):
    L(g, circle_d(64, 10, 6), 4.6, "gold", sh=False)
    td = "M 64 14 C 100 44 112 72 98 96 C 90 112 76 120 64 120 C 52 120 38 112 30 96 C 16 72 28 44 64 14 Z"
    P(g, td, "navy", bbox=(18, 14, 110, 120), gloss=True, crown=0.7)
    P(g, circ(64, 78, 36), "pearl", sh=False, bbox=(28, 42, 100, 114))
    P(g, circ(64, 78, 28), "glass", sh=False, bbox=(36, 50, 92, 106), crown=0.9)
    P(g, circ(64, 78, 17), "plum", sh=False, flat=True)
    I(g, Shape().disc(58, 71, 5), "#FFFFFF", op=0.9)
    I(g, Shape().disc(70, 86, 2), "#E6FCFF", op=0.8)
    HL(g, "M 36 56 C 40 44 50 32 62 24", 4, 0.6)
