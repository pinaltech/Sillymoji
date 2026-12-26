"""Flowers (12) and other plants (17)."""
from animals.kit import *
from reg import sym

# Custom ramps for plants needing crisp light-mode or moody wilted shading
RAMP_LOTUS_BLUSH = dict(highlight="#FFE6F2", core="#FFADCE", falloff="#F068A0", deep="#B82C6C", bounce="#FFC4DE")
RAMP_TULIP_CENTER = dict(highlight="#FFA8C8", core="#FF5488", falloff="#E0245E", deep="#94123D", bounce="#FF85B0")
RAMP_WILTED_RED = dict(highlight="#E87A8E", core="#B83254", falloff="#7D1D3B", deep="#4A1124", bounce="#C95978")
RAMP_WILTED_STEM = dict(highlight="#B0C47C", core="#6D8C4A", falloff="#496634", deep="#2B4223", bounce="#8DA662")
RAMP_WIND = dict(highlight="#96BDFF", core="#6B98F5", falloff="#4B76D9", deep="#3456B0", bounce="#A8C8FF")
RAMP_EGG_BLUE = dict(highlight="#BDEEFF", core="#74CEFF", falloff="#3FA0EA", deep="#226CB8", bounce="#9AE2FF")
RAMP_KRAFT = dict(highlight="#FFF0D6", core="#EAC596", falloff="#C99660", deep="#8C5932", bounce="#F5D6AC")
RAMP_SOIL = dict(highlight="#B87E56", core="#8C5436", falloff="#633522", deep="#3D1F14", bounce="#9E6542")
RAMP_NEST_HOLLOW = dict(highlight="#78422B", core="#542A1A", falloff="#3A1B10", deep="#241009", bounce="#6E3B26")
RAMP_ROSETTE_GOLD = dict(highlight="#FFD21F", core="#FFC414", falloff="#F59E12", deep="#C96F10", bounce="#FFC414")
RAMP_HYACINTH_LILAC = dict(highlight="#EED6FF", core="#B875FF", falloff="#8240DE", deep="#4C1E99", bounce="#D2A3FF")


def petals(cx, cy, n, dist, rx, ry, rot=0):
    sh = Shape()
    for i in range(n):
        a = rot + i * 360 / n
        sh = sh + Shape().fill(ell(cx, cy - dist, rx, ry)).tf(R(a, cx, cy))
    return sh


def notched_petal_d(cx, cy, dist, rx, ry, notch=6.5):
    """Single petal centered at (cx, cy - dist) with a soft sakura V-notch at its outer tip."""
    ty = cy - dist - ry
    by = cy - dist + ry * 0.92
    my = cy - dist
    return (
        f"M {f(cx)} {f(by)} "
        f"C {f(cx - rx * 1.05)} {f(my + ry * 0.45)} {f(cx - rx * 1.12)} {f(ty + ry * 0.35)} {f(cx - rx * 0.36)} {f(ty + 1.5)} "
        f"Q {f(cx - rx * 0.14)} {f(ty + 0.5)} {f(cx)} {f(ty + notch)} "
        f"Q {f(cx + rx * 0.14)} {f(ty + 0.5)} {f(cx + rx * 0.36)} {f(ty + 1.5)} "
        f"C {f(cx + rx * 1.12)} {f(ty + ry * 0.35)} {f(cx + rx * 1.05)} {f(my + ry * 0.45)} {f(cx)} {f(by)} Z"
    )


def leaf_d(x0, y0, x1, y1, w):
    mx, my = (x0 + x1) / 2, (y0 + y1) / 2
    dx, dy = x1 - x0, y1 - y0
    L_ = math.hypot(dx, dy)
    nx, ny = -dy / L_ * w, dx / L_ * w
    return f"M {f(x0)} {f(y0)} Q {f(mx + nx)} {f(my + ny)} {f(x1)} {f(y1)} Q {f(mx - nx)} {f(my - ny)} {f(x0)} {f(y0)} Z"


def blade_d(x0, y0, x1, y1, hw, blunt=False, tip=0.7):
    """Leaf of half-width ~hw with a rounded nose at (x1, y1); `blunt` rounds the base too."""
    dx, dy = x1 - x0, y1 - y0
    ln = math.hypot(dx, dy)
    nx, ny = -dy / ln, dx / ln
    d = [f"M {f(x0)} {f(y0)}"]
    for side, a, b in ((1, (x0, y0), (x1, y1)), (-1, (x1, y1), (x0, y0))):
        base = (x0 + dx * (0.0 if blunt else 0.16) + side * nx * hw * 1.4, y0 + dy * (0.0 if blunt else 0.16) + side * ny * hw * 1.4)
        nose = (x1 + side * nx * hw * tip, y1 + side * ny * hw * tip)
        c1, c2 = (base, nose) if side == 1 else (nose, base)
        d.append(f"C {f(c1[0])} {f(c1[1])} {f(c2[0])} {f(c2[1])} {f(b[0])} {f(b[1])}")
    return " ".join(d) + " Z"


def taper(x0, y0, x1, y1, w, bow=0.0):
    """Vein or crease: w wide at the round root (x0, y0), pointed at (x1, y1), its middle pushed `bow` px sideways."""
    dx, dy = x1 - x0, y1 - y0
    ln = math.hypot(dx, dy) or 1.0
    nx, ny = -dy / ln, dx / ln
    mx, my = (x0 + x1) / 2 + nx * bow * 2, (y0 + y1) / 2 + ny * bow * 2
    h = w / 2
    bx, by = x0 - dx / ln * h * 1.33, y0 - dy / ln * h * 1.33
    return (f"M {f(x0 + nx * h)} {f(y0 + ny * h)} Q {f(mx + nx * h)} {f(my + ny * h)} {f(x1)} {f(y1)} "
            f"Q {f(mx - nx * h)} {f(my - ny * h)} {f(x0 - nx * h)} {f(y0 - ny * h)} "
            f"C {f(bx - nx * h)} {f(by - ny * h)} {f(bx + nx * h)} {f(by + ny * h)} {f(x0 + nx * h)} {f(y0 + ny * h)} Z")


def polar_taper(cx, cy, deg, r0, r1, w, bow=0.0, spread=0.0):
    """Petal crease from radius r0 to r1 at `deg` clockwise from up; `spread` turns the outer end by that many degrees."""
    a, b = math.radians(deg - 90), math.radians(deg + spread - 90)
    return taper(cx + r0 * math.cos(a), cy + r0 * math.sin(a), cx + r1 * math.cos(b), cy + r1 * math.sin(b), w, bow)


def side_veins(x0, y0, x1, y1, hw, ts, w=1.5):
    """Paired side veins of a blade_d() leaf. They start beside the midrib, so the translucent inks never overlap."""
    dx, dy = x1 - x0, y1 - y0
    ln = math.hypot(dx, dy)
    ux, uy = dx / ln, dy / ln
    d = []
    for t in ts:
        reach = hw * 2.1 * t * (1 - t) * (1.3 - 0.75 * t)
        for s in (-1, 1):
            rx, ry = x0 + dx * t - s * uy * 1.6, y0 + dy * t + s * ux * 1.6
            d.append(taper(rx, ry, rx + ux * reach * 0.8 - s * uy * reach, ry + uy * reach * 0.8 + s * ux * reach, w, -s * reach * 0.035))
    return " ".join(d)


def blade(g, x0, y0, x1, y1, hw, ramp="leaf", vein="#0D696B", veins=(), **kw):
    d = blade_d(x0, y0, x1, y1, hw, **kw)
    P(g, d, ramp, sh=True, bbox=(min(x0, x1) - hw, min(y0, y1) - hw, max(x0, x1) + hw, max(y0, y1) + hw), gloss=False)
    I(g, f"M {f(x0 + (x1 - x0) * 0.08)} {f(y0 + (y1 - y0) * 0.08)} L {f(x0 + (x1 - x0) * 0.8)} {f(y0 + (y1 - y0) * 0.8)}", vein, w=2.0, op=0.45, clip=d)
    if veins:
        I(g, side_veins(x0, y0, x1, y1, hw, veins), vein, op=0.38, clip=d)


def stem(g, d, w=6):
    L(g, d, w, "green", sh=True, flat=False)


def leaf(g, x0, y0, x1, y1, w=10, ramp="leaf"):
    d = leaf_d(x0, y0, x1, y1, w)
    P(g, d, ramp, sh=True, bbox=(min(x0, x1) - w, min(y0, y1) - w, max(x0, x1) + w, max(y0, y1) + w), gloss=False)
    I(g, f"M {f(x0)} {f(y0)} L {f(x0 + (x1 - x0) * 0.84)} {f(y0 + (y1 - y0) * 0.84)}", "#0D696B", w=1.6, op=0.45, clip=d)


def bloom(g, cx, cy, n, dist, rx, ry, ramp, center, cr, rot=0, cramp=None, gloss=True, hem=False):
    bb = (cx - dist - ry, cy - dist - ry, cx + dist + ry, cy + dist + ry)
    P(g, petals(cx, cy, n, dist, rx, ry, rot), ramp, sh=True, hem=hem, bbox=bb, gloss=gloss, crown=0.65)
    P(g, circ(cx, cy, cr), cramp or center, sh=False, bbox=(cx - cr, cy - cr, cx + cr, cy + cr), gloss=True)


def _taper_branch(pts, w0, w1):
    """Build a closed smoothly tapering branch polygon along a polyline of points."""
    n = len(pts)
    left, right = [], []
    for i, (x, y) in enumerate(pts):
        t = i / max(1, n - 1)
        w = w0 * (1 - t) + w1 * t
        if i == 0:
            dx, dy = pts[1][0] - x, pts[1][1] - y
        elif i == n - 1:
            dx, dy = x - pts[i - 1][0], y - pts[i - 1][1]
        else:
            dx, dy = pts[i + 1][0] - pts[i - 1][0], pts[i + 1][1] - pts[i - 1][1]
        L_ = math.hypot(dx, dy) or 1.0
        nx, ny = -dy / L_ * (w / 2), dx / L_ * (w / 2)
        left.append((x + nx, y + ny))
        right.append((x - nx, y - ny))
    poly = left + list(reversed(right))
    return rpoly(poly, max(1.2, w1 * 0.45))


@sym("1f490", "bouquet: a warm kraft paper cone wrapping a bunch of pink, orange, purple and white flowers with lush green leaves, tied with a red bow")
def _(g):
    for x1, y1, hw, rmp in ((20, 13, 13.5, "green"), (108, 13, 13.5, "leaf")):
        blade(g, 64, 66, x1, y1, hw, rmp)
    # Center white flower backed by green leaves, using light-mode-safe white_petal + hem
    bloom(g, 64, 29, 6, 11.5, 7.5, 10.5, "white_petal", "yellow", 5.5, gloss=False, hem=True)
    # Side blooms + filler buds
    bloom(g, 37, 45, 5, 11, 7.5, 10, "pink", "yellow", 5.2, rot=12)
    bloom(g, 91, 45, 5, 11, 7.5, 10, "orange", "yellow", 5.2, rot=-12)
    bloom(g, 52, 54, 5, 7, 5, 6.5, "purple", "yellow", 3.6, rot=24, gloss=False)
    bloom(g, 76, 54, 5, 7, 5, 6.5, "rose", "yellow", 3.6, rot=-24, gloss=False)
    # Warm readable kraft paper cone wrapper with cinched waist at y=74
    cone_d = (
        "M 24 58 Q 64 66 104 58 L 80 78 Q 77.4 80.2 76.2 87 L 68 118 Q 64 122 60 118 "
        "L 51.8 87 Q 50.6 80.2 48 78 Z"
    )
    P(g, cone_d, RAMP_KRAFT, sh=True, bbox=(24, 56, 104, 122), gloss=False, crown=0.55)
    # Subtle inner fold creases
    I(g, "M 41 58 Q 58 84 62.8 124 M 87 58 Q 70 84 65.2 124", "#A87042", w=2.0, op=0.55, clip=cone_d)
    I(g, "M 24 58 Q 64 66 104 58", "#FFF6E6", w=5.0, op=0.65, clip=cone_d)
    # Red bow cinching the cone waist with ribbon tails
    L(g, "M 61 78 Q 52 90 48 100", 5.2, "red", sh=True, flat=False)
    L(g, "M 67 78 Q 76 90 80 100", 5.2, "red", sh=True, flat=False)
    bow = (
        Shape()
        .fill(rpoly([(64, 76), (44, 67), (44, 85)], 5))
        .fill(rpoly([(64, 76), (84, 67), (84, 85)], 5))
    )
    P(g, bow, "red", sh=True, bbox=(44, 66, 84, 86), gloss=True, crown=0.6)
    P(g, circ(64, 76, 6), "red", sh=True, bbox=(58, 70, 70, 82), gloss=True)


@sym("1f338", "cherry blossom: a pink five-petal blossom with notched petal tips and a deeper pink centre with fine stamens, with two small falling petals")
def _(g):
    # Two delicate notched falling sakura petals
    for x, y, rot in ((104, 22, 36), (22, 104, -44)):
        pd = notched_petal_d(x, y, 0, 6.2, 8.5, notch=2.6)
        P(g, Shape().fill(pd).tf(R(rot, x, y)), "pink", sh=True, bbox=(x - 10, y - 10, x + 10, y + 10), gloss=False)
    # Five notched sakura petals unified cleanly
    sh = Shape()
    for i in range(5):
        a = i * 72
        sh = sh + Shape().fill(notched_petal_d(64, 64, 25, 19, 24.5, notch=7.2)).tf(R(a, 64, 64))
    P(g, sh, "pink", sh=True, bbox=(12, 12, 116, 116), gloss=True, crown=0.65)
    # Inner deeper rose blush & radial creases
    P(g, circ(64, 64, 10.5), "rose", sh=False, bbox=(53, 53, 75, 75), gloss=True)
    for i in range(5):
        a = math.radians(i * 72 - 90)
        I(g, f"M {f(64 + 11.2 * math.cos(a))} {f(64 + 11.2 * math.sin(a))} L {f(64 + 34 * math.cos(a))} {f(64 + 34 * math.sin(a))}", "#DE3885", w=1.8, op=0.48)
        a2 = a + 0.36
        I(g, f"M {f(64 + 7 * math.cos(a2))} {f(64 + 7 * math.sin(a2))} L {f(64 + 16 * math.cos(a2))} {f(64 + 16 * math.sin(a2))}", "#9C1E63", w=1.6, op=0.8)
        I(g, Shape().disc(64 + 17 * math.cos(a2), 64 + 17 * math.sin(a2), 2.4), "#FFE03D")
    I(g, Shape().disc(64, 64, 4.2), "#FF94C8", op=0.7)


@sym("1f4ae", "white flower: a flat pearl-white five-petal flower with a periwinkle hem, faint petal creases and a yellow centre")
def _(g):
    sh = petals(64, 64, 5, 28, 21.5, 28)
    P(g, sh, "white_petal", hem=True, bbox=(8, 8, 120, 120), gloss=False, crown=0.55)
    # Soft tapered inner petal folds + gentle shadow clefts between petals
    for i in range(5):
        a = math.radians(i * 72 - 90)
        I(g, f"M {f(64 + 10 * math.cos(a))} {f(64 + 10 * math.sin(a))} L {f(64 + 27 * math.cos(a))} {f(64 + 27 * math.sin(a))}", "#B89AC4", w=1.8, op=0.45)
        ac = math.radians(i * 72 - 54)
        I(g, f"M {f(64 + 10 * math.cos(ac))} {f(64 + 10 * math.sin(ac))} L {f(64 + 24 * math.cos(ac))} {f(64 + 24 * math.sin(ac))}", "#AD84BC", w=2.0, op=0.35)
    soft(g, circ(64, 65.5, 13.5), "#AD6FA3", 0.32, 2.0)
    P(g, circ(64, 64, 11.5), "yellow", sh=True, bbox=(52, 52, 76, 76), gloss=True, crown=0.7, shadow=None)


def lotus_crease(g, tip):
    """Centre crease up an upright lotus petal whose base is at (64, 98)."""
    I(g, taper(64, 88, 64, tip + 12, 2.0), "#A3245F", op=0.38)


@sym("1fab7", "lotus: a pink lotus with layered pointed, finely creased petals in light and deep pink fanning up from a veined green round lily pad on blue water")
def _(g):
    # Clean, tight water ripple well inside safe zone
    P(g, ell(64, 109, 51, 8.5), "blue", sh=False, bbox=(13, 100, 115, 118), gloss=False, crown=0.35)
    I(g, "M 24 111 Q 64 116 104 111", "#BDEEFF", w=1.8, op=0.55)
    # Crisp green lily pad with classic side V-notch
    pad_d = (
        "M 64 90 C 85 90 102 93.6 107 98.6 Q 109 100.9 105.6 101 L 92 102 L 103.4 104.8 Q 107 105.9 103.8 107.4 "
        "C 96 111.4 82 114 64 114 C 38 114 20 109 20 102 C 20 95 38 90 64 90 Z"
    )
    P(g, pad_d, "green", sh=True, bbox=(20, 90, 108, 114), gloss=False, crown=0.5)
    I(g, " ".join(taper(*v) for v in ((52, 98, 26, 101.6, 2), (54, 99, 34, 108.4, 2), (61, 99, 55, 111.6, 2), (69, 99, 76, 111.2, 2), (76, 98, 95, 107.4, 2))), "#0D696B", op=0.5)
    # Outer low flanking lotus petals (deep pink)
    for a, ln, w in ((-64, 52, 16), (64, 52, 16)):
        g.xf = R(a, 64, 96)
        P(g, blade_d(64, 98, 64, 101 - ln, w * 0.68, tip=0.6), "rose", sh=True, bbox=(44, 98 - ln, 84, 98), gloss=False, crown=0.55)
        lotus_crease(g, 101 - ln)
        g.xf = None
    # Mid-layer blush-pink petals (saturated enough to read crisply on #FFFFFF!)
    for a, ln, w in ((-38, 66, 18.5), (38, 66, 18.5)):
        g.xf = R(a, 64, 96)
        P(g, blade_d(64, 98, 64, 101 - ln, w * 0.68, tip=0.6), RAMP_LOTUS_BLUSH, sh=True, bbox=(42, 98 - ln, 86, 98), gloss=False, crown=0.6)
        lotus_crease(g, 101 - ln)
        g.xf = None
    # Inner front flanking petals (rich pink, taller & smoothly cupped)
    for a, ln, w in ((-18, 70, 16), (18, 70, 16)):
        g.xf = R(a, 64, 96)
        P(g, blade_d(64, 98, 64, 101 - ln, w * 0.68, tip=0.6), "pink", sh=True, bbox=(46, 98 - ln, 82, 98), gloss=True, crown=0.65)
        lotus_crease(g, 101 - ln)
        g.xf = None
    # Tall plump central lotus petal reaching y=20
    P(g, blade_d(64, 98, 64, 22, 13.5, tip=0.6), "pink", sh=True, bbox=(46, 20, 82, 98), gloss=True, crown=0.65)
    lotus_crease(g, 22)
    I(g, taper(59.6, 84, 60.2, 58, 1.7, 0.5) + " " + taper(68.4, 84, 67.8, 58, 1.7, -0.5), "#A3245F", op=0.38)
    # Front base cup petal tying the lotus onto the pad
    P(g, "M 42 92 Q 64 106 86 92 Q 64 82 42 92 Z", "rose", sh=False, bbox=(42, 82, 86, 104), gloss=False)


@sym("1f3f5", "rosette: an orange-yellow ruffled rosette of two rings of rounded, creased petals around a yellow spiral centre, on a ring of green sepals")
def _(g):
    P(g, petals(64, 64, 12, 44, 8, 16, 15), "green", sh=True, bbox=(8, 8, 120, 120), gloss=False)
    P(g, petals(64, 64, 10, 30, 14, 22), "orange", sh=True, bbox=(14, 14, 114, 114), gloss=False, crown=0.6)
    I(g, " ".join(polar_taper(64, 64, k * 36 + a, 25, r1, 2.2, 0, a * 0.2) for k in range(10) for a, r1 in ((0, 46), (-7, 42), (7, 42))), "#A8321C", op=0.45)
    P(g, petals(64, 64, 10, 18, 9, 14, 18), RAMP_ROSETTE_GOLD, sh=True, bbox=(30, 30, 98, 98), gloss=False, crown=0.55)
    I(g, " ".join(polar_taper(64, 64, k * 36 + 18, 12, 27, 2.2) for k in range(10)), "#C96F10", op=0.55)
    P(g, circ(64, 64, 12.5), "yellow", sh=True, bbox=(51, 51, 77, 77), gloss=False, crown=0.6)
    # Smooth continuous Archimedean spiral (28 finely sampled points, zero straight segments)
    pts = []
    for k in range(28):
        t = k * 0.34
        r_ = 0.75 + t * 1.08
        pts.append((64 + r_ * math.cos(t), 64 + r_ * math.sin(t)))
    I(g, catmull(pts), "#D97B18", w=2.0, op=0.82)


@sym("1f339", "rose: a red rose bloom with layered rolled inner petals and overlapping outer petals with curved creases, on a green stem with thorns and two leaves")
def _(g):
    for s, y in ((-1, 91), (1, 108)):
        P(g, rpoly([(64, y - 1), (64 + s * 9.5, y + 2.6), (64, y + 7)], 1.1), "green", sh=False, flat=True)
    stem(g, "M 64 72 C 66 90 62 106 64 120", 6)
    leaf(g, 64, 98, 94, 84, 9.5)
    leaf(g, 64, 106, 34, 93, 8.5)
    # Green calyx sepals cradling the bloom
    P(g, "M 64 78 C 50 78 36 82 28 73 C 38 72 48 67 64 68 C 80 67 90 72 100 73 C 92 82 78 78 64 78 Z", "green", sh=True, bbox=(28, 66, 100, 82), gloss=False)
    P(g, "M 56 72 C 58 84 62 88 64 88 C 66 88 70 84 72 72 Z", "leaf", flat=True)
    # Outer cupped petals
    P(g, "M 32 34 C 30 14 52 8 64 14 C 76 8 98 14 96 34 C 94 56 78 68 64 68 C 50 68 34 56 32 34 Z", "red", sh=True, bbox=(30, 8, 98, 68), gloss=False, crown=0.6)
    P(g, "M 20 46 C 18 26 36 18 52 28 C 78 36 78 66 50 74 C 34 76 22 64 20 46 Z", "red", sh=True, bbox=(18, 18, 62, 76), gloss=True, crown=0.65)
    P(g, "M 108 46 C 110 26 92 18 76 28 C 60 36 60 66 78 74 C 94 76 106 64 108 46 Z", "red", sh=True, bbox=(66, 18, 110, 76), gloss=False, crown=0.55)
    P(g, "M 28 46 C 32 72 48 80 64 80 C 80 80 96 72 100 46 C 88 57 76 58.4 64 58.4 C 52 58.4 40 57 28 46 Z", "red", sh=True, bbox=(28, 46, 100, 80), gloss=True, crown=0.65)
    I(g, " ".join(taper(*v) for v in (
        (31, 66, 23.6, 42, 2.4, 0.9), (46, 71, 37, 60, 2.0, 1), (97, 66, 104.4, 42, 2.4, -0.9), (82, 71, 91, 60, 2.0, -1),
        (56, 75, 51.6, 63.6, 2.0, 0.8), (72, 75, 76.4, 63.6, 2.0, -0.8),
    )), "#7A0D38", op=0.5)
    # Sculpted rolled inner rosebud petals in rich cohesive crimson-red (no bubblegum pink core)
    bud_d = ell(64, 38, 24, 21)
    P(g, bud_d, "red", sh=True, bbox=(40, 17, 88, 59), gloss=False, crown=0.58)
    pts = []
    for k in range(57):
        t = math.pi * 0.1 * k
        r_ = 2.0 + 0.95 * t
        pts.append((64 + r_ * math.cos(t), 38 + r_ * 0.84 * math.sin(t)))
    I(g, catmull(pts), "#7A0D38", w=3.2, op=0.72, clip=bud_d)


@sym("1f940", "wilted flower: a drooping dark-red rose bowing downward on a bent swan-neck stem with drooping leaves and falling petals")
def _(g):
    # Bent swan-neck stem rising from right-bottom, arching over at top (68, 22), drooping down-left to (40, 48)
    L(g, "M 78 118 C 82 80 86 24 62 20 C 46 18 40 34 40 48", 6.2, RAMP_WILTED_STEM, sh=True, flat=False)
    # Two limp drooping leaves hanging downward along the stem
    P(g, "M 80 76 Q 106 78 108 104 Q 90 98 80 76 Z", RAMP_WILTED_STEM, sh=True, bbox=(80, 74, 108, 106), gloss=False)
    I(g, "M 82 78 Q 96 86 104 99", "#2B4223", w=1.6, op=0.45)
    P(g, "M 78 52 Q 100 50 104 72 Q 88 68 78 52 Z", RAMP_WILTED_STEM, sh=True, bbox=(78, 48, 104, 74), gloss=False)
    I(g, "M 80 54 Q 92 58 100 68", "#2B4223", w=1.5, op=0.45)
    # Two delicate curved teardrop falling petals fluttering below the drooping head
    for x, y, rot in ((36, 96, -24), (54, 112, 18)):
        pd = f"M {f(x)} {f(y - 7)} C {f(x + 7)} {f(y - 2)} {f(x + 6)} {f(y + 7)} {f(x)} {f(y + 7)} C {f(x - 6)} {f(y + 7)} {f(x - 7)} {f(y - 2)} {f(x)} {f(y - 7)} Z"
        P(g, Shape().fill(pd).tf(R(rot, x, y)), RAMP_WILTED_RED, sh=True, bbox=(x - 9, y - 9, x + 9, y + 9), gloss=False)
    # Drooping rose head hanging face-down-left from the swan neck (40, 48)
    g.xf = R(156, 40, 50)
    # Wilted calyx sepals hugging the inverted base
    P(g, "M 40 54 C 30 54 22 57 18 50 C 26 49 32 45 40 46 C 48 45 54 49 62 50 C 58 57 50 54 40 54 Z", RAMP_WILTED_STEM, sh=True, bbox=(18, 45, 62, 57), gloss=False)
    # Sculpted drooping dusky-crimson rose petals
    P(g, "M 18 32 C 16 14 30 8 40 12 C 50 8 64 14 62 32 C 60 48 50 54 40 54 C 30 54 20 48 18 32 Z", RAMP_WILTED_RED, sh=True, bbox=(16, 8, 64, 54), gloss=False, crown=0.55)
    P(g, "M 14 38 C 14 22 24 16 34 24 C 40 30 40 50 32 54 C 22 55 14 47 14 38 Z", RAMP_WILTED_RED, sh=True, bbox=(14, 16, 40, 55), gloss=False, crown=0.6)
    P(g, "M 66 38 C 66 22 56 16 46 24 C 40 30 40 50 48 54 C 58 55 66 47 66 38 Z", RAMP_WILTED_RED, sh=True, bbox=(40, 16, 66, 55), gloss=False, crown=0.5)
    P(g, "M 20 34 C 24 50 32 54 40 54 C 48 54 56 50 60 34 C 52 42 46 44 40 44 C 34 44 28 42 20 34 Z", RAMP_WILTED_RED, sh=True, bbox=(20, 34, 60, 54), gloss=False, crown=0.55)
    # Soft inner folded bud petals (no crude C-arcs)
    P(g, ell(40, 27, 14, 12), RAMP_WILTED_RED, sh=True, bbox=(26, 15, 54, 39), gloss=False, crown=0.5)
    P(g, "M 29 26 C 31 18 46 17 50 24 C 46 29 36 30 31 32 C 29 30 28 28 29 26 Z", RAMP_WILTED_RED, sh=True, bbox=(28, 17, 50, 33), gloss=False)
    g.xf = None


@sym("1f33a", "hibiscus: a red five-petal hibiscus with fanned petal veins, a pink throat, a long yellow-tipped stamen column and a cluster of orange pollen dots, with two green leaves")
def _(g):
    blade(g, 58, 84, 17, 109, 15)
    blade(g, 70, 84, 111, 109, 15)
    P(g, petals(64, 56, 5, 24, 20, 25, -18), "red", sh=True, bbox=(10, 6, 118, 106), gloss=True, crown=0.7)
    I(g, " ".join(polar_taper(64, 56, k * 72 - 18 + a, 22, r1, 2.6, a * 0.03, a * 0.35) for k in range(5) for a, r1 in ((-20, 36), (0, 42), (20, 36))), "#8E1240", op=0.45)
    P(g, petals(64, 56, 5, 11, 9, 15, -18), "rose", sh=False, bbox=(42, 26, 86, 72), flat=True)
    L(g, "M 64 56 C 78 48 87 36 91 22", 5.4, "yellow", sh=True, flat=False)
    for x, y in ((91, 20), (85, 20), (97, 24), (89, 27)):
        P(g, circ(x, y, 3.6), "orange", sh=False, flat=True)


@sym("1f33b", "sunflower: a big yellow sunflower with a ring of long creased petals and a brown seed-patterned centre, on a green stem with two large leaves")
def _(g):
    stem(g, "M 64 84 C 66 100 62 112 64 124", 7)
    blade(g, 62, 114, 103, 95, 10.5)
    blade(g, 66, 108, 25, 91, 10.5)
    P(g, petals(64, 52, 18, 34, 7, 14), "yellow", sh=True, bbox=(8, -4, 120, 108), gloss=True, crown=0.7)
    P(g, petals(64, 52, 18, 30, 6.4, 12, 10), "gold", sh=False, bbox=(10, 0, 118, 104), flat=True)
    I(g, " ".join(polar_taper(64, 52, k * 20 + 10, 21, 35 + k % 3, 2.4) for k in range(18)), "#C96F10", op=0.55)
    P(g, circ(64, 52, 22), "brown", sh=True, bbox=(42, 30, 86, 74), gloss=True, crown=0.6)
    for k in range(35):
        t = k * 2.4
        r_ = 3.2 * math.sqrt(k + 1)
        I(g, Shape().disc(64 + r_ * math.cos(t), 52 + r_ * math.sin(t), 1.5), "#F2BE8A", op=0.7)


@sym("1f33c", "blossom: a yellow daisy-like blossom of eight rounded, creased petals around an orange centre, on a short green stem")
def _(g):
    stem(g, "M 64 74 C 66 94 62 108 64 120", 6)
    blade(g, 61, 116, 34, 103, 7.5)
    blade(g, 65, 108, 99, 93, 10)
    # Warm gold-yellow petals without harsh edge-bleaching white glare
    P(g, petals(64, 50, 8, 28, 12.5, 20), "yellow", sh=True, bbox=(16, 2, 112, 98), gloss=False, crown=0.58)
    I(g, " ".join(polar_taper(64, 50, k * 45 + a, 15, r1, 2.4, 0, a * 0.1) for k in range(8) for a, r1 in ((-13, 28), (0, 35), (13, 28))), "#D97B18", op=0.55)
    # Soft warm-orange center with subtle textured pollen dots (no stark bullseye ring)
    P(g, circ(64, 50, 15.5), "orange", sh=True, bbox=(48, 34, 80, 66), gloss=True, crown=0.65)
    for k in range(8):
        a = math.radians(k * 45 + 15)
        I(g, Shape().disc(64 + 7.5 * math.cos(a), 50 + 7.5 * math.sin(a), 1.6), "#FFD56B", op=0.65)


def _strap_d(x0, y0, x1, y1, w, cut=0.955):
    """leaf_d() with its tip rounded off: both edges stop at `cut` and meet in a small nose."""
    dx, dy = x1 - x0, y1 - y0
    ln = math.hypot(dx, dy)
    ends = []
    for s in (1, -1):
        qx, qy = (x0 + x1) / 2 - s * dy / ln * w, (y0 + y1) / 2 + s * dx / ln * w
        cx, cy = x0 + (qx - x0) * cut, y0 + (qy - y0) * cut
        tx, ty = qx + (x1 - qx) * cut, qy + (y1 - qy) * cut
        ends.append((cx, cy, cx + (tx - cx) * cut, cy + (ty - cy) * cut, tx, ty))
    (ax, ay, bx, by, ex, ey), (hx, hy, jx, jy, kx, ky) = ends
    return f"M {f(x0)} {f(y0)} Q {f(ax)} {f(ay)} {f(bx)} {f(by)} C {f(ex)} {f(ey)} {f(kx)} {f(ky)} {f(jx)} {f(jy)} Q {f(hx)} {f(hy)} {f(x0)} {f(y0)} Z"


@sym("1f337", "tulip: a red tulip with a cup of three overlapping, finely creased petals on a green stem with two long arching parallel-veined green leaves")
def _(g):
    L(g, "M 64 64 V 120", 6, "green", sh=True, flat=False)
    P(g, _strap_d(64, 118, 15, 56, 14), "leaf", sh=True, bbox=(10, 54, 70, 120), gloss=False)
    P(g, _strap_d(64, 118, 113, 62, 14), "leaf", sh=True, bbox=(60, 60, 118, 120), gloss=False)
    for tx, ty in ((15, 56), (113, 62)):
        s = -1 if tx < 64 else 1
        for k in (-1, 1):
            # the leaf_d() edge curve at 0.45 of its bow, without its two ends
            qx, qy = (64 + tx) / 2 + k * 6.3 * 0.76, (118 + ty) / 2 + k * 6.3 * 0.65 * s
            pts = [tuple((1 - t) ** 2 * a + 2 * t * (1 - t) * q + t * t * b for a, q, b in ((64, qx, tx), (118, qy, ty))) for t in (0.2, 0.35, 0.5, 0.65, 0.8)]
            I(g, smooth_d(pts), "#0D696B", w=1.7, op=0.4)
    cup = "M 36 31 C 31 27 29.5 31 30 36 C 31.5 62 46 74 64 74 C 82 74 96.5 62 98 36 C 98.5 31 97 27 92 31 L 82 40 L 68.5 20 Q 64 13 59.5 20 L 46 40 Z"
    P(g, cup, "red", bbox=(30, 14, 98, 74), gloss=False, crown=0.62)
    # Center petal with saturated rose-pink highlight so pointed apex reads crisply on #FFFFFF
    P(g, "M 59.5 20 C 49 36 48 58 64 74 C 80 58 79 36 68.5 20 Q 64 13 59.5 20 Z", RAMP_TULIP_CENTER, sh=False, flat=False, bbox=(48, 14, 80, 74), gloss=False, crown=0.55)
    I(g, " ".join(taper(*v) for v in ((64, 69, 64, 33, 2.4), (60.4, 65, 57.6, 41, 2, 1.4), (67.6, 65, 70.4, 41, 2, -1.4))), "#94123D", op=0.42)
    I(g, " ".join(taper(*v) for v in ((50, 67, 38, 42, 2.4, 2.4), (78, 67, 90, 42, 2.4, -2.4))), "#8E1240", op=0.42)


@sym("1fabb", "hyacinth: a purple hyacinth spike packed with tapered tiers of bell-shaped florets in violet and lilac, rising on a green stem with two cupped strap leaves")
def _(g):
    L(g, "M 64 116 V 44", 8.0, "green", sh=True, flat=False)
    blade(g, 63, 116, 20, 66, 10.5, "green")
    blade(g, 65, 116, 108, 68, 10.5, "leaf")
    # closes the gaps between the florets; stays inside their outline
    P(g, "M 64 22 C 71 25 75 33 77 44 C 78 56 77 64 74 71 C 72 76 56 76 54 71 C 50 64 48 58 49 46 C 51 34 57 25 64 22 Z", "purple", sh=True, bbox=(44, -30, 84, 60), gloss=False)
    for k, (x, y, r_) in enumerate((
        (64, 17, 9.5), (52, 28, 11), (76, 29, 11), (63, 40, 12), (46, 47, 12.5), (81, 48, 12.5),
        (64, 59, 13), (47, 68, 13), (81, 69, 13), (64, 80, 13),
    )):
        d = rpoly(star_pts(x, y, r_ * 1.12, r_ * 0.66, 6, -90 + k * 17), 2.0)
        P(g, d, "purple" if k % 3 else RAMP_HYACINTH_LILAC, sh=True, bbox=(x - r_, y - r_, x + r_, y + r_), gloss=False, crown=0.55)
        I(g, Shape().disc(x, y, r_ * 0.3), "#4C1E99", op=0.8)
        I(g, Shape().disc(x, y, r_ * 0.13), "#F6E8FF")


@sym("1f331", "seedling: two bright green veined leaves unfurling from a short stem sprouting out of a small brown soil mound")
def _(g):
    # Back matte earthy soil mound (gloss=False!)
    P(g, ell(64, 108, 40, 11), RAMP_SOIL, sh=True, bbox=(24, 97, 104, 119), gloss=False, crown=0.45)
    # Organic gently curved stem rising cleanly into the V-fork (stops at y=63, never poking above leaves)
    L(g, "M 64 108 Q 63 88 64 68", 6.6, "green", sh=True, flat=False)
    # Front soil collar lip overlapping the bottom of the stem so it emerges OUT of the dirt
    collar = "M 32 108 L 60 105.4 Q 63.6 108.4 67.6 105.4 L 96 108 Q 92 118 64 119 Q 36 118 32 108 Z"
    P(g, collar, RAMP_SOIL, sh=False, bbox=(24, 97, 104, 119), gloss=False, crown=0.45)
    # Subtle earthy soil crumbs
    for cx_, cy_, r_ in ((44, 111, 2.2), (76, 112, 2.5), (56, 107, 1.8), (85, 109, 1.7)):
        I(g, Shape().disc(cx_, cy_, r_), "#4A2618", op=0.38)
    # Left leaf and right leaf both rooted cleanly at the V-fork (64, 64) without stabbing across the stem
    ld1 = blade_d(66, 68, 21, 41, 14.5)
    ld2 = blade_d(62, 67, 107, 27, 17)
    P(g, ld1, "leaf", sh=True, bbox=(14, 28, 70, 74), gloss=True, crown=0.65)
    I(g, "M 62 65 Q 45 55 28 45", "#0D696B", w=1.8, op=0.42, clip=ld1)
    I(g, side_veins(66.2, 67.6, 21.2, 40.6, 14.5, (0.34, 0.58)), "#0D696B", op=0.38, clip=ld1)
    P(g, ld2, "lime", sh=True, bbox=(58, 18, 114, 72), gloss=True, crown=0.65)
    I(g, "M 66 64 Q 84 47 100 33", "#0D696B", w=1.8, op=0.42, clip=ld2)
    I(g, side_veins(62.6, 66.6, 106.6, 26.6, 17, (0.34, 0.58)), "#0D696B", op=0.38, clip=ld2)


@sym("1fab4", "potted plant: a terracotta pot with a darker rim holding a bushy green plant with clearly spaced rounded leaves of two greens, each with a midrib")
def _(g):
    # Cleanly spaced fan of distinct leaf blades (no tight double-notched outer pairs)
    for rot, ln, w, rmp in (
        (-54, 46, 12, "green"),
        (54, 46, 12, "green"),
        (-28, 52, 13, "leaf"),
        (28, 52, 13, "leaf"),
        (0, 56, 13.5, "lime"),
        (-40, 36, 11, "lime"),
        (40, 36, 11, "lime"),
    ):
        g.xf = R(rot, 64, 74)
        P(g, blade_d(64, 76, 64, 76 - ln, w * 0.66), rmp, sh=True, bbox=(46, 16, 82, 74), gloss=True, crown=0.65)
        I(g, taper(64, 72, 64, 76 - ln * 0.84, 2.4), "#0D696B", op=0.45)
        g.xf = None
    # Subtle dark soil crescent tucked behind the pot rim
    P(g, ell(64, 73, 33, 5.5), RAMP_SOIL, sh=False, bbox=(31, 67, 97, 79), gloss=False)
    # Terracotta pot body
    pot_d = "M 32 82 H 96 L 89 116 Q 87 120 82 120 H 46 Q 41 120 39 116 Z"
    P(g, pot_d, "orange", bbox=(32, 82, 96, 120), gloss=True, crown=0.6)
    # Soft cast shadow directly beneath the rim overhang onto upper pot body
    soft(g, rr(30, 84, 68, 6, 3), "#8A1D32", 0.34, 1.8, clip=pot_d)
    # Pot rim
    P(g, rr(26, 72, 76, 14, 6), "orange", sh=True, bbox=(26, 72, 102, 86), gloss=True, crown=0.65)


@sym("1f332", "evergreen tree: a tall dark-green conifer made of four stacked tiers of drooping triangular boughs with needle strokes, on a short brown trunk")
def _(g):
    # Extend trunk solidly behind the bottom foliage tier (y=88..120) so ZERO gap appears
    trunk_d = rr(55, 88, 18, 32, 3.5)
    P(g, trunk_d, "wood", sh=True, bbox=(55, 88, 73, 120), gloss=False)
    soft(g, rr(52, 94, 24, 10, 3), "#3D1F14", 0.42, 2.2, clip=trunk_d)
    for y, w in ((98, 86), (76, 70), (54, 54), (32, 38)):
        tier = rpoly([(64, y - 34), (64 + w / 2, y), (64 - w / 2, y)], 6)
        P(g, tier, "green", sh=True, gloss=True, bbox=(64 - w / 2, y - 34, 64 + w / 2, y))
        n = {86: 6, 70: 5, 54: 4, 38: 3}[w]
        d = []
        for k in range(n):
            q = (k / (n - 1) - 0.5) * (0.52 if w == 38 else 0.64)
            d.append(taper(64 + q * w, y, 64 + q * w * 0.72, y - 8.4 - (k % 3) * 2.2, 2.6, q))
        I(g, " ".join(d), "#0D696B", op=0.42, clip=tier)


@sym("1f333", "deciduous tree: a round bushy green canopy of overlapping, softly shaded puffs, on a thick brown trunk with bark lines")
def _(g):
    # Rounded bottom trunk corners for Sillymoji softness
    P(g, rpoly([(55, 120), (58, 78), (70, 78), (73, 120)], 3.2), "wood", sh=True, bbox=(55, 78, 73, 120), gloss=False)
    sh_ = Shape().disc(40, 62, 24).disc(64, 40, 28).disc(90, 62, 24).disc(64, 70, 28).disc(48, 44, 20).disc(82, 42, 20)
    P(g, sh_, "green", sh=True, bbox=(14, 8, 116, 98), gloss=True, crown=0.68)
    I(g, " ".join(taper(*v) for v in ((60.6, 117, 61.2, 102, 2.4), (66.4, 112, 65.8, 100, 2.2))), "#6E3A26", op=0.6)
    # lobes sit just inside circles of sh_ and share its light; each shadow leans to the canopy centre, so none shows along the outline
    for x, y, r_, dx, dy in ((40, 62, 24, 1.4, -1.8), (90, 62, 24, -1.4, -1.8), (64, 70, 28, 0, -2.4)):
        soft(g, circ(x + dx, y + dy, r_ - 0.6), "#0D696B", 0.36, 1.4, clip=circ(x + dx * 3, y + dy * 3, r_ - 2.9))
        P(g, circ(x, y, r_ - 0.5), "green", sh=False, bbox=(14, 8, 116, 98), gloss=True, crown=0.68)


def _frond_d(p0, p1, p2, hw=10.5, n=12):
    """Drooping palm frond along a quadratic: smooth upper edge, leaflet scallops below, round end."""
    up, down = [], []
    for i in range(n + 1):
        t = i / n
        x, y = ((1 - t) ** 2 * p0[q] + 2 * (1 - t) * t * p1[q] + t * t * p2[q] for q in (0, 1))
        dx, dy = ((1 - t) * (p1[q] - p0[q]) + t * (p2[q] - p1[q]) for q in (0, 1))
        ln = math.hypot(dx, dy) or 1.0
        nx, ny = dy / ln, -dx / ln
        if ny > 0 or (abs(ny) < 1e-6 and nx > 0):
            nx, ny = -nx, -ny
        w = hw * max(0.28, math.sin(math.pi * (0.12 + 0.82 * t)))
        tooth = 1.12 if i % 3 == 2 else 0.86
        up.append((x + nx * w * 0.62, y + ny * w * 0.62))
        down.append((x - nx * w * tooth, y - ny * w * tooth))
    return smooth_d(up + down[::-1], closed=True)


@sym("1f334", "palm tree: a curved brown palm trunk with clipped ring marks topped by a crown of long green arching fronds and three brown coconuts")
def _(g):
    P(g, ell(56, 114, 34, 7), "sand", sh=True)
    trunk_d = "M 43 114 C 52 92 60 70 62 44 L 64 39 H 74 L 76 44 C 76 74 68 98 61 115 Q 52 120 43 114 Z"
    P(g, trunk_d, "wood", sh=True, bbox=(43, 44, 76, 118), gloss=False, crown=0.55)
    for y in (68, 82, 96, 108):
        I(g, f"M 38 {y - 1} Q 62 {y + 5} 84 {y - 4}", "#6E3A26", w=2.6, op=0.6, clip=trunk_d)
    for ctrl, tip, ramp in (
        ((48, 6), (30, 16), "green"), ((88, 4), (106, 18), "green"),
        ((40, 30), (14, 68), "green"), ((100, 30), (114, 70), "green"),
        ((34, 14), (11, 38), "leaf"), ((102, 12), (118, 40), "leaf"),
        ((66, 14), (56, 10), "leaf"),
    ):
        d = _frond_d((69, 42), ctrl, tip)
        P(g, d, ramp, sh=True, bbox=(10, 8, 120, 80), gloss=False, crown=0.5)
        I(g, f"M 69 42 Q {ctrl[0]} {ctrl[1]} {f(69 + (tip[0] - 69) * 0.9)} {f(tip[1] - (tip[1] - ctrl[1]) * 0.12)}", "#0D696B", w=1.8, op=0.5, clip=d)
    for x, y in ((61, 49), (77, 49), (69, 53)):
        P(g, circ(x, y, 7.4), "brown", sh=True, bbox=(x - 8, y - 8, x + 8, y + 8), gloss=False, crown=0.6)


@sym("1f335", "cactus: a green saguaro cactus with two upturned arms, vertical ribs, small spines, a pink flower on top and a small sandy mound at its base")
def _(g):
    P(g, ell(64, 116, 40, 8), "sand", sh=True)
    sh_ = Shape().fill(rr(50, 14, 28, 104, 14)).stroke("M 25 56 V 69 C 25 79 31 85 42 85 H 60", 14).stroke("M 103 44 V 55 C 103 65 97 71 86 71 H 70", 14)
    P(g, sh_, "green", sh=True, bbox=(18, 14, 110, 118), gloss=True, crown=0.7)
    for x in (58, 64, 70):
        I(g, f"M {x} 20 V 112", "#0D696B", w=1.6, op=0.4)
    for x, y in ((54, 34), (68, 46), (54, 60), (68, 82), (58, 101), (20, 65), (99, 51)):
        I(g, f"M {x} {y} l 4 -3 M {x + 3} {y + 9} l 4 -3", "#F4FFD0", w=2.0, op=0.9)
    P(g, petals(64, 14, 6, 6, 4, 7), "pink", sh=False, bbox=(54, 2, 74, 24), flat=True)
    P(g, circ(64, 14, 3), "yellow", sh=False, flat=True)


RAMP_RICE_LIGHT = dict(highlight="#FFF3B8", core="#FFDC62", falloff="#F2B02E", deep="#B87414", bounce="#FFE08A")
RAMP_STRAW = dict(highlight="#FBE6A6", core="#EDC468", falloff="#D09A44", deep="#8E5A22", bounce="#F0B070")
RAMP_RICE_DARK = dict(highlight="#FFD470", core="#F0A92E", falloff="#D9821E", deep="#8E4E12", bounce="#FFC25A")


def rice_ear(g, pts, n=6, size=1.0):
    """Drooping panicle along the cubic pts: drop-shaped grains in two rows, the shaded row behind."""
    rows = [Shape(), Shape()]
    for i in range(n):
        t = 0.06 + 0.86 * i / (n - 1)
        (x0, y0), (x, y), (x1, y1) = bez(*pts, t - 0.04), bez(*pts, t), bez(*pts, min(1, t + 0.04))
        ang = math.degrees(math.atan2(y1 - y0, x1 - x0))
        k = size * (0.94 if i == 0 else 1.08 - 0.05 * i)
        d = (f"M {f(-1.5 * k)} 0 C {f(1.6 * k)} {f(-5 * k)} {f(8.6 * k)} {f(-4.6 * k)} {f(12.2 * k)} {f(-0.8 * k)} C {f(12.9 * k)} 0 {f(12.9 * k)} {f(0.6 * k)} {f(12.2 * k)} {f(1 * k)} "
             f"C {f(8.6 * k)} {f(4.6 * k)} {f(1.6 * k)} {f(5 * k)} {f(-1.5 * k)} 0 Z")
        for j, side in enumerate((1, -1)):
            rows[j] = rows[j] + Shape().fill(d).tf(mm(T(x, y), R(ang + side * 31, 0, 0)))
    xs, ys = zip(*(bez(*pts, i / 8) for i in range(9)))
    bb = (min(xs) - 8, min(ys) - 8, max(xs) + 8, max(ys) + 8)
    P(g, rows[0], RAMP_RICE_DARK, sh=True, bbox=bb, crown=0.4)
    P(g, rows[1], RAMP_RICE_LIGHT, sh=True, bbox=bb, crown=0.4)


@sym("1f33e", "sheaf of rice: a compact bundle of thin straw stalks tied with a narrow straw band, its golden ears drooping in a gentle fan, each ear built of plump grains in two rows")
def _(g):
    ears = (((42, 61), (30, 38), (17, 38), (18, 64)), ((86, 61), (98, 38), (111, 38), (110, 64)),
            ((53, 54), (46, 27), (32, 12), (26, 34)), ((75, 54), (82, 27), (96, 12), (102, 34)), ((64, 55), (62, 36), (62, 22), (69, 17)))
    for u in (-0.25, 0.25):
        L(g, f"M {f(64 + u * 27)} 114 Q {f(64 + u * 9)} 98 {f(64 + u * 7)} 84", 5, RAMP_STRAW, sh=True, flat=False)
    for e in ears:
        x = e[0][0]
        u = (x - 64) / 22
        (ax, ay), (bx, by) = bez(*e, 0.06), bez(*e, 0.16)
        L(g, f"M {f(64 + u * 27)} 117 Q {f(64 + u * 9)} 98 {f(64 + u * 7)} 84 Q {f(64 + u * 9)} 76 {f(ax)} {f(ay)} L {f(bx)} {f(by)}", 5, RAMP_STRAW, sh=True, flat=False)
    for e, n in zip(ears, (6, 6, 7, 7, 6)):  # the taller arcs need one more pair, or the stalk shows through
        rice_ear(g, e, n, 1.2)
    P(g, rr(53.4, 81, 21.2, 7, 3), "wood", sh=True, bbox=(53, 81, 75, 88), gloss=False)


@sym("1f33f", "herb: a fresh green herb sprig with a gently curved stem and broad ovate, veined leaves arranged in balanced pairs")
def _(g):
    L(g, "M 30 112 C 46 94 60 74 84 44", 8.5, "green", sh=True, flat=False)
    for x0, y0, x1, y1, hw, rmp in (
        (50, 87, 16, 67, 13.5, "green"),
        (53, 86, 92, 100, 13, "leaf"),
        (68, 65, 34, 34, 14.5, "leaf"),
        (71, 64, 112, 71, 13.5, "lime"),
        (81, 49, 104, 14, 15.5, "lime"),
    ):
        blade(g, x0, y0, x1, y1, hw, rmp, veins=(0.34, 0.58))


CLOVER_VEINS = " ".join(taper(64 + s * 1.7, y0, 64 + s * x1, y1, 1.6, -s * 0.8) for s in (-1, 1) for y0, x1, y1 in ((51, 11, 41), (43, 11, 31)))


@sym("2618", "shamrock: a green three-leaf clover with three heart-shaped, veined leaves meeting seamlessly at the centre and a curved stem")
def _(g):
    # Stem tucked firmly behind the center leaflet junction (y=58..118, zero floating gap!)
    stem_d = ribbon_d(bez_pts((64, 58), (64, 88), (73, 106), (84, 118)), 7.2, 7.2)
    P(g, stem_d, "green")
    soft(g, ell(65, 72, 7, 7), "#0A4A4D", 0.38, 2.0, clip=stem_d)
    P(g, circ(64, 62, 5.2), "leaf", sh=True, bbox=(38, 36, 90, 120), gloss=False)
    # Three heart-shaped leaflets pulled inward (cy=40 around hub 64,62) so pointed bases overlap cleanly at hub
    for a in (-90, 30, 150):
        g.xf = R(a + 90, 64, 62)
        hd = heart_d(64, 41, 22.5)
        P(g, hd, "leaf", sh=True, bbox=(38, 16, 90, 66), gloss=True, crown=0.68)
        I(g, "M 64 60 L 64 38", "#0D696B", w=1.8, op=0.4, clip=hd)
        I(g, CLOVER_VEINS, "#0D696B", op=0.32, clip=hd)
        g.xf = None


@sym("1f340", "a bright green clover with four heart-shaped, veined leaves meeting seamlessly at the centre and a curved stem behind")
def _(g):
    # Stem drawn FIRST strictly behind all four leaflets (zero overlap in front of bottom-right leaf!)
    L(g, "M 64 60 C 64 88 73 106 84 118", 7.2, "green", sh=True, flat=False)
    soft(g, ell(66, 74, 7, 7), "#0A4A4D", 0.38, 2.0)
    P(g, circ(64, 62, 6.4), "leaf", sh=True, bbox=(38, 36, 90, 120), gloss=False)
    # Four heart-shaped leaflets pulled inward so bases overlap seamlessly at (64,62); veins clipped inside each leaf
    for a in (0, 90, 180, 270):
        g.xf = R(a + 45, 64, 62)
        hd = heart_d(64, 41, 21.5)
        P(g, hd, "leaf", sh=True, bbox=(38, 16, 90, 66), gloss=True, crown=0.68)
        I(g, "M 64 59 L 64 38", "#0D696B", w=1.8, op=0.4, clip=hd)
        I(g, CLOVER_VEINS, "#0D696B", op=0.32, clip=hd)
        g.xf = None


@sym("1f341", "maple leaf: a red-orange maple leaf with five pointed lobes and serrated edges, tapered veins and a clean woody stem")
def _(g):
    # Slightly tapering brown woody stem starting cleanly behind leaf base notch (y=90..120)
    P(g, _taper_branch([(64, 120), (64, 106), (64, 90)], 5.6, 3.8), "brown", sh=True, bbox=(60, 88, 68, 120), gloss=False)
    # Leaf blade ending cleanly at base notch (64, 92) — zero awkward pink neck tube!
    pts = [
        (64, 8), (74, 30), (92, 22), (88, 46), (116, 44), (100, 66),
        (112, 78), (84, 80), (86, 96), (64, 91),
        (42, 96), (44, 80), (16, 78), (28, 66), (12, 44),
        (40, 46), (36, 22), (54, 30),
    ]
    leaf_p = rpoly(pts, 2.4)
    P(g, leaf_p, "flame", bbox=(12, 8, 116, 98), gloss=False, crown=0.62)
    # Tapered central & lateral veins connecting cleanly into base notch
    veins = ((64, 95, 64, 22, 3.2), (64, 76, 33, 53, 2.6), (64, 76, 95, 53, 2.6), (64, 60, 43, 35, 2.4), (64, 60, 85, 35, 2.4))
    I(g, " ".join(taper(*v) for v in veins), "#8C113B", op=0.55, clip=leaf_p)


@sym("1f342", "fallen leaf: a golden-brown oak leaf with rounded wavy lobes lying tilted with a smaller orange autumn leaf tucked behind")
def _(g):
    L(g, "M 68 112 L 74 92", 4.6, "brown", sh=True, flat=False)
    od = blade_d(72, 96, 111, 26, 21)
    P(g, od, "orange", sh=True, bbox=(64, 24, 120, 100), gloss=False, crown=0.6)
    I(g, "M 74 92 L 105 37 M 85 73 L 106 68 M 93 59 L 112 52 M 85 73 L 82 52 M 93 59 L 93 38", "#A8431C", w=2.2, op=0.7, clip=od)
    g.xf = mm(T(-9, 3), R(-28, 60, 66))
    # Woody stem emerging seamlessly from behind leaf base
    P(g, _taper_branch([(62, 120), (62, 108), (62, 96)], 5.2, 3.6), "brown", sh=True, bbox=(58, 94, 66, 120), gloss=False)
    # Rounded top oak lobes inside safe zone without flat horizontal chop or harsh white glare
    pts = [
        (61, 9), (71, 17), (68, 28), (82, 30), (80, 42), (94, 48), (86, 60),
        (96, 70), (84, 78), (86, 92), (72, 91), (62, 102), (52, 91), (38, 92),
        (40, 78), (28, 70), (38, 60), (30, 48), (44, 42), (42, 30), (54, 28), (51, 17),
    ]
    oak = smooth_d(pts, closed=True)
    P(g, oak, "wood", sh=True, bbox=(28, 12, 96, 102), gloss=False, crown=0.58)
    I(g, "M 62 102 V 22 M 62 80 L 78 66 M 62 80 L 46 66 M 62 58 L 80 44 M 62 58 L 44 44", "#6E3A26", w=2.1, op=0.6, clip=oak)
    g.xf = None


@sym("1f343", "two green veined leaves blown sideways with continuous sky-periwinkle wind swirls streaming behind them")
def _(g):
    for d, w in (
        ("M 12 44 H 48 C 60 44 60 30 49 30 C 42 30 41 36 45 38", 6.0),
        ("M 11 66 H 70 C 84 66 84 82 72 82 C 65 82 64 76 68 74", 6.4),
        ("M 16 91 H 44 C 55 91 55 103 46 103", 5.8),
    ):
        L(g, d, w, RAMP_WIND, sh=False, flat=True)
    g.xf = R(-22, 86, 38)
    L(g, "M 62 38 L 52 40", 3.6, "green", sh=False, flat=True)
    blade(g, 56, 38, 117, 38, 13.5, veins=(0.34, 0.58), tip=0.65)
    g.xf = mm(T(0, 1.6), R(18, 90, 98))
    L(g, "M 68 98 L 58 100", 3.4, "green", sh=False, flat=True)
    blade(g, 62, 98, 115, 98, 11.5, "lime", veins=(0.34, 0.58), tip=0.65)
    g.xf = None


def _woven_nest(g, with_eggs=False):
    """Organic woven twig nest centered around y=34..112 with optional robin-blue speckled eggs."""
    # Back rim built from layered organic twig puffs (no rigid smooth bowl)
    back_rim = (
        Shape()
        .fill(ell(64, 62, 52, 16))
        .fill(ell(24, 64, 14, 9))
        .fill(ell(104, 64, 14, 9))
        .fill(ell(42, 56, 18, 9))
        .fill(ell(86, 56, 18, 9))
    )
    P(g, back_rim, "brown", sh=True, bbox=(10, 46, 118, 82), gloss=False, crown=0.5)
    # Deep warm umber interior hollow extending cleanly behind front rim (zero gap!)
    hollow = ell(64, 66, 43, 16.5)
    P(g, hollow, RAMP_NEST_HOLLOW, sh=False, bbox=(21, 49, 107, 83), gloss=False)
    # Natural curved straw/twig lining wrapped smoothly inside hollow
    for dy, col in ((-5, "#9A5B36"), (0, "#B87A4E"), (5, "#6E3A26")):
        I(g, f"M 24 {65 + dy} Q 64 {76 + dy} 104 {65 + dy}", col, w=2.0, op=0.65, clip=hollow)

    if with_eggs:
        # Three charmingly tilted robin-blue eggs nestled inside the hollow
        eggs = [
            (45, 61, -13, 14.5, 18.5, ((-6, -4, 1.5), (0, -9, 1.2), (-3, 5, 1.8), (3, -1, 1.1), (-9, 3, 1.1))),
            (83, 61, 13, 14.5, 18.5, ((5, -6, 1.7), (-1, -10, 1.1), (7, 3, 1.4), (1, 0, 1.2), (3, 8, 1.1))),
            (64, 57, 0, 15.5, 20.0, ((-5, -3, 1.5), (3, -6, 1.2), (-2, 4, 1.8), (6, 2, 1.4), (-8, 6, 1.1), (1, -1, 1.0))),
        ]
        for ex, ey, rot, rx, ry, specks in eggs:
            ed = ell(ex, ey, rx, ry)
            turned = Shape().fill(ed).tf(R(rot, ex, ey))
            if rot:
                # P() would tint the brown hollow with the egg's own blue
                soft(g, turned.tf(T(1, 1.8)), "#241009", 0.4, 1.6, clip=hollow)
                g.sh.append(turned)
            g.xf = R(rot, ex, ey)
            P(g, ed, RAMP_EGG_BLUE, sh=not rot, bbox=(ex - rx, ey - ry, ex + rx, ey + ry), gloss=False, crown=0.65)
            for sx, sy, sr in specks:
                I(g, Shape().disc(ex + sx, ey + sy, sr), "#1D527A", op=0.58, clip=ed)
            g.xf = None

    # Front organic woven twig cradle overlapping egg bases & hollow cleanly (zero transparent sliver!)
    front_body = (
        Shape()
        .fill("M 10 64 C 14 74 36 77 64 77 C 92 77 114 74 118 64 C 118 98 92 112 64 112 C 36 112 10 98 10 64 Z")
        .fill(ell(20, 74, 11, 8))
        .fill(ell(108, 74, 11, 8))
        .fill(ell(34, 96, 16, 9))
        .fill(ell(94, 96, 16, 9))
        .fill(ell(64, 106, 24, 8))
    )
    P(g, front_body, "wood", sh=True, bbox=(10, 62, 118, 114), gloss=False, crown=0.55)
    # Interwoven curved twigs forming rich organic texture across the front & rim lip
    twig_arcs = [
        ("M 12 67 Q 42 84 78 79", "#E6AC74", 3.2),
        ("M 116 67 Q 86 84 50 79", "#784128", 3.2),
        ("M 14 75 Q 58 94 106 76", "#C8834B", 3.0),
        ("M 18 83 Q 64 103 112 81", "#6E3A26", 3.0),
        ("M 24 92 Q 64 112 104 92", "#E6AC74", 2.8),
        ("M 30 98 Q 68 110 98 96", "#5E2E1D", 2.6),
        ("M 18 71 Q 36 79 56 80", "#F2BE8A", 2.4),
        ("M 110 71 Q 92 79 72 80", "#8C4E2E", 2.4),
        ("M 34 85 Q 64 93 94 85", "#F2BE8A", 2.4),
        ("M 40 104 Q 64 112 88 104", "#784128", 2.4),
    ]
    for td, col, tw in twig_arcs:
        I(g, td, col, w=tw, op=0.82)
    # Four subtle natural twig ends tucking softly out around the sides (no bottom vertical peg!)
    for d in ("M 16 66 L 8 60", "M 112 66 L 120 60", "M 22 92 L 14 96", "M 106 92 L 114 96"):
        L(g, d, 3.2, "wood", sh=False, flat=True)


@sym("1fab9", "empty nest: a round woven nest of crossing brown and tan twigs forming an organic shallow bowl with a warm empty hollow")
def _(g):
    _woven_nest(g, with_eggs=False)


@sym("1faba", "nest with eggs: a woven nest of twigs holding three tilted speckled robin-blue eggs nestled behind the front twig rim")
def _(g):
    _woven_nest(g, with_eggs=True)


@sym("1f344", "mushroom: a red dome-capped mushroom with warm cream spots, a gilled underside rim and a thick pale stalk, on a patch of grass with darker blades")
def _(g):
    P(g, ell(64, 112, 44, 8), "green", sh=True, bbox=(20, 104, 108, 120), gloss=False)
    I(g, " ".join(taper(*v) for v in ((33, 114, 30, 109, 2.2), (36, 114.4, 37, 107.8, 2.4), (39, 114.2, 43, 109.4, 2.2), (90, 114.4, 87, 109.4, 2.2), (93, 114.6, 94, 108, 2.4), (96, 114, 99.6, 110, 2.2))), "#0D696B", op=0.5)
    stalk = "M 45 72 C 41 96 45 109 53 111 H 75 C 83 109 87 96 83 72 Z"
    P(g, stalk, "cream", sh=True, bbox=(41, 72, 87, 111), gloss=True, crown=0.6)
    # Soft cast contact shadow from cap underside onto upper stalk
    soft(g, ell(64, 82, 26, 7), "#8A5638", 0.36, 2.2, clip=stalk)
    # Curved cream-sand underside gill rim
    P(g, ell(64, 78, 48, 8), "sand", sh=False, bbox=(16, 70, 112, 86), gloss=False)
    I(g, " ".join(f"M {f(64 + 41 * q)} 74 L {f(64 + 45 * q)} 88" for q in (k / 7.5 for k in range(-6, 7))), "#A8702E", w=1.9, op=0.55, clip=ell(64, 78, 46.5, 6.5))
    # Red dome cap
    cl = "M 10 72 C 10 18 118 18 118 72 C 118 79 106 81 64 81 C 22 81 10 79 10 72 Z"
    P(g, cl, "red", sh=True, bbox=(10, 18, 118, 81), gloss=False, crown=0.68)
    # Warm off-white/cream spots pulled away from top silhouette outline so ZERO light-mode notch!
    spots_list = ((36, 54, 8.8), (66, 43.5, 9.6), (92, 56, 8.6), (62, 65, 6.8), (26, 69, 4.8), (102, 70, 4.8))
    for x, y, r_ in spots_list:
        I(g, ell(x, y + 1.0, r_, r_ * 0.85), "#D96682", op=0.35, clip=cl)
        I(g, ell(x, y, r_, r_ * 0.84), "#FFF4E8", op=0.96, clip=cl)


@sym("1fabe", "leafless tree: a unified organically tapering bare brown tree with flared roots and graceful branching boughs and twigs, with bark lines")
def _(g):
    tree = Shape()
    for pts, w0, w1 in (
        ([(64, 104.5), (63, 88), (64, 68)], 22, 13),
        ([(61, 104), (50, 112), (36, 115)], 12, 7),
        ([(67, 104), (78, 112), (92, 115)], 12, 7),
        ([(62, 76), (46, 62), (32, 52), (18, 34)], 12, 6.4),
        ([(33, 55.4), (24, 58), (15, 57)], 7.4, 6),
        ([(34, 52), (34, 36), (30, 22)], 7.4, 6),
        ([(64, 70), (62, 48), (52, 30), (50, 14)], 13, 6.4),
        ([(60, 40), (68, 27), (70, 14)], 7.4, 6),
        ([(66, 76), (82, 62), (96, 48), (108, 30)], 12, 6.4),
        ([(86, 57), (100, 62), (113, 60)], 7.4, 6),
        ([(88, 55), (88, 38), (92, 22)], 7.4, 6),
    ):
        tree.fill(ribbon_d(pts, w0, w1))
    P(g, tree, "wood", sh=True, bbox=(12, 10, 116, 119), gloss=False, crown=0.58)
    I(g, "M 60 106 Q 59 90 61 74", "#6E3A26", w=2.2, op=0.6)
    I(g, "M 68 102 Q 69 92 67 82", "#6E3A26", w=2.0, op=0.45)
    I(g, " ".join(taper(*v) for v in ((55, 70, 36, 55.6, 2.2, 0.6), (72, 71, 88, 55.6, 2.2, -0.6), (63, 60, 59.8, 42, 2.2, 0.2), (52, 109.4, 41, 113.4, 2, 0.4), (76, 109.4, 87, 113.4, 2, -0.4))), "#6E3A26", op=0.5)
