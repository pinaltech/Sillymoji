"""Sillymoji Extended set, wave 17 (Spec 27.2): the six cat ZWJ sequences Microsoft shipped in Windows 10, dressed over the RGI cat face
(scripts/world/animals/face.py) so they stay the same animal."""
from waves.wave1_games import *  # noqa: F401,F403
from animals.face import cat_features, cat_skull
from animals.kit import *  # noqa: F401,F403
from objlib import *  # noqa: F401,F403
from reg import REG, sym

cat_face = REG["1f431"][1]
CLOTH_EDGE = "#8C7AA8"


def small_cat(g, k, dx, dy):
    g.xf = mm(T(dx, dy), S(k, k, 64, 64))
    cat_face(g)
    g.xf = None


@sym("1f431-200d-1f464", "ninja cat: the orange cat face in a dark violet mask and hood with a knotted red headband, a sheathed sword on its back")
def _(g):
    sword = Shape().line(14, 114, 98, 30, 9)
    P(g, sword, "fur_dark", sh=True, bbox=(9, 25, 103, 119))
    dark_rim(g, sword, op=0.5, k=(1.6, 1.8))
    P(g, Shape().line(103, 25, 115, 13, 8.5), "red", sh=True, bbox=(98, 8, 120, 30))
    P(g, Shape().line(92, 18, 110, 36, 6.5), "gold", sh=True, bbox=(88, 14, 114, 40))
    # shifted off centre, or the right ear hides the sword guard
    g.xf = mm(T(-4, 7), S(0.88, 0.88, 64, 64))
    P(g, cat_skull(), "orange", bbox=(16, 14, 112, 114), gloss=True, crown=0.7)
    for s in (-1, 1):
        P(g, rpoly([(64 + s * 40.5, 46), (64 + s * 38.5, 24), (64 + s * 20, 38)], [3, 4, 3]), "pink", sh=False, flat=True)
    eyes(g, 66, 18, 8)
    hood = "M 17 64 C 20 42 40 28 64 28 C 88 28 108 42 111 64 Q 64 42 17 64 Z"
    mask = "M 15 72 Q 64 82 113 72 C 113 98 91 115 64 115 C 37 115 15 98 15 73 Z"
    P(g, hood, "fur_dark", sh=True, bbox=(17, 28, 111, 64), crown=0.4)
    P(g, mask, "fur_dark", sh=True, bbox=(15, 70, 113, 115), crown=0.4)
    dark_rim(g, mask, op=0.4)
    I(g, "M 34 94 Q 64 104 94 94", CLOTH_EDGE, w=2.2, op=0.45)
    P(g, rpoly([(104, 52), (121, 60), (118, 70), (103, 60)], 3), "red", sh=True, bbox=(103, 52, 121, 70))
    P(g, rpoly([(103, 54), (117, 74), (109, 81), (100, 61)], 3), "red", sh=True, bbox=(100, 54, 117, 81))
    P(g, "M 21 45 Q 64 27 107 45 Q 111 51 111.5 59 Q 64 40 16.5 59 Q 17 51 21 45 Z", "red", sh=True, bbox=(16, 34, 112, 60), crown=0.5)
    P(g, circ(105, 54, 6), "red", sh=True, bbox=(99, 48, 111, 60))
    g.xf = None


@sym("1f431-200d-1f680", "astro cat: the orange cat face and furry neck inside a round pearl space helmet with a navy lining, above a pearl suit with a red collar ring")
def _(g):
    P(g, "M 14 121 C 14 103 32 94 64 94 C 96 94 114 103 114 121 Z", "pearl", hem=True, sh=True, bbox=(14, 94, 114, 121))
    P(g, rr(32, 102, 64, 13, 6.5), "red", sh=True, bbox=(32, 102, 96, 115))
    P(g, circ(64, 58, 51), "pearl", hem=True, sh=True, bbox=(13, 7, 115, 109), gloss=False)
    P(g, circ(64, 58, 44.5), "navy", sh=False, bbox=(19, 13, 109, 103), crown=0.3)
    neck = "M 51 76 C 51 88 48 95 40 104 H 88 C 80 95 77 88 77 76 Z"
    P(g, neck, "orange", sh=False, clip=circ(64, 58, 44.5), bbox=(40, 60, 88, 112), crown=0.3)
    small_cat(g, 0.62, 0, -7)
    HL(g, arc(64, 58, 39, 192, 236), 5, 0.75)
    HL(g, arc(64, 58, 39, 22, 44), 3.4, 0.45)
    P(g, rr(8, 48, 10, 22, 5), "steel", sh=True, bbox=(8, 48, 18, 70))
    P(g, rr(110, 48, 10, 22, 5), "steel", sh=True, bbox=(110, 48, 120, 70))


@sym("1f431-200d-1f409", "dino cat: the orange cat face looking out of a green dinosaur hood with orange back spikes, bulging eyes and a row of pearl teeth overlapping the cat's ears")
def _(g):
    for x, y, a in ((64, 17, 0), (34, 24, -34), (94, 24, 34)):
        P(g, Shape().fill(rpoly([(x - 11, y + 8), (x, y - 11), (x + 11, y + 8)], 3)).tf(R(a, x, y)), "orange", sh=True, bbox=(x - 12, y - 12, x + 12, y + 12))
    hood = Shape().fill("M 64 16 C 98 16 118 40 118 72 C 118 100 104 120 64 120 C 24 120 10 100 10 72 C 10 40 30 16 64 16 Z").disc(40, 25, 12).disc(88, 25, 12)
    P(g, hood, "green", sh=True, bbox=(10, 13, 118, 120), gloss=False, crown=0.6)
    opening = "M 64 42 C 92 42 106 56 106 80 C 106 104 90 114 64 114 C 38 114 22 104 22 80 C 22 56 36 42 64 42 Z"
    I(g, opening, "#0D696B")
    teeth = Shape()
    for x, y, a, ln in ((31, 58, -38, 10), (42, 49, -20, 14), (55, 45, -6, 10), (73, 45, 6, 10), (86, 49, 20, 14), (97, 58, 38, 10)):
        teeth = teeth + Shape().fill(rpoly([(x - 6, y - 3), (x + 6, y - 3), (x, y + ln)], 1.6)).tf(R(a, x, y))
    small_cat(g, 0.66, 0, 17)
    P(g, teeth, "pearl", sh=False, bbox=(24, 42, 104, 70), flat=True)
    for x in (40, 88):
        P(g, circ(x, 25, 8), "pearl", sh=False, bbox=(x - 8, 17, x + 8, 33), flat=True)
        I(g, ell(x, 26, 3.4, 5.4), INKC)
    I(g, Shape().disc(58, 34, 2) + Shape().disc(70, 34, 2), "#0D696B")


@sym("1f431-200d-1f4bb", "hacker cat: the orange cat face in a dark violet hoodie, paws on an open laptop seen from behind with a glowing lime paw print")
def _(g):
    hoodie = Shape().fill("M 64 8 C 96 8 112 30 112 56 C 112 74 118 86 120 118 H 8 C 10 86 16 74 16 56 C 16 30 32 8 64 8 Z", 2)
    P(g, hoodie, "fur_dark", sh=True, bbox=(8, 8, 120, 118), crown=0.5)
    dark_rim(g, hoodie, op=0.5)
    I(g, "M 64 18 C 89 18 103 34 103 55 C 103 78 88 92 64 92 C 40 92 25 78 25 55 C 25 34 39 18 64 18 Z", "#26111F")
    small_cat(g, 0.72, 0, -13)
    P(g, rr(18, 78, 92, 38, 7), "steel", hem=True, sh=True, bbox=(18, 78, 110, 116), gloss=False)
    P(g, rr(10, 112, 108, 8, 4), "slate", sh=True, bbox=(10, 112, 118, 120))
    paw = Shape().fill(ell(64, 103, 8, 6)).disc(53, 96, 3.6).disc(60, 90.5, 3.8).disc(68, 90.5, 3.8).disc(75, 96, 3.6)
    soft(g, paw, "#B6EB3F", 0.7, 2.4)
    P(g, paw, "lime", sh=False, bbox=(49, 86, 79, 109), flat=True)
    for x in (30, 98):
        P(g, ell(x, 81, 10, 7.5), "orange", sh=True, bbox=(x - 10, 73, x + 10, 89))
        I(g, f"M {x - 3} 82 V 87 M {x + 3} 82 V 87", INKC, w=1.8, op=0.7)


@sym("1f431-200d-1f453", "hipster cat: the orange cat face in a teal knit beanie and round plum glasses, with a curled moustache")
def _(g):
    cat_face(g)
    P(g, "M 36 44 C 32 16 46 7 66 7 C 86 7 96 18 92 44 Z", "teal", sh=True, bbox=(34, 7, 94, 44), crown=0.6)
    I(g, "M 50 16 C 46 24 45 32 46 40 M 64 12 V 40 M 78 16 C 82 24 83 32 82 40", "#0D696B", w=2.4, op=0.45)
    P(g, "M 31 38 Q 64 28 97 38 Q 100 44 98 50 Q 64 40 30 50 Q 28 44 31 38 Z", "teal", sh=True, bbox=(28, 32, 100, 51), crown=0.7)
    I(g, circ(46, 66, 14) + " " + circ(82, 66, 14), "#FFFFFF", op=0.2)
    frame = Shape().ring(46, 66, 14.5, 5).ring(82, 66, 14.5, 5) + Shape().stroke("M 60 64 Q 64 60 68 64 M 31.5 63 L 19 59 M 96.5 63 L 109 59", 4.6)
    I(g, frame, INKC)
    I(g, "M 64 90 C 58 86 50 88 46 93 C 43 96 39 96 37 92 C 36 100 43 104 50 102 C 56 101 61 98 64 94 C 67 98 72 101 78 102 C 85 104 92 100 91 92 C 89 96 85 96 82 93 C 78 88 70 86 64 90 Z", INKC)


@sym("1f431-200d-1f3cd", "stunt cat: the orange cat face in a red eared crash helmet with a pearl racing stripe and glass goggles pushed up")
def _(g):
    for s in (-1, 1):
        P(g, rpoly([(64 + s * 50, 66), (64 + s * 44, 11), (64 + s * 7, 36), (64 + s * 10, 66)], [4, 6, 3, 3]), "red", sh=True, bbox=(14 if s < 0 else 70, 11, 58 if s < 0 else 114, 66))
        P(g, rpoly([(64 + s * 41, 40), (64 + s * 39, 21), (64 + s * 22, 33)], [3, 4, 3]), "brick", sh=False, flat=True)
    shell = "M 64 20 C 96 20 117 42 117 71 C 117 88 111 101 101 109 C 92 117 78 119 64 119 C 50 119 36 117 27 109 C 17 101 11 88 11 71 C 11 42 32 20 64 20 Z"
    P(g, shell, "red", sh=True, bbox=(11, 20, 117, 119), gloss=False, crown=0.7)
    P(g, "M 55 20 H 73 L 71 60 H 57 Z", "pearl", sh=False, clip=shell, flat=True)
    P(g, ell(64, 82, 41, 31), "orange", sh=False, bbox=(23, 51, 105, 113), crown=0.6)
    g.xf = T(0, 3)
    cat_features(g)
    g.xf = None
    L(g, "M 14 53 Q 64 27 114 53", 7, "plum", sh=False, flat=True)
    for x, a in ((46, -10), (82, 10)):
        lens = Shape().fill(ell(x, 42, 16, 12)).tf(R(a, x, 42))
        P(g, Shape().fill(ell(x, 42, 19, 15)).tf(R(a, x, 42)), "plum", sh=True, bbox=(x - 19, 27, x + 19, 57))
        P(g, lens, "glass", sh=False, bbox=(x - 16, 30, x + 16, 54), gloss=True, crown=0.8)
