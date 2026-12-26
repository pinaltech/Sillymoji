"""Audio/video, device and mobile symbols (25)."""
import math
from symlib import *
from pics import *
from reg import sym


def av(g, sh, ramp="blue", low=0.0):
    """`low` drops the bounce below the sign (share of its height), so a small detached part at the bottom stays white."""
    slate_tile(g) if ramp == "slate" else tile(g, ramp)
    x0, y0, x1, y1 = sh.bbox()
    pict(g, "pict", sh, ramp, bbox=(x0, y0, x1, y1 + low * (y1 - y0)) if low else None)


def tri(cx, cy, w, h, ang, r):
    """Triangle pointing along ang (0 = right) whose ink is exactly w (along) x h (across). Corners are true arcs: rpoly
    shrinks a sharp corner and swells beside it."""
    slope = math.degrees(math.atan2(h / 2 - r, w - 2 * r))
    parts = []
    for x, y, a0, a1 in ((w / 2 - r, 0, slope - 90, 90 - slope), (r - w / 2, h / 2 - r, 90 - slope, 180), (r - w / 2, r - h / 2, 180, 270 + slope)):
        x, y = apply(R(ang, 0, 0), x, y)
        parts.append(arc(cx + x, cy + y, r, a0 + ang, a1 + ang))
    return Shape().fill(" ".join(parts).replace(" M", " L") + " Z")


# single and double triangles sit slightly toward their tip, because most of their area is at the base
def play(ang):
    dx, dy = arc_pt(0, 0, 2.5, ang)
    return tri(64 + dx, 64 + dy, 44, 50, ang, 7)


def fast(ang):
    sh = Shape()
    for k in (-16, 18):
        dx, dy = arc_pt(0, 0, k, ang)
        sh = sh + tri(64 + dx, 64 + dy, 28, 40, ang, 5.5)
    return sh


@sym("25b6", "blue badge with a bold white rounded play triangle")
def _(g):
    av(g, play(0))


@sym("25c0", "blue badge with a bold white rounded reverse triangle")
def _(g):
    av(g, play(180))


@sym("23e9", "blue badge with two white play triangles side by side for fast forward")
def _(g):
    av(g, fast(0))


@sym("23ea", "blue badge with two white reverse triangles side by side for fast reverse")
def _(g):
    av(g, fast(180))


def next_track():
    return tri(54.5, 64, 35, 46, 0, 5.5) + Shape().rrect(79, 40, 12, 48, 5)


@sym("23ed", "blue badge with a white play triangle followed by a vertical bar for next track")
def _(g):
    av(g, next_track())


@sym("23ee", "blue badge with a white vertical bar followed by a reverse triangle for last track")
def _(g):
    av(g, next_track().tf(R(180)))


@sym("23ef", "blue badge with a white play triangle beside two pause bars")
def _(g):
    av(g, tri(47, 64, 32, 44, 0, 5.5) + Shape().rrect(70, 41, 11, 46, 4.5) + Shape().rrect(86, 41, 11, 46, 4.5))


@sym("1f53c", "blue badge with a single white upward triangle")
def _(g):
    av(g, play(-90))


@sym("1f53d", "blue badge with a single white downward triangle")
def _(g):
    av(g, play(90))


@sym("23eb", "blue badge with two stacked white upward triangles for fast up")
def _(g):
    av(g, fast(-90))


@sym("23ec", "blue badge with two stacked white downward triangles for fast down")
def _(g):
    av(g, fast(90))


@sym("23f8", "blue badge with two thick white pause bars")
def _(g):
    av(g, Shape().rrect(37, 34, 18, 60, 7) + Shape().rrect(73, 34, 18, 60, 7))


@sym("23f9", "blue badge with a white rounded stop square")
def _(g):
    av(g, Shape().rrect(36, 36, 56, 56, 11))


@sym("23fa", "red badge with a white record circle")
def _(g):
    av(g, Shape().disc(64, 64, 28), ramp="red")


@sym("23cf", "blue badge with a white eject triangle above a flat bar")
def _(g):
    av(g, tri(64, 54, 36, 52, -90, 6) + Shape().rrect(36, 78, 56, 14, 6))


@sym("1f500", "blue badge with two white arrows crossing in a shuffle, heads pointing right")
def _(g):
    sh = Shape().stroke("M 29.75 44 H 38 C 60 44 58 84 80 84 H 84", 9).stroke("M 29.75 84 H 38 C 60 84 58 44 80 44 H 84", 9)
    sh = sh + head_at(102.75, 44, 0, hl=20, hw=17, r=8) + head_at(102.75, 84, 0, hl=20, hw=17, r=8)
    av(g, sh)


def repeat_pair():
    top = Shape().stroke("M 30.5 62 V 58 " + arc(46.5, 58, 16, 180, 270, move=False) + " H 80", 9) + head_at(102, 42, 0, hl=24, hw=17, r=8)
    return top + top.tf(R(180))


@sym("1f501", "blue badge with two white arrows looping clockwise around an oval for repeat")
def _(g):
    av(g, repeat_pair())


@sym("1f502", "blue badge with a looping white repeat oval round a large bold numeral one for repeat single")
def _(g):
    # wider and thinner than the plain loop: the numeral is all that tells the two apart
    top = Shape().stroke("M 28 61 V 51 " + arc(43, 51, 15, 180, 270, move=False) + " H 89", 8) + head_at(103, 36, 0, hl=20, hw=13, r=6)
    av(g, top + top.tf(R(180)) + Shape().glyphs("1", 63, 64, 34, grow=5))


@sym("1f3a6", "a pink badge with a white film camera, two reels on top of a boxy body with a flared lens")
def _(g):
    sh = Shape().disc(41.75, 43.5, 10).disc(64.25, 43.5, 10)
    sh.rrect(28, 56, 50, 38, 9)
    sh.poly([(84, 70), (96.5, 59.5), (96.5, 90.5), (84, 80)], r=7)
    av(g, sh, ramp="pink")


@sym("1f505", "orange badge with a small white sun and short rays for dim")
def _(g):
    sh = Shape().disc(64, 64, 10) + sun_rays(64, 64, 20, 28, 8, 6)
    av(g, sh, ramp="orange", low=0.35)


@sym("1f506", "orange badge with a big white sun and long rays for bright")
def _(g):
    sh = Shape().disc(64, 64, 15) + sun_rays(64, 64, 24.5, 36.5, 8, 7.2)
    av(g, sh, ramp="orange", low=0.35)


@sym("1f4f6", "green badge with four white signal bars rising left to right")
def _(g):
    sh = Shape()
    for i, h in enumerate((18, 32, 46, 60)):
        sh.rrect(31 + i * 17, 94 - h, 12, h, 5)
    av(g, sh, ramp="green")


@sym("1f6dc", "teal badge with a white wifi dot and three radiating arcs")
def _(g):
    sh = Shape().dot(64, 88, 13)
    for r_ in (20, 36, 52):
        sh.stroke(arc(64, 90, r_, 227, 313), 8)
    av(g, sh, ramp="teal", low=0.35)


@sym("1f4f3", "purple badge with a white phone outline and vibration arcs either side")
def _(g):
    sh = Shape().stroke(rrect_d(51, 33, 26, 62, 6.5), 6.0).dot(64, 84, 5.5)
    for dx in (-1, 1):
        for r_ in (26.5, 37.5):
            a0 = 180 - 26 if dx < 0 else -26
            sh.stroke(arc(64, 64, r_, a0, a0 + 52), 5.2)
    av(g, sh, ramp="purple")


def slashed(rects, x1, y1, x2, y2, w, gap):
    """Outer rounded box minus the inner one, with a clear band beside a slash of width w: white on white needs the gap."""
    import pyclipper
    k = 1000

    def rbox(x, y, bw, bh, r, n=16):
        return [(cx + r * math.cos(math.radians(a + 90 * i / n)), cy + r * math.sin(math.radians(a + 90 * i / n)))
                for cx, cy, a in ((x + bw - r, y + r, -90), (x + bw - r, y + bh - r, 0), (x + r, y + bh - r, 90), (x + r, y + r, 180))
                for i in range(n + 1)]
    ln = math.hypot(x2 - x1, y2 - y1)
    ux, uy, half = (x2 - x1) / ln, (y2 - y1) / ln, w / 2 + gap
    # the band is longer than the slash, so its square ends never cut into the box
    ax, ay, bx, by = x1 - ux * 20, y1 - uy * 20, x2 + ux * 20, y2 + uy * 20
    # wound the same way as the boxes: opposite windings cancel out where they overlap
    band = [(ax + uy * half, ay - ux * half), (bx + uy * half, by - ux * half), (bx - uy * half, by + ux * half), (ax - uy * half, ay + ux * half)]
    pc = pyclipper.Pyclipper()
    for poly, kind in ((rbox(*rects[0]), pyclipper.PT_SUBJECT), (rbox(*rects[1]), pyclipper.PT_CLIP), (band, pyclipper.PT_CLIP)):
        pc.AddPath([(round(x * k), round(y * k)) for x, y in poly], kind, True)
    res = pc.Execute(pyclipper.CT_DIFFERENCE, pyclipper.PFT_NONZERO, pyclipper.PFT_NONZERO)
    return Shape().fill(" ".join(poly_d([(x / k, y / k) for x, y in pl]) for pl in res)).line(x1, y1, x2, y2, w)


@sym("1f4f4", "dark plum badge with a white phone outline crossed by a diagonal slash for phone off")
def _(g):
    sh = slashed(((43.75, 24.75, 40.5, 78.5, 11), (50.25, 31.25, 27.5, 65.5, 4.75)), 34, 34, 94, 94, 8, 2.6).dot(64, 88, 6)
    av(g, sh, ramp="slate")
