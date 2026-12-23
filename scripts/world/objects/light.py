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


# ----------------------------------------------------------------- light & video
@sym("1f3a5", "movie camera: a slate body with two steel film reels on top, a steel cone lens with a glass front at the right and a red recording light")
def _(g):
    for cx in (34, 66):
        P(g, circ(cx, 30, 18), "steel", sh=True, bbox=(cx - 18, 12, cx + 18, 48))
        for a in range(0, 360, 72):
            x, y = arc_pt(cx, 30, 9, a)
            P(g, circ(x, y, 3.8), "plum", sh=False, flat=True)
    P(g, rr(10, 46, 76, 56, 10), "slate", gloss=True)
    P(g, rpoly([(84, 62), (120, 46), (120, 98), (84, 84)], 5), "steel", bbox=(84, 46, 120, 98), gloss=True)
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


@sym("1f4fd", "film projector: a steel body with two slate film reels on top, a lens barrel projecting a wide glowing golden light beam across the left side and a base")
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
    P(g, rr(50, 50, 68, 46, 8), "steel", hem=True, gloss=True)
    P(g, rr(36, 62, 18, 22, 5), "slate", sh=True)
    P(g, circ(39, 73, 7.5), "glass", sh=False)
    P(g, rr(60, 96, 8, 14, 2), "slate", sh=False)
    P(g, rr(100, 96, 8, 14, 2), "slate", sh=False)
    P(g, rr(56, 108, 58, 8, 4), "slate", sh=True)


@sym("1f3ac", "clapper board: a slate board with ruled pearl text lines and an open clapper bar on top striped in pearl, tilted upward")
def _(g):
    P(g, rr(10, 52, 108, 62, 6), "slate", gloss=True)
    lines(g, 22, 106, (68, 82, 96), "#E6EAF8", 2.8, 0.8)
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


@sym("1f4fa", "television: a wooden-cased TV with a rounded sky-glass screen, two steel knobs and speaker lines at the right, a V antenna and two small feet")
def _(g):
    I(g, "M 64 28 L 40 6 M 64 28 L 88 6", "#5C678F", w=3.2)
    P(g, rr(8, 26, 112, 80, 14), "wood", gloss=True)
    P(g, rr(16, 34, 76, 64, 10), "glass", sh=False, crown=0.6)
    soft(g, ell(54, 100, 36, 8), "#8A6BFF", 0.45, 4, clip=rr(16, 34, 76, 64, 10))
    P(g, circ(106, 48, 7), "steel", sh=False)
    P(g, circ(106, 68, 7), "steel", sh=False)
    for y in (82, 88, 94):
        I(g, f"M 98 {y} H 114", "#6E3A26", w=2)
    P(g, rr(22, 106, 14, 8, 3), "wood", sh=False)
    P(g, rr(92, 106, 14, 8, 3), "wood", sh=False)


def camera_body(g, dy=0):
    P(g, rr(8, 36 + dy, 112, 72, 14), "slate", gloss=True)
    P(g, rr(8, 44 + dy, 112, 16, 0), "plum", sh=False, flat=True, clip=rr(8, 36 + dy, 112, 72, 14))
    P(g, rr(40, 24 + dy, 48, 18, 6), "slate", sh=True)
    P(g, circ(64, 76 + dy, 29), "steel", sh=True, bbox=(35, 47 + dy, 93, 105 + dy))
    P(g, circ(64, 76 + dy, 23), "navy", sh=False, bbox=(41, 53 + dy, 87, 99 + dy))
    P(g, circ(64, 76 + dy, 15), "glass", sh=False, crown=0.9)
    I(g, Shape().disc(58, 70 + dy, 4), "#FFFFFF", op=0.85)
    P(g, rr(16, 48 + dy, 20, 11, 4), "pearl", sh=False)
    P(g, rr(96, 42 + dy, 14, 8, 3), "red", sh=False, flat=True)


@sym("1f4f7", "camera: a slate camera body with a leatherette top band, a raised viewfinder hump, a big steel-ringed glass lens, a pearl flash window and a red shutter button")
def _(g):
    camera_body(g)


@sym("1f4f8", "camera with flash: a slate camera with a big steel-ringed glass lens and a bright yellow flash burst with rays at the upper right")
def _(g):
    g.xf = mm(T(-8, 8), S(0.84, 0.84, 64, 64))
    camera_body(g)
    g.xf = None
    glow(g, 100, 28, 26, "#FFE03D", 0.5)
    P(g, spark_d(100, 28, 20, 2), "yellow", sh=False, flat=True)


@sym("1f4f9", "video camera: a handheld camcorder pointing left: a dark rounded body with a big barrel lens, a carrying handle with a microphone on top, an eyepiece at the back, a flip-out screen showing the picture and a red recording light")
def _(g):
    L(g, "M 50 42 V 30 C 50 25 53 22 58 22 H 92 C 97 22 100 25 100 30 V 42", 8.5, "slate", sh=False, bbox=(44, 18, 106, 46))
    P(g, rr(26, 16, 34, 12, 6), "slate", bbox=(26, 16, 60, 28), gloss=True)
    I(g, "M 32 18 V 26 M 37 18 V 26 M 42 18 V 26", "#8C7AA8", w=1.8, op=0.8)
    P(g, rr(104, 42, 20, 19, 5), "slate", bbox=(104, 42, 124, 61))
    P(g, rr(119, 40, 6, 23, 3), "steel", sh=False)
    P(g, rr(18, 50, 30, 42, 5), "slate", bbox=(18, 50, 48, 92), gloss=False)
    P(g, rr(12, 46, 13, 50, 6), "steel", bbox=(12, 46, 25, 96), gloss=False)
    P(g, ell(13, 71, 7.5, 22), "slate", bbox=(5, 49, 21, 93), flat=True)
    P(g, ell(12, 71, 5.6, 18), "glass", sh=False, bbox=(6, 53, 18, 89), crown=1.0)
    I(g, Shape().fill(ell(10.8, 63, 1.9, 5)), "#FFFFFF", op=0.85)
    P(g, rr(34, 38, 80, 64, 13), "slate", bbox=(34, 38, 114, 102), gloss=True)
    P(g, rr(50, 51, 54, 38, 5), "steel", bbox=(50, 51, 104, 89), gloss=False)
    scr = rr(54, 55, 46, 30, 2.5)
    vgrad(g, scr, ((0, "#5AB8FF"), (60, "#C4F1FF"), (100, "#FFE7B0")), 55, 85)
    P(g, circ(88, 64, 4.6), "yellow", sh=False, flat=True)
    P(g, "M 52 86 L 66 68 L 75 78 L 82 71 L 102 86 Z", "green", sh=False, clip=scr, flat=True)
    P(g, circ(43, 48, 3.6), "red", sh=False, flat=True)
    glow(g, 43, 48, 9, "#FF4545", 0.55)
    for y in (68, 77):
        P(g, circ(108.5, y, 2.4), "steel", sh=False, flat=True)


@sym("1f4fc", "videocassette: a slate tape cassette with a pearl label, a smoked window showing two pearl reels and a wide bottom edge")
def _(g):
    P(g, rr(8, 24, 112, 80, 8), "slate", gloss=True)
    P(g, rr(18, 32, 92, 26, 4), "pearl", hem=True, sh=False)
    lines(g, 26, 100, (41, 50), PAGE, 2.4)
    P(g, rr(22, 64, 84, 32, 10), "plum", sh=False, flat=True)
    I(g, Shape().disc(42, 80, 14), "#54222D")
    I(g, Shape().disc(86, 80, 9), "#54222D")
    for x, r_ in ((42, 7), (86, 7)):
        P(g, circ(x, 80, r_), "pearl", sh=False, hem=True)
        for k in range(3):
            a = math.radians(k * 120 - 90)
            I(g, f"M {x} 80 L {x + 5.2 * math.cos(a):.2f} {80 + 5.2 * math.sin(a):.2f}", "#26111F", w=2.2)
    I(g, "M 42 94 L 86 89", "#54222D", w=2.6)


def magnifier(g):
    L(g, "M 76 76 L 108 108", 15, "wood", sh=True)
    P(g, circ(50, 50, 40), "steel", sh=True, bbox=(10, 10, 90, 90))
    P(g, circ(50, 50, 31), "glass", sh=False, crown=0.8, bbox=(19, 19, 81, 81))
    HL(g, arc(50, 50, 24, 200, 250), 4, 0.9)


@sym("1f50d", "magnifying glass tilted left: a steel ring holding a sky-glass lens with a highlight at the upper left and a brown wooden handle running to the lower right")
def _(g):
    magnifier(g)


@sym("1f50e", "magnifying glass tilted right: a steel ring holding a sky-glass lens at the upper right with a brown wooden handle running to the lower left")
def _(g):
    g.xf = S(-1, 1, 64, 0)
    magnifier(g)
    g.xf = None


@sym("1f56f", "candle: a cream wax candle with a melted drip down one side, a dark wick and a glowing orange-yellow flame, standing on a gold dish")
def _(g):
    glow(g, 64, 24, 40, "#FFB326", 0.45)
    P(g, rr(38, 50, 52, 60, 7), "cream", bbox=(38, 50, 90, 110), gloss=True)
    P(g, "M 38 54 Q 64 62 90 54 V 66 Q 84 70 82 80 Q 80 70 70 70 Q 60 74 56 82 Q 52 72 38 68 Z", "pearl", sh=False)
    I(g, "M 64 50 V 38", "#3B1A2E", w=3)
    P(g, drop_d(64, 28, 10), "flame", sh=False, bbox=(54, 6, 74, 38))
    P(g, drop_d(64, 30, 5.2), "cream", sh=False, flat=True)
    P(g, rr(26, 108, 76, 10, 5), "gold", sh=True)


@sym("1f4a1", "light bulb: a glowing yellow glass bulb with an orange zig-zag filament, a steel screw base with two rings and a halo of light")
def _(g):
    glow(g, 64, 46, 56, "#FFE03D", 0.4)
    P(g, rr(49, 80, 30, 34, 3), STEEL_CORE, sh=True, flat=True)
    P(g, "M 64 6 C 96 6 112 30 102 54 C 98 64 88 72 86 84 H 42 C 40 72 30 64 26 54 C 16 30 32 6 64 6 Z", "yellow", bbox=(18, 6, 110, 84), gloss=True, crown=0.7)
    I(g, "M 52 84 V 62 L 58 52 L 64 66 L 70 52 L 76 62 V 84", "#FF832B", w=3.2)
    P(g, rr(42, 83, 44, 10, 4), "steel", sh=True)
    P(g, rr(44, 95, 40, 9, 4), "steel", sh=True)
    P(g, rr(48, 106, 32, 9, 4), "slate", sh=True)
    HL(g, "M 38 34 C 40 24 48 16 58 14", 4, 0.8)


@sym("1f526", "flashlight: a red-bodied torch with a steel head and a glowing yellow lens, a slate tail cap and short yellow light rays, tilted to point up and to the left")
def _(g):
    g.xf = R(38, 64, 64)
    for dy in (-20, 0, 20):
        I(g, f"M 8 {64 + dy} L -2 {64 + dy * 1.4}", "#FFE03D", w=4)
    P(g, rpoly([(16, 36), (46, 46), (46, 82), (16, 92)], 5), "steel", sh=True, bbox=(16, 36, 46, 92), gloss=True)
    P(g, ell(16, 64, 6, 28), "yellow", sh=False, flat=True)
    P(g, rr(44, 48, 62, 32, 8), "red", sh=True, gloss=True)
    for x in (58, 66, 74, 82):
        I(g, f"M {x} 52 V 76", "#9C1143", w=2, op=0.5)
    P(g, rr(104, 52, 14, 24, 5), "slate", sh=True)
    P(g, rr(60, 42, 18, 8, 4), "steel", sh=False)
    g.xf = None


@sym("1f3ee", "red paper lantern: a round red lantern with darker vertical ribs, gold caps top and bottom, a carry loop and a hanging gold tassel")
def _(g):
    L(g, circle_d(64, 12, 6), 3.4, "gold", sh=False)
    P(g, ell(64, 64, 42, 36), "red", bbox=(22, 28, 106, 100), gloss=True)
    for rx in (14, 28):
        I(g, Shape().stroke(ell(64, 64, rx, 36), 2), "#9C1143", op=0.45)
    I(g, "M 64 28 V 100", "#9C1143", w=2, op=0.45)
    P(g, rr(40, 22, 48, 10, 4), "gold", sh=True)
    P(g, rr(40, 96, 48, 10, 4), "gold", sh=True)
    for x in (48, 56, 64, 72, 80):
        L(g, f"M {x} 106 L {x + (x - 64) * 0.2} 122", 3, "gold", sh=False, flat=True)


@sym("1fa94", "diya lamp: an orange clay oil lamp with a wide bowl and a spout on the left, gold dot decoration, a dark wick and a glowing flame above the spout")
def _(g):
    glow(g, 28, 46, 36, "#FFB326", 0.5)
    lamp = Shape().fill("M 9 71 C 14 94 40 116 69 116 C 94 116 114 104 116 72 Z").fill(ell(69, 72, 47, 10))
    lamp.fill("M 46 63 C 32 64 25 60 16 60 C 9 60 7 66 9 72 L 46 80 Z")
    P(g, lamp, "orange", bbox=(8, 60, 116, 116), gloss=True)
    P(g, Shape().fill(ell(71, 72, 39, 6)).fill("M 46 67.5 C 34 67 26 64.5 18 65 C 14 65.5 15 69 19 70 C 30 73 38 75 46 76.5 Z"), "brown", sh=False, flat=True)
    I(g, "M 38 71 C 32 70 28 67 28 57", "#FFE3C7", w=3.4)
    P(g, drop_d(28, 46, 9), "flame", sh=False, bbox=(18, 24, 38, 56))
    P(g, drop_d(28, 48, 4.6), "cream", sh=False, flat=True)
    for x in (49, 69, 89):
        I(g, Shape().disc(x, 101, 3.4), "#FFCF38")
    I(g, "M 40 89 Q 69 100 98 89", "#FFCF38", w=2.4, op=0.8)


# ----------------------------------------------------------------- books & paper
def book(g, ramp, tilt=0, label=True):
    g.xf = R(tilt, 64, 64) if tilt else None
    P(g, rr(26, 10, 78, 108, 7), ramp, gloss=True, bbox=(26, 10, 104, 118))
    P(g, rr(26, 10, 16, 108, 7), ramp, sh=False, flat=True)
    I(g, "M 42 14 V 114", "#26111F", w=2.2, op=0.35)
    P(g, rr(98, 14, 8, 100, 3), "pearl", sh=False, hem=True)
    if label:
        P(g, rr(52, 28, 40, 24, 4), "pearl", sh=False, hem=True)
        lines(g, 58, 86, (36, 44), PAGE, 2.4)
    P(g, rr(30, 24, 8, 6, 2), "gold", sh=False, flat=True)
    P(g, rr(30, 98, 8, 6, 2), "gold", sh=False, flat=True)
    g.xf = None


sym("1f4d5", "closed red book: a red cover with a darker spine, a pearl label with title lines, gold spine bands and pearl page edges at the right")(lambda g: book(g, "red"))
sym("1f4d7", "closed green book: a green cover with a darker spine, a pearl label with title lines, gold spine bands and pearl page edges at the right")(lambda g: book(g, "green"))
sym("1f4d8", "closed blue book: a blue cover with a darker spine, a pearl label with title lines, gold spine bands and pearl page edges at the right")(lambda g: book(g, "blue"))
sym("1f4d9", "closed orange book: an orange cover with a darker spine, a pearl label with title lines, gold spine bands and pearl page edges at the right")(lambda g: book(g, "orange"))


@sym("1f4d4", "notebook with decorative cover: a pink cover with a gold border frame and a gold circular emblem, a darker spine and pearl page edges")
def _(g):
    P(g, rr(26, 10, 78, 108, 7), "pink", gloss=True)
    P(g, rr(26, 10, 16, 108, 7), "rose", sh=False)
    P(g, rr(98, 14, 8, 100, 3), "pearl", sh=False, hem=True)
    I(g, Shape().stroke(rr(48, 20, 48, 88, 5), 2.6), "#FFCF38")
    P(g, circ(72, 64, 15), "gold", sh=True)
    I(g, Shape().ring(72, 64, 8, 2.2), "#A64E29", op=0.7)


@sym("1f4d3", "notebook: a dark plum cover with a pearl label, a darker spine band with stitching and an elastic strap, pearl pages at the right")
def _(g):
    P(g, rr(26, 10, 78, 108, 7), "plum", gloss=True)
    P(g, rr(26, 10, 14, 108, 7), "slate", sh=False)
    P(g, rr(98, 14, 8, 100, 3), "pearl", sh=False, hem=True)
    P(g, rr(47, 28, 32, 24, 4), "pearl", hem=True, sh=False)
    lines(g, 52, 74, (36, 44))
    P(g, rr(84, 10, 7, 108, 2), "red", sh=False, flat=True)


@sym("1f4d2", "ledger: a yellow-gold cover with a red spine tape, a pearl label panel and pearl ruled pages at the right")
def _(g):
    P(g, rr(26, 10, 78, 108, 7), "yellow", gloss=True)
    P(g, rr(26, 10, 18, 108, 7), "red", sh=False, flat=True)
    P(g, rr(98, 14, 8, 100, 3), "pearl", sh=False, hem=True)
    P(g, rr(54, 30, 40, 28, 4), "pearl", hem=True, sh=False)
    lines(g, 60, 88, (38, 46, 54), PAGE, 2.2)


@sym("1f4d6", "open book: two pearl pages curving down to a centre fold with ruled text lines, resting on a blue cover that shows at the edges")
def _(g):
    P(g, "M 6 32 C 30 24 52 28 64 40 C 76 28 98 24 122 32 V 104 C 98 98 76 100 64 110 C 52 100 30 98 6 104 Z", "blue", bbox=(6, 24, 122, 110))
    P(g, "M 12 30 C 32 24 52 28 62 38 V 104 C 52 96 32 94 12 98 Z", "pearl", hem=True, sh=False, bbox=(12, 24, 62, 104))
    P(g, "M 116 30 C 96 24 76 28 66 38 V 104 C 76 96 96 94 116 98 Z", "pearl", hem=True, sh=False, bbox=(66, 24, 116, 104))
    for k, y in enumerate((46, 58, 70, 82)):
        I(g, f"M 20 {y - 2 + k * 0} Q 40 {y - 6} 56 {y + 2} M 72 {y + 2} Q 88 {y - 6} 108 {y - 2}", PAGE, w=2.4)


@sym("1f4da", "books: a stack of three horizontal books, blue on the bottom, red in the middle and green on top, with pearl page edges and gold bands")
def _(g):
    for y, ramp, x, w in ((86, "blue", 10, 108), (58, "red", 18, 96), (30, "green", 12, 100)):
        P(g, rr(x, y, w, 26, 6), ramp, gloss=True)
        P(g, rr(x + w - 8, y + 3, 6, 20, 2), "pearl", sh=False, hem=True)
        P(g, rr(x + 14, y, 5, 26, 0), "gold", sh=False, flat=True)
        P(g, rr(x + 26, y, 5, 26, 0), "gold", sh=False, flat=True)


@sym("1f4c3", "page with curl: a pearl page with ruled text lines and the bottom-left corner curled up to show a shaded underside")
def _(g):
    P(g, "M 28 8 H 92 Q 100 8 100 16 V 112 Q 100 120 92 120 H 52 Q 40 110 28 100 Z", "pearl", hem=True, bbox=(28, 8, 100, 120))
    lines(g, 40, 90, (26, 40, 54, 68, 82))
    P(g, "M 28 100 Q 40 110 52 120 Q 50 104 40 98 Q 32 98 28 100 Z", "storm", sh=True)


@sym("1f4dc", "scroll: a cream parchment scroll rolled at the top and bottom, with brown handwritten text lines across the unrolled middle")
def _(g):
    P(g, rr(26, 26, 76, 76, 4), "cream", bbox=(26, 26, 102, 102))
    lines(g, 38, 90, (44, 56, 68, 80), "#A8702E", 2.8, 0.7)
    for y in (22, 98):
        P(g, rr(20, y, 88, 18, 9), "sand", sh=True, gloss=True)
        P(g, ell(22, y + 9, 5, 9), "wood", sh=False)
        P(g, ell(106, y + 9, 5, 9), "wood", sh=False)


@sym("1f4c4", "page facing up: a pearl page with a folded top-right corner and several ruled text lines in periwinkle")
def _(g):
    P(g, "M 28 8 H 76 L 100 32 V 112 Q 100 120 92 120 H 36 Q 28 120 28 112 Z", "pearl", hem=True, bbox=(28, 8, 100, 120))
    P(g, "M 76 8 V 24 Q 76 32 84 32 H 100 Z", "storm", sh=True)
    lines(g, 40, 88, (50, 64, 78, 92))
    lines(g, 40, 62, (36,))


@sym("1f4f0", "newspaper: a pearl newspaper with a bold headline block, a sky-glass photo box and columns of text lines, with a second sheet peeking behind")
def _(g):
    P(g, rr(20, 16, 96, 96, 5), "storm", hem=True, sh=True)
    P(g, rr(10, 22, 96, 98, 5), "pearl", hem=True, bbox=(10, 22, 106, 120))
    P(g, rr(18, 30, 70, 12, 3), "plum", sh=False, flat=True)
    P(g, rr(18, 48, 32, 28, 3), "glass", sh=False)
    lines(g, 56, 98, (52, 60, 68, 76), PAGE, 2.4)
    lines(g, 18, 98, (86, 94, 102, 110), PAGE, 2.4)


@sym("1f5de", "rolled-up newspaper: a pearl newspaper rolled into a tube tilted diagonally with printed grey-lilac text lines, a headline strip and a red paper band")
def _(g):
    g.xf = R(-32, 64, 64)
    P(g, rr(8, 40, 112, 48, 22), "pearl", hem=True, bbox=(8, 40, 120, 88), gloss=True)
    P(g, ell(14, 64, 12, 24), "storm", sh=False)
    I(g, Shape().stroke(ell(14, 64, 6, 14), 2), "#A7B2DB")
    P(g, rr(34, 46, 40, 8, 2), "plum", sh=False, flat=True)
    lines(g, 34, 106, (62, 70, 78), PAGE, 2.2)
    P(g, rr(84, 40, 10, 48, 2), "red", sh=False, flat=True)
    g.xf = None


@sym("1f4d1", "bookmark tabs: three stacked pearl pages with coloured red, blue and yellow index tabs sticking out of the right edge")
def _(g):
    g.place = T(-10, -2)
    for i, (dx, c) in enumerate(((0, "red"), (0, "blue"), (0, "yellow"))):
        P(g, rr(34 + i * 2, 12 + i * 8, 56, 92, 4), "pearl", hem=True, sh=True)
        P(g, rr(88 + i * 2, 24 + i * 22, 22, 14, 4), c, sh=False, flat=True)
    lines(g, 42, 80, (40, 54, 68, 82), PAGE)


@sym("1f516", "bookmark: a red ribbon bookmark with a V-shaped notch at the bottom")
def _(g):
    P(g, "M 32 8 H 96 V 118 L 64 94 L 32 118 Z", "red", bbox=(32, 8, 96, 118), gloss=True, crown=0.7)


@sym("1f3f7", "label: an orange tag tilted with a punched hole at one end and a red string loop threaded cleanly through the hole")
def _(g):
    g.xf = R(-35, 64, 64)
    bb = (2, 44, 38, 76)
    # one loop through the hole: the lower strand passes behind the tag, the upper strand comes back over its tip
    L(g, "M 36 63 C 28 76 3 76 3 61", 3.6, "red", sh=False, flat=True, bbox=bb)
    tag = rpoly([(18, 64), (38, 44), (116, 44), (116, 84), (38, 84)], [4, 5, 8, 8, 5])
    P(g, Shape().fill(tag + " " + circle_d(36, 64, 6.2), eo=True), "orange", bbox=(18, 44, 116, 84), gloss=True)
    L(g, "M 3 61 C 3 47 28 49 36 63", 3.6, "red", sh=False, flat=True, bbox=bb)
    lines(g, 58, 100, (58, 68), "#FFE3C7", 2.8, 0.9)
    g.xf = None


# ----------------------------------------------------------------- money
@sym("1fa99", "coin: a glossy gold coin with a raised rim, an inner ring and an embossed star in the middle")
def _(g):
    P(g, circ(64, 64, 55), "gold", bbox=(9, 9, 119, 119), gloss=True, crown=0.7)
    I(g, Shape().ring(64, 64, 42, 4), "#E38D1E", op=0.7)
    P(g, star_d(64, 66, 22, 0.46, 5, 3), "gold", sh=False, flat=True)
    I(g, Shape().fill(star_d(64, 66, 22, 0.46, 5, 3)), "#FFFAD1", op=0.0)
    HL(g, arc(64, 64, 49, 200, 255), 3.4, 0.7)


@sym("1f4b0", "money bag: a brown sack tied at the top with a red cord and frilled opening, holding a bold gold dollar sign on its belly")
def _(g):
    P(g, "M 44 14 Q 64 26 84 14 L 80 30 H 48 Z", "wood", sh=True)
    P(g, "M 48 30 H 80 C 112 52 120 82 108 104 C 100 118 28 118 20 104 C 8 82 16 52 48 30 Z", "wood", bbox=(14, 30, 114, 116), gloss=True)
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
    I(g, Shape().stroke(rr(13, 39, 102, 50, 5), 2), "#FFFFFF", op=0.45)
    P(g, circ(64, 64, 19), "pearl", sh=False, hem=True)
    I(g, Shape().glyphs(sym_, 64, 64, 25, mode="box", grow=1.4), INKC, op=0.85)
    for x in (22, 106):
        P(g, circ(x, 64, 6.5), "pearl", sh=False)


sym("1f4b4", "yen banknote: a rose-pink banknote with a lighter inner border, a pearl medallion holding a plum yen sign and a pearl dot at each end")(lambda g: note(g, "rose", "¥"))
sym("1f4b5", "dollar banknote: a green banknote with a lighter inner border, a pearl medallion holding a plum dollar sign and a pearl dot at each end")(lambda g: note(g, "green", "$"))
sym("1f4b6", "euro banknote: a blue banknote with a lighter inner border, a pearl medallion holding a plum euro sign and a pearl dot at each end")(lambda g: note(g, "blue", "€"))
sym("1f4b7", "pound banknote: a purple banknote with a lighter inner border, a pearl medallion holding a plum pound sign and a pearl dot at each end")(lambda g: note(g, "purple", "£"))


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
    P(g, rr(18, 62, 22, 16, 4), "gold", sh=False, flat=True)
    I(g, "M 18 70 H 40 M 29 62 V 78", "#A64E29", w=1.2, op=0.7)
    for x in (50, 62, 74, 86):
        I(g, rr(x, 90 - 6, 8, 3.4, 1.7), "#E6FCFF", op=0.9)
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
    L(g, "M 20 88 L 44 60 L 62 72 L 98 36", 7, "green", sh=True, flat=True)
    P(g, rpoly([(106, 26), (86, 28), (102, 46)], 3), "green", sh=False, flat=True)
    P(g, circ(98, 92, 22), "gold", sh=True, bbox=(76, 70, 120, 114), gloss=True)
    I(g, Shape().glyphs("¥", 98, 92, 22, grow=1.4), "#A64E29")
