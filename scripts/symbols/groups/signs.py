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


@sym("1f6b0", "blue badge with a large white wall tap, its handle on top, and a water drop falling from the spout")
def _(g):
    sh = Shape().rrect(25, 35, 10, 28, 4).stroke("M 34 49 H 74 Q 86 49 86 61", 12)
    sh.stroke("M 57 49 V 32", 8.5).stroke("M 43 30.5 H 71", 8.5).fill(drop_d(86, 93, 9.5))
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


@sym("1f6b9", "blue badge with a large white standing man: one solid figure with his arms at his sides")
def _(g):
    blue_badge(g, man(64, 25, 0.92))


@sym("1f6ba", "pink-magenta badge with a large white standing woman in a wide flared dress")
def _(g):
    blue_badge(g, woman(64, 25, 0.92), ramp="pink")


@sym("1f6bb", "blue badge with a white man and woman separated by a slim vertical divider")
def _(g):
    sh = man(40.5, 33.5, 0.72, gap=2.6) + woman(87.5, 33.5, 0.72)
    sh.line(64, 32, 64, 96, 3.6)
    blue_badge(g, sh)


@sym("1f6be", "blue badge with the bold white letters WC")
def _(g):
    blue_badge(g, Shape().glyphs("WC", 64, 64, 32, grow=3.0))


@sym("1f6c3", "blue badge with a solid white suitcase and a bold blue check mark cut into it")
def _(g):
    blue_badge(g, suitcase(64, 69, 64, 46, solid=True))
    lit(g, "check", Shape().stroke(check_d(64, 69.5, 1.0), 8), "blue", bbox=(15, 15, 113, 113), shadow=None, gloss=False, crown=0)


@sym("1f6c4", "blue badge with a solid white suitcase standing on a conveyor belt with four blue rollers")
def _(g):
    blue_badge(g, suitcase(64, 54, 56, 40, solid=True).rrect(23, 81, 82, 21, 10.5))
    rollers = Shape()
    for x in (38, 55.33, 72.67, 90):
        rollers.disc(x, 91.5, 4.6)
    lit(g, "rollers", rollers, "blue", bbox=(15, 15, 113, 113), shadow=None, gloss=False, crown=0)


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


@sym("1f6b3", "a plum bicycle under a red ring and slash")
def _(g):
    sh = Shape()
    sh.ring(44, 72, 12, 5.5).ring(84, 72, 12, 5.5)
    sh.stroke("M 44 72 L 58 52 H 76 L 84 72 M 58 52 L 66 72 H 44", 5)
    sh.stroke("M 76 52 L 72 43 H 80", 5).stroke("M 58 52 L 56 45 M 51 45 H 61", 5)
    prohibit(g, sh)


@sym("1f6ad", "a plum cigarette with smoke under a red ring and slash")
def _(g):
    sh = Shape().rrect(34.5, 61, 14, 11, 3.5).rrect(52, 61, 31.5, 11, 3.5).rrect(87, 61, 6.5, 11, 2.5)
    sh.stroke("M 90 57 C 90 51 82 50.5 82 44.5 C 82 39.5 87.5 39.5 87.5 34", 4.6)
    prohibit(g, sh, auto_center=False)


@sym("1f6af", "a plum figure tossing a scrap of litter toward a bin under a red ring and slash")
def _(g):
    # the figure stands above the slash, the scrap and the bin below it, so the slash hides none of them
    sh = Shape().disc(80, 33, 7.2)
    sh.stroke("M 82 47 L 84.5 59", 12).stroke("M 84.6 45.6 L 93.5 57", 5.8).stroke("M 79.7 45.2 L 65.5 49", 5.8)
    sh.stroke("M 82.5 60 L 81 71.5", 6.8).stroke("M 87 60 L 91.5 74", 6.8)
    sh = sh.tf(S(0.95, None, 84, 52))
    sh.fill(rpoly([(37, 49.5), (45.5, 53), (42, 61.5), (33.5, 58)], 2))
    sh.fill(rpoly([(31, 68.5), (60, 68.5), (56, 92), (35, 92)], 3))
    prohibit(g, sh, auto_center=False)


@sym("1f6b1", "a large plum tap crossing the slash, with its handle above it and the spout and falling drop below, under a red ring and slash")
def _(g):
    # turned to the left, so that the slash crosses nothing but plain pipe
    sh = Shape().stroke("M 98 53.5 H 50 Q 39.5 53.5 39.5 63", 10)
    sh.stroke("M 78 53 V 37", 7.5).stroke("M 68 36 H 88", 7.5).fill(drop_d(39.5, 86, 7))
    prohibit(g, sh, auto_center=False)


@sym("1f6b7", "a plum walking person under a red ring and slash")
def _(g):
    # the leaning torso runs across the slash, so chest and hips both stay visible
    sh = Shape().disc(71, 31, 8.5)
    sh.stroke("M 67 49 L 61 69", 15.5)
    sh.stroke("M 70.2 46.6 L 78 60 L 88 66", 7.5)
    sh.stroke("M 64.8 45.7 L 52 56 L 47 68", 7.5)
    sh.stroke("M 63 70 L 70 82 L 73 98", 10)
    sh.stroke("M 58.4 68.1 L 54 85 L 45 95", 10)
    prohibit(g, sh.tf(S(0.93, None, 65, 72)), auto_center=False)


@sym("1f4f5", "a plum phone under a red ring and slash")
def _(g):
    sh = Shape().stroke(rrect_d(47, 30, 34, 66, 8), 6).line(58, 40, 70, 40, 4).dot(64, 86, 6)
    prohibit(g, sh)


@sym("1f51e", "plum numerals 18 inside a red ring and slash")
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


@sym("1f6d0", "a purple badge with a white interfaith pictogram, a kneeling figure in prayer beneath a peaked roof")
def _(g):
    sh = Shape().stroke("M 27 48 L 64 25 L 101 48", 8.5)
    # kneeling in profile to the right: back over the heels, the joined forearms raised in front of the chest
    sh.disc(62, 51.5, 8.6).stroke("M 51.5 83 L 58 70", 14.5).stroke("M 61 69 L 72 79.5 L 84 65", 8)
    sh.fill(rpoly([(44.2, 83), (57, 78), (74, 91), (76, 102), (41, 102)], [0.1, 2, 5, 4.5, 4.5]))
    tile(g, "purple"); pict(g, "pict", sh, "purple")


@sym("269b", "a teal badge with a white atom, one upright orbit crossed by two tilted ones around a round nucleus")
def _(g):
    sh2 = Shape().disc(64, 64, 8)
    for a in (30, 90, 150):
        sh2 = sh2 + Shape().stroke(arc(64, 64, 36, -90, 270, ry=14) + " Z", 5.5).tf(R(a, 64, 64))
    tile(g, "teal"); pict(g, "pict", sh2, "teal")


def om():
    from glyph_data import GLYPHS
    parts = [p for p in re.split(r"(?=M)", GLYPHS["ॐ"][1]) if p]
    x0, y0, x1, y1 = path_bbox(GLYPHS["ॐ"][1])
    sc = 76 / max(x1 - x0, y1 - y0)
    dx, dy = 64 - (x0 + x1) / 2 * sc, 68 - (y0 + y1) / 2 * sc
    sh = Shape().fill(place("".join(parts[:3]), sc, dx, dy), r=0.6)
    # the font's crescent has blunt ends and closes round its dot at 16px, so both are drawn here at the font's place
    dot, moon = path_bbox(place(parts[3], sc, dx, dy)), path_bbox(place(parts[4], sc, dx, dy))
    cx, top = (dot[0] + dot[2]) / 2, moon[1] - 1.5
    sh.fill(f"M {f(cx - 14)} {f(top)} C {f(cx - 11)} {f(top + 19)} {f(cx + 11)} {f(top + 19)} {f(cx + 14)} {f(top)} "
            f"C {f(cx + 7)} {f(top + 8.5)} {f(cx - 7)} {f(top + 8.5)} {f(cx - 14)} {f(top)} Z", r=2)
    return sh.disc(cx, top - 5, 5.8)


@sym("1f549", "red badge with the large white Om syllable, a tapered crescent and a dot above it")
def _(g):
    tile(g, "red"); pict(g, "pict", om(), "red")


def triangle_outline(cx, cy, R_, ang):
    pts = [(cx + R_ * math.cos(math.radians(ang + 120 * i)), cy + R_ * math.sin(math.radians(ang + 120 * i))) for i in range(3)]
    return poly_d(pts)


@sym("2721", "blue badge with a white six-pointed star of David made of two overlapping triangles")
def _(g):
    sh = Shape().stroke(triangle_outline(64, 64, 33, -90), 6.5).stroke(triangle_outline(64, 64, 33, 90), 6.5)
    tile(g, "blue"); pict(g, "pict", sh, "blue")


@sym("2638", "an orange badge with a white dharma wheel: a broad ring, an open hub and eight spokes that end in small beads on the rim")
def _(g):
    # beads, not handles: spokes that run on past the rim make it a ship's wheel
    sh = Shape().ring(64, 64, 33, 8).ring(64, 64, 10, 6)
    for a in range(0, 360, 45):
        sh.line(*arc_pt(64, 64, 10, a), *arc_pt(64, 64, 38.5, a), 5.5).disc(*arc_pt(64, 64, 38.5, a), 3.6)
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


@sym("2626", "a purple badge with a white cross that has a short top bar, a long crossbar and a slanted foot bar")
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


@sym("262e", "a teal badge with a white ring, a vertical bar and two downward spokes")
def _(g):
    sh = Shape().ring(64, 64, 33, 7).line(64, 31, 64, 97, 7)
    sh.line(64, 64, 64 - 22.5, 64 + 22.5, 7).line(64, 64, 64 + 22.5, 64 + 22.5, 7)
    tile(g, "teal"); pict(g, "pict", sh, "teal")


@sym("1f54e", "blue badge with a white nine-branch menorah: four nested arms either side of a taller, heavier central stem and a flame on each tip")
def _(g):
    # stem, base and outer arm carry the sign at 16px, where nine equal arms are a grid
    sh = Shape().line(64, 40, 64, 101, 9).line(43, 101.5, 85, 101.5, 9)
    for k in range(1, 5):
        rx, ry = 10.1 * k, 8.8 * k
        sh.stroke(f"M {f(64 - rx)} 53 V 59 " + arc(64, 59, rx, 180, 0, move=False, ry=ry) + " V 53", 5.6 if k == 4 else 4)
    for k in range(-4, 5):
        sh.fill(drop_d(64 + 10.1 * k, 44.5, 4) if k else drop_d(64, 29, 5))
    tile(g, "blue"); pict(g, "pict", sh.tf(T(0, 1.2)), "blue")


@sym("1f52f", "purple badge with a white six-pointed star with plain pointed tips and a dot in the middle")
def _(g):
    sh = Shape().stroke(triangle_outline(64, 64, 33, -90), 6).stroke(triangle_outline(64, 64, 33, 90), 6).disc(64, 64, 6.5)
    tile(g, "purple"); pict(g, "pict", sh, "purple")


@sym("1faaf", "an orange badge with a white double-edged blade inside a ring and two curved swords crossing at the hilts")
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
