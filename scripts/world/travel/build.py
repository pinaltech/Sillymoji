"""Buildings, structures and materials (28)."""
import math
from objlib import *
from reg import sym


def shingles(g, roof, rows, pitch, ramp, x=64, half=62, w=1.5, op=0.32):
    """Scalloped tile courses at heights `rows`, each offset by half a tile, cut flush at the roof edge."""
    n = math.ceil(half / pitch)
    d = " ".join(f"M {f(x - (n + (i % 2) / 2) * pitch)} {f(y)}" + f" q {f(pitch / 2)} {f(pitch * 0.72)} {f(pitch)} 0" * (2 * n + 1) for i, y in enumerate(rows))
    I(g, d, RAMPS[ramp]["deep"], w=w, op=op, clip=roof)


def courses(g, wall, box, row, length, color, w=1.2, op=0.4):
    """Running-bond joints over `box`, cut flush at the wall edge."""
    x0, y0, x1, y1 = box
    d, i, y = [], 0, y0
    while y < y1:
        if i:
            d.append(f"M {f(x0)} {f(y)} H {f(x1)}")
        x = x0 + length * (0.5 if i % 2 else 1)
        while x < x1:
            d.append(f"M {f(x)} {f(y)} V {f(min(y + row, y1))}")
            x += length
        y, i = y + row, i + 1
    I(g, " ".join(d), color, w=w, op=op, clip=wall)


def bars(g, rects, cols=2, rows=1, w=1.6, op=0.85):
    """White glazing bars that end exactly at the edge of each pane."""
    d = []
    for x, y, pw, ph in rects:
        d += [rr(x + pw * k / cols - w / 2, y, w, ph, 0) for k in range(1, cols)]
        d += [rr(x, y + ph * k / rows - w / 2, pw, w, 0) for k in range(1, rows)]
    I(g, " ".join(d), "#FFFFFF", op=op)


def flutes(g, x, y, w, h, color):
    """Flutes of the column (x, y, w, h), cut flush at its hem."""
    I(g, " ".join(f"M {f(x + w * k)} {y} V {y + h}" for k in (0.36, 0.64)), color, w=1.5, op=0.55, clip=rr(x + 1.5, y + 1.5, w - 3, h - 3, 2))


def house(g, wall="cream", roof="red", chim=True, door="wood", knob=(71, 98, 2), attic=True, ground="auto", behind=None):
    # `behind` is the white wall the whole house stands in front of: roof and walls shade it in one cool colour
    box, gable = rr(22, 56, 84, 58, 4), rpoly([(6, 64), (64, 12), (122, 64)], 6)
    if behind:
        shade = Shape().fill(rr(84, 22, 14, 34, 3)).fill(box).fill(gable).tf(mm(T(1, 1.8), g.xf))
        xf, g.xf = g.xf, None
        soft(g, shade, PAPER_SHADE, 0.22, 1.6, clip=behind)
        g.xf = xf
        ground = None
    if chim:
        stack = rr(84, 22, 14, 34, 3)
        P(g, stack, "brown", shadow=ground)
        courses(g, stack, (84, 22, 98, 56), 5.6, 9.4, "#6E3A26", w=1.3, op=0.5)
    P(g, box, wall, shadow=ground)
    if behind:
        soft(g, Shape().fill(gable).tf(T(1.9, 3.1)), RAMPS[roof]["deep"], 0.22, 1.6, clip=box)
    P(g, gable, roof, gloss=True, shadow=None if behind else "auto")
    shingles(g, gable, (29, 39.5, 50), 12, roof)
    P(g, "M 54 114 V 90 Q 54 80 65 80 Q 76 80 76 90 V 114 Z", door, sh=False)
    # round parts stay round when the whole house is squeezed by g.xf
    sx, sy = (g.xf[0], g.xf[3]) if g.xf else (1, 1)
    kx, ky = math.sqrt(sy / sx), math.sqrt(sx / sy)
    I(g, ell(knob[0], knob[1], knob[2] * kx, knob[2] * ky), "#FFE03D")
    panes = [(30, 74, 16, 16), (84, 74, 16, 16)]
    windows(g, panes, r=3)
    bars(g, panes, 2, 2)
    if attic:
        P(g, ell(64, 44, 7 * kx, 7 * ky), "glass", sh=False)


@sym("1f3e0", "cream walls, a red shingled gable roof, a brick chimney, a wooden arched door and two glass windows")
def _(g):
    house(g)


@sym("1f3e1", "a cream house with a red shingled roof, a leafy tree, a white picket fence and flowers")
def _(g):
    P(g, rr(6, 101, 116, 14, 7), "green", bbox=(6, 95, 122, 115))
    g.xf = mm(T(-14, -2), S(0.82, 0.9, 64, 64))
    house(g, knob=(70, 92, 2.8), attic=False, ground=RAMPS["green"]["deep"])
    g.xf = None
    # drawn outside the non-uniform scale so it stays round
    P(g, circ(50, 44, 6.1), "glass", sh=False)
    tree(g, 102.5, 108, 0.9)
    for i in range(7):
        P(g, rr(8 + i * 11, 93, 7, 18, 3), "pearl", hem=True, sh=False)
    P(g, rr(6, 98, 80, 5, 2), "pearl", hem=True, sh=False)
    for x, c in ((28, "pink"), (58, "orange"), (94, "red")):
        petals = Shape()
        for k in range(5):
            petals.disc(*arc_pt(x, 110, 2.2, 72 * k - 90), 1.75)
        P(g, petals, c, sh=False, flat=True)
        I(g, circ(x, 110, 1.3), "#FFE03D")


@sym("1f3d8", "three houses in different colours with shingled roofs, clustered together with a taller white house set behind two small front houses")
def _(g):
    tall = rr(36, 44, 56, 75, 3)
    P(g, tall, "pearl", hem=True)
    gable = rpoly([(24, 50), (64, 10), (104, 50)], 5)
    P(g, gable, "purple", gloss=True)
    shingles(g, gable, (24, 32, 40), 10, "purple", half=42, w=1.3)
    P(g, circ(64, 36, 5.5), "glass", sh=False)
    windows(g, [(56, 58, 16, 16)], r=3)
    bars(g, [(56, 58, 16, 16)], 2, 2)
    P(g, "M 57 119 V 102 Q 57 94 64 94 Q 71 94 71 102 V 119 Z", "wood", sh=False)
    g.xf = mm(T(-36, 26), S(0.52, 0.58, 64, 64))
    house(g, "cream", "red", behind=tall)
    g.xf = mm(T(36, 26), S(0.52, 0.58, 64, 64))
    house(g, "rose", "blue", chim=False, behind=tall)
    g.xf = None


@sym("1f3e2", "a tall steel-lavender building with a grid of sky-glass windows, a glass entrance and a rooftop antenna, plus a smaller blue block beside it")
def _(g):
    g.xf = T(-8, 0)
    P(g, rr(88, 46, 30, 70, 4), "blue")
    windows(g, grid(94, 54, 2, 5, 8, 8, 13, 12), r=2)
    P(g, rr(26, 10, 66, 106, 5), "steel", gloss=True)
    I(g, "M 59 10 V 4", "#7682B4", w=3.6)
    # the entrance takes the place of the two middle windows of the bottom row
    windows(g, [q for q in grid(34, 20, 4, 7, 10, 8, 14.5, 12.5) if not (q[1] > 90 and 40 < q[0] < 70)], r=2.5)
    P(g, rr(47, 97, 24, 19, 3), "glass", sh=False)
    bars(g, [(47, 97, 24, 19)])
    g.xf = None


HIP = "M 8 54 L 34 20 H 94 L 120 54 Q 64 48 8 54 Z"


@sym("1f3e3", "Japanese post office: a pearl building with a red shingled hip roof, a round red sign with the white post mark and a glass door")
def _(g):
    P(g, rr(18, 50, 92, 64, 4), "pearl", hem=True)
    P(g, HIP, "red", gloss=True, shadow=PAPER_SHADE)
    shingles(g, HIP, (25, 34, 43), 12, "red")
    P(g, circ(64, 36, 14), "pearl", sh=False, hem=True)
    P(g, circ(64, 36, 11.5), "red", sh=False)
    P(g, Shape().glyphs("〒", 64, 36, 15, mode="box", grow=0.6), "pearl", sh=False)
    panes = [(26, 72, 22, 20), (80, 72, 22, 20)]
    windows(g, panes)
    bars(g, panes)
    P(g, rr(54, 78, 20, 36, 3), "glass", sh=False)


@sym("1f3e4", "post office: a cream building with a blue shingled roof, a round blue plaque with a white envelope, a glass door and windows")
def _(g):
    P(g, rr(18, 50, 92, 64, 4), "cream")
    P(g, HIP, "blue", gloss=True)
    shingles(g, HIP, (25, 34, 43), 12, "blue")
    P(g, circ(64, 36, 14), "pearl", sh=False, hem=True)
    P(g, circ(64, 36, 11.5), "blue", sh=False)
    I(g, rr(56, 31, 16, 11, 2), "#FFFFFF")
    I(g, "M 56.5 32 L 64 38 L 71.5 32", "#2B62F0", w=1.5)
    panes = [(26, 72, 22, 20), (80, 72, 22, 20)]
    windows(g, panes)
    bars(g, panes)
    P(g, rr(54, 78, 20, 36, 3), "glass", sh=False)


@sym("1f3e5", "hospital: a pearl building with a flat roof, a bold red cross sign, a row of windows and a glass entrance")
def _(g):
    P(g, rr(16, 30, 96, 86, 4), "pearl", hem=True)
    P(g, rr(12, 24, 104, 10, 4), "steel")
    P(g, cross_d_(64, 54, 17, 6.5), "red", gloss=True, shadow=PAPER_SHADE)
    panes = grid(22, 78, 2, 1, 12, 14, 16, 0) + grid(78, 78, 2, 1, 12, 14, 16, 0)
    windows(g, panes)
    bars(g, panes, 1, 2)
    P(g, rr(52, 84, 24, 32, 3), "glass", sh=False)
    bars(g, [(52, 84, 24, 32)])


def cross_d_(cx, cy, a, b):
    pts = [(cx - b, cy - a), (cx + b, cy - a), (cx + b, cy - b), (cx + a, cy - b), (cx + a, cy + b), (cx + b, cy + b),
           (cx + b, cy + a), (cx - b, cy + a), (cx - b, cy + b), (cx - a, cy + b), (cx - a, cy - b), (cx - b, cy - b)]
    return rpoly(pts, 2.5)


@sym("1f3e6", "bank: a sandstone classical front with a pediment holding a gold coin, four thick fluted columns against a dark recess and wide steps")
def _(g):
    shade = dict(highlight="#B9775A", core="#96543F", falloff="#7C3F36", deep="#532530", bounce="#A8546A")
    P(g, rr(15, 52, 98, 50, 1), shade, sh=False)
    P(g, rpoly([(8, 47), (64, 10), (120, 47)], [1.5, 5, 1.5]), "sand", gloss=True)
    P(g, circ(64, 32, 9.5), "gold", sh=False)
    I(g, Shape().glyphs("$", 64, 32, 10.5, grow=0.5), "#8A3A22")
    P(g, rr(8, 46, 112, 11, 1.5), "sand", sh=True)
    for i in range(4):
        P(g, rr(16 + i * 27, 57, 15, 44, 3), "pearl", hem=True, sh=True)
        flutes(g, 16 + i * 27, 57, 15, 44, "#A7B2DB")
    P(g, rr(8, 100, 112, 9, 2), "sand")
    P(g, rr(4, 108, 120, 11, 3), "sand")


@sym("1f3e8", "hotel: a tall rose-coloured building with a blue plaque with a white H, three rows of windows and a tall glass double door under a blue canopy")
def _(g):
    P(g, rr(26, 14, 76, 102, 5), "rose", gloss=True)
    P(g, circ(64, 30, 12), "blue", sh=False)
    I(g, Shape().glyphs("H", 64, 30, 13, grow=0.6), "#FFFFFF")
    windows(g, grid(35, 48, 4, 3, 11, 9, 16, 13))
    P(g, rr(50, 92, 28, 24, 2), "glass", sh=False)
    bars(g, [(50, 92, 28, 24)])
    P(g, rr(42, 87, 44, 8, 4), "blue", sh=True)


@sym("1f3e9", "love hotel: a pink building with a big red heart sign on top, two rows of blue windows and a purple door with a white heart")
def _(g):
    P(g, rr(14, 40, 100, 76, 6), "pink", gloss=True)
    P(g, heart_d(64, 26, 22), "red", bbox=(40, 4, 88, 46), gloss=True)
    windows(g, grid(25.5, 56, 4, 2, 14, 12, 21, 20))
    P(g, rr(50, 92, 28, 24, 3), "purple", sh=False)
    P(g, heart_d(64, 104, 6), "pearl", sh=False)


@sym("1f3ea", "convenience store: a low shop with a green sign band with a white 24, a red-and-white striped awning, a big glass window and a glass door")
def _(g):
    P(g, rr(12, 44, 104, 72, 5), "pearl", hem=True)
    for i in range(6):
        x = 12 + i * 104 / 6
        P(g, f"M {f(x)} 44 H {f(x + 104 / 6)} V 66 Q {f(x + 52 / 6)} 72 {f(x)} 66 Z", "red" if i % 2 == 0 else "pearl", sh=False, hem=(i % 2 == 1), bbox=(12, 44, 116, 72))
    P(g, rpoly([(12, 32), (116, 32), (116, 48), (12, 48)], [4, 4, 0.5, 0.5]), "green")
    I(g, Shape().glyphs("24", 64, 40, 8.5, grow=0.4), "#FFFFFF")
    windows(g, [(20, 78, 52, 30)])
    bars(g, [(20, 78, 52, 30)], 3)
    P(g, rr(80, 78, 28, 38, 3), "glass", sh=False)
    I(g, "M 85 93 V 102", "#FFFFFF", w=2.4, op=0.85)


@sym("1f3eb", "school: a cream building with a red-shingled clock tower, a pearl clock face, a row of windows and an arched wooden door")
def _(g):
    P(g, rr(12, 58, 104, 58, 4), "cream")
    P(g, rr(50, 20, 28, 40, 3), "cream")
    cap = rpoly([(44, 24), (84, 24), (64, 4)], 3)
    P(g, cap, "red", gloss=True)
    shingles(g, cap, (11.5, 17.5), 8, "red", half=22, w=1.3)
    P(g, circ(64, 38, 9), "pearl", sh=False, hem=True)
    I(g, "M 64 38 V 32 M 64 38 H 69", INKC, w=2.2)
    P(g, rr(10, 54, 108, 8, 3), "red")
    panes = grid(19, 70, 2, 1, 14, 18, 18, 0) + grid(77, 70, 2, 1, 14, 18, 18, 0)
    windows(g, panes)
    bars(g, panes, 1, 2)
    P(g, "M 54 116 V 94 Q 54 84 64 84 Q 74 84 74 94 V 116 Z", "wood", sh=False)


@sym("1f3ec", "department store: a wide purple building with a big pink sign showing a white shopping bag, a red flag on the roof, a glass window band, and lit display windows with a dress and a gift on either side of a glass entrance under a gold canopy")
def _(g):
    P(g, rr(10, 36, 108, 80, 6), "purple", gloss=True)
    I(g, "M 24 38 V 10", "#5C678F", w=2.4)
    P(g, rpoly([(24, 10), (40, 14.5), (24, 21)], 1.5), "red", sh=False, flat=True)
    P(g, rr(42, 13, 44, 41, 8), "pink", sh=True)
    P(g, rpoly([(52.5, 30), (75.5, 30), (77.5, 49), (50.5, 49)], 2), "pearl", sh=True, shadow=RAMPS["pink"]["deep"])
    I(g, "M 58.2 34.5 V 29 C 58.2 21 69.8 21 69.8 29 V 34.5", "#A3125F", w=2.4)
    band = [(18, 60, 92, 11)]
    windows(g, band, r=3)
    bars(g, band, 5)
    P(g, rr(48, 82, 32, 34, 3), "glass", sh=False)
    bars(g, [(48, 82, 32, 34)])
    P(g, rr(43, 78, 42, 7, 3.5), "gold", sh=True, shadow=RAMPS["purple"]["deep"])
    for x in (15, 88):
        P(g, rr(x, 80, 25, 28, 3), "cream", sh=False)
    I(g, "M 23.5 83 L 25.9 85.6 H 29.1 L 31.5 83 L 32.1 91 L 36 104 H 19 L 22.9 91 Z", "#F2639C", r=0.6)
    I(g, rr(92.5, 92, 16, 13, 1.5), "#1FA3C9")
    I(g, "M 100.5 92 V 105", "#FFE03D", w=3, clip=rr(92.5, 92, 16, 13, 1.5))
    I(g, "M 100.5 91 C 91.5 91 93.5 83 100.5 91 C 107.5 83 109.5 91 100.5 91 Z", "#E8782A", w=2.2)


def plume(*puffs):
    """One outline around a chain of discs in which each disc overlaps only its neighbours."""
    joints = []
    for (x0, y0, r0), (x1, y1, r1) in zip(puffs, puffs[1:]):
        q = math.dist((x0, y0), (x1, y1))
        base = math.degrees(math.atan2(y1 - y0, x1 - x0))
        a = math.degrees(math.acos((r0 * r0 + q * q - r1 * r1) / (2 * q * r0)))
        b = math.degrees(math.acos((r1 * r1 + q * q - r0 * r0) / (2 * q * r1)))
        joints.append((base - a, base + 180 + b, base + a, base + 180 - b))
    spans = [(joints[0][2], joints[0][0])]
    spans += [(i[1], o[0]) for i, o in zip(joints, joints[1:])]
    spans += [(joints[-1][1], joints[-1][3])]
    spans += [(o[2], i[3]) for i, o in reversed(list(zip(joints, joints[1:])))]
    order = list(puffs) + list(puffs[-2:0:-1])
    return " ".join(arc(*puff, a0, a0 + (a1 - a0) % 360, move=(i == 0)) for i, (puff, (a0, a1)) in enumerate(zip(order, spans))) + " Z"


@sym("1f3ed", "factory: a brown brick block with a steel sawtooth roof, two red-and-white chimneys puffing soft periwinkle smoke and a row of glass windows")
def _(g):
    smoke1 = plume((37, 30, 6), (38, 22, 8.5), (46, 16, 10))
    smoke2 = plume((59, 30, 6), (63, 23, 8.5), (74, 17, 11), (87, 15, 9))
    P(g, smoke1, "storm", hem=True, sh=False, bbox=(29, 6, 57, 36))
    P(g, smoke2, "storm", hem=True, sh=False, bbox=(53, 6, 96, 36))
    for x in (30, 52):
        P(g, "M %s 70 L %s 30 H %s L %s 70 Z" % (x, x + 2, x + 12, x + 14), "red", sh=True)
        P(g, rr(x + 1.5, 34, 11, 5, 1), "pearl", hem=True, sh=False)
    wall = "M 10 62.5 H 118 V 113 Q 118 116 115 116 H 13 Q 10 116 10 113 Z"
    P(g, wall, "brown")
    courses(g, wall, (10, 64, 118, 116), 7.4, 18, "#6E3A26", w=1.2, op=0.4)
    P(g, "M 10 64 V 46 L 38 62 V 46 L 66 62 V 46 L 94 62 V 46 L 118 62 V 64 Z", "steel", gloss=False)
    windows(g, grid(18, 78, 3, 1, 16, 14, 24, 0))
    P(g, rr(94, 84, 16, 32, 2), "steel", sh=False)


def eave(g, roof, x0, x1, y0, y1, n):
    """Teal roof with tile ribs that fan out from the ridge and sweep outward like the hips."""
    P(g, roof, "teal", gloss=True)
    ribs = []
    for k in range(1, n + 1):
        t = 2 * k / (n + 1) - 1
        x = (x0 + x1) / 2 + t * (x1 - x0) / 2
        ribs.append(f"M {f(x)} {y0 - 2} Q {f(x + t * 3)} {f((y0 + y1) / 2)} {f(x + t * 13)} {y1}")
    I(g, " ".join(ribs), RAMPS["teal"]["deep"], w=1.4, op=0.32, clip=roof)


@sym("1f3ef", "Japanese castle: three tiers of white walls under curved teal-blue ribbed tile roofs, a white gable on the lowest roof and two gold horn-shaped finials on the top ridge, on a stone block base")
def _(g):
    base = rr(14, 100, 100, 18, 3)
    P(g, base, "rock")
    courses(g, base, (14, 102, 114, 118), 8, 20, "#3C3258", w=1.5, op=0.4)
    P(g, rr(24, 78, 80, 24, 2), "pearl", hem=True, shadow=RAMPS["rock"]["deep"])
    eave(g, "M 4 84 Q 22 82 32 66 H 96 Q 106 82 124 84 Q 64 74 4 84 Z", 32, 96, 66, 84, 9)
    P(g, rr(34, 52, 60, 16, 2), "pearl", hem=True, shadow=RAMPS["teal"]["deep"])
    P(g, rpoly([(64, 56), (86, 81), (42, 81)], 2), "teal", sh=True)
    P(g, rpoly([(64, 64), (77, 79.5), (51, 79.5)], 1.5), "pearl", sh=False)
    eave(g, "M 20 58 Q 34 56 42 42 H 86 Q 94 56 108 58 Q 64 50 20 58 Z", 42, 86, 42, 58, 7)
    P(g, rr(46, 32, 36, 12, 2), "pearl", hem=True, shadow=RAMPS["teal"]["deep"])
    finial = "M 72.5 25 V 21.5 C 73 17 78 17 80.5 10.5 C 83.5 15 83.5 20 81 25 Z"
    for m in (IDENT, (-1, 0, 0, 1, 128, 0)):
        P(g, Shape().fill(finial).tf(m), "gold", sh=False)
    eave(g, "M 32 38 Q 41 36 46 22 H 82 Q 87 36 96 38 Q 64 30 32 38 Z", 46, 82, 22, 38, 5)
    windows(g, [(36, 86, 8, 10), (60, 86, 8, 10), (84, 86, 8, 10)], "navy", r=2)


@sym("1f3f0", "castle: a pearl-lavender keep and two side towers with purple shingled cone roofs, a red flag, a gate wall with battlements, an arched gate and slit windows")
def _(g):
    for x in (14, 86):
        P(g, rr(x, 58, 28, 58, 3), "pearl", hem=True)
        cone = rpoly([(x - 3, 62), (x + 31, 62), (x + 14, 24)], 3)
        P(g, cone, "purple", gloss=True)
        shingles(g, cone, (36, 44, 52), 8.5, "purple", x=x + 14, half=18, w=1.3)
        I(g, rr(x + 12, 74, 4, 12, 2), INKC)
    P(g, rr(46, 44, 36, 30, 3), "pearl", hem=True)
    cone = rpoly([(42, 48), (86, 48), (64, 8)], 3)
    P(g, cone, "purple", gloss=True)
    shingles(g, cone, (21, 29, 37), 9, "purple", half=24, w=1.3)
    I(g, "M 64 10 V 2", "#5C678F", w=2)
    P(g, rpoly([(64, 2), (80, 6), (64, 11)], 1.5), "red", sh=False, flat=True)
    # one outline for the gate wall and its battlements, so no edge runs between them
    top = " ".join(f"V 64 H {f(47.6 + i * 9.6)} V 70" + (f" H {f(51.6 + i * 9.6)}" if i < 4 else "") for i in range(5))
    P(g, f"M 42 70 {top} V 116 H 42 Z", "pearl", hem=True, sh=True)
    P(g, "M 52 116 V 94 Q 52 80 64 80 Q 76 80 76 94 V 116 Z", "plum", sh=False, flat=True)
    I(g, rr(61.5, 52, 5, 9, 2.5), INKC)


@sym("1f492", "a pearl chapel with a shingled rose roof and spire, a golden cross, a red heart window and an arched wooden door")
def _(g):
    P(g, rr(22, 62, 84, 54, 3), "pearl", hem=True)
    roof = "M 12 66 L 64 36 L 116 66 Z"
    P(g, roof, "rose", gloss=True, shadow=PAPER_SHADE)
    shingles(g, roof, (48, 56), 11, "rose", half=54, w=1.4, op=0.28)
    steeple = rr(50, 34, 28, 30, 2)
    soft(g, Shape().fill(steeple).tf(T(1, 1.8)), RAMPS["rose"]["deep"], 0.22, 1.6, clip=roof)
    P(g, steeple, "pearl", hem=True, shadow=None)
    spire = rpoly([(46, 38), (82, 38), (64, 8)], 3)
    P(g, spire, "rose", gloss=True, shadow=PAPER_SHADE)
    shingles(g, spire, (20, 28), 9, "rose", half=20, w=1.4, op=0.28)
    P(g, Shape().fill(rr(61.5, 4, 5, 14, 2)).fill(rr(57, 8, 14, 5, 2)), "gold", sh=False)
    P(g, heart_d(64, 54, 7), "red", sh=False)
    P(g, "M 54 116 V 96 Q 54 84 64 84 Q 74 84 74 96 V 116 Z", "wood", sh=False)
    panes = [(30, 78, 12, 18), (86, 78, 12, 18)]
    windows(g, panes)
    bars(g, panes, 2, 2, w=1.4)


@sym("1f5fc", "Tokyo Tower: a tapering red-and-white lattice tower with two observation decks and a tall spire")
def _(g):
    def hw(y):
        return 3 + (y - 8) / 110 * 31
    secs = ((34, 62, "red"), (62, 92, "pearl"), (92, 118, "red"))
    P(g, rr(62, 3, 4, 34, 2), "red", sh=False)
    for y0, y1, ramp in secs:
        a, b = hw(y0), hw(y1)
        outer = poly_d([(64 - a, y0), (64 + a, y0), (64 + b, y1), (64 - b, y1)])
        inner = poly_d([(64 - a + 5, y0 + 5), (64 + a - 5, y0 + 5), (64 + b - 7, y1 - 4), (64 - b + 7, y1 - 4)])
        P(g, Shape().fill(outer + " " + inner, eo=True), ramp, hem=(ramp == "pearl"), bbox=(64 - b, y0, 64 + b, y1))
        I(g, f"M {64 - a + 5} {y0 + 5} L {64 + b - 7} {y1 - 4} M {64 + a - 5} {y0 + 5} L {64 - b + 7} {y1 - 4}", "#C9164B" if ramp == "red" else "#A7B2DB", w=2.2, op=0.9, clip=inner)
    P(g, rr(64 - hw(34) - 5, 34, 2 * hw(34) + 10, 9, 3), "red", sh=False)
    P(g, rr(64 - hw(70) - 5, 70, 2 * hw(70) + 10, 9, 3), "red", sh=False)
    P(g, rr(64 - hw(118) - 3, 116, 2 * hw(118) + 6, 4, 2), "rock", sh=False)


@sym("1f5fd", "Statue of Liberty: a green-patina figure in a draped robe with a seven-rayed crown, a golden torch held up in the right hand and a tablet in the crook of the left arm, on a stepped stone pedestal")
def _(g):
    P(g, rr(28, 113, 76, 9, 3), "rock")
    P(g, rr(36, 105, 60, 11, 2), "rock", sh=True)
    P(g, rr(42, 95, 48, 13, 2), "rock", sh=True)
    P(g, rpoly([(32.5, 20), (41.5, 20), (39, 40), (35, 40)], 1.5), "gold", sh=False)
    P(g, rr(26.5, 17, 21, 7, 3), "gold", sh=True)
    P(g, "M 37 3 C 42 8.5 46.5 10.5 45.5 15 C 44.5 20 29.5 20 28.5 15 C 27.5 10.5 35 10 37 3 Z", "flame", sh=False, flat=True)
    P(g, drop_d(37, 14, 4), "fire", sh=False, flat=True)
    # raised sleeve, shoulders, bent elbow and robe are one outline
    robe = ("M 47.5 98 Q 45 98 46 95 C 50 86 51 78 50 70 C 42 60 36 48 33.5 32 L 42 30 C 44 40 51 48 60 50 H 76"
            " C 88 51 97 62 97 74 C 97 82 92 86 88 88 Q 88 92 89.5 95 Q 90.5 98 88 98 Z")
    P(g, robe, "green", bbox=(34, 30, 95, 98), sh=True)
    I(g, "M 47 38 Q 60 70 54.5 100 M 55 42 Q 69 70 66 100 M 64 47 Q 80 74 78.5 100", "#0D696B", w=2.2, op=0.42, clip=robe)
    P(g, ell(37.6, 29.5, 5.6, 5), "green", sh=True, bbox=(31, 24, 44, 36), shadow=RAMPS["gold"]["deep"])
    for a in (-168, -142, -116, -90, -64, -38, -12):
        P(g, rpoly([arc_pt(67, 38, 9, a - 24), arc_pt(67, 38, 24.5, a), arc_pt(67, 38, 9, a + 24)], 0.8), "green", sh=False, flat=True)
    head = circ(67, 40, 11.5)
    P(g, head, "green", sh=True)
    I(g, "M 54 36.5 Q 67 28.5 80 36.5", "#0D696B", w=3.2, op=0.55, clip=head)
    for x in (63, 71):
        I(g, ell(x, 41.4, 1.6, 2.2), INKC)
    I(g, "M 64 46.6 Q 67 48.2 70 46.6", INKC, w=1.4)
    P(g, Shape().fill(rr(73, 55, 17, 29, 2)).tf(R(12, 81, 70)), "sand", sh=True, shadow=RAMPS["green"]["deep"])
    L(g, "M 91.5 76 Q 90 84 78 82", 9.5, "green", sh=True, bbox=(34, 30, 95, 98))
    P(g, ell(77, 82, 5.2, 4.6), "green", sh=False, bbox=(70, 76, 84, 88))


@sym("1f3db", "classical building: a pale stone pediment over four thick fluted columns against a shaded recess, on a two-step base")
def _(g):
    stone = dict(highlight="#FFFFFF", core="#E3E8FA", falloff="#B1BCE6", deep="#7583BC", bounce="#9CA8FF")
    shade = dict(highlight="#8E9BCB", core="#6B78AC", falloff="#56618F", deep="#3C4266", bounce="#7A6CC0")
    P(g, rr(15, 52, 98, 48, 1), shade, sh=False)
    P(g, rpoly([(8, 47), (64, 10), (120, 47)], [1.5, 5, 1.5]), stone, hem=True)
    P(g, rpoly([(29, 40), (64, 18), (99, 40)], 2), shade, sh=False)
    P(g, rr(8, 46, 112, 11, 1.5), stone, hem=True, sh=True)
    for i in range(4):
        P(g, rr(16 + i * 27, 57, 15, 42, 3), stone, hem=True, sh=True)
        flutes(g, 16 + i * 27, 57, 15, 42, "#7583BC")
    P(g, rr(10, 98, 108, 10, 2), stone, hem=True)
    P(g, rr(6, 108, 116, 11, 3), stone, hem=True)


@sym("1f3d7", "building construction: a half-finished building with a brick ground floor, a dark doorway and an open concrete storey, beside a tall yellow lattice tower crane that lifts a red beam above it")
def _(g):
    slab = dict(highlight="#C9CFEA", core="#A9B2DA", falloff="#8590C2", deep="#5C678F", bounce="#9CA8FF")
    P(g, rr(8, 114, 112, 6, 3), "sand")
    wall = rr(14, 92, 52, 24, 1)
    P(g, wall, "brick", sh=False)
    courses(g, wall, (14, 92, 66, 116), 6, 13, RAMPS["brick"]["deep"], w=1.3, op=0.45)
    P(g, rr(33, 98, 14, 18, 1), "plum", sh=False, flat=True)
    P(g, sum((Shape().fill(rr(x, 66, 6, 24, 1)) for x in (14, 37, 60)), Shape()), slab, sh=False)
    for y in (64, 87):
        P(g, rr(10, y, 60, 7, 1.5), slab, sh=True, shadow=RAMPS["brick"]["deep"])
    P(g, rr(82, 24, 9, 92, 2), "yellow")
    lattice = " ".join("M " + " L ".join(f"{83 if (k + side) % 2 else 90} {32 + 16 * k}" for k in range(6)) for side in (0, 1))
    I(g, lattice, "#E38D1E", w=1.8, op=0.8)
    P(g, rr(22, 13, 100, 10, 3), "yellow")
    I(g, "M 26 21.5 " + " ".join(f"L {26 + k * 6} {14.5 if k % 2 else 21.5}" for k in range(1, 9)), "#E38D1E", w=1.8, op=0.8)
    P(g, rr(103, 21, 17, 16, 2), "rock", sh=False)
    P(g, rr(76, 14, 20, 16, 3), "yellow", sh=False)
    I(g, "M 40 23 V 32 L 27 43.5 M 40 32 L 53 43.5", "#5C678F", w=2)
    P(g, rr(18, 42, 44, 8, 1.5), "red", sh=False)


@sym("1f3df", "stadium: a tall oval stadium seen from above and in front, its curved outer wall with a row of arches, two tiers of rose and blue seats stepping down to a striped green pitch, and four floodlight masts")
def _(g):
    def mast(x, y0, y1):
        I(g, f"M {x} {y1} V {y0 + 6}", "#5C678F", w=3.4)
        P(g, rr(x - 8, y0, 16, 9, 2.5), "yellow", sh=False)
        dots_ = Shape()
        for k in (-4.5, 0, 4.5):
            dots_.disc(x + k, y0 + 4.5, 1.5)
        I(g, dots_, "#FFFFFF", op=0.9)
    for x in (30, 98):
        mast(x, 8, 36)
    for x in (13, 115):
        mast(x, 24, 66)
    wall = "M 6 56 C 6 32 32 22 64 22 C 96 22 122 32 122 56 L 117 86 C 113 106 88 116 64 116 C 40 116 15 106 11 86 Z"
    P(g, wall, "steel", bbox=(6, 22, 122, 116), gloss=False, crown=0.4)
    # arches follow the curve of the wall and narrow toward its sides
    arches = Shape()
    for k in range(-4, 5):
        a = k * 0.275
        x, w = 64 + 55 * math.sin(a), 8.2 * math.cos(a) + 0.6
        y = 89 + 10.5 * math.cos(a)
        arches.fill(f"M {f(x - w / 2)} {f(y + 7)} V {f(y - 4)} C {f(x - w / 2)} {f(y - 10)} {f(x + w / 2)} {f(y - 10)} {f(x + w / 2)} {f(y - 4)} V {f(y + 7)} Z")
    P(g, arches, "navy", sh=False, bbox=(8, 76, 120, 112), flat=True, op=0.85, clip=wall)
    P(g, ell(64, 56, 58, 33), "pearl", bbox=(6, 23, 122, 89), gloss=False, crown=0.8, shadow=RAMPS["steel"]["deep"])
    for rx, ry, dy, c in ((54, 30, 0.5, "rose"), (45, 24, 2.5, "blue")):
        P(g, ell(64, 56 + dy, rx, ry), c, sh=False, bbox=(64 - rx, 56 - ry, 64 + rx, 60 + ry), gloss=False, crown=0.4)
    aisles = " ".join(f"M {f(64 + 37 * math.cos(t))} {f(60 + 18.5 * math.sin(t))} L {f(64 + 54 * math.cos(t))} {f(56.5 + 30 * math.sin(t))}" for t in [math.radians(18 + 36 * k) for k in range(10)])
    I(g, aisles, "#FFFFFF", w=1.6, op=0.6)
    I(g, ell(64, 59, 37.5, 19), "#14164F", op=0.45)
    pitch = ell(64, 61, 35, 17)
    P(g, pitch, "green", sh=False, bbox=(29, 44, 99, 78), gloss=False)
    for x in (38, 54, 70, 86):
        I(g, rr(x - 4, 40, 8, 42, 0), "#C8FA75", op=0.35, clip=pitch)
    I(g, Shape().stroke(ell(64, 61, 7.5, 3.8), 1.6) + Shape().line(64, 44, 64, 78, 1.6), "#FFFFFF", op=0.9, clip=pitch)


@sym("1f9f1", "brick: a tall wall of orange-red bricks in five offset rows set in pale mortar")
def _(g):
    P(g, rr(14, 8, 100, 112, 4), "pearl", hem=True)
    for ri in range(5):
        y = 11 + ri * 21.8
        for x, w in ([(17, 45), (65, 46)] if ri % 2 == 0 else [(17, 21), (41, 46), (90, 21)]):
            # a half brick is shaded as a whole one that runs on past the edge of the wall
            x0 = x - 24 if x == 17 and w == 21 else x
            P(g, rr(x, y, w, 18.8, 3), "brick", sh=False, bbox=(x0, y, x0 + 45, y + 18.8))


@sym("1faa8", "rock: a faceted violet-slate boulder with a sunlit top-left plane and a shaded right side, and a small stone beside it")
def _(g):
    stone = rpoly([(14, 92), (22, 58), (46, 36), (78, 32), (104, 52), (116, 84), (100, 110), (40, 112)], 10)
    P(g, stone, "rock", bbox=(14, 32, 116, 112), crown=0.7)
    # planes meet along shared ridges and run out past the outline, where the clip cuts them flush
    I(g, "M 10 52 L 40 24 L 80 24 L 70 58 L 38 68 Z", "#C4BDE0", op=0.42, clip=stone)
    I(g, "M 80 24 L 130 44 V 124 H 88 L 86 88 L 70 58 Z", "#3C3258", op=0.2, clip=stone)
    pebble = rpoly([(8, 118), (14, 104), (28, 100), (36, 112)], 5)
    P(g, pebble, "rock", sh=True)
    I(g, "M 4 108 L 12 96 L 32 96 L 24 107 Z", "#C4BDE0", op=0.42, clip=pebble)


@sym("1fab5", "wood: a horizontal log with a pale ring-patterned cut end on the left, brown bark with long grooves, a rounded far end and a sawn branch stub on top")
def _(g):
    g.xf = mm(T(64, 64), mm(S(1.19), T(-62, -64)))
    # the far end follows the ellipse of the cut face
    bark = "M 36 34 H 91 " + arc(91, 64, 19, -90, 90, move=False, ry=30) + " H 36 Z"
    lean = R(17, 80, 38)
    P(g, Shape().fill(rpoly([(69, 46), (72.5, 20), (87.5, 20), (91, 46)], 1)).tf(lean), "wood", sh=False, bbox=(66, 18, 98, 60))
    P(g, Shape().fill(ell(80, 20.5, 7.9, 3.6)).tf(lean), "sand", sh=False)
    P(g, bark, "wood", bbox=(14, 34, 110, 94))
    I(g, "M 40 43 Q 70 40 114 44 M 40 53 Q 78 49 114 54 M 40 64 Q 76 67 114 64 M 40 75 Q 72 78 114 74 M 40 85 Q 78 87 114 84", "#6E3A26", w=2, op=0.35, clip=bark)
    P(g, ell(36, 64, 22, 30), "wood", bbox=(14, 34, 58, 94))
    P(g, ell(36, 64, 19.4, 27.4), "sand", bbox=(14, 34, 58, 94), sh=False)
    for rx, ry in ((14, 20.5), (8.8, 13.4), (4, 6.4)):
        I(g, Shape().stroke(ell(36, 64, rx, ry), 1.8), "#A8702E", op=0.55)
    g.xf = None


@sym("1f6d6", "hut: round brown walls under a tall straw-coloured thatched cone roof with a straw cap at the tip, a dark arched door and a small window")
def _(g):
    P(g, rr(26, 64, 76, 50, 6), "brown")
    roof = "M 6 74 L 64 12 L 122 74 Q 64 64 6 74 Z"
    P(g, roof, "sand", gloss=True)
    for x in range(20, 112, 12):
        I(g, f"M 64 14 L {x} 76", "#A8702E", w=1.8, op=0.4, clip=roof)
    # a straw cap covers the point where all the strands meet
    P(g, "M 64 12 L 80.6 30 Q 64 34 47.4 30 Z", "sand", sh=True)
    P(g, "M 52 114 V 92 Q 52 82 64 82 Q 76 82 76 92 V 114 Z", "plum", sh=False, flat=True)
    P(g, rr(81, 79, 18, 20, 3), "wood", sh=True)
    P(g, rr(84, 82, 12, 14, 1.5), "navy", sh=False, flat=True)
    I(g, "M 90 82 V 96 M 84 89 H 96", "#E2B25E", w=2.2)


