"""Gender, math, punctuation, currency and other symbols."""
import math
from symlib import *
from pics import *
from reg import sym


def fontmark(ch, cx=64, cy=64, size=58, grow=2.0, mode="box"):
    return Shape().glyphs(ch, cx, cy, size, mode=mode, grow=grow)


def badge(g, sh, ramp, op=0.4):
    tile(g, ramp)
    pict(g, "pict", sh, ramp, op=op)


# ----------------------------------------------------------------- gender
@sym("2640", "pink badge with the white female sign: ring over a cross")
def _(g):
    badge(g, fontmark("♀", 64, 64, 66, 2.6), "pink")


@sym("2642", "blue badge with the white male sign: ring with an arrow at the upper right")
def _(g):
    badge(g, fontmark("♂", 64, 64, 66, 2.6), "blue")


@sym("26a7", "purple badge with the white transgender sign combining ring, arrow, cross and bar")
def _(g):
    badge(g, fontmark("⚧", 64, 64, 68, 2.6), "purple")


# ----------------------------------------------------------------- math
@sym("2716", "plum badge with a bold white multiplication cross")
def _(g):
    badge(g, Shape().line(40, 40, 88, 88, 14).line(88, 40, 40, 88, 14), "slate")


@sym("2795", "green badge with a bold white plus")
def _(g):
    badge(g, Shape().fill(cross_d(64, 64, 31, 8.5, 3), r=3), "green")


@sym("2796", "orange badge with a bold white minus bar")
def _(g):
    badge(g, Shape().rrect(30, 54.5, 68, 19, 9.5), "orange")


@sym("2797", "blue badge with a white division sign: a bar between two dots")
def _(g):
    badge(g, Shape().rrect(30, 56, 68, 16, 8).disc(64, 36, 9.5).disc(64, 92, 9.5), "blue")


@sym("1f7f0", "teal badge with two stacked white equals bars")
def _(g):
    badge(g, Shape().rrect(30, 41, 68, 15, 7.5).rrect(30, 72, 68, 15, 7.5), "teal")


@sym("267e", "purple badge with a white infinity loop")
def _(g):
    pts = []
    for i in range(80):
        t = 2 * math.pi * i / 80
        den = 1 + math.sin(t) ** 2
        pts.append((64 + 34.5 * math.cos(t) / den, 64 + 34.5 * math.sin(t) * math.cos(t) / den * 1.32))
    badge(g, Shape().stroke(catmull(pts, closed=True), 11.5), "purple")


# ----------------------------------------------------------------- punctuation
def bang(cx=64, top=12):
    sh = Shape().fill(rpoly([(cx - 7, top + 5), (cx + 7, top + 5), (cx + 2.5, top + 68), (cx - 2.5, top + 68)], 3), r=10)
    return sh.disc(cx, top + 98, 11)


def quest(cx=64, top=10):
    sh = Shape().stroke(arc(cx, top + 32, 24, 168, 450) + f" V {f(top + 70)}", 16)
    return sh.disc(cx, top + 94, 10.5)


def scaled(sh, sc, cx, cy, ox=0, oy=0):
    return sh.tf(mm(T(ox, oy), S(sc, sc, cx, cy)))


@sym("2757", "free-standing glossy red exclamation mark with a tapered stem and a round dot")
def _(g):
    lit(g, "mark", bang(), "red", shadow_op=0.28)


@sym("2755", "free-standing pearl-white exclamation mark with a periwinkle hem")
def _(g):
    lit(g, "mark", bang(), "pearl", hem="#7E8BC4", shadow="#7E8BC4", shadow_op=0.5)   # v1.3.14: deeper hem, held on #FFFFFF at 16px


@sym("2753", "free-standing glossy red question mark with a round hook and dot")
def _(g):
    lit(g, "mark", quest(), "red", shadow_op=0.28)


@sym("2754", "free-standing pearl-white question mark with a periwinkle hem")
def _(g):
    lit(g, "mark", quest(), "pearl", hem="#7E8BC4", shadow="#7E8BC4", shadow_op=0.5)   # v1.3.14: deeper hem, held on #FFFFFF at 16px


@sym("203c", "two free-standing glossy red exclamation marks side by side")
def _(g):
    sh = scaled(bang(), 0.8, 64, 64, -23, 0) + scaled(bang(), 0.8, 64, 64, 23, 0)
    lit(g, "mark", sh, "red", shadow_op=0.28)


@sym("2049", "a glossy red exclamation mark beside a glossy red question mark")
def _(g):
    sh = scaled(bang(), 0.8, 64, 64, -24, 0) + scaled(quest(), 0.8, 64, 64, 24, 3)
    lit(g, "mark", sh, "red", shadow_op=0.28)


@sym("3030", "purple badge with a bold white wavy dash")
def _(g):
    sh = Shape().stroke("M 30 66 C 36 46 47 46 53 64 C 59 82 70 82 76 64 C 82 46 92 46 98 62", 11.5)
    badge(g, sh, "purple")


# ----------------------------------------------------------------- currency
@sym("1f4b1", "green badge with a white dollar sign and yen sign above two opposing exchange arrows")
def _(g):
    sh = Shape().glyphs("$", 44, 44, 26, grow=2.2) + Shape().glyphs("¥", 84, 44, 26, grow=2.2)
    sh = sh + at(harrow(54, 12, 15, 7, r=6), 64, 72, 0) + at(harrow(54, 12, 15, 7, r=6), 64, 90, 180)
    badge(g, sh, "green")


@sym("1f4b2", "green badge with a large bold white dollar sign")
def _(g):
    badge(g, Shape().glyphs("$", 64, 64, 56, grow=2.6), "green")


# ----------------------------------------------------------------- other symbols
@sym("2695", "teal badge with the white staff of Asclepius: a rod with a coiled serpent")
def _(g):
    badge(g, fontmark("⚕", 64, 64, 66, 2.6), "teal")


@sym("267b", "green badge with the white recycling symbol: three bent arrows chasing in a triangle")
def _(g):
    badge(g, fontmark("♻", 64, 64, 68, 2.6), "green")


@sym("269c", "free-standing glossy gold fleur-de-lis with a bound base")
def _(g):
    lit(g, "lily", fontmark("⚜", 64, 64, 100, 2.6), "gold", shadow_op=0.3)


@sym("1f531", "free-standing glossy gold trident with three barbed prongs")
def _(g):
    sh = Shape()
    sh.stroke("M 64 34 V 108", 9)
    sh.stroke("M 38 36 V 56 C 38 72 50 78 64 78 C 78 78 90 72 90 56 V 36", 8.5)
    for cx, y in ((38, 22), (64, 14), (90, 22)):
        sh.fill(rpoly([(cx, y - 5), (cx + 8, y + 15), (cx - 8, y + 15)], 3), r=4)
    lit(g, "fork", sh, "gold", shadow_op=0.3)


@sym("1f4db", "glossy red tulip-shaped Japanese name badge with three rounded petals and a clean pearl-white label window inside")
def _(g):
    # Iconic Japanese kindergarten tulip-shaped name badge (nafuda)
    tulip = (
        "M 64 18 "
        "C 70 18 76 34 81 42 "
        "C 83 45 86 44 89 39 "
        "C 94 31 99 20 104 22 "
        "C 110 24 113 42 112 62 "
        "C 111 88 94 110 64 110 "
        "C 34 110 17 88 16 62 "
        "C 15 42 18 24 24 22 "
        "C 29 20 34 31 39 39 "
        "C 42 44 45 45 47 42 "
        "C 52 34 58 18 64 18 Z"
    )
    lit(g, "badge", Shape().fill(tulip), "red", bbox=(16, 18, 112, 110), shadow_op=0.28, shadow_off=(1.0, 2.0))
    pict(g, "label", Shape().rrect(32, 60, 64, 29, 9), "red", op=0.35)


@sym("1f530", "split beginner mark: a rounded V-shaped shield, yellow on the left half and green on the right")
def _(g):
    L = rpoly([(22, 20), (64, 40), (64, 114), (22, 72)], [9, 6, 6, 9])
    Rr = rpoly([(106, 20), (64, 40), (64, 114), (106, 72)], [9, 6, 6, 9])
    lit(g, "left", Shape().fill(L), "yellow", bbox=(22, 20, 106, 114), shadow_op=0.26)
    lit(g, "right", Shape().fill(Rr), "green", bbox=(22, 20, 106, 114), shadow_op=0.26)


@sym("2b55", "glossy hollow red ring")
def _(g):
    lit(g, "ring", Shape().ring(64, 64, 47, 17), "red", bbox=(8, 8, 120, 120), shadow_op=0.28)


@sym("2705", "green badge with a bold white check mark")
def _(g):
    badge(g, Shape().stroke(check_d(64, 62, 1.55), 14), "green")


@sym("2611", "pearl-white badge with a periwinkle hem and a bold blue check mark")
def _(g):
    tile(g, "pearl", name="tile", hem="#7E8BC4")
    lit(g, "check", Shape().stroke(check_d(64, 62, 1.55), 14), "blue", shadow_op=0.3)


@sym("2714", "heavy glossy plum check mark")
def _(g):
    ck = Shape().stroke(check_d(64, 66, 2.0), 17)
    lit(g, "check", ck, "plum", shadow=None, hem="#B7A9D9")
    dark_rim(g, ck)   # v1.3.14: the plum check vanished on #1E1F22 at 24/16px


@sym("274c", "free-standing glossy red cross mark")
def _(g):
    sh = Shape().line(30, 30, 98, 98, 19).line(98, 30, 30, 98, 19)
    lit(g, "cross", sh, "red", shadow_op=0.28)


@sym("274e", "green badge with a bold white cross")
def _(g):
    badge(g, Shape().line(40, 40, 88, 88, 14).line(88, 40, 40, 88, 14), "green")


def loop_pts(a, b, c, lo, hi, cx=64, cy=64, k=0.0, n=70, ky=1.0):
    pts = []
    for i in range(n + 1):
        t = lo + (hi - lo) * i / n
        pts.append((cx + a * t - b * math.sin(t), cy - c * math.cos(t) * ky))
    return pts


@sym("27b0", "free-standing glossy orange curly loop: a ribbon that rises, loops once and falls away")
def _(g):
    pts = loop_pts(15, 30, 26, -3.0, 3.0, cy=62)
    lit(g, "loop", Shape().stroke(catmull(pts), 11), "orange", shadow_op=0.28)


@sym("2733", "green badge with a white eight-spoked asterisk")
def _(g):
    sh = Shape()
    for a in range(4):
        sh.line(64 + 34 * math.cos(math.radians(a * 45)), 64 + 34 * math.sin(math.radians(a * 45)),
                64 - 34 * math.cos(math.radians(a * 45)), 64 - 34 * math.sin(math.radians(a * 45)), 11)
    badge(g, sh, "green")


@sym("2734", "orange badge with a white eight-pointed star")
def _(g):
    sh = Shape().fill(rpoly(star_pts(64, 64, 42, 22, 8), 2), r=3)
    badge(g, sh, "orange")


@sym("2747", "green badge with a white four-pointed sparkle and four small diagonal dots")
def _(g):
    sh = Shape().fill("M 64 27 Q 64 64 101 64 Q 64 64 64 101 Q 64 64 27 64 Q 64 64 64 27 Z", r=5.5)
    for a in (45, 135, 225, 315):
        x, y = arc_pt(64, 64, 30.5, a)
        sh.dot(x, y, 8.5)
    badge(g, sh, "green")


@sym("a9", "dark plum badge with the white copyright sign")
def _(g):
    badge(g, fontmark("©", 64, 64, 62, 2.0), "slate")


@sym("ae", "dark plum badge with the white registered sign")
def _(g):
    badge(g, fontmark("®", 64, 64, 62, 2.0), "slate")


@sym("2122", "dark plum badge with the white trade mark letters TM")
def _(g):
    badge(g, fontmark("™", 64, 64, 64, 2.0), "slate")


@sym("1fadf", "glossy purple paint splatter: a round central blob with six pointed splashes and flying droplets")
def _(g):
    pts = []
    n = 120
    spikes = [0.2, 1.25, 2.3, 3.4, 4.35, 5.4]
    for i in range(n):
        th = 2 * math.pi * i / n
        r = 27 + 3.5 * math.sin(3 * th + 1) + 2 * math.sin(5 * th)
        for k, sk in enumerate(spikes):
            dth = math.atan2(math.sin(th - sk), math.cos(th - sk))
            r += (17 + 5 * (k % 2)) * math.exp(-(dth / 0.2) ** 2)
        pts.append((62 + r * math.cos(th), 66 + r * math.sin(th)))
    sh = Shape().fill(catmull(pts[::3], closed=True), r=0)
    sh.disc(104, 36, 6.5).disc(22, 98, 6).disc(100, 100, 4.5).disc(26, 34, 5).disc(112, 70, 3.5)
    lit(g, "splat", sh, "purple", shadow_op=0.28)
