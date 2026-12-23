"""Religious buildings, geography, maps and scenic places (40)."""
import math
from objlib import *
from reg import sym
from animals.kit import smooth_d
from travel.sky import crescent_d, umb_canopy, moon_face_feats  # noqa: F401
from travel.build import cross_d_
from travel.water_air import sea

OCEAN = circ(64, 64, 56)


def blob(pts):
    return catmull(pts, closed=True)


# Simplified coastlines as (longitude, latitude), so each globe is a real projection of the same data
AFRICA = [(-6, 35), (3, 37), (10, 37), (11, 33), (20, 31), (32, 31), (37, 21), (43, 12), (51, 12), (46, 3), (40, -5), (40, -15), (35, -20),
          (33, -26), (27, -33), (18, -34), (14, -22), (12, -15), (13, -6), (9, 1), (9, 4), (-4, 5), (-8, 4), (-13, 9), (-17, 15), (-16, 22), (-10, 30)]
MADAGASCAR = [(49, -12), (50, -16), (47, -25), (44, -22), (44, -17)]
EURASIA = [(-9, 37), (-9, 43), (-1, 44), (-4, 48), (3, 51), (9, 55), (20, 55), (28, 60), (40, 66), (60, 69), (80, 73), (105, 77), (140, 73),
           (178, 68), (170, 60), (160, 60), (156, 52), (153, 59), (142, 58), (135, 54), (140, 48), (130, 42), (129, 35), (126, 38), (121, 40),
           (119, 36), (122, 30), (117, 24), (108, 21), (109, 12), (105, 9), (100, 13), (104, 2), (100, 6), (97, 16), (91, 22), (86, 20),
           (80, 14), (77, 8), (73, 18), (67, 25), (57, 26), (60, 22), (55, 17), (44, 13), (39, 21), (35, 30), (36, 36), (27, 37), (27, 41),
           (23, 37), (19, 41), (13, 45), (17, 39), (10, 44), (3, 43), (-1, 38)]
SCANDINAVIA = [(6, 58), (5, 62), (14, 67), (24, 71), (31, 69), (24, 65), (18, 61), (17, 56), (12, 57)]
BRITAIN = [(-5, 50), (1, 51), (0, 54), (-3, 58), (-6, 57), (-4, 54)]
N_AM = [(-166, 66), (-156, 71), (-130, 70), (-110, 68), (-95, 70), (-94, 59), (-82, 55), (-79, 51), (-78, 60), (-72, 62), (-64, 59), (-56, 52),
        (-66, 45), (-70, 42), (-75, 36), (-81, 31), (-80, 26), (-83, 30), (-90, 30), (-97, 27), (-97, 21), (-94, 18), (-90, 21), (-87, 21),
        (-88, 16), (-83, 14), (-82, 9), (-77, 9), (-83, 7), (-95, 15), (-105, 20), (-112, 29), (-118, 34), (-124, 41), (-124, 48), (-132, 56),
        (-145, 60), (-158, 57), (-165, 61)]
GREENLAND = [(-60, 78), (-45, 83), (-22, 80), (-22, 72), (-40, 65), (-45, 60), (-53, 67)]
S_AM = [(-77, 8), (-72, 12), (-62, 10), (-51, 4), (-50, 0), (-35, -6), (-39, -16), (-48, -26), (-57, -37), (-65, -42), (-68, -54), (-74, -50),
        (-71, -30), (-70, -18), (-80, -6), (-80, 1)]
AUSTR = [(114, -22), (122, -17), (130, -12), (136, -12), (140, -17), (142, -11), (146, -19), (153, -27), (150, -37), (143, -39), (138, -34),
         (130, -32), (118, -35), (115, -33)]
BORNEO = [(110, 1), (117, 6), (118, 1), (115, -4)]
SUMATRA = [(95, 6), (104, -2), (106, -6), (100, -2)]
NEW_GUINEA = [(131, -1), (141, -3), (147, -7), (150, -10), (142, -8), (137, -5)]
JAPAN_FAR = [(131, 33), (136, 36), (140, 41), (143, 44), (142, 39), (140, 35)]


def ortho(pts, lon0, lat0):
    """Orthographic projection; points past the horizon slide to the limb so a coastline can wrap over the edge."""
    out = []
    p0 = math.radians(lat0)
    for lon, lat in pts:
        dl, p = math.radians(lon - lon0), math.radians(lat)
        x = math.cos(p) * math.sin(dl)
        y = math.cos(p0) * math.sin(p) - math.sin(p0) * math.cos(p) * math.cos(dl)
        if math.sin(p0) * math.sin(p) + math.cos(p0) * math.cos(p) * math.cos(dl) < 0:
            q = math.hypot(x, y) or 1.0
            x, y = x / q * 1.02, y / q * 1.02
        out.append((64 + 56 * x, 64 - 56 * y))
    return out


def globe(g, lon0, lat0, conts):
    P(g, OCEAN, "blue", bbox=(8, 8, 120, 120), crown=0.5)
    for pts, ramp in conts:
        # stroke width 1.6 rounds the coast corners that catmull leaves tight
        P(g, Shape().fill(blob(ortho(pts, lon0, lat0)), 1.6), ramp, sh=False, clip=OCEAN, bbox=(8, 8, 120, 120), flat=True)


@sym("1f30d", "globe showing Europe and Africa: a blue sphere with green Africa below lime Europe and Asia, in true projection")
def _(g):
    globe(g, 17, 14, [(EURASIA, "lime"), (SCANDINAVIA, "lime"), (BRITAIN, "lime"), (AFRICA, "green"), (MADAGASCAR, "green")])


@sym("1f30e", "globe showing the Americas: a blue sphere with North and South America in green")
def _(g):
    globe(g, -85, 10, [(N_AM, "green"), (GREENLAND, "green"), (S_AM, "lime")])


@sym("1f30f", "globe showing Asia and Australia: a blue sphere with a large green Asia, island chains and a lime Australia")
def _(g):
    globe(g, 116, 8, [(EURASIA, "green"), (JAPAN_FAR, "green"), (BORNEO, "green"), (SUMATRA, "green"), (NEW_GUINEA, "lime"), (AUSTR, "lime")])


@sym("1f310", "globe with meridians: a blue sphere crossed by bold white latitude and longitude lines")
def _(g):
    P(g, OCEAN, "blue", bbox=(8, 8, 120, 120))
    lines = Shape().stroke(ell(64, 64, 29, 54), 4.8).stroke("M 64 8 V 120", 4.8).stroke("M 8 64 H 120", 4.8)
    lines.stroke("M 14 37 Q 64 49 114 37", 4.8).stroke("M 14 91 Q 64 79 114 91", 4.8)
    I(g, lines, "#E6FCFF", clip=OCEAN)


@sym("1f5fa", "world map: a folded sky-blue paper map with six spread-out green continents, two crease lines and a red pin")
def _(g):
    c = rr(8, 22, 112, 84, 8)
    P(g, c, "glass", bbox=(8, 22, 120, 106))
    conts = (
        ([(13, 34), (24, 28), (39, 32), (42, 44), (34, 52), (28, 59), (20, 52), (14, 44)], "green"),        # North America
        ([(28, 64), (39, 66), (42, 78), (35, 93), (30, 98), (26, 84), (25, 72)], "lime"),                   # South America
        ([(51, 31), (63, 28), (72, 34), (70, 46), (60, 48), (50, 44)], "lime"),                             # Europe
        ([(50, 54), (64, 53), (73, 62), (71, 76), (64, 92), (57, 88), (54, 72), (48, 62)], "green"),        # Africa
        ([(75, 32), (92, 28), (111, 34), (114, 48), (105, 58), (94, 56), (86, 62), (76, 52)], "green"),     # Asia
        ([(92, 76), (106, 74), (113, 84), (106, 94), (94, 92)], "lime"),                                    # Australia
    )
    for pts, ramp in conts:
        P(g, blob(pts), ramp, sh=False, clip=c, flat=True)
    for x in (45, 83):
        I(g, f"M {x} 22 V 106", "#2B62F0", w=1.8, op=0.25, clip=c)
        I(g, f"M {x + 1.5} 22 V 106", "#FFFFFF", w=1.6, op=0.45, clip=c)
    I(g, "M 32 76 Q 48 64 62 72 Q 78 82 96 50", "#FF4545", w=2.4, op=0.9, clip=c)
    P(g, "M 96 52 C 92 45 84 40 84 31 C 84 24 89 19 96 19 C 103 19 108 24 108 31 C 108 40 100 45 96 52 Z", "red", sh=True, bbox=(84, 19, 108, 52))
    I(g, Shape().disc(96, 31, 4.4), "#FBFAFF")


@sym("1f5fe", "map of Japan: a sky-blue card with the green Japanese islands in their real outline, Hokkaido at the top right and Kyushu at the lower left")
def _(g):
    c = rr(10, 10, 108, 108, 18)
    P(g, c, "glass", bbox=(10, 10, 118, 118))
    hok = [(141.9, 45.5), (143.0, 44.5), (145.2, 44.0), (145.5, 43.3), (143.9, 42.9), (143.2, 42.0), (141.5, 42.5), (141.1, 41.8), (140.1, 41.5), (139.9, 42.5), (140.6, 43.3), (141.4, 43.4), (141.7, 44.5)]
    hon = [(140.9, 41.4), (141.5, 41.2), (142.0, 39.6), (141.3, 38.3), (140.9, 37.0), (140.8, 35.7), (139.9, 35.0), (139.2, 35.2), (138.2, 34.6), (137.0, 34.7), (136.6, 34.2), (135.8, 33.5),
           (135.1, 34.3), (133.9, 34.5), (132.4, 34.2), (131.0, 33.9), (130.9, 34.5), (132.6, 35.4), (134.2, 35.6), (135.9, 35.8), (136.7, 37.1), (137.3, 37.5), (137.2, 36.8), (138.5, 37.3), (139.4, 38.2), (139.9, 39.4), (140.0, 40.5), (140.3, 41.1)]
    kyu = [(130.8, 33.8), (131.7, 33.5), (131.9, 32.8), (131.4, 31.5), (130.7, 31.1), (130.2, 31.5), (130.2, 32.4), (129.7, 32.8), (129.8, 33.4)]
    shi = [(132.7, 33.8), (134.2, 34.1), (134.7, 33.8), (134.2, 33.3), (133.4, 33.3), (132.9, 32.8), (132.5, 33.2)]
    for pts, ox, oy in ((hok, 0, -1.2), (hon, 0, 0), (kyu, -1.6, 0.8), (shi, 0.4, 1)):
        # 5.3 / 6.7 px per degree keeps the 0.79 longitude squeeze at 38 N
        P(g, Shape().fill(blob([(20 + ox + (lon - 129.2) * 5.3, 15.5 + (45.6 - lat) * 6.7 + oy) for lon, lat in pts]), 0.8), "green", sh=False, bbox=(20, 15, 108, 113), flat=True)


@sym("1f9ed", "compass: a gold-rimmed round case with a pearl face, eight tick marks and a red-and-silver diamond needle pointing north-east")
def _(g):
    P(g, circ(64, 64, 55), "gold", bbox=(9, 9, 119, 119))
    P(g, circ(64, 64, 45), "pearl", sh=False, bbox=(19, 19, 109, 109))
    I(g, Shape().ring(64, 64, 45.5, 1.6), "#A64E29", op=0.45)
    for i in range(8):
        a = math.radians(i * 45 - 90)
        r0, r1 = (34, 41) if i % 2 == 0 else (37, 41)
        I(g, f"M {f(64 + r0 * math.cos(a))} {f(64 + r0 * math.sin(a))} L {f(64 + r1 * math.cos(a))} {f(64 + r1 * math.sin(a))}", INKC, w=3.2 if i % 2 == 0 else 2)
    g.xf = R(45, 64, 64)
    P(g, rpoly([(64, 22), (74, 64), (54, 64)], 2), "red", sh=False, bbox=(54, 22, 74, 64))
    P(g, rpoly([(64, 106), (74, 64), (54, 64)], 2), "steel", sh=False, bbox=(54, 64, 74, 106))
    g.xf = None
    I(g, Shape().disc(64, 64, 5), "#E38D1E")
    HL(g, arc(64, 64, 50, 205, 255), 3, 0.6)


# ----------------------------------------------------------------- religious
@sym("26ea", "church: a cream church with a central steeple and blue spire, a golden cross, a round rose window, an arched door and low side wings with red roofs")
def _(g):
    for x in (10, 86):
        P(g, rr(x, 78, 32, 38, 3), "cream")
        P(g, rpoly([(x - 4, 82), (x + 36, 82), (x + 16, 62)], 3), "red")
        windows(g, [(x + (9 if x == 10 else 13), 90, 10, 14)], r=5)
    P(g, rr(40, 50, 48, 66, 3), "cream")
    P(g, rr(52, 34, 24, 24, 2), "cream")
    P(g, rpoly([(48, 38), (80, 38), (64, 19)], 2.5), "blue", gloss=True)
    P(g, Shape().fill(rr(62.0, 6, 4.0, 14, 1.5)).fill(rr(58, 9.5, 12, 3.6, 1.5)), "gold", sh=False)
    windows(g, [(58, 40, 12, 12)], r=5)
    P(g, circ(64, 67, 8), "glass", sh=False)
    P(g, "M 54 116 V 96 Q 54 84 64 84 Q 74 84 74 96 V 116 Z", "wood", sh=False)


@sym("1f54c", "mosque: a teal central dome with a gold crescent, two tall pearl minarets with teal caps and gold balconies, a pearl hall with arched windows")
def _(g):
    for x in (8, 106):
        P(g, rr(x, 52, 14, 64, 3), "pearl", hem=True)
        P(g, rpoly([(x - 2, 56), (x + 16, 56), (x + 7, 26)], 2), "teal", gloss=True)
        P(g, rr(x - 3, 56, 20, 5, 2), "gold", sh=False)
    P(g, rr(30, 74, 68, 42, 3), "pearl", hem=True)
    I(g, "M 64 28 V 46", "#E38D1E", w=3)
    P(g, "M 34 76 C 34 30 94 30 94 76 Z", "teal", bbox=(34, 30, 94, 76), gloss=True)
    P(g, Shape().fill(crescent_d(64, 20, 10, 69, 17, 8), 1), "gold", sh=False)
    P(g, circ(64, 36, 3.2), "gold", sh=False)
    windows(g, [(38, 84, 10, 16), (80, 84, 10, 16)], r=5)
    P(g, "M 54 116 V 96 Q 54 84 64 84 Q 74 84 74 96 V 116 Z", "plum", sh=False, flat=True)


@sym("1f6d5", "Hindu temple: a tall curved orange shikhara tower with gold bands and a golden finial, two smaller towers and a pearl stepped base with a dark arched doorway")
def _(g):
    P(g, rr(4, 108, 120, 11, 3), "pearl", hem=True)
    P(g, rr(10, 98, 108, 12, 3), "pearl", hem=True)
    for x in (24, 104):
        d = f"M {x - 15} 100 C {x - 14} 82 {x - 7} 74 {x - 5} 62 H {x + 5} C {x + 7} 74 {x + 14} 82 {x + 15} 100 Z"
        P(g, d, "orange", sh=False)
        for y, w in ((90, 13.5), (78, 9.5)):
            I(g, f"M {x - w} {y} H {x + w}", "#FFE03D", w=2.6, op=0.85, clip=d)
        P(g, ell(x, 61, 7.5, 3.4), "gold", sh=False)
        P(g, drop_d(x, 55.5, 3.2), "gold", sh=False)
    tower = "M 33 100 C 35 66 48 52 53 27 H 75 C 80 52 93 66 95 100 Z"
    P(g, tower, "orange", bbox=(33, 27, 95, 100), gloss=True)
    I(g, "M 64 26 C 55 48 52 62 50 100 H 78 C 76 62 73 48 64 26 Z", "#FFFFFF", op=0.16, clip=tower)
    for y in (42, 57, 72):
        I(g, f"M 30 {y} Q 64 {y + 5} 98 {y}", "#FFE03D", w=3.4, op=0.9, clip=tower)
    P(g, ell(64, 26, 15, 5.5), "gold", sh=False)
    P(g, circ(64, 18.5, 5), "gold", sh=False)
    P(g, drop_d(64, 14, 3.4), "gold", sh=False)
    P(g, "M 50 108 V 92 Q 50 78 64 78 Q 78 78 78 92 V 108 Z", "gold", sh=False)
    P(g, "M 54 108 V 93 Q 54 82 64 82 Q 74 82 74 93 V 108 Z", "plum", sh=False, flat=True)


@sym("1f54d", "synagogue: a cream building with a blue dome-topped centre, a blue Star of David, arched windows on both wings and a wooden door")
def _(g):
    P(g, rr(12, 62, 104, 54, 3), "cream")
    P(g, rr(38, 40, 52, 76, 3), "cream")
    P(g, "M 38 42 C 38 10 90 10 90 42 Z", "blue", bbox=(38, 12, 90, 42), gloss=True)
    sh_ = Shape().stroke(poly_d([(64 + 12 * math.cos(math.radians(a)), 66 + 12 * math.sin(math.radians(a))) for a in (-90, 30, 150)]), 4.2)
    sh_ = sh_ + Shape().stroke(poly_d([(64 + 12 * math.cos(math.radians(a)), 66 + 12 * math.sin(math.radians(a))) for a in (90, 210, 330)]), 4.2)
    P(g, sh_, "blue", sh=False, flat=True)
    windows(g, [(20, 76, 12, 20), (96, 76, 12, 20)], r=5)
    P(g, "M 54 116 V 98 Q 54 88 64 88 Q 74 88 74 98 V 116 Z", "wood", sh=False)


@sym("26e9", "Shinto shrine: a vermilion torii gate with two pillars, a red cross beam and a curved plum-black top lintel on pearl footing stones")
def _(g):
    for x in (28, 92):
        P(g, rr(x, 28, 10, 90, 2), "red")
        P(g, rr(x - 3, 112, 16, 7, 2), "pearl", hem=True, sh=False)
    P(g, rr(18, 52, 92, 9, 3), "red")
    P(g, "M 4 30 Q 64 46 124 30 L 118 20 Q 64 34 10 20 Z", "plum", gloss=True)
    P(g, rr(50, 36, 28, 18, 2), "red", sh=False)
    I(g, "M 14 22 Q 64 36 114 22", "#8C5978", w=1.6, op=0.5)


@sym("1f54b", "Kaaba: a dark plum cube seen in three-quarter view with a gold band around the top and a gold door on the front")
def _(g):
    P(g, poly_d([(24, 42), (88, 42), (88, 116), (24, 116)]), "plum", bbox=(24, 42, 88, 116))
    P(g, poly_d([(88, 42), (110, 32), (110, 106), (88, 116)]), "slate", sh=False, bbox=(88, 32, 110, 116))
    P(g, poly_d([(24, 42), (46, 32), (110, 32), (88, 42)]), "rock", sh=False, bbox=(24, 32, 110, 42))
    P(g, poly_d([(24, 54), (88, 54), (88, 64), (24, 64)]), "gold", sh=False)
    P(g, poly_d([(88, 54), (110, 44), (110, 54), (88, 64)]), "gold", sh=False)
    P(g, rr(52, 82, 14, 34, 2), "gold", sh=False)


# ----------------------------------------------------------------- geography
@sym("1f3d4", "snow-capped mountain: a violet-slate mountain range with pearl snow caps on both peaks")
def _(g):
    back = rpoly([(48, 114), (92, 44), (124, 114)], 4)
    peak = rpoly([(4, 114), (50, 14), (100, 114)], 4)
    P(g, back, "purple", bbox=(48, 44, 124, 114))
    P(g, rpoly([(92, 44), (103.4, 69), (98, 64), (92, 72), (85, 64), (76, 69.5)], [4, 1, 1, 1, 1, 1]), "pearl", hem=True, sh=False)
    P(g, peak, "rock", bbox=(4, 14, 100, 114), crown=0.6)
    P(g, rpoly([(50, 14), (72, 58), (63, 51), (56, 62), (48, 51), (41, 62), (29.8, 57.9)], [4, 1, 1, 1, 1, 1, 1]), "pearl", hem=True, sh=False)
    P(g, "M 12 118 C 2 118 2 109 12 107 C 40 99 90 99 116 106 C 126 109 126 118 116 118 Z", "green", sh=False, bbox=(4, 100, 124, 118))


@sym("26f0", "mountain: a brown-violet twin-peaked mountain with a violet shadow face and green foothills")
def _(g):
    P(g, rpoly([(46, 114), (86, 32), (124, 114)], 4), "rock", bbox=(46, 32, 124, 114))
    P(g, rpoly([(4, 114), (46, 20), (92, 114)], 4), "brown", bbox=(4, 20, 92, 114), crown=0.6)
    P(g, "M 12 118 C 2 118 2 109 12 107 C 26 98 50 98 66 108 C 80 99 102 99 116 107 C 126 110 126 118 116 118 Z", "green", sh=False, bbox=(4, 100, 124, 118))


@sym("1f30b", "volcano: a brown cone with a glowing lava crater, orange lava flows spilling from the rim and a grey-lavender smoke cloud rising out of it")
def _(g):
    glow(g, 64, 50, 30, "#FF832B", 0.35)
    cone = "M 9 116 Q 5 116 8 111 L 43 51 H 85 L 120 111 Q 123 116 119 116 Z"
    P(g, cone, "brown", bbox=(6, 50, 122, 116))
    P(g, ell(64, 51, 22, 7), "flame", sh=False, flat=True)
    smoke = Shape().disc(64, 45, 9).disc(57, 35, 11).disc(68, 24, 14).disc(84, 23, 11).disc(52, 24, 9)
    P(g, smoke, "storm", hem=True, sh=False, bbox=(43, 10, 95, 54))
    lava = Shape().fill("M 42 51 C 48 58 72 60 86 51 C 84 58 80 58 80 63 C 81 72 91 76 90 87 C 89 93 83 92 83 87 C 83 78 72 74 70 63 C 69 60 66 60 64 62 C 61 66 64 72 62 77 C 60 81 55 80 56 75 C 57 70 56 64 54 62 C 50 64 52 72 49 80 C 46 88 41 92 44 100 C 45 106 36 108 36 100 C 35 90 43 84 43 74 C 44 66 46 58 42 51 Z")
    P(g, lava, "flame", sh=False, flat=True, bbox=(36, 51, 92, 108))
    I(g, "M 44 52 C 54 60 74 60 84 52", "#FFE03D", w=3.4)
    for x, y in ((30, 34), (100, 38), (22, 54)):
        P(g, circ(x, y, 3.8), "fire", sh=False, flat=True)


@sym("1f5fb", "Mount Fuji: a blue cone with a pearl wavy snow cap, a red rising sun behind it and a band of pearl cloud at its foot")
def _(g):
    P(g, circ(92, 34, 14), "red", bbox=(78, 20, 106, 48))
    cone = "M 14 116 C 32 98 43 56 54 36 Q 55 34 57 34 H 71 Q 73 34 74 36 C 85 56 96 98 114 116 Z"
    P(g, cone, "blue", bbox=(6, 34, 122, 116), crown=0.5)
    P(g, "M 43.4 58 C 47 49 50.5 42.5 54 36 Q 55 34 57 34 H 71 Q 73 34 74 36 C 77.5 42.5 81 49 84.6 58 L 78 55 L 72 69 L 64 57 L 56 71 L 50 56 Z", "pearl", hem=True, sh=False, clip=cone)
    bank = Shape().fill(rr(8, 103, 112, 17, 8.5)).disc(23, 106, 12).disc(43, 103, 13).disc(63, 108, 11).disc(83, 102, 14).disc(104, 107, 12)
    P(g, bank, "pearl", hem=True, sh=True, bbox=(8, 88, 120, 120))


@sym("1f3d5", "camping: a tall orange tent with a dark open flap beside a green pine tree and a campfire on grassy ground")
def _(g):
    P(g, ell(64, 105, 56, 13), "green", bbox=(8, 92, 120, 118))
    P(g, rpoly([(8, 106), (41, 16), (76, 106)], 7), "orange", bbox=(8, 16, 76, 106), gloss=True)
    P(g, rpoly([(41, 46), (23, 106), (59, 106)], 3), "plum", sh=False, flat=True)
    P(g, rr(96, 86, 8, 18, 2), "wood", sh=False)
    for y, w, h in ((90, 40, 32), (68, 33, 28), (46, 25, 26)):
        P(g, rpoly([(100, y - h), (100 + w / 2, y), (100 - w / 2, y)], 4), "green", sh=True)
    L(g, "M 65 116 L 89 108 M 65 108 L 89 116", 5.4, "wood", sh=True)
    P(g, drop_d(77, 99, 10), "flame", sh=False, flat=True)
    P(g, drop_d(77, 103, 5.4), "fire", sh=False, flat=True)


@sym("1f3d6", "beach with umbrella: a red-and-pearl striped umbrella planted in the sand, with the sea behind it and a yellow sun in the sky")
def _(g):
    card(g, [(0, "#8CE6FF"), (55, "#E4FAFF"), (100, "#FFF3C9")])
    P(g, circ(98, 33, 11), "yellow", sh=False, clip=CARD)
    P(g, "M 0 66 H 128 V 120 H 0 Z", "blue", sh=False, clip=CARD, crown=0.2)
    for x, y in ((80, 74), (100, 80), (18, 76)):
        I(g, f"M {x} {y} q 6 -4 12 0", "#E6FCFF", w=2.4, op=0.85, clip=CARD)
    P(g, "M 0 96 C 24 80 62 80 90 88 C 104 92 118 90 128 86 V 120 H 0 Z", "sand", sh=False, clip=CARD, bbox=(10, 82, 118, 116))
    soft(g, ell(66, 101, 17, 4.5), "#A8702E", 0.55, 1.6, clip=CARD)
    L(g, "M 50 40 L 66 101", 5.5, "wood", sh=False)
    P(g, ell(66, 102, 9, 3.6), "sand", sh=False)
    g.xf = mm(T(48, 42), R(-15, 0, 0))
    dome = "M -37 10 C -37 -14 -20 -24 0 -24 C 20 -24 37 -14 37 10 Q 28 3 19 9 Q 9.5 3 0 9 Q -9.5 3 -19 9 Q -28 3 -37 10 Z"
    P(g, dome, "red", bbox=(-37, -24, 37, 10), sh=True)
    for x0, x1 in ((-19, -6), (6, 19)):
        P(g, f"M 0 -24 Q {x1 * 1.35} -16 {x1} 14 L {x0} 14 Q {x0 * 1.35} -16 0 -24 Z", "pearl", sh=False, clip=dome, flat=True)
    P(g, circ(0, -25, 3.2), "steel", sh=False)
    g.xf = None


@sym("1f3dc", "desert: two golden sand dunes under a hot orange sun with a green saguaro cactus")
def _(g):
    glow(g, 96, 34, 40, "#FFB326", 0.4)
    P(g, circ(96, 34, 16), "orange", bbox=(80, 18, 112, 50))
    P(g, "M 6 106 C 24 64 58 56 84 82 C 96 94 112 98 122 106 Q 128 118 114 118 H 14 Q 0 118 6 106 Z", "sand", bbox=(4, 62, 124, 118))
    P(g, "M 6 106 C 34 88 88 92 122 106 Q 128 118 114 118 H 14 Q 0 118 6 106 Z", "sand", sh=False, bbox=(4, 86, 124, 118), crown=0.2)
    sh_ = Shape().fill(rr(30, 56, 12, 52, 6)).fill(rr(14, 72, 8, 20, 4)).fill(rr(14, 86, 20, 7, 3.5)).fill(rr(50, 66, 8, 22, 4)).fill(rr(40, 84, 18, 7, 3.5))
    P(g, sh_, "green", bbox=(14, 56, 58, 108))


@sym("1f3dd", "desert island: a small sand island with a curved palm tree, green fronds and coconuts, on a blue sea")
def _(g):
    P(g, "M 18 104 C 30 84 98 84 110 104 Z", "sand", bbox=(18, 84, 110, 104))
    L(g, "M 56 94 C 62 70 62 50 72 30", 8, "wood")
    for a, ln in ((-150, 40), (-120, 38), (-90, 30), (-60, 38), (-30, 42), (-175, 30)):
        ex, ey = 72 + ln * math.cos(math.radians(a)), 30 + ln * 0.8 * math.sin(math.radians(a)) + (6 if abs(a) > 140 or abs(a) < 40 else 0)
        mx, my = 72 + ln * 0.5 * math.cos(math.radians(a)), 30 + ln * 0.5 * math.sin(math.radians(a)) - 12
        P(g, f"M 72 30 Q {f(mx)} {f(my)} {f(ex)} {f(ey)} Q {f(mx)} {f(my + 12)} 72 30 Z", "green", sh=False)
    for x, y in ((66, 34), (76, 36)):
        P(g, circ(x, y, 4.2), "brown", sh=False)
    sea(g, 96, 23)


@sym("1f3de", "national park: a rounded scenic card with a sky-blue sky, violet mountains, a winding blue river, green pine trees and a yellow sun")
def _(g):
    card(g, [(0, "#8CE6FF"), (60, "#C8F3FF"), (100, "#FFF3C9")])
    P(g, circ(92, 36, 10), "yellow", sh=False, clip=CARD)
    P(g, "M 0 80 L 30 38 L 52 66 L 76 30 L 128 84 V 120 H 0 Z", "rock", sh=False, clip=CARD)
    P(g, "M 0 120 V 84 C 40 72 80 80 128 92 V 120 Z", "green", sh=False, clip=CARD)
    P(g, "M 52 120 C 60 104 40 98 56 88 C 70 80 84 84 74 92 C 66 100 92 106 100 120 Z", "glass", sh=False, clip=CARD)
    for x, y, s in ((20, 104, 1.0), (30, 112, 0.8), (104, 100, 1.0), (92, 110, 0.8)):
        for dy, w in ((0, 22), (-12, 17), (-22, 12)):
            P(g, rpoly([(x, y + dy - 18 * s), (x + w / 2 * s, y + dy), (x - w / 2 * s, y + dy)], 2), "green", sh=False, clip=CARD)


# ----------------------------------------------------------------- scenic places
def city_sil(g, ramp, win):
    # heights run to y=116, the card floor, so no sky strip shows under a tower
    skyline(g, 110, ((8, 22, 42), (30, 14, 60), (44, 18, 36), (62, 14, 68), (76, 18, 46), (94, 16, 56), (110, 10, 32)), ramp, win)


@sym("1f301", "foggy: a lavender-grey card with a bold red suspension bridge, two towers and cables, crossed by bands of fog")
def _(g):
    card(g, [(0, "#8F99C4"), (55, "#B4BCDB"), (100, "#99A2CC")])
    I(g, "M 8 72 Q 24 68 38 26 Q 64 110 90 26 Q 104 68 120 72", "#C9164B", w=4.6, clip=CARD)
    for x in (18, 28, 48, 56, 64, 72, 80, 100, 110):
        y = {18: 66, 28: 52, 48: 50, 56: 63, 64: 68, 72: 63, 80: 50, 100: 52, 110: 66}[x]
        I(g, f"M {x} {y} V 86", "#C9164B", w=2.4, clip=CARD)
    for x in (32, 84):
        P(g, rr(x, 22, 12, 98, 3), "red", sh=False, clip=CARD, flat=True)
        for y in (40, 58):
            I(g, rr(x + 3.5, y, 5, 10, 2), "#B4BCDB", clip=CARD)
    P(g, rr(8, 82, 112, 9, 2), "red", sh=False, clip=CARD, flat=True)
    fog = "#DCE1F2"
    soft(g, Shape().fill(rr(0, 62, 58, 11, 5.5)).fill(rr(20, 68, 56, 10, 5)), fog, 0.88, 1.4, clip=CARD)
    soft(g, Shape().fill(rr(48, 97, 90, 13, 6.5)).fill(rr(-6, 104, 86, 14, 7)).disc(76, 102, 10).disc(36, 108, 11), fog, 0.95, 1.4, clip=CARD)


@sym("1f303", "night with stars: a deep indigo card with a skyline of dark towers with lit yellow windows, a crescent moon and white stars")
def _(g):
    card(g, [(0, "#14164F"), (60, "#3A3FB5"), (100, "#7A4E94")])
    for x, y, r_ in ((26, 28, 1.8), (50, 22, 1.4), (76, 32, 1.8), (96, 22, 1.4), (38, 44, 1.2), (104, 46, 1.6)):
        I(g, Shape().disc(x, y, r_), "#FFFCE0")
    P(g, "M 88 20 C 78 21 72 30 74 39 C 76 46 84 50 92 47 C 84 46 80 39 81 32 C 82 26 86 22 92 21 C 91 20.3 89.5 20 88 20 Z", "cream", sh=False)
    city_sil(g, "navy", "#FFE03D")


@sym("1f3d9", "cityscape: a sky-blue card with a daytime skyline of steel, blue and purple towers with glass windows")
def _(g):
    card(g, [(0, "#8CE6FF"), (70, "#C8F3FF"), (100, "#FFFFFF")])
    P(g, circ(98, 30, 9), "yellow", sh=False, clip=CARD)
    front = ((20, 18, 34), (56, 16, 44), (90, 18, 30))
    for x, w, h in ((8, 24, 46), (30, 16, 68), (46, 20, 40), (66, 16, 74), (82, 20, 52), (102, 18, 36)):
        P(g, rr(x, 110 - h, w, h + 8, 2), "steel", sh=False, clip=CARD)
        panes = Shape()
        for y in range(116 - h, 104, 10):
            for xx in range(x + 3, x + w - 4, 7):
                # a pane is dropped rather than sliced by a nearer block
                if 8 < xx < 117 and not any(fx - 4 < xx < fx + fw + 1 and y + 5 > 110 - fh - 1 for fx, fw, fh in front):
                    panes.fill(rr(xx, y, 3.6, 5, 0.8))
        I(g, panes, "#4BB6FF", clip=CARD)
    for x, w, h in front:
        P(g, rr(x, 110 - h, w, h + 8, 2), "blue", sh=False, clip=CARD)
        I(g, sum((Shape().fill(rr(x + 3.5 + c * 7, 116 - h + r * 10, 4, 5, 0.8)) for c in range(2) for r in range((h - 8) // 10)), Shape()), "#C8F3FF", clip=CARD)


@sym("1f304", "sunrise over mountains: a warm card with a yellow sun rising between layered violet mountains under a pink-to-gold sky")
def _(g):
    card(g, [(0, "#B02E6E"), (45, "#FF8A5C"), (80, "#FFE082")])
    glow(g, 64, 80, 50, "#FFFCE0", 0.6)
    P(g, circ(64, 78, 20), "yellow", sh=False, clip=CARD)
    P(g, "M 0 100 L 24 56 L 44 80 L 62 60 L 86 88 L 104 66 L 128 100 V 120 H 0 Z", "rock", sh=False, clip=CARD)
    P(g, "M 0 120 V 96 L 20 80 L 44 98 L 70 82 L 96 100 L 128 90 V 120 Z", "purple", sh=False, clip=CARD, crown=0.2)


@sym("1f305", "sunrise: a card with a big yellow sun half-risen over a blue sea, a golden sun path on the water and a pink-orange sky")
def _(g):
    card(g, [(0, "#DE3885"), (40, "#FF8A5C"), (70, "#FFE082")])
    glow(g, 64, 74, 50, "#FFFCE0", 0.6)
    P(g, circ(64, 74, 24), "yellow", sh=False, clip=CARD)
    P(g, "M 0 74 H 128 V 120 H 0 Z", "blue", sh=False, clip=CARD, crown=0.2)
    for y, w in ((80, 36), (88, 28), (96, 20), (104, 14)):
        I(g, rr(64 - w / 2, y, w, 3.4, 1.7), "#FFE082", op=0.85, clip=CARD)


@sym("1f306", "cityscape at dusk: a card with a violet-orange sky, a dark plum skyline lit with yellow windows and a low pink sun")
def _(g):
    card(g, [(0, "#401C8C"), (45, "#DE3885"), (85, "#FF9A5C")])
    P(g, circ(53, 64, 13), "orange", sh=False, clip=CARD)
    city_sil(g, "slate", "#FFE03D")


@sym("1f307", "sunset: a card with a huge red-orange sun sinking between dark plum buildings under a golden-to-crimson sky")
def _(g):
    card(g, [(0, "#C9164B"), (50, "#FF6A3D"), (90, "#FFD27A")])
    glow(g, 64, 76, 52, "#FFFCE0", 0.5)
    P(g, circ(64, 78, 28), "yellow", sh=False, clip=CARD)
    skyline(g, 110, ((12, 22, 46), (34, 14, 30), (92, 16, 38), (108, 12, 52)), "plum", "#FFE03D")


@sym("1f309", "bridge at night: a deep indigo card with a glowing orange suspension bridge, a crescent moon, stars and shimmering water")
def _(g):
    card(g, [(0, "#14164F"), (55, "#3A3FB5"), (85, "#9E5CFF")])
    for x, y in ((24, 26), (50, 20), (106, 26), (100, 38)):
        I(g, Shape().disc(x, y, 1.5), "#FFFCE0")
    P(g, "M 83 18 C 75 19 70 26 71.5 33.5 C 73 39 79.5 42.5 86 40 C 79.5 39 76.5 33.5 77.5 28 C 78.3 23 81.5 20 86 19 C 85 18.3 84 18 83 18 Z", "cream", sh=False)
    P(g, rr(10, 88, 108, 28, 2), "navy", sh=False, clip=CARD)
    for x in (34, 94):
        P(g, rr(x, 40, 7, 52, 2), "orange", sh=False, clip=CARD)
        P(g, rr(x - 2, 56, 11, 4, 2), "orange", sh=False, clip=CARD)
    spans = (
        ((8, 82), (24, 84), (37.5, 42), (0.3, 0.65)),
        ((37.5, 42), (67.5, 98), (97.5, 42), (0.16, 0.32, 0.5, 0.68, 0.84)),
        ((97.5, 42), (110, 84), (120, 82), (0.35, 0.7)),
    )
    for (x0, y0), (x1, y1), (x2, y2), ts in spans:
        for t in ts:
            mt = 1 - t
            px = mt * mt * x0 + 2 * mt * t * x1 + t * t * x2
            py = mt * mt * y0 + 2 * mt * t * y1 + t * t * y2
            I(g, f"M {f(px)} 82 V {f(py)}", "#FFB35C", w=1.1, op=0.85, clip=CARD)
    I(g, "M 8 82 Q 24 84 37.5 42 Q 67.5 98 97.5 42 Q 110 84 120 82", "#FF8C24", w=2.4, clip=CARD)
    P(g, rr(8, 82, 112, 6, 2), "orange", sh=False, clip=CARD)
    for x, w in ((24, 18), (60, 26), (96, 16)):
        I(g, rr(x, 100, w, 2.6, 1.3), "#FFB35C", op=0.7, clip=CARD)


@sym("2668", "hot springs: a steaming blue pool in a violet rock rim with three curling periwinkle steam wisps rising above it")
def _(g):
    steam_ramp = dict(highlight="#DCE3FA", core="#B8C4F0", falloff="#8FA2E0", deep="#6A7DC2", bounce="#9CA8FF")
    for x in (40, 64, 88):
        L(g, f"M {x} 60 C {x - 12} 48 {x + 12} 40 {x} 28 C {x - 8} 20 {x + 6} 14 {x} 9", 7, steam_ramp, sh=False)
    # tabletop-tilted pool: rock basin ellipse with a front wall, water surface inset (spec 25.2 tilt)
    P(g, "M 8 86 C 8 70 120 70 120 86 V 98 C 120 118 8 118 8 98 Z", "rock", bbox=(8, 70, 120, 116))
    P(g, ell(64, 86, 46, 12), "glass", sh=False, bbox=(18, 74, 110, 98), crown=0.7)
    I(g, "M 40 88 C 52 84 76 84 88 88", "#E0FBFF", w=1.6, op=0.7)


@sym("26f2", "fountain: a steel two-tier fountain with blue water in the basins and jets arcing from the top")
def _(g):
    P(g, ell(64, 100, 56, 15), "steel", bbox=(8, 85, 120, 115))
    P(g, ell(64, 98, 46, 9), "glass", sh=False)
    P(g, rr(58, 52, 12, 50, 4), "steel", sh=False)
    P(g, ell(64, 58, 26, 8), "steel", sh=False)
    P(g, ell(64, 56, 20, 4.5), "glass", sh=False)
    for dx in (-34, -20, 20, 34):
        L(g, f"M 64 54 C {64 + dx * 0.3} 14 {64 + dx} 22 {64 + dx * 1.15} 92", 4, "glass", sh=False)
    L(g, "M 64 54 V 24", 5, "glass", sh=False)


@sym("26fa", "tent: a teal front-view tent with a yellow stripe, a dark open doorway, a centre pole and a little flag")
def _(g):
    P(g, ell(64, 112, 56, 8), "green", sh=True)
    I(g, "M 64 36 V 8", "#5C678F", w=2.4)
    P(g, rpoly([(6, 112), (64, 24), (122, 112)], 7), "teal", bbox=(6, 24, 122, 112), gloss=True)
    P(g, rpoly([(64, 48), (40, 112), (88, 112)], 4), "plum", sh=False, flat=True)
    P(g, rpoly([(64, 48), (56, 112), (72, 112)], 2), "navy", sh=False, flat=True)
    P(g, rpoly([(64, 8), (82, 13), (64, 19)], 1.5), "yellow", sh=False, flat=True)
    I(g, "M 42 78 L 64 40 L 86 78", "#FFE03D", w=4, op=0.9)


@sym("1f3a0", "carousel horse: a leaping pearl horse with a pink mane and tail on a golden pole, a red saddle, gold hooves, a red canopy cap and a gold base")
def _(g):
    L(g, "M 64 20 V 116", 5, "gold")
    P(g, rpoly([(34, 22), (94, 22), (64, 5)], 4), "red", sh=False)
    P(g, ell(64, 117, 24, 5), "gold", sh=False)
    far = dict(highlight="#D4DCF5", core="#B0BCE6", falloff="#7F8FC4", deep="#526094", bounce="#9CA8FF")
    g.xf = mm(T(1, 5), S(0.94, 0.94, 64, 64))

    def leg(pts, ramp):
        L(g, "M " + " L ".join(f"{x} {y}" for x, y in pts), 8, ramp, hem=True, sh=False)
        (x0, y0), (x1, y1) = pts[-2:]
        q = math.hypot(x1 - x0, y1 - y0)
        L(g, f"M {x1} {y1} l {f((x1 - x0) / q * 2)} {f((y1 - y0) / q * 2)}", 8.4, "gold", sh=False, flat=True)

    leg([(50, 74), (47, 90), (54, 100)], far)
    leg([(86, 74), (84, 92), (92, 101)], far)
    L(g, "M 98 60 C 114 60 116 78 109 92", 8, "pink", sh=False)
    leg([(44, 72), (30, 82), (35, 95)], "pearl")
    leg([(94, 70), (102, 86), (112, 95)], "pearl")
    horse = smooth_d([(37, 21), (46, 24), (54, 38), (66, 51), (84, 51), (98, 56), (102, 68), (94, 80), (74, 79), (56, 83), (42, 79), (36, 66),
                      (38, 50), (32, 48), (24, 52), (17, 49), (17, 42), (26, 32), (33, 24)], closed=True)
    P(g, rpoly([(35, 27), (36, 12), (45, 26)], 2), "pearl", hem=True, sh=False)
    P(g, horse, "pearl", hem=True, bbox=(16, 20, 102, 84))
    L(g, "M 43 22 C 51 28 55 42 63 50", 7.5, "pink", sh=True)
    I(g, ell(31, 34, 2.3, 2.9), INKC)
    I(g, Shape().disc(20.5, 44.5, 1.2), "#8794C8")
    I(g, "M 23 48.5 Q 26 48 28 46", "#8794C8", w=1.6)
    L(g, "M 72 56 V 78", 4, "red", sh=False, clip=horse)
    P(g, "M 60 50 Q 72 54 84 48 Q 88 48 87 54 Q 84 65 72 65 Q 60 65 58 55 Q 57 50 60 50 Z", "red", sh=True, bbox=(57, 47, 88, 66))
    g.xf = None


@sym("1f6dd", "playground slide: a blue ladder and platform on the left and an orange curved slide sweeping down to the right")
def _(g):
    P(g, rr(8, 112, 112, 6, 3), "green", sh=False)
    for x in (14, 40):
        P(g, rr(x, 34, 5, 80, 2), "blue", sh=False)
    for y in range(48, 110, 14):
        P(g, rr(14, y, 31, 4.5, 2), "blue", sh=False)
    P(g, rr(8, 28, 52, 8, 4), "blue")
    L(g, "M 54 40 C 78 40 80 86 114 102", 20, "orange", sh=True)
    L(g, "M 54 33 C 82 33 86 78 116 94", 4.5, "red", sh=False)


@sym("1f3a1", "ferris wheel: a red rim with steel spokes and colourful hanging cars on a steel A-frame support")
def _(g):
    for x in (24, 104):
        L(g, f"M 64 58 L {x} 116", 6, "steel", sh=True)
    P(g, rr(14, 114, 100, 5, 2), "steel", sh=False)
    L(g, circle_d(64, 58, 44), 6, "red", bbox=(14, 8, 114, 108), sh=True)
    sh_ = Shape()
    for i in range(12):
        a = math.radians(i * 30)
        sh_.line(64, 58, 64 + 44 * math.cos(a), 58 + 44 * math.sin(a), 2.6)
    P(g, sh_, "steel", sh=False, flat=True)
    cols = ("yellow", "blue", "pink", "green", "orange", "purple", "yellow", "teal")
    for i in range(8):
        a = math.radians(i * 45 + 22.5)
        x, y = 64 + 44 * math.cos(a), 58 + 44 * math.sin(a)
        P(g, rr(x - 7, y - 1, 14, 12, 4), cols[i], sh=True, flat=True)
    P(g, circ(64, 58, 8), "gold", sh=False)


@sym("1f3a2", "roller coaster: a red track looping over hills on steel supports with a blue car full of riders cresting the first hill")
def _(g):
    pts = [(8, 108), (17, 70), (35, 50), (52, 68), (59, 92), (69, 102), (79, 86), (88, 52), (101, 40), (114, 54), (120, 84)]
    for x, y in pts[1:]:
        I(g, f"M {x} {y} V 116", "#92A0C4", w=2.8)
    I(g, "M 6 116 H 122", "#5C678F", w=3)
    L(g, catmull(pts), 7, "red", sh=True, flat=True)
    g.xf = mm(T(35, 52), R(6, 0, 0))
    for x in (-13, 5):
        L(g, f"M {x - 6} -30 L {x - 2} -20 M {x + 7} -31 L {x + 3} -20", 3.6, "skin", sh=False, flat=True)
        P(g, circ(x, -27, 7), "skin", sh=False)
    P(g, "M -24 -23 H 10 Q 25 -21 26 -11 Q 26 -7 21 -7 H -20 Q -24 -7 -24 -11 Z", "blue", sh=True, bbox=(-24, -23, 26, -7))
    P(g, rr(-22, -16, 40, 3.6, 1.8), "yellow", sh=False, flat=True)
    for x in (-13, 14):
        P(g, circ(x, -6, 5.5), "slate", sh=False)
        P(g, circ(x, -6, 2), "steel", sh=False)
    g.xf = None


@sym("1f488", "barber pole: a glass cylinder with diagonal red and blue stripes on pearl, capped with steel top and bottom plates and a ball")
def _(g):
    cyl = rr(42, 24, 44, 82, 3)
    P(g, circ(64, 13, 7.5), "steel", sh=False)
    P(g, cyl, "pearl", hem=True, bbox=(42, 24, 86, 106))
    # the stripes repeat past both ends so every corner of the tube is covered
    for k, x0 in enumerate(range(42, 140, 19)):
        P(g, poly_d([(x0, 24), (x0 + 13, 24), (x0 - 37, 106), (x0 - 50, 106)]), ("red", "blue")[k % 2], sh=False, clip=cyl, flat=True)
    HL(g, "M 50 36 V 94", 4, 0.55)
    P(g, rr(36, 17, 56, 13, 6), "steel")
    P(g, rr(36, 104, 56, 14, 6), "steel")


@sym("1f3aa", "circus tent: a red-and-pearl striped big top with a striped cone roof, a yellow flag on the point and a purple curtained entrance")
def _(g):
    P(g, rr(14, 74, 100, 42, 4), "red", bbox=(14, 74, 114, 116))
    body = rr(14, 74, 100, 42, 4)
    for i in range(0, 8, 2):
        P(g, rr(14 + i * 12.5, 74, 12.5, 42, 0), "pearl", sh=False, clip=body, flat=True)
    roof = rpoly([(4, 80), (64, 24), (124, 80)], 4)
    P(g, roof, "red", bbox=(4, 24, 124, 80), gloss=True)
    for i in range(0, 8, 2):
        x0, x1 = 4 + i * 15, 4 + (i + 1) * 15
        P(g, poly_d([(64, 24), (x1, 84), (x0, 84)]), "pearl", sh=False, clip=roof, flat=True)
    I(g, "M 64 24 V 8", "#5C678F", w=2.4)
    P(g, rpoly([(64, 6), (84, 11), (64, 17)], 1.5), "yellow", sh=False, flat=True)
    P(g, "M 52 116 V 94 Q 52 82 64 82 Q 76 82 76 94 V 116 Z", "purple", sh=False, flat=True)
    I(g, "M 64 84 V 116", "#2D1236", w=1.8, op=0.6)
