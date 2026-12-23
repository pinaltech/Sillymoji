"""Transport signs, warnings, religion and zodiac symbols."""
import math
import re
from symlib import *
from pics import *
from reg import sym


def fontmark(ch, cx=64, cy=64, size=58, grow=2.0):
    return Shape().glyphs(ch, cx, cy, size, mode="box", grow=grow)


def triangle_outline(cx, cy, R_, ang):
    pts = [(cx + R_ * math.cos(math.radians(ang + 120 * i)), cy + R_ * math.sin(math.radians(ang + 120 * i))) for i in range(3)]
    return poly_d(pts)



def blue_badge(g, shape, ramp="blue", op=0.4):
    tile(g, ramp)
    pict(g, "pict", shape, ramp, op=op)


# ----------------------------------------------------------------- transport signs
@sym("1f3e7", "blue badge with the bold white letters ATM above a card slot bar")
def _(g):
    sh = word("ATM", 64, 52, 29, gap=3.0, grow=1.8)
    sh.rrect(34, 78, 60, 12, 6)
    blue_badge(g, sh)


@sym("1f6ae", "blue badge with a white person dropping a piece of litter into an open bin")
def _(g):
    sh = Shape().disc(46, 34, 9.5)
    sh.stroke("M 45.5 52 L 41 68", 15)
    sh.stroke("M 40 70 L 32 98", 9.5).stroke("M 43 70 L 49 82 L 50 98", 9.5)
    sh.stroke("M 41 52 L 30 70", 7.5)
    sh.stroke("M 49 50 L 62 57 L 75 50", 7.5)
    sh.fill(rpoly([(83, 53), (93, 57), (89, 67), (79, 63)], 2))
    sh.fill(rpoly([(68, 75), (102, 75), (97, 101), (73, 101)], 4))
    blue_badge(g, sh)


def tap_shape(ox=0, oy=0, s=1.0):
    sh = Shape()
    sh.stroke(f"M {f(ox + 36 * s)} {f(oy + 44 * s)} H {f(ox + 72 * s)} Q {f(ox + 84 * s)} {f(oy + 44 * s)} {f(ox + 84 * s)} {f(oy + 56 * s)} V {f(oy + 60 * s)}", 9 * s)
    sh.stroke(f"M {f(ox + 54 * s)} {f(oy + 44 * s)} V {f(oy + 34 * s)}", 7 * s)
    sh.stroke(f"M {f(ox + 44 * s)} {f(oy + 33 * s)} H {f(ox + 64 * s)}", 7 * s)
    sh.fill(drop_d(ox + 84 * s, oy + 82 * s, 8 * s))
    return sh


@sym("1f6b0", "blue badge with a white tap pouring a glossy water drop")
def _(g):
    sh = tap_shape(1.5, -1)
    sh.stroke("M 34 97 H 94", 6)
    blue_badge(g, sh)


@sym("267f", "blue badge with the white international wheelchair-user pictogram")
def _(g):
    blue_badge(g, wheelchair())


def wheelchair(cx=64, cy=64, s=1.0):
    sh = Shape()
    sh.disc(52, 31, 7.5)
    sh.stroke("M 52 44 V 66 H 76 L 84 88", 8)
    sh.stroke("M 52 54 H 70", 7)
    sh.stroke(arc(52, 78, 19, -5, 235), 7.5)
    return sh.tf(mm(T(cx - 64 + 6, cy - 64 + 1), S(s, s, 64, 64)))


@sym("1f6b9", "blue badge with a white standing man pictogram")
def _(g):
    blue_badge(g, man(64, 32, 1.0))


@sym("1f6ba", "pink-magenta badge with a white standing woman in a dress")
def _(g):
    blue_badge(g, woman(64, 32, 1.0), ramp="pink")


@sym("1f6bb", "blue badge with a white man and woman separated by a slim vertical divider")
def _(g):
    sh = man(44, 36, 0.86) + woman(84, 36, 0.86)
    sh.line(64, 32, 64, 96, 3.6)
    blue_badge(g, sh)


@sym("1f6be", "blue badge with the bold white letters WC")
def _(g):
    blue_badge(g, Shape().glyphs("WC", 64, 64, 32, grow=3.0))


@sym("1f6c3", "blue badge with a solid white suitcase and a bold blue check mark cut into it")
def _(g):
    blue_badge(g, suitcase(64, 69, 64, 46, solid=True))
    lit(g, "check", Shape().stroke(check_d(64, 69.5, 1.0), 8), "blue", bbox=(15, 15, 113, 113), shadow=None, gloss=False, crown=0)


@sym("1f6c4", "blue badge with a solid white suitcase riding a conveyor belt line")
def _(g):
    sh = suitcase(64, 60, 50, 36, solid=True)
    sh.stroke("M 30 92 H 98", 7)
    blue_badge(g, sh)


@sym("1f6c5", "blue badge with a solid white suitcase and a round key-lock cut-out")
def _(g):
    sh = suitcase(64, 70, 58, 42, solid=True)
    key = circle_d(64, 66, 6.5) + " " + rpoly([(61, 70), (67, 70), (68.5, 84), (59.5, 84)], 1.5)
    blue_badge(g, sh)
    # keyhole as a plum ink cut so the suitcase stays one solid white mass
    ink(g, "lock", Shape().fill(key), shadow=None)


# ----------------------------------------------------------------- warning
def prohibit(g, inner=None, text=None, ring="red", auto_center=True, slash_w=11.5):
    sphere(g, "pearl", r=54, name="disc", hem="#7E8BC4")
    # the icon sits on the disc and the red ring + slash is drawn IN FRONT of it (the prohibition blocks the icon)
    if inner is not None:
        c = center(inner, 64, 64, 1.0) if auto_center else inner
        lit(g, "ink", c, "plum", shadow=None, gloss=False, crown=0.15, flat=True, hem=False)
    sh = Shape().ring(64, 64, 48, 11.5)
    sh.line(64 - 33.9, 64 - 33.9, 64 + 33.9, 64 + 33.9, slash_w)
    lit(g, "ring", sh, ring, bbox=(8, 8, 120, 120), shadow_op=0.28)


def prohibit_ring_only(g, inner):
    sphere(g, "pearl", r=54, name="disc", hem="#7E8BC4")
    ink(g, "ink", inner)
    lit(g, "ring", Shape().ring(64, 64, 47.5, 12.5), "red", bbox=(8, 8, 120, 120), shadow_op=0.28)


@sym("26a0", "rounded yellow warning triangle with a bold plum exclamation mark")
def _(g):
    tri = rpoly([(64, 12), (121, 111), (7, 111)], 12)
    lit(g, "sign", Shape().fill(tri), "yellow", bbox=(7, 12, 121, 111), shadow_op=0.28, shadow_off=(1, 2))
    sh = Shape().line(64, 52, 64, 78, 10).dot(64, 94, 11)
    ink(g, "mark", sh)


@sym("26d4", "red sphere with a bold white horizontal no-entry bar")
def _(g):
    sphere(g, "red")
    pict(g, "bar", Shape().rrect(28, 54, 72, 20, 9), "red")


@sym("1f6ab", "pearl disc ringed in red with a diagonal red slash across it")
def _(g):
    prohibit(g)


@sym("1f6b3", "no-bicycles sign: plum bicycle under a red ring and slash")
def _(g):
    sh = Shape()
    sh.ring(44, 72, 12, 5.5).ring(84, 72, 12, 5.5)
    sh.stroke("M 44 72 L 58 52 H 76 L 84 72 M 58 52 L 66 72 H 44", 5)
    sh.stroke("M 76 52 L 72 43 H 80", 5).stroke("M 52 46 H 62", 5)
    prohibit(g, sh)


@sym("1f6ad", "no-smoking sign: plum cigarette with smoke under a red ring and slash")
def _(g):
    sh = Shape().rrect(32, 61, 14, 11, 3.5).rrect(50, 61, 31, 11, 3.5).rrect(84.5, 61, 6.5, 11, 2.5)
    sh.stroke("M 87.5 57.5 C 87.5 51.5 79.5 50.5 79.5 44.5 C 79.5 39.5 86.5 38.5 84.5 34.5", 4.6)
    prohibit(g, sh, auto_center=False)


@sym("1f6af", "no-littering sign: plum figure tossing litter toward a bin under a red ring and slash")
def _(g):
    # the figure stands above the slash and the bin sits below it, so the slash hides neither
    sh = Shape().disc(81, 33, 5.6)
    sh.rrect(76, 41, 11.5, 17, 4.5)
    sh.stroke("M 85.5 44.5 L 91 56", 4.4)
    sh.stroke("M 78 44 L 66 47", 4.4)
    sh.stroke("M 79 55 L 78 67", 5).stroke("M 84.6 55 L 87.5 72", 5)
    sh.fill(rpoly([(55, 38), (60.5, 40), (58.5, 45.5), (53, 43.5)], 1.2))
    sh.fill(rpoly([(43.5, 55.5), (48.5, 58.5), (45.5, 63.5), (40.5, 60.5)], 1.2))
    sh.fill(rpoly([(33.5, 69.5), (58.5, 69.5), (55, 91), (37, 91)], 2.6))
    prohibit(g, sh, auto_center=False)


@sym("1f6b1", "non-potable-water sign: plum tap and drop under a red ring and slash")
def _(g):
    sh = Shape()
    # faucet positioned so valve, spout and falling water drop stay cleanly clear of the diagonal slash
    sh.stroke("M 38 40 H 75 Q 86 40 86 50 V 51.5", 7.8)
    sh.stroke("M 57 40 V 31.5", 6.0)
    sh.stroke("M 48 30.5 H 66", 6.0)
    sh.fill(drop_d(86, 66.5, 6.8))
    prohibit(g, sh, auto_center=False)


@sym("1f6b7", "no-pedestrians sign: plum walking person under a red ring and slash")
def _(g):
    # the leaning torso runs across the slash, so chest and hips both stay visible
    sh = Shape().disc(71, 31, 8.5)
    sh.stroke("M 67 49 L 61 69", 15.5)
    sh.stroke("M 69 48 L 78 60 L 88 66", 7.5)
    sh.stroke("M 64 48 L 52 56 L 47 68", 7.5)
    sh.stroke("M 63 70 L 70 82 L 73 98", 10)
    sh.stroke("M 59 71 L 54 85 L 45 95", 10)
    prohibit(g, sh, auto_center=False)


@sym("1f4f5", "no-mobile-phones sign: plum phone under a red ring and slash")
def _(g):
    sh = Shape().stroke(rrect_d(47, 30, 34, 66, 8), 6).line(58, 40, 70, 40, 4).dot(64, 86, 6)
    prohibit(g, sh)


@sym("1f51e", "no-one-under-eighteen sign: plum numerals 18 inside a red ring and slash")
def _(g):
    prohibit(g, Shape().glyphs("18", 64, 64, 38, grow=2.5, track=0.04), slash_w=10.0)


@sym("2622", "yellow sphere with a bold plum radiation trefoil")
def _(g):
    sphere(g, "yellow")
    sh = Shape().disc(64, 64, 8.5)
    for a in (-90, 30, 150):
        x0, y0 = arc_pt(64, 64, 45, a - 30)
        x1, y1 = arc_pt(64, 64, 45, a + 30)
        x2, y2 = arc_pt(64, 64, 17, a + 30)
        d = arc(64, 64, 45, a - 30, a + 30) + f" L {f(x2)} {f(y2)} " + arc(64, 64, 17, a + 30, a - 30, move=False) + " Z"
        sh.fill(d, r=3)
    ink(g, "mark", sh)


@sym("1f6d0", "purple badge with a white interfaith place-of-worship pictogram: a kneeling figure in prayer beneath a peaked roof")
def _(g):
    sh = Shape()
    # gentle peaked sanctuary roof
    sh.stroke("M 29 52 L 64 30 L 99 52", 8.5)
    # kneeling figure in side profile facing right, hands raised in prayer
    sh.disc(67.5, 55.5, 7.0)
    sh.stroke("M 51 83 L 59.5 66.5", 11.5)
    sh.stroke("M 61 69 L 71 76 L 81 67", 6.5)
    sh.stroke("M 51 84 L 68 93.5 H 46", 8.5)
    tile(g, "purple"); pict(g, "pict", sh, "purple")


@sym("269b", "teal badge with a white atom: one upright orbit crossed by two tilted ones around a round nucleus")
def _(g):
    sh2 = Shape().disc(64, 64, 8)
    for a in (30, 90, 150):
        sh2 = sh2 + Shape().stroke(arc(64, 64, 36, -90, 270, ry=14) + " Z", 5.5).tf(R(a, 64, 64))
    tile(g, "teal"); pict(g, "pict", sh2, "teal")


def om():
    from glyph_data import GLYPHS
    parts = [p for p in re.split(r"(?=M)", GLYPHS["ॐ"][1]) if p]
    bb = path_bbox(GLYPHS["ॐ"][1])
    sc = 66 / max(bb[2] - bb[0], bb[3] - bb[1])
    dx, dy = 64 - (bb[0] + bb[2]) / 2 * sc, 66 - (bb[1] + bb[3]) / 2 * sc
    sh = Shape().fill(place("".join(parts[:3]), sc, dx, dy), r=1.2)
    sh.fill(place(parts[4], sc, dx, dy - 1), r=1.2)
    x0, y0, x1, y1 = path_bbox(place(parts[3], sc, dx, dy))
    return sh.disc((x0 + x1) / 2, y0 - 4.5, 5.4)   # raised clear of the crescent it touches in the font


@sym("1f549", "red badge with the white Om syllable")
def _(g):
    tile(g, "red"); pict(g, "pict", om(), "red")


def triangle_outline(cx, cy, R_, ang):
    pts = [(cx + R_ * math.cos(math.radians(ang + 120 * i)), cy + R_ * math.sin(math.radians(ang + 120 * i))) for i in range(3)]
    return poly_d(pts)


@sym("2721", "blue badge with a white six-pointed star of David drawn as two interlaced triangles")
def _(g):
    sh = Shape().stroke(triangle_outline(64, 64, 33, -90), 6.5).stroke(triangle_outline(64, 64, 33, 90), 6.5)
    tile(g, "blue"); pict(g, "pict", sh, "blue")


@sym("2638", "orange badge with a white dharma wheel: ring, hub and eight spokes")
def _(g):
    sh = Shape().ring(64, 64, 31, 6.5).disc(64, 64, 8.5)
    for i in range(8):
        a = math.radians(45 * i)
        sh.line(64 + 9 * math.cos(a), 64 + 9 * math.sin(a), 64 + 37.5 * math.cos(a), 64 + 37.5 * math.sin(a), 5.5)
        sh.dot(64 + 38.0 * math.cos(a), 64 + 38.0 * math.sin(a), 6.0)
    tile(g, "orange"); pict(g, "pict", sh, "orange")


@sym("262f", "pearl sphere split into a plum yin half and a pearl yang half, each with a dot of the other colour")
def _(g):
    sphere(g, "pearl", r=55, name="orb", hem="#7E8BC4")
    dark = (arc(64, 64, 55, -90, -270) + " " + arc(64, 91.5, 27.5, 90, 270, move=False) + " " + arc(64, 36.5, 27.5, 90, -90, move=False) + " Z")
    lit(g, "yin", Shape().fill(dark), "plum", bbox=(9, 9, 119, 119), shadow=None, gloss=True)
    lit(g, "dot-light", Shape().disc(64, 36.5, 8), "pearl", shadow=None, gloss=False)
    lit(g, "dot-dark", Shape().disc(64, 91.5, 8), "plum", shadow=None, gloss=False)


@sym("271d", "purple badge with a white Latin cross")
def _(g):
    sh = Shape().fill(rpoly([(56, 25), (72, 25), (72, 45), (94, 45), (94, 61), (72, 61), (72, 103), (56, 103), (56, 61), (34, 61), (34, 45), (56, 45)], 4), r=2)
    tile(g, "purple"); pict(g, "pict", sh, "purple")


@sym("2626", "purple badge with a white Orthodox cross: short top bar, long crossbar and slanted foot bar")
def _(g):
    sh = Shape().line(64, 27.5, 64, 100.5, 8.0).line(52, 38.5, 76, 38.5, 6.5).line(43, 56, 85, 56, 8.0).line(52, 77, 76, 86, 7.0)
    tile(g, "purple"); pict(g, "pict", sh, "purple")


@sym("262a", "green badge with a white crescent moon and star")
def _(g):
    R1, r2, d = 33.0, 28.0, 12.0
    a = (R1 * R1 - r2 * r2 + d * d) / (2 * d)
    h = math.sqrt(R1 * R1 - a * a)
    c1x, c2x = 56.0, 56.0 + d
    px = c1x + a
    ang1 = math.degrees(math.atan2(h, a))
    ang2 = math.degrees(math.atan2(h, px - c2x))
    cres = (arc(c1x, 64, R1, -ang1, -(360 - ang1)) + " " + arc(c2x, 64, r2, ang2, 360 - ang2, move=False) + " Z")
    sh = Shape().fill(cres, r=2).fill(star5(90, 64, 13, k=0.46), r=3)
    tile(g, "green"); pict(g, "pict", sh, "green")


@sym("262e", "teal badge with a white peace symbol: ring, vertical bar and two downward spokes")
def _(g):
    sh = Shape().ring(64, 64, 33, 7).line(64, 31, 64, 97, 7)
    sh.line(64, 64, 64 - 23.5, 64 + 23.5, 7).line(64, 64, 64 + 23.5, 64 + 23.5, 7)
    tile(g, "teal"); pict(g, "pict", sh, "teal")


@sym("1f54e", "blue badge with a white nine-branch menorah: four nested arms either side of a taller central stem and a flame on each tip")
def _(g):
    sh = Shape().line(64, 40, 64, 101, 6.6).line(43, 101.5, 85, 101.5, 7)
    for k in range(1, 5):
        rx, ry = 10.1 * k, 8.8 * k
        sh.stroke(f"M {f(64 - rx)} 53 V 59 " + arc(64, 59, rx, 180, 0, move=False, ry=ry) + " V 53", 5.4)
    for k in range(-4, 5):
        sh.fill(drop_d(64 + 10.1 * k, 44.5, 3.7) if k else drop_d(64, 29, 4.6))
    tile(g, "blue"); pict(g, "pict", sh.tf(T(0, 1.2)), "blue")


@sym("1f52f", "purple badge with a white six-pointed star with plain pointed tips and a dot in the middle")
def _(g):
    sh = Shape().stroke(triangle_outline(64, 64, 33, -90), 6).stroke(triangle_outline(64, 64, 33, 90), 6).disc(64, 64, 6.5)
    tile(g, "purple"); pict(g, "pict", sh, "purple")


@sym("1faaf", "orange badge with a white khanda: central double-edged blade inside a ring and two curved swords crossing at the hilts")
def _(g):
    sh = Shape().fill("M 64 23 C 70 31 71.5 38 70 48 L 67 72 H 61 L 58 48 C 56.5 38 58 31 64 23 Z", r=2)
    sh.ring(64, 56, 16.5, 5)
    sh.line(64, 72, 64, 88, 5.5)
    sword = Shape().fill("M 36 29 C 20 50 24 78 53.5 86.5 L 55 83 C 38 75 32 54 36 29 Z", r=2.5)
    sword.stroke("M 53 84 C 62 88 70 93 76 101", 5.5)
    badge = sh + sword + sword.tf(S(-1, 1, 64, 0))
    tile(g, "orange"); pict(g, "pict", badge, "orange")


# ----------------------------------------------------------------- zodiac
ZODIAC = {"2648": "♈", "2649": "♉", "264a": "♊", "264b": "♋", "264c": "♌", "264d": "♍", "264e": "♎",
          "264f": "♏", "2650": "♐", "2651": "♑", "2652": "♒", "2653": "♓", "26ce": "⛎"}


def leo():
    sh = Shape().ring(49, 71, 9, 7.5)
    return sh.stroke("M 55.5 64.5 C 50 56 44 50 44 43 C 44 34 52 28.5 62 28.5 C 73 28.5 80 35 80 44 C 80 56 70 72 70 86 C 70 94 78 99 87 93", 8)


def virgo():
    sh = Shape().stroke("M 30 36 C 35 36 37 39 37 44 V 88", 7.5)
    sh.stroke("M 37 45 C 38 33 53 33 53 45 V 88", 7.5)
    sh.stroke("M 53 45 C 54 33 69 33 69 45 V 82 C 69 92 78 98 90 98", 7.5)
    return sh.stroke("M 69 56 C 74 44 90 46 90 60 C 90 76 76 86 60 97", 7.5)


def aquarius():
    sh = Shape()
    for y in (50, 78):
        sh.stroke(f"M 32 {y + 7} L 45 {y - 7} L 56 {y + 7} L 69 {y - 7} L 80 {y + 7} L 93 {y - 7}", 9)
    return sh


def scorpio():
    sh = Shape().stroke("M 30 36 C 35 36 37 39 37 44 V 88", 8.8)
    sh.stroke("M 37 45 C 38 33 53 33 53 45 V 88", 8.8)
    sh.stroke("M 53 45 C 54 33 69 33 69 45 V 79 C 69 87 74 90 82 90 H 88", 8.8)
    return center(sh + head_at(100, 90, 0, hl=16, hw=12, r=7), sc=0.9)


def sagittarius():
    sh = Shape().stroke("M 38 90 L 88 40", 11).stroke("M 61 38 H 90 V 67", 11)
    return center(sh.stroke("M 41 62 L 66 87", 11))


def capricorn():
    sh = Shape().stroke("M 31 37 C 39 35 45 41 45 50 V 77", 8.8)
    sh.stroke("M 45 52 C 46 41 51 34 59 34 C 67 34 70 41 70 50 V 75 C 70 87 63 94 51 94", 8.8)
    return center(sh.ring(81, 75, 11, 8.8), sc=0.9)


# drawn here because their font outlines clog or nick when thickened
ZODIAC_DRAWN = {"♌": leo, "♍": virgo, "♒": aquarius, "♏": scorpio, "♐": sagittarius, "♑": capricorn}
for _stem, _ch in ZODIAC.items():
    def _mk(ch):
        def fn(g):
            tile(g, "purple")
            pict(g, "pict", ZODIAC_DRAWN[ch]() if ch in ZODIAC_DRAWN else fontmark(ch, 64, 64, 56, 3.0), "purple")
        return fn
    sym(_stem, "violet badge with the white zodiac glyph in bold rounded line work")(_mk(_ch))
