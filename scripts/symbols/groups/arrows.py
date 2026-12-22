"""Arrow symbols (21): blue satin tiles with bold rounded white arrows."""
import math
from symlib import *
from pics import *
from reg import sym


def arrow_tile(g, sh, ramp="blue"):
    tile(g, ramp)
    pict(g, "pict", sh, ramp)


for _stem, _ang, _lab in (("2b06", -90, "up"), ("2197", -45, "up-right"), ("27a1", 0, "right"), ("2198", 45, "down-right"),
                          ("2b07", 90, "down"), ("2199", 135, "down-left"), ("2b05", 180, "left"), ("2196", -135, "up-left")):
    def _mk(ang):
        return lambda g: arrow_tile(g, at(harrow(68, 26, 28, 11), 64, 64, ang))
    sym(_stem, f"blue badge with a bold white rounded arrow pointing {_lab}")(_mk(_ang))

for _stem, _ang, _lab in (("2195", 90, "up and down"), ("2194", 0, "left and right")):
    def _mk(ang):
        return lambda g: arrow_tile(g, at(harrow(74, 24, 26, 11, both=True), 64, 64, ang))
    sym(_stem, f"blue badge with a white double-headed arrow pointing {_lab}")(_mk(_ang))


def hook_left():
    sh = Shape()
    sh.stroke("M 49 73 H 80 " + arc(80, 56, 17, 90, -90, move=False) + " H 59", 9)
    sh = sh + head_at(27, 73, 180, hl=23, hw=20, r=9)
    return sh


@sym("21a9", "blue badge with a white arrow pointing left whose tail hooks up and back over the top")
def _(g):
    arrow_tile(g, hook_left())


@sym("21aa", "blue badge with a white arrow pointing right whose tail hooks up and back over the top")
def _(g):
    arrow_tile(g, hook_left().tf(S(-1, 1, 64, 0)))


def curve_up():
    sh = Shape().stroke("M 30 94 H 58 " + arc(58, 70, 24, 90, 0, move=False) + " V 52", 8.5)
    return sh + head_at(82, 30, -90, hl=22, hw=19, r=8.5)


@sym("2934", "blue badge with a white arrow that runs right then curves up to point upward")
def _(g):
    arrow_tile(g, curve_up())


@sym("2935", "blue badge with a white arrow that runs right then curves down to point downward")
def _(g):
    arrow_tile(g, curve_up().tf(S(1, -1, 0, 64)))


@sym("1f503", "blue badge with two white arrows chasing clockwise around a circle, heads pointing down on the right and up on the left")
def _(g):
    sh = turn_arrow(64, 64, 30, -80, 25) + turn_arrow(64, 64, 30, 100, 205)
    arrow_tile(g, sh)


@sym("1f504", "blue badge with two white arrows chasing counterclockwise around a circle, heads pointing left on top and right below")
def _(g):
    sh = turn_arrow(64, 64, 30, 350, 245) + turn_arrow(64, 64, 30, 170, 65)
    arrow_tile(g, sh)


# dark navigation buttons -------------------------------------------------------------
def nav(g, text, arrow, wsize=22):
    slate_tile(g)
    four = len(text) > 3
    sh = word(text, 64, 46, wsize, maxw=81 if four else 80, gap=3.0 if four else 4.0, grow=1.6, tall=1.45 if four else 1.2)
    if arrow == "left":
        sh = sh + at(harrow(56, 14, 18, 8, r=7), 64, 84, 180)
    elif arrow == "right":
        sh = sh + at(harrow(56, 14, 18, 8, r=7), 64, 84, 0)
    elif arrow == "both":
        sh = sh + at(harrow(60, 14, 18, 8, both=True, r=7), 64, 84, 0)
    elif arrow == "up":
        sh = sh + at(harrow(40, 14, 18, 8, r=7), 64, 83, -90)
    pict(g, "pict", sh, "slate", op=0.5)


@sym("1f519", "dark plum badge with the white word BACK above a left-pointing arrow")
def _(g):
    nav(g, "BACK", "left", 24)


@sym("1f51a", "dark plum badge with the white word END above a right-pointing arrow")
def _(g):
    nav(g, "END", "right", 24)


@sym("1f51b", "dark plum badge with the white word ON! above a double-headed arrow")
def _(g):
    nav(g, "ON!", "both", 24)


@sym("1f51c", "dark plum badge with the white word SOON above a right-pointing arrow")
def _(g):
    nav(g, "SOON", "right", 24)


@sym("1f51d", "dark plum badge with an up arrow above the white word TOP")
def _(g):
    slate_tile(g)
    sh = word("TOP", 64, 84, 24, gap=3.6, grow=1.8, tall=1.2) + at(harrow(32, 14, 18, 8, r=7), 64, 44, -90)
    pict(g, "pict", sh, "slate", op=0.5)
