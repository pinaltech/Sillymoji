"""Household (25) and other objects (9)."""
import math
from objlib import *
from animals.kit import ribbon_d
from reg import sym

PAGE = "#A7B2DB"


RAMPS["cheese_c"] = dict(highlight="#FFFBD0", core="#FFEC82", falloff="#FFD046", deep="#E0A02E", bounce="#FFB07A")
CERAMIC = dict(highlight="#FFFFFF", core="#F6F7FF", falloff="#C3CCEC", deep="#8794C8", bounce="#B9C3EE")
RAMPS["mint_t"] = dict(highlight="#F2FFF6", core="#BDF3DA", falloff="#8FE0C2", deep="#5CC0A4", bounce="#C8FFF0")
RAMPS["mint_s"] = dict(highlight="#B8F0DA", core="#7DD6BA", falloff="#4DB59C", deep="#2A8F7E", bounce="#A8F0E4")
RAMPS["wash"] = dict(highlight="#FFF08A", core="#FFD53A", falloff="#F7B528", deep="#D98A1E", bounce="#FFB07A")
RAMPS["wash_t"] = dict(highlight="#FFFBD0", core="#FFEC78", falloff="#FFDD52", deep="#F0B830", bounce="#FFE08A")
RAMPS["wash_d"] = dict(highlight="#F7C23A", core="#EDA824", falloff="#D98A1E", deep="#B8661A", bounce="#F0905A")
RAMPS["leafd_p"] = dict(highlight="#5CC878", core="#1F9A5A", falloff="#0F6A50", deep="#073A40", bounce="#2FB8A0")
RAMPS["wire_c"] = dict(highlight="#C9D3EE", core="#93A2CC", falloff="#6A79A8", deep="#475382", bounce="#9CA8FF")


@sym("1f6aa", "door: a wooden door with four raised panels, a gold round handle and a keyhole, set in a pearl frame with jointed steel hinges")
def _(g):
    P(g, rr(22, 6, 84, 114, 6), "pearl", hem=True, sh=True)
    P(g, rr(30, 12, 68, 106, 4), "wood", shadow=PAPER_SHADE, bbox=(30, 12, 98, 118), gloss=True)
    for x, y in ((38, 20), (68, 20), (38, 68), (68, 68)):
        P(g, rr(x, y, 24, 40 if y == 20 else 40, 4), "sand", sh=False, flat=False)
    P(g, circ(91, 64, 6), "gold", sh=True)
    I(g, Shape().disc(95, 76, 1.5).fill("M 94.4 76 H 95.6 L 96.3 80.6 H 93.7 Z"), "#54222D")
    for y in (24, 94):
        P(g, rr(26, y, 6, 14, 2), "steel", sh=False)
        I(g, f"M 24 {y + 4.7} H 34 M 24 {y + 9.3} H 34", "#5C678F", w=1, op=0.7, clip=rr(26, y, 6, 14, 2))


@sym("1f6d7", "elevator: two steel sliding doors with a centre gap in a dark surround, a red up arrow on the left door and a green down arrow on the right one, and a floor indicator reading 12 above")
def _(g):
    P(g, rr(16, 8, 96, 112, 8), "slate", sh=True, gloss=True)
    P(g, rr(26, 16, 76, 14, 4), "plum", sh=False, flat=True)
    I(g, Shape().glyphs("12", 64, 23, 8, grow=0.4), "#FF4545")
    P(g, rr(26, 36, 37, 76, 3), "steel", sh=False, gloss=True)
    P(g, rr(65, 36, 37, 76, 3), "steel", sh=False, gloss=True)
    I(g, "M 40 60 L 46 52 L 52 60", "#E53650", w=3)
    I(g, "M 76 52 L 82 60 L 88 52", "#3BD466", w=3)


@sym("1fa9e", "mirror: a standing oval mirror with a grooved gold frame, a sky-glass surface with two diagonal bands of light and two gold legs anchored into the frame")
def _(g):
    P(g, rr(36, 86, 10, 30, 3.5), "gold", sh=True)
    P(g, rr(82, 86, 10, 30, 3.5), "gold", sh=True)
    P(g, ell(64, 58, 42, 50), "gold", bbox=(22, 8, 106, 108), gloss=True)
    I(g, ell(64, 58, 37.6, 45.6), "#A64E29", w=1.4, op=0.35)
    P(g, ell(64, 58, 34, 42), "glass", sh=False, crown=0.8)
    I(g, "M 66 8 H 78 L 46 108 H 34 Z M 84 8 H 89 L 57 108 H 52 Z", "#FFFFFF", op=0.36, clip=ell(64, 58, 34, 42))
    HL(g, "M 38 50 C 40 38 46 28 56 22", 4, 0.8)


@sym("1fa9f", "window: a white-framed window with four panes on a bright morning, a golden sun with rays in the upper right pane, clouds, and warm beams of sunlight falling diagonally across the glass onto the sill")
def _(g):
    P(g, rr(16, 6, 96, 104, 6), "pearl", hem=True, bbox=(16, 6, 112, 110))
    view = rr(23, 13, 82, 90, 3)
    vgrad(g, view, ((0, "#3DA0FF"), (55, "#8FDCFF"), (100, "#FFF0C0")), 13, 103)
    soft(g, circ(84, 36, 30), "#FFF3A0", 0.85, 8, clip=view)
    rays = Shape()
    for k in range(12):
        a = math.radians(k * 30 + 8)
        rays.line(84 + 18 * math.cos(a), 36 + 18 * math.sin(a), 84 + 22.4 * math.cos(a), 36 + 22.4 * math.sin(a), 3.6)
    I(g, rays, "#FFC21F", clip=view)
    P(g, circ(84, 36, 14), "yellow", sh=False, bbox=(70, 22, 98, 50), gloss=False, crown=0.9)
    for cx, cy, k in ((43, 38, 1), (87, 80, 0.85)):
        P(g, Shape().disc(cx - 8 * k, cy, 6 * k).disc(cx + 1 * k, cy - 4 * k, 8 * k).disc(cx + 10 * k, cy, 5.6 * k).fill(rr(cx - 14 * k, cy - 1, 29.6 * k, 7 * k, 3.4 * k)), "white", sh=False, clip=view, gloss=False)
    for x0, w in ((70, 13), (92, 9), (44, 8)):
        I(g, f"M {x0} 8 L {x0 + w} 8 L {x0 + w - 62} 110 L {x0 - 62} 110 Z", "#FFF6B8", op=0.42, clip=view)
    for d, bb in ((rr(60, 11, 8, 94, 1), (60, 11, 68, 105)), (rr(21, 54, 86, 8, 1), (21, 54, 107, 62))):
        P(g, d, "pearl", hem=True, sh=False, bbox=bb, clip=view)
    P(g, rr(59.4, 54.6, 9.2, 6.8, 1), "pearl", sh=False, flat=True)
    P(g, rr(66, 74, 4, 11, 2), "gold", sh=True)
    P(g, rr(8, 106, 112, 13, 4), "pearl", hem=True, sh=True)
    I(g, "M 18 108 L 58 108 L 48 117 L 12 117 Z", "#FFE98A", op=0.75)


@sym("1f6cf", "bed: a wooden bed in side view with a tall headboard at the left, a lower footboard at the right, a pearl mattress, a blue blanket with its top edge folded over and a pink pillow")
def _(g):
    g.place = T(0, -9)
    P(g, rr(8, 34, 14, 78, 5), "wood", sh=True, gloss=True)
    P(g, rr(14, 74, 100, 16, 3), "wood", sh=True)
    P(g, rr(20, 56, 92, 22, 7), "pearl", hem=True, sh=True, shadow=RAMPS["wood"]["deep"])
    blanket = "M 46 54 H 104 Q 112 54 112 62 V 82 H 46 Z"
    P(g, blanket, "blue", sh=True, bbox=(44, 54, 118, 82), gloss=True)
    I(g, "M 58.4 50 V 84 H 44 V 50 Z", "#1D4BB8", op=0.35, clip=blanket)
    I(g, "M 57 50 V 84 H 44 V 50 Z", "#8FD0FF", clip=blanket)
    P(g, rr(22, 44, 28, 18, 8), "pink", sh=True, shadow=PAPER_SHADE, gloss=True)
    P(g, rr(107, 54, 13, 58, 5), "wood", sh=True)


@sym("1f6cb", "couch and lamp: a wide purple sofa seen straight on with a tall back, two back cushions, two seat cushions with their tops showing, padded arms and wooden feet, and a lit floor lamp standing behind its right end")
def _(g):
    glow(g, 107, 30, 24, "#FFE03D", 0.6)
    P(g, rr(104.6, 30, 4.8, 84, 2), "gold", sh=False, bbox=(104, 30, 110, 114))
    P(g, rr(95, 111, 24, 6, 3), "gold", sh=False)
    P(g, "M 92 40 L 99 12 C 99 10 101 9 103 9 L 111 9 C 113 9 115 10 115 12 L 122 40 C 122 43 92 43 92 40 Z", "yellow", bbox=(92, 9, 122, 42), gloss=True)
    for x in (14, 86):
        P(g, "M %s 106 L %s 106 L %s 117 L %s 117 Z" % (x, x + 9, x + 7.5, x + 1.5), "wood", sh=False)
    P(g, rr(12, 38, 86, 60, 13), "purple", bbox=(6, 38, 104, 110), gloss=True, crown=0.7)
    for x in (22, 56):
        P(g, rr(x, 46, 33, 34, 8), "purple", bbox=(x, 46, x + 33, 80), gloss=False, crown=0.8)
        I(g, Shape().disc(x + 16.5, 62, 1.7), "#401C8C", op=0.6)
    P(g, rr(16, 88, 78, 21, 4), "purple", bbox=(16, 60, 94, 109), gloss=False, crown=0.1)
    for x in (20, 55.4):
        w = 34.6
        P(g, rr(x, 76, w, 21, 6), "purple", bbox=(x, 76, x + w, 97), gloss=False, crown=0.2)
        P(g, f"M {x + 5} 74 L {x + w - 5} 74 C {x + w - 1} 74 {x + w} 80 {x + w} 83 C {x + w} 86 {x} 86 {x} 83 C {x} 80 {x + 1} 74 {x + 5} 74 Z", "purple", sh=False, bbox=(x, 73, x + w, 96), crown=1.0)
    P(g, Shape().fill(rr(60, 55, 25, 22, 6)).tf(R(12, 72, 66)), "rose", bbox=(58, 52, 88, 80), gloss=False)
    for x in (4, 87):
        P(g, rr(x, 58, 19, 52, 9), "purple", bbox=(x, 58, x + 19, 110), gloss=False, crown=0.9)
        I(g, f"M {x + 4.5} 71 C {x + 4.5} 63 {x + 14.5} 63 {x + 14.5} 71 V 104", "#401C8C", w=1.6, op=0.4)


@sym("1fa91", "chair: a wooden chair in three-quarter view with a boarded seat, a slatted back and four legs")
def _(g):
    P(g, rr(46, 78, 10, 26, 3.5), "brown", sh=True)
    P(g, rr(96, 62, 10, 42, 3.5), "brown", sh=True, bbox=(96, 76, 106, 104))
    for y in (27, 44):
        P(g, rr(48, y, 54, 9, 3), "sand", sh=False)
    P(g, rr(43, 8, 11, 60, 4), "wood", sh=True)
    P(g, rr(96, 8, 11, 60, 4), "wood", sh=True)
    P(g, rr(43, 10, 64, 12, 4), "wood", sh=True)
    P(g, rr(22, 76, 11, 45, 3.5), "wood", sh=True)
    P(g, rr(73, 76, 11, 45, 3.5), "wood", sh=True)
    P(g, rpoly([(80, 68), (108, 56), (108, 67), (80, 80)], 3), "brown", sh=True, bbox=(84, 58, 108, 86))
    P(g, rpoly([(20, 66), (86, 66), (86, 80), (20, 80)], 3), "wood", sh=True, bbox=(20, 66, 86, 80))
    seat = rpoly([(20, 68), (44, 56), (108, 56), (84, 68)], 3)
    P(g, seat, "sand", sh=False, gloss=True, bbox=(20, 56, 108, 68))
    I(g, "M 10 60 H 118 M 10 64 H 118", "#A8702E", w=1.1, op=0.4, clip=seat)

@sym("1f6bd", "toilet: a white toilet in side view with the tank standing on the back of the bowl, a flush handle, a raised lid, an open seat ring round blue water and one ceramic body running down to a wide foot")
def _(g):
    P(g, rr(12, 16, 30, 60, 5), CERAMIC, sh=True)
    P(g, rr(8, 9, 38, 11, 4), CERAMIC, hem=True, sh=True)
    P(g, rr(41, 25, 10, 5, 2), "steel", sh=False)
    body = "M 12 70 H 119 C 119 88 108 98 92 101 C 89 104 90 109 92 114 Q 93 119 88 119 H 34 Q 29 119 29 114 V 104 C 29 95 12 92 12 80 Z"
    P(g, body, CERAMIC, hem=True, sh=True, bbox=(10, 62, 122, 122))
    P(g, Shape().fill(ell(58, 48, 9, 26)).tf(R(9, 58, 48)), CERAMIC, hem=True, sh=True)
    P(g, ell(84, 70, 36, 11), CERAMIC, hem=True, sh=True)
    P(g, ell(84, 70, 27, 7), "blue", sh=False, flat=True)
    P(g, "M 58 71.5 Q 84 66 110 71.5 C 106 79 62 79 58 71.5 Z", "glass", sh=False, flat=True)


@sym("1faa0", "plunger: a small red rubber cup with a folded rim on the end of a long straight wooden handle, tilted slightly")
def _(g):
    g.place = T(9.5, 0)
    g.xf = R(18, 64, 64)
    P(g, rr(59.5, -4, 9, 98, 4.5), "wood", bbox=(59, -4, 69, 94), gloss=True)
    P(g, rr(56, 82, 16, 10, 4), "red", sh=False)
    P(g, "M 39 113 C 38 98 49 88 64 88 C 79 88 90 98 89 113 Z", "red", bbox=(38, 88, 90, 118), gloss=True, crown=0.8)
    P(g, "M 35 114 C 35 109 93 109 93 114 C 93 121 78 124 64 124 C 50 124 35 121 35 114 Z", "red", bbox=(35, 104, 93, 124), gloss=False, crown=0.5)
    P(g, ell(64, 119.5, 22, 3), "brick", sh=False, flat=True, op=0.8)
    g.xf = None


@sym("1f6bf", "shower: a steel round shower head joined by a collar nut to an overhead pipe with fine blue water streams and droplets falling inside its nozzle width")
def _(g):
    L(g, "M 22 118 V 22 Q 22 10 34 10 H 73 Q 85 10 85 22 V 28", 8.5, "steel", hem=True, sh=True)
    P(g, "M 75 24 H 95 L 106 44 H 64 Z", "steel", hem=True, sh=True, gloss=True)
    P(g, rr(78.5, 19.5, 13, 5.5, 2), "steel", hem=True, sh=False)
    P(g, ell(85, 44, 21, 5), "slate", sh=False, flat=True)
    for i, x in enumerate((69, 77, 85, 93, 101)):
        L(g, f"M {x} 49 V {82 + (i % 3) * 8}", 3.6, "glass", sh=False, flat=True)
    for x, y in ((69, 97), (77, 105), (85, 113), (93, 97), (101, 105)):
        P(g, drop_d(x, y, 3.6), "glass", sh=False)


@sym("1f6c1", "bathtub: a pearl tub with rolled rim, curved sides and two small gold feet, blue water, a pile of white bubbles and a gold tap anchored into the rim")
def _(g):
    L(g, "M 22 68 V 22 Q 22 14 30 14 H 40 Q 48 14 48 22 V 26", 7, "gold", sh=True)
    for x in (28, 88):
        P(g, rr(x, 108, 12, 11, 4), "gold", sh=True)
    P(g, "M 8 70 C 8 100 30 114 52 114 H 76 C 98 114 120 100 120 70 Z", "pearl", hem=True, shadow=RAMPS["gold"]["deep"], bbox=(8, 55, 120, 114), gloss=True)
    P(g, ell(64, 70, 57, 17), "pearl", hem=True, sh=True, bbox=(7, 53, 121, 87))
    I(g, ell(64, 70, 50, 12), "#A7B2DB")
    P(g, ell(64, 72.5, 47, 9.5), "glass", sh=False, flat=True)
    foam = (Shape().disc(48, 68, 10).disc(62, 62, 11).disc(78, 67, 11).disc(91, 71, 7).disc(37, 72, 6.5))
    P(g, foam, "pearl", hem=True, sh=True, shadow=PAPER_SHADE, bbox=(30, 51, 98, 79), clip="M 0 0 H 128 V 70 C 114 84 14 84 0 70 Z")

@sym("1faa4", "mouse trap: a wooden snap trap seen from above at an angle, a thick board with a coiled steel spring across its middle, the wire hammer cocked back at one end, a trigger arm and a wedge of holed cheese on the bait plate at the other")
def _(g):
    A, B, O, H = (68, 31), (46, -27), (7, 64), 15              # long side, short side, near left corner, board thickness
    at = lambda u, v, z=0: (O[0] + A[0] * u + B[0] * v, O[1] + A[1] * u + B[1] * v - z)
    top = [at(0, 0), at(0, 1), at(1, 1), at(1, 0)]
    dn = lambda p: (p[0], p[1] + H)
    whole = [top[0], top[1], top[2], dn(top[2]), dn(top[3]), dn(top[0])]
    # spec 12.10: behind the far edges the block ends under the pale top
    far = [(x, y + 2.5) for x, y in (at(0, 0.12), top[1], at(0.9, 1))]
    P(g, rpoly([top[0], *far, *whole[2:]], [3, 0, 3, 0, 3, 3, 3, 3]), "brown", bbox=(7, 36, 121, 112), gloss=False, crown=0.2)
    P(g, rpoly([top[0], top[3], dn(top[3]), dn(top[0])], [3, 1, 3, 3]), "wood", sh=False, bbox=(7, 50, 75, 112), gloss=False, crown=0.1)
    P(g, rpoly(top, 3), "sand", sh=False, bbox=(7, 36, 121, 96), gloss=False, crown=0.8)
    grain = " ".join("M {} {} L {} {}".format(*map(f, (*at(u0, v), *at(u1, v)))) for u0, u1, v in ((0.05, 0.4, 0.13), (0.5, 0.95, 0.09), (0.06, 0.32, 0.88), (0.55, 0.9, 0.92)))
    I(g, grain, "#A8702E", w=1.5, op=0.45)
    seg = lambda *ps: "M " + " L ".join(f"{f(x)} {f(y)}" for x, y in ps)
    # hammer: a square wire bow from the spring to the far end of the board, held down by the trigger arm
    bow = [at(0.52, 0.14, 4), at(0.93, 0.14, 4), at(0.93, 0.86, 4), at(0.52, 0.86, 4)]
    I(g, seg(*[(x + 1.5, y + 4.5) for x, y in bow]), "#7A3E26", w=4, op=0.35)
    L(g, seg(*bow), 4.6, "steel", hem=True, sh=False, bbox=(40, 40, 118, 100), flat=False)
    L(g, seg(at(0.3, 0.5, 5), at(0.96, 0.5, 6)), 3.2, "gold", sh=False, bbox=(40, 40, 118, 100), flat=True)
    # spring: coils round the axle, then the axle ends
    L(g, seg(at(0.5, 0.05, 5), at(0.5, 0.95, 5)), 4, "slate", sh=False, flat=True)
    for v0, v1 in ((0.12, 0.4), (0.6, 0.88)):
        L(g, seg(at(0.5, v0, 5), at(0.5, v1, 5)), 12, "steel", sh=True, bbox=(30, 40, 100, 90), flat=False)
        for k in range(5):
            x, y = at(0.5, v0 + (v1 - v0) * k / 4, 5)
            I(g, f"M {f(x - 3)} {f(y - 5)} Q {f(x + 3)} {f(y)} {f(x + 1)} {f(y + 6)}", "#5C678F", w=1.7, op=0.8)
    P(g, rpoly([at(0.07, 0.3, 1), at(0.07, 0.7, 1), at(0.33, 0.7, 1), at(0.33, 0.3, 1)], 1.5), "steel", sh=True, flat=True)
    # cheese wedge on the plate
    cx, cy = at(0.2, 0.5, 2)
    P(g, rpoly([(cx - 21, cy - 9), (cx + 9, cy - 24), (cx + 19, cy - 10), (cx + 19, cy + 6), (cx - 21, cy + 6)], 2), "cheese_c", shadow=PAPER_SHADE, bbox=(cx - 21, cy - 24, cx + 19, cy + 6), gloss=False, crown=0.4)
    P(g, rpoly([(cx - 21, cy - 9), (cx + 19, cy - 10), (cx + 19, cy + 6), (cx - 21, cy + 6)], [1, 1, 2, 2]), "yellow", sh=False, bbox=(cx - 21, cy - 9, cx + 19, cy + 6), gloss=False)
    for dx, dy, rx, ry in ((-9, -1.5, 3.4, 3), (6, 1, 4, 3.2), (14, -5, 2, 1.8), (4, -15.5, 3.8, 2)):
        I(g, ell(cx + dx, cy + dy, rx, ry), "#C9711A", op=0.8)


@sym("1fa92", "razor: a wide T-headed cartridge shaving razor with silver twin blades, a moisture strip and an ergonomic teal handle, tilted diagonally")
def _(g):
    g.place = T(-8.5, 5.5)
    g.xf = R(38, 64, 64)
    # Ergonomic tapered teal handle with slate grip panel
    P(g, "M 60.5 42 H 67.5 Q 71 42 71.2 46 L 73 104 Q 73 114 64 114 Q 55 114 55 104 L 56.8 46 Q 57 42 60.5 42 Z", "teal", sh=True, bbox=(55, 42, 73, 114), gloss=True)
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


@sym("1f9f4", "lotion bottle: a pearl and pink pump bottle with a rounded body, a wide shoulder, a white pump nozzle on a ribbed collar and a pearl label band with two pink lines")
def _(g):
    P(g, rr(58, 16, 12, 14, 3), "pearl", hem=True, sh=True)
    P(g, rpoly([(32, 6), (76, 6), (76, 19), (44, 19), (44, 25), (32, 25)], 5), "pearl", hem=True, sh=True)
    collar = rr(50, 24, 28, 9, 3)
    P(g, collar, "pearl", hem=True, sh=False)
    I(g, "M 55.5 22 V 34 M 64 22 V 34 M 72.5 22 V 34", "#A7B2DB", w=1.4, op=0.55, clip=collar)
    # spec 12.10: the pink ends 1.5px under both edges of the label
    tl, tr, br, bl = rr(36, 30, 56, 90, 16).split(" L ")
    P(g, f"{tl} L {tr} L 92 61.5 H 90.5 V 92.5 H 92 L {br} L {bl[:-2]} L 36 92.5 H 37.5 V 61.5 H 36 Z", "pink", gloss=True, bbox=(36, 30, 92, 120))
    P(g, rr(36, 60, 56, 34, 0), "pearl", hem=True, sh=False)
    I(g, "M 46 72 H 82 M 46 82 H 72", "#DE3885", w=3)

@sym("1f9f7", "safety pin: a steel safety pin with a round coil at one end, a separate pin arm above the back arm and a wide clasp cap at the other, tilted diagonally")
def _(g):
    g.xf = R(-38, 64, 64)
    L(g, "M 22 76 H 104", 6.5, "steel", hem=True, sh=True, bbox=(8, 48, 120, 80))
    L(g, "M 22 52 C 46 46 76 50 104 56", 5, "steel", hem=True, sh=True, bbox=(8, 46, 120, 80))
    L(g, circle_d(20, 64, 12), 6.5, "steel", hem=True, sh=True, bbox=(4, 48, 36, 80))
    cap = "M 96 46 H 108 C 119 46 123 54 123 65 C 123 76 119 84 108 84 H 96 Q 92 84 92 80 V 50 Q 92 46 96 46 Z"
    P(g, cap, "steel", hem=True, sh=True, bbox=(92, 46, 123, 84), gloss=True)
    I(g, "M 100 44 V 86", "#5C678F", w=2.4, op=0.5, clip=cap)
    g.xf = None


@sym("1f9f9", "broom: a long wooden handle with a yellow straw broom head bound by a red band, sewn together with one row of thread and trimmed straight at the ends, tilted diagonally")
def _(g):
    g.place = T(9.5, 0)
    g.xf = R(32, 64, 64)
    P(g, rr(60, 4, 8, 84, 4), "wood", sh=True)
    straw = "M 38 84 H 90 L 100 122 H 28 Z"
    P(g, straw, "yellow", bbox=(28, 84, 100, 122), gloss=True)
    I(g, " ".join(f"M {x} 84 L {f(64 + (x - 64) * 1.36)} 124" for x in range(43, 86, 7)), "#E38D1E", w=1.6, op=0.7, clip=straw)
    I(g, "M 20 98 H 108", "#D9741F", w=2, clip=straw)
    P(g, rr(34, 80, 60, 10, 4), "red", sh=True)
    g.xf = None


@sym("1f9fa", "basket: a woven wicker basket with an arched wooden handle, strands woven over and under in five rows and a blue-and-white striped cloth peeking out of the top")
def _(g):
    body = "M 12 52 H 116 L 104 112 Q 102 120 94 120 H 34 Q 26 120 24 112 Z"
    L(g, "M 22 54 C 22 8 106 8 106 54", 8, "wood", sh=True, flat=False)
    cloth = "M 30 46 C 40 36 54 34 64 36 C 76 34 92 38 98 46 Z"
    P(g, cloth, "blue", sh=True)
    I(g, "M 41 50 Q 43 40 49 30 M 64 50 V 30 M 87 50 Q 85 40 79 30", "#E6EAF8", w=5.5, clip=cloth)
    P(g, body, "sand", bbox=(12, 52, 116, 120), gloss=True)
    # plain weave: an upright shows only in every second row, where it passes over, and leans with the sides
    rows = (52, 66, 80, 94, 108, 122)
    at = lambda u, y: (12 + 0.2 * (y - 52) + (104 - 0.4 * (y - 52)) * u, y)
    ups = [poly_d([at(u - 0.03, y0), at(u + 0.03, y0), at(u + 0.03, y1), at(u - 0.03, y1)])
           for i, (y0, y1) in enumerate(zip(rows, rows[1:])) for u in ((2 * k + 1 + i % 2) / 16 for k in range(8 - i % 2))]
    I(g, " ".join(ups), "#A8702E", op=0.24, clip=body)
    I(g, "M 8 66 H 120 M 8 80 H 120 M 8 94 H 120 M 8 108 H 120", "#A8702E", w=2.4, op=0.7, clip=body)
    P(g, rr(8, 46, 112, 10, 5), "wood", sh=True)

@sym("1f9fb", "roll of paper: a pearl toilet paper roll in three-quarter cylinder perspective with an angled elliptical top face showing the recessed cardboard core and concentric spiral, plus a perforated sheet hanging down")
def _(g):
    # Cylindrical pearl paper body (3/4 upright cylinder)
    cyl = "M 18 30 V 90 C 18 100 34 106 54 106 C 74 106 90 100 90 90 V 30 Z"
    P(g, cyl, "pearl", hem=True, bbox=(18, 18, 90, 106), gloss=True)
    # Soft cylindrical shading along right curve
    side = g.i("side")
    g.defs.append(f'<linearGradient id="{side}" gradientUnits="userSpaceOnUse" x1="54" y1="0" x2="90" y2="0"><stop offset="0%" stop-color="#9CA8D6" stop-opacity="0" />'
                  f'<stop offset="100%" stop-color="#9CA8D6" stop-opacity="0.5" /></linearGradient>')
    I(g, cyl, f"url(#{side})")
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


@sym("1faa3", "bucket: a blue bucket seen from slightly above, its open mouth showing the inside, a rolled rim, a gently tapering body with a moulded foot and a steel wire handle with a wooden grip standing up over it")
def _(g):
    wire = dict(metal=True, highlight="#DCE4F8", core="#B8C6E8", falloff="#7987B0", deep="#4D5880", bounce="#9CA8FF")
    L(g, "M 14 44 C 16 0 112 0 114 44", 5, wire, hem=True, sh=False, flat=False)
    P(g, rr(50, 5.5, 28, 9.5, 4.7), "wood", sh=True, gloss=True)
    pail = "M 12 42 L 26 108 C 28 116 44 121 64 121 C 84 121 100 116 102 108 L 116 42 Z"
    P(g, pail, "blue", bbox=(12, 42, 116, 121), gloss=False, crown=0.6)
    I(g, "M 20 98 C 30 108 46 111 64 111 C 82 111 98 108 108 98 V 124 H 20 Z", "#1E3FB8", op=0.3, clip=pail)
    P(g, ell(64, 42, 54, 13.5), "blue", bbox=(10, 28, 118, 56), gloss=False, crown=1.0)
    P(g, ell(64, 42.5, 47.5, 9.8), "navy", sh=False, bbox=(16, 32, 112, 53), gloss=False, crown=0.5)
    for x in (14, 114):
        P(g, circ(x, 47, 5), "steel", sh=True)


@sym("1f9fc", "soap: a smooth mint-green bar of soap with softly rounded edges and a pressed oval panel on its top, sitting in a heap of white lather with clear shining bubbles rising from it")
def _(g):
    def bubble(x, y, r):
        P(g, circ(x, y, r), "glass", sh=False, crown=0.9, flat=False, op=0.5)
        I(g, Shape().ring(x, y, r - 0.7, 1.6), "#5AB8F5", op=0.75)
        I(g, arc(x, y, r * 0.66, 195, 260), "#FFFFFF", w=max(1.8, r * 0.2))
        I(g, Shape().disc(x + r * 0.36, y + r * 0.4, max(0.9, r * 0.1)), "#FFFFFF", op=0.9)
    back = Shape()
    for x, y, r in ((24, 72, 12), (100, 66, 13), (112, 78, 9), (14, 84, 8)):
        back.disc(x, y, r)
    P(g, back, "pearl", hem=True, sh=False, bbox=(6, 52, 122, 96), gloss=False)
    g.xf = R(-7, 64, 74)
    P(g, "M 14 70 C 14 54 30 49 64 49 C 98 49 114 54 114 70 L 114 82 C 114 100 98 105 64 105 C 30 105 14 100 14 82 Z", "mint_s", bbox=(14, 49, 114, 105), gloss=False, crown=0.2)
    P(g, "M 14 68 C 14 50 30 44 64 44 C 98 44 114 50 114 68 C 114 85 98 91 64 91 C 30 91 14 85 14 68 Z", "mint_t", sh=False, bbox=(14, 44, 114, 91), gloss=False, crown=1.0)
    panel = ell(64, 67, 32, 13)
    # pressed in: the wall under the upper lip lies in shade
    I(g, panel, "#2F9C88", op=0.8)
    P(g, ell(64, 69.6, 32, 13), "mint_s", sh=False, bbox=(32, 40, 96, 100), gloss=False, crown=0.2, clip=panel)
    g.xf = None
    suds = Shape()
    for x, y, r in ((20, 102, 10), (34, 108, 10.5), (49, 111, 8.5), (62, 112, 7.5), (76, 110, 9.5), (92, 106, 11), (107, 99, 9.5)):
        suds.disc(x, y, r)
    P(g, suds, "pearl", hem=True, bbox=(8, 86, 118, 120), gloss=False, crown=0.9)
    for x, y, r in ((36, 30, 14), (72, 21, 9.5), (96, 36, 12), (56, 40, 5.5), (112, 18, 5), (18, 46, 5.5), (84, 100, 6), (40, 104, 5)):
        bubble(x, y, r)


@sym("1fae7", "bubbles: three translucent soap bubbles of different sizes in pale cyan with pink and white glints and bright highlights")
def _(g):
    for x, y, r_ in ((46, 74, 34), (92, 40, 22), (96, 96, 16)):
        P(g, circ(x, y, r_), "glass", sh=True, crown=0.9, bbox=(x - r_, y - r_, x + r_, y + r_))
        soft(g, circ(x + r_ * 0.2, y + r_ * 0.25, r_ * 0.75), "#FFFFFF", 0.35, 3, clip=circle_d(x, y, r_))
        I(g, Shape().ring(x, y, r_ - 1, 1.6), "#FFFFFF", op=0.7)
        HL(g, arc(x, y, r_ * 0.68, 200, 250), 3.4, 0.9)
        I(g, Shape().stroke(arc(x, y, r_ * 0.7, 20, 60), 2.2), "#FF6BA6", op=0.5)


@sym("1faa5", "toothbrush: a long slim teal toothbrush with a pearl thumb grip, a narrow neck and a small head with a short dense row of white and blue bristles, tilted diagonally")
def _(g):
    g.xf = R(-40, 64, 64)
    P(g, "M -16 68 C -16 61 -11 58 -4 58 L 50 59 C 66 59 74 63 90 63 L 134 62.5 C 140 62.5 142 65 142 68 C 142 71.5 140 73.5 134 73.5 L 92 73 C 76 73 66 78 50 78 L -4 78 C -11 78 -16 75 -16 68 Z", "teal", bbox=(-16, 58, 142, 78), gloss=False, crown=0.9)
    P(g, rr(14, 63.5, 34, 9, 4.5), "pearl", sh=False)
    for x in (21, 27, 33, 39):
        I(g, f"M {x} 65.5 V 70.5", "#7E8DC2", w=1.8, op=0.7)
    P(g, rr(106, 60, 33, 5, 2), "pearl", hem=True, sh=False)
    for i in range(7):
        x = 107.5 + i * 4.35
        h = 12.5 if i in (0, 6) else 11
        P(g, rr(x, 62 - h, 3.9, h, 1.5), "blue" if i % 2 else "pearl", hem=not i % 2, sh=False, flat=bool(i % 2))
    g.xf = None


@sym("1f9fd", "sponge: a thick soft yellow kitchen sponge in three-quarter view, riddled with holes of many sizes that also nick its edges, on a thin dark green scouring pad, with a few soap bubbles")
def _(g):
    import random
    rnd = random.Random(911)
    # wavy, slightly bulging block: near left, near right, far right corners and the same edge below
    top = [(8, 58), (40, 34), (120, 40), (92, 68)]
    pad = "M 8 86 C 9 96 10 98 14 100 L 88 114 C 91 115 93 114 95 112 L 118 88 C 120 86 120 82 120 76 Z"
    P(g, pad, "leafd_p", bbox=(8, 76, 120, 114), gloss=False, crown=0.3)
    # fibres in two staggered rows along the visible band, one step apart so none touch
    hatches = []
    for k in range(19):
        x = 15 + k * 5.4
        y = (95.4 if k % 2 else 98.4) + (x - 8) * 0.185 if x < 93 else (105.6 if k % 2 else 109) - (x - 93) * 0.95
        a = math.radians(rnd.uniform(-60, 60))
        hatches.append(f"M {f(x - 1.4 * math.cos(a))} {f(y - 1.4 * math.sin(a))} L {f(x + 1.4 * math.cos(a))} {f(y + 1.4 * math.sin(a))}")
    I(g, " ".join(hatches), "#8CE0A0", w=1.2, op=0.45, clip=pad)
    body = ("M 7 60 C 6 56 9 54 13 51 L 37 35 C 41 32 45 33 50 33.4 L 113 37 C 119 37.4 122 40 121 45 L 120.5 78 C 120.5 82 119 84 116 87 L 97 105 "
            "C 94 108 91 108.6 87 107.8 L 15 93 C 10 92 8.4 90 8.2 86 Z")
    P(g, body, "wash", shadow=RAMPS["leafd_p"]["deep"], bbox=(6, 32, 122, 108), gloss=False, crown=0.5)
    side = "M 92 69 L 121 42 L 122 84 L 94 110 Z"
    P(g, side, "wash_d", sh=False, clip=body, bbox=(90, 40, 122, 110), gloss=False, op=0.8)
    face = "M 7 59 C 12 52 24 44 40 33 L 122 39 L 92 69 C 70 66 30 62 7 59 Z"
    P(g, face, "wash_t", sh=False, clip=body, bbox=(7, 32, 122, 69), gloss=False, crown=0.8)

    holes, shade = {}, []

    def rot(d, a, x, y):
        it = iter(d.replace("Z", "").split())
        out = []
        for t in it:
            if t.isalpha():
                out.append(t)
            else:
                out.extend(f(v) for v in apply(R(a, x, y), float(t), float(next(it))))
        return " ".join(out) + " Z"

    def hole(x, y, rx, ry, a, c="#C07A12"):
        holes.setdefault(c, []).append(rot(ell(x, y, rx, ry), a, x, y))
        shade.append(rot(ell(x + rx * 0.14, y + ry * 0.3, rx * 0.74, ry * 0.6), a, x, y))
    for x, y, rx, ry, a in ((22, 72, 5.6, 4.6, 10), (37, 84, 4, 4.6, -10), (46, 71, 3, 2.6, 0), (55, 88, 6.4, 5, 12), (68, 74, 4.8, 4, 20), (79, 91, 4.6, 5.4, 0), (84, 78, 2.6, 2.8, 0),
                            (17, 86, 2.8, 2.6, 0), (30, 66, 2, 1.8, 0), (64, 98, 2.6, 2, 0), (44, 95, 2.4, 2, 0), (71, 85, 1.9, 1.9, 0), (9, 75, 3.4, 4.4, 0), (33, 95, 3.4, 2.4, 10), (89, 100, 2.4, 2.2, 0)):
        hole(x, y, rx, ry, a)
    for x, y, rx, ry, a in ((101, 78, 2.8, 5, 14), (111, 63, 3, 5.6, 14), (104, 92, 2.2, 3.6, 14), (115, 78, 2, 3.4, 14), (100, 65, 1.6, 2.4, 14), (119, 51, 2.4, 3.6, 10)):
        hole(x, y, rx, ry, a, "#A8620C")
    for x, y, rx, ry, a in ((34, 47, 6.4, 2.9, -8), (54, 41, 4, 1.8, 0), (58, 55, 7, 3, 4), (80, 46, 5.6, 2.4, 4), (84, 60, 4.6, 2, 0), (102, 48, 4.6, 2, 0), (27, 56, 3, 1.4, 0), (70, 37.5, 3.4, 1.5, 0), (43, 58, 2.2, 1.1, 0), (97, 40, 2.6, 1.2, 0)):
        hole(x, y, rx, ry, a, "#D9961E")
    for c, ds in holes.items():
        I(g, " ".join(ds), c, op=0.95, clip=body)
    I(g, " ".join(shade), "#8A4A14", op=0.55, clip=body)
    for x, y, r in ((18, 32, 9), (34, 18, 6), (106, 22, 8)):
        P(g, circ(x, y, r), "glass", sh=False, crown=0.9, op=0.5)
        I(g, Shape().ring(x, y, r - 0.7, 1.5), "#5AB8F5", op=0.75)
        I(g, arc(x, y, r * 0.62, 195, 260), "#FFFFFF", w=2)


@sym("1f9ef", "fire extinguisher: a tall red cylinder with a domed shoulder, a steel valve with a round pressure gauge, black squeeze levers with a yellow safety pin, a short black hose that hangs down the side and ends in a plain nozzle held by a clip, and a white label with a flame")
def _(g):
    L(g, "M 72 27 C 94 25 106 34 106 52 V 74", 7, "slate", sh=False, bbox=(66, 22, 112, 104))
    P(g, "M 101.5 72 L 110.5 72 L 112 100 C 112 103 100 103 100 100 Z", "slate", bbox=(66, 22, 112, 104), gloss=False)
    dark_rim(g, Shape().stroke("M 72 27 C 94 25 106 34 106 52 V 74", 7).fill("M 101.5 72 L 110.5 72 L 112 100 C 112 103 100 103 100 100 Z"), op=0.5, k=(1.8, 2))
    body = "M 30 62 C 30 47 42 42 50 40 L 74 40 C 82 42 94 47 94 62 L 94 112 C 94 118 91 121 85 121 L 39 121 C 33 121 30 118 30 112 Z"
    P(g, rr(88, 74, 21, 6.5, 3), "steel", sh=False)
    P(g, body, "red", bbox=(30, 40, 94, 121), gloss=False, crown=0.8)
    P(g, rr(30, 110, 64, 6, 0), "wine_d", sh=False, clip=body, flat=True, op=0.6)
    HL(g, "M 38 62 V 102", 5, 0.65)
    P(g, rr(52, 24, 20, 18, 3), "steel", hem=True, sh=False)
    for lever, bb in (("M 44 24 L 90 17 C 93 16.6 94 21.4 91 22 L 74 27 L 48 29 Z", (40, 6, 94, 30)), ("M 44 20 C 43 16 45 14 48 13 L 86 5 C 90 4.4 91 9.6 87 10.6 L 62 18 L 56 24 L 46 24 Z", (40, 4, 94, 28))):
        P(g, lever, "slate", sh=False, bbox=bb, gloss=False)
        dark_rim(g, lever, op=0.5, k=(1.2, 1.8))
    I(g, Shape().ring(41, 20, 4.4, 2.4), "#FFC21F")
    P(g, circ(60, 33, 7.4), "steel", bbox=(52, 25, 68, 41))
    P(g, circ(60, 33, 5.4), "white", sh=False, flat=True)
    I(g, arc(60, 33, 3.7, 200, 285), "#E8402E", w=1.8)
    I(g, arc(60, 33, 3.7, 285, 340), "#2EB85A", w=1.8)
    I(g, "M 60 33.6 L 62.4 30.4", INKC, w=1.3)
    P(g, rr(42, 66, 40, 36, 4), "pearl", hem=True, sh=False)
    P(g, "M 62 70 C 64 76 72 79 71 87 C 70.4 93 66 95.6 62 95.6 C 57.6 95.6 53 93 53 87 C 53 82 56 80 57 76.6 C 58.6 78 59.4 79 59.8 80.4 C 61.6 77.6 62.4 74 62 70 Z", "fire", sh=False, bbox=(53, 70, 71, 96), gloss=False)


@sym("1f6d2", "shopping cart: an open steel wire shopping cart you can see straight through, its basket a frame of thin crossed wires, with a red push handle, a lower rack and two red wheels")
def _(g):
    fr = [(24, 32), (120, 32), (108, 78), (36, 78)]
    lerp = lambda p, q, t: (p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * t)
    seg = lambda p, q: f"M {f(p[0])} {f(p[1])} L {f(q[0])} {f(q[1])}"
    # only wires: the squares between them stay open
    wires = Shape()
    for k in range(1, 8):
        wires = wires + Shape().stroke(seg(lerp(fr[0], fr[1], k / 8), lerp(fr[3], fr[2], k / 8)), 2.9)
    for k in (1, 2, 3):
        wires = wires + Shape().stroke(seg(lerp(fr[0], fr[3], k / 4), lerp(fr[1], fr[2], k / 4)), 2.9)
    P(g, wires, "wire_c", sh=False, bbox=(24, 32, 120, 78), gloss=False, flat=False)
    L(g, "M 10 17 H 17 C 20 17 21 18 22 21 L 40 90 C 41 94 43 96 47 96 H 106", 5.6, "wire_c", sh=False, bbox=(8, 14, 120, 98))
    L(g, "M 27 32 L 120 32 L 108 78 L 39 78", 5.2, "wire_c", sh=False, bbox=(8, 14, 120, 98))
    P(g, rr(3, 11.5, 21, 10.5, 5), "red", sh=True, gloss=True)
    for x in (50, 100):
        L(g, f"M {x} 96 V 106", 5, "wire_c", sh=False)
        P(g, circ(x, 110, 9.6), "slate", bbox=(x - 10, 100, x + 10, 120))
        P(g, circ(x, 110, 5), "red", sh=False)
        I(g, Shape().disc(x, 110, 1.6), RAMPS["red"]["deep"], op=0.7)


# ----------------------------------------------------------------- other objects
def wisp_d(pts, w):
    """Smoke ribbon through pts: thin at the source, w at its widest, drawn out to a fine rounded tip."""
    at = lambda i: pts[max(0, min(len(pts) - 1, i))]
    line = []
    for i in range(len(pts) - 1):
        a, b, c, e = at(i - 1), at(i), at(i + 1), at(i + 2)
        for j in range(6):
            t = j / 6
            line.append(tuple(0.5 * (2 * b[q] + (c[q] - a[q]) * t + (2 * a[q] - 5 * b[q] + 4 * c[q] - e[q]) * t * t + (3 * b[q] - a[q] - 3 * c[q] + e[q]) * t ** 3) for q in (0, 1)))
    line.append(pts[-1])
    m = len(line) - 1
    left, right = [], []
    for i, (x, y) in enumerate(line):
        a, c = line[max(0, i - 1)], line[min(m, i + 1)]
        ln = math.hypot(c[0] - a[0], c[1] - a[1]) or 1
        nx, ny = -(c[1] - a[1]) / ln, (c[0] - a[0]) / ln
        h = 1.1 + (w / 2 - 1.1) * math.sin(math.pi * (i / m) ** 0.9)
        left.append((x + nx * h, y + ny * h))
        right.append((x - nx * h, y - ny * h))
    ext = lambda p, q, k: (p[0] + (p[0] - q[0]) * k, p[1] + (p[1] - q[1]) * k)   # one point past each end closes the tip
    return catmull(left + [ext(line[-1], line[-2], 0.8)] + right[::-1] + [ext(line[0], line[1], 0.8)], closed=True)


@sym("1f6ac", "cigarette: a white cigarette with a speckled orange filter and gold band, a glowing ember behind a grey-violet ash tip, and two soft ribbons of smoke that rise from the ember, widen and curl over each other")
def _(g):
    tip = apply(R(-20, 64, 90), 119, 90)
    x0, y0 = tip[0] - 3, tip[1] - 7
    smoke = dict(highlight="#EEF1FC", core="#C3CCEC", falloff="#9EABDA", deep="#7F8DC4", bounce="#C8D0F6")
    for pts, w, op in (([(2, 2), (9, -14), (3, -33), (11, -51), (11, -65), (5, -75)], 8, 0.7), ([(0, 2), (-7, -14), (1, -31), (-7, -49), (-18, -61), (-22, -74), (-14, -84), (-2, -80)], 12, 0.95)):
        P(g, wisp_d([(x0 + x, y0 + y) for x, y in pts], w), smoke, sh=False, bbox=(x0 - 34, y0 - 70, x0 + 14, y0), gloss=False, crown=0.4, op=op)
    g.xf = R(-20, 64, 90)
    # spec 12.10: the paper ends under the gold band and under the ember
    P(g, rr(43, 81, 60, 18, 0), "pearl", hem=True, sh=False, bbox=(4, 81, 122, 99), gloss=False)
    fil = "M 9 81 H 42 V 99 H 9 C 6 99 4 97 4 94 V 86 C 4 83 6 81 9 81 Z"
    P(g, fil, "orange", sh=False, bbox=(4, 81, 42, 99), gloss=False, crown=0.7)
    for x, y in ((11, 87), (18, 94), (24, 86), (31, 92), (36, 85), (13, 95), (28, 96), (20, 89)):
        I(g, ell(x, y, 1.5, 1), "#FFE9B0", op=0.75)
    P(g, rr(41, 81, 4.4, 18, 0), "gold", sh=False, flat=True)
    P(g, rr(101, 81, 8.5, 18, 0), "fire", sh=False, bbox=(100, 81, 109, 99))
    P(g, "M 107 81 H 115 C 119 81 122 84 121 87 C 123 90 122 94 120 96 C 119 98 117 99 115 99 H 107 C 109 95 106 92 108 89 C 109 86 106 84 107 81 Z", "rock", sh=False, bbox=(106, 81, 122, 99), gloss=False)
    g.xf = None
    glow(g, *apply(R(-20, 64, 90), 105, 90), 15, "#FF832B", 0.5)


@sym("26b0", "coffin: a hexagonal brown wooden coffin with a lighter lid panel, lengthwise grain, a gold cross on the lid and gold studs along its edges")
def _(g):
    lid = [(50, 2), (78, 2), (90, 36), (76, 124), (52, 124), (38, 36)]
    g.xf = R(38, 64, 64)
    side = rpoly([(x + 11, y + 3) for x, y in lid], 5)
    P(g, Shape().fill(side).fill(rpoly([(78, 2), (89, 5), (101, 39), (87, 127), (76, 124), (90, 36)], 2)), "plum", sh=True)
    P(g, rpoly(lid, 5), "brown", sh=True, gloss=True, bbox=(38, 2, 90, 124))
    panel = rpoly([(53, 9), (75, 9), (83, 37), (71, 117), (57, 117), (45, 37)], 4)
    P(g, panel, "wood", sh=True, bbox=(45, 9, 83, 117))
    I(g, "M 55 0 V 124 M 64 0 V 124 M 73 0 V 124", RAMPS["wood"]["deep"], w=1.1, op=0.24, clip=panel)
    P(g, Shape().fill(rr(60.5, 24, 7, 46, 2.5)).fill(rr(50, 35, 28, 7, 2.5)), "gold", sh=True)
    for x, y in ((43, 45), (85, 45), (49, 92), (79, 92)):
        P(g, circ(x, y, 3.2), "gold", sh=False)
    g.xf = None
    g.place = (0.96, 0, 0, 0.96, 0, 0)

@sym("1faa6", "headstone: a grey-violet rounded gravestone with a carved cross, a few cracks and tufts of green grass at its base")
def _(g):
    P(g, ell(64, 116, 54, 7), "green", sh=True)
    stone = "M 28 116 V 44 C 28 10 100 10 100 44 V 116 Z"
    P(g, stone, "rock", bbox=(28, 12, 100, 116), gloss=True)
    I(g, rpoly([(61, 28), (67, 28), (67, 38), (78, 38), (78, 44), (67, 44), (67, 64), (61, 64), (61, 44), (50, 44), (50, 38), (61, 38)], [2, 2, 0.4, 2, 2, 0.4, 2, 2, 0.4, 2, 2, 0.4]), "#3C3258", op=0.55)
    I(g, "M 22 71 L 40 80 L 35 88 L 43 94 M 106 52 L 88 64 L 92 72", "#3C3258", w=2.2, op=0.55, clip=stone)
    for x, dx, dy in ((18, -7, -14), (25, -4, -16), (33, -1, -12), (95, 1, -12), (103, 4, -16), (110, 7, -14)):
        I(g, f"M {x} 118 Q {x + dx * 0.4} {118 + dy * 0.6} {x + dx} {118 + dy}", "#3BD466", w=3)


@sym("26b1", "funeral urn: a rounded violet-bronze urn with a pointed lid and finial, two small side handles, a gold band and a pedestal foot")
def _(g):
    P(g, rr(40, 108, 48, 10, 4), "gold", sh=True)
    P(g, rr(52, 96, 24, 14, 3), "gold", sh=True)
    for sgn in (-1, 1):
        L(g, f"M {64 + sgn * 34} 62 C {64 + sgn * 54} 54 {64 + sgn * 54} 84 {64 + sgn * 36} 80", 5, "gold", sh=False)
    body = "M 36 40 C 22 62 28 94 52 100 H 76 C 100 94 106 62 92 40 Z"
    P(g, body, "purple", bbox=(24, 40, 104, 100), gloss=True)
    P(g, rr(26, 62, 76, 8, 0), "gold", sh=False, flat=True, clip=body)
    P(g, rr(34, 34, 60, 10, 5), "gold", sh=True, shadow=RAMPS["purple"]["deep"])
    P(g, "M 44 34 C 44 20 54 14 64 6 C 74 14 84 20 84 34 Z", "purple", sh=True, gloss=True)
    P(g, circ(64, 6, 4.6), "gold", sh=False)


@sym("1faac", "hamsa: a sky-blue hand charm with three upright fingers and two outward-curving thumbs, a pearl-and-dark-blue eye in the palm and gold dots")
def _(g):
    d = ("M 64 118 C 40 112 30 94 30 74 C 20 70 8 62 8 46 C 8 38 14 36 20 40 C 26 46 28 52 33 56 V 22 C 33 8 53 8 53 22 V 17 C 53 1 75 1 75 17 V 22 C 75 8 95 8 95 22 V 56 C 100 52 102 46 108 40 C 114 36 120 38 120 46 C 120 62 108 70 98 74 C 98 94 88 112 64 118 Z")
    P(g, d, "blue", bbox=(8, 4, 120, 118), gloss=True)
    I(g, "M 53 21 V 56 M 75 21 V 56", "#2457D6", w=2.8, op=0.8)
    P(g, circ(64, 80, 20), "pearl", sh=False, hem=True)
    P(g, circ(64, 80, 13), "navy", sh=False, flat=True)
    P(g, circ(64, 80, 6), "plum", sh=False, flat=True)
    I(g, Shape().disc(61, 77, 2), "#FFFFFF", op=0.85)
    for x, y in ((43, 38), (64, 30), (85, 38)):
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
    I(g, "M 23 77 L 43 80", "#3C3258", w=3.2, op=0.7, clip=body)
    I(g, "M 22 89 H 58", "#3C3258", w=3.4, op=0.8, clip=body)
    I(g, "M 36 104 C 54 102 68 96 76 84", "#3C3258", w=2.8, op=0.55)
    # Elongated carved stone ear on the right side of the head
    P(g, rr(74, 48, 12, 34, 4.5), "rock", sh=True)
    I(g, "M 79 55 V 75", "#3C3258", w=2.4, op=0.55)


@sym("1faa7", "placard: a pearl rectangular protest sign with a red header bar and three plum ruled text lines, mounted on a wooden stick with lengthwise grain")
def _(g):
    P(g, rr(58, 70, 12, 50, 3), "wood", sh=True)
    I(g, "M 61.7 70 V 124 M 66.3 70 V 124", RAMPS["wood"]["deep"], w=1, op=0.27, clip=rr(58, 70, 12, 50, 3))
    P(g, rr(10, 12, 108, 64, 8), "pearl", hem=True, shadow=RAMPS["wood"]["deep"], bbox=(10, 12, 118, 76), gloss=True)
    P(g, rr(18, 20, 92, 10, 4), "red", sh=False, flat=True)
    for y, x1 in ((40, 106), (52, 100), (64, 78)):
        I(g, f"M 22 {y} H {x1}", "#3B1A2E", w=3.4, op=0.75)


@sym("1faaa", "identification card: a pearl ID card with a blue header band, a tan portrait head-and-shoulders photo on the left and several ruled data lines with a gold contact chip on the right")
def _(g):
    # spec 12.10: the card starts under the blue header
    P(g, rpoly([(6, 41), (122, 41), (122, 106), (6, 106)], [0, 0, 10, 10]), "pearl", hem=True, bbox=(6, 22, 122, 106), gloss=True)
    P(g, "M 6 32 Q 6 22 16 22 H 112 Q 122 22 122 32 V 44 H 6 Z", "blue", sh=False, flat=True)
    P(g, rr(16, 54, 36, 42, 5), "glass", sh=False)
    P(g, circ(34, 69, 9), "skin", sh=False)
    P(g, "M 20 96 C 20 82 48 82 48 96 Z", "skin", sh=False, clip=rr(16, 54, 36, 42, 5))
    for y, x1 in ((60, 108), (72, 100), (84, 88)):
        I(g, f"M 62 {y} H {x1}", PAGE, w=3.2)
    chip = rr(96, 86, 16, 12, 3)
    P(g, chip, "gold", sh=False, flat=True)
    I(g, "M 101.5 84 V 100 M 106.5 84 V 100 M 94 92 H 101.5 M 106.5 92 H 114", RAMPS["gold"]["deep"], w=1, op=0.55, clip=chip)
