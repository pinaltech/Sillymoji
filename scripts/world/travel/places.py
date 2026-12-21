"""Religious buildings, geography, maps and scenic places (40)."""
import math
from objlib import *
from reg import sym
from travel.sky import umb_canopy, moon_face_feats  # noqa: F401
from travel.build import cross_d_

OCEAN = circ(64, 64, 56)


def blob(pts):
    return catmull(pts, closed=True)


AFRICA = [(50, 52), (66, 48), (86, 56), (90, 70), (82, 84), (76, 104), (66, 112), (58, 96), (54, 76), (44, 64)]
EUROPE = [(46, 22), (62, 18), (82, 24), (86, 38), (72, 44), (58, 40), (46, 36)]
ASIA_E = [(92, 28), (114, 32), (118, 62), (102, 66), (94, 48)]
N_AM = [(26, 22), (58, 14), (80, 28), (70, 46), (54, 54), (42, 70), (30, 52), (20, 36)]
S_AM = [(56, 66), (78, 68), (86, 86), (72, 108), (62, 114), (54, 90)]
ASIA = [(30, 26), (68, 16), (104, 30), (116, 54), (98, 64), (82, 56), (68, 66), (54, 52), (36, 46)]
AUSTR = [(70, 86), (96, 80), (108, 94), (94, 108), (74, 104)]


def globe(g, conts):
    P(g, OCEAN, "blue", bbox=(8, 8, 120, 120), crown=0.5)
    for pts, ramp in conts:
        P(g, blob(pts), ramp, sh=False, clip=OCEAN, bbox=(8, 8, 120, 120), flat=True)
    HL(g, arc(64, 64, 46, 200, 250), 4, 0.5)


@sym("1f30d", "globe showing Europe and Africa: a glossy blue sphere with green and sand-coloured continents")
def _(g):
    globe(g, [(AFRICA, "green"), (EUROPE, "lime"), (ASIA_E, "green")])


@sym("1f30e", "globe showing the Americas: a glossy blue sphere with North and South America in green")
def _(g):
    globe(g, [(N_AM, "green"), (S_AM, "lime")])


@sym("1f30f", "globe showing Asia and Australia: a glossy blue sphere with a large green Asia and a small Australia")
def _(g):
    globe(g, [(ASIA, "green"), (AUSTR, "lime")])


@sym("1f310", "globe with meridians: a glossy blue sphere crossed by white latitude and longitude lines")
def _(g):
    P(g, OCEAN, "blue", bbox=(8, 8, 120, 120))
    for rx in (22, 44):
        I(g, Shape().stroke(ell(64, 64, rx, 54), 2.6), "#E6FCFF", op=0.85, clip=OCEAN)
    I(g, "M 64 10 V 118 M 10 64 H 118", "#E6FCFF", w=2.6, op=0.85, clip=OCEAN)
    for y, rx in ((36, 50), (92, 50)):
        I(g, f"M {64 - rx} {y} Q 64 {y + (6 if y < 64 else -6)} {64 + rx} {y}", "#E6FCFF", w=2.6, op=0.85, clip=OCEAN)
    HL(g, arc(64, 64, 46, 200, 250), 4, 0.5)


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
    P(g, drop_d(96, 48, 6), "red", sh=False)
    HL(g, "M 14 28 H 40", 3, 0.5)


@sym("1f5fe", "map of Japan: a sky-blue card with the green Japanese islands, Hokkaido at the top right and Kyushu at the lower left")
def _(g):
    c = rr(16, 10, 96, 108, 18)
    P(g, c, "glass", bbox=(16, 10, 112, 118))
    hok = [(80, 22), (96, 20), (104, 32), (92, 42), (80, 36)]
    hon = [(88, 50), (96, 58), (84, 68), (72, 76), (58, 84), (44, 86), (34, 92), (40, 80), (56, 72), (68, 62), (78, 52)]
    kyu = [(26, 94), (38, 92), (36, 108), (26, 106)]
    shi = [(48, 90), (62, 88), (60, 96), (48, 96)]
    for pts in (hok, hon, kyu, shi):
        P(g, blob(pts), "green", sh=False, clip=c, flat=False)
    HL(g, "M 24 18 H 46", 3, 0.5)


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
    for x in (10, 90):
        P(g, rr(x, 78, 28, 38, 3), "cream")
        P(g, rpoly([(x - 4, 82), (x + 32, 82), (x + 14, 62)], 3), "red")
        windows(g, [(x + 9, 90, 10, 14)], r=5)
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
    P(g, "M 34 76 C 34 30 94 30 94 76 Z", "teal", bbox=(34, 30, 94, 76), gloss=True)
    P(g, "M 64 32 C 56 24 62 12 70 12 C 64 16 64 26 72 28 C 70 30 66 31 64 32 Z", "gold", sh=False)
    windows(g, [(38, 84, 10, 16), (80, 84, 10, 16)], r=5)
    P(g, "M 54 116 V 96 Q 54 84 64 84 Q 74 84 74 96 V 116 Z", "plum", sh=False, flat=True)


@sym("1f6d5", "Hindu temple: a tall stepped orange shikhara tower with gold trim bands and a golden finial on a pearl portico with a dark doorway")
def _(g):
    P(g, rr(18, 98, 92, 18, 3), "pearl", hem=True)
    for i, (w, y) in enumerate(((78, 82), (66, 66), (54, 50), (42, 34), (30, 20))):
        P(g, rr(64 - w / 2, y, w, 18, 4), "orange", sh=(i == 0), gloss=(i == 0))
        P(g, rr(64 - w / 2 + 3, y + 12, w - 6, 3.5, 1.5), "gold", sh=False)
    P(g, drop_d(64, 14, 5), "gold", sh=False)
    P(g, "M 54 116 V 100 Q 54 90 64 90 Q 74 90 74 100 V 116 Z", "plum", sh=False, flat=True)
    for x in (26, 94):
        P(g, rr(x, 86, 8, 14, 2), "orange", sh=False)


@sym("1f54d", "synagogue: a cream building with a blue dome-topped centre, a blue Star of David, arched windows on both wings and a wooden door")
def _(g):
    P(g, rr(12, 62, 104, 54, 3), "cream")
    P(g, rr(38, 40, 52, 76, 3), "cream")
    P(g, "M 38 42 C 38 10 90 10 90 42 Z", "blue", bbox=(38, 12, 90, 42), gloss=True)
    sh_ = Shape().stroke(poly_d([(64 + 12 * math.cos(math.radians(a)), 66 + 12 * math.sin(math.radians(a))) for a in (-90, 30, 150)]), 4.2)
    sh_ = sh_ + Shape().stroke(poly_d([(64 + 12 * math.cos(math.radians(a)), 66 + 12 * math.sin(math.radians(a))) for a in (90, 210, 330)]), 4.2)
    P(g, sh_, "blue", sh=False, flat=True)
    windows(g, [(20, 76, 12, 20), (96, 76, 12, 20), (44, 50, 8, 12), (76, 50, 8, 12)], r=5)
    P(g, "M 54 116 V 98 Q 54 88 64 88 Q 74 88 74 98 V 116 Z", "wood", sh=False)


@sym("26e9", "Shinto shrine: a vermilion torii gate with two pillars, a red cross beam and a curved plum-black top lintel on pearl footing stones")
def _(g):
    for x in (28, 92):
        P(g, rr(x, 36, 10, 82, 3), "red")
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
    P(g, "M 52 116 L 98 40 L 124 86 V 116 Z", "purple", bbox=(52, 40, 124, 116))
    P(g, "M 4 116 L 50 16 L 70 52 L 82 74 L 96 116 Z", "rock", bbox=(4, 16, 96, 116), crown=0.6)
    P(g, "M 50 16 L 31 58 L 40 52 L 47 62 L 55 52 L 62 60 L 70 52 Z", "pearl", hem=True, sh=False)
    P(g, "M 98 40 L 86 62 L 93 58 L 99 66 L 106 58 L 111 62 Z", "pearl", hem=True, sh=False)
    P(g, "M 4 116 H 124 V 108 C 90 100 40 106 4 110 Z", "green", sh=False)


@sym("26f0", "mountain: a brown-violet twin-peaked mountain with a violet shadow face and green foothills")
def _(g):
    P(g, "M 44 116 L 84 30 L 124 116 Z", "rock", bbox=(44, 30, 124, 116))
    P(g, "M 2 116 L 46 24 L 90 116 Z", "brown", bbox=(2, 24, 90, 116), crown=0.6)
    I(g, "M 46 24 L 34 56 L 42 50 L 46 62 L 54 52 L 60 60 L 62 62 L 46 24", "#FFFFFF", op=0.0)
    P(g, "M 2 116 C 30 98 60 100 80 116 Z", "green", sh=False)
    P(g, "M 70 116 C 90 100 110 102 124 112 V 116 Z", "green", sh=False)


@sym("1f30b", "volcano: a brown cone with a glowing lava crater, orange lava streams down the sides and rising grey-lavender smoke puffs")
def _(g):
    for x, y, r_ in ((56, 22, 12), (72, 14, 13), (84, 26, 10)):
        P(g, circ(x, y, r_), "storm", hem=True, sh=False)
    glow(g, 64, 48, 30, "#FF832B", 0.35)
    P(g, "M 6 116 L 44 48 H 84 L 122 116 Z", "brown", bbox=(6, 48, 122, 116))
    P(g, ell(64, 48, 22, 7), "flame", sh=False, flat=True)
    P(g, "M 52 52 C 54 70 46 78 50 100 L 58 100 C 60 82 62 64 60 54 Z", "flame", sh=False, flat=True)
    P(g, "M 74 52 C 76 66 86 76 84 96 L 92 98 C 96 80 84 64 82 54 Z", "flame", sh=False, flat=True)
    for x, y in ((34, 32), (96, 34), (24, 52)):
        P(g, circ(x, y, 3.4), "fire", sh=False, flat=True)


@sym("1f5fb", "Mount Fuji: a blue cone with a pearl wavy snow cap, a red rising sun behind it and a band of pearl cloud at its foot")
def _(g):
    P(g, circ(92, 34, 14), "red", bbox=(78, 20, 106, 48))
    P(g, "M 2 116 C 28 100 42 56 54 34 H 74 C 86 56 100 100 126 116 Z", "blue", bbox=(2, 34, 126, 116), crown=0.5)
    P(g, "M 54 34 H 74 C 78 42 82 50 86 62 L 78 56 L 72 70 L 64 58 L 56 72 L 50 58 L 42 66 C 46 54 50 42 54 34 Z", "pearl", hem=True, sh=False)
    P(g, "M 14 116 C 10 104 22 98 30 102 C 32 92 48 90 52 100 C 58 94 68 96 70 104 H 14 Z M 70 116 C 68 106 80 100 88 106 C 92 96 108 96 110 106 C 118 104 124 110 120 116 Z",
      "pearl", hem=True, sh=True, bbox=(10, 92, 124, 116))


@sym("1f3d5", "camping: an orange tent with a dark open flap beside a green pine tree and a small campfire in the clearing on grassy ground")
def _(g):
    P(g, ell(64, 108, 56, 12), "green", bbox=(8, 96, 120, 120))
    P(g, rpoly([(8, 108), (40, 34), (72, 108)], 6), "orange", bbox=(8, 34, 72, 108), gloss=True)
    P(g, rpoly([(40, 56), (25, 108), (55, 108)], 3), "plum", sh=False, flat=True)
    # Pine tree cleanly placed at right
    P(g, rr(102, 92, 6, 14, 2), "wood", sh=False)
    for y, w in ((92, 32), (74, 26), (56, 20)):
        P(g, rpoly([(105, y - 20), (105 + w / 2, y), (105 - w / 2, y)], 3), "green", sh=(y == 92))
    # Campfire cleanly in the open foreground clearing beside the tent, clear of the pine tree
    L(g, "M 69 113 L 87 109 M 69 109 L 87 113", 3.8, "wood", sh=False)
    P(g, drop_d(78, 103, 6.2), "flame", sh=False, flat=True)
    P(g, drop_d(78, 105, 3.4), "fire", sh=False, flat=True)


@sym("1f3d6", "beach with umbrella: a red-and-pearl umbrella tilted over sand, with a blue sea band behind and a small yellow sun")
def _(g):
    P(g, circ(100, 30, 11), "yellow", bbox=(89, 19, 111, 41))
    P(g, rr(6, 70, 116, 22, 8), "blue", sh=False)
    g.xf = mm(R(-14, 60, 100), S(0.82, 0.82, 60, 100))
    L(g, "M 60 56 V 102", 6, "steel", hem=True)
    g.xf = None
    P(g, "M 6 118 V 96 C 40 84 90 88 122 100 V 118 Z", "sand", bbox=(6, 84, 122, 118))
    g.xf = mm(R(-14, 60, 100), S(0.82, 0.82, 60, 100))
    umb_canopy(g, "red", cx=60, top=14, bot=60, hw=48)
    g.xf = None


@sym("1f3dc", "desert: two golden sand dunes under a hot orange sun with a green saguaro cactus")
def _(g):
    glow(g, 96, 34, 40, "#FFB326", 0.4)
    P(g, circ(96, 34, 16), "orange", bbox=(80, 18, 112, 50))
    P(g, "M 4 118 V 84 C 30 62 62 66 96 92 L 124 108 V 118 Z", "sand", bbox=(4, 62, 124, 118))
    P(g, "M 4 118 V 100 C 40 86 84 96 124 112 V 118 Z", "sand", sh=False, bbox=(4, 86, 124, 118), crown=0.2)
    sh_ = Shape().fill(rr(30, 56, 12, 52, 6)).fill(rr(14, 72, 8, 20, 4)).fill(rr(14, 86, 20, 7, 3.5)).fill(rr(50, 66, 8, 22, 4)).fill(rr(40, 84, 18, 7, 3.5))
    P(g, sh_, "green", bbox=(14, 56, 58, 108))


@sym("1f3dd", "desert island: a small sand island with a curved palm tree, green fronds and coconuts, on a blue sea")
def _(g):
    P(g, rr(4, 94, 120, 24, 10), "blue", sh=False)
    P(g, "M 18 104 C 30 84 98 84 110 104 Z", "sand", bbox=(18, 84, 110, 104))
    L(g, "M 56 94 C 62 70 62 50 72 30", 8, "wood")
    for a, ln in ((-150, 40), (-120, 38), (-90, 30), (-60, 38), (-30, 42), (-175, 30)):
        ex, ey = 72 + ln * math.cos(math.radians(a)), 30 + ln * 0.8 * math.sin(math.radians(a)) + (6 if abs(a) > 140 or abs(a) < 40 else 0)
        mx, my = 72 + ln * 0.5 * math.cos(math.radians(a)), 30 + ln * 0.5 * math.sin(math.radians(a)) - 12
        P(g, f"M 72 30 Q {f(mx)} {f(my)} {f(ex)} {f(ey)} Q {f(mx)} {f(my + 12)} 72 30 Z", "green", sh=False)
    for x, y in ((66, 34), (76, 36)):
        P(g, circ(x, y, 4.2), "brown", sh=False)
    P(g, rr(10, 108, 108, 8, 4), "teal", sh=False)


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
def city_sil(g, ramp, win, base=108):
    skyline(g, base, ((14, 16, 40), (30, 14, 58), (44, 18, 34), (62, 14, 66), (76, 18, 44), (94, 16, 54), (110, 8, 30)), ramp, win)


@sym("1f301", "foggy: a pale lavender card with a red suspension bridge, two towers and cables, half hidden in pearl fog bands")
def _(g):
    card(g, [(0, "#C5CCE6"), (60, "#E9EBF6"), (100, "#FAF9FF")])
    for x in (36, 90):
        P(g, rr(x, 34, 8, 80, 2), "red", sh=False, clip=CARD)
        P(g, rr(x - 3, 54, 14, 5, 2), "red", sh=False, clip=CARD)
        P(g, rr(x - 3, 80, 14, 5, 2), "red", sh=False, clip=CARD)
    spans = (
        ((10, 70), (22, 72), (40, 36), (0.3, 0.65)),
        ((40, 36), (67, 100), (94, 36), (0.16, 0.32, 0.5, 0.68, 0.84)),
        ((94, 36), (110, 72), (118, 70), (0.35, 0.7)),
    )
    for (x0, y0), (x1, y1), (x2, y2), ts in spans:
        for t in ts:
            mt = 1 - t
            px = mt * mt * x0 + 2 * mt * t * x1 + t * t * x2
            py = mt * mt * y0 + 2 * mt * t * y1 + t * t * y2
            I(g, f"M {f(px)} 84 V {f(py)}", "#C9164B", w=1.2, op=0.75, clip=CARD)
    I(g, "M 10 70 Q 22 72 40 36 Q 67 100 94 36 Q 110 72 118 70", "#C9164B", w=2.6, clip=CARD)
    I(g, "M 10 84 H 118", "#9C1143", w=4, clip=CARD)
    for y, x0, w in ((60, 8, 90), (82, 30, 96), (100, 10, 80)):
        soft(g, rr(x0, y, w, 14, 7), "#FFFFFF", 0.92, 3.2, clip=CARD)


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
    skyline(g, 108, ((14, 18, 44), (30, 16, 66), (46, 20, 38), (66, 16, 72), (82, 20, 50), (102, 14, 34)), "steel", "#4BB6FF")
    skyline(g, 108, ((22, 14, 30), (58, 12, 40), (92, 14, 26)), "blue", "#C8F3FF")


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
    P(g, circ(36, 82, 14), "orange", sh=False, clip=CARD)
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
    HL(g, "M 30 82 Q 40 78 52 78", 3.2, 0.7)


@sym("26f2", "fountain: a steel two-tier fountain with blue water in the basins and glossy jets arcing from the top")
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
    P(g, rpoly([(6, 112), (64, 24), (122, 112)], 7), "teal", bbox=(6, 24, 122, 112), gloss=True)
    P(g, rpoly([(64, 48), (40, 112), (88, 112)], 4), "plum", sh=False, flat=True)
    P(g, rpoly([(64, 48), (56, 112), (72, 112)], 2), "navy", sh=False, flat=True)
    I(g, "M 64 24 V 8", "#5C678F", w=2.4)
    P(g, rpoly([(64, 8), (82, 13), (64, 19)], 1.5), "yellow", sh=False, flat=True)
    I(g, "M 42 78 L 64 40 L 86 78", "#FFE03D", w=4, op=0.9)


@sym("1f3a0", "carousel horse: a pearl horse with a pink mane and tail on a golden pole, a red saddle, a red canopy cap and a gold base")
def _(g):
    L(g, "M 64 22 V 116", 5, "gold")
    P(g, rpoly([(36, 22), (92, 22), (64, 6)], 3), "red", sh=False)
    P(g, ell(64, 118, 22, 4), "gold", sh=False)
    far_leg = dict(highlight="#D4DCF5", core="#B0BCE6", falloff="#7F8FC4", deep="#526094", bounce="#9CA8FF")
    L(g, "M 54 80 L 52 100 L 58 104", 7.5, far_leg, hem=True, sh=False)
    L(g, "M 76 80 L 80 100 L 86 104", 7.5, far_leg, hem=True, sh=False)
    L(g, "M 40 78 L 30 98 L 36 102", 7.5, "pearl", hem=True, sh=False)
    L(g, "M 88 78 L 96 98 L 90 104", 7.5, "pearl", hem=True, sh=False)
    L(g, "M 92 62 C 108 66 108 84 100 94", 6, "pink", sh=False)
    P(g, ell(64, 68, 32, 18), "pearl", hem=True, bbox=(32, 50, 96, 86))
    P(g, rpoly([(36, 62), (34, 34), (50, 26), (58, 58)], 6), "pearl", hem=True, sh=False)
    P(g, Shape().fill(ell(30, 32, 13, 8)).tf(R(-28, 30, 32)), "pearl", hem=True, sh=False)
    L(g, "M 44 28 C 40 40 44 52 52 56", 6, "pink", sh=False)
    I(g, Shape().disc(28, 28, 2.2), INKC)
    P(g, rr(52, 52, 26, 12, 5), "red", sh=False)


@sym("1f6dd", "playground slide: a blue ladder and platform on the left and a glossy orange curved slide sweeping down to the right")
def _(g):
    P(g, rr(8, 112, 112, 6, 3), "green", sh=False)
    for x in (14, 40):
        P(g, rr(x, 34, 5, 80, 2), "blue", sh=False)
    for y in range(48, 110, 14):
        P(g, rr(14, y, 31, 4.5, 2), "blue", sh=False)
    P(g, rr(8, 28, 52, 8, 4), "blue")
    L(g, "M 54 40 C 78 40 80 86 114 102", 20, "orange", sh=True)
    L(g, "M 54 33 C 82 33 86 78 116 94", 4.5, "red", sh=False)
    HL(g, "M 62 42 C 78 44 82 70 98 88", 3.6, 0.5)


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


@sym("1f3a2", "roller coaster: a red track looping over hills on steel supports with a little blue car near the first crest")
def _(g):
    pts = [(8, 96), (18, 46), (32, 24), (46, 42), (56, 78), (66, 92), (76, 72), (86, 34), (100, 22), (114, 40), (120, 74)]
    for x, y in pts:
        if y < 104:
            L(g, f"M {x} {y + 3} V 116", 2.8, "steel", sh=False)
    I(g, "M 6 116 H 122", "#5C678F", w=3)
    L(g, catmull(pts), 7, "red", sh=True, flat=True)
    P(g, Shape().fill(rr(24, 12, 20, 11, 4)).tf(R(-18, 34, 18)), "blue", sh=True)


@sym("1f488", "barber pole: a glass cylinder with diagonal red and blue stripes on pearl, capped with steel top and bottom plates and a ball")
def _(g):
    cyl = rr(42, 24, 44, 82, 18)
    P(g, cyl, "pearl", hem=True, bbox=(42, 24, 86, 106))
    for k, (x0, ramp) in enumerate(((-6, "red"), (20, "blue"), (46, "red"), (72, "blue"))):
        P(g, poly_d([(x0, 20), (x0 + 22, 20), (x0 + 22 + 64, 112), (x0 + 64, 112)]) if False else poly_d([(x0 + 24, 24), (x0 + 24 + 22, 24), (x0 + 24 + 22 - 50, 108), (x0 + 24 - 50, 108)]), ramp, sh=False, clip=cyl, flat=True)
    P(g, rr(36, 12, 56, 14, 6), "steel")
    P(g, rr(36, 104, 56, 14, 6), "steel")
    HL(g, "M 50 36 V 92", 4, 0.55)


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
