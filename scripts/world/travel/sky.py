"""Sky & weather (48): moons, sun, stars, clouds, umbrellas, snow, fire, water."""
import math
from objlib import *
from reg import sym

RAMPS["flame"] = dict(highlight="#FFB35C", core="#FF832B", falloff="#FF4545", deep="#C9164B", bounce="#FF6BA6")
BB = (8, 8, 120, 120)


# ----------------------------------------------------------------- moons
def lit_path(k, side):
    """Lit region of a moon of radius 56 at (64,64). k>0 crescent, k<0 gibbous; side 'R' or 'L'."""
    ax = abs(k) * 56
    d = arc(64, 64, 56, -90, 90)
    d += " " + (arc(64, 64, ax, 90, -90, move=False, ry=56) if k >= 0 else arc(64, 64, ax, 90, 270, move=False, ry=56)) + " Z"
    return d


def craters(g, op=0.16):
    for cx, cy, r in ((44, 48, 8), (80, 36, 5.5), (82, 76, 10), (50, 84, 5.5), (64, 62, 4)):
        I(g, ell(cx, cy, r, r * 0.9), "#7A4E94", op=op)


def moon(g, k, side, full=False, none=False):
    P(g, circ(64, 64, 56), "rock", bbox=BB, crown=0.2)
    if full:
        P(g, circ(64, 64, 56), "cream", sh=False, bbox=BB)
    elif not none:
        d = lit_path(k, side)
        sh_ = Shape().fill(d)
        if side == "L":
            sh_ = sh_.tf(S(-1, 1, 64, 0))
        P(g, sh_, "cream", sh=False, bbox=BB)
    craters(g)


for _stem, _k, _side, _nm in (("1f312", 0.5, "R", "waxing crescent"), ("1f313", 0.0, "R", "first quarter"), ("1f314", -0.5, "R", "waxing gibbous"),
                              ("1f316", -0.5, "L", "waning gibbous"), ("1f317", 0.0, "L", "last quarter"), ("1f318", 0.5, "L", "waning crescent")):
    sym(_stem, f"{_nm} moon: a cream-lit {'right' if _side == 'R' else 'left'} side over a violet-slate shadow side with soft craters")(
        (lambda k, s: lambda g: moon(g, k, s))(_k, _side))
sym("1f311", "new moon: a dark violet-slate sphere with faint craters")(lambda g: moon(g, 0, "R", none=True))
sym("1f315", "full moon: a cream-gold sphere with soft craters")(lambda g: moon(g, 0, "R", full=True))


def crescent_d(x0, y0, r0, x1, y1, r1):
    """Circle 0 minus circle 1, traced tip to tip."""
    dx, dy = x1 - x0, y1 - y0
    q = math.hypot(dx, dy)
    m = (r0 * r0 - r1 * r1 + q * q) / (2 * q)
    base = math.degrees(math.atan2(dy, dx))
    a = math.degrees(math.acos(m / r0))
    b = math.degrees(math.acos((q - m) / r1))
    return arc(x0, y0, r0, base + a, base + 360 - a) + " " + arc(x1, y1, r1, base + 180 + b, base + 180 - b, move=False) + " Z"


@sym("1f319", "crescent moon in glossy cream-gold")
def _(g):
    P(g, Shape().fill(crescent_d(62, 64, 50, 86, 53, 41), 5), "cream", bbox=(8, 10, 108, 118), crown=0.6)
    for cx, cy, r in ((26, 70, 6), (38, 95, 4.5), (31, 45, 4)):
        I(g, ell(cx, cy, r, r), "#C98A55", op=0.22)


def moon_face_feats(g, cx, cy, s, dark=False):
    c = "#E6EAF8" if dark else INKC
    for dx in (-1, 1):
        ex = cx + dx * 15 * s
        I(g, arc(ex, cy - 2 * s, 7 * s, 200, 340), c, w=4.4 * s)
    I(g, arc(cx, cy + 8 * s, 16 * s, 30, 150), c, w=4.2 * s)
    if not dark:
        for dx in (-1, 1):
            soft(g, ell(cx + dx * 26 * s, cy + 12 * s, 7 * s, 4.5 * s), "#FF6BA6", 0.45, 1.6)


@sym("1f31d", "full moon face: a cream-gold moon with closed smiling eyes, a gentle smile and rosy cheeks")
def _(g):
    P(g, circ(64, 64, 56), "cream", bbox=BB)
    # Craters stay on the rim band, clear of the eyes, cheeks and mouth
    for cx, cy, r in ((40, 30, 7), (86, 24, 5), (106, 52, 4), (22, 58, 4), (32, 96, 5.5), (92, 98, 7.5), (62, 108, 4)):
        I(g, ell(cx, cy, r, r * 0.9), "#7A4E94", op=0.10)
    moon_face_feats(g, 64, 62, 1.0)


@sym("1f31a", "new moon face: a dark violet-slate moon with pale closed eyes and a pale smile")
def _(g):
    P(g, circ(64, 64, 56), "rock", bbox=BB)
    moon_face_feats(g, 64, 62, 1.0, dark=True)


def half_face(g, side):
    P(g, circ(64, 64, 56), "rock", bbox=BB, crown=0.2)
    # Sculpted lit profile facing toward the shadow side (R = lit on right facing left, L = lit on left facing right)
    d_r = (arc(64, 64, 56, -90, 90)
           + " C 66 108 66 96 67 88"
           + " C 62 85 61 81 64 77"
           + " C 60 73 58 70 53 66"
           + " C 50 63 52 58 59 54"
           + " C 62 47 61 36 62 24"
           + " C 63 16 64 11 64 8 Z")
    lit_sh = Shape().fill(d_r)
    if side == "L":
        lit_sh = lit_sh.tf(S(-1, 1, 64, 0))
    P(g, lit_sh, "cream", sh=False, bbox=BB)
    # Subtle craters on the shadow side
    for cx, cy, r_ in ((36, 44, 6.5), (30, 74, 5.0), (46, 94, 4.2)):
        mx = cx if side == "R" else 128 - cx
        I(g, ell(mx, cy, r_, r_ * 0.9), "#3C3258", op=0.25)
    # Side-profile facial features aligned to the lit cheek
    if side == "R":
        I(g, arc(82, 52, 7.5, 200, 340), INKC, w=4.2)
        I(g, "M 64 79 Q 74 83 82 74", INKC, w=4.0)
        soft(g, ell(88, 67, 7, 4.5), "#FF6BA6", 0.48, 1.8)
    else:
        I(g, arc(46, 52, 7.5, 200, 340), INKC, w=4.2)
        I(g, "M 64 79 Q 54 83 46 74", INKC, w=4.0)
        soft(g, ell(40, 67, 7, 4.5), "#FF6BA6", 0.48, 1.8)


sym("1f31b", "first quarter moon face: the right half cream-lit with a friendly side-profile nose, closed smiling eye and curved smile, left half in violet shadow")(lambda g: half_face(g, "R"))
sym("1f31c", "last quarter moon face: the left half cream-lit with a friendly side-profile nose, closed smiling eye and curved smile, right half in violet shadow")(lambda g: half_face(g, "L"))


# ----------------------------------------------------------------- sun, planet, stars
@sym("2600", "bright sun: glowing yellow core with twelve orange rays and a warm halo")
def _(g):
    sun(g, 64, 64, 33, 12, 0.5)


@sym("1f31e", "sun with a face: yellow glowing sun with orange rays, closed smiling eyes and rosy cheeks")
def _(g):
    sun(g, 64, 64, 38, 12, 0.36)
    moon_face_feats(g, 64, 62, 1.0)


@sym("1fa90", "ringed planet: an orange-peach sphere with a tilted gold ring passing in front and behind")
def _(g):
    ring_back = arc(64, 64, 58, 180, 360, ry=17)
    g.xf = R(-22, 64, 64)
    L(g, ring_back, 9, "gold", sh=False)
    g.xf = None
    P(g, circ(64, 64, 36), "orange", bbox=(28, 28, 100, 100))
    soft(g, "M 28 70 Q 64 86 100 66 L 100 100 L 28 100 Z", "#9C1E63", 0.2, 3, clip=circ(64, 64, 36))
    g.xf = R(-22, 64, 64)
    L(g, arc(64, 64, 58, 0, 180, ry=17), 9, "gold")
    g.xf = None
    HL(g, arc(64, 64, 29, 200, 250), 3.2, 0.6)


@sym("2b50", "glowing yellow five-pointed star with softly rounded tips")
def _(g):
    glow(g, 64, 68, 70, "#FFE03D", 0.3)
    P(g, star_d(64, 68, 58, 0.5, 5, 9), "yellow", bbox=(9, 10, 119, 117), crown=0.7, gloss=True)


def sparkles(g, spots):
    for cx, cy, R_ in spots:
        P(g, spark_d(cx, cy, R_, R_ * 0.12), "yellow", sh=False, flat=True)


@sym("1f31f", "glowing star: a yellow five-pointed star with a halo and three small four-point sparkles")
def _(g):
    glow(g, 62, 66, 66, "#FFE03D", 0.35)
    P(g, star_d(62, 68, 44, 0.5, 5, 7), "yellow", bbox=(18, 24, 106, 107), crown=0.7, gloss=True)
    sparkles(g, ((22, 26, 12), (104, 24, 9), (100, 100, 11)))


def nebula(g, blobs):
    """Elliptical gradient glows inside CARD; COLRv1 draws these exactly, while a wide blur turns into bands."""
    cid = g.i("nebula-clip")
    g.defs.append(f'<clipPath id="{cid}"><path d="{CARD}" /></clipPath>')
    out = []
    for n, (cx, cy, rx, ry, rot, color, op) in enumerate(blobs):
        gid = g.i(f"nebula{n}")
        stops = "".join(f'<stop offset="{o}%" stop-color="{color}" stop-opacity="{f(op * a)}" />' for o, a in ((0, 1), (25, 0.84), (50, 0.46), (75, 0.13), (100, 0)))
        g.defs.append(f'<radialGradient id="{gid}">{stops}</radialGradient>')
        out.append(f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" transform="rotate({rot} {cx} {cy})" fill="url(#{gid})" />')
    g.layer("nebula", f'<g clip-path="url(#{cid})">{"".join(out)}</g>')


@sym("1f30c", "milky way: a deep indigo night-sky card with a glowing teal-and-pink galaxy band and white stars")
def _(g):
    P(g, CARD, "navy", bbox=(10, 12, 118, 116), crown=0.2)
    nebula(g, ((30, 96, 40, 22, -34, "#DE6BFF", 0.62), (62, 72, 44, 21, -40, "#DE6BFF", 0.62), (98, 44, 40, 19, -30, "#DE6BFF", 0.62),
               (34, 75, 40, 11, -37, "#5CEAD4", 0.48), (66, 51, 42, 11, -38, "#5CEAD4", 0.48), (98, 28, 40, 11, -31, "#5CEAD4", 0.48),
               (56, 75, 40, 7, -39, "#FFFCE0", 0.6)))
    for x, y, r_ in ((26, 32, 2.6), (50, 24, 2), (84, 28, 2.4), (100, 56, 2), (34, 62, 1.8), (70, 100, 2.2), (96, 98, 2.8), (18, 84, 1.8), (60, 50, 1.6), (108, 36, 1.8)):
        I(g, Shape().disc(x, y, r_), "#FFFCE0")
    HL(g, "M 22 20 Q 40 16 60 18", 3, 0.3)


# ----------------------------------------------------------------- weather
def drops(g, pts, r_=6.5):
    for x, y in pts:
        P(g, drop_d(x, y, r_), "glass", sh=False, flat=False)


@sym("2601", "puffy pearl-white cloud with a periwinkle hem and a lavender bounce underside")
def _(g):
    cloud(g, 64, 64, 1.4)


@sym("26c5", "sun peeking from behind a cloud: a glowing sun upper left and a pearl cloud lower right")
def _(g):
    sun(g, 44, 44, 24, 10, 0.4)
    cloud(g, 72, 76, 1.05)


@sym("1f324", "sun behind a small cloud: a big glowing sun with a little pearl cloud at the lower right")
def _(g):
    sun(g, 52, 50, 30, 12, 0.42)
    cloud(g, 82, 88, 0.72)


@sym("1f325", "sun behind a large cloud: a small sun upper left almost covered by a wide pearl cloud")
def _(g):
    sun(g, 42, 40, 22, 10, 0.36)
    cloud(g, 70, 76, 1.15)


@sym("1f326", "sun behind a rain cloud: a glowing sun upper left, a blue-lavender rain cloud and three blue drops")
def _(g):
    sun(g, 42, 40, 22, 10, 0.36)
    cloud(g, 70, 70, 1.05, "storm")
    drops(g, ((52, 108), (70, 112), (88, 108)), 5.5)


@sym("1f327", "rain cloud: a blue-lavender cloud with two rows of glossy blue raindrops")
def _(g):
    cloud(g, 64, 48, 1.3, "storm")
    drops(g, ((38, 94), (62, 92), (86, 94), (50, 114), (74, 112)), 6)


@sym("1f328", "snow cloud: a blue-lavender cloud with icy sky-periwinkle snowflakes falling symmetrically below")
def _(g):
    cloud(g, 64, 44, 1.25, "storm")
    snow_ramp = dict(highlight="#D8EEFF", core="#96C4FA", falloff="#7EA0E8", deep="#5478CC", bounce="#9CA8FF")
    for x, y in ((34, 91), (64, 89), (94, 91), (49, 111), (79, 111)):
        sh_ = Shape()
        for i in range(3):
            a = math.radians(i * 60 - 90)
            dx, dy = 7.4 * math.cos(a), 7.4 * math.sin(a)
            sh_.line(x - dx, y - dy, x + dx, y + dy, 3.0)
        P(g, sh_, snow_ramp, hem=True, sh=False, bbox=(x - 9, y - 9, x + 9, y + 9))


@sym("1f329", "thunder cloud: a blue-lavender cloud with a glowing yellow lightning bolt")
def _(g):
    cloud(g, 64, 46, 1.3, "storm")
    glow(g, 64, 92, 30, "#FFE03D", 0.4)
    P(g, bolt_d(64, 92, 0.9), "yellow", bbox=(50, 64, 80, 120), gloss=True)


@sym("26c8", "storm cloud with a yellow lightning bolt and blue raindrops either side")
def _(g):
    cloud(g, 64, 44, 1.3, "storm")
    glow(g, 64, 92, 28, "#FFE03D", 0.4)
    drops(g, ((34, 96), (94, 96), (40, 114), (88, 114)), 5.5)
    P(g, bolt_d(64, 92, 0.85), "yellow", bbox=(50, 66, 80, 118), gloss=True)


@sym("1f32a", "tornado: one blue-lavender funnel with a dark open mouth, curved wind bands wrapping its sides and a bent tip")
def _(g):
    cone = "M 10 22 C 16 42 32 48 38 62 C 43 74 46 86 58 98 C 64 104 62 110 57 113 C 55 118 64 120 72 115 C 82 108 82 98 82 88 C 82 78 90 70 94 58 C 99 44 114 38 118 22 Z"
    P(g, Shape().fill(cone).fill(ell(64, 22, 54, 13)), "storm", bbox=(10, 9, 118, 120), crown=0.5)
    P(g, ell(64, 21, 46, 8.5), dict(highlight="#92A0C4", core="#7582AE", falloff="#5C678F", deep="#5C678F", bounce="#9CA8FF"), sh=False)
    for x0, y0, x1, y1, dip, w in ((14, 34, 113, 34, 15, 4.5), (28, 50, 101, 48, 13, 4.2), (38, 64, 92, 62, 11, 3.8), (43, 78, 84, 76, 9, 3.4), (51, 92, 82, 89, 7, 3)):
        I(g, f"M {x0} {y0} Q {(x0 + x1) / 2} {y0 + 2 * dip} {x1} {y1}", "#FFFFFF", w=w, op=0.6, clip=cone)
        I(g, f"M {x0} {y0 + 4} Q {(x0 + x1) / 2} {y0 + 4 + 2 * dip} {x1} {y1 + 4}", "#5C678F", w=w * 0.6, op=0.28, clip=cone)


@sym("1f32b", "fog: a pearl cloud above three soft horizontal haze bands")
def _(g):
    cloud(g, 64, 38, 1.1)
    for y, x0, w in ((80, 20, 88), (96, 32, 72), (112, 14, 80)):
        P(g, rr(x0, y - 5, w, 10, 5), "storm", hem=True, bbox=(x0, y - 5, x0 + w, y + 5), sh=False)


@sym("1f300", "cyclone: a thick glossy blue spiral winding inward to a small centre")
def _(g):
    pts = []
    for i in range(0, 100):
        t = i / 99 * 4.2 * math.pi
        r_ = 4 + 3.2 * t
        pts.append((64 + r_ * math.cos(t + 2.2), 64 + r_ * math.sin(t + 2.2)))
    L(g, catmull(pts), 11, "blue", bbox=(14, 14, 114, 114))
    HL(g, catmull(pts[40:80]), 3, 0.45)


@sym("1f308", "rainbow: six concentric bands red, orange, yellow, green, blue and purple rising from two small pearl clouds")
def _(g):
    cols = ("red", "orange", "yellow", "green", "blue", "purple")
    for i, c in enumerate(cols):
        r_ = 54 - i * 8.2
        L(g, arc(64, 96, r_, 180, 360), 8.4, c, sh=(i == 0), bbox=(10, 40, 118, 98), flat=True)
    cloud(g, 24, 102, 0.55)
    cloud(g, 104, 102, 0.55)


# ----------------------------------------------------------------- umbrellas
def umb_canopy(g, ramp, cx=64, top=14, bot=66, hw=54, scale=1.0):
    d = (f"M {cx - hw} {bot} C {cx - hw} {top + 18} {cx - hw * 0.5} {top} {cx} {top} C {cx + hw * 0.5} {top} {cx + hw} {top + 18} {cx + hw} {bot} "
         f"Q {cx + hw * 0.5} {bot - 10} {cx} {bot} Q {cx - hw * 0.5} {bot - 10} {cx - hw} {bot} Z")
    P(g, d, ramp, bbox=(cx - hw, top, cx + hw, bot), gloss=True)
    for dx in (-0.62, 0, 0.62):
        I(g, f"M {cx} {top + 1} Q {cx + dx * hw * 0.7} {top + 20} {cx + dx * hw * 0.95} {bot - 6}", "#9C1E63", w=1.8, op=0.3)


def umb_handle(g, cx, y0, y1):
    L(g, f"M {cx} {y0} V {y1 - 10} C {cx} {y1 + 2} {cx - 18} {y1 + 2} {cx - 18} {y1 - 8}", 7, "steel", sh=True)


@sym("2602", "open umbrella: a rose-pink scalloped canopy with ribs, a steel shaft and a curved handle")
def _(g):
    umb_handle(g, 64, 62, 112)
    umb_canopy(g, "rose")
    P(g, circ(64, 12, 3.5), "steel", sh=False)


@sym("2614", "umbrella with rain drops: a purple open umbrella with glossy blue raindrops falling above its canopy")
def _(g):
    g.xf = mm(T(0, 14), S(0.78, 0.78, 64, 64))
    umb_handle(g, 64, 62, 112)
    umb_canopy(g, "purple")
    P(g, circ(64, 12, 3.5), "steel", hem=True, sh=False)
    g.xf = None
    drops(g, ((22, 42), (42, 26), (64, 18), (86, 26), (106, 42)), 5.8)


@sym("1f302", "closed umbrella: a narrow purple canopy with ribs and a curved wooden handle, tilted")
def _(g):
    g.xf = R(22, 64, 64)
    L(g, "M 64 84 V 106 C 64 120 46 120 46 108", 7, "wood")
    d = "M 64 6 C 54 34 44 58 42 86 Q 53 78 64 86 Q 75 78 86 86 C 84 58 74 34 64 6 Z"
    P(g, d, "purple", bbox=(42, 6, 86, 86), gloss=True)
    for dx in (-8, 0, 8):
        I(g, f"M 64 8 Q {64 + dx} 46 {64 + dx * 1.7} 82", "#401C8C", w=1.8, op=0.35)
    g.xf = None


@sym("26f1", "umbrella on the ground: a tilted rose-pink umbrella planted in a sand mound")
def _(g):
    g.xf = mm(R(-20, 64, 100), S(0.82, 0.82, 64, 100))
    umb_handle(g, 64, 62, 118) if False else L(g, "M 64 62 V 118", 7, "steel")
    umb_canopy(g, "rose")
    g.xf = None
    P(g, "M 6 118 C 30 92 98 92 122 118 Z", "sand", bbox=(6, 92, 122, 118), sh=True)


@sym("26a1", "high voltage: a bold glowing yellow lightning bolt with a warm halo")
def _(g):
    glow(g, 64, 64, 66, "#FFE03D", 0.4)
    P(g, bolt_d(64, 64, 2.0, 2.4), "yellow", bbox=(32, 4, 80, 124), crown=0.7, gloss=True)


@sym("2744", "snowflake: a six-armed icy glass crystal with side branches on every arm")
def _(g):
    sh = Shape()
    for i in range(6):
        a = math.radians(i * 60 - 90)
        ca, sa = math.cos(a), math.sin(a)
        sh.line(64, 64, 64 + 50 * ca, 64 + 50 * sa, 7)
        for rr_, bl in ((24, 13), (38, 10)):
            bx, by = 64 + rr_ * ca, 64 + rr_ * sa
            for sgn in (-1, 1):
                b = a + sgn * math.radians(48)
                sh.line(bx, by, bx + bl * math.cos(b), by + bl * math.sin(b), 5.4)
    P(g, sh, "glass", bbox=(10, 10, 118, 118), crown=0.6)


def snowman(g, flakes):
    P(g, circ(64, 94, 27), "pearl", hem=True, bbox=(37, 67, 91, 121))
    L(g, "M 40 84 L 20 70", 4.5, "wood", sh=False)
    L(g, "M 88 84 L 108 70", 4.5, "wood", sh=False)
    P(g, circ(64, 48, 21), "pearl", hem=True, bbox=(43, 27, 85, 69))
    P(g, rr(46, 24, 36, 7, 3.5), "plum", bbox=(46, 24, 82, 31))
    P(g, rr(51, 8, 26, 17, 3), "plum", bbox=(51, 8, 77, 25))
    P(g, rr(51, 20, 26, 4, 1.5), "red", sh=False)
    P(g, rr(44, 66, 40, 9, 4.5), "red", bbox=(44, 66, 84, 75))
    P(g, rr(68, 70, 9, 20, 3.5), "red", sh=False)
    for x in (57, 71):
        I(g, Shape().disc(x, 46, 2.8), INKC)
    P(g, rpoly([(64, 51), (82, 56), (64, 59)], 2), "orange", sh=False, flat=True)
    for y in (84, 98, 110):
        I(g, Shape().disc(64, y, 3), INKC)
    if flakes:
        for x, y in ((16, 30), (108, 40), (20, 100), (110, 98)):
            sh = Shape()
            for i in range(3):
                a = math.radians(60 * i)
                sh.line(x - 7 * math.cos(a), y - 7 * math.sin(a), x + 7 * math.cos(a), y + 7 * math.sin(a), 3.2)
            P(g, sh, "glass", sh=False, flat=True)


sym("2603", "snowman with falling snowflakes: two pearl snowballs, plum top hat, red scarf, carrot nose and wooden arms")(lambda g: snowman(g, True))
sym("26c4", "snowman without snow: two pearl snowballs, plum top hat, red scarf, carrot nose and twig arms")(lambda g: snowman(g, False))


@sym("1f525", "fire: a layered flame, red-orange outside, yellow in the middle and a cream-hot core")
def _(g):
    outer = "M 64 6 C 72 30 100 44 100 78 C 100 104 84 120 64 120 C 42 120 26 104 26 80 C 26 62 38 52 44 38 C 48 52 54 58 58 58 C 56 40 56 22 64 6 Z"
    glow(g, 64, 80, 56, "#FF832B", 0.3)
    P(g, outer, "flame", bbox=(26, 6, 100, 120), flat=False)
    P(g, Shape().fill(outer).tf(mm(T(0, 6), S(0.68, 0.68, 64, 118))), "fire", sh=False, flat=True)
    P(g, Shape().fill(outer).tf(mm(T(0, 6), S(0.38, 0.38, 64, 118))), "cream", sh=False, flat=True)


@sym("1f4a7", "droplet: a glossy blue water drop with an upper-left highlight")
def _(g):
    P(g, drop_d(64, 78, 36), "glass", bbox=(28, 2, 100, 114), gloss=True, crown=0.7)
    HL(g, "M 44 84 Q 46 98 58 104", 4, 0.75)


@sym("1f321", "thermometer: a pearl glass tube and round bulb with red mercury, slate-blue graduation marks running out from the edge of the tube")
def _(g):
    # the marks start under the glass, so each one is joined to it
    for k, y in enumerate((20, 31, 42, 53, 64)):
        I(g, Shape().line(66, y, 96 if k % 2 == 0 else 88, y, 4.4), "#7682B4")   # beside the glass on the UI background: a mid value reads on both themes
    tube = (f"{arc(60, 20, 14, 180, 360)} L 74 74 C 74 78.4 75 80.2 {f(60 + 23 * math.cos(math.radians(40)))} {f(97 - 23 * math.sin(math.radians(40)))} "
            f"{arc(60, 97, 23, -40, 220, move=False)} C 45 80.2 46 78.4 46 74 Z")
    P(g, tube, "pearl", hem=True, bbox=(37, 6, 83, 120))
    P(g, Shape().fill(rr(54.5, 34, 11, 62, 5.5)).disc(60, 97, 15.5), "red", sh=False, bbox=(44, 34, 76, 113))
    HL(g, "M 52 16 V 32", 3, 0.7)
    I(g, Shape().fill(ell(54, 91, 3.6, 5)).tf(R(35, 54, 91)), "#FFFFFF", op=0.7)
