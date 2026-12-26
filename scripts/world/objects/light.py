"""Light & video (16), books & paper (17), money (11)."""
import math
from objlib import *
from animals.kit import ribbon_d
from reg import sym

PAGE = "#A7B2DB"


STEEL_CORE = dict(metal=True, highlight="#92A0C4", core="#7987B0", falloff="#5C678F", deep="#4D5880", bounce="#9CA8FF")


def lines(g, x0, x1, ys, color=PAGE, w=2.4, op=1.0, clip=None):
    for y in ys:
        I(g, f"M {x0} {y} H {x1}", color, w=w, op=op, clip=clip)


def hoop(x, y0, y1, bow):
    """Mark across a lying tube, bowed like the half of its round end that meets the wall."""
    return f"M {x} {y0} C {f(x + bow * 4 / 3)} {y0} {f(x + bow * 4 / 3)} {y1} {x} {y1}"


# ----------------------------------------------------------------- light & video
@sym("1f3a5", "movie camera: a slate body with two steel film reels on top, a steel cone lens with a glass front at the right and a red recording light, with a latched film door in its side")
def _(g):
    for cx in (34, 66):
        P(g, circ(cx, 30, 18), "steel", sh=True, bbox=(cx - 18, 12, cx + 18, 48))
        for a in range(0, 360, 72):
            x, y = arc_pt(cx, 30, 9, a)
            P(g, circ(x, y, 3.8), "plum", sh=False, flat=True)
        I(g, Shape().disc(cx, 30, 2.4), "#5C678F")
    P(g, rr(10, 46, 76, 56, 10), "slate", gloss=True)
    I(g, Shape().stroke(rr(34, 58, 42, 34, 6), 1.8), "#8C7AA8", op=0.45)
    P(g, rr(67, 70, 4, 10, 2), "steel", sh=False, flat=True)
    cone = rpoly([(84, 62), (120, 46), (120, 98), (84, 84)], 5)
    P(g, cone, "steel", bbox=(84, 46, 120, 98), gloss=True)
    for x, ry in ((96, 17), (107, 21.5)):
        I(g, hoop(x, 72.5 - ry, 72.5 + ry, -ry * 0.19), "#7987B0", w=1.8, op=0.55, clip=cone)
    P(g, ell(120, 72, 5, 26), "glass", sh=False)
    P(g, circ(24, 60, 5.5), "red", sh=False, flat=True)
    glow(g, 24, 60, 14, "#FF4545", 0.4)


@sym("1f39e", "film frames: a dark filmstrip with a row of pearl sprocket holes top and bottom and three sky-glass picture frames")
def _(g):
    P(g, rr(6, 22, 116, 84, 8), "slate", gloss=True)
    for y in (28, 94):
        for x in range(12, 116, 12):
            P(g, rr(x, y, 7, 7, 2), "pearl", sh=False, flat=True)
    cols = (("glass", "teal"), ("pink", "orange"), ("lime", "green"))
    for i in range(3):
        P(g, rr(12 + i * 36, 42, 32, 44, 4), cols[i][0], sh=False, crown=0.5)
        P(g, rpoly([(12 + i * 36 + 2, 86), (12 + i * 36 + 14, 66), (12 + i * 36 + 30, 86)], 2), cols[i][1], sh=False, flat=True)


@sym("1f4fd", "film projector: a steel body with two slate film reels on top, a lens barrel projecting a wide glowing golden light beam across the left side, vent slots and a base")
def _(g):
    beam = g.i("beam")
    g.defs.append(f'<linearGradient id="{beam}" gradientUnits="userSpaceOnUse" x1="42" y1="73" x2="7" y2="73"><stop offset="0%" stop-color="#FFE03D" stop-opacity="0.95" />'
                  f'<stop offset="55%" stop-color="#FFE03D" stop-opacity="0.6" /><stop offset="100%" stop-color="#FFE03D" stop-opacity="0" /></linearGradient>')
    I(g, "M 40 69 L 7 42 V 104 L 40 77 Z", f"url(#{beam})")
    I(g, "M 40 71 L 7 57 V 89 L 40 75 Z", f"url(#{beam})", op=0.6)
    for cx in (66, 100):
        P(g, circ(cx, 32, 19), "slate", sh=True, bbox=(cx - 19, 13, cx + 19, 51))
        for a in range(0, 360, 60):
            x, y = arc_pt(cx, 32, 10.5, a)
            P(g, circ(x, y, 4.0), "pearl", sh=False)
        I(g, Shape().disc(cx, 32, 2.6), "#92A0C4")
    P(g, rr(50, 50, 68, 46, 8), "steel", hem=True, gloss=True)
    for y in (76, 82, 88):
        I(g, f"M 92 {y} H 108", "#7987B0", w=2)
    P(g, rr(36, 62, 18, 22, 5), "slate", sh=True)
    P(g, circ(39, 73, 7.5), "glass", sh=False)
    P(g, rr(60, 96, 8, 14, 2), "slate", sh=False)
    P(g, rr(100, 96, 8, 14, 2), "slate", sh=False)
    P(g, rr(56, 108, 58, 8, 4), "slate", sh=True)


@sym("1f3ac", "clapper board: a slate board with ruled pearl lines and fields and an open clapper bar on top striped in pearl, tilted upward from a steel hinge")
def _(g):
    P(g, rr(10, 52, 108, 62, 6), "slate", gloss=True)
    I(g, "M 22 68 H 106 M 22 82 H 106 M 22 96 H 106 M 50 82 V 96 M 78 82 V 96", "#E6EAF8", w=2.8, op=0.8)
    g.xf = R(-14, 12, 52)
    bar = rr(10, 24, 108, 22, 4)
    P(g, bar, "slate", sh=True)
    for x in range(8, 124, 28):
        P(g, poly_d([(x, 46), (x + 14, 46), (x + 28, 24), (x + 14, 24)]), "pearl", sh=False, clip=bar, flat=True)
    g.xf = None
    bar2 = rr(10, 44, 108, 14, 3)
    P(g, bar2, "slate", sh=True)
    for x in range(-6, 124, 28):
        P(g, poly_d([(x, 58), (x + 14, 58), (x + 28, 44), (x + 14, 44)]), "pearl", sh=False, clip=bar2, flat=True)
    P(g, circ(17.5, 46.5, 4.6), "steel", sh=True)
    I(g, Shape().disc(17.5, 46.5, 1.5), "#5C678F")


@sym("1f4fa", "television: a wooden-cased TV with a rounded sky-glass screen, two steel knobs with pointers and speaker lines at the right, a V antenna and two small feet")
def _(g):
    I(g, "M 64 28 L 40 6 M 64 28 L 88 6", "#5C678F", w=3.2)
    P(g, rr(8, 26, 112, 80, 14), "wood", gloss=True)
    I(g, rr(14, 32, 80, 68, 12), "#6E3A26", op=0.4)
    P(g, rr(16, 34, 76, 64, 10), "glass", sh=False, crown=0.6)
    soft(g, ell(54, 100, 36, 8), "#8A6BFF", 0.45, 4, clip=rr(16, 34, 76, 64, 10))
    P(g, circ(106, 48, 7), "steel", sh=False)
    P(g, circ(106, 68, 7), "steel", sh=False)
    I(g, "M 106 48 L 109.2 44.2 M 106 68 L 102.2 64.8", "#5C678F", w=2)
    for y in (82, 88, 94):
        I(g, f"M 98 {y} H 114", "#6E3A26", w=2)
    P(g, rr(22, 106, 14, 8, 3), "wood", sh=False)
    P(g, rr(92, 106, 14, 8, 3), "wood", sh=False)


def camera_body(g, dy=0):
    P(g, rr(8, 36 + dy, 112, 72, 14), "slate", gloss=True)
    P(g, rr(8, 44 + dy, 112, 16, 0), "plum", sh=False, flat=True, clip=rr(8, 36 + dy, 112, 72, 14))
    P(g, rr(40, 24 + dy, 48, 18, 6), "slate", sh=True)
    P(g, circ(64, 76 + dy, 29), "steel", sh=True, shadow=RAMPS["slate"]["deep"], bbox=(35, 47 + dy, 93, 105 + dy))
    P(g, circ(64, 76 + dy, 23), "navy", sh=False, bbox=(41, 53 + dy, 87, 99 + dy))
    I(g, Shape().ring(64, 76 + dy, 19, 1.6), "#6B7BE8", op=0.6)
    P(g, circ(64, 76 + dy, 15), "glass", sh=False, crown=0.9)
    I(g, Shape().disc(58, 70 + dy, 4), "#FFFFFF", op=0.85)
    flash = rr(16, 48 + dy, 20, 11, 4)
    P(g, flash, "pearl", sh=False)
    I(g, " ".join(f"M {x} {46 + dy} V {61 + dy}" for x in (21, 26, 31)), PAGE, w=1.4, op=0.8, clip=flash)
    P(g, rr(96, 42 + dy, 14, 8, 3), "red", sh=False, flat=True)


@sym("1f4f7", "camera: a slate camera body with a leatherette top band, a raised viewfinder hump, a big steel-ringed glass lens, a ribbed pearl flash window and a red shutter button")
def _(g):
    camera_body(g)


@sym("1f4f8", "camera with flash: a slate camera with a big steel-ringed glass lens and a bright yellow flash burst with rays at the upper right")
def _(g):
    g.xf = mm(T(-8, 8), S(0.84, 0.84, 64, 64))
    camera_body(g)
    g.xf = None
    glow(g, 100, 28, 26, "#FFE03D", 0.5)
    P(g, spark_d(100, 28, 20, 2), "yellow", sh=False, flat=True)


@sym("1f4f9", "a handheld camcorder pointing left, with a dark rounded body and a big barrel lens, a carrying handle with a microphone on top, an eyepiece at the back, a flip-out screen showing the picture and a red recording light")
def _(g):
    L(g, "M 50 42 V 30 C 50 25 53 22 58 22 H 92 C 97 22 100 25 100 30 V 42", 8.5, "slate", sh=False, bbox=(44, 18, 106, 46))
    P(g, rr(26, 16, 34, 12, 6), "slate", bbox=(26, 16, 60, 28), gloss=True)
    I(g, "M 32 18 V 26 M 37 18 V 26 M 42 18 V 26", "#8C7AA8", w=1.8, op=0.8)
    P(g, rr(104, 42, 20, 19, 5), "slate", bbox=(104, 42, 124, 61))
    P(g, rr(119, 40, 6, 23, 3), "steel", sh=True)
    P(g, rr(18, 50, 30, 42, 5), "slate", bbox=(18, 50, 48, 92), gloss=False)
    P(g, rr(12, 46, 13, 50, 6), "steel", shadow=RAMPS["slate"]["deep"], bbox=(12, 46, 25, 96), gloss=False)
    P(g, ell(13, 71, 7.5, 22), "slate", bbox=(5, 49, 21, 93), flat=True)
    P(g, ell(12, 71, 5.6, 18), "glass", sh=False, bbox=(6, 53, 18, 89), crown=1.0)
    I(g, Shape().fill(ell(10.8, 63, 1.9, 5)), "#FFFFFF", op=0.85)
    P(g, rr(34, 38, 80, 64, 13), "slate", bbox=(34, 38, 114, 102), gloss=True)
    P(g, rr(50, 51, 54, 38, 5), "steel", shadow=RAMPS["slate"]["deep"], bbox=(50, 51, 104, 89), gloss=False)
    scr = rr(54, 55, 46, 30, 2.5)
    vgrad(g, scr, ((0, "#5AB8FF"), (60, "#C4F1FF"), (100, "#FFE7B0")), 55, 85)
    P(g, circ(88, 64, 4.6), "yellow", sh=False, flat=True)
    P(g, "M 52 86 L 66 68 L 75 78 L 82 71 L 102 86 Z", "green", sh=False, clip=scr, flat=True)
    P(g, circ(43, 48, 3.6), "red", sh=False, flat=True)
    glow(g, 43, 48, 9, "#FF4545", 0.55)
    for y in (68, 77):
        P(g, circ(108.5, y, 2.4), "steel", sh=False, flat=True)


@sym("1f4fc", "videocassette: a wide slate VHS tape with a red-topped pearl label in the middle, a window on each side showing a white toothed hub, one with a full roll of brown tape and one with a small roll, and a tape-door seam along the front edge")
def _(g):
    shell = rr(8, 28, 112, 72, 7)
    P(g, shell, "slate", gloss=True)
    I(g, "M 4 89 H 124", "#1E0E1E", w=1.8, op=0.6, clip=shell)
    for x, roll in ((15, 19.2), (83, 12.5)):
        window = rr(x, 40, 30, 40, 5)
        P(g, window, "plum", sh=False, flat=True)
        I(g, Shape().disc(x + 15, 60, roll), "#8A4A2E", clip=window)
        P(g, circ(x + 15, 60, 8.5), "pearl", sh=False, hem=True)
        I(g, star_d(x + 15, 60, 5.6, 0.62, 6, 0.6, rot=-76), "#26111F")
    label = rr(49, 36, 30, 48, 3)
    P(g, label, "pearl", hem=True, sh=False)
    I(g, rr(49, 36, 30, 10, 0), "#FF4545", clip=label)
    lines(g, 55, 73, (55, 63, 71), PAGE, 2.4)


def magnifier(g, s):
    cx = 64 - 14 * s
    at = lambda along, across: (cx + s * (along - across) * 0.7071, 50 + (along + across) * 0.7071)
    L(g, f"M {cx + 26 * s} 76 L {cx + 58 * s} 108", 15, "wood", sh=True)
    P(g, poly_d([at(34, -7.5), at(49, -7.5), at(49, 7.5), at(34, 7.5)]), "steel", sh=False, flat=True)
    I(g, "M {} {} L {} {}".format(*map(f, (*at(48.2, -7.5), *at(48.2, 7.5)))), "#5C678F", w=1.6, op=0.7,
      clip=poly_d([at(34, -7.5), at(50, -7.5), at(50, 7.5), at(34, 7.5)]))
    P(g, circ(cx, 50, 40), "steel", sh=True, bbox=(cx - 40, 10, cx + 40, 90))
    P(g, circ(cx, 50, 31), "glass", sh=False, crown=0.8, bbox=(cx - 31, 19, cx + 31, 81))
    HL(g, arc(cx, 50, 24, 200, 250), 4, 0.9)


@sym("1f50d", "magnifying glass tilted left: a steel ring holding a sky-glass lens with a highlight at the upper left and a brown wooden handle in a steel collar running to the lower right")
def _(g):
    magnifier(g, 1)


@sym("1f50e", "magnifying glass tilted right: a steel ring holding a sky-glass lens at the upper right with a brown wooden handle in a steel collar running to the lower left")
def _(g):
    magnifier(g, -1)


@sym("1f56f", "candle: a cream wax candle with two melted drips running down it, a dark wick and a glowing orange-yellow flame, standing on a gold dish")
def _(g):
    glow(g, 64, 24, 40, "#FFB326", 0.45)
    P(g, rr(38, 50, 52, 60, 7), "cream", bbox=(38, 50, 90, 110), gloss=True)
    P(g, "M 38 54 Q 64 62 90 54 V 66 C 85.5 66 83.5 68 83.5 72 V 77 C 83.5 82.3 75.5 82.3 75.5 77 V 75 C 75.5 71 73 69.5 70 69.5 C 65 69.5 62 71 62 76 V 83 C 62 89.6 52 89.6 52 83 V 74 C 52 69 47 67.5 38 67.5 Z", "pearl", sh=False)
    I(g, "M 64 50 V 38", "#3B1A2E", w=3)
    P(g, drop_d(64, 28, 10), "flame", sh=False, bbox=(54, 6, 74, 38))
    P(g, drop_d(64, 30, 5.2), "cream", sh=False, flat=True)
    P(g, rr(26, 108, 76, 10, 5), "gold", sh=True)


@sym("1f4a1", "light bulb: a glowing yellow glass bulb with an orange zig-zag filament, a steel screw base with two rings and a slate tip")
def _(g):
    glow(g, 64, 46, 56, "#FFE03D", 0.4)
    P(g, rr(49, 80, 30, 34, 3), STEEL_CORE, sh=True, flat=True)
    P(g, "M 64 6 C 96 6 112 30 102 54 C 98 64 88 72 86 84 H 42 C 40 72 30 64 26 54 C 16 30 32 6 64 6 Z", "yellow", bbox=(18, 6, 110, 84), gloss=True, crown=0.7)
    I(g, "M 52 84 V 62 L 58 52 L 64 66 L 70 52 L 76 62 V 84", "#FF832B", w=3.2)
    P(g, rr(42, 83, 44, 10, 4), "steel", sh=True)
    P(g, rr(44, 95, 40, 9, 4), "steel", sh=True)
    P(g, rr(48, 106, 32, 9, 4), "slate", sh=True)
    HL(g, "M 38 34 C 40 24 48 16 58 14", 4, 0.8)


@sym("1f526", "flashlight: a red-bodied torch with a steel head and a glowing yellow lens, a steel switch, grip lines round the barrel, a slate tail cap and short yellow light rays, tilted to point up and to the left")
def _(g):
    g.xf = R(38, 64, 64)
    for dy in (-20, 0, 20):
        I(g, f"M 8 {64 + dy} L -2 {64 + dy * 1.4}", "#FFE03D", w=4)
    head = rpoly([(16, 36), (46, 46), (46, 82), (16, 92)], 5)
    P(g, head, "steel", sh=True, bbox=(16, 36, 46, 92), gloss=True)
    I(g, hoop(35, 42, 86, 4.7), "#7987B0", w=1.8, op=0.55, clip=head)
    P(g, ell(16, 64, 6, 28), "yellow", sh=False, flat=True)
    barrel = rr(44, 48, 62, 32, 8)
    P(g, barrel, "red", sh=True, gloss=True)
    I(g, " ".join(hoop(x, 48, 80, 3.4) for x in (58, 66, 74, 82)), "#9C1143", w=2, op=0.5, clip=barrel)
    P(g, rr(104, 52, 14, 24, 5), "slate", sh=True)
    P(g, rr(60, 42, 18, 8, 4), "steel", sh=False)
    g.xf = None


@sym("1f3ee", "red paper lantern: a round red lantern with darker vertical ribs, gold caps top and bottom, a carry loop and a hanging gold tassel")
def _(g):
    L(g, circle_d(64, 14.4, 7), 3.4, "gold", sh=False)
    P(g, ell(64, 64, 42, 36), "red", bbox=(22, 28, 106, 100), gloss=True)
    for rx in (14, 28):
        I(g, Shape().stroke(ell(64, 64, rx, 36), 2), "#9C1143", op=0.45)
    I(g, "M 64 28 V 100", "#9C1143", w=2, op=0.45)
    P(g, rr(40, 22, 48, 10, 4), "gold", sh=True)
    for x in (48, 56, 64, 72, 80):
        L(g, f"M {x} 104 L {x + (x - 64) * 0.2} 122", 3, "gold", sh=False, flat=True)
    P(g, rr(40, 96, 48, 10, 4), "gold", sh=True)


@sym("1fa94", "diya lamp: an orange clay oil lamp with a wide bowl and a spout on the left, a gold band and dots round it, a pale cotton wick and a glowing flame above the spout")
def _(g):
    glow(g, 28, 46, 36, "#FFB326", 0.5)
    lamp = "M 16 60 C 30 60 38 63 50 63 C 57 63 62 62 69 62 C 95 62 116 66.5 116 73 C 114 104 94 116 69 116 C 40 116 14 95 8.8 72 C 7.4 66 9 60 16 60 Z"
    P(g, lamp, "orange", bbox=(8, 60, 116, 116), gloss=True)
    P(g, "M 18 65 C 32 65 40 67.4 52 67.2 C 58 66.6 64 66 71 66 C 93 66 110 68.7 110 72 C 110 75.3 93 78 71 78 C 52 78 34 74.6 19 70 C 14 68.4 14 65 18 65 Z", "brown", sh=False, flat=True)
    I(g, "M 38 71 C 32 70 28 67 28 53", "#FFE3C7", w=3.4)
    P(g, drop_d(28, 46, 9), "flame", sh=False, bbox=(18, 24, 38, 56))
    P(g, drop_d(28, 48, 4.6), "cream", sh=False, flat=True)
    for x, y in ((48, 99.5), (69, 101.5), (90, 99.5)):
        I(g, Shape().disc(x, y, 3.4), "#FFCF38")
    I(g, "M 4 77 C 34 97 98 97 122 77", "#FFCF38", w=2.4, op=0.8, clip=lamp)


# ----------------------------------------------------------------- books & paper
COVER = rr(26, 10, 74, 102, 7)


def crease(g, x):
    I(g, f"M {x} 8 V 120", "#26111F", w=2.2, op=0.35, clip=COVER)


def under_cover(g, ramp):
    """Back board and page block: everything of a closed book that lies below its front cover."""
    back = "M 30 24 H 99 Q 106 24 106 31 V 111 Q 106 118 99 118 H 36 Q 26 118 26 108 V 24 Z"
    P(g, back, ramp, sh=False, bbox=(26, 10, 106, 118))
    I(g, back, RAMPS[ramp]["deep"], op=0.35)
    if ramp == "plum":
        dark_rim(g, back, op=0.5, k=(1.1, 1.3))
    P(g, rpoly([(34, 17), (102.5, 17), (102.5, 115), (34, 115)], [0, 2, 2, 0]), "pearl", sh=False, hem=True)


def book(g, ramp):
    under_cover(g, ramp)
    P(g, COVER, ramp, shadow=PAPER_SHADE, gloss=True, bbox=(26, 10, 104, 118))
    P(g, rr(26, 10, 16, 102, 7), ramp, sh=False, flat=True)
    for y in (24, 92):
        I(g, rr(26, y, 16, 6, 0), "#FFCF38")
    crease(g, 42)
    P(g, rr(51, 28, 40, 24, 4), "pearl", sh=False, hem=True)
    lines(g, 57, 85, (36, 44), PAGE, 2.4)


sym("1f4d5", "a red cover with a pearl label and title lines, two gold bands round the spine, and the pearl page block and the back cover showing at the right and below")(lambda g: book(g, "red"))
sym("1f4d7", "a green cover with a pearl label and title lines, two gold bands round the spine, and the pearl page block and the back cover showing at the right and below")(lambda g: book(g, "green"))
sym("1f4d8", "a blue cover with a pearl label and title lines, two gold bands round the spine, and the pearl page block and the back cover showing at the right and below")(lambda g: book(g, "blue"))
sym("1f4d9", "an orange cover with a pearl label and title lines, two gold bands round the spine, and the pearl page block and the back cover showing at the right and below")(lambda g: book(g, "orange"))


@sym("1f4d4", "notebook with decorative cover: a pink cover with a gold border frame and a gold medallion stamped with a flower, a paler spine, and the pearl page block and the back cover showing at the right and below")
def _(g):
    under_cover(g, "pink")
    P(g, COVER, "pink", shadow=PAPER_SHADE, gloss=True)
    P(g, rr(26, 10, 16, 102, 7), "rose", sh=False)
    crease(g, 42)
    I(g, Shape().stroke(rr(49, 19, 43, 84, 5), 2.6), "#FFCF38")
    P(g, circ(70.5, 61, 15), "gold", sh=True)
    for k in range(5):
        I(g, Shape().disc(*arc_pt(70.5, 61, 5.2, 72 * k - 90), 3.3), "#B8641F")
    I(g, Shape().disc(70.5, 61, 2.9), "#FFE03D")


@sym("1f4d3", "notebook: a dark plum cover with a pearl label, a darker spine band with stitching and a red elastic strap, and the pearl page block and the back cover showing at the right and below")
def _(g):
    under_cover(g, "plum")
    # the rim goes on the cover alone: poured by finish() it would tint the pages and the strap
    P(g, COVER, "plum", sh=False, gloss=True)
    P(g, rr(26, 10, 14, 102, 7), "slate", sh=False)
    dark_rim(g, COVER, op=0.5, k=(2, 2.3))
    I(g, " ".join(f"M 36 {f(15 + 8.1 * k)} v 4.4" for k in range(12)), "#9C8CB8", w=1.6)
    P(g, rr(47, 28, 32, 24, 4), "pearl", hem=True, sh=False)
    lines(g, 52, 74, (36, 44))
    P(g, rr(83, 10, 7, 102, 0), "red", sh=False, flat=True)


@sym("1f4d2", "ledger: a yellow-gold cover with a red spine tape, a pearl label panel with three ruled lines, and the pearl page block and the back cover showing at the right and below")
def _(g):
    under_cover(g, "yellow")
    # spec 12.10: the yellow board starts under the red tape
    P(g, rpoly([(36, 10), (100, 10), (100, 112), (36, 112)], [0, 7, 7, 0]), "yellow", shadow=PAPER_SHADE, gloss=True, bbox=(26, 10, 104, 118))
    P(g, rr(26, 10, 18, 102, 7), "red", sh=False, flat=True)
    crease(g, 44)
    P(g, rr(52, 30, 40, 28, 4), "pearl", hem=True, sh=False)
    lines(g, 58, 86, (37, 44, 51), PAGE, 2.2)


@sym("1f4d6", "open book: two pearl pages curving down to a centre fold with ruled text lines and more leaves showing under them, resting on a blue cover that shows at the edges")
def _(g):
    P(g, "M 6 32 C 30 24 52 28 64 40 C 76 28 98 24 122 32 V 104 C 98 98 76 100 64 110 C 52 100 30 98 6 104 Z", "blue", bbox=(6, 24, 122, 110))
    P(g, "M 12 30 C 32 24 53 28 64 39 V 106 C 53 97 32 94 12 98 Z", "pearl", hem=True, sh=False, bbox=(12, 24, 64, 106))
    P(g, "M 116 30 C 96 24 75 28 64 39 V 106 C 75 97 96 94 116 98 Z", "pearl", hem=True, sh=False, bbox=(64, 24, 116, 106))
    I(g, "M 13.5 93 C 33 89.5 52 92 63 101 M 114.5 93 C 95 89.5 76 92 65 101", PAGE, w=1.4, op=0.8)
    for k, y in enumerate((46, 58, 70, 82)):
        I(g, f"M 20 {y - 2 + k * 0} Q 40 {y - 6} 56 {y + 2} M 72 {y + 2} Q 88 {y - 6} 108 {y - 2}", PAGE, w=2.4)


@sym("1f4da", "books: a stack of three lying books with rounded spines at the left, blue on the bottom, red in the middle and green on top, each with two gold bands and a ruled pearl page block between its covers")
def _(g):
    g.place = T(-2, -7)
    for y, h, ramp, x, w in ((85, 28, "blue", 12, 108), (57, 28, "red", 20, 96), (29, 28, "green", 14, 100)):
        P(g, rpoly([(x + 10, y + 4), (x + w - 5, y + 4), (x + w - 5, y + h - 4), (x + 10, y + h - 4)], [0, 1, 1, 0]), "pearl", sh=False)
        I(g, " ".join(f"M {x + 14} {f(y + h * q)} H {x + w - 5}" for q in (0.36, 0.5, 0.64)), PAGE, w=1.2, op=0.8, clip=rr(x + 10, y, w - 15, h, 0))
        r_ = x + w
        case = (f"M {x + 9} {y} H {r_ - 2} Q {r_} {y} {r_} {y + 2} V {y + 3.5} Q {r_} {y + 5.5} {r_ - 2} {y + 5.5} H {x + 38} V {y + h - 5.5} "
                f"H {r_ - 2} Q {r_} {y + h - 5.5} {r_} {y + h - 3.5} V {y + h - 2} Q {r_} {y + h} {r_ - 2} {y + h} H {x + 9} C {x - 3} {y + h} {x - 3} {y} {x + 9} {y} Z")
        P(g, case, ramp, gloss=True, bbox=(x, y, r_, y + h))
        I(g, rr(x + 14, y, 5, h, 0) + " " + rr(x + 26, y, 5, h, 0), "#FFCF38")


@sym("1f4c3", "page with curl: a pearl page with ruled text lines and the bottom-left corner curled up to show a shaded underside")
def _(g):
    P(g, "M 36 8 H 92 Q 100 8 100 16 V 112 Q 100 120 92 120 H 52 Q 40 110 28 100 V 16 Q 28 8 36 8 Z", "pearl", hem=True, bbox=(28, 8, 100, 120))
    lines(g, 40, 88, (26, 40, 54, 68, 82))
    P(g, "M 28 100 Q 40 110 52 120 Q 50 104 40 98 Q 32 98 28 100 Z", "storm", sh=True)


@sym("1f4dc", "scroll: a cream parchment scroll rolled at the top and bottom, with brown handwritten text lines across the unrolled middle")
def _(g):
    P(g, rr(26, 26, 76, 76, 4), "cream", bbox=(26, 26, 102, 102))
    lines(g, 38, 90, (51, 63, 75, 87), "#A8702E", 2.8, 0.7)
    for y in (22, 98):
        P(g, rr(20, y, 88, 18, 9), "sand", sh=True, gloss=True)
        I(g, f"M 22 {y + 12} H 106", "#A8702E", w=1.6, op=0.4)
        P(g, ell(22, y + 9, 5, 9), "wood", sh=False)
        P(g, ell(106, y + 9, 5, 9), "wood", sh=False)


@sym("1f4c4", "page facing up: a pearl page with a folded top-right corner and several ruled text lines in periwinkle")
def _(g):
    P(g, "M 36 8 H 76 L 100 32 V 112 Q 100 120 92 120 H 36 Q 28 120 28 112 V 16 Q 28 8 36 8 Z", "pearl", hem=True, bbox=(28, 8, 100, 120))
    P(g, "M 76 8 V 24 Q 76 32 84 32 H 100 Z", "storm", sh=True)
    lines(g, 40, 88, (50, 64, 78, 92))
    lines(g, 40, 62, (36,))


@sym("1f4f0", "newspaper: a pearl newspaper with a bold headline block, a photo of a mountain under a blue sky and columns of text lines, with a second sheet peeking behind")
def _(g):
    P(g, rr(20, 16, 96, 96, 5), "storm", hem=True, sh=True)
    P(g, rr(10, 22, 96, 98, 5), "pearl", hem=True, shadow=PAPER_SHADE, bbox=(10, 22, 106, 120))
    P(g, rr(18, 30, 70, 12, 3), "plum", sh=False, flat=True)
    photo = rr(18, 48, 32, 28, 3)
    P(g, photo, "glass", sh=False)
    P(g, rpoly([(22, 80), (36, 60), (50, 80)], 2), "teal", sh=False, clip=photo, flat=True)
    lines(g, 56, 98, (52, 60, 68, 76), PAGE, 2.4)
    lines(g, 18, 98, (86, 94, 102, 110), PAGE, 2.4)


@sym("1f5de", "rolled-up newspaper: a pearl newspaper rolled into a cylinder with its coiled end showing, tilted diagonally, with two bold headline bars, a blue picture, grey-lilac text lines, a loose sheet edge along the roll and a red paper band")
def _(g):
    g.xf = R(-35, 64, 64)
    tube = "M 16 40 H 112 C 124 40 124 88 112 88 H 16 Z"
    P(g, tube, "pearl", hem=True, bbox=(8, 36, 122, 92))
    I(g, rr(38, 47, 30, 7, 1) + " " + rr(38, 57, 20, 7, 1), INKC)
    I(g, rr(62, 58, 17, 21, 1.5), "#8FB6F0")
    lines(g, 39, 56, (70, 77), PAGE, 2.4)
    lines(g, 104, 112, (50, 59, 68, 77), PAGE, 2.6)
    I(g, "M 14 83 H 126", "#8E9CD0", w=1.8, op=0.9, clip=tube)
    P(g, "M 82 38 H 94 C 107 40 107 88 94 90 H 82 C 95 88 95 40 82 38 Z", "red", sh=False, flat=True, clip=tube)
    P(g, ell(16, 64, 11, 24), "storm", sh=False, flat=True, bbox=(5, 40, 27, 88))
    coil = [(16 + t * math.cos(a), 64 + 24 / 11 * t * math.sin(a)) for t, a in ((8.4 - 6.6 * k / 70, math.radians(12.5 * k)) for k in range(71))]
    I(g, poly_d(coil, close=False), "#6F7FBE", w=1.8)
    g.xf = None


@sym("1f4d1", "bookmark tabs: three stacked pearl pages with coloured red, blue and yellow index tabs sticking out of the right edge")
def _(g):
    g.place = T(-10, -2)
    for i, (dx, c) in enumerate(((0, "red"), (0, "blue"), (0, "yellow"))):
        P(g, rr(84 + i * 2, 24 + i * 22, 26, 14, 4), c, sh=True, flat=True)
        P(g, rr(34 + i * 2, 12 + i * 8, 56, 92, 4), "pearl", hem=True, sh=True, shadow=PAPER_SHADE)
    lines(g, 48, 84, (42, 56, 70, 84, 98), PAGE)


@sym("1f516", "bookmark: a red ribbon bookmark with a woven edge down each side and a V-shaped notch at the bottom")
def _(g):
    ribbon = "M 32 8 H 96 V 118 L 64 94 L 32 118 Z"
    P(g, ribbon, "red", bbox=(32, 8, 96, 118), gloss=True, crown=0.7)
    I(g, "M 38.5 4 V 122 M 89.5 4 V 122", "#9C1143", w=2, op=0.35, clip=ribbon)


@sym("1f3f7", "label: an orange tag tilted with a punched hole in a reinforcing ring at one end and a red string loop threaded cleanly through the hole")
def _(g):
    g.xf = R(-35, 64, 64)
    bb = (2, 44, 38, 76)
    # one loop through the hole: the lower strand passes behind the tag, the upper strand comes back over its tip
    L(g, "M 36 63 C 28 76 3 76 3 61", 3.6, "red", sh=False, flat=True, bbox=bb)
    tag = rpoly([(18, 64), (38, 44), (116, 44), (116, 84), (38, 84)], [4, 5, 8, 8, 5])
    P(g, Shape().fill(tag + " " + circle_d(36, 64, 6.2), eo=True), "orange", bbox=(18, 44, 116, 84), gloss=True)
    I(g, Shape().ring(36, 64, 7.8, 2.6), "#C2491C", op=0.6)
    L(g, "M 3 61 C 3 47 28 49 36 63", 3.6, "red", sh=False, flat=True, bbox=bb)
    lines(g, 58, 100, (58, 68), "#FFE3C7", 2.8, 0.9)
    g.xf = None


# ----------------------------------------------------------------- money
@sym("1fa99", "coin: a glossy gold coin with a raised rim, an inner ring and an embossed star in the middle")
def _(g):
    P(g, circ(64, 64, 55), "gold", bbox=(9, 9, 119, 119), gloss=True, crown=0.7)
    I(g, Shape().ring(64, 64, 42, 4), "#E38D1E", op=0.7)
    I(g, star_d(65.4, 67.8, 22, 0.46, 5, 3), "#A64E29", op=0.55)
    P(g, star_d(64, 66, 22, 0.46, 5, 3), "gold", sh=False, flat=True)
    HL(g, arc(64, 64, 49, 200, 255), 3.4, 0.7)


@sym("1f4b0", "money bag: a brown sack tied at the top with a red cord with gathers above and below it, holding a bold gold dollar sign on its belly")
def _(g):
    frill = "M 44 14 Q 64 26 84 14 L 80 30 H 48 Z"
    P(g, frill, "wood", sh=True)
    I(g, "M 56 30 Q 55 24 52 14 M 72 30 Q 73 24 76 14", "#6E3A26", w=2, op=0.35, clip=frill)
    P(g, "M 48 30 H 80 C 112 52 120 82 108 104 C 100 118 28 118 20 104 C 8 82 16 52 48 30 Z", "wood", bbox=(14, 30, 114, 116), gloss=True)
    I(g, "M 54 32 Q 50 42 40 51 M 64 32 V 45 M 74 32 Q 78 42 88 51", "#6E3A26", w=2, op=0.4)
    P(g, rr(44, 26, 40, 8, 4), "red", sh=True)
    I(g, Shape().glyphs("$", 64, 80, 36, grow=3), "#FFCF38")


@sym("1fa8e", "treasure chest: an open wooden chest with steel bands and a gold lock, a heap of shiny gold coins spilling over the rim and the lid tilted back")
def _(g):
    P(g, "M 18 62 V 40 C 18 8 110 8 110 40 V 62 Z", "wood", sh=True, bbox=(18, 16, 110, 62), gloss=True)
    P(g, "M 26 62 V 42 C 26 20 102 20 102 42 V 62 Z", "brown", sh=False, flat=True)
    P(g, rr(13, 56, 102, 24, 4), "plum", sh=False, flat=True)
    for x, y, r_ in ((38, 58, 9), (56, 48, 10), (77, 50, 8.5), (93, 60, 9), (28, 70, 9), (47, 62, 11), (68, 59, 10.5), (84, 68, 10), (103, 72, 8),
                     (37, 74, 10), (58, 73, 9.5), (73, 75, 11), (94, 78, 9)):
        P(g, circ(x, y, r_), "gold", sh=True)
        I(g, Shape().ring(x, y, r_ * 0.62, 1.6), "#A64E29", op=0.45)
    P(g, poly_d([(61, 39), (67, 45), (61, 53), (55, 45)]), "red", sh=True)
    P(g, "M 12 76 H 116 V 108 Q 116 116 108 116 H 20 Q 12 116 12 108 Z", "wood", sh=True, bbox=(12, 76, 116, 116), gloss=True)
    for x in (27, 92):
        P(g, rr(x, 76, 10, 40, 2), "steel", sh=False)
    P(g, rr(9, 73, 110, 9, 4), "brown", sh=True)
    P(g, rr(53, 76, 22, 24, 5), "gold", sh=True)
    I(g, Shape().disc(64, 86, 3.6).line(64, 87, 64, 94, 3.4), "#7A3A1E")

def note(g, ramp, sym_, op=0.0):
    P(g, rr(6, 32, 116, 64, 8), ramp, bbox=(6, 32, 122, 96), gloss=True)
    # border and corner arcs share one path so the translucent strokes don't add up at the joints
    corners = " ".join(f"M {x + 11 * sx} {y} C {x + 11 * sx} {f(y + 6.1 * sy)} {f(x + 6.1 * sx)} {y + 11 * sy} {x} {y + 11 * sy}"
                       for x, sx in ((13, 1), (115, -1)) for y, sy in ((39, 1), (89, -1)))
    I(g, rr(13, 39, 102, 50, 5) + " " + corners, "#FFFFFF", w=2, op=0.45)
    P(g, circ(64, 64, 19), "pearl", sh=False, hem=True)
    I(g, Shape().glyphs(sym_, 64, 64, 25 if sym_ == "$" else 22.5, mode="box", grow=1.4), INKC, op=0.85)
    for x in (22, 106):
        P(g, circ(x, 64, 6.5), "pearl", sh=False)


sym("1f4b4", "yen banknote: a rose-pink banknote with a lighter inner border with an arc in each corner, a pearl medallion holding a plum yen sign and a pearl dot at each end")(lambda g: note(g, "rose", "¥"))
sym("1f4b5", "dollar banknote: a green banknote with a lighter inner border with an arc in each corner, a pearl medallion holding a plum dollar sign and a pearl dot at each end")(lambda g: note(g, "green", "$"))
sym("1f4b6", "euro banknote: a blue banknote with a lighter inner border with an arc in each corner, a pearl medallion holding a plum euro sign and a pearl dot at each end")(lambda g: note(g, "blue", "€"))
sym("1f4b7", "pound banknote: a purple banknote with a lighter inner border with an arc in each corner, a pearl medallion holding a plum pound sign and a pearl dot at each end")(lambda g: note(g, "purple", "£"))


WING = dict(highlight="#FFFFFF", core="#EDF1FD", falloff="#C3CEF0", deep="#8E9CD6", bounce="#B4BEF5")   # the pearl ramp is too pale for wings on white


@sym("1f4b8", "money with wings: a green dollar banknote with the dollar sign centred in its medallion, flying level on two big pearl feathered wings that rise from its ends")
def _(g):
    g.place = T(0, 10)
    for s in (-1, 1):
        x = lambda v: 64 + s * v
        # four feathers fan up and out from the end of the note; the shorter ones lie on top at the root
        for tx, ty, w in ((58, 21, 14), (58, 38, 13), (54, 53, 12), (47, 66, 11)):
            root = (x(24), 72)
            mid = (x(24 + (tx - 24) * 0.52), 72 + (ty - 72) * 0.36)
            P(g, ribbon_d([root, mid, (x(tx), ty)], 11, w), WING, hem="#8E9CD6", sh=False, bbox=(4, 14, 124, 84))
    g.xf = mm(T(0, 8), S(0.72, 0.72, 64, 64))
    note(g, "green", "$")
    g.xf = None


@sym("1f4b3", "credit card: a blue card with a dark magnetic stripe, a gold chip, pearl number dots and a small pearl name line")
def _(g):
    P(g, rr(6, 26, 116, 76, 10), "blue", bbox=(6, 26, 122, 102), gloss=True)
    P(g, rr(6, 40, 116, 14, 0), "plum", sh=False, flat=True)
    chip = rr(18, 62, 22, 16, 4)
    P(g, chip, "gold", sh=False, flat=True)
    I(g, "M 25 60 V 80 M 33 60 V 80 M 16 70 H 25 M 33 70 H 42", "#A64E29", w=1.2, op=0.7, clip=chip)
    for x in (50, 62, 74, 86):
        I(g, rr(x, 86, 8, 3.4, 1.7), "#E6FCFF", op=0.9)
    I(g, rr(18, 86, 22, 3.4, 1.7), "#E6FCFF", op=0.8)


@sym("1f9fe", "receipt: a pearl paper receipt with a zig-zag torn bottom edge, ruled item lines with prices and a bold total line")
def _(g):
    d = "M 28 8 H 100 V 120 L 92 112 L 84 120 L 76 112 L 68 120 L 60 112 L 52 120 L 44 112 L 36 120 L 28 112 Z"
    P(g, d, "pearl", hem=True, bbox=(28, 8, 100, 120))
    for y in (26, 40, 54, 68):
        I(g, f"M 38 {y} H 66 M 78 {y} H 90", PAGE, w=2.6)
    I(g, "M 38 82 H 90", "#A7B2DB", w=1.6)
    I(g, "M 38 94 H 62 M 76 94 H 90", INKC, w=3.4, op=0.85)


@sym("1f4b9", "chart increasing with yen: a pearl card with a green rising line chart and arrow plus a gold yen coin at the lower right")
def _(g):
    P(g, rr(8, 16, 112, 92, 10), "pearl", hem=True, bbox=(8, 16, 120, 108))
    for y in (40, 62, 84):
        I(g, f"M 18 {y} H 108", PAGE, w=1.6, op=0.8)
    L(g, "M 20 88 L 44 60 L 62 72 L 98 36", 7, "green", sh=True, shadow=PAPER_SHADE, flat=True)
    P(g, rpoly([(106, 26), (86, 28), (102, 46)], 3), "green", sh=False, flat=True)
    P(g, circ(98, 92, 22), "gold", sh=True, shadow=PAPER_SHADE, bbox=(76, 70, 120, 114), gloss=True)
    I(g, Shape().glyphs("¥", 98, 92, 22, grow=1.4), "#A64E29")
