"""Transport signs, warnings, religion and zodiac symbols."""
import math
import re
from symlib import *
from pics import *
from reg import sym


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
    sh = Shape().disc(46, 32.5, 9.5)
    sh.stroke("M 45.5 52 L 41 68", 15)
    sh.stroke("M 38.4 67.2 L 32 98", 9.5).stroke("M 43 70 L 49 82 L 50 98", 9.5)
    # arms start where their outer edge is tangent to the round shoulder
    sh.stroke("M 42.5 49.7 L 28 68.5", 7.5)
    sh.stroke("M 47.3 48.7 L 62 57 L 75 50", 7.5)
    sh.fill(rpoly([(83, 53), (93, 57), (89, 67), (79, 63)], 2))
    sh.fill(rpoly([(68, 75), (102, 75), (97, 101), (73, 101)], 4))
    blue_badge(g, sh)


def tap_shape(ox=0, oy=0, s=1.0):
    sh = Shape()
    sh.stroke(f"M {f(ox + 36 * s)} {f(oy + 44 * s)} H {f(ox + 72 * s)} Q {f(ox + 84 * s)} {f(oy + 44 * s)} {f(ox + 84 * s)} {f(oy + 56 * s)} V {f(oy + 58.5 * s)}", 9 * s)
    sh.stroke(f"M {f(ox + 54 * s)} {f(oy + 44 * s)} V {f(oy + 34 * s)}", 7 * s)
    sh.stroke(f"M {f(ox + 44 * s)} {f(oy + 33 * s)} H {f(ox + 64 * s)}", 7 * s)
    sh.fill(drop_d(ox + 84 * s, oy + 83 * s, 8 * s))
    return sh


@sym("1f6b0", "blue badge with a white tap and a water drop falling from it toward a basin line")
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
    sh.stroke(arc(52, 78, 19, 12, 235), 7.5)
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
    sh = suitcase(64, 63.5, 56, 40, solid=True)
    sh.stroke("M 30 92 H 98", 7)
    blue_badge(g, sh)


@sym("1f6c5", "blue badge with a solid white suitcase and a blue keyhole cut into it")
def _(g):
    blue_badge(g, suitcase(64, 69, 64, 46, solid=True))
    key = circle_d(64, 63.5, 7) + " " + rpoly([(60.8, 68), (67.2, 68), (68.8, 82), (59.2, 82)], 1.5)
    lit(g, "lock", Shape().fill(key), "blue", bbox=(15, 15, 113, 113), shadow=None, gloss=False, crown=0)


# ----------------------------------------------------------------- warning
def prohibit(g, inner=None, auto_center=True):
    # the disc ends under the ring: at the ring's own radius it shows as a pale hairline around the red (spec 12.10)
    lit(g, "disc", Shape().disc(64, 64, 51), "pearl", bbox=(10, 10, 118, 118))
    # the icon sits on the disc and the red ring + slash is drawn IN FRONT of it (the prohibition blocks the icon)
    if inner is not None:
        c = center(inner, 64, 64, 1.0) if auto_center else inner
        lit(g, "ink", c, "plum", shadow=None, gloss=False, crown=0.15, flat=True, hem=False)
    sh = Shape().ring(64, 64, 48, 11.5)
    sh.line(64 - 33.9, 64 - 33.9, 64 + 33.9, 64 + 33.9, 11.5)
    lit(g, "ring", sh, "red", bbox=(8, 8, 120, 120), shadow_op=0.28)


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
    sh.stroke("M 76 52 L 72 43 H 80", 5).stroke("M 58 52 L 56 45 M 51 45 H 61", 5)
    prohibit(g, sh)


@sym("1f6ad", "no-smoking sign: plum cigarette with smoke under a red ring and slash")
def _(g):
    sh = Shape().rrect(34.5, 61, 14, 11, 3.5).rrect(52, 61, 31.5, 11, 3.5).rrect(87, 61, 6.5, 11, 2.5)
    sh.stroke("M 90 57 C 90 51 82 50.5 82 44.5 C 82 39.5 87.5 39.5 87.5 34", 4.6)
    prohibit(g, sh, auto_center=False)


@sym("1f6af", "no-littering sign: plum figure tossing litter toward a bin under a red ring and slash")
def _(g):
    # the figure stands above the slash and the bin sits below it, so the slash hides neither
    sh = Shape().disc(81, 32.6, 5.6)
    sh.rrect(76, 41, 11.5, 17, 4.5)
    sh.stroke("M 84.8 45.3 L 91 56", 4.4)
    sh.stroke("M 78 44 L 66 47", 4.4)
    sh.stroke("M 79 55 L 78 66", 5).stroke("M 84.6 55 L 87.5 71", 5)
    sh = sh.tf(S(0.93, None, 84, 52))
    sh.fill(rpoly([(56.5, 38), (62, 40), (60, 45.5), (54.5, 43.5)], 1.2))
    sh.fill(rpoly([(42.5, 55.5), (47.5, 58.5), (44.5, 63.5), (39.5, 60.5)], 1.2))
    sh.fill(rpoly([(33.5, 69.5), (58.5, 69.5), (55, 91), (37, 91)], 2.6))
    prohibit(g, sh, auto_center=False)


@sym("1f6b1", "non-potable-water sign: plum tap and drop under a red ring and slash")
def _(g):
    sh = Shape()
    # faucet positioned so valve, spout and falling water drop stay cleanly clear of the diagonal slash
    sh.stroke("M 39 40 H 76.5 Q 87.5 40 87.5 47.5", 7.8)
    sh.stroke("M 58.5 40 V 31.5", 6.0)
    sh.stroke("M 49.5 30.5 H 67.5", 6.0)
    sh.fill(drop_d(87.5, 67.5, 6.4))
    prohibit(g, sh, auto_center=False)


@sym("1f6b7", "no-pedestrians sign: plum walking person under a red ring and slash")
def _(g):
    # the leaning torso runs across the slash, so chest and hips both stay visible
    sh = Shape().disc(71, 31, 8.5)
    sh.stroke("M 67 49 L 61 69", 15.5)
    sh.stroke("M 70.2 46.6 L 78 60 L 88 66", 7.5)
    sh.stroke("M 64.8 45.7 L 52 56 L 47 68", 7.5)
    sh.stroke("M 63 70 L 70 82 L 73 98", 10)
    sh.stroke("M 58.4 68.1 L 54 85 L 45 95", 10)
    prohibit(g, sh.tf(S(0.93, None, 65, 72)), auto_center=False)


@sym("1f4f5", "no-mobile-phones sign: plum phone under a red ring and slash")
def _(g):
    sh = Shape().stroke(rrect_d(47, 30, 34, 66, 8), 6).line(58, 40, 70, 40, 4).dot(64, 86, 6)
    prohibit(g, sh)


@sym("1f51e", "no-one-under-eighteen sign: plum numerals 18 inside a red ring and slash")
def _(g):
    prohibit(g, Shape().glyphs("18", 64, 64, 38, grow=2.5, track=0.04))


@sym("2622", "yellow sphere with a bold plum radiation trefoil")
def _(g):
    sphere(g, "yellow")
    # official ratios: disc R, blades from 1.5R to 5R with edges at +-30 deg; the path is inset by e, which the rounding stroke adds back
    u, e = 9.3, 1.5
    ro, ri = 5 * u - e, 1.5 * u + e
    ho, hi = (30 - math.degrees(math.asin(e / r)) for r in (ro, ri))
    sh = Shape().disc(64, 64, u)
    for a in (-90, 30, 150):
        x2, y2 = arc_pt(64, 64, ri, a + hi)
        d = arc(64, 64, ro, a - ho, a + ho) + f" L {f(x2)} {f(y2)} " + arc(64, 64, ri, a + hi, a - hi, move=False) + " Z"
        sh.fill(d, r=2 * e)
    ink(g, "mark", sh)


@sym("1f6d0", "purple badge with a white interfaith place-of-worship pictogram: a kneeling figure in prayer beneath a peaked roof")
def _(g):
    sh = Shape()
    # gentle peaked sanctuary roof
    sh.stroke("M 29 52 L 64 30 L 99 52", 8.5)
    # kneeling figure in side profile facing right, hands raised in prayer
    sh.disc(68.5, 54.5, 7.0)
    sh.stroke("M 51 83 L 59.5 66.5", 11.5)
    sh.stroke("M 61 69 L 71 76 L 81 67", 6.5)
    sh.stroke("M 51 84 L 68 93.5 H 46", 8.5).fill("M 51 83 L 68 93.5 H 45.25 V 83 Z")
    tile(g, "purple"); pict(g, "pict", sh.tf(T(0, 1.6)), "purple")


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


@sym("2721", "blue badge with a white six-pointed star of David made of two overlapping triangles")
def _(g):
    sh = Shape().stroke(triangle_outline(64, 64, 33, -90), 6.5).stroke(triangle_outline(64, 64, 33, 90), 6.5)
    tile(g, "blue"); pict(g, "pict", sh, "blue")


@sym("2638", "orange badge with a white dharma wheel: ring, hub and eight spokes")
def _(g):
    sh = Shape().ring(64, 64, 31, 6.5).disc(64, 64, 10)
    for i in range(8):
        a = math.radians(45 * i)
        sh.line(64, 64, 64 + 38.25 * math.cos(a), 64 + 38.25 * math.sin(a), 5.5)
    tile(g, "orange"); pict(g, "pict", sh, "orange")


@sym("262f", "pearl sphere split into a plum yin half and a pearl yang half, each with a dot of the other colour")
def _(g):
    # the pearl disc stops 1.5px short under the plum half, or it shows as a pale hairline on #1E1F22
    lit(g, "orb", Shape().fill(arc(64, 64, 55, -90, 90) + " " + arc(64, 64, 53.5, 90, 270, move=False, ry=55) + " Z"), "pearl", bbox=(9, 9, 119, 119), hem="#7E8BC4")
    dark_rim(g, Shape().disc(64, 64, 55), op=0.5, color="#7E8BC4")
    dark = (arc(64, 64, 55, -90, -270) + " " + arc(64, 91.5, 27.5, 90, 270, move=False) + " " + arc(64, 36.5, 27.5, 90, -90, move=False) + " Z")
    lit(g, "yin", Shape().fill(dark), "plum", bbox=(9, 9, 119, 119), shadow=None, gloss=True)
    g.layer("yin-hem", f'<g clip-path="url(#{g.i("yin-mask")})"><path d="{arc(64, 64, 55, 90, 300)}" fill="none" stroke="#9C8CC4" stroke-width="3" stroke-opacity="0.38" /></g>')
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
    c1x, c2x = 57.1, 57.1 + d
    px = c1x + a
    ang1 = math.degrees(math.atan2(h, a))
    ang2 = math.degrees(math.atan2(h, px - c2x))
    cres = (arc(c1x, 64, R1, -ang1, -(360 - ang1)) + " " + arc(c2x, 64, r2, ang2, 360 - ang2, move=False) + " Z")
    sh = Shape().fill(cres, r=2).fill(star5(91.1, 64, 13, k=0.46), r=3)
    tile(g, "green"); pict(g, "pict", sh, "green")


@sym("262e", "teal badge with a white peace symbol: ring, vertical bar and two downward spokes")
def _(g):
    sh = Shape().ring(64, 64, 33, 7).line(64, 31, 64, 97, 7)
    sh.line(64, 64, 64 - 22.5, 64 + 22.5, 7).line(64, 64, 64 + 22.5, 64 + 22.5, 7)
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
    sword = Shape().fill("M 36 29 C 20 50 26.8 74 52.4 85.4 L 53.6 82.6 C 38 75.7 32 54 36 29 Z", r=2.5)
    sword.stroke("M 53 84 C 62 88 70 93 76 101", 5.5)
    badge = sh + sword + sword.tf(S(-1, 1, 64, 0))
    tile(g, "orange"); pict(g, "pict", badge, "orange")


# ----------------------------------------------------------------- zodiac
# One series: every sign is drawn as line work with the same stroke and round ends, about 63px across and centred on the tile.
# The font outlines have blunt ends and strokes from 8 to 15px, so none is used.
ZW = 9


def zodiac(sh, sc=1.0, dy=0.0):
    # dy: center() measures curve control points, which lie outside the ink on a sign with a curl at one end
    return center(sh, 64, 64 + dy, sc)


def aries():
    sh = Shape().line(64, 54, 64, 88, ZW)
    return zodiac(sh.stroke(arc(50.5, 54, 13.5, 0, -270), ZW).stroke(arc(77.5, 54, 13.5, 180, 450), ZW))


def taurus():
    return zodiac(Shape().ring(64, 77, 14.5, ZW).stroke("M 37 36.5 C 49 36.5 48 61.5 64 61.5 C 80 61.5 79 36.5 91 36.5", ZW))


def gemini():
    sh = Shape().stroke("M 38 36.5 Q 64 45.5 90 36.5", ZW).stroke("M 38 91.5 Q 64 82.5 90 91.5", ZW)
    return zodiac(sh.line(53, 43, 53, 85, ZW).line(75, 43, 75, 85, ZW))


def cancer():
    half = Shape().ring(47, 54, 9.5, ZW).stroke("M 42.25 45.77 C 52 40.1 74 37.5 91 46", ZW)
    return zodiac(half + half.tf(R(180)))


def leo():
    sc = 0.84
    w = ZW / sc
    sh = Shape().ring(48.5, 72, 10.5, w)
    return zodiac(sh.stroke("M 56 64.5 C 50 56 44 50 44 43 C 44 34 52 28.5 62 28.5 C 73 28.5 81 35 81 44 C 81 56 73 72 73 86 C 73 94 81 99 90 93", w), sc, dy=1.4)


def virgo():
    sc = 0.92
    w = ZW / sc
    sh = Shape().stroke("M 29 36 C 33.4 36 37 39.6 37 44 V 84.5", w)
    sh.stroke("M 37 46 C 37 32.7 53 32.7 53 46 V 84.5", w)
    sh.stroke("M 53 46 C 53 32.7 69 32.7 69 46 V 82 C 69 92 78 98 90 98", w)
    return zodiac(sh.stroke("M 69 56 C 74 44 90 46 90 60 C 90 76 76 86 62 95.7", w), sc, dy=-1.4)


def libra():
    return zodiac(Shape().stroke("M 37 71 H 56 " + arc(64, 56, 17, 118.07, 421.93, move=False) + " H 91", ZW).line(37, 87, 91, 87, ZW))


def scorpio():
    sc = 0.9
    w = ZW / sc
    sh = Shape().stroke("M 29 36 C 33.4 36 37 39.6 37 44 V 88", w)
    sh.stroke("M 37 46 C 37 32.7 53 32.7 53 46 V 88", w)
    sh.stroke("M 53 46 C 53 32.7 69 32.7 69 46 V 79 C 69 87 74 90 82 90 H 88", w)
    return zodiac(sh + head_at(100, 90, 0, hl=16, hw=12, r=7), sc, dy=-1.3)


def sagittarius():
    return zodiac(Shape().line(37, 91, 90, 38, ZW).stroke("M 62 37 H 91 V 66", ZW).line(41, 62, 66, 87, ZW))


def capricorn():
    sc = 0.9
    w = ZW / sc
    sh = Shape().stroke("M 31 37 C 39 35 45 41 45 50 V 77", w)
    sh.stroke("M 45 58 C 45 43 50 34 59 34 C 67 34 70 41 70 50 V 75 C 70 87 63 94 51 94", w)
    return zodiac(sh.ring(81, 75, 11, w), sc)


def aquarius():
    sh = Shape()
    for y in (50, 78):
        sh.poly([(35, y + 7), (46.5, y - 7), (58, y + 7), (69.5, y - 7), (81, y + 7), (92.5, y - 7)], close=False, w=ZW)
    return zodiac(sh)


def pisces():
    return zodiac(Shape().stroke("M 41 36.5 Q 65 64 41 91.5", ZW).stroke("M 87 36.5 Q 63 64 87 91.5", ZW).line(37, 64, 91, 64, ZW))


def ophiuchus():
    sh = Shape().stroke("M 50.5 36.5 V 78 " + arc(64, 78, 13.5, 180, 0, move=False) + " V 36.5", ZW)
    return zodiac(sh.stroke("M 37 64 C 46 50 55 56 64 61 C 73 66 82 72 91 58", ZW))


for _stem, _sign in (("2648", aries), ("2649", taurus), ("264a", gemini), ("264b", cancer), ("264c", leo), ("264d", virgo),
                     ("264e", libra), ("264f", scorpio), ("2650", sagittarius), ("2651", capricorn), ("2652", aquarius),
                     ("2653", pisces), ("26ce", ophiuchus)):
    def _mk(sign):
        def fn(g):
            tile(g, "purple")
            pict(g, "pict", sign(), "purple")
        return fn
    sym(_stem, "violet badge with the white zodiac glyph in bold rounded line work")(_mk(_sign))
