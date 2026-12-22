"""Household (25) and other objects (9)."""
import math
from objlib import *
from reg import sym

PAGE = "#A7B2DB"


@sym("1f6aa", "door: a wooden door with four raised panels, a gold round handle and keyhole, set in a pearl frame with steel hinges")
def _(g):
    P(g, rr(22, 6, 84, 114, 6), "pearl", hem=True, sh=True)
    P(g, rr(30, 12, 68, 106, 4), "wood", bbox=(30, 12, 98, 118), gloss=True)
    for x, y in ((38, 20), (68, 20), (38, 68), (68, 68)):
        P(g, rr(x, y, 24, 40 if y == 20 else 40, 4), "sand", sh=False, flat=False)
    P(g, circ(88, 70, 6), "gold", sh=True)
    for y in (24, 94):
        P(g, rr(26, y, 6, 14, 2), "steel", sh=False)


@sym("1f6d7", "elevator: two steel sliding doors with a centre gap, a call panel with red up and green down arrow buttons above and a floor indicator")
def _(g):
    P(g, rr(16, 8, 96, 112, 8), "slate", sh=True, gloss=True)
    P(g, rr(26, 16, 76, 14, 4), "plum", sh=False, flat=True)
    I(g, Shape().glyphs("12", 64, 23, 8, grow=0.4), "#FF4545")
    P(g, rr(26, 36, 37, 76, 3), "steel", sh=False, gloss=True)
    P(g, rr(65, 36, 37, 76, 3), "steel", sh=False, gloss=True)
    I(g, "M 40 60 L 46 52 L 52 60", "#E53650", w=3)
    I(g, "M 76 52 L 82 60 L 88 52", "#3BD466", w=3)


@sym("1fa9e", "mirror: a standing round mirror with a gold frame, a sky-glass surface with a diagonal sheen and two gold legs anchored into the frame")
def _(g):
    P(g, rr(36, 86, 10, 30, 3.5), "gold", sh=True)
    P(g, rr(82, 86, 10, 30, 3.5), "gold", sh=True)
    P(g, ell(64, 58, 42, 50), "gold", bbox=(22, 8, 106, 108), gloss=True)
    P(g, ell(64, 58, 34, 42), "glass", sh=False, crown=0.8)
    P(g, poly_d([(40, 74), (56, 26), (68, 26), (52, 74)]), "pearl", sh=False, clip=ell(64, 58, 34, 42), flat=True)
    HL(g, "M 38 50 C 40 38 46 28 56 22", 4, 0.8)


@sym("1fa9f", "window: a pearl window frame with four sky-glass panes showing a pale cloud, a wide sill, and a pair of pink curtain tiebacks")
def _(g):
    P(g, rr(18, 106, 92, 10, 4), "pearl", hem=True, sh=True)
    P(g, rr(24, 10, 80, 98, 6), "pearl", hem=True, bbox=(24, 10, 104, 108))
    for x, y in ((30, 16), (66, 16), (30, 62), (66, 62)):
        P(g, rr(x, y, 32, 40 if y == 16 else 42, 3), "glass", sh=False, crown=0.5)
    P(g, Shape().disc(46, 40, 7).disc(56, 42, 6).fill(rr(40, 40, 22, 8, 4)), "pearl", sh=False, hem=False)
    HL(g, "M 34 24 H 52", 3, 0.7)


@sym("1f6cf", "bed: a wooden bed in side view with a tall headboard at the left, a pearl mattress, a blue blanket folded over and a pink pillow")
def _(g):
    P(g, rr(8, 34, 14, 78, 5), "wood", sh=True, gloss=True)
    P(g, rr(108, 66, 12, 46, 4), "wood", sh=True)
    P(g, rr(14, 72, 104, 18, 5), "wood", sh=True)
    P(g, rr(20, 54, 94, 24, 8), "pearl", hem=True, sh=True)
    P(g, "M 44 56 H 112 Q 118 56 118 62 V 80 H 44 Z", "blue", sh=True, bbox=(44, 56, 118, 80), gloss=True)
    P(g, rr(22, 46, 28, 18, 8), "pink", sh=True, gloss=True)
    P(g, rr(14, 88, 8, 24, 3), "wood", sh=False)


@sym("1f6cb", "couch and lamp: a purple sofa with armrests, a solid base apron, wooden legs and two snug seat cushions beside a standing lamp with a gold pole and warm yellow shade")
def _(g):
    P(g, rr(108, 42, 5, 72, 2), "gold", sh=True)
    P(g, "M 98 46 L 105 18 H 115 L 122 46 Z", "yellow", sh=True, gloss=True)
    P(g, rr(100, 112, 22, 6, 3), "gold", sh=True)
    P(g, rr(16, 100, 7, 12, 2.5), "wood", sh=False)
    P(g, rr(85, 100, 7, 12, 2.5), "wood", sh=False)
    P(g, rr(12, 42, 84, 42, 12), "purple", gloss=True)
    P(g, rr(14, 84, 80, 18, 5), "purple", sh=True)
    P(g, rr(22, 64, 32, 24, 7), "rose", sh=False, flat=False)
    P(g, rr(54, 64, 32, 24, 7), "rose", sh=False, flat=False)
    P(g, rr(6, 58, 18, 44, 9), "purple", sh=True)
    P(g, rr(84, 58, 18, 44, 9), "purple", sh=True)


@sym("1fa91", "chair: a wooden chair with a slatted back supported by twin upright posts, a seat and straight legs")
def _(g):
    for y in (14, 29, 44):
        P(g, rr(30, y, 58, 8, 2.5), "sand", sh=False)
    P(g, rr(26, 8, 10, 56, 4), "wood", sh=True)
    P(g, rr(84, 8, 10, 56, 4), "wood", sh=True)
    P(g, rr(20, 60, 82, 14, 5), "wood", sh=True, gloss=True)
    for x in (26, 86):
        P(g, rr(x, 72, 10, 46, 3), "wood", sh=True)
    P(g, rr(36, 90, 52, 6, 2), "sand", sh=False)


@sym("1f6bd", "toilet: a pearl toilet in side view with a tall tank at the back, a flush handle, a round bowl with a seat and a base")
def _(g):
    P(g, rr(14, 12, 40, 54, 6), "pearl", hem=True, sh=True)
    P(g, rr(8, 8, 52, 10, 5), "pearl", hem=True, sh=False)
    P(g, rr(52, 20, 12, 5, 2), "steel", sh=False)
    P(g, "M 40 62 H 118 C 118 84 104 96 84 98 L 82 112 H 52 L 50 98 C 40 94 38 76 40 62 Z", "pearl", hem=True, bbox=(38, 62, 118, 112), gloss=True)
    P(g, ell(80, 62, 40, 9), "pearl", hem=True, sh=False)
    P(g, ell(80, 62, 30, 5), "glass", sh=False, flat=True)
    P(g, rr(46, 110, 42, 8, 3), "pearl", hem=True, sh=True)


@sym("1faa0", "plunger: a red rubber cup with a rounded rim at the bottom and a long straight wooden handle going up, tilted slightly")
def _(g):
    g.xf = R(14, 64, 64)
    P(g, rr(58, 4, 12, 76, 5), "wood", sh=True)
    P(g, "M 22 112 C 22 82 44 74 64 74 C 84 74 106 82 106 112 Z", "red", bbox=(22, 74, 106, 118), gloss=True)
    P(g, rr(18, 108, 92, 10, 5), "red", sh=True)
    g.xf = None


@sym("1f6bf", "shower: a steel round shower head connected directly to an overhead pipe with fine blue water streams and droplets falling inside its nozzle width")
def _(g):
    L(g, "M 22 118 V 22 Q 22 10 34 10 H 73 Q 85 10 85 22 V 28", 8.5, "steel", hem=True, sh=True)
    P(g, "M 75 24 H 95 L 106 44 H 64 Z", "steel", hem=True, sh=True, gloss=True)
    P(g, ell(85, 44, 21, 5), "slate", sh=False, flat=True)
    for i, x in enumerate((69, 77, 85, 93, 101)):
        L(g, f"M {x} 49 V {82 + (i % 3) * 8}", 3.6, "glass", sh=False, flat=True)
    for x, y in ((69, 97), (77, 105), (85, 113), (93, 97), (101, 105)):
        P(g, drop_d(x, y, 3.6), "glass", sh=False)


@sym("1f6c1", "bathtub: a pearl tub with rolled rim, curved sides and two small gold feet, blue water, a pile of white bubbles and a gold tap anchored into the rim")
def _(g):
    L(g, "M 22 68 V 18 Q 22 12 28 12 H 40 Q 44 12 44 18", 6, "gold", sh=True)
    P(g, rr(17, 60, 10, 8, 3), "gold", sh=False)
    P(g, rr(8, 64, 112, 14, 7), "pearl", hem=True, sh=True)
    P(g, "M 10 70 H 118 C 118 100 100 110 76 110 H 52 C 28 110 10 100 10 70 Z", "pearl", hem=True, bbox=(10, 70, 118, 110), gloss=True)
    P(g, rr(16, 70, 96, 6, 3), "glass", sh=False, flat=True)
    foam = (Shape().disc(44, 62, 11).disc(60, 55, 10).disc(78, 60, 12)
            .disc(95, 62, 8.5).disc(29, 65, 7.5))
    P(g, foam, "pearl", hem=True, sh=False, bbox=(21, 45, 104, 73))
    for x in (30, 96):
        P(g, rr(x, 108, 12, 10, 4), "gold", sh=True)


@sym("1faa4", "mouse trap: a wooden base with a steel spring bar and a snap hammer wire held back over a small yellow piece of cheese")
def _(g):
    P(g, rr(14, 40, 100, 60, 6), "wood", bbox=(14, 40, 114, 100), gloss=True)
    P(g, poly_d([(68, 74), (98, 62), (98, 88)]), "yellow", sh=True)
    for x, y in ((84, 74), (90, 68), (88, 82)):
        I(g, Shape().disc(x, y, 2.2), "#E38D1E")
    L(g, "M 26 54 H 80 V 86 H 26", 5, "steel", sh=True, flat=False)
    L(g, "M 26 70 H 34", 5, "steel", sh=False)
    P(g, circ(26, 70, 6), "steel", sh=False)


@sym("1fa92", "razor: a wide T-headed cartridge shaving razor with silver twin blades, a moisture strip and an ergonomic teal handle, tilted diagonally")
def _(g):
    g.xf = R(38, 64, 64)
    # Ergonomic tapered teal handle with slate grip panel
    P(g, "M 57 42 H 71 L 73 104 Q 73 114 64 114 Q 55 114 55 104 Z", "teal", sh=True, bbox=(55, 42, 73, 114), gloss=True)
    P(g, rr(58, 60, 12, 42, 5.5), "slate", sh=False)
    for y in (69, 78, 87, 96):
        I(g, f"M 60 {y} H 68", "#92A0C4", w=1.6, op=0.65)
    # Silver swivel neck connecting handle solidly into wide razor head
    P(g, rr(59, 34, 10, 12, 3), "storm", hem=True, sh=False)
    # Wide horizontal rounded cartridge razor head with moisture strip and twin silver blades
    P(g, rr(30, 18, 68, 22, 8), "slate", sh=True, bbox=(30, 18, 98, 40), gloss=True)
    P(g, rr(36, 20, 56, 4.2, 2), "glass", sh=False, flat=True)
    P(g, rr(35, 26.5, 58, 4.2, 1.5), "steel", hem=True, sh=False)
    P(g, rr(35, 32.5, 58, 4.2, 1.5), "steel", hem=True, sh=False)
    g.xf = None


@sym("1f9f4", "lotion bottle: a pearl and pink pump bottle with a rounded body, a wide shoulder, a white pump nozzle on top and a plum label band")
def _(g):
    P(g, rr(56, 6, 28, 8, 4), "pearl", hem=True, sh=True)
    P(g, rr(30, 8, 30, 8, 4), "pearl", hem=True, sh=False)
    P(g, rr(64, 12, 12, 16, 3), "pearl", hem=True, sh=True)
    P(g, rr(36, 28, 56, 90, 16), "pink", gloss=True)
    P(g, rr(36, 58, 56, 34, 4), "pearl", hem=True, sh=False)
    I(g, "M 46 70 H 82 M 46 80 H 72", "#DE3885", w=3)
    HL(g, "M 44 40 V 104", 4, 0.5)


@sym("1f9f7", "safety pin: a steel safety pin with a round coil at one end, a separate pin arm above the back arm and a wide clasp cap at the other, tilted diagonally")
def _(g):
    g.xf = R(-38, 64, 64)
    L(g, "M 22 76 H 104", 6.5, "steel", hem=True, sh=True, bbox=(8, 48, 120, 80))
    L(g, "M 22 52 C 46 46 76 50 104 56", 5, "steel", hem=True, sh=True, bbox=(8, 46, 120, 80))
    L(g, circle_d(20, 64, 12), 6.5, "steel", hem=True, sh=True, bbox=(4, 48, 36, 80))
    P(g, "M 96 46 H 108 C 119 46 123 54 123 65 C 123 76 119 84 108 84 H 96 Q 92 84 92 80 V 50 Q 92 46 96 46 Z", "steel", hem=True, sh=True, bbox=(92, 46, 123, 84), gloss=True)
    I(g, "M 100 53 V 77", "#5C678F", w=2.4, op=0.5)
    g.xf = None


@sym("1f9f9", "broom: a long wooden handle with a yellow straw broom head bound by a red band and trimmed bristle ends, tilted diagonally")
def _(g):
    g.xf = R(32, 64, 64)
    P(g, rr(60, 4, 8, 84, 4), "wood", sh=True)
    P(g, "M 38 84 H 90 L 100 122 H 28 Z", "yellow", bbox=(28, 84, 100, 122), gloss=True)
    for x in range(36, 96, 8):
        I(g, f"M {x} 92 L {x - (64 - x) * 0.2} 120", "#E38D1E", w=1.6, op=0.7)
    P(g, rr(34, 80, 60, 10, 4), "red", sh=True)
    g.xf = None


@sym("1f9fa", "basket: a woven wicker basket with a curved double handle, horizontal weave bands and a blue-and-white striped cloth peeking out of the top")
def _(g):
    L(g, "M 22 54 C 22 8 106 8 106 54", 8, "wood", sh=True, flat=False)
    P(g, "M 30 46 C 40 36 54 34 64 36 C 76 34 92 38 98 46 Z", "blue", sh=True)
    P(g, "M 12 52 H 116 L 104 112 Q 102 120 94 120 H 34 Q 26 120 24 112 Z", "sand", bbox=(12, 52, 116, 120), gloss=True)
    for y in (66, 80, 94, 108):
        I(g, f"M 18 {y} H 110", "#A8702E", w=2.4, op=0.7)
    for x in range(30, 100, 14):
        I(g, f"M {x} 54 V 118", "#A8702E", w=1.8, op=0.4)
    P(g, rr(8, 46, 112, 10, 5), "wood", sh=True)


@sym("1f9fb", "roll of paper: a pearl toilet paper roll in three-quarter cylinder perspective with an angled elliptical top face showing the recessed cardboard core and concentric spiral, plus a perforated sheet hanging down")
def _(g):
    # Cylindrical pearl paper body (3/4 upright cylinder)
    cyl = "M 18 30 V 90 C 18 100 34 106 54 106 C 74 106 90 100 90 90 V 30 Z"
    P(g, cyl, "pearl", hem=True, bbox=(18, 18, 90, 106), gloss=True)
    # Soft cylindrical shading along right curve
    P(g, "M 70 30 H 90 V 106 H 70 Z", "storm", sh=False, op=0.45, clip=cyl)
    # Hanging unrolled paper sheet peeling cleanly off the right edge
    sheet = "M 78 36 C 84 42 88 46 88 58 V 114 C 98 118 106 114 112 110 V 50 C 112 36 102 30 90 30 Z"
    P(g, sheet, "pearl", hem=True, sh=True, bbox=(78, 30, 112, 118), gloss=True)
    # Subtle dashed perforation line across hanging sheet
    for x in range(91, 110, 5):
        I(g, f"M {x} 82 H {x + 2.8}", "#A7B2DB", w=1.6, op=0.85, clip=sheet)
    # Angled elliptical top face with recessed cardboard core & subtle concentric spiral
    P(g, ell(54, 30, 36, 13), "storm", hem=True, sh=False, bbox=(18, 17, 90, 43))
    P(g, ell(54, 30, 32, 11), "pearl", sh=False, bbox=(22, 19, 86, 41))
    I(g, Shape().stroke(ell(54, 30, 23, 8), 1.6), "#B8C2DE", op=0.8)
    P(g, ell(54, 30, 13, 5.2), "wood", sh=False)
    P(g, ell(54, 31, 9.5, 3.6), "plum", sh=False, flat=True, op=0.75)


@sym("1faa3", "bucket: a blue bucket tapering to the bottom with two rim bands, a brushed steel wire handle swung over the top and a pearl highlight")
def _(g):
    wire_steel = dict(highlight="#DCE4F8", core="#B8C6E8", falloff="#7987B0", deep="#4D5880", bounce="#9CA8FF")
    L(g, "M 18 44 C 18 6 110 6 110 44", 5.5, wire_steel, hem=True, sh=False, flat=False)
    P(g, "M 14 38 H 114 L 100 112 Q 98 120 90 120 H 38 Q 30 120 28 112 Z", "blue", bbox=(14, 38, 114, 120), gloss=True)
    P(g, ell(64, 38, 50, 8), "navy", sh=False, flat=True)
    P(g, rr(12, 34, 104, 10, 5), "blue", sh=True)
    P(g, rr(22, 86, 84, 6, 3), "navy", sh=False, flat=True)
    HL(g, "M 28 56 L 36 104", 4, 0.5)


@sym("1f9fc", "soap: a pink rectangular bar of soap with rounded corners, an embossed pearl oval and a few glossy white bubbles floating above it")
def _(g):
    P(g, rr(14, 56, 100, 58, 16), "pink", bbox=(14, 56, 114, 114), gloss=True)
    P(g, ell(64, 85, 26, 14), "rose", sh=False)
    I(g, Shape().stroke(ell(64, 85, 26, 14), 2.4), "#FFD4E6", op=0.8)
    for x, y, r_ in ((38, 40, 12), (68, 28, 9), (88, 44, 14), (58, 50, 6), (102, 24, 6)):
        P(g, circ(x, y, r_), "glass", sh=False, crown=0.9, flat=False)
        HL(g, arc(x, y, r_ * 0.62, 200, 250), 2.4, 0.9)


@sym("1fae7", "bubbles: three translucent soap bubbles of different sizes in pale cyan with pink and white glints and bright highlights")
def _(g):
    for x, y, r_ in ((46, 74, 34), (92, 40, 22), (96, 96, 16)):
        P(g, circ(x, y, r_), "glass", sh=True, crown=0.9, bbox=(x - r_, y - r_, x + r_, y + r_))
        soft(g, circ(x + r_ * 0.2, y + r_ * 0.25, r_ * 0.75), "#FFFFFF", 0.35, 3, clip=circle_d(x, y, r_))
        I(g, Shape().ring(x, y, r_ - 1, 1.6), "#FFFFFF", op=0.7)
        HL(g, arc(x, y, r_ * 0.68, 200, 250), 3.4, 0.9)
        I(g, Shape().stroke(arc(x, y, r_ * 0.7, 20, 60), 2.2), "#FF6BA6", op=0.5)


@sym("1faa5", "toothbrush: a smooth rounded teal handle with a thumb grip and a pearl bristle head with blue-tipped bristles, tilted diagonally")
def _(g):
    g.xf = R(-35, 64, 64)
    # Smooth ergonomic rounded handle without shark-fin flare or pinched butt
    handle = "M 12 66 C 12 58 18 54 28 54 H 74 C 84 54 90 52 98 52 H 112 C 118 52 120 56 120 62 C 120 68 116 70 108 70 H 86 C 78 70 74 74 62 74 H 26 C 16 74 12 72 12 66 Z"
    P(g, handle, "teal", sh=True, bbox=(12, 52, 120, 74), gloss=True)
    # Soft pearl thumb grip accent on handle
    P(g, rr(28, 60, 26, 8, 4), "pearl", sh=False, op=0.8)
    # Bristle base & blue-tipped bristles
    P(g, rr(88, 46, 30, 10, 4), "pearl", hem=True, sh=False)
    for i in range(5):
        x = 91 + i * 5.5
        P(g, rr(x, 28, 3.8, 20, 1.8), "blue", sh=False, flat=True)
        P(g, rr(x, 28, 3.8, 7, 1.8), "glass", sh=False, flat=True)
    g.xf = None


@sym("1f9fd", "sponge: a yellow porous sponge block with dark pores and a green rough scouring pad glued on its top")
def _(g):
    P(g, rr(14, 56, 100, 54, 12), "yellow", bbox=(14, 56, 114, 110), gloss=True)
    P(g, rr(14, 36, 100, 26, 10), "green", sh=True, gloss=True)
    for x, y, r_ in ((32, 80, 5), (58, 94, 4), (78, 78, 6), (96, 96, 4), (46, 72, 3), (100, 74, 3)):
        I(g, ell(x, y, r_, r_ * 0.8), "#C98A55", op=0.65)
    for x, y in ((30, 48), (50, 52), (72, 46), (92, 52)):
        I(g, Shape().disc(x, y, 2.4), "#0D696B", op=0.55)


@sym("1f9ef", "fire extinguisher: a red cylinder with a steel valve head, a pressure gauge, a squeeze handle, a dark hose connected to the valve ending in a flared horn nozzle and a pearl label")
def _(g):
    L(g, "M 68 28 C 106 28 112 52 100 74", 6.5, "slate", sh=False, flat=True)
    P(g, rpoly([(94, 70), (106, 70), (114, 96), (86, 96)], 3), "slate", sh=True, bbox=(86, 70, 114, 96))
    P(g, rr(86, 91, 28, 5, 2), "red", sh=False, flat=True)
    P(g, rr(30, 34, 54, 84, 16), "red", bbox=(30, 34, 84, 118), gloss=True)
    P(g, rr(44, 12, 28, 26, 6), "steel", hem=True, sh=True)
    P(g, rr(34, 10, 34, 8, 4), "slate", sh=False, flat=True)
    P(g, rr(58, 18, 28, 6, 3), "slate", sh=False, flat=True)
    P(g, circ(50, 26, 6), "pearl", sh=False)
    P(g, rr(40, 70, 34, 30, 4), "pearl", hem=True, sh=False)
    I(g, "M 46 80 H 68 M 46 90 H 62", PAGE, w=2.4)


@sym("1f6d2", "shopping cart: a steel wire cart basket with a pearl handle, a lower tray and two small red wheels, rolling to the left")
def _(g):
    L(g, "M 6 16 H 24 L 38 78 H 104", 6, "steel", sh=True)
    P(g, "M 26 30 H 118 L 106 72 H 38 Z", "steel", sh=True, bbox=(26, 30, 118, 72), gloss=False)
    for x in range(40, 112, 12):
        I(g, f"M {x} 32 L {x - 4} 70", "#5C678F", w=2, op=0.7)
    for y in (44, 58):
        I(g, f"M 30 {y} H 112", "#5C678F", w=2, op=0.7)
    P(g, rr(6, 10, 22, 8, 4), "red", sh=True)
    P(g, rr(40, 88, 66, 6, 3), "steel", sh=False)
    for x in (46, 96):
        P(g, circ(x, 106, 9), "red", sh=True)
        P(g, circ(x, 106, 3.6), "steel", sh=False)
    L(g, "M 46 78 V 96 M 96 78 V 96", 4, "steel", sh=False)


# ----------------------------------------------------------------- other objects
@sym("1f6ac", "cigarette: a pearl paper cigarette with an orange filter end and a glowing red ash tip, with stroked periwinkle curls of smoke rising from the tip, tilted diagonally")
def _(g):
    smoke_ramp = dict(highlight="#DCE3FA", core="#B4C0EB", falloff="#8A99D1", deep="#5C678F", bounce="#9CA8FF")
    L(g, "M 108 44 C 100 34 114 26 105 14", 4.6, smoke_ramp, hem=True, sh=False)
    L(g, "M 114 42 C 120 34 110 26 116 18", 3.6, smoke_ramp, hem=True, sh=False)
    g.xf = R(-28, 64, 64)
    P(g, rr(10, 68, 38, 14, 4), "orange", sh=True, gloss=True)
    P(g, rr(48, 68, 62, 14, 4), "pearl", hem=True, sh=True, gloss=True)
    P(g, rr(106, 68, 12, 14, 4), "red", sh=False)
    I(g, "M 48 68 V 82", "#E38D1E", w=2.4, op=0.6)
    g.xf = None


@sym("26b0", "coffin: a hexagonal brown wooden coffin with a lighter lid panel, a gold cross on the lid and gold handles along the sides")
def _(g):
    P(g, "M 44 6 H 84 L 116 40 L 98 122 H 30 L 12 40 Z", "brown", bbox=(12, 6, 116, 122), gloss=True)
    P(g, "M 48 16 H 80 L 104 42 L 90 112 H 38 L 24 42 Z", "wood", sh=False, bbox=(24, 16, 104, 112))
    P(g, Shape().fill(rr(61, 36, 6, 54, 2)).fill(rr(50, 48, 28, 6, 2)), "gold", sh=True)
    for x, y in ((16, 54), (112, 54), (22, 88), (106, 88)):
        P(g, circ(x, y, 3.4), "gold", sh=False)


@sym("1faa6", "headstone: a grey-violet rounded gravestone with a carved cross, a few cracks and tufts of green grass at its base")
def _(g):
    P(g, ell(64, 116, 54, 7), "green", sh=True)
    P(g, "M 28 116 V 44 C 28 10 100 10 100 44 V 116 Z", "rock", bbox=(28, 12, 100, 116), gloss=True)
    I(g, Shape().fill(rr(61, 28, 6, 36, 2)) + Shape().fill(rr(50, 38, 28, 6, 2)), "#3C3258", op=0.55)
    I(g, "M 28 74 L 40 80 L 35 88 L 43 94 M 100 56 L 88 64 L 92 72", "#3C3258", w=2.2, op=0.55)
    for x, dx, dy in ((18, -7, -14), (25, -4, -16), (33, -1, -12), (95, 1, -12), (103, 4, -16), (110, 7, -14)):
        I(g, f"M {x} 118 Q {x + dx * 0.4} {118 + dy * 0.6} {x + dx} {118 + dy}", "#3BD466", w=3)


@sym("26b1", "funeral urn: a rounded violet-bronze urn with a pointed lid and finial, two small side handles, a gold band and a pedestal foot")
def _(g):
    P(g, rr(40, 108, 48, 10, 4), "gold", sh=True)
    P(g, rr(52, 96, 24, 14, 3), "gold", sh=True)
    for sgn in (-1, 1):
        L(g, f"M {64 + sgn * 34} 62 C {64 + sgn * 54} 54 {64 + sgn * 54} 84 {64 + sgn * 36} 80", 5, "gold", sh=False)
    P(g, "M 36 40 C 22 62 28 94 52 100 H 76 C 100 94 106 62 92 40 Z", "purple", bbox=(24, 40, 104, 100), gloss=True)
    P(g, rr(32, 62, 64, 8, 0), "gold", sh=False, flat=True)
    P(g, rr(34, 34, 60, 10, 5), "gold", sh=True)
    P(g, "M 44 34 C 44 20 54 14 64 6 C 74 14 84 20 84 34 Z", "purple", sh=True, gloss=True)
    P(g, circ(64, 6, 4.6), "gold", sh=False)


@sym("1faac", "hamsa: a sky-blue hand charm with three upright fingers and two outward-curving thumbs, a pearl-and-dark-blue eye in the palm and gold dots")
def _(g):
    d = ("M 64 118 C 40 112 30 94 30 74 C 20 70 8 62 8 46 C 8 38 14 36 20 40 C 26 46 28 52 32 56 V 32 C 32 24 44 24 44 32 V 18 C 44 8 56 8 56 18 V 14 C 56 4 72 4 72 14 V 18 C 72 8 84 8 84 18 V 32 C 84 24 96 24 96 32 V 56 C 100 52 102 46 108 40 C 114 36 120 38 120 46 C 120 62 108 70 98 74 C 98 94 88 112 64 118 Z")
    P(g, d, "blue", bbox=(8, 4, 120, 118), gloss=True)
    P(g, circ(64, 80, 20), "pearl", sh=False, hem=True)
    P(g, circ(64, 80, 13), "navy", sh=False, flat=True)
    P(g, circ(64, 80, 6), "plum", sh=False, flat=True)
    I(g, Shape().disc(61, 77, 2), "#FFFFFF", op=0.85)
    for x, y in ((50, 40), (64, 32), (78, 40)):
        I(g, Shape().disc(x, y, 3), "#FFCF38")


@sym("1f5ff", "moai: an iconic left-facing three-quarter Easter Island stone head statue with a prominent overhanging brow ridge, long sculpted nose, deep recessed eyes, stern mouth, chiseled jawline and elongated ear")
def _(g):
    # Main left-facing 3/4 Moai stone silhouette
    body = ("M 34 14 C 52 10 74 10 86 16 C 94 22 96 42 98 72 L 102 118 H 40 "
            "L 34 106 C 28 106 26 98 30 92 L 28 84 L 33 78 L 20 75 C 17 74 17 69 19 64 "
            "L 30 42 L 24 34 C 23 28 28 18 34 14 Z")
    P(g, body, "rock", bbox=(17, 10, 102, 118), gloss=True, crown=0.6)
    # Recessed eye socket shadow under the overhanging brow ridge
    P(g, "M 26 38 H 66 L 62 52 C 52 54 38 52 28 48 Z", "plum", sh=False, flat=True, op=0.58, clip=body)
    # Prominent overhanging brow ridge bar
    P(g, "M 24 30 C 38 26 58 26 74 30 L 72 40 C 56 37 38 37 24 39 Z", "rock", sh=True, bbox=(24, 26, 74, 40))
    # Long chiseled 3/4 nose bridge sweeping down-left with sharp nostril plane
    nose_lit = dict(highlight="#D8D2F0", core="#ADA6CF", falloff="#7B72A3", deep="#4D4270", bounce="#8C62AA")
    P(g, "M 32 36 L 44 37 L 42 78 L 20 75 C 18 74 18 70 20 64 Z", nose_lit, sh=True, bbox=(18, 36, 44, 78))
    # Cast shadow directly under the nose and along the chiseled jawline
    I(g, "M 23 77 L 43 80", "#3C3258", w=3.2, op=0.7)
    I(g, "M 30 89 H 58", "#3C3258", w=3.4, op=0.8)
    I(g, "M 36 104 C 54 102 68 96 76 84", "#3C3258", w=2.8, op=0.55)
    # Elongated carved stone ear on the right side of the head
    P(g, rr(74, 48, 12, 34, 4.5), "rock", sh=True)
    I(g, "M 79 55 V 75", "#3C3258", w=2.4, op=0.55)
    # Soft stone highlights on forehead and nose ridge
    HL(g, "M 38 20 C 50 18 64 18 74 21", 3.2, 0.45)
    HL(g, "M 34 42 L 24 68", 2.8, 0.5)


@sym("1faa7", "placard: a pearl rectangular protest sign with plum ruled text lines and a red exclamation stripe, mounted on a wooden stick")
def _(g):
    P(g, rr(58, 70, 12, 50, 3), "wood", sh=True)
    P(g, rr(10, 12, 108, 64, 8), "pearl", hem=True, bbox=(10, 12, 118, 76), gloss=True)
    P(g, rr(18, 20, 92, 10, 4), "red", sh=False, flat=True)
    lines_p = (40, 52, 64)
    for y in lines_p:
        I(g, f"M 22 {y} H {106 - (y % 3) * 6}", "#3B1A2E", w=3.4, op=0.75)


@sym("1faaa", "identification card: a pearl ID card with a blue header band, a tan portrait head-and-shoulders photo on the left and several ruled data lines with a gold chip on the right")
def _(g):
    P(g, rr(6, 22, 116, 84, 10), "pearl", hem=True, bbox=(6, 22, 122, 106), gloss=True)
    P(g, "M 6 32 Q 6 22 16 22 H 112 Q 122 22 122 32 V 44 H 6 Z", "blue", sh=False, flat=True)
    P(g, rr(16, 54, 36, 42, 5), "glass", sh=False)
    P(g, circ(34, 69, 9), "skin", sh=False)
    P(g, "M 20 96 C 20 82 48 82 48 96 Z", "skin", sh=False, clip=rr(16, 54, 36, 42, 5))
    for y, x1 in ((60, 108), (72, 100), (84, 106)):
        I(g, f"M 62 {y} H {x1}", PAGE, w=3.2)
    P(g, rr(96, 86, 16, 12, 3), "gold", sh=False, flat=True)
