"""Audio/video, device and mobile symbols (25)."""
import math
from symlib import *
from pics import *
from reg import sym


def av(g, sh, ramp="blue"):
    slate_tile(g) if ramp == "slate" else tile(g, ramp)
    pict(g, "pict", sh, ramp)


def tri_r(x0, w=30, h=44, cy=64, r=7):
    return Shape().fill(rpoly([(x0, cy - h / 2), (x0, cy + h / 2), (x0 + w, cy)], r), r=0)


def tri_l(x0, w=30, h=44, cy=64, r=7):
    return Shape().fill(rpoly([(x0 + w, cy - h / 2), (x0 + w, cy + h / 2), (x0, cy)], r), r=0)


def tri_u(cx, cy, w=48, h=38, r=7):
    return Shape().fill(rpoly([(cx, cy - h / 2), (cx + w / 2, cy + h / 2), (cx - w / 2, cy + h / 2)], r))


def tri_d(cx, cy, w=48, h=38, r=7):
    return Shape().fill(rpoly([(cx, cy + h / 2), (cx + w / 2, cy - h / 2), (cx - w / 2, cy - h / 2)], r))


@sym("25b6", "blue badge with a bold white rounded play triangle")
def _(g):
    av(g, tri_r(44, 46, 54, r=9))


@sym("25c0", "blue badge with a bold white rounded reverse triangle")
def _(g):
    av(g, tri_l(38, 46, 54, r=9))


@sym("23e9", "blue badge with two white play triangles side by side for fast forward")
def _(g):
    av(g, tri_r(34.7, 31, 46) + tri_r(66.7, 31, 46))


@sym("23ea", "blue badge with two white reverse triangles side by side for fast reverse")
def _(g):
    av(g, tri_l(30.3, 31, 46) + tri_l(62.3, 31, 46))


@sym("23ed", "blue badge with a white play triangle followed by a vertical bar for next track")
def _(g):
    av(g, tri_r(37, 36, 46) + Shape().rrect(79, 40, 12, 48, 5))


@sym("23ee", "blue badge with a white vertical bar followed by a reverse triangle for last track")
def _(g):
    av(g, tri_l(55, 36, 46) + Shape().rrect(37, 40, 12, 48, 5))


@sym("23ef", "blue badge with a white play triangle beside two pause bars")
def _(g):
    av(g, tri_r(28, 33, 46) + Shape().rrect(70, 41, 11, 46, 4.5) + Shape().rrect(86, 41, 11, 46, 4.5))


@sym("1f53c", "blue badge with a single white upward triangle")
def _(g):
    av(g, tri_u(64, 62, 62, 50, 9))


@sym("1f53d", "blue badge with a single white downward triangle")
def _(g):
    av(g, tri_d(64, 66, 62, 50, 9))


@sym("23eb", "blue badge with two stacked white upward triangles for fast up")
def _(g):
    av(g, tri_u(64, 46, 50, 32, 7) + tri_u(64, 80, 50, 32, 7))


@sym("23ec", "blue badge with two stacked white downward triangles for fast down")
def _(g):
    av(g, tri_d(64, 48, 50, 32, 7) + tri_d(64, 82, 50, 32, 7))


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
    av(g, tri_u(64, 54, 56, 36, 8) + Shape().rrect(36, 78, 56, 14, 6))


@sym("1f500", "blue badge with two white arrows crossing in a shuffle, heads pointing right")
def _(g):
    sh = Shape().stroke("M 29.5 44 H 38 C 60 44 58 84 80 84 H 84", 8.5).stroke("M 29.5 84 H 38 C 60 84 58 44 80 44 H 84", 8.5)
    sh = sh + head_at(102.75, 44, 0, hl=20, hw=17, r=8) + head_at(102.75, 84, 0, hl=20, hw=17, r=8)
    av(g, sh)


def repeat_pair():
    top = Shape().stroke("M 30.5 62 V 58 " + arc(46.5, 58, 16, 180, 270, move=False) + " H 80", 9) + head_at(102, 42, 0, hl=24, hw=17, r=8)
    return top + top.tf(R(180))


@sym("1f501", "blue badge with two white arrows looping clockwise around an oval for repeat")
def _(g):
    av(g, repeat_pair())


@sym("1f502", "blue badge with a looping white repeat oval and the numeral one in the middle for repeat single")
def _(g):
    av(g, repeat_pair() + Shape().glyphs("1", 64, 64, 20, grow=2.2))


@sym("1f3a6", "pink badge with a white film camera: two reels on top, boxy body and a flared lens")
def _(g):
    sh = Shape().disc(43, 42.5, 10).disc(65, 42.5, 10)
    sh.rrect(28, 55.5, 50, 38, 9)
    sh.fill(rpoly([(80, 67.5), (100, 53.5), (100, 95.5), (80, 81.5)], 4))
    av(g, sh, ramp="pink")


@sym("1f505", "orange badge with a small white sun and short rays for dim")
def _(g):
    sh = Shape().disc(64, 64, 10) + sun_rays(64, 64, 20, 28, 8, 6)
    av(g, sh, ramp="orange")


@sym("1f506", "orange badge with a big white sun and long rays for bright")
def _(g):
    sh = Shape().disc(64, 64, 15) + sun_rays(64, 64, 24.5, 36.5, 8, 7.2)
    av(g, sh, ramp="orange")


@sym("1f4f6", "green badge with four white signal bars rising left to right")
def _(g):
    sh = Shape()
    for i, h in enumerate((18, 32, 46, 60)):
        sh.rrect(31 + i * 17, 96 - h, 12, h, 5)
    av(g, sh, ramp="green")


@sym("1f6dc", "teal badge with a white wifi dot and three radiating arcs")
def _(g):
    sh = Shape().dot(64, 88, 13)
    for r_ in (20, 36, 52):
        sh.stroke(arc(64, 90, r_, 227, 313), 8)
    av(g, sh, ramp="teal")


@sym("1f4f3", "purple badge with a white phone outline and vibration arcs either side")
def _(g):
    sh = Shape().stroke(rrect_d(51, 33, 26, 62, 6.5), 6.0).dot(64, 84, 5.5)
    for dx in (-1, 1):
        for r_ in (26.5, 37.5):
            a0 = 180 - 26 if dx < 0 else -26
            sh.stroke(arc(64, 64, r_, a0, a0 + 52), 5.2)
    av(g, sh, ramp="purple")


@sym("1f4f4", "dark plum badge with a white phone outline crossed by a diagonal slash for phone off")
def _(g):
    sh = Shape().stroke(rrect_d(47, 28, 34, 72, 8), 6.5).dot(64, 88, 6)
    sh.line(34, 36, 94, 96, 8)
    av(g, sh, ramp="slate")
