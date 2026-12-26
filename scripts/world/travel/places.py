"""Religious buildings, geography, maps and scenic places (40)."""
import math
from objlib import *
from reg import sym
from animals.kit import smooth_d
from travel.sky import crescent_d, umb_canopy, moon_face_feats  # noqa: F401
from travel.build import cross_d_, shingles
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
# Inland seas are plain ovals: their real coastlines read as scribbles at this size
BLACK_SEA = [(34.5 + 6.5 * math.cos(math.tau * i / 12), 43.4 + 2.7 * math.sin(math.tau * i / 12)) for i in range(12)]
CASPIAN = [(51 + 3.6 * math.cos(math.tau * i / 12), 42 + 4.6 * math.sin(math.tau * i / 12)) for i in range(12)]
# Too narrow for an outline of their own: centre lines with a stroke width
RED_SEA = ([(33.4, 28), (35.8, 24), (38.8, 19), (42.8, 13.4), (48, 13), (56, 14)], 3.4)
CUBA = ([(-84, 22.4), (-80, 22.6), (-76.5, 20.8)], 2.2)
HISPANIOLA = ([(-71.6, 18.9), (-69.4, 18.6)], 2.8)
LUZON = [(120.3, 18.5), (122.2, 18.2), (121.8, 15.5), (124, 13), (121.5, 13.6), (120, 16)]
MINDANAO = [(122, 7.4), (124.5, 8.8), (126.3, 8), (125.6, 6), (123.8, 6.6)]
SULAWESI = [(121.4, -4.6), (121, -1.4), (122.2, 0.8), (125.6, 1.5), (123, -0.8), (123.6, -4)]
JAVA = [(109, -6.8), (112, -6.8), (115, -8.2), (110, -8)]
NZ_NORTH = [(173, -35), (175.6, -37), (178.4, -38), (176.6, -40.6), (174.4, -39)]
NZ_SOUTH = [(171.5, -42), (172.4, -43.8), (169.6, -46.4), (167, -45.6)]


def ortho(pts, lon0, lat0, snap=None):
    """Orthographic projection; points past the horizon slide to the limb so a coastline can wrap over the edge.
    `snap` = (a0, a1): points close to the limb between these angles slide there too, or the coast hugs it as a hairline."""
    out = []
    p0 = math.radians(lat0)
    for lon, lat in pts:
        dl, p = math.radians(lon - lon0), math.radians(lat)
        x = math.cos(p) * math.sin(dl)
        y = math.cos(p0) * math.sin(p) - math.sin(p0) * math.cos(p) * math.cos(dl)
        if math.sin(p0) * math.sin(p) + math.cos(p0) * math.cos(p) * math.cos(dl) < 0:
            q = math.hypot(x, y) or 1.0
            x, y = x / q * 1.02, y / q * 1.02
        elif snap and math.hypot(x, y) > 0.94 and snap[0] < math.degrees(math.atan2(-y, x)) < snap[1]:
            q = math.hypot(x, y)
            x, y = x / q * 1.02, y / q * 1.02
        out.append((64 + 56 * x, 64 - 56 * y))
    return out


def globe(g, lon0, lat0, conts, waters=(), limb=None, snap=None):
    # `limb`: the angles between which land reaches the rim; the ocean ends 1.5 under it there (spec 12.10)
    ocean = OCEAN
    if limb:
        a0, a1 = limb
        ocean = f"{arc(64, 64, 56, a1, a0 + 360)} {arc(64, 64, 54.5, a0, a1).replace('M', 'L', 1)} Z"
    P(g, ocean, "blue", bbox=(8, 8, 120, 120), crown=0.5)
    for pts, ramp in conts:
        # stroke width 1.6 rounds the coast corners that catmull leaves tight
        shape = Shape().stroke(catmull(ortho(pts[0], lon0, lat0)), pts[1]) if isinstance(pts, tuple) else Shape().fill(blob(ortho(pts, lon0, lat0, snap)), 1.6)
        P(g, shape, ramp, sh=False, clip=OCEAN, bbox=(8, 8, 120, 120), flat=True)
    if waters:
        sea_ = Shape()
        for pts in waters:
            if isinstance(pts, tuple):
                sea_.stroke(catmull(ortho(pts[0], lon0, lat0)), pts[1])
            else:
                sea_.fill(blob(ortho(pts, lon0, lat0)))
        # the ocean's own ramp and bbox, so inland water has the exact colour of the sea around it
        P(g, sea_, "blue", sh=False, clip=OCEAN, bbox=(8, 8, 120, 120), crown=0.5)


@sym("1f30d", "a blue sphere with green Africa below lime Europe and Asia, the Red Sea, Black Sea and Caspian open between them")
def _(g):
    globe(g, 17, 14, [(EURASIA, "lime"), (SCANDINAVIA, "lime"), (BRITAIN, "lime"), (AFRICA, "green"), (MADAGASCAR, "green")],
          (RED_SEA, BLACK_SEA, CASPIAN), limb=(-76.5, -8.5))


@sym("1f30e", "a blue sphere with green North America, Cuba and Hispaniola above a lime South America")
def _(g):
    globe(g, -85, 10, [(N_AM, "green"), (GREENLAND, "green"), (S_AM, "lime"), (CUBA, "green"), (HISPANIOLA, "green")])


@sym("1f30f", "a blue sphere with a large green Asia, the island chains of Indonesia, the Philippines and Japan, and lime Australia and New Zealand")
def _(g):
    globe(g, 116, 8, [(EURASIA, "green"), (JAPAN_FAR, "green"), (BORNEO, "green"), (SUMATRA, "green"), (JAVA, "green"),
                      (SULAWESI, "green"), (LUZON, "green"), (MINDANAO, "green"), (NEW_GUINEA, "lime"), (AUSTR, "lime"), (NZ_NORTH, "lime"), (NZ_SOUTH, "lime")], limb=(-164, -118), snap=(-170, -118))


@sym("1f310", "globe with meridians: a blue sphere crossed by bold white latitude and longitude lines")
def _(g):
    P(g, OCEAN, "blue", bbox=(8, 8, 120, 120))
    lines = Shape().stroke(ell(64, 64, 29, 54), 4.8).stroke("M 64 8 V 120", 4.8).stroke("M 8 64 H 120", 4.8)
    lines.stroke("M 14 37 Q 64 49 114 37", 4.8).stroke("M 14 91 Q 64 79 114 91", 4.8)
    I(g, lines, "#E6FCFF", clip=OCEAN)


@sym("1f5fa", "world map: a folded sky-blue paper map with green and lime continents in their real outlines, two crease lines and a red route from South America to a pin in Asia")
def _(g):
    c = rr(8, 22, 112, 84, 8)
    P(g, c, "glass", bbox=(8, 22, 120, 106))

    def flat(pts):
        # Mercator, stretched a quarter in height so the land fills the sheet
        return [(13 + (lon + 168) * 0.298, 77.5 - 21.5 * math.log(math.tan(math.pi / 4 + math.radians(min(lat, 74)) / 2))) for lon, lat in pts]

    for pts, ramp in ((N_AM, "green"), (GREENLAND, "green"), (S_AM, "lime"), (EURASIA, "lime"), (SCANDINAVIA, "lime"), (BRITAIN, "lime"), (AFRICA, "green"),
                      (MADAGASCAR, "green"), (JAPAN_FAR, "lime"), (SUMATRA, "lime"), (BORNEO, "lime"), (NEW_GUINEA, "green"), (AUSTR, "green")):
        P(g, Shape().fill(blob(flat(pts)), 0.8), ramp, sh=False, clip=c, bbox=(8, 22, 120, 106), flat=True)
    for x in (45, 83):
        I(g, f"M {x} 22 V 106", "#2B62F0", w=1.8, op=0.25, clip=c)
        I(g, f"M {x + 1.5} 22 V 106", "#FFFFFF", w=1.6, op=0.45, clip=c)
    I(g, "M 50 77 Q 60 67 70 74 Q 84 83 96 50", "#FF4545", w=2.2, op=0.9, clip=c)
    P(g, "M 96 52 C 92 45 84 40 84 31 C 84 24 89 19 96 19 C 103 19 108 24 108 31 C 108 40 100 45 96 52 Z", "red", sh=True, bbox=(84, 19, 108, 52), shadow=PAPER_SHADE)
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
    # one diamond cut in two: a rounded triangle per half would notch the waist
    needle = rpoly([(64, 22), (74, 64), (64, 106), (54, 64)], 2)
    P(g, needle, "steel", sh=False, bbox=(54, 64, 74, 106))
    P(g, "M 50 18 H 78 V 64 H 50 Z", "red", sh=False, bbox=(54, 22, 74, 64), clip=needle)
    g.xf = None
    I(g, Shape().disc(64, 64, 5), "#E38D1E")
    HL(g, arc(64, 64, 50, 205, 255), 3, 0.6)


# ----------------------------------------------------------------- religious
def mullions(g, rects, transom=False):
    """Glazing bars edge to edge, like the windows of 1f3e0. A transom makes the bars a cross: churches only."""
    for x, y, w, h in rects:
        bars = f"M {f(x + w / 2)} {f(y)} V {f(y + h)}" + (f" M {f(x)} {f(y + h * 0.45)} H {f(x + w)}" if transom else "")
        I(g, bars, "#FBFAFF", w=1.5, op=0.85, clip=rr(x, y, w, h, 5))


def dome_ribs(g, d, cx, top, base, rx, color):
    for k in (-0.55, 0.55):
        x = cx + rx * k
        I(g, f"M {cx} {top} C {f(cx + rx * k * 0.75)} {f(top + (base - top) * 0.12)} {f(x)} {f(top + (base - top) * 0.55)} {f(x)} {base}", color, w=1.8, op=0.3, clip=d)


def door_leaves(g, d, top, base):
    I(g, f"M 64 {top} V {base}", "#6E3A26", w=1.6, op=0.6, clip=d)
    I(g, Shape().disc(67.4, base - 14, 1.5), "#FFCF38")


@sym("26ea", "church: a cream church with a central steeple and tiled blue spire, a golden cross, a round rose window with spokes, an arched double door and low side wings with tiled red roofs")
def _(g):
    for x in (10, 86):
        # the inner end runs well under the nave, so its rounded foot leaves no nick at the ground line
        P(g, rr(10 if x == 10 else 80, 78, 38, 38, 3), "cream", bbox=(x, 78, x + 32, 116))
        roof = rpoly([(x - 4, 82), (x + 36, 82), (x + 16, 62)], 3)
        P(g, roof, "red")
        shingles(g, roof, (69.5, 75.5), 8, "red", x=x + 16, half=20, w=1.3)
        win = (x + (9 if x == 10 else 13), 90, 10, 14)
        windows(g, [win], r=5)
        mullions(g, [win], transom=True)
    nave = "M 43 50 H 85 Q 88 50 88 53 V 116 H 40 V 53 Q 40 50 43 50 Z"
    for ramp, clip in (("red", rpoly([(82, 82), (122, 82), (102, 62)], 3)), ("cream", "M 80 82 H 118 V 116 H 80 Z")):
        soft(g, Shape().fill(nave).tf(T(1, 1.8)), RAMPS[ramp]["deep"], 0.22, 1.6, clip=clip)
    P(g, nave, "cream", shadow=None)
    P(g, rr(52, 34, 24, 24, 2), "cream")
    P(g, Shape().fill(rr(62.0, 6, 4.0, 18, 1.5)).fill(rr(58, 9.5, 12, 3.6, 1.5)), "gold", sh=False, bbox=(58, 6, 70, 20))
    spire = rpoly([(48, 38), (80, 38), (64, 19)], 2.5)
    P(g, spire, "blue", gloss=True)
    shingles(g, spire, (26, 32), 8, "blue", half=16, w=1.3)
    windows(g, [(58, 40, 12, 12)], r=5)
    rose = circ(64, 67, 8)
    P(g, rose, "glass", sh=False)
    for a in (0, 60, 120):
        c_, s_ = 9 * math.cos(math.radians(a + 30)), 9 * math.sin(math.radians(a + 30))
        I(g, f"M {f(64 - c_)} {f(67 - s_)} L {f(64 + c_)} {f(67 + s_)}", "#FBFAFF", w=1.4, op=0.85, clip=rose)
    door = "M 54 116 V 96 Q 54 84 64 84 Q 74 84 74 96 V 116 Z"
    P(g, door, "wood", sh=False)
    door_leaves(g, door, 84, 116)


@sym("1f54c", "mosque: a ribbed teal central dome with a gold crescent, two tall banded pearl minarets with teal caps and gold balconies, a pearl hall with arched windows and a gold-framed doorway")
def _(g):
    for x in (8, 106):
        shaft = rr(x, 52, 14, 64, 3)
        P(g, shaft, "pearl", hem=True)
        for y in (75, 95):
            I(g, f"M {x} {y} H {x + 14}", "#A7B2DB", w=2, op=0.7, clip=shaft)
        P(g, rpoly([(x - 2, 56), (x + 16, 56), (x + 7, 26)], 2), "teal", gloss=True)
        P(g, rr(x - 3, 56, 20, 5, 2), "gold", sh=False)
    P(g, rr(30, 74, 68, 42, 3), "pearl", hem=True)
    I(g, "M 64 28 V 46", "#E38D1E", w=3)
    dome = "M 34 76 C 34 30 94 30 94 76 Z"
    P(g, dome, "teal", bbox=(34, 30, 94, 76), gloss=True)
    dome_ribs(g, dome, 64, 41, 76, 30, "#1D4BB8")
    P(g, Shape().fill(crescent_d(64, 20, 10, 69, 17, 8), 1), "gold", sh=False)
    P(g, circ(64, 36, 3.2), "gold", sh=False)
    windows(g, [(38, 84, 10, 16), (80, 84, 10, 16)], r=5)
    P(g, "M 51 116 V 96 Q 51 81 64 81 Q 77 81 77 96 V 116 Z", "gold", sh=False)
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
    P(g, tower, "orange", bbox=(33, 27, 95, 100), gloss=True, shadow=PAPER_SHADE)
    I(g, "M 64 26 C 55 48 52 62 50 100 H 78 C 76 62 73 48 64 26 Z", "#FFFFFF", op=0.16, clip=tower)
    for y in (42, 57, 72):
        I(g, f"M 30 {y} Q 64 {y + 5} 98 {y}", "#FFE03D", w=3.4, op=0.9, clip=tower)
    P(g, ell(64, 26, 15, 5.5), "gold", sh=False)
    P(g, circ(64, 18.5, 5), "gold", sh=False)
    P(g, drop_d(64, 14, 3.4), "gold", sh=False)
    P(g, "M 50 108 V 92 Q 50 78 64 78 Q 78 78 78 92 V 108 Z", "gold", sh=False)
    P(g, "M 54 108 V 93 Q 54 82 64 82 Q 74 82 74 93 V 108 Z", "plum", sh=False, flat=True)


@sym("1f54d", "synagogue: a cream building with a ribbed blue dome on the centre, stone cornices, a blue Star of David, paned windows on both wings and a wooden double door")
def _(g):
    wings, hall = rr(12, 62, 104, 54, 3), "M 41 40 H 87 Q 90 40 90 43 V 116 H 38 V 43 Q 38 40 41 40 Z"
    P(g, wings, "cream")
    I(g, "M 10 68 H 118", "#C98A55", w=1.8, op=0.45, clip=wings)
    P(g, hall, "cream")
    I(g, "M 36 48 H 92", "#C98A55", w=1.8, op=0.45, clip=hall)
    dome = "M 38 42 C 38 10 90 10 90 42 Z"
    P(g, dome, "blue", bbox=(38, 12, 90, 42), gloss=True)
    dome_ribs(g, dome, 64, 18, 42, 26, "#2D32A6")
    sh_ = Shape().stroke(poly_d([(64 + 12 * math.cos(math.radians(a)), 66 + 12 * math.sin(math.radians(a))) for a in (-90, 30, 150)]), 4.2)
    sh_ = sh_ + Shape().stroke(poly_d([(64 + 12 * math.cos(math.radians(a)), 66 + 12 * math.sin(math.radians(a))) for a in (90, 210, 330)]), 4.2)
    P(g, sh_, "blue", sh=False, flat=True)
    wins = [(20, 76, 12, 20), (96, 76, 12, 20)]
    windows(g, wins, r=5)
    mullions(g, wins)
    door = "M 54 116 V 98 Q 54 88 64 88 Q 74 88 74 98 V 116 Z"
    P(g, door, "wood", sh=False)
    door_leaves(g, door, 88, 116)


@sym("26e9", "Shinto shrine: a vermilion torii gate with two pillars on pearl footing stones, a red tie beam, a framed name tablet and a curved plum-black top lintel")
def _(g):
    for x in (28, 92):
        P(g, rr(x, 28, 10, 90, 2), "red")
        P(g, rr(x - 3, 112, 16, 7, 2), "pearl", hem=True, sh=False)
    P(g, rr(18, 52, 92, 9, 3), "red")
    lintel = "M 4 30 Q 64 46 124 30 L 118 20 Q 64 34 10 20 Z"
    P(g, lintel, "plum", gloss=True)
    # the joint between roof cap and lintel beam runs out through both ends
    I(g, "M 2 25 Q 64 40 126 25", "#8C5978", w=1.6, op=0.6, clip=lintel)
    P(g, rr(50, 36, 28, 18, 2), "red", sh=False)
    I(g, rr(53.2, 39.2, 21.6, 11.6, 1), "#9C1143", op=0.4)


@sym("1f54b", "Kaaba: a dark plum cube seen in three-quarter view with an embroidered gold band around the top, seams in the cloth and a panelled gold door on the front")
def _(g):
    # side and top run a little under the front face, or the background shows as a hairline along the edges
    side = poly_d([(86, 42.9), (110, 32), (110, 106), (88, 116), (86, 116)])
    P(g, side, "slate", sh=False, bbox=(88, 32, 110, 116))
    P(g, poly_d([(24, 43), (24, 42), (46, 32), (110, 32), (88, 42), (88, 43)]), "rock", sh=False, bbox=(24, 32, 110, 42))
    front = poly_d([(24, 42), (88, 42), (88, 116), (24, 116)])
    P(g, front, "plum", bbox=(24, 42, 88, 116))
    for x in (40, 74):
        I(g, f"M {x} 64 V 118", "#26111F", w=1.6, op=0.6, clip=front)
    I(g, "M 99 56 V 114", "#1E1129", w=1.6, op=0.6, clip=side)
    P(g, poly_d([(87, 54.5), (110, 44), (110, 54), (88, 64), (87, 64)]), "gold", sh=False, bbox=(88, 44, 110, 64))
    P(g, poly_d([(24, 54), (88, 54), (88, 64), (24, 64)]), "gold", sh=False)
    I(g, "M 24 56.4 H 88 L 110 46.4 M 24 61.6 H 88 L 110 51.6", "#A64E29", w=1.1, op=0.6, clip=poly_d([(24, 54), (88, 54), (110, 44), (110, 54), (88, 64), (24, 64)]))
    P(g, rr(52, 82, 14, 34, 2), "gold", sh=False)
    I(g, rr(55, 85.4, 8, 40, 1), "#A64E29", w=1.3, op=0.6, clip=rr(52, 82, 14, 34, 2))


# ----------------------------------------------------------------- geography
def ridge(px, py, w, h):
    """Crest line running down from a summit; the side to its right lies in shade."""
    return [(px + w * u, py + h * v) for u, v in ((0, 0), (0.05, 0.2), (-0.03, 0.36), (0.07, 0.58), (-0.01, 0.78), (0.06, 1))]


def shade_side(g, px, py, w, h, clip, color, op=0.3):
    I(g, poly_d(ridge(px, py, w, h) + [(px + w, py + h), (px + w, py)]), color, op=op, clip=clip)


def facets(g, polys, clip, color, op=0.3):
    for pts in polys:
        I(g, poly_d(pts), color, op=op, clip=clip)


def bank_d(lobes):
    """One outline over a left-to-right row of overlapping discs whose first and last stand on the same floor."""
    def cross(a, b):
        (x0, y0, r0), (x1, y1, r1) = a, b
        dx, dy = x1 - x0, y1 - y0
        q = math.hypot(dx, dy)
        m = (r0 * r0 - r1 * r1 + q * q) / (2 * q)
        h = math.sqrt(r0 * r0 - m * m)
        return x0 + (m * dx + h * dy) / q, y0 + (m * dy - h * dx) / q

    def ang(o, p):
        return math.degrees(math.atan2(p[1] - o[1], p[0] - o[0])) % 360

    cuts = [cross(a, b) for a, b in zip(lobes, lobes[1:])]
    out = []
    for i, o in enumerate(lobes):
        a0 = 90 if i == 0 else ang(o, cuts[i - 1])
        a1 = 450 if i == len(lobes) - 1 else ang(o, cuts[i])
        out.append(arc(*o, a0, a1, move=(i == 0)))
    return " ".join(out) + " Z"


@sym("1f3d4", "snow-capped mountain: a violet-slate mountain range with pearl snow caps on both peaks, a shaded right face on each and green foothills")
def _(g):
    back = rpoly([(48, 114), (92, 44), (124, 114)], 4)
    peak = rpoly([(4, 114), (50, 14), (100, 114)], 4)
    P(g, back, "purple", bbox=(48, 44, 124, 114))
    shade_side(g, 92, 44, 70, 70, back, "#401C8C")
    cap = rpoly([(92, 44), (103.4, 69), (98, 64), (92, 72), (85, 64), (76, 69.5)], [4, 1, 1, 1, 1, 1])
    P(g, cap, "pearl", hem=True, sh=False)
    shade_side(g, 92, 44, 70, 70, cap, "#8FA2E0", 0.35)
    P(g, peak, "rock", bbox=(4, 14, 100, 114), crown=0.6)
    shade_side(g, 50, 14, 96, 100, peak, "#3C3258")
    cap = rpoly([(50, 14), (72, 58), (63, 51), (56, 62), (48, 51), (41, 62), (29.8, 57.9)], [4, 1, 1, 1, 1, 1, 1])
    P(g, cap, "pearl", hem=True, sh=False)
    shade_side(g, 50, 14, 96, 100, cap, "#8FA2E0", 0.35)
    P(g, "M 12 118 C 2 118 2 109 12 107 C 40 99 90 99 116 106 C 126 109 126 118 116 118 Z", "green", sh=False, bbox=(4, 100, 124, 118))


@sym("26f0", "mountain: a brown peak in front of a violet one, each with a jagged ridge and a shaded right face, above green foothills")
def _(g):
    back, peak = rpoly([(46, 114), (86, 32), (124, 114)], 4), rpoly([(4, 114), (46, 20), (92, 114)], 4)
    P(g, back, "rock", bbox=(46, 32, 124, 114))
    shade_side(g, 86, 32, 76, 82, back, "#3C3258")
    P(g, peak, "brown", bbox=(4, 20, 92, 114), crown=0.6)
    shade_side(g, 46, 20, 88, 94, peak, "#54222D")
    P(g, "M 12 118 C 2 118 2 109 12 107 C 26 98 50 98 66 108 C 80 99 102 99 116 107 C 126 110 126 118 116 118 Z", "green", sh=False, bbox=(4, 100, 124, 118))


@sym("1f30b", "volcano: a brown cone with a glowing lava crater, orange lava flows spilling from the rim, three glowing embers and a grey-lavender smoke cloud rising out of it")
def _(g):
    glow(g, 64, 50, 30, "#FF832B", 0.35)
    cone = "M 9 116 Q 5 116 8 111 L 43 51 H 85 L 120 111 Q 123 116 119 116 Z"
    P(g, cone, "brown", bbox=(6, 50, 122, 116))
    I(g, "M 74 50 L 79 64 L 73 76 L 85 92 L 79 104 L 86 118 H 126 V 50 Z", "#54222D", op=0.3, clip=cone)
    P(g, ell(64, 51, 22, 7), "flame", sh=False, flat=True)
    smoke = Shape().disc(64, 45, 9).disc(57, 35, 11).disc(68, 24, 14).disc(84, 23, 11).disc(52, 24, 9)
    P(g, smoke, "storm", hem=True, sh=False, bbox=(43, 10, 95, 54))
    lava = Shape().fill("M 42 51 C 48 58 72 60 86 51 C 84 58 80 58 80 63 C 81 72 91 76 90 87 C 89 93 83 92 83 87 C 83 78 72 74 70 63 C 69 60 66 60 64 62 C 61 66 64 72 62 77 C 60 81 55 80 56 75 C 57 70 56 64 54 62 C 50 64 52 72 49 80 C 46 88 41 92 44 100 C 45 106 36 108 36 100 C 35 90 43 84 43 74 C 44 66 46 58 42 51 Z")
    P(g, lava, "flame", sh=False, flat=True, bbox=(36, 51, 92, 108))
    I(g, "M 44 52 C 54 60 74 60 84 52", "#FFE03D", w=3.4)
    for x, y in ((30, 34), (100, 38), (22, 54)):
        P(g, circ(x, y, 3.8), "fire", sh=False, flat=True)


@sym("1f5fb", "Mount Fuji: a blue cone with a shaded right face and a jagged pearl snow cap, a red rising sun beside it and a band of pearl cloud at its foot")
def _(g):
    P(g, circ(92, 34, 14), "red", bbox=(78, 20, 106, 48))
    cone = "M 14 116 C 32 98 43 56 54 36 Q 55 34 57 34 H 71 Q 73 34 74 36 C 85 56 96 98 114 116 Z"
    P(g, cone, "blue", bbox=(6, 34, 122, 116), crown=0.5)
    shade_side(g, 66, 34, 80, 78, cone, "#2D32A6", 0.26)
    cap = "M 43.4 58 C 47 49 50.5 42.5 54 36 Q 55 34 57 34 H 71 Q 73 34 74 36 C 77.5 42.5 81 49 84.6 58 L 78 55 L 72 69 L 64 57 L 56 71 L 50 56 Z"
    P(g, cap, "pearl", hem=True, sh=False, clip=cone)
    # the cap is wider than the cone it is clipped to, so its shade follows the cone's own edge
    edge = [bez((74, 36), (85, 56), (96, 98), (114, 116), t / 20) for t in range(9)]
    facets(g, (ridge(66, 34, 80, 78)[:4] + edge[::-1] + [(71, 34)],), cap, "#8FA2E0", 0.35)
    bank = bank_d(((16.5, 111.5, 8.5), (23, 106, 12), (43, 103, 13), (63, 108, 11), (83, 102, 14), (104, 107, 12), (111.5, 111.5, 8.5)))
    P(g, bank, "pearl", hem=True, sh=True, bbox=(8, 88, 120, 120), shadow=RAMPS["blue"]["deep"])


@sym("1f3d5", "camping: a wide orange tent with a dark opening and one flap folded back, a campfire on open grass and a green pine tree")
def _(g):
    P(g, ell(64, 104, 58, 14), "green", bbox=(6, 90, 122, 118))
    P(g, rr(100, 86, 8, 17, 2), "wood", sh=False)
    for y, w, h in ((90, 32, 30), (69, 28, 26), (49, 22, 25)):
        P(g, rpoly([(104, y - h), (104 + w / 2, y), (104 - w / 2, y)], 4), "green", sh=True)
    P(g, rpoly([(6, 106), (36, 32), (67, 106)], [5, 6, 5]), "orange", bbox=(6, 32, 67, 106), shadow=RAMPS["green"]["deep"])
    P(g, rpoly([(35, 54), (18, 106), (53, 106)], [2, 1.5, 1.5]), "plum", sh=False, flat=True)
    flap = dict(highlight="#FFD27A", core="#FFB347", falloff="#F78B2E", deep="#C2611F", bounce="#FF9E7A")
    P(g, rpoly([(35, 52), (54, 106), (42, 106)], [1, 2, 2]), flap, sh=False)
    L(g, "M 69 114 L 89 106 M 69 106 L 89 114", 5, "wood", sh=True, shadow=RAMPS["green"]["deep"])
    P(g, drop_d(79, 97, 10), "flame", sh=False, flat=True)
    P(g, drop_d(79, 101, 5.4), "fire", sh=False, flat=True)


@sym("1f3d6", "beach with umbrella: a red-and-pearl striped umbrella planted in the sand, with a foam-edged sea behind it and a yellow sun in the sky")
def _(g):
    card(g, [(0, "#8CE6FF"), (55, "#E4FAFF"), (100, "#FFF3C9")])
    P(g, circ(98, 33, 11), "yellow", sh=False, clip=CARD)
    # the sea ends just under the sand, or its blue shows as a fringe round the card's lower corners
    P(g, "M 0 66 H 128 V 87.5 C 118 91.5 104 93.5 90 89.5 C 62 81.5 24 81.5 0 97.5 Z", "blue", sh=False, clip=CARD, crown=0.2, bbox=(0, 66, 128, 120))
    for x, y in ((80, 74), (100, 80), (18, 76)):
        I(g, f"M {x} {y} q 6 -4 12 0", "#E6FCFF", w=2.4, op=0.85, clip=CARD)
    I(g, "M 0 96 C 24 80 62 80 90 88 C 104 92 118 90 128 86", "#E6FCFF", w=5, op=0.9, clip=CARD)
    P(g, "M 0 96 C 24 80 62 80 90 88 C 104 92 118 90 128 86 V 120 H 0 Z", "sand", sh=False, clip=CARD, bbox=(10, 82, 118, 116))
    soft(g, ell(66, 101, 17, 4.5), "#A8702E", 0.55, 1.6, clip=CARD)
    # the canopy shades sky and pole each in its own colour; without it the white panels fade into the sky
    tilt = mm(T(48, 42), R(-15, 0, 0))
    dome = "M -37 10 C -37 -14 -20 -24 0 -24 C 20 -24 37 -14 37 10 Q 28 3 19 9 Q 9.5 3 0 9 Q -9.5 3 -19 9 Q -28 3 -37 10 Z"
    shade = Shape().fill(dome).tf(mm(T(1, 1.8), tilt))
    soft(g, shade, RAMPS["blue"]["deep"], 0.22, 1.6, clip=CARD)
    L(g, "M 50 40 L 66 101", 5.5, "wood", sh=False)
    P(g, ell(66, 102, 9, 3.6), "sand", sh=False)
    soft(g, shade, RAMPS["wood"]["deep"], 0.22, 1.6, clip="M 47.3 40.7 L 52.7 39.3 L 68.7 100.3 L 63.3 101.7 Z")
    g.xf = tilt
    P(g, dome, "red", bbox=(-37, -24, 37, 10), sh=True, shadow=None)
    for x0, x1 in ((-19, -6), (6, 19)):
        P(g, f"M 0 -24 Q {x1 * 1.35} -16 {x1} 14 L {x0} 14 Q {x0 * 1.35} -16 0 -24 Z", "pearl", sh=False, clip=dome, flat=True)
    P(g, circ(0, -25, 3.2), "steel", sh=False)
    g.xf = None


@sym("1f3dc", "desert: two golden sand dunes, the far one with a shaded slope and the near one with wind ripples, under a hot orange sun with a ribbed green saguaro cactus")
def _(g):
    glow(g, 96, 34, 40, "#FFB326", 0.4)
    P(g, circ(96, 34, 16), "orange", bbox=(80, 18, 112, 50))
    back = "M 6 106 C 24 64 58 56 84 82 C 96 94 112 98 122 106 Q 128 118 114 118 H 14 Q 0 118 6 106 Z"
    front = "M 6 106 C 34 88 88 92 122 106 Q 128 118 114 118 H 14 Q 0 118 6 106 Z"
    P(g, back, "sand", bbox=(4, 62, 124, 118))
    I(g, "M 50 60 C 66 74 56 82 72 88 C 82 92 88 96 92 106 H 130 V 60 Z", "#A8702E", op=0.26, clip=back)
    P(g, front, "sand", sh=False, bbox=(4, 86, 124, 118), crown=0.2)
    for p in (((128, 110), (108, 102), (88, 98), (66, 101)), ((124, 116), (108, 109), (92, 106), (76, 108))):
        I(g, taper_d(*p, 2.4, 0.3), "#A8702E", op=0.35, clip=front)
    soft(g, ell(37, 107.5, 13, 3.4), "#A8702E", 0.5, 1.4, clip=front)
    trunk = "M 30 109 V 62 C 30 58.7 32.7 56 36 56 C 39.3 56 42 58.7 42 62 V 109 Z"
    P(g, Shape().fill(trunk).stroke("M 18 76 V 85 Q 18 89.5 23 89.5 H 36", 8).stroke("M 54 70 V 83 Q 54 87.5 49 87.5 H 36", 8), "green", bbox=(14, 56, 58, 108), sh=False)
    for x in (34, 38):
        I(g, f"M {x} 60 V 112", "#0D696B", w=1.3, op=0.4, clip=trunk)
    P(g, ell(36, 109, 9, 3.2), "sand", sh=False)


@sym("1f3dd", "desert island: a small sand island with a curved ringed palm trunk under a crown of six arching green fronds, with three coconuts, on a blue sea")
def _(g):
    P(g, "M 18 104 C 30 84 98 84 110 104 Z", "sand", bbox=(18, 84, 110, 104))
    pts = ((55.5, 100), (60, 72), (60, 52), (68, 33))
    trunk = taper_d(*pts, 11, 7.4)

    def frond(ex, ey, lift, w, **kw):
        mx, my = (68 + ex) / 2, (31 + ey) / 2 - lift
        P(g, f"M 67 31 Q {f(mx)} {f(my - w / 2)} {ex} {ey} Q {f(mx)} {f(my + w * 1.1)} 69 34 Z", "green", bbox=(20, 5, 116, 62), **kw)

    for ex in (52, 84):
        frond(ex, 8, 2, 11, sh=False)
    P(g, trunk, "wood", bbox=(50, 26, 76, 98))
    P(g, ell(55.5, 98.5, 9, 3), "sand", sh=False)
    for t in (0.2, 0.36, 0.52, 0.68, 0.84):
        x, y = bez(*pts, t)
        I(g, f"M {f(x - 7)} {f(y - 1.5)} Q {f(x)} {f(y + 2.5)} {f(x + 7)} {f(y - 2.5)}", "#6E3A26", w=1.6, op=0.5, clip=trunk)
    for ex, ey, lift in ((24, 28, 18), (112, 28, 18), (33, 56, 24), (102, 57, 24)):
        frond(ex, ey, lift, 13, sh=True)
    for x, y in ((62, 36), (74, 36.5), (68, 39)):
        P(g, circ(x, y, 4.8), "brown", sh=False)
    sea(g, 96, 23)


@sym("1f3de", "national park: a rounded scenic card with a sky-blue sky, violet mountains with shaded right faces, a winding blue river, green pine trees and a yellow sun")
def _(g):
    card(g, [(0, "#8CE6FF"), (60, "#C8F3FF"), (100, "#FFF3C9")])
    P(g, circ(92, 36, 10), "yellow", sh=False, clip=CARD)
    hills = "M 0 80 L 30 38 L 52 66 L 76 30 L 118 73.6 V 116 H 10 V 66 Z"
    P(g, hills, "rock", sh=False, clip=CARD, bbox=(0, 30, 128, 120))
    facets(g, (((30, 38), (34, 49), (29, 57), (37, 69), (33, 77), (40, 84), (52, 66)),
               ((76, 30), (80, 44), (73, 54), (83, 68), (77, 80), (82, 92), (118, 92), (118, 73.6))), hills, "#3C3258", 0.26)
    P(g, "M 0 120 V 84 C 40 72 80 80 128 92 V 120 Z", "green", sh=False, clip=CARD)
    P(g, "M 52 120 C 60 104 40 98 56 88 C 70 80 84 84 74 92 C 66 100 92 106 100 120 Z", "glass", sh=False, clip=CARD)
    for x, y, s in ((20, 104, 1.0), (30, 112, 0.8), (104, 100, 1.0), (92, 110, 0.8)):
        for dy, w in ((0, 22), (-12, 17), (-22, 12)):
            P(g, rpoly([(x, y + dy - 18 * s), (x + w / 2 * s, y + dy), (x - w / 2 * s, y + dy)], 2), "green", sh=False, clip=CARD)


# ----------------------------------------------------------------- scenic places
def on_card(x, y, w, h, m=1.5):
    """Whether a pane clears the card's edge and rounded corners by m, so none is sliced."""
    for px, py in ((x, y), (x + w, y), (x, y + h), (x + w, y + h)):
        qx, qy = max(30 - px, px - 98, 0), max(32 - py, py - 96, 0)
        if math.hypot(qx, qy) > 20 - m:
            return False
    return True


def towers(g, specs, ramp, win):
    for x, w, h, *roof in specs:
        top = 110 - h
        if roof:
            P(g, rr(x + w * 0.28, top - 4, w * 0.44, 7, 1), ramp, sh=False, bbox=(x, top - 8, x + w, 116))
        # the feet run below the card floor: rounded ones on it leave nicks of sky between the towers
        P(g, rr(x, top, w, h + 10, 2), ramp, sh=False, clip=CARD, bbox=(x, top, x + w, 116))
        panes = Shape()
        for yy in range(top + 6, 106, 9):
            for xx in range(x + 3, x + w - 4, 7):
                if (xx * 7 + yy * 3) % 5 != 0 and on_card(xx, yy, 3.4, 4.2):
                    panes.fill(rr(xx, yy, 3.4, 4.2, 0.8))
        I(g, panes, win, op=0.95, clip=CARD)


def skyline(g, blocks, win, pw=6.4, ph=7.4):
    """Few wide blocks, back to front: (x, width, top, ramp, roof, window columns, dark panes). A pane is dropped rather than sliced."""
    for n, (x, w, top, ramp, roof, cols, dark) in enumerate(blocks):
        box, rp = (x, min(top - 8, 52), x + w, 118), RAMPS[ramp] if isinstance(ramp, str) else ramp
        if roof == "mast":
            I(g, f"M {f(x + w / 2)} {top + 3} V {top - 10}", rp["core"], w=2.8)
        elif roof == "box":
            P(g, rr(x + w * 0.27, top - 6, w * 0.46, 10, 1.5), rp, sh=False, bbox=box)
        P(g, rr(x, top, w, 124 - top, 2.5), rp, sh=False, clip=CARD, bbox=box)
        spots = [(cx - pw / 2, top + 9 + j * (ph + 6)) for i, cx in enumerate(cols) for j in range(8) if (i, j) not in dark]
        panes = [(px, py) for px, py in spots if py + ph <= 108 and on_card(px, py, pw, ph, 3)
                 and not any(b[0] - 1.5 < px + pw and px < b[0] + b[1] + 1.5 and py + ph > b[2] - 7 for b in blocks[n + 1:])]
        if panes:
            I(g, " ".join(rr(px, py, pw, ph, 1.4) for px, py in panes), win, op=0.95, clip=CARD)


def card_glow(g, *a):
    """A sun's halo cut to the card, so none of it lights the background below."""
    glow(g, *a)
    cid = g.i("glow-card")
    g.defs.append(f'<clipPath id="{cid}"><path d="{CARD}" /></clipPath>')
    g.layers[-1] = g.layers[-1].replace(f"url(#{g.guard()})", f"url(#{cid})")


@sym("1f301", "foggy: a lavender-grey card with three soft banks of fog that hide the deck of a red suspension bridge, so only its two towers and the upper cables stand out")
def _(g):
    card(g, [(0, "#8F99C4"), (55, "#B4BCDB"), (100, "#99A2CC")])
    spans = (((8, 74), (24, 70), (38, 28)), ((38, 28), (64, 104), (90, 28)), ((90, 28), (104, 70), (120, 74)))
    hangers = []
    for (p0, p1, p2), ts in zip(spans, ((0.45, 0.72), (0.18, 0.34, 0.5, 0.66, 0.82), (0.28, 0.55))):
        for t in ts:
            x, y = ((1 - t) ** 2 * a + 2 * t * (1 - t) * b + t * t * c for a, b, c in zip(p0, p1, p2))
            hangers.append(f"M {f(x)} {f(y)} V 86")
    I(g, " ".join(hangers), "#C6587F", w=2.2, clip=CARD)
    I(g, "M 8 74 Q 24 70 38 28 Q 64 104 90 28 Q 104 70 120 74", "#C93A66", w=4.4, clip=CARD)
    for x in (32, 84):
        vgrad(g, rr(x, 22, 12, 90, 3), [(0, "#E8405F"), (45, "#D65A80"), (100, "#B48AB8")], 22, 100)
        I(g, rr(x + 3.3, 36, 5.4, 11, 2), "#A6AFD5")
    for color, lobes in (("#C3CBE7", ((6, 80, 22, 9), (34, 77, 22, 12), (66, 81, 24, 9), (98, 76, 26, 12), (124, 80, 14, 8))),
                         ("#D8DEF2", ((4, 96, 24, 12), (36, 97, 20, 8), (66, 93, 26, 12), (100, 97, 24, 9), (122, 96, 14, 8))),
                         ("#ECF0FA", ((14, 112, 26, 10), (48, 110, 24, 12), (82, 113, 24, 9), (112, 109, 22, 12)))):
        bank = Shape().fill(rr(-10, max(y for _, y, *_ in lobes), 150, 70, 0))
        for lobe in lobes:
            bank.fill(ell(*lobe))
        soft(g, bank, color, 1, 1.0, clip=CARD)


@sym("1f303", "night with stars: a deep indigo card with three yellow five-pointed stars and small star dots above a skyline of five dark navy blocks with a rooftop mast and a few large lit windows")
def _(g):
    card(g, [(0, "#14164F"), (45, "#3A3FB5"), (100, "#A58CF0")])
    I(g, " ".join(star_d(x, y, r_, 0.46, 5, r_ * 0.18) for x, y, r_ in ((29, 35, 8.5), (55, 27, 6.5), (97, 33, 9.5))), "#FFF3A8")
    I(g, sum((Shape().disc(x, y, 1.7) for x, y in ((75, 24), (109, 55), (20, 55), (75, 43))), Shape()), "#FFFCE0")
    near = dict(highlight="#2A2D86", core="#1E2068", falloff="#17184F", deep="#0F1038", bounce="#3A3FB5")
    far = dict(highlight="#4A4FCB", core="#33379F", falloff="#2A2D86", deep="#17184F", bounce="#5C4AD0")
    skyline(g, ((8, 24, 72, far, None, (21,), ()), (98, 22, 76, far, None, (107,), ((0, 2),)), (50, 30, 80, near, None, (65,), ()),
                (30, 24, 54, near, "box", (37, 47), ((0, 1), (1, 2), (1, 0))), (76, 24, 60, near, "mast", (83, 93), ((1, 1), (0, 2), (0, 0)))), "#FFE03D", 7, 8)


@sym("1f3d9", "cityscape: a sky-blue card with a yellow sun and a daytime skyline of three periwinkle towers behind two blue ones, with pale windows and a rooftop mast")
def _(g):
    card(g, [(0, "#8CE6FF"), (70, "#C8F3FF"), (100, "#FFFFFF")])
    P(g, circ(98, 32, 10), "yellow", sh=False, clip=CARD)
    rear = dict(highlight="#B9C3F8", core="#8F9DE8", falloff="#6E80D4", deep="#5464B0", bounce="#9CA8FF")
    skyline(g, ((8, 20, 70, rear, None, (), ()), (45, 26, 38, rear, "mast", (53, 63), ()), (86, 34, 62, rear, "box", (101, 111), ()),
                (20, 26, 56, "blue", "box", (28, 38), ()), (66, 26, 76, "blue", None, (74, 84), ())), "#E6FCFF")


@sym("1f304", "sunrise over mountains: a warm card with a yellow sun rising between grey-violet mountains with shaded right faces, behind plain purple foothills, under a pink-to-gold sky")
def _(g):
    card(g, [(0, "#B02E6E"), (45, "#FF8A5C"), (80, "#FFE082")])
    card_glow(g, 64, 80, 50, "#FFFCE0", 0.6)
    P(g, circ(64, 78, 20), "yellow", sh=False, clip=CARD)
    far = "M 10 81.7 L 24 56 L 44 80 L 62 60 L 86 88 L 104 66 L 118 85.8 V 116 H 10 Z"
    P(g, far, "rock", sh=False, clip=CARD, bbox=(0, 56, 128, 120))
    facets(g, (((24, 56), (28, 66), (23, 73), (30, 84), (28, 97.8), (44, 80)),
               ((62, 60), (66, 71), (60, 79), (68, 90), (66, 112.4), (86, 88)),
               ((104, 66), (107, 76), (101, 84), (109, 93), (108, 96.5), (118, 93.4), (118, 85.8))), far, "#3C3258", 0.3)
    near = "M 10 116 V 88 L 20 80 L 44 98 L 70 82 L 96 100 L 118 93.1 V 116 Z"
    P(g, near, "purple", sh=False, clip=CARD, crown=0.2, bbox=(0, 80, 128, 120))


@sym("1f305", "sunrise: a card with a big yellow sun half-risen over a blue sea, a golden sun path on the water and a pink-orange sky")
def _(g):
    card(g, [(0, "#DE3885"), (40, "#FF8A5C"), (70, "#FFE082")])
    card_glow(g, 64, 74, 50, "#FFFCE0", 0.6)
    P(g, circ(64, 74, 24), "yellow", sh=False, clip=CARD)
    P(g, "M 0 74 H 128 V 120 H 0 Z", "blue", sh=False, clip=CARD, crown=0.2)
    for y, w in ((80, 36), (88, 28), (96, 20), (104, 14)):
        I(g, rr(64 - w / 2, y, w, 3.4, 1.7), "#FFE082", op=0.85, clip=CARD)


@sym("1f306", "cityscape at dusk: a card with a violet-to-orange sky and a big orange half sun on the horizon between two groups of dark plum buildings with a few large yellow windows")
def _(g):
    card(g, [(0, "#401C8C"), (45, "#DE3885"), (85, "#FF9A5C")])
    P(g, circ(65, 97, 24), dict(RAMPS["orange"], highlight="#FFD27A", core="#FFAE3D", falloff="#FF7A2E"), sh=False, clip=CARD)
    hazy = dict(highlight="#8A3F86", core="#6E2F72", falloff="#5A2662", deep="#3B1A4E", bounce="#A0407E")
    skyline(g, ((38, 12, 84, hazy, None, (), ()), (78, 14, 90, hazy, None, (), ()), (8, 18, 76, "slate", None, (18,), ()), (104, 16, 80, "slate", None, (109,), ()),
                (58, 40, 107, "slate", None, (), ()), (38, 28, 102, "slate", None, (), ()),
                (20, 22, 54, "slate", "box", (31,), ((0, 1),)), (86, 20, 60, "slate", "mast", (96,), ((0, 2),))), "#FFE03D", 7.5, 8)


@sym("1f307", "sunset: a card with a huge yellow sun sinking between dark plum buildings under a crimson-to-golden sky")
def _(g):
    card(g, [(0, "#C9164B"), (50, "#FF6A3D"), (90, "#FFD27A")])
    card_glow(g, 64, 76, 52, "#FFFCE0", 0.5)
    P(g, circ(64, 78, 28), "yellow", sh=False, clip=CARD)
    towers(g, ((10, 24, 46, "box"), (34, 14, 30), (92, 16, 38), (108, 12, 52)), "plum", "#FFE03D")


@sym("1f309", "bridge at night: a deep indigo card with a glowing orange suspension bridge, a crescent moon, stars and the towers' reflections on dark water")
def _(g):
    card(g, [(0, "#14164F"), (55, "#3A3FB5"), (85, "#9E5CFF")])
    for x, y in ((24, 26), (50, 20), (106, 26), (110, 42)):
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
    for x in (37.5, 97.5):
        for y, w in ((96, 18), (102, 13), (108, 8)):
            I(g, rr(x - w / 2, y, w, 2.6, 1.3), "#FFB35C", op=0.7, clip=CARD)


@sym("2668", "hot springs: a steaming blue pool in a ring of uneven rounded violet stones with three thick curling periwinkle steam wisps rising from it")
def _(g):
    steam_ramp = dict(highlight="#C3CEF6", core="#98A8E8", falloff="#7486D2", deep="#5868B0", bounce="#9CA8FF")
    for x, y in ((38, 0), (64, -3), (90, 0)):
        L(g, f"M {x - 1} {60 + y} C {x - 11} {49 + y} {x + 13} {40 + y} {x} {28 + y} C {x - 7} {21 + y} {x - 5} {14 + y} {x + 1} {11 + y * 0.3}", 9, steam_ramp, sh=False)
    # tabletop-tilted pool (spec 25.2 tilt): far stones, water, near stones
    far = ((27, 76, 13, 8), (49, 71, 14, 7.5), (74, 70.5, 14, 7.5), (98, 75, 14, 8))
    near = ((113.5, 86, 7.5, 10), (15, 90, 9.5, 12), (103, 98, 12, 12.5), (33, 102, 14.5, 12), (84, 105.5, 14, 12.5), (58, 107, 15.5, 11.5))
    for x, y, rx, ry in far:
        P(g, ell(x, y, rx, ry), "rock", bbox=(x - rx, y - ry, x + rx, y + ry + 3))
    P(g, ell(64, 89, 51, 16), "glass", bbox=(13, 73, 115, 105), crown=0.7, shadow=None)
    I(g, "M 40 88 C 52 84 76 84 88 88", "#E0FBFF", w=1.8, op=0.8)
    for x, y, rx, ry in near:
        P(g, ell(x, y, rx, ry), "rock", bbox=(x - rx, y - ry, x + rx, y + ry + 3))


@sym("26f2", "fountain: a steel two-tier fountain with a fluted column, blue water in the basins and jets arcing from the top into rings of ripples")
def _(g):
    P(g, ell(64, 100, 56, 15), "steel", bbox=(8, 85, 120, 115))
    P(g, ell(64, 98, 46, 9), "glass", sh=False)
    ripples = Shape()
    for dx in (-34, -20, 20, 34):
        ripples.stroke(ell(64 + dx * 1.15, 94, 4.4, 1.7), 1.2)
    I(g, ripples.stroke(ell(64, 101, 9.5, 2.4), 1.2), "#E0FBFF", op=0.8, clip=ell(64, 98, 46, 9))
    column = "M 58 54 H 70 V 100 Q 64 103.5 58 100 Z"
    P(g, column, "steel", sh=False)
    for x in (62, 66):
        I(g, f"M {x} 54 V 104", "#5C678F", w=1.2, op=0.28, clip=column)
    P(g, ell(64, 58, 26, 8), "steel", sh=False)
    P(g, ell(64, 56, 20, 4.5), "glass", sh=False)
    for dx in (-34, -20, 20, 34):
        L(g, f"M 64 54 C {64 + dx * 0.3} 14 {64 + dx} 22 {64 + dx * 1.15} 92", 4, "glass", sh=False)
    L(g, "M 64 54 V 24", 5, "glass", sh=False)


@sym("26fa", "tent: a teal front-view tent with a yellow stripe running down both sides of a dark open doorway and a little yellow flag on a pole")
def _(g):
    P(g, ell(64, 112, 56, 8), "green", sh=True)
    I(g, "M 64 36 V 8", "#5C678F", w=2.4)
    cloth = rpoly([(6, 112), (64, 24), (122, 112)], 7)
    P(g, cloth, "teal", bbox=(6, 24, 122, 112), gloss=True)
    I(g, "M 18.8 118 L 64 40 L 109.2 118", "#FFE03D", w=4, op=0.9, clip=cloth)
    P(g, rpoly([(64, 48), (40, 112), (88, 112)], 4), "plum", sh=False, flat=True)
    P(g, rpoly([(64, 48), (56, 112), (72, 112)], 2), "navy", sh=False, flat=True)
    P(g, rpoly([(64, 8), (82, 13), (64, 19)], 1.5), "yellow", sh=False, flat=True)


@sym("1f3a0", "carousel horse: a leaping pearl horse with a pink mane and tail on a golden pole, a red saddle with girth and breast strap, gold hooves, a panelled red canopy cap and a gold base")
def _(g):
    L(g, "M 64 20 V 116", 5, "gold")
    canopy = rpoly([(34, 22), (94, 22), (64, 5)], 4)
    P(g, canopy, "red", sh=False)
    for x in (52, 76):
        I(g, f"M 64 5 Q {(x + 64) / 2} 14 {x} 24", "#9C1143", w=1.5, op=0.45, clip=canopy)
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
    P(g, horse, "pearl", hem=True, bbox=(16, 20, 102, 84), shadow=RAMPS["gold"]["deep"])
    L(g, "M 43 22 C 51 28 55 42 63 50", 7.5, "pink", sh=True, shadow=PAPER_SHADE)
    I(g, ell(31, 34, 2.3, 2.9), INKC)
    I(g, Shape().disc(20.5, 44.5, 1.2), "#8794C8")
    I(g, "M 23 48.5 Q 26 48 28 46", "#8794C8", w=1.6)
    saddle = "M 60 50 Q 72 54 84 48 Q 88 48 87 54 Q 84 65 72 65 Q 60 65 58 55 Q 57 50 60 50 Z"
    shade = Shape().fill(saddle).tf(T(1.1, 1.9))
    soft(g, shade, PAPER_SHADE, 0.22, 1.6, clip=horse)
    L(g, "M 72 56 V 86", 4, "red", sh=False, clip=horse, bbox=(57, 47, 88, 82))
    L(g, "M 62 55 Q 50 64 34 63", 3, "red", sh=False, clip=horse)
    soft(g, shade, RAMPS["red"]["deep"], 0.22, 1.6, clip="M 70 56 H 74 V 80 H 70 Z")
    P(g, saddle, "red", sh=True, bbox=(57, 47, 88, 66), shadow=None)
    g.xf = None


@sym("1f6dd", "playground slide: a blue ladder and platform on the left and an orange curved chute with a red side rail sweeping down to the right")
def _(g):
    P(g, rr(8, 112, 112, 6, 3), "green", sh=False)
    for x in (14, 40):
        P(g, rr(x, 34, 5, 80, 2), "blue", sh=False)
    for y in range(48, 110, 14):
        P(g, rr(14, y, 31, 4.5, 2), "blue", sh=False)
    P(g, rr(8, 28, 52, 8, 4), "blue")
    L(g, "M 54 40 C 78 40 80 86 114 102", 20, "orange", sh=True)
    # both side walls are offsets of the chute's centre line, so they keep to its edge
    pts = ((54, 40), (78, 40), (80, 86), (114, 102))
    outer, inner, rail = [], [], []
    for i in range(33):
        t = i / 32
        (x, y), (x0, y0), (x1, y1) = bez(*pts, t), bez(*pts, max(t - 0.01, 0)), bez(*pts, min(t + 0.01, 1))
        q = math.hypot(x1 - x0, y1 - y0)
        nx, ny = -(y1 - y0) / q, (x1 - x0) / q
        rail.append((x - nx * 7.8, y - ny * 7.8))
        lip = 10 - 2.4 * min(1, 5 * t, 5 * (1 - t))
        outer.append((x + nx * 10, y + ny * 10))
        inner.append((x + nx * lip, y + ny * lip))
    I(g, poly_d(outer + inner[::-1]), "#B82E42", op=0.45)
    L(g, poly_d(rail, close=False), 4.4, "red", sh=False)


@sym("1f3a1", "ferris wheel: a red rim with steel spokes and an inner ring, eight colourful windowed cars on a steel A-frame support")
def _(g):
    for x in (24, 104):
        L(g, f"M 64 58 L {x} 116", 6, "steel", sh=True)
    P(g, rr(14, 114, 100, 5, 2), "steel", sh=False)
    # one spoke per car, tucked under the rim
    sh_ = Shape().ring(64, 58, 25, 2)
    for i in range(8):
        a = math.radians(i * 45 + 22.5)
        sh_.line(64, 58, 64 + 44 * math.cos(a), 58 + 44 * math.sin(a), 2.6)
    P(g, sh_, "steel", sh=False, flat=True)
    L(g, circle_d(64, 58, 44), 6, "red", bbox=(14, 8, 114, 108), sh=True, shadow=RAMPS["steel"]["deep"])
    cols = ("yellow", "blue", "pink", "green", "orange", "purple", "yellow", "teal")
    for i in range(8):
        a = math.radians(i * 45 + 22.5)
        x, y = 64 + 44 * math.cos(a), 58 + 44 * math.sin(a)
        P(g, rr(x - 7, y - 1, 14, 12, 4), cols[i], sh=True, flat=True, shadow=RAMPS["red"]["deep"])
        I(g, rr(x - 4.6, y + 1.8, 9.2, 4.2, 1.4), "#FBFAFF", op=0.75)
    P(g, circ(64, 58, 8), "gold", sh=False)


@sym("1f3a2", "roller coaster: a red track running over two hills on evenly spaced steel posts, with two riders, each with an arm up, in a blue car cresting the first hill")
def _(g):
    # the first crest is flat enough for both wheels of the car to stand on it
    pts = [(8, 108), (16, 72), (24, 55.4), (35, 50), (47, 57.6), (53.5, 72), (59, 92), (69, 102), (79, 86), (88, 52), (101, 40), (114, 54), (120, 84)]
    # evenly spaced posts, each ending under the track above it
    curve = catmull(pts)
    under = curve + " H 124 V 122 H 8 Z"
    posts = Shape()
    for i in range(11):
        posts.stroke(f"M {f(16 + i * 10.4)} 30 V 116", 2.4)
    I(g, posts.stroke("M 8 101 H 119", 1.6), "#92A0C4", clip=under)
    I(g, "M 6 116 H 122", "#5C678F", w=3)
    L(g, curve, 7, "red", sh=True, flat=True)
    g.xf = mm(T(35, 52), R(6, 0, 0))
    for x, hair in ((-13, "brown"), (6, "plum")):
        L(g, f"M {x - 5} -20 L {x - 9} -32.5", 3.4, "skin", sh=False, flat=True)
        P(g, circ(x, -27, 7), "skin", sh=False)
        P(g, f"M {x - 7} -24 C {x - 8} -31 {x - 4} -34.4 {x + 1} -34 C {x + 5} -33.6 {x + 7} -31 {x + 6.8} -28 C {x + 3} -28 {x + 1} -29 {x - 1} -30 C {x - 1.5} -27 {x - 4} -24.5 {x - 7} -24 Z", hair, sh=False, flat=True)
    car = "M -24 -23 H 10 Q 25 -21 26 -11 Q 26 -7 21 -7 H -20 Q -24 -7 -24 -11 Z"
    P(g, car, "blue", sh=True, bbox=(-24, -23, 26, -7))
    P(g, rr(-30, -16, 62, 3.6, 0), "yellow", sh=False, flat=True, clip=car, bbox=(-24, -16, 26, -12.4))
    for x in (-13, 14):
        P(g, circ(x, -6, 5.5), "slate", sh=False)
        P(g, circ(x, -6, 2), "steel", sh=False)
    g.xf = None


@sym("1f488", "barber pole: a glass cylinder with diagonal red and blue stripes on pearl, capped with grooved steel plates at top and bottom and a ball")
def _(g):
    cyl = rr(42, 24, 44, 82, 3)
    P(g, circ(64, 13, 7.5), "steel", sh=False)
    P(g, cyl, "pearl", hem=True, bbox=(42, 24, 86, 106))
    # the stripes repeat past both ends so every corner of the tube is covered
    for k, x0 in enumerate(range(42, 140, 19)):
        P(g, poly_d([(x0, 24), (x0 + 13, 24), (x0 - 37, 106), (x0 - 50, 106)]), ("red", "blue")[k % 2], sh=False, clip=cyl, flat=True)
    HL(g, "M 50 36 V 94", 4, 0.55)
    for y, h, ly in ((17, 13, 25.4), (104, 14, 108.8)):
        cap = rr(36, y, 56, h, 6)
        P(g, cap, "steel")
        I(g, f"M 34 {ly} H 94", "#5C678F", w=1.5, op=0.45, clip=cap)


@sym("1f3aa", "circus tent: a red-and-pearl striped big top with a striped cone roof, a yellow flag on the point and a purple curtained entrance")
def _(g):
    P(g, rr(14, 74, 100, 42, 4), "red", bbox=(14, 74, 114, 116))
    body = rr(14, 74, 100, 42, 4)
    # the roof shades the red cloth and the white stripes each in its own colour
    roof = rpoly([(4, 80), (64, 24), (124, 80)], 4)
    shade = Shape().fill(roof).tf(T(1, 1.8))
    soft(g, shade, RAMPS["red"]["deep"], 0.22, 1.6, clip=body)
    # nine stripes: an odd count keeps both halves alike and puts one stripe behind the door
    for i in range(1, 9, 2):
        P(g, rr(14 + i * 100 / 9, 74, 100 / 9, 42, 0), "pearl", sh=False, clip=body, flat=True)
    soft(g, shade, PAPER_SHADE, 0.22, 1.6, clip=" ".join(rr(14 + i * 100 / 9, 74, 100 / 9, 42, 0) for i in range(1, 9, 2)))
    P(g, roof, "red", bbox=(4, 24, 124, 80), gloss=True, shadow=None)
    for i in range(1, 9, 2):
        x0, x1 = 4 + i * 120 / 9, 4 + (i + 1) * 120 / 9
        P(g, poly_d([(64, 24), (x1, 84), (x0, 84)]), "pearl", sh=False, clip=roof, flat=True)
    I(g, "M 64 26 V 8", "#5C678F", w=2.4)
    P(g, rpoly([(64, 6), (84, 11), (64, 17)], 1.5), "yellow", sh=False, flat=True)
    curtain = "M 52 116 V 94 Q 52 82 64 82 Q 76 82 76 94 V 116 Z"
    P(g, curtain, "purple", sh=False, flat=True)
    I(g, "M 64 80 V 118", "#2D1236", w=1.8, op=0.6, clip=curtain)
    for k in (-1, 1):
        I(g, f"M {64 + 2 * k} 80 Q {64 + 5 * k} 98 {64 + 6.5 * k} 118", "#401C8C", w=1.4, op=0.4, clip=curtain)
