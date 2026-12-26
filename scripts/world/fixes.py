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
    # spec 12.10: the wall ends just under the top of the pale water at its foot
    wall = "M 8.55 104.5 C 12.52 56.55 37.72 18 78 18 C 106 18 122 36 118 60 C 110 46 92 42 78 52 C 56.52 65.67 56.01 94.6 82.07 103.4 Z"
    P(g, wall, "blue", bbox=(8, 18, 120, 118), gloss=True, crown=0.6)
    P(g, "M 8 118 C 14 82 36 50 68 42 C 54 62 52 94 82 104 C 98 108 110 112 120 118 Z", "teal", sh=False, clip=wall, bbox=(8, 42, 120, 118), op=0.8)
    # water drawn up the face: rooted under the foam at the foot, thinning toward the lip
    for q in (((22, 106), (28, 80), (42, 60), (61, 49)), ((42, 106), (38, 84), (45, 65), (60, 53))):
        I(g, taper_d(*q, 3.6, 0.8), "#1B7FE0", op=0.4)
    P(g, "M 8 102 C 30 92 52 106 76 102 C 96 98 108 106 120 114 V 118 H 8 Z", {k: mix(c, RAMPS["teal"][k], 0.15) for k, c in RAMPS["glass"].items()}, sh=False, clip=body, bbox=(8, 92, 120, 118))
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
@sym("1f9ec", "DNA: a double helix of a blue strand and a pink strand passing alternately in front of each other, with two gold and teal rungs in each turn, tilted diagonally")
def _(g):
    g.xf = R(32, 64, 64)
    n = 60
    pa = [(64 + 25 * math.sin(i / n * 3 * math.pi), 9 + i / n * 110) for i in range(n + 1)]
    pb = [(128 - x, y) for x, y in pa]
    for idx, i in enumerate((7, 13, 27, 33, 47, 53)):
        L(g, f"M {f(pa[i][0])} {f(pa[i][1])} L {f(pb[i][0])} {f(pb[i][1])}", 6, "teal" if idx % 2 else "gold", sh=False, shine=False)
    box = (30, 6, 98, 122)
    L(g, catmull(pb), 9.5, "pink", sh=True, flat=False, bbox=box)
    L(g, catmull(pa), 9.5, "blue", sh=True, flat=False, bbox=box)
    # redraw the other strand over one crossing so the two take turns in front
    L(g, catmull(pb[34:47]), 9.5, "pink", sh=False, flat=False, bbox=box)
    g.xf = None

@sym("1fa8d", "net with handle: a grained wooden handle at the lower left, a steel ferrule, a pink hoop and a deep blue-corded net hanging from the whole hoop, its far side showing through the opening")
def _(g):
    g.place = mm(T(-4.2, -3.5), S(0.93, 0.93, 64, 64))
    L(g, "M 14 114 L 52 76", 10, "wood", sh=True)
    I(g, "M 12.4 113.4 L 52 73.8 M 15.4 115 L 55 75.4", RAMPS["wood"]["deep"], w=1, op=0.27)
    g.xf = R(45, 52, 76)
    P(g, rr(45, 68, 14, 14, 3), "steel", sh=True)
    g.xf = R(-40, 76, 44)
    cx, cy, rx, ry, cord = 76, 46, 34, 17, "#6E93E0"
    bag = f"M {cx - rx} {cy} C {cx - rx + 2} {cy + 34} {cx - 20} {cy + 62} {cx + 4} {cy + 62} C {cx + 26} {cy + 62} {cx + rx - 2} {cy + 34} {cx + rx} {cy} Z"
    mouth = ell(cx, cy, rx, ry)
    P(g, bag, "glass", sh=False, op=0.45, bbox=(42, 46, 110, 110))
    I(g, mouth, "#4B7FD8", op=0.28)
    far = [f"M {cx + k} {cy - ry - 2} Q {f(cx + k * 0.85)} {cy} {f(cx + k * 0.8)} {cy + ry}" for k in (-20, -7, 7, 20)]
    far += [f"M {cx - rx} {cy + y} Q {cx} {cy + y - 10} {cx + rx} {cy + y}" for y in (0, 11)]
    I(g, " ".join(far), cord, w=1.8, op=0.6, clip=mouth)
    near = [f"M {cx + k} {f(cy + ry * math.sqrt(1 - (k / rx) ** 2) + 1)} C {f(cx + k * 1.05)} {cy + 34} {f(cx + k * 0.75 + 2)} {cy + 50} {f(cx + k * 0.42 + 3)} {cy + 66}" for k in (-24, -9, 8, 23)]
    near += [f"M {cx - w - 9} {cy + y - 13} Q {cx} {cy + y + 11} {cx + w + 9} {cy + y - 13}" for y, w in ((26, 33), (39, 30), (52, 22))]
    I(g, " ".join(near), cord, w=2.6, clip=bag)
    L(g, mouth, 8, "rose", sh=True, bbox=(cx - rx - 4, cy - ry - 4, cx + rx + 4, cy + ry + 4))
    g.xf = None


# ----------------------------------------------------------------- clothing
@sym("1fa71", "one-piece swimsuit: a blue swimsuit in front view with two shoulder straps, a scooped neckline, a ruched waist and strongly high-cut leg openings curving up to the hips, with a white stripe down each side")
def _(g):
    d = "M 42 6 H 52 L 56 34 Q 64 44 72 34 L 76 6 H 86 L 92 42 C 94 56 90 64 96 76 C 98 90 86 104 72 114 H 56 C 42 104 30 90 32 76 C 38 64 34 56 36 42 Z"
    P(g, d, "blue", bbox=(30, 6, 98, 114), gloss=True, crown=0.7)
    I(g, "M 56 34 Q 64 44 72 34", "#E6FCFF", w=2.6, op=0.95)
    I(g, " ".join(f"M 42 {y} Q 64 {y + 7} 86 {y}" for y in (57, 63, 69)), "#2D32A6", w=1.6, op=0.4)
    I(g, "M 32 42 C 42 50 43 62 41 75 C 40 83 38 90 32 100 M 96 42 C 86 50 85 62 87 75 C 88 83 90 90 96 100", "#FFFFFF", w=2.6, op=0.9, clip=d)


@sym("1f45a", "a lilac short-sleeved blouse with unified puffed sleeves, a smooth scalloped pearl collar, a pale centre placket with periwinkle buttons, a gently fitted waist and a seamed hem")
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


@sym("1f45e", "a brown leather lace-up oxford in left-facing side view with a toe cap seam, three laces, a low collar, a pale welt line and a slim dark sole that runs into a low heel")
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

@sym("1f461", "a wooden block-heeled sandal in left-facing side view with one broad pink toe band, a pink heel counter carrying an ankle strap with a gold buckle, and a thin dark sole")
def _(g):
    g.place = T(0, 4)
    strap, tilt = ell(96, 31, 20, 8.5), R(-10, 96, 31)
    P(g, "M 104.5 39 C 110 37 118 34 118 40 L 118 62 L 94 68 C 101 57 105 48 104.5 39 Z", "pink", sh=True)
    ring = Shape().stroke(strap, 7).tf(tilt)
    P(g, ring, "pink", sh=True, bbox=(72, 19, 120, 43))
    # the far half shows its inside
    a, b = apply(tilt, 60, 31), apply(tilt, 132, 31)
    I(g, ring, RAMPS["wine_d"]["core"], clip=poly_d([(a[0], a[1]), (b[0], b[1]), (b[0], 4), (a[0], 4)]))
    P(g, "M 22 92 C 22 74 32 64 44 59 C 50 57 54 59 56 63 L 66 92 Z", "pink", sh=True)
    P(g, "M 22 92 C 22 76 30 66 41 60.4 C 34 70 32 80 33 92 Z", "wine_d", sh=False, flat=True)
    P(g, "M 88 70 L 118 57 L 115 99 Q 115 101 113 101 H 97 Q 95 101 94.8 99 Z", "wood", sh=True)
    bed = "M 8 92 Q 8 87.5 13 87.5 H 46 C 64 87.5 72 74 88 64.5 C 98 59 108 56.5 115 55.5 Q 119 55 119 59 L 118.6 65 C 108 66 98 70 91 75 C 78 85 68 101 47 101 H 15 Q 8 101 8 94 Z"
    P(g, bed, "wood", sh=True)
    P(g, Shape().stroke("M 4 100 H 47 C 66 100 76 84 90 74 C 98 68.4 108 65 122 63.6", 6.4), "plum", sh=False, flat=True, clip=bed)
    P(g, rr(86, 32.5, 11, 13, 2.5), "gold", sh=True)
    I(g, rr(89.4, 36, 4.2, 6, 1), "#A64E29", op=0.6)

@sym("1f97f", "flat shoe: a low red ballet flat in left-facing side view with a rounded heel, one long shallow opening showing a pink lining, a pink bow at its front edge and a slim dark sole")
def _(g):
    g.place = T(0, -3.5)
    P(g, "M 30 69 C 62 63 86 55 104 45 L 116 53 L 100 81 L 50 83 Z", "wine_d", sh=False, flat=True)
    P(g, "M 30 72 C 60 67.4 84 59 102.5 48.5 L 108 53 L 95 73 L 60 81 Z", "rose", sh=False, flat=True)
    P(g, "M 8 85 C 7 75 20 69 34 67 C 48 83 80 81 95 61 C 100 53 105 44 111 44 C 118 46 121 63 119 81 L 116 89 H 14 Q 7 89 8 85 Z", "red", sh=True, bbox=(8, 44, 120, 89), gloss=True, crown=0.7)
    P(g, "M 7.6 85 C 40 88 84 87 119.6 83 L 119 87 Q 118.4 91 114 91 H 14 Q 7 91 7.6 85 Z", "plum", sh=True, flat=True)
    for s in (-1, 1):
        P(g, rpoly([(35, 67), (35 + s * 13, 58), (35 + s * 13, 76)], 3), "pink", sh=True)
    P(g, circ(35, 67, 4.6), "pink", sh=True)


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


@sym("1fa85", "a left-facing donkey pinata with overlapping paper bands in pink, yellow, teal, orange and purple around its body, each with a scalloped fringe along its lower edge, plain bands on its head and legs, orange ears, a pale mouth patch, a glossy eye, a banded tail and a rope with a loop rising from the middle of its back")
def _(g):
    L(g, circle_d(75, 6, 5), 3.4, "sand", sh=False, flat=True)
    L(g, "M 75 13 V 44", 3.6, "sand", sh=False, flat=True)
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


def susuki(g, foot, base, tip, bend, w):
    """Pampas stalk: a thin stem from foot to base, then a brush of slim overlapping strands along a bent axis to tip."""
    (x0, y0), (x1, y1) = base, tip
    mx, my = (x0 + x1) / 2 + bend[0], (y0 + y1) / 2 + bend[1]
    at = lambda t: ((1 - t) ** 2 * x0 + 2 * t * (1 - t) * mx + t * t * x1, (1 - t) ** 2 * y0 + 2 * t * (1 - t) * my + t * t * y1)

    def strand(shape, a, b):
        cx, cy = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
        nx, ny = (a[1] - b[1]) / math.dist(a, b) * w * .36, (b[0] - a[0]) / math.dist(a, b) * w * .36
        shape.fill(f"M {f(a[0])} {f(a[1])} Q {f(cx + nx)} {f(cy + ny)} {f(b[0])} {f(b[1])} Q {f(cx - nx)} {f(cy - ny)} {f(a[0])} {f(a[1])} Z", 0.8)
    shaded, lit_ = Shape(), Shape()
    ln = math.dist(base, tip)
    for i in range(9):
        t = i / 10
        (x, y), (u, v) = at(t), at(t + .05)
        q, side = ln * (.34 - .08 * t), math.radians(24 * (1 - .45 * t))
        a = math.atan2(v - y, u - x)
        for s, shape in ((1, shaded), (-1, lit_)):
            strand(shape, (x, y), (x + q * math.cos(a + s * side), y + q * math.sin(a + s * side)))
    strand(lit_, at(.72), tip)
    I(g, f"M {foot[0]} {foot[1]} Q {f(foot[0] * .4 + x0 * .6)} {f((foot[1] + y0) / 2)} {x0} {y0}", "#8C8A3E", w=2.8)
    I(g, shaded, "#C99555")
    I(g, lit_, "#EBCB94")


@sym("1f391", "a large golden full moon with soft craters behind a pyramid of six pearl rice dumplings on a wooden stand, with three stalks of pampas grass with soft tan plumes and one green blade at the left, the tallest leaning across the moon")
def _(g):
    # Moon off-centre and golden: a cream moon centred over the dumplings read as a mushroom at 16px.
    glow(g, 76, 49, 54, "#FFE98A", 0.4)
    P(g, circ(76, 49, 41), dict(highlight="#FFFCE0", core="#FFE98A", falloff="#F9C349", deep="#D98A3A", bounce="#FFB07A"), bbox=(35, 8, 117, 90))
    for x, y, r_ in ((88, 21, 5), (105, 43, 6)):
        I(g, ell(x, y, r_, r_ * 0.9), "#D98A3A", op=0.26)
    P(g, "M 22.6 117 Q 21.6 86 14 68 C 25 82 29.6 100 26.4 117 Q 24.6 121 22.6 117 Z", "sage", sh=False, flat=True)
    susuki(g, (30, 119), (43, 62), (70, 14), (-4, -6), 12)
    susuki(g, (27, 119), (28, 59), (31, 11), (0, 0), 12)
    susuki(g, (23, 119), (18, 79), (11, 41), (2, 0), 10)
    P(g, rpoly([(56.2, 104), (103.8, 104), (107.7, 120), (52.3, 120)], 3), "wood")
    I(g, Shape().disc(80, 112.5, 3.8), "#6E3A26", op=0.8)
    tray = rr(44, 98, 72, 9, 3)
    P(g, tray, "wood")
    # the rice balls shade the tray in its own brown; on each other they keep the pearl one
    shade = Shape()
    for x in (57.4, 80, 102.6):
        shade.disc(x, 88, 11)
    soft(g, shade.tf(T(1, 1.8)), RAMPS["wood"]["deep"], 0.22, 1.6, clip=tray)
    for y, xs in ((88, (57.4, 80, 102.6)), (69, (68.7, 91.3)), (50, (80,))):
        for x in xs:
            P(g, circ(x, y, 11), "pearl", hem="#8E9BD0", shadow=None if y == 88 else PAPER_SHADE, bbox=(x - 11, y - 11, x + 11, y + 11))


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
    """Pointe slipper seen from above: rounded heel, narrow waist, flat squared toe box."""
    g.xf = mm(T(0, 1), R(deg, cx, 40))
    x = lambda v: cx + v
    body = (f"M {x(0)} 42 C {x(13)} 42 {x(18)} 54 {x(17)} 66 C {x(16)} 80 {x(14)} 92 {x(12.5)} 112 Q {x(12)} 118 {x(7)} 118 "
            f"H {x(-7)} Q {x(-12)} 118 {x(-12.5)} 112 C {x(-14)} 92 {x(-16)} 80 {x(-17)} 66 C {x(-18)} 54 {x(-13)} 42 {x(0)} 42 Z")
    P(g, body, ramp, bbox=(cx - 19, 40, cx + 19, 118), sh=True, gloss=True)
    P(g, f"M {x(0)} 48 C {x(10)} 48 {x(12)} 58 {x(11)} 66 C {x(10)} 78 {x(5.5)} 88 {x(0)} 93 C {x(-5.5)} 88 {x(-10)} 78 {x(-11)} 66 C {x(-12)} 58 {x(-10)} 48 {x(0)} 48 Z",
      "cream", sh=False, flat=True)
    I(g, f"M {x(-18)} 106 Q {x(0)} 100 {x(18)} 106", "#9C1E63", w=2, op=0.5, clip=body)
    g.xf = None


@sym("1fa70", "ballet shoes: a pair of pink satin pointe slippers with squared toe boxes and lined openings, hanging side by side from ribbons tied in one bow")
def _(g):
    for cx, s in ((44, 1), (84, -1)):
        # the ribbons start inside the heel, which is drawn over them
        L(g, f"M {cx - s * 9} 52 C {cx - s * 6} 36 {cx + s * 6} 30 64 20 M {cx + s * 9} 50 C {cx + s * 10} 40 {cx + s * 12} 32 64 20", 4.6, "rose", sh=False)
        pointe_shoe(g, cx, 9 * s, "pink")
    P(g, "M 64 18 C 56 6 42 4 41 12 C 40 22 54 24 64 18 C 74 24 88 22 87 12 C 86 4 72 6 64 18 Z", "pink", sh=True)
    P(g, circ(64, 18, 5), "pink", sh=True)

@sym("1f460", "high-heeled shoe: a red pump in left-facing side view that stands on the ball of the foot and a slim flared heel, with a slender toe, a deep dipped throat showing the dark inside wall, a high arch and a thin dark sole")
def _(g):
    P(g, "M 90 62 L 115 48 C 114 66 111 84 110 99 Q 110 101 108 101 H 103.5 Q 101.5 101 101.4 99 C 101 87 99 75 88 71 Z", "red", sh=True, bbox=(88, 48, 116, 101))
    P(g, "M 35 72 C 62 68 86 54 98 30 Q 104 25 110 26 L 113 48 L 70 86 L 50 80 Z", "tomato_d", sh=False, flat=True, bbox=(36, 26, 112, 82))
    # spec 12.10: the red ends 2px under the sole
    P(g, "M 8 93 C 11 84 23 77 36 71.5 C 56 84 83 75 96 45 C 100 35 105 26.5 110 26 C 117 31 119.5 46 116 60 C 103 62 91 70 81 80.5 C 69 93 58 99 44 99 H 15 Q 8.5 99 8 93 Z", "red", bbox=(8, 26, 119, 101), gloss=True, crown=0.7)
    sole = "M 7.8 94 C 14 97 28 96.8 44 96 C 56 95 66 88.5 77 77.5 C 88 66.5 101 59 117 56.4 Q 117.4 58.6 116.5 60.6 C 104.5 63 93 71 82.5 82 C 70 95 58 101 44 101 H 15 Q 7 101 7.8 94 Z"
    P(g, sole, "plum", sh=True, flat=True)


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


@sym("1f97b", "sari: a pink blouse with a gold neckline and short rounded sleeves, a pleated saffron-orange skirt with a gold hem, and a wide gold-edged pallu that runs from the waist over the shoulder and falls down the side in front of the sleeve")
def _(g):
    g.place = T(3.5, -1.5)
    blouse = ("M 46 13 Q 64 30 82 13 L 94 16 C 106 19 114 30 112 44 Q 110 49 104 48 L 93 44 C 90 48 90 52 90 60 H 38 C 38 52 38 48 35 44 L 24 48 Q 18 49 16 44 C 14 30 22 19 34 16 Z")
    P(g, blouse, "pink", bbox=(15, 12, 113, 60), gloss=True)
    I(g, "M 44 10 L 46 13 Q 64 30 82 13 L 84 10", "#FFCF38", w=5, clip=blouse)
    skirt = "M 38 56 H 90 C 93 78 98 98 103 116 Q 64 123 25 116 C 30 98 35 78 38 56 Z"
    P(g, skirt, "orange", bbox=(24, 54, 104, 120), gloss=True, crown=0.6)
    for a, b in ((50, 43), (57, 57), (64, 71), (71, 85)):
        I(g, f"M {a} 56 L {b} 112", "#B82E42", w=2.2, op=0.45, clip=skirt)
    P(g, "M 0 105 Q 64 113 128 105 V 128 H 0 Z", "gold", sh=False, shine=False, clip=skirt, bbox=(24, 104, 104, 120))
    fall = "M 30 17 C 23 34 15 66 10 101 Q 18 106.5 26 103 Q 34 107 43.5 104 C 45 82 50 64 57 54 L 50 13 Q 40 11.5 30 17 Z"
    P(g, fall, "orange", sh=True, bbox=(10, 12, 50, 106))
    I(g, "M 37 16 C 30 46 24 76 21 110 M 46 30 C 40 54 35 80 33 110", "#B82E42", w=2.2, op=0.45, clip=fall)
    I(g, "M 30 17 C 23 34 15 66 10 101 L 8 112", "#FFCF38", w=5, clip=fall)
    P(g, "M 0 90 Q 24 96 52 92.5 V 120 H 0 Z", "gold", sh=False, shine=False, clip=fall, bbox=(10, 90, 44, 106))
    pallu = "M 30 17 Q 40 11.5 51 12.5 C 58 34 74 50 90.2 57.5 L 93.8 79 C 64 68 38 46 30 17 Z"
    P(g, pallu, "orange", sh=True, bbox=(32, 12, 92, 78))
    I(g, "M 30 15 C 38 46 62 68 94 79.5 M 51 10 C 58 34 74 50 94 58.5", "#FFCF38", w=5, clip=pallu)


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


@sym("1f32c", "wind face: a pale-blue head in profile facing right with a swirl of cloud-white hair, one knitted brow, one closed eye, a puffed rosy cheek and pursed deep-blue lips that blow two thick curling streams of teal wind")
def _(g):
    # hair: one cloud behind the head, trailing away from the blow and ending in a curl
    L(g, "M 26 88 C 14 88 8 98 13 106 C 18 112 27 107 24 100", 8, "pearl", hem="#8E9CD6", sh=False, bbox=(4, 14, 90, 114))
    P(g, lobes_d(((44, 30, 14), (29, 32, 15), (17, 45, 13), (12, 62, 11), (18, 78, 12))), "pearl", hem="#8E9CD6", sh=False, bbox=(1, 10, 90, 114))
    head_ = "M 48 20 C 64 18 73 28 76 41 C 77 47 78 49 82 52 C 89 56 92 60 90 65 C 88 69 82 68 81 72 V 84 C 86 90 85 99 78 104 C 70 110 60 111 50 110 C 29 109 14 92 14 66 C 14 40 28 22 48 20 Z"
    P(g, head_, "glass", bbox=(14, 14, 96, 118), gloss=False, crown=1.0)
    P(g, lobes_d(((33, 33, 13), (50, 26, 14), (65, 30, 11))), "pearl", hem="#8E9CD6", bbox=(20, 10, 82, 48), gloss=False, shadow=RAMPS["glass"]["deep"])
    # the cheek swells out of the same skin: a shade under it, no edge of its own
    soft(g, circ(61.5, 87, 19.5), "#2B62F0", 0.2, 3.4, clip=head_)
    soft(g, circ(60, 84, 17), "#9BEBFF", 0.4, 3.4, clip=head_)
    blush(g, 60, 85, 9, 7, op=0.6)
    I(g, "M 54 58 Q 61.5 65 69 58.5 M 51 46.5 L 69 50.5", INKC, w=4.2)
    lips = dict(highlight="#8FC4FF", core="#5B9BF5", falloff="#3F78E0", deep="#2B4FB8", bounce="#9CA8FF")
    P(g, Shape().fill(ell(84.5, 73.4, 8.4, 5.4)).fill(ell(84, 83, 7.8, 5.2)), lips, bbox=(76, 68, 93, 88), gloss=False, shadow=RAMPS["glass"]["deep"])
    I(g, ell(86, 78.2, 2.3, 3.7), "#17184F")
    for d in ("M 100 72 C 110 70 119 62 118 51 C 117 41 105 40 103 48", "M 100 85 C 111 86 120 94 118 104 C 116 113 104 112 104 104"):
        L(g, d, 8.6, "teal", sh=False, bbox=(96, 36, 124, 114))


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
