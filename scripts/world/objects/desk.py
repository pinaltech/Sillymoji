"""Mail (13), writing (8), office (23) and locks (6)."""
import math
from objlib import *
from reg import sym

PAGE = "#A7B2DB"


def lines(g, x0, x1, ys, color=PAGE, w=2.4, op=1.0):
    for y in ys:
        I(g, f"M {x0} {y} H {x1}", color, w=w, op=op)


# ----------------------------------------------------------------- mail
def envelope(g, x=8, y=30, w=112, h=76, ramp="pearl"):
    P(g, rr(x, y, w, h, 9), ramp, hem=True, bbox=(x, y, x + w, y + h), gloss=True)
    I(g, f"M {x + 4} {y + 6} L {x + w / 2} {y + h * 0.56} L {x + w - 4} {y + 6}", PAGE, w=3)
    I(g, f"M {x + 4} {y + h - 6} L {x + w * 0.36} {y + h * 0.46} M {x + w - 4} {y + h - 6} L {x + w * 0.64} {y + h * 0.46}", PAGE, w=2.2, op=0.8)


sym("2709", "envelope: a pearl envelope with a periwinkle hem, a V-shaped flap seam and two lower diagonal folds")(lambda g: envelope(g))


LOCK_STEEL = dict(metal=True, highlight="#DCE4F8", core="#B8C6E8", falloff="#7987B0", deep="#4D5880", bounce="#9CA8FF")


@sym("1f4e7", "e-mail: a pearl envelope with a periwinkle V flap and a blue at-sign badge on its lower right corner")
def _(g):
    envelope(g, 6, 20, 108, 72)
    P(g, circ(98, 92, 22), "blue", sh=True, bbox=(76, 70, 120, 114), gloss=True)
    I(g, Shape().glyphs("@", 98, 92, 26, mode="box", grow=0.7), "#FFFFFF")


@sym("1f4e8", "incoming envelope: a tilted pearl envelope flying to the right with three crisp blue-periwinkle horizontal motion lines on the left")
def _(g):
    L(g, "M 13 46 H 35", 5.5, "blue", sh=False, flat=True)
    L(g, "M 10 64 H 33", 5.5, "glass", sh=False, flat=True)
    L(g, "M 16 82 H 37", 5.5, "blue", sh=False, flat=True)
    g.xf = R(-8, 79, 64)
    envelope(g, 40, 36, 78, 56)
    g.xf = None


@sym("1f4e9", "envelope with arrow: a pearl envelope with a blue circle holding a white arrow pointing down into it at the upper right")
def _(g):
    envelope(g, 6, 34, 106, 70)
    P(g, circ(100, 36, 22), "blue", sh=True, bbox=(78, 14, 122, 58), gloss=True)
    L(g, "M 100 24 V 46", 6, "pearl", sh=False)
    P(g, rpoly([(100, 50), (90, 38), (110, 38)], 3), "pearl", sh=False)


def tray(g, arrow):
    P(g, rr(14, 50, 100, 62, 8), "steel", gloss=True, bbox=(14, 50, 114, 112))
    P(g, rr(26, 38, 76, 40, 4), "pearl", hem=True, sh=True)
    lines(g, 36, 92, (50, 60))
    P(g, rr(14, 76, 100, 36, 10), "blue", sh=True, gloss=True)
    P(g, rr(34, 88, 60, 8, 4), "plum", sh=False, flat=True)
    if arrow == "up":
        L(g, "M 64 40 V 12", 7, "green", sh=True)
        P(g, rpoly([(64, 6), (50, 24), (78, 24)], 4), "green", sh=False)
    else:
        L(g, "M 64 8 V 32", 7, "red", sh=True)
        P(g, rpoly([(64, 42), (50, 24), (78, 24)], 4), "red", sh=False)


sym("1f4e4", "outbox tray: a blue-fronted tray holding a pearl letter with a green arrow pointing up and out of it")(lambda g: tray(g, "up"))
sym("1f4e5", "inbox tray: a blue-fronted tray holding a pearl letter with a red arrow pointing down into it")(lambda g: tray(g, "down"))


@sym("1f4e6", "package: a cardboard box in three-quarter view with a pale lit top, a tan front and a darker right side, a brown packing tape strip and a pearl shipping label")
def _(g):
    P(g, poly_d([(12, 48), (84, 48), (84, 116), (12, 116)]), "sand", bbox=(12, 48, 84, 116))
    P(g, poly_d([(84, 48), (116, 32), (116, 100), (84, 116)]), "wood", sh=False, bbox=(84, 34, 116, 116))
    P(g, poly_d([(12, 48), (44, 32), (116, 32), (84, 48)]), "cream", sh=False, bbox=(12, 32, 116, 48))
    P(g, poly_d([(40, 48), (54, 48), (86, 33), (72, 33)]), "wood", sh=False, flat=True)
    P(g, rr(40, 48, 14, 24, 0), "wood", sh=False, flat=True)
    P(g, rr(22, 80, 34, 24, 3), "pearl", hem=True, sh=False)
    lines(g, 27, 51, (88, 96), PAGE, 2)
    g.place = T(0, -10)


def mailbox(g, open_, flag_up):
    P(g, rr(60, 82, 12, 36, 3), "wood", sh=True)
    P(g, "M 22 86 V 60 C 22 42 36 34 54 34 H 100 Q 114 34 114 48 V 86 Z", "blue", bbox=(22, 34, 114, 86), gloss=True)
    if open_:
        # Dark arched mouth interior at front-left
        P(g, "M 22 86 V 60 C 22 44 28 38 35 38 C 42 38 44 46 44 60 V 86 Z", "plum", sh=False, flat=True)
        # Open door hinged cleanly downward from the bottom-left mouth lip
        P(g, "M 22 85 H 44 L 30 108 Q 20 112 10 104 Z", "navy", sh=True)
        I(g, "M 24 88 L 14 103", "#6B7BE8", w=1.8, op=0.6)
        if flag_up:
            # Crisp white envelope sticking cleanly outward from inside the open mailbox
            env = rr(7, 54, 34, 22, 2.5)
            P(g, env, "pearl", hem=True, sh=True, bbox=(7, 54, 41, 76))
            I(g, "M 9 56 L 24 67 L 39 56", "#A7B2DB", w=2.0)
    else:
        I(g, Shape().stroke(ell(32, 62, 10, 22), 2.4), "#2D32A6", op=0.8)
        P(g, ell(32, 62, 9, 20), "blue", sh=False, flat=True)
        I(g, Shape().disc(32, 62, 2.6), "#FFCF38")
    if flag_up:
        P(g, rr(98, 8, 7, 34, 2), "red", sh=True, flat=True)
        P(g, rr(104, 8, 17, 13, 3), "red", sh=True, flat=True)
    else:
        P(g, rr(94, 42, 25, 8, 3), "red", sh=True, flat=True)


sym("1f4eb", "closed mailbox with raised flag: a blue arched mailbox on a wooden post with a closed round-ended door and a red flag standing up")(lambda g: mailbox(g, False, True))
sym("1f4ea", "closed mailbox with lowered flag: a blue arched mailbox on a wooden post with a closed round-ended door and a red flag lying flat")(lambda g: mailbox(g, False, False))
sym("1f4ec", "open mailbox with raised flag: a blue arched mailbox on a post with its door swung open showing a dark inside and a letter, and a red flag standing up")(lambda g: mailbox(g, True, True))
sym("1f4ed", "open mailbox with lowered flag: a blue arched mailbox on a post with its door swung open and empty, and a red flag lying flat")(lambda g: mailbox(g, True, False))


@sym("1f4ee", "postbox: a red pillar box with a domed top, a dark mail slot, a gold band and a base plinth")
def _(g):
    P(g, rr(26, 104, 76, 14, 4), "red", sh=True)
    P(g, "M 30 104 V 40 C 30 6 98 6 98 40 V 104 Z", "red", bbox=(30, 10, 98, 104), gloss=True)
    P(g, rr(40, 44, 48, 9, 4.5), "plum", sh=False, flat=True)
    P(g, rr(30, 64, 68, 8, 0), "gold", sh=False, flat=True)
    P(g, rr(44, 82, 40, 14, 4), "pearl", hem=True, sh=False)
    I(g, "M 50 89 H 78", PAGE, w=2.2)


@sym("1f5f3", "ballot box with ballot: a blue box with a dark slot on top and a pearl ballot sheet with a green check mark sliding into the slot")
def _(g):
    P(g, rr(14, 56, 100, 58, 8), "blue", gloss=True)
    P(g, rr(30, 48, 68, 14, 5), "navy", sh=False, flat=True)
    P(g, rr(34, 6, 60, 54, 4), "pearl", hem=True, sh=True)
    I(g, "M 46 36 L 56 46 L 78 20", "#3BD466", w=6)
    lines(g, 46, 82, (54,), PAGE, 2)
    P(g, circ(64, 90, 10), "pearl", sh=False, hem=True)


# ----------------------------------------------------------------- writing
def pencil(g):
    g.xf = mm(R(45, 64, 64), S(0.92, 0.92, 64, 64))
    P(g, rr(54, 6, 20, 16, 6), "pink", sh=True)
    P(g, rr(52, 20, 24, 12, 2), "steel", sh=True)
    I(g, "M 52 24 H 76 M 52 28 H 76", "#5C678F", w=1.4, op=0.7)
    P(g, rr(54, 30, 20, 64, 2), "yellow", sh=True, gloss=False)
    I(g, "M 60 30 V 94 M 68 30 V 94", "#E38D1E", w=1.6, op=0.55)
    P(g, poly_d([(54, 94), (74, 94), (64, 122)]), "sand", sh=True)
    P(g, poly_d([(60.5, 110), (67.5, 110), (64, 122)]), "plum", sh=False, flat=True)
    g.xf = None
    g.place = (1.38, 0, 0, 1.38, 64 - 1.38 * 66, 64 - 1.38 * 62)


sym("270f", "pencil: a yellow hexagonal pencil with a pink eraser, a steel ferrule, a sharpened wood cone and a graphite tip, pointing down and to the left")(pencil)


@sym("2712", "black nib: a gold pen nib with a centre slit and a round breather hole on a black plum holder, pointing down and to the left")
def _(g):
    g.place = (1.25, 0, 0, 1.25, 64 - 1.25 * 69, 64 - 1.25 * 59)
    g.xf = R(45, 64, 64)
    holder = rr(52, 4, 24, 46, 6)
    P(g, holder, "plum", sh=True, gloss=True)
    dark_rim(g, holder, op=0.5)
    P(g, "M 50 48 H 78 L 76 66 C 72 90 66 104 64 118 C 62 104 56 90 52 66 Z", "gold", sh=True, bbox=(50, 48, 78, 118), gloss=True)
    I(g, "M 64 74 V 117", "#A64E29", w=2.2)
    P(g, circ(64, 72, 4.6), "plum", sh=False, flat=True)
    P(g, rr(50, 46, 28, 6, 3), "steel", sh=False)
    g.xf = None


@sym("1f58b", "fountain pen: a blue barrel with a pearl grip section and a gold nib with a slit and hole, pointing down and to the left")
def _(g):
    g.place = (1.25, 0, 0, 1.25, 64 - 1.25 * 68, 64 - 1.25 * 60)
    g.xf = R(45, 64, 64)
    P(g, rr(52, 4, 24, 56, 8), "blue", sh=True, gloss=True)
    P(g, rr(50, 56, 28, 8, 3), "gold", sh=False)
    P(g, rr(54, 62, 20, 16, 4), "pearl", hem=True, sh=False)
    P(g, "M 54 78 H 74 C 72 92 68 104 64 118 C 60 104 56 92 54 78 Z", "gold", sh=True, bbox=(54, 78, 74, 118), gloss=True)
    I(g, "M 64 88 V 118", "#A64E29", w=1.8)
    P(g, circ(64, 88, 3), "plum", sh=False, flat=True)
    g.xf = None


@sym("1f58a", "pen: a ballpoint pen with a blue barrel, a steel clip, a pearl grip and a steel tip, pointing down and to the left")
def _(g):
    g.place = (1.29, 0, 0, 1.29, 64 - 1.29 * 66, 64 - 1.29 * 61.5)
    g.xf = R(45, 64, 64)
    P(g, rr(54, 6, 20, 74, 8), "blue", sh=True, gloss=True)
    P(g, rr(72, 12, 4, 34, 2), "steel", sh=False)
    P(g, rr(54, 78, 20, 12, 3), "pearl", hem=True, sh=False)
    P(g, poly_d([(56, 90), (72, 90), (64, 116)]), "steel", sh=True)
    P(g, circ(64, 116, 2.4), "plum", sh=False, flat=True)
    g.xf = None


@sym("1f58c", "paintbrush: a long red-brown handle, a steel ferrule and a round bristle head loaded with blue paint, pointing down and to the left")
def _(g):
    g.place = (1.22, 0, 0, 1.22, 64 - 1.22 * 66, 64 - 1.22 * 62)
    g.xf = R(45, 64, 64)
    P(g, "M 56.5 4 H 71.5 L 74 62 H 54 Z", "red", sh=True, gloss=True)
    P(g, rr(54, 58, 20, 22, 3), "steel", sh=True)
    I(g, "M 54 66 H 74 M 54 72 H 74", "#5C678F", w=1.4, op=0.7)
    P(g, "M 54 80 H 74 C 74 100 70 112 64 124 C 58 112 54 100 54 80 Z", "pearl", hem=True, sh=True)
    P(g, "M 55 96 C 56 108 60 116 64 124 C 68 116 72 108 73 96 Z", "blue", sh=False)
    g.xf = None


@sym("1f58d", "crayon: a red wax crayon with a pearl paper wrapper band, a stripe pattern and a rounded cone tip, pointing down and to the left")
def _(g):
    g.place = (1.25, 0, 0, 1.25, 64 - 1.25 * 66.5, 64 - 1.25 * 62)
    g.xf = R(45, 64, 64)
    P(g, rr(54, 8, 20, 84, 3), "red", sh=True, gloss=True)
    P(g, rr(54, 24, 20, 40, 1), "pearl", hem=True, sh=False)
    I(g, "M 56 36 H 72 M 56 52 H 72", "#C9164B", w=3, op=0.8)
    P(g, "M 54 92 H 74 C 74 104 70 114 64 122 C 58 114 54 104 54 92 Z", "red", sh=True)
    g.xf = None


@sym("1f4dd", "memo: a pearl notepad page with ruled text lines and a yellow pencil resting diagonally across the lower right with a pink eraser")
def _(g):
    P(g, rr(14, 10, 86, 108, 8), "pearl", hem=True, bbox=(14, 10, 100, 118))
    P(g, rr(14, 10, 86, 16, 8), "orange", sh=False, flat=True)
    lines(g, 26, 88, (42, 56, 70, 84, 98))
    g.xf = mm(T(26, 18), mm(R(45, 64, 64), S(0.62, 0.62, 64, 64)))
    pencil_body(g)
    g.xf = None


def pencil_body(g):
    P(g, rr(54, 6, 20, 16, 6), "pink", sh=True)
    P(g, rr(52, 20, 24, 12, 2), "steel", sh=False)
    P(g, rr(54, 30, 20, 64, 2), "yellow", sh=True)
    P(g, poly_d([(54, 94), (74, 94), (64, 122)]), "sand", sh=True)
    P(g, poly_d([(60.5, 110), (67.5, 110), (64, 122)]), "plum", sh=False, flat=True)


@sym("1fa8c", "eraser: a pink rubber block in unified three-quarter perspective tucked halfway into a matching sky-blue and pearl paper sleeve")
def _(g):
    # Unified 3/4 oblique projection: axis=(+68,-39), width=(+32,+20), height=(0,+22)
    # Pink rubber tip (lower-left exposed third)
    P(g, poly_d([(14, 68), (42, 52), (74, 72), (46, 88)]), "rose", sh=True, bbox=(14, 52, 74, 88), gloss=True)
    P(g, poly_d([(14, 68), (46, 88), (46, 110), (14, 90)]), "pink", sh=False, bbox=(14, 68, 46, 110))
    P(g, poly_d([(46, 88), (74, 72), (74, 94), (46, 110)]), "rose", sh=False, bbox=(46, 72, 74, 110))
    # Subtle dark lip where pink rubber enters the open paper sleeve
    I(g, "M 41 52 L 73 72 L 73 94", "#54222D", w=2.2, op=0.45)
    # Sky-blue & alabaster paper sleeve wrapping cleanly at the exact same 3/4 angle
    top_sl = poly_d([(39, 51), (82, 26), (115, 47), (72, 72)])
    side_sl = poly_d([(72, 72), (115, 47), (115, 71), (72, 96)])
    P(g, top_sl, "glass", sh=True, bbox=(39, 26, 115, 72), gloss=True)
    P(g, side_sl, "blue", sh=False, bbox=(72, 47, 115, 96))
    # Matching pearl stripe band wrapping seamlessly across BOTH top and side faces of sleeve
    P(g, poly_d([(56, 41), (68, 34), (101, 55), (89, 62)]), "pearl", sh=False, flat=True, clip=top_sl)
    P(g, poly_d([(89, 62), (101, 55), (101, 79), (89, 86)]), "storm", sh=False, flat=True, clip=side_sl)


# ----------------------------------------------------------------- office
@sym("1f4bc", "briefcase: a brown leather briefcase with a dark carry handle, a lighter centre band, two gold clasps and rounded corners")
def _(g):
    L(g, "M 44 38 V 22 Q 44 14 52 14 H 76 Q 84 14 84 22 V 38", 8, "slate", sh=True, flat=True)
    P(g, rr(8, 36, 112, 78, 12), "brown", gloss=True)
    P(g, rr(8, 62, 112, 8, 0), "wood", sh=False, flat=True)
    for x in (34, 82):
        P(g, rr(x - 6, 58, 14, 18, 4), "gold", sh=True)
        I(g, Shape().disc(x + 1, 67, 2), "#A64E29")


def folder(g, open_):
    P(g, "M 10 28 Q 10 20 18 20 H 46 L 56 30 H 110 Q 118 30 118 38 V 100 Q 118 108 110 108 H 18 Q 10 108 10 100 Z", "gold", bbox=(10, 20, 118, 108), sh=True)
    if open_:
        P(g, rpoly([(22, 54), (126, 54), (112, 108), (8, 108)], 7), "yellow", bbox=(8, 54, 126, 108), gloss=True, sh=True)
    else:
        P(g, rr(10, 40, 108, 68, 8), "yellow", bbox=(10, 40, 118, 108), gloss=True)
        P(g, rr(10, 40, 108, 6, 0), "pearl", sh=False, flat=True)


sym("1f4c1", "file folder: a golden-yellow manila folder with a raised back tab and a lighter front panel")(lambda g: folder(g, False))
sym("1f4c2", "open file folder: a golden-yellow manila folder with its front panel swung open and slanted")(lambda g: folder(g, True))


@sym("1f5c2", "card index dividers: a pearl card file with three coloured tabs, blue, red and yellow, staggered along the top")
def _(g):
    P(g, rr(14, 40, 100, 74, 8), "pearl", hem=True, sh=True)
    for x, c in ((21, "blue"), (50, "red"), (79, "yellow")):
        P(g, f"M {x} 41 V 28 Q {x} 22 {x + 6} 22 H {x + 22} Q {x + 28} 22 {x + 28} 28 V 41 Z", c, sh=True, flat=True)
    lines(g, 26, 102, (62, 78, 94))


def cal(g, num, spiral=False, tear=False):
    if tear:
        # Subtle under-page visible behind the curled bottom-right corner
        P(g, rr(12, 16, 104, 98, 10), "storm", hem=True, bbox=(12, 16, 116, 114))
        # Main front sheet with cut bottom-right corner where page curls up
        sheet = "M 22 16 H 106 Q 116 16 116 26 V 86 L 88 114 H 22 Q 12 114 12 104 V 26 Q 12 16 22 16 Z"
        P(g, sheet, "pearl", hem=True, bbox=(12, 16, 116, 114), gloss=True)
    else:
        P(g, rr(12, 16, 104, 98, 10), "pearl", hem=True, bbox=(12, 16, 116, 114), gloss=True)
    P(g, "M 12 26 Q 12 16 22 16 H 106 Q 116 16 116 26 V 44 H 12 Z", "red", sh=False, flat=True)
    for x in (34, 94):
        P(g, rr(x - 4, 8, 8, 20, 4), "steel", sh=True)
    I(g, Shape().glyphs(num, 64, 76, 32, grow=2), INKC, op=0.9)
    if tear:
        # Dotted perforation under header + curled bottom-right page corner flap
        for x in range(18, 112, 7):
            I(g, f"M {x} 46 H {x + 3.5}", "#A7B2DB", w=1.6, op=0.8)
        P(g, "M 88 114 L 88 94 Q 88 86 96 86 L 116 86 Z", "storm", hem=True, sh=True)


sym("1f4c5", "calendar: a pearl page with a red header band, two steel binder rings and a bold plum day number 17")(lambda g: cal(g, "17"))
sym("1f4c6", "tear-off calendar: a pearl page with a red header band, two steel binder rings, a bold plum day number 31 and a tear line")(lambda g: cal(g, "31", tear=True))


@sym("1f5d2", "spiral notepad: a pearl notepad with a row of steel spiral rings along the top, ruled lines and a yellow header strip")
def _(g):
    P(g, rr(20, 16, 88, 100, 8), "pearl", hem=True, bbox=(20, 16, 108, 116))
    lines(g, 30, 98, (46, 60, 74, 88, 102))
    for x in range(28, 104, 11):
        L(g, f"M {x} 10 V 26", 5, "steel", sh=False)
        I(g, Shape().disc(x, 26, 2.6), "#5C678F")


@sym("1f5d3", "spiral calendar: a pearl calendar page with steel spiral rings along the top, a red header band and a grid of small day squares")
def _(g):
    P(g, rr(12, 16, 104, 98, 10), "pearl", hem=True, bbox=(12, 16, 116, 114), gloss=True)
    P(g, "M 12 26 Q 12 16 22 16 H 106 Q 116 16 116 26 V 42 H 12 Z", "red", sh=False, flat=True)
    for x in range(22, 112, 12):
        L(g, f"M {x} 8 V 24", 5, "steel", sh=False)
    days = Shape()
    for r_ in range(3):
        for c in range(5):
            if (r_, c) != (1, 3):
                days.fill(rr(22 + c * 18, 52 + r_ * 20, 12, 12, 3))
    I(g, days, "#A7B2DB", op=0.85)
    P(g, rr(76, 72, 12, 12, 3), "red", sh=False, flat=True)


@sym("1f4c7", "card index: a pearl index card with a blue tab, a red header line and ruled text lines, with a second card behind it")
def _(g):
    P(g, rr(18, 24, 96, 76, 6), "storm", hem=True, sh=True)
    P(g, rr(10, 34, 96, 78, 6), "pearl", hem=True, bbox=(10, 34, 106, 112), gloss=True)
    P(g, rr(22, 28, 30, 12, 4), "blue", sh=False, flat=True)
    I(g, "M 18 54 H 98", "#E53650", w=2.4)
    lines(g, 18, 98, (68, 82, 96))


def chart_card(g):
    P(g, rr(8, 16, 112, 96, 10), "pearl", hem=True, bbox=(8, 16, 120, 112))
    for y in (40, 62, 84):
        I(g, f"M 18 {y} H 110", PAGE, w=1.6, op=0.8)


@sym("1f4c8", "chart increasing: a pearl card with a thick green line rising to the upper right and ending in an arrow head")
def _(g):
    chart_card(g)
    L(g, "M 20 92 L 46 62 L 64 76 L 98 38", 8, "green", sh=True, flat=True)
    P(g, rpoly([(108, 26), (86, 28), (104, 48)], 3), "green", sh=False, flat=True)


@sym("1f4c9", "chart decreasing: a pearl card with a thick red line sloping down to the lower right and ending in an arrow head")
def _(g):
    chart_card(g)
    L(g, "M 20 36 L 46 62 L 64 50 L 98 86", 8, "red", sh=True, flat=True)
    P(g, rpoly([(108, 100), (86, 98), (104, 78)], 3), "red", sh=False, flat=True)


@sym("1f4ca", "bar chart: a pearl card with four vertical bars of rising height in blue, green, orange and red on a baseline")
def _(g):
    chart_card(g)
    for i, (h, c) in enumerate(((30, "blue"), (52, "green"), (40, "orange"), (66, "red"))):
        P(g, rr(18 + i * 23, 100 - h, 17, h, 4), c, sh=True)
    I(g, "M 14 102 H 114", "#5C678F", w=2.4)


@sym("1f4cb", "clipboard: a wooden board with a steel clip at the top holding a pearl sheet with green check marks and ruled lines")
def _(g):
    P(g, rr(18, 12, 92, 106, 10), "wood", bbox=(18, 12, 110, 118), gloss=True)
    P(g, rr(28, 26, 72, 86, 5), "pearl", hem=True, sh=False)
    for y in (46, 64, 82):
        I(g, f"M 36 {y} L 40 {y + 4} L 48 {y - 6}", "#3BD466", w=3.4)
        I(g, f"M 56 {y} H 92", PAGE, w=2.6)
    P(g, rr(44, 6, 40, 20, 6), "steel", sh=True)
    P(g, rr(54, 12, 20, 6, 3), "slate", sh=False, flat=True)


@sym("1f4cc", "pushpin: a red pin with a round head and flat cap, a steel needle and a pale shadow disc, tilted to the right")
def _(g):
    g.xf = R(35, 64, 64)
    L(g, "M 64 66 V 120", 5, "steel", sh=True)
    P(g, rr(36, 58, 56, 12, 6), "red", sh=True)
    P(g, "M 44 58 L 50 20 H 78 L 84 58 Z", "red", sh=True, bbox=(44, 20, 84, 58), gloss=True)
    P(g, rr(42, 12, 44, 12, 6), "red", sh=True, gloss=True)
    g.xf = None


@sym("1f4cd", "round pushpin: a red spherical round-head pushpin on a diagonal silver metal needle pointing down-left")
def _(g):
    # Diagonal tapered silver metal pin needle pointing down-left
    P(g, "M 58 58 L 70 70 L 24 114 Q 20 116 20 112 Z", "steel", hem=True, sh=True, bbox=(20, 58, 70, 116), gloss=True)
    HL(g, "M 54 66 L 28 104", 2.2, 0.7)
    # Glossy red spherical round pushpin head
    P(g, circ(78, 44, 34), "red", bbox=(44, 10, 112, 78), gloss=True, crown=0.75)


def gem_clip(g, ramp, w=5.6, clip=None, sh=True, x=0, y=0):
    """Gem paper clip: one wire with two loose ends. From the end beside the left leg it runs down, round the wide bottom bend, up the
    right leg, round the top bend and down inside to the small bend. No loop closes, which is what makes it a clip."""
    d = (f"M {44 + x} {42 + y} V {98 + y} C {44 + x} {124 + y} {84 + x} {124 + y} {84 + x} {98 + y} V {26 + y} C {84 + x} {4 + y} {53 + x} {4 + y} {53 + x} {26 + y} "
         f"V {88 + y} C {53 + x} {104 + y} {75 + x} {104 + y} {75 + x} {88 + y} V {40 + y}")
    L(g, d, w, ramp, hem=(ramp != "blue"), sh=sh, bbox=(40 + x, 8 + y, 88 + x, 120 + y), clip=clip, flat=False)
    HL(g, f"M {82.6 + x} {30 + y} V {92 + y} M {51.6 + x} {34 + y} V {84 + y}", 1.5, 0.75, blur=0.5)
    if clip:
        cid = g.i(f"gem{g.k}")
        g.defs.append(f'<clipPath id="{cid}"><path d="{clip}" transform="matrix({" ".join(f(v) for v in g.xf)})" /></clipPath>')
        g.layers[-1] = g.layers[-1].replace("<g filter=", f'<g clip-path="url(#{cid})"><g filter=', 1).replace("\n  </g>", "</g>\n  </g>")


@sym("1f4ce", "paperclip: a steel Gem paperclip bent from one wire, its three legs side by side with two loose ends, tilted diagonally")
def _(g):
    g.xf = R(35, 64, 64)
    gem_clip(g, LOCK_STEEL)
    g.xf = None




@sym("1f587", "linked paperclips: a steel and a blue Gem paperclip hooked through each other")
def _(g):
    a, b = mm(R(-38, 50, 74), S(0.86, 0.86, 64, 64)), mm(R(34, 78, 74), S(0.86, 0.86, 64, 64))
    g.xf = a
    gem_clip(g, LOCK_STEEL, x=-14, y=-6)
    g.xf = b
    gem_clip(g, "blue", x=14, y=-6, sh=False)   # no contact shadow: it would end in a hard step where the steel wire comes back on top
    # the steel wire comes back over the blue one on one side only, so the two are hooked together
    g.xf = a
    gem_clip(g, LOCK_STEEL, x=-14, y=-6, sh=False, clip=rr(65.5, 40, 9, 36, 0))
    g.xf = None


@sym("1f4cf", "straight ruler: a yellow wooden ruler tilted diagonally with evenly spaced plum tick marks and numerals along one edge")
def _(g):
    g.xf = R(-35, 64, 64)
    P(g, rr(2, 42, 124, 44, 6), "yellow", sh=True, gloss=True)
    for i, x in enumerate(range(12, 122, 8)):
        ln = 16 if i % 5 == 0 else (11 if i % 5 == 0 else 8)
        I(g, f"M {x} 42 V {42 + (16 if i % 5 == 0 else 9)}", "#54222D", w=2.2 if i % 5 == 0 else 1.6)
    for n, x in enumerate(range(12, 122, 40)):
        I(g, Shape().glyphs(str(n + 1), x + 4, 70, 11, grow=0.5), "#54222D", op=0.85)
    g.xf = None


@sym("1f4d0", "triangular ruler: a see-through teal set square in the shape of a right triangle with a triangular cut-out and tick marks along its edges")
def _(g):
    outer = rpoly([(14, 12), (14, 114), (116, 114)], 6)
    P(g, Shape().fill(outer + " " + rpoly([(36, 56), (36, 92), (72, 92)], 3), eo=True), "teal", bbox=(14, 12, 116, 114), gloss=True)
    for y in range(36, 106, 10):
        I(g, f"M 10 {y} H {23 if y % 20 == 16 else 19}", "#0D696B", w=2, op=0.8, clip=outer)
    for x in range(26, 100, 10):
        I(g, f"M {x} 118 V {105 if x % 20 == 6 else 109}", "#0D696B", w=2, op=0.8, clip=outer)


@sym("2702", "scissors: two steel blades crossing at a gold screw and opening upward, with two red rounded finger loops at the bottom")
def _(g):
    for sgn in (-1, 1):
        L(g, f"M 64 64 L {64 - sgn * 17} 84", 8, "steel", sh=True)
    for sgn in (1, -1):
        g.xf = mm(S(sgn, 1, 64, 64), R(20, 64, 64))
        P(g, "M 57 66 V 14 Q 57 3 62 5 C 69 12 71 24 71 38 V 66 Q 70 71 64 71 Q 58 71 57 66 Z", "steel", sh=True, bbox=(50, 4, 78, 71))
    g.xf = None
    for sgn in (-1, 1):
        L(g, circle_d(64 - sgn * 24, 100, 14), 8, "red", sh=True, bbox=(20, 82, 108, 120), flat=False)
    P(g, circ(64, 64, 6), "gold", sh=False)


@sym("1f5c3", "card file box: a wide blue box with a pearl label window and handle, three cards with coloured edges peeking out of the open top")
def _(g):
    for i, c in enumerate(("red", "yellow", "green")):
        P(g, rr(22 + i * 6, 14 + i * 4, 84, 40, 4), "pearl", hem=True, sh=True)
        P(g, rr(26 + i * 6, 14 + i * 4, 22, 8, 3), c, sh=False, flat=True)
    P(g, rr(10, 46, 108, 68, 10), "blue", gloss=True)
    P(g, rr(40, 62, 48, 18, 5), "pearl", hem=True, sh=False)
    I(g, "M 48 71 H 80", PAGE, w=2.6)
    P(g, rr(52, 90, 24, 8, 4), "steel", sh=True)


@sym("1f5c4", "file cabinet: a blue-grey metal cabinet with three drawers, each with a pearl label holder and a steel handle")
def _(g):
    P(g, rr(22, 8, 84, 110, 8), "storm", hem=True, bbox=(22, 8, 106, 118), gloss=True)
    for y in (13, 48, 83):
        P(g, rr(28, y, 72, 30, 5), "blue", sh=False, gloss=False)
        P(g, rr(46, y + 8, 36, 10, 3), "pearl", sh=False, hem=True)
        P(g, rr(52, y + 22, 24, 5, 2.5), "steel", sh=True)


@sym("1f5d1", "wastebasket: a steel mesh bin tapering to the bottom with a flat rim, vertical grooves, and a crumpled pearl paper ball sticking out of the top")
def _(g):
    P(g, rpoly([(74, 40), (75, 27), (83, 21), (93, 25), (96, 40)], 2.5), "storm", hem=True, sh=True)
    I(g, "M 81 27 L 87 30", "#8C99C9", w=1.8, op=0.6)
    ball = rpoly([(39, 42), (35, 27), (41, 22), (43, 13), (53, 12), (58, 7), (67, 10), (71, 16), (77, 19), (77, 29), (74, 42)], 2.5)
    P(g, ball, "pearl", hem=True, sh=True)
    for tri, op in ((((66, 11), (75, 15), (78, 30), (68, 24)), 0.35), (((52, 27), (68, 24), (78, 30), (74, 42), (58, 42)), 0.5), (((36, 25), (46, 23), (52, 27), (44, 42), (38, 42)), 0.25)):
        I(g, poly_d(tri), "#A7B2DB", op=op, clip=ball)
    I(g, "M 54 13 Q 50 20 46 23 M 46 23 L 52 27 L 61 25 M 67 14 L 68 23", "#8C99C9", w=1.8, op=0.7)
    P(g, "M 22 38 H 106 L 96 116 Q 95 120 90 120 H 38 Q 33 120 32 116 Z", "steel", bbox=(22, 38, 106, 120), gloss=True)
    P(g, rr(14, 34, 100, 12, 6), "steel", sh=True)
    for x in (42, 54, 64, 74, 86):
        I(g, f"M {x} 52 L {64 + (x - 64) * 0.86} 112", "#5C678F", w=3, op=0.55)


# ----------------------------------------------------------------- locks
def padlock(g, ramp="gold", open_=False, dy=0):
    if open_:
        L(g, "M 44 58 V 36 Q 44 14 64 14 Q 84 14 84 32 V 40", 10, LOCK_STEEL, hem=True, sh=True, flat=False)
    else:
        L(g, "M 40 58 V 40 Q 40 12 64 12 Q 88 12 88 40 V 58", 10, LOCK_STEEL, hem=True, sh=True, flat=False)
    P(g, rr(18, 54, 92, 66, 14), ramp, bbox=(18, 54, 110, 120), gloss=True)
    P(g, circ(64, 80, 8), "plum", sh=False, flat=True)
    P(g, rr(60, 84, 8, 20, 3), "plum", sh=False, flat=True)


sym("1f512", "locked padlock: a gold padlock body with a brushed-steel shackle closed over it and a dark keyhole")(lambda g: padlock(g))
sym("1f513", "unlocked padlock: a gold padlock body with a brushed-steel shackle swung open on one side and a dark keyhole")(lambda g: padlock(g, open_=True))


@sym("1f50f", "locked with pen: a gold padlock with a brushed-steel shackle and a dark fountain pen with a steel nib resting naturally across its lower right")
def _(g):
    g.xf = mm(T(-10, 4), S(0.84, 0.84, 64, 64))
    padlock(g)
    g.xf = None
    g.xf = R(34, 92, 74)
    holder = rr(84, 28, 16, 46, 6)
    P(g, holder, "plum", sh=True, gloss=True)
    dark_rim(g, holder, op=0.5, k=(2, 2.4))
    P(g, "M 83 76 H 101 C 99 90 95 101 92 113 C 89 101 85 90 83 76 Z", LOCK_STEEL, hem=True, sh=True, bbox=(83, 76, 101, 113), gloss=True)
    I(g, "M 92 90 V 111", "#4D5880", w=1.8)
    P(g, circ(92, 88, 2.8), "plum", sh=False, flat=True)
    P(g, rr(82, 71, 20, 7, 3), "steel", hem=True, sh=False)
    g.xf = None


@sym("1f510", "locked with key: a gold padlock with a brushed-steel shackle and a contrasting brushed steel key angled beside its lower right")
def _(g):
    g.xf = mm(T(-12, 8), S(0.8, 0.8, 64, 64))
    padlock(g)
    g.xf = None
    # Contrasting silver/steel key offset cleanly to the lower-right of the gold padlock
    g.xf = R(-40, 94, 86)
    key = Shape().fill(circle_d(72, 86, 15) + " " + circle_d(72, 86, 6), eo=True)
    key.fill(rr(81, 81, 39, 10, 4)).fill(rr(103, 84, 7, 16, 2)).fill(rr(113, 84, 7, 13, 2))
    P(g, key, LOCK_STEEL, hem=True, sh=True, bbox=(57, 71, 120, 101), gloss=True)
    g.xf = None


def key_shape():
    return None


@sym("1f511", "key: a glossy gold key with a round bow with a hole at the upper left, a long shaft and two teeth at the end, tilted diagonally")
def _(g):
    g.xf = R(-45, 64, 64)
    key = Shape().fill(circle_d(24, 64, 20) + " " + circle_d(24, 64, 8), eo=True)
    key.fill(rr(36, 58, 80, 12, 5)).fill(rr(91, 62, 10, 22, 3)).fill(rr(106, 62, 10, 18, 3))
    P(g, key, "gold", sh=True, bbox=(4, 44, 116, 84), gloss=True)
    HL(g, arc(24, 64, 14.5, 205, 300), 4.6, 0.85)
    HL(g, "M 48 61.5 H 82", 3, 0.8)
    g.xf = None


@sym("1f5dd", "old key: an antique bronze key with a bow of open rings, two gold collars, a long shaft and a notched bit, tilted diagonally")
def _(g):
    g.xf = R(-45, 64, 64)
    P(g, Shape().fill(rr(44, 58.5, 72, 11, 5)).fill(rr(92, 64, 10, 24, 2.5)).fill(rr(106, 64, 11, 19, 2.5)), "wood", sh=True, bbox=(44, 58, 118, 88))
    bow = Shape().ring(29, 46, 11.5, 8.5).ring(15, 64, 11.5, 8.5).ring(29, 82, 11.5, 8.5).ring(34, 64, 11.5, 8.5)
    P(g, bow, "brown", sh=True, bbox=(-1, 30, 50, 98))
    P(g, rr(46, 53, 9, 22, 3.5), "gold", sh=True)
    P(g, rr(59, 56, 6, 16, 3), "gold", sh=False)
    g.xf = None
