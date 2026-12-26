"""Mail (13), writing (8), office (23) and locks (6)."""
import math
from objlib import *
from reg import sym

PAGE = "#A7B2DB"


def round_top(x, y, w, h, r):
    """Rounded at the top, cut square at the bottom."""
    # cubic corners: path_bbox() misreads arc flags, which would shift the part's gradient
    k = round(r * 0.448, 2)
    return (f"M {x} {y + h} V {y + r} C {x} {y + k} {x + k} {y} {x + r} {y} H {x + w - r} "
            f"C {x + w - k} {y} {x + w} {y + k} {x + w} {y + r} V {y + h} Z")


def round_bottom(x, y, w, h, r):
    """Cut square at the top, for paper that ends under a header strip (spec 12.10)."""
    return rpoly([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], [0, 0, r, r])


def lines(g, x0, x1, ys, color=PAGE, w=2.4, op=1.0):
    for y in ys:
        I(g, f"M {x0} {y} H {x1}", color, w=w, op=op)


# ----------------------------------------------------------------- mail
def envelope(g, x=8, y=30, w=112, h=76, ramp="pearl"):
    d = rr(x, y, w, h, 9)
    P(g, d, ramp, hem=True, bbox=(x, y, x + w, y + h), gloss=True)
    I(g, f"M {x - 2} {y + h} L {x + w * 0.37} {y + h * 0.44} M {x + w + 2} {y + h} L {x + w * 0.63} {y + h * 0.44}", mix(PAGE, "#FFFFFF", 0.2), w=2.2, clip=d)
    I(g, f"M {x - 2} {y + 2} L {x + w / 2} {y + h * 0.56} L {x + w + 2} {y + 2}", PAGE, w=3, clip=d)


sym("2709", "envelope: a pearl envelope with a periwinkle hem, a V-shaped flap seam and two lower diagonal folds")(lambda g: envelope(g))


LOCK_STEEL = dict(metal=True, highlight="#DCE4F8", core="#B8C6E8", falloff="#7987B0", deep="#4D5880", bounce="#9CA8FF")


@sym("1f4e7", "e-mail: a pearl envelope with a periwinkle V flap and a blue at-sign badge on its lower right corner")
def _(g):
    envelope(g, 6, 20, 108, 72)
    P(g, circ(98, 92, 22), "blue", sh=True, bbox=(76, 70, 120, 114), gloss=True)
    I(g, Shape().glyphs("@", 98, 92, 24.5, mode="box", grow=0.7), "#FFFFFF")


@sym("1f4e8", "incoming envelope: a tilted pearl envelope flying to the right with three crisp blue-periwinkle horizontal motion lines on the left")
def _(g):
    L(g, "M 9.5 46 H 31.6", 5.5, "blue", sh=False, flat=True)
    L(g, "M 11 64 H 34.1", 5.5, "glass", sh=False, flat=True)
    L(g, "M 15.5 82 H 36.6", 5.5, "blue", sh=False, flat=True)
    g.xf = R(-8, 79, 64)
    envelope(g, 40, 36, 78, 56)
    g.xf = None


@sym("1f4e9", "envelope with arrow: a pearl envelope with a blue circle holding a white arrow pointing down into it at the upper right")
def _(g):
    envelope(g, 6, 34, 106, 70)
    P(g, circ(100, 36, 22), "blue", sh=True, bbox=(78, 14, 122, 58), gloss=True)
    P(g, Shape().stroke("M 100 25 V 40", 6).fill(rpoly([(100, 51), (89, 37.5), (111, 37.5)], 1.5)), "pearl", sh=False)


def tray(g, arrow):
    g.place = T(0, 2.5)
    P(g, "M 8.4 83.6 L 22 58 Q 24 54 28 54 H 100 Q 104 54 106 58 L 119.6 83.6 V 98 H 8.4 Z", "blue", sh=False, flat=True)
    P(g, "M 18 84 L 29 62 Q 30 60 32 60 H 96 Q 98 60 99 62 L 110 84 V 98 H 18 Z", "navy", sh=False, flat=True)
    if arrow == "up":
        pts, rs, ramp = [(64, 6), (88, 34), (74, 34), (74, 100), (54, 100), (54, 34), (40, 34)], [4, 4, 2, 0, 0, 2, 4], "green"
    else:
        pts, rs, ramp = [(64, 88), (88, 60), (74, 60), (74, 8), (54, 8), (54, 60), (40, 60)], [4, 4, 2, 5, 5, 2, 4], "red"
    P(g, rpoly(pts, rs), ramp, sh=True, shadow=RAMPS["navy"]["deep"])
    # the front wall hides the foot of the arrow; the rim runs tangent into its rounded corners
    P(g, "M 8 85 A 3 3 0 0 1 11 82 H 36 Q 40 82 41 86 Q 43 92 48 92 H 80 Q 85 92 87 86 Q 88 82 92 82 H 117 A 3 3 0 0 1 120 85 V 106 Q 120 114 112 114 H 16 Q 8 114 8 106 Z", "blue", sh=True, bbox=(8, 76, 120, 114))


sym("1f4e4", "outbox tray: an open blue letter tray with a dipped front wall and a dark inside, and a big green arrow rising out of it")(lambda g: tray(g, "up"))
sym("1f4e5", "inbox tray: an open blue letter tray with a dipped front wall and a dark inside, and a big red arrow dropping into it")(lambda g: tray(g, "down"))


@sym("1f4e6", "package: a cardboard box in three-quarter view with a pale lit top, a tan front and a darker right side, a brown packing tape strip and a pearl shipping label")
def _(g):
    # front and side run 1.5px under the face drawn next: butted edges let the background through as a hairline
    P(g, poly_d([(12, 48), (15.5, 46.5), (85.5, 46.5), (85.5, 115.2), (84, 116), (12, 116)]), "sand", bbox=(12, 48, 84, 116))
    P(g, poly_d([(84, 48), (84, 46.5), (112.5, 32.25), (116, 32), (116, 100), (84, 116)]), "wood", sh=False, bbox=(84, 34, 116, 116))
    P(g, poly_d([(12, 48), (44, 32), (116, 32), (84, 48)]), "cream", sh=False, bbox=(12, 32, 116, 48))
    P(g, poly_d([(40, 48), (54, 48), (86, 33), (72, 33)]), "wood", sh=False, flat=True)
    P(g, rr(40, 48, 14, 24, 0), "wood", sh=False, flat=True)
    P(g, rr(22, 80, 34, 24, 3), "pearl", hem=True, sh=False)
    lines(g, 27, 51, (88, 96), PAGE, 2)
    g.place = T(0, -10)


MOUTH = "M 22 86 V 60 C 22 44 28 38 35 38 C 42 38 44 46 44 60 V 86 Z"


def mailbox(g, open_, flag_up):
    P(g, rr(60, 82, 12, 36, 3), "wood", sh=True)
    body = "M 22 86 V 60 C 22 42 36 34 54 34 H 100 Q 114 34 114 48 V 86 Z"
    # spec 12.10: behind the open mouth the blue ends 1.5px inside the plum
    P(g, "M 42 86 V 84.5 H 23.5 V 50 L 24.47 48.34 C 29.25 38.5 40.5 34 54 34 H 100 Q 114 34 114 48 V 86 Z" if open_ else body, "blue", bbox=(22, 34, 114, 86), gloss=True)
    I(g, "M 44 80 H 116", "#2D32A6", w=1.6, op=0.4, clip=body)
    if open_:
        P(g, MOUTH, "plum", sh=False, flat=True)
        door = "M 22 85 H 44 L 30 108 Q 20 112 10 104 Z"
        P(g, door, "navy", sh=True)
        I(g, door, "#6B7BE8", w=3, op=0.45, clip=door)
        if flag_up:
            env = rr(7, 54, 34, 22, 2.5)
            P(g, env, "pearl", hem=True, sh=True, shadow=RAMPS["plum"]["deep"], bbox=(7, 54, 41, 76))
            I(g, "M 5 53 L 24 67 L 43 53", PAGE, w=2.0, clip=env)
    else:
        P(g, MOUTH, "blue", sh=False, flat=True)
        I(g, MOUTH, "#2D32A6", w=3.6, clip=MOUTH)
        I(g, Shape().disc(33.5, 52, 2.6), "#FFCF38")
    if flag_up:
        flag, pivot = Shape().fill(rr(98, 8, 7, 34, 2)).fill(rr(100, 8, 21, 13, 3)), (101.5, 38)
    else:
        flag, pivot = Shape().fill(rr(85, 42, 34, 7, 2)).fill(rr(106, 42, 13, 17, 3)), (89, 45.5)
    P(g, flag, "red", sh=True, flat=True)
    I(g, Shape().disc(*pivot, 1.7), "#9A1240")


sym("1f4eb", "closed mailbox with raised flag: a blue arched mailbox on a wooden post with a closed arched door, a gold knob and a red flag standing up")(lambda g: mailbox(g, False, True))
sym("1f4ea", "closed mailbox with lowered flag: a blue arched mailbox on a wooden post with a closed arched door, a gold knob and a red flag folded down")(lambda g: mailbox(g, False, False))
sym("1f4ec", "open mailbox with raised flag: a blue arched mailbox on a post with its door swung open showing a dark inside and a letter, and a red flag standing up")(lambda g: mailbox(g, True, True))
sym("1f4ed", "open mailbox with lowered flag: a blue arched mailbox on a post with its door swung open and empty, and a red flag folded down")(lambda g: mailbox(g, True, False))


@sym("1f4ee", "postbox: a red pillar box with a domed top, a cap joint over the dark mail slot, a gold band, a collection door with a pearl notice plate and a base plinth")
def _(g):
    P(g, rr(26, 104, 76, 14, 4), "red", sh=True)
    drum = "M 30 104 V 40 C 30 6 98 6 98 40 V 104 Z"
    P(g, drum, "red", bbox=(30, 10, 98, 104), gloss=True)
    I(g, "M 28 33 Q 64 39 100 33", "#9A1240", w=1.8, op=0.4, clip=drum)
    I(g, "M 38 70 V 106 M 90 70 V 106", "#7A0F38", w=1.8, op=0.45, clip=drum)
    P(g, rr(40, 44, 48, 9, 4.5), "plum", sh=False, flat=True)
    P(g, rr(30, 64, 68, 8, 0), "gold", sh=False, flat=True)
    P(g, rr(44, 82, 40, 14, 4), "pearl", hem=True, sh=False)
    I(g, "M 50 89 H 78", PAGE, w=2.2)


@sym("1f5f3", "ballot box with ballot: a blue box seen from slightly above, with a dark slit in its paler lid, a small steel lock on the front and a pearl ballot with a green check mark going into the slit")
def _(g):
    P(g, rpoly([(26.5, 42), (101.5, 42), (115.6, 65.5), (112, 70), (16, 70), (12.4, 65.5)], [4, 4, 0, 0, 0, 0]), dict(highlight="#A8DEFF", core="#7CC6FF", falloff="#4FA4FA", deep="#1D4BB8", bounce="#9CA8FF"), sh=True)
    I(g, rr(29, 49.5, 70, 8, 4), "#14164F")
    # cut off inside the slit, whose front edge stays visible below
    P(g, rr(35, 8, 58, 60, 4), "pearl", hem=True, sh=False, clip=rr(20, 2, 90, 52.5, 0), bbox=(35, 8, 93, 66))
    I(g, "M 48 31 L 58 41 L 79 17", "#3BD466", w=6)
    P(g, "M 12 67 A 3 3 0 0 1 15 64 H 113 A 3 3 0 0 1 116 67 V 106 Q 116 116 106 116 H 22 Q 12 116 12 106 Z", "blue", sh=True, gloss=True)
    P(g, rr(57, 72, 14, 17, 4), "steel", sh=True)
    I(g, Shape().disc(64, 78.6, 2.3).fill(rr(63, 78.6, 2, 6, 1)), INKC)


# ----------------------------------------------------------------- writing
def pencil_body(g, shadow="auto"):
    P(g, rr(54, 6, 20, 16, 6), "pink", sh=True, shadow=shadow)
    ferrule = rr(52, 20, 24, 12, 2)
    P(g, ferrule, "steel", sh=True, shadow=shadow)
    I(g, "M 50 24 H 78 M 50 28 H 78", "#5C678F", w=1.4, op=0.7, clip=ferrule)
    P(g, poly_d([(54, 93), (74, 93), (64, 122)]), "sand", sh=True, shadow=shadow)
    I(g, poly_d([(59.8, 110), (68.2, 110), (64, 122)]), "#43283D")
    # sharpening leaves one scallop of paint per facet
    P(g, "M 54 30 H 74 V 94 Q 71 96.6 68 94 Q 64 97.4 60 94 Q 57 96.6 54 94 Z", "yellow", sh=True, shadow=shadow, bbox=(54, 30, 74, 94))
    I(g, "M 60 32 V 94 M 68 32 V 94", "#E38D1E", w=1.6, op=0.55)


def pencil(g):
    g.xf = mm(R(45, 64, 64), S(0.92, 0.92, 64, 64))
    pencil_body(g)
    g.xf = None
    g.place = (1.38, 0, 0, 1.38, 64 - 1.38 * 66, 64 - 1.38 * 62)


sym("270f", "pencil: a yellow hexagonal pencil with a pink eraser, a grooved steel ferrule, a scalloped paint edge, a sharpened wood cone and a graphite tip, pointing down and to the left")(pencil)


@sym("2712", "black nib: a gold pen nib with a centre slit and a round breather hole on a black plum holder, pointing down and to the left")
def _(g):
    g.place = (1.25, 0, 0, 1.25, 64 - 1.25 * 69, 64 - 1.25 * 59)
    g.xf = R(45, 64, 64)
    holder = rr(52, 4, 24, 46, 6)
    P(g, holder, "plum", sh=True, gloss=True)
    dark_rim(g, holder, op=0.5)
    nib = "M 50 48 H 78 L 76 66 C 72 90 66 104 64 118 C 62 104 56 90 52 66 Z"
    P(g, nib, "gold", sh=True, bbox=(50, 48, 78, 118), gloss=True)
    I(g, "M 64 74 V 120", "#A64E29", w=2.2, clip=nib)
    P(g, circ(64, 72, 4.6), "plum", sh=False, flat=True)
    P(g, rr(50, 46, 28, 6, 3), "steel", sh=False)
    g.xf = None


@sym("1f58b", "fountain pen: a blue barrel with an end cap seam, a gold ring, a pearl grip section and a gold nib with a slit and hole, pointing down and to the left")
def _(g):
    g.place = (1.25, 0, 0, 1.25, 64 - 1.25 * 68, 64 - 1.25 * 60)
    g.xf = R(45, 64, 64)
    barrel = round_top(52, 4, 24, 56, 8)
    P(g, barrel, "blue", sh=True, gloss=True, bbox=(52, 4, 76, 60))
    I(g, "M 50 15 H 78", "#2D32A6", w=1.4, op=0.45, clip=barrel)
    nib = "M 55 75 H 73 C 72 92 68 104 64 118 C 60 104 56 92 55 75 Z"
    P(g, nib, "gold", sh=True, bbox=(54, 78, 74, 118), gloss=True)
    I(g, "M 64 88 V 120", "#A64E29", w=1.8, clip=nib)
    P(g, "M 54 60 H 74 V 76 Q 74 78 72 78 H 56 Q 54 78 54 76 Z", "pearl", hem=True, sh=True, shadow=RAMPS["gold"]["deep"])
    P(g, rr(50, 56, 28, 8, 3), "gold", sh=False)
    P(g, circ(64, 88, 3), "plum", sh=False, flat=True)
    g.xf = None


@sym("1f58a", "pen: a ballpoint pen with a blue barrel, a steel clip, a grooved pearl grip and a steel tip, pointing down and to the left")
def _(g):
    g.place = (1.29, 0, 0, 1.29, 64 - 1.29 * 66, 64 - 1.29 * 61.5)
    g.xf = R(45, 64, 64)
    P(g, round_top(54, 6, 20, 74, 8), "blue", sh=True, gloss=True, bbox=(54, 6, 74, 80))
    P(g, rr(72, 12, 4, 34, 2), "steel", sh=False)
    P(g, poly_d([(56, 88), (72, 88), (64, 116)]), "steel", sh=True)
    grip = "M 54 78 H 74 V 87 Q 74 90 71 90 H 57 Q 54 90 54 87 Z"
    P(g, grip, "pearl", hem=True, sh=True, shadow=RAMPS["blue"]["deep"])
    I(g, "M 52 82 H 76 M 52 86 H 76", PAGE, w=1.3, op=0.9, clip=grip)
    P(g, circ(64, 116, 2.4), "plum", sh=False, flat=True)
    g.xf = None


@sym("1f58c", "paintbrush: a long red-brown handle, a grooved steel ferrule and a pointed pearl bristle head dipped in blue paint, pointing down and to the left")
def _(g):
    g.place = (1.22, 0, 0, 1.22, 64 - 1.22 * 66, 64 - 1.22 * 62)
    g.xf = R(45, 64, 64)
    P(g, "M 56.4 7 Q 56.5 4 59.5 4 H 68.5 Q 71.5 4 71.6 7 L 74 62 H 54 Z", "red", sh=True, gloss=True)
    head = "M 54 78 H 74 C 74 100 70 112 64 124 C 58 112 54 100 54 78 Z"
    # spec 12.10: the bristles end 1.5px under the paint
    P(g, "M 54 78 H 74 C 74 87.24 73.29 94.72 72.03 101.17 Q 64 97.5 55.97 101.17 C 54.71 94.72 54 87.24 54 78 Z", "pearl", hem=True, sh=True, bbox=(54, 78, 74, 124))
    I(g, "M 60 78 Q 59.6 92 61.5 104 M 68 78 Q 68.4 92 66.5 104", PAGE, w=1.1, op=0.7)
    P(g, "M 50 99 Q 64 91 78 99 V 126 H 50 Z", "blue", sh=False, clip=head, bbox=(55, 94, 73, 124))
    ferrule = rr(54, 58, 20, 22, 3)
    P(g, ferrule, "steel", sh=True)
    I(g, "M 52 66 H 76 M 52 72 H 76", "#5C678F", w=1.4, op=0.7, clip=ferrule)
    g.xf = None


@sym("1f58d", "crayon: a thick red wax crayon in a pale red paper sleeve with a dark ring near each end, a flat butt and a stepped cone with a blunt tip, pointing down and to the left")
def _(g):
    g.place = mm(T(-3.2, 2.9), S(1.03, 1.03, 64, 64))
    g.xf = R(45, 64, 64)
    P(g, rr(52, -6, 24, 20, 3), "red", sh=True)
    P(g, "M 52 92 H 76 L 69.6 128 Q 69 132 65.5 132 H 62.5 Q 59 132 58.4 128 Z", "red", sh=True)
    sleeve = rr(49, 4, 30, 90, 3)
    P(g, sleeve, dict(highlight="#FFC9C2", core="#FF9A92", falloff="#F4606A", deep="#A3163F", bounce="#FF9FB8"), sh=True)
    I(g, "M 40 14 H 90 M 40 80 H 90", "#A3163F", w=5, clip=sleeve)
    g.xf = None


@sym("1f4dd", "memo: a pearl notepad page with an orange binding strip and ruled text lines, and a yellow pencil resting diagonally across the lower right with a pink eraser")
def _(g):
    P(g, round_bottom(14, 23, 86, 95, 8), "pearl", hem=True, bbox=(14, 10, 100, 118))
    P(g, round_top(14, 10, 86, 16, 8), "orange", sh=False, flat=True)
    lines(g, 26, 88, (42, 56, 70, 84, 98))
    g.xf = mm(T(26, 18), mm(R(45, 64, 64), S(0.62, 0.62, 64, 64)))
    pencil_body(g, PAPER_SHADE)
    g.xf = None


@sym("1fa8c", "eraser: a pink rubber block in unified three-quarter perspective tucked halfway into a matching sky-blue and pearl paper sleeve")
def _(g):
    # Unified 3/4 oblique projection: axis=(+68,-39), width=(+32,+20), height=(0,+22)
    # Pink rubber tip (lower-left exposed third)
    rubber = poly_d([(14, 68), (42, 52), (74, 72), (46, 88)])
    P(g, rubber, "rose", sh=True, bbox=(14, 52, 74, 88), gloss=True)
    P(g, poly_d([(14, 68), (46, 88), (46, 110), (14, 90)]), "pink", sh=False, bbox=(14, 68, 46, 110))
    P(g, poly_d([(46, 88), (74, 72), (74, 94), (46, 110)]), "rose", sh=False, bbox=(46, 72, 74, 110))
    # Subtle dark lip where pink rubber enters the open paper sleeve
    I(g, "M 41 52 L 73 72 L 73 94", "#54222D", w=2.2, op=0.45, clip=rubber)
    # Sky-blue & alabaster paper sleeve wrapping cleanly at the exact same 3/4 angle
    top_sl = poly_d([(39, 51), (82, 26), (115, 47), (72, 72)])
    side_sl = poly_d([(72, 72), (115, 47), (115, 71), (72, 96)])
    P(g, top_sl, "glass", sh=True, bbox=(39, 26, 115, 72), gloss=True)
    P(g, side_sl, "blue", sh=False, bbox=(72, 47, 115, 96))
    # Matching pearl stripe band wrapping seamlessly across BOTH top and side faces of sleeve
    P(g, poly_d([(56, 41), (68, 34), (101, 55), (89, 62)]), "pearl", sh=False, flat=True, clip=top_sl)
    P(g, poly_d([(89, 62), (101, 55), (101, 79), (89, 86)]), "storm", sh=False, flat=True, clip=side_sl)


# ----------------------------------------------------------------- office
@sym("1f4bc", "briefcase: a brown leather briefcase with a dark carry handle, a welt seam along the edge, a lighter centre band and two gold clasps")
def _(g):
    L(g, "M 44 38 V 22 Q 44 14 52 14 H 76 Q 84 14 84 22 V 38", 8, "slate", sh=True, flat=True)
    P(g, rr(8, 36, 112, 78, 12), "brown", gloss=True)
    I(g, rr(13, 41, 102, 68, 8), "#5E2A2A", w=1.5, op=0.35)
    P(g, rr(8, 62, 112, 8, 0), "wood", sh=False, flat=True)
    for x in (44, 84):   # under the handle's feet
        clasp = rr(x - 7, 58, 14, 18, 4)
        P(g, clasp, "gold", sh=True)
        I(g, f"M {x - 9} 69 H {x + 9}", "#A64E29", w=1.8, op=0.8, clip=clasp)


def folder(g, open_, back="gold", front="yellow"):
    if open_:
        P(g, "M 10 24 Q 10 16 18 16 H 46 L 56 26 H 102 Q 110 26 110 34 V 100 Q 110 110 100 110 H 18 Q 10 110 10 100 Z", back, bbox=(10, 16, 110, 110), sh=True, shine=False)
        P(g, rr(20, 36, 80, 60, 4), "pearl", hem=True, sh=True, shadow=RAMPS[back]["deep"])
        lines(g, 30, 90, (47, 57), w=2.6)
        P(g, rpoly([(30, 66), (124, 66), (104, 110), (10, 110)], [7, 7, 8, 8]), front, bbox=(8, 66, 124, 110), gloss=True, sh=True)
    else:
        # spec 12.10: the front hides the lower part of the back, which ends under it
        P(g, "M 10 28 Q 10 20 18 20 H 46 L 56 30 H 110 Q 118 30 118 38 V 53.5 H 10 Z", back, bbox=(10, 20, 118, 108), sh=True, shine=False)
        P(g, rr(10, 42, 108, 66, 8), front, bbox=(10, 40, 118, 108), gloss=True, sh=True)


sym("1f4c1", "file folder: a closed golden-yellow manila folder with a raised back tab and a lighter front panel")(lambda g: folder(g, False))
sym("1f4c2", "open file folder: a golden-yellow manila folder with its front panel folded far down and forward, showing a ruled pearl sheet inside")(lambda g: folder(g, True))


@sym("1f5c2", "card index dividers: a pearl card file with three coloured tabs, blue, red and yellow, staggered along the top")
def _(g):
    for x, c in ((21, "blue"), (50, "red"), (79, "yellow")):
        P(g, round_top(x, 22, 28, 24, 6), c, sh=True, flat=True, bbox=(x, 22, x + 28, 41))
    P(g, rr(14, 40, 100, 74, 8), "pearl", hem=True, sh=True)
    lines(g, 26, 102, (62, 78, 94))


def binder_ring(g, x, y0, y1, w, hole="#A3163F"):
    I(g, Shape().disc(x, y1 - w / 2 + 0.6, w / 2 + 0.9), hole)
    L(g, f"M {x} {y0 + w / 2} V {y1 - w / 2}", w, "steel", sh=False)


def cal(g, num, spiral=False, tear=False):
    # spec 12.10: the paper starts under the red header, not at its outline
    if tear:
        # Subtle under-page visible behind the curled bottom-right corner
        P(g, round_bottom(12, 41, 104, 73, 10), "storm", hem=True, bbox=(12, 16, 116, 114))
        # Main front sheet with cut bottom-right corner where page curls up
        sheet = "M 12 41 H 116 V 86 L 88 114 H 22 Q 12 114 12 104 Z"
        P(g, sheet, "pearl", hem=True, shadow=PAPER_SHADE, bbox=(12, 16, 116, 114), gloss=True)
    else:
        P(g, round_bottom(12, 40, 104, 74, 10), "pearl", hem=True, bbox=(12, 16, 116, 114), gloss=True)
    P(g, "M 12 26 Q 12 16 22 16 H 106 Q 116 16 116 26 V 44 H 12 Z", "red", sh=False, flat=True)
    for x in (34, 94):
        binder_ring(g, x, 8, 28, 8)
    I(g, Shape().glyphs(num, 64, 76, 28.5, grow=2), INKC, op=0.9)
    if tear:
        # Dotted perforation under header + curled bottom-right page corner flap
        for i in range(14):
            x = 16.75 + i * 7
            I(g, f"M {x} 46.6 H {x + 3.5}", "#A7B2DB", w=1.6, op=0.8)
        P(g, "M 88 114 L 88 94 Q 88 86 96 86 L 116 86 Z", "storm", hem=True, sh=True)


sym("1f4c5", "calendar: a pearl page with a red header band, two steel binder rings and a bold plum day number 17")(lambda g: cal(g, "17"))
sym("1f4c6", "tear-off calendar: a pearl page with a red header band, two steel binder rings, a bold plum day number 31, a perforated tear line and a curled lower corner")(lambda g: cal(g, "31", tear=True))


@sym("1f5d2", "spiral notepad: a pearl notepad with a row of steel spiral rings along the top, each through its own hole, and ruled lines")
def _(g):
    P(g, rr(20, 16, 88, 100, 8), "pearl", hem=True, bbox=(20, 16, 108, 116))
    lines(g, 30, 98, (46, 60, 74, 88, 102))
    for x in range(31, 98, 11):
        binder_ring(g, x, 7.5, 28.5, 5, "#5C678F")


@sym("1f5d3", "spiral calendar: a pearl calendar page with steel spiral rings along the top, a red header band and a grid of small day squares")
def _(g):
    P(g, round_bottom(12, 40, 104, 74, 10), "pearl", hem=True, bbox=(12, 16, 116, 114), gloss=True)
    P(g, "M 12 26 Q 12 16 22 16 H 106 Q 116 16 116 26 V 42 H 12 Z", "red", sh=False, flat=True)
    for x in range(22, 112, 12):
        binder_ring(g, x, 5.5, 26.5, 5)
    days = Shape()
    for r_ in range(3):
        for c in range(5):
            if (r_, c) != (1, 3):
                days.fill(rr(22 + c * 18, 52 + r_ * 20, 12, 12, 3))
    I(g, days, "#A7B2DB", op=0.85)
    P(g, rr(76, 72, 12, 12, 3), "red", sh=False, flat=True)


@sym("1f4c7", "card index: a rotary card file seen from the front, a dark stand with a red turning knob at each end holding a ruled pearl card and two more cards behind it, with blue, yellow and red tabs")
def _(g):
    g.place = mm(T(0, 1.4), S(0.97, 0.97, 64, 64))
    L(g, "M 14 90 H 114", 7, "steel", sh=False)
    for x, y, w, ramp, tab in ((26, 22, 76, "blue", 30), (22, 36, 84, "yellow", 74), (18, 50, 92, "red", 26)):
        P(g, round_top(tab, y - 13, 28, 18, 5), ramp, sh=True, shadow=PAPER_SHADE, flat=True)
        P(g, rr(x, y, w, 50, 5), "pearl", hem=True, sh=True, shadow=PAPER_SHADE)
    lines(g, 28, 100, (64, 76), w=3.2)
    stand = "M 14 90 H 114 V 106 Q 114 116 104 116 H 24 Q 14 116 14 106 Z"
    P(g, stand, "slate", sh=True)
    dark_rim(g, stand, op=0.5, k=(1.8, 2.1))
    for x in (6, 111):
        P(g, rr(x, 86, 11, 22, 4), "red", sh=True)


def chart_card(g):
    P(g, rr(8, 16, 112, 96, 10), "pearl", hem=True, bbox=(8, 16, 120, 112))
    for y in (40, 62, 84):
        I(g, f"M 18 {y} H 110", PAGE, w=1.6, op=0.8)


@sym("1f4c8", "chart increasing: a pearl card with a thick green line rising to the upper right and ending in an arrow head")
def _(g):
    chart_card(g)
    P(g, Shape().stroke("M 20 92 L 46 62 L 64 76 L 97 38.5", 8).fill(rpoly([(108, 26), (86, 28), (104, 48)], 3)), "green", sh=True, shadow=PAPER_SHADE, flat=True)


@sym("1f4c9", "chart decreasing: a pearl card with a thick red line sloping down to the lower right and ending in an arrow head")
def _(g):
    chart_card(g)
    P(g, Shape().stroke("M 20 36 L 46 62 L 64 50 L 97 87", 8).fill(rpoly([(108, 100), (86, 98), (104, 78)], 3)), "red", sh=True, shadow=PAPER_SHADE, flat=True)


@sym("1f4ca", "bar chart: a pearl card with four vertical bars of different heights in blue, green, orange and red on a baseline")
def _(g):
    chart_card(g)
    for i, (h, c) in enumerate(((30, "blue"), (52, "green"), (40, "orange"), (66, "red"))):
        x, y = 21 + i * 23, 100 - h
        P(g, round_top(x, y, 17, h + 1, 4), c, sh=True, shadow=PAPER_SHADE)
    I(g, "M 14 102 H 114", "#5C678F", w=2.4)


@sym("1f4cb", "clipboard: a wooden board with a steel clip at the top holding a pearl sheet with green check marks and ruled lines")
def _(g):
    P(g, rr(18, 12, 92, 106, 10), "wood", bbox=(18, 12, 110, 118), gloss=True)
    P(g, rr(28, 26, 72, 86, 5), "pearl", hem=True, sh=False)
    for y in (48, 69, 90):
        I(g, f"M 36 {y} L 40 {y + 4} L 48 {y - 6}", "#3BD466", w=3.4)
        I(g, f"M 56 {y} H 92", PAGE, w=2.6)
    P(g, rr(44, 6, 40, 20, 6), "steel", sh=True)
    P(g, rr(54, 12, 20, 6, 3), "slate", sh=False, flat=True)


@sym("1f4cc", "pushpin: a red pin with a tapered body between a flat cap and a wide collar, and a pointed steel needle, tilted to the right")
def _(g):
    g.xf = R(35, 64, 64)
    P(g, "M 60.6 62 H 67.4 L 65.1 121 Q 64 123 62.9 121 Z", "steel", sh=True, bbox=(61.5, 63, 66.5, 122.5))
    P(g, rr(36, 58, 56, 12, 6), "red", sh=True)
    P(g, "M 44 58 L 50 20 H 78 L 84 58 Z", "red", sh=True, bbox=(44, 20, 84, 58), gloss=True)
    P(g, rr(42, 12, 44, 12, 6), "red", sh=True, gloss=True)
    g.xf = None


@sym("1f4cd", "round pushpin: a red spherical round-head pushpin on a diagonal silver metal needle pointing down-left")
def _(g):
    # Diagonal tapered silver metal pin needle pointing down-left
    P(g, "M 55.6 58 L 68.8 68.8 L 22 115 Q 19.4 116.6 20.2 113.6 Z", "steel", hem=True, sh=True, bbox=(20, 58, 70, 116), gloss=True)
    HL(g, "M 55 66 L 29 104", 2.2, 0.7)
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


@sym("1f4cf", "straight ruler: a yellow wooden ruler tilted diagonally with evenly spaced plum tick marks and numerals along one edge and a bevel along the other")
def _(g):
    g.xf = R(-35, 64, 64)
    body = rr(2, 42, 124, 44, 6)
    P(g, body, "yellow", sh=True, gloss=True)
    I(g, "M 0 80 H 128", "#E38D1E", w=1.6, op=0.55, clip=body)
    for i, x in enumerate(range(12, 122, 8)):
        I(g, f"M {x} 40 V {58 if i % 5 == 0 else 51}", "#54222D", w=2.2 if i % 5 == 0 else 1.6, clip=body)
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


@sym("2702", "scissors: two steel blades with ground edges crossing at a slotted gold screw and opening upward, with two red rounded finger loops at the bottom")
def _(g):
    for sgn in (-1, 1):
        L(g, f"M 64 64 L {64 - sgn * 17} 84", 8, "steel", sh=True)
    for sgn in (1, -1):
        g.xf = mm(S(sgn, 1, 64, 64), R(20, 64, 64))
        blade = "M 57 66 V 14 Q 57 3 62 5 C 69 12 71 24 71 38 V 66 Q 70 71 64 71 Q 58 71 57 66 Z"
        P(g, blade, "steel", sh=True, bbox=(50, 4, 78, 71))
        I(g, "M 61.5 2 V 66", "#5C678F", w=1.5, op=0.45, clip=blade)
    g.xf = None
    for sgn in (-1, 1):
        L(g, circle_d(64 - sgn * 24, 100, 14), 8, "red", sh=True, bbox=(20, 82, 108, 120), flat=False)
    screw = circ(64, 64, 6)
    P(g, screw, "gold", sh=False)
    I(g, "M 58 68 L 70 60", "#A64E29", w=1.8, op=0.85, clip=screw)


@sym("1f5c3", "card file box: a wide blue box with a pearl label window and handle, three cards with coloured edges peeking out of the open top")
def _(g):
    for i, c in enumerate(("red", "yellow", "green")):
        P(g, rr(16 + i * 6, 14 + i * 4, 84, 40, 4), "pearl", hem=True, sh=True)
        P(g, rr(20 + i * 6, 14 + i * 4, 22, 8, 3), c, sh=False, flat=True)
    P(g, rr(10, 46, 108, 68, 10), "blue", gloss=True)
    P(g, rr(40, 62, 48, 18, 5), "pearl", hem=True, sh=False)
    I(g, "M 48 71 H 80", PAGE, w=2.6)
    P(g, rr(52, 90, 24, 8, 4), "steel", sh=True)


@sym("1f5c4", "file cabinet: a blue-grey metal cabinet with three drawers, each with a lined pearl label and a steel handle")
def _(g):
    P(g, rr(22, 8, 84, 110, 8), "storm", hem=True, bbox=(22, 8, 106, 118), gloss=True)
    for y in (13, 48, 83):
        P(g, rr(28, y, 72, 30, 5), "blue", sh=False, gloss=False)
        P(g, rr(46, y + 8, 36, 10, 3), "pearl", sh=False, hem=True)
        I(g, f"M 52 {y + 13} H 76", PAGE, w=2)
        P(g, rr(52, y + 22, 24, 5, 2.5), "steel", sh=True)


@sym("1f5d1", "wastebasket: a steel bin tapering to the bottom with a flat rim, vertical grooves, and a crumpled pearl paper ball sticking out of the top")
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
    for x in (42, 53, 64, 75, 86):
        I(g, f"M {x} 52 L {64 + (x - 64) * 0.86} 112", "#5C678F", w=3, op=0.55)


# ----------------------------------------------------------------- locks
def padlock(g, ramp="gold", open_=False, dy=0):
    if open_:
        L(g, "M 40 58 V 40 Q 40 12 64 12 Q 88 12 88 40 V 41", 10, LOCK_STEEL, hem=True, sh=True, flat=False)
    else:
        L(g, "M 40 58 V 40 Q 40 12 64 12 Q 88 12 88 40 V 58", 10, LOCK_STEEL, hem=True, sh=True, flat=False)
    P(g, rr(18, 54, 92, 66, 14), ramp, bbox=(18, 54, 110, 120), gloss=True)
    I(g, rr(24, 60, 80, 54, 9), "#A64E29", w=1.6, op=0.35)
    P(g, circ(64, 80, 8), "plum", sh=False, flat=True)
    P(g, rr(60, 84, 8, 20, 3), "plum", sh=False, flat=True)


sym("1f512", "a gold padlock with a pressed edge line, a brushed-steel shackle closed over it and a dark keyhole")(lambda g: padlock(g))
sym("1f513", "a gold padlock with a pressed edge line, a brushed-steel shackle swung open on one side and a dark keyhole")(lambda g: padlock(g, open_=True))


@sym("1f50f", "locked with pen: a gold padlock with a brushed-steel shackle and a dark fountain pen with a steel nib resting naturally across its lower right")
def _(g):
    g.xf = mm(T(-10, 4), S(0.84, 0.84, 64, 64))
    padlock(g)
    g.xf = None
    g.xf = R(34, 92, 74)
    holder = rr(84, 28, 16, 46, 6)
    P(g, holder, "plum", sh=True, gloss=True)
    dark_rim(g, holder, op=0.5, k=(2, 2.4))
    nib = "M 83 76 H 101 C 99 90 95 101 92 113 C 89 101 85 90 83 76 Z"
    P(g, nib, LOCK_STEEL, hem=True, sh=True, bbox=(83, 76, 101, 113), gloss=True)
    I(g, "M 92 90 V 115", "#4D5880", w=1.8, clip=nib)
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


@sym("1f5dd", "old key: an antique bronze key with a trefoil bow of three open rings, two gold collars, a long shaft and a notched bit, tilted diagonally")
def _(g):
    g.xf = R(-45, 64, 64)
    P(g, Shape().fill(rr(44, 58.5, 72, 11, 5)).fill(rr(92, 64, 10, 24, 2.5)).fill(rr(105, 61.3, 11, 21.7, 2.5)), "wood", sh=True, bbox=(44, 58, 118, 88))
    bow = Shape().ring(31, 46.5, 11.5, 8.5).ring(15, 64, 11.5, 8.5).ring(31, 81.5, 11.5, 8.5).disc(34, 64, 9.5).fill(rr(36, 58.5, 14, 11, 0))
    P(g, bow, "brown", sh=True, bbox=(-1, 30, 50, 98))
    P(g, rr(46, 53, 9, 22, 3.5), "gold", sh=True)
    P(g, rr(59, 56, 6, 16, 3), "gold", sh=False)
    g.xf = None
