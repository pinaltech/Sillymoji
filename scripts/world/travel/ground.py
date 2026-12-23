"""Ground transport (50): cars, buses, trucks, trains, two-wheelers and road furniture."""
import math
from objlib import *
from reg import sym
from travel.build import cross_d_


def ground(g, cx=64, w=54, y=111):
    pass  # spec 12.8: no floating whole-glyph drop shadows


def wheel(g, cx, cy, r=12, rim="steel"):
    P(g, circ(cx, cy, r), "slate", sh=True, bbox=(cx - r, cy - r, cx + r, cy + r))
    P(g, circ(cx, cy, r * 0.56), rim, sh=False, bbox=(cx - r, cy - r, cx + r, cy + r))
    I(g, Shape().disc(cx, cy, r * 0.17), "#5C678F")


def arch(g, cx, cy, r, clip=None):
    # Wheel-well cutout strictly inside the vehicle body above/around the wheel axle (never below tire)
    I(g, circ(cx, cy, r + 3), "#26111F", op=0.88, clip=clip)


def lights(g, front_x, tail_x, y=68):
    P(g, rr(front_x, y, 8, 9, 3), "yellow", sh=False, flat=True)
    P(g, rr(tail_x, y, 8, 9, 3), "red", sh=False, flat=True)


CAB = "M 26 62 L 41 40 Q 44 35 50 35 H 84 Q 90 35 94 40 L 110 62 Z"


def taxi_sign(g, x, y, w, h):
    P(g, rr(x, y, w, h, 4), "pearl", hem=True, sh=True)
    I(g, Shape().glyphs("TAXI", x + w / 2, y + h / 2, h * 0.52, grow=0.5), INKC)


def sedan(g, body, roof_sign=None, stripe=None, tall=0, bar=None):
    ground(g)
    hull = rr(6, 60, 116, 32, 14)
    P(g, hull, body, gloss=True, bbox=(6, 35 - tall, 122, 92))
    cab = f"M 26 62 L 41 {40 - tall} Q 44 {35 - tall} 50 {35 - tall} H 84 Q 90 {35 - tall} 94 {40 - tall} L 110 62 Z"
    P(g, cab, body, sh=False, bbox=(6, 35 - tall, 122, 92))
    if stripe:
        P(g, rr(8, 72, 112, 6, 3), stripe, sh=False, flat=True)
    t = tall
    P(g, Shape().fill(rpoly([(38, 58), (47, 43 - t), (62, 43 - t), (62, 58)], 3)).fill(rpoly([(67, 58), (67, 43 - t), (82, 43 - t), (91, 58)], 3)), "glass", sh=False, crown=0.5)
    I(g, "M 64.5 60 V 88", "#26111F", w=1.4, op=0.3)
    I(g, rr(54, 70, 8, 2.6, 1.3), "#26111F", op=0.35)
    lights(g, 7, 113)
    arch(g, 36, 92, 12, clip=hull), arch(g, 94, 92, 12, clip=hull)
    wheel(g, 36, 92), wheel(g, 94, 92)
    if roof_sign:
        P(g, rr(52, 24, 24, 11, 3), roof_sign, sh=True, flat=False)
    if bar:
        P(g, rr(52, 26, 24, 8, 3), "red", sh=False, flat=True)
        P(g, rr(64, 26, 12, 8, 3), "blue", sh=False, flat=True)


@sym("1f697", "automobile: a red sedan in left-facing side view with sky-glass windows, yellow headlight, red tail light and two dark wheels")
def _(g):
    sedan(g, "red")


@sym("1f695", "taxi: a yellow sedan in side view with a lit roof sign, a black chequer stripe and sky-glass windows")
def _(g):
    sedan(g, "yellow", stripe="plum")
    taxi_sign(g, 48, 20, 32, 14)


@sym("1f693", "police car: a blue-and-white sedan in side view with a red-and-blue light bar on the roof")
def _(g):
    sedan(g, "blue", stripe="pearl", bar=True)


@sym("1f699", "sport utility vehicle: a teal tall-bodied side view with a roof rack, big sky-glass windows and large wheels")
def _(g):
    ground(g)
    hull = rr(6, 56, 116, 36, 12)
    P(g, hull, "teal", gloss=True, bbox=(6, 28, 122, 92))
    P(g, "M 22 58 L 36 34 Q 39 30 45 30 H 96 Q 102 30 106 36 L 114 58 Z", "teal", sh=False, bbox=(6, 28, 122, 92))
    P(g, Shape().fill(rpoly([(34, 54), (42, 37), (58, 37), (58, 54)], 3)).fill(rpoly([(63, 54), (63, 37), (82, 37), (82, 54)], 3)).fill(rpoly([(87, 54), (87, 37), (96, 37), (104, 54)], 3)), "glass", sh=False)
    P(g, Shape().fill(rr(46, 25, 5, 7, 1.5)).fill(rr(89, 25, 5, 7, 1.5)), "steel", sh=False)
    P(g, rr(40, 22, 60, 5, 2.5), "steel", sh=False)
    lights(g, 7, 113, 62)
    arch(g, 34, 92, 14, clip=hull), arch(g, 96, 92, 14, clip=hull)
    wheel(g, 34, 92, 14), wheel(g, 96, 92, 14)


@sym("1f6fb", "pickup truck: an orange side view with a glass cab at the left, an open-topped cargo bed with side walls at the right and big wheels")
def _(g):
    ground(g)
    hull = rr(6, 62, 116, 30, 10)
    P(g, hull, "orange", gloss=True, bbox=(6, 36, 122, 92))
    P(g, "M 12 64 L 28 40 Q 31 36 37 36 H 62 Q 67 36 70 42 L 76 64 Z", "orange", sh=False, bbox=(6, 36, 122, 92))
    P(g, rpoly([(24, 60), (33, 43), (48, 43), (48, 60)], 3), "glass", sh=False)
    P(g, rpoly([(53, 60), (53, 43), (62, 43), (68, 60)], 3), "glass", sh=False)
    P(g, rr(72, 52, 50, 20, 5), "orange", sh=False, bbox=(6, 36, 122, 92))
    I(g, rr(78, 52, 40, 6, 3), "#7A2A2E", op=0.85)
    P(g, rr(76, 57, 46, 4, 2), "orange", sh=False, flat=True)
    I(g, "M 75 60 V 88", "#7A2A2E", w=1.8, op=0.45)
    lights(g, 7, 113, 68)
    arch(g, 34, 92, 12, clip=hull), arch(g, 98, 92, 12, clip=hull)
    wheel(g, 34, 92), wheel(g, 98, 92)


@sym("1f3ce", "racing car: a low red wedge in side view with a small cockpit, a white race number roundel, front and rear wings and big wheels")
def _(g):
    g.xf = T(0, -12)
    L(g, "M 106 50 L 108 82 M 115 50 L 114 82", 5, "slate", sh=False)
    P(g, "M 6 92 Q 8 78 26 74 L 52 62 Q 62 50 80 52 L 92 66 L 112 70 Q 122 72 122 92 Z", "red", bbox=(6, 50, 122, 92), gloss=True)
    P(g, rpoly([(58, 62), (68, 52), (82, 54), (88, 66), (66, 66)], 3), "glass", sh=False)
    P(g, circ(66, 80, 8.5), "pearl", sh=False, hem=True)
    I(g, Shape().glyphs("7", 66, 80, 8, grow=0.3), INKC)
    P(g, rpoly([(99, 42), (122, 40), (122, 52), (101, 52)], 3), "slate", sh=True)
    P(g, rr(8, 84, 22, 5, 2.5), "yellow", sh=False, flat=True)
    wheel(g, 41, 94, 15), wheel(g, 98, 94, 16)
    P(g, rr(5, 89, 24, 8, 3.5), "slate", sh=True)
    g.xf = None


def van_body(g, ramp, x=6, w=116, h=50, top=40, r=14):
    P(g, rr(x, top, w, h, r), ramp, gloss=True)


@sym("1f691", "ambulance: a white van in side view with a red stripe, a red cross, a red-blue roof light and sky-glass cab window")
def _(g):
    ground(g)
    hull = rr(6, 40, 116, 56, 14)
    P(g, hull, "pearl", hem=True, gloss=True)
    P(g, rr(8, 76, 112, 7, 3), "red", sh=False, flat=True)
    P(g, rpoly([(14, 70), (22, 48), (42, 48), (42, 70)], 3), "glass", sh=False)
    P(g, cross_d_(80, 58, 12, 4.6), "red", sh=False, gloss=True)
    P(g, rr(46, 28, 26, 11, 4), "red", sh=True)
    P(g, rr(59, 28, 13, 11, 4), "blue", sh=False)
    lights(g, 7, 113, 66)
    arch(g, 34, 96, 12, clip=hull), arch(g, 96, 96, 12, clip=hull)
    wheel(g, 34, 96), wheel(g, 96, 96)


@sym("1f692", "fire engine: a red truck in side view with a cab window, a pearl ladder on the roof, a white stripe and gold hose reel")
def _(g):
    ground(g)
    hull = rr(6, 46, 116, 50, 10)
    P(g, hull, "red", gloss=True)
    P(g, rr(6, 46, 38, 50, 10), "red", sh=False)
    P(g, rpoly([(14, 66), (20, 52), (38, 52), (38, 66)], 3), "glass", sh=False)
    P(g, rr(8, 80, 112, 5, 2.5), "pearl", sh=False, hem=True)
    ladder = Shape().fill(rr(50, 30, 68, 4.0, 1.8)).fill(rr(50, 41, 68, 4.0, 1.8))
    for x in range(54, 114, 8):
        ladder.fill(rr(x, 32, 3.4, 12, 1.2))
    P(g, ladder, "storm", hem=True, sh=False, bbox=(50, 30, 118, 45))
    P(g, circ(84, 66, 10), "gold", sh=False)
    I(g, Shape().ring(84, 66, 5, 2.4), "#A64E29")
    P(g, rr(14, 38, 14, 8, 3), "yellow", sh=False, flat=True)
    lights(g, 7, 113, 72)
    arch(g, 32, 96, 12, clip=hull), arch(g, 96, 96, 12, clip=hull)
    wheel(g, 32, 96), wheel(g, 96, 96)


@sym("1f69a", "delivery truck: a blue cab at the left with a glass window and a big pearl cargo box with a blue stripe at the right")
def _(g):
    ground(g)
    box = rr(42, 28, 80, 68, 6)
    cab = rr(6, 48, 42, 48, 10)
    P(g, box, "pearl", hem=True, bbox=(42, 28, 122, 96))
    P(g, rr(46, 60, 72, 8, 3), "blue", sh=False, flat=True)
    P(g, cab, "blue", gloss=True)
    P(g, rpoly([(12, 70), (20, 55), (40, 55), (40, 70)], 3), "glass", sh=False)
    lights(g, 7, 113, 76)
    arch(g, 30, 96, 12, clip=cab), arch(g, 98, 96, 12, clip=box)
    wheel(g, 30, 96), wheel(g, 98, 96)


@sym("1f69b", "articulated lorry: an orange cab with a glass window at the left coupled to a very long pearl trailer with an orange stripe")
def _(g):
    ground(g)
    trailer = rr(38, 32, 84, 62, 4)
    cab = rr(5, 46, 40, 50, 10)
    P(g, trailer, "pearl", hem=True, bbox=(38, 32, 122, 94))
    P(g, rr(42, 58, 76, 7, 3), "orange", sh=False, flat=True)
    P(g, cab, "orange", gloss=True)
    P(g, rpoly([(10, 70), (17, 54), (38, 54), (38, 70)], 3), "glass", sh=False)
    P(g, rr(30, 34, 5, 16, 2), "steel", sh=False)
    lights(g, 6, 114, 80)
    arch(g, 26, 96, 12, clip=cab)
    I(g, rr(65, 81, 56, 30, 15), "#26111F", op=0.88, clip=trailer)
    wheel(g, 26, 96, 12), wheel(g, 80, 96, 12), wheel(g, 106, 96, 12)


@sym("1f69c", "tractor: a green side view with a glass cab at the right, a long hood with a steel exhaust, a huge rear wheel and a small front wheel")
def _(g):
    ground(g)
    P(g, rr(8, 62, 62, 28, 8), "green", gloss=True)
    P(g, rr(16, 42, 5, 24, 2), "steel", sh=False)
    P(g, rr(58, 36, 52, 52, 6), "green", sh=True)
    P(g, rr(64, 42, 40, 30, 5), "glass", sh=False)
    P(g, rr(54, 30, 62, 8, 4), "green", sh=False)
    wheel(g, 28, 96, 14, "yellow")
    wheel(g, 94, 84, 26, "yellow")


def bus_side(g, ramp, trim, n=3, x=6, w=116, top=32, glass_h=22):
    ground(g)
    hull = rr(x, top, w, 100 - top, 14)
    P(g, hull, ramp, gloss=True)
    P(g, rpoly([(x + 4, top + 12), (x + 8, top + 7), (x + 19, top + 7), (x + 19, top + 36), (x + 4, top + 36)], 3), "glass", sh=False)
    x0 = x + 44
    ww = (x + w - 6 - x0 + 4) / n
    P(g, sum((Shape().fill(rr(x0 + i * ww, top + 10, ww - 4, glass_h, 4)) for i in range(n)), Shape()), "glass", sh=False)
    rail_door(g, x + 23, top + 8, 18, 98 - top - 8)
    P(g, rr(x + 43, top + 40, w - 45, 8, 3), trim, sh=False, flat=True)
    P(g, rr(x + 2, top + 40, 19, 8, 3), trim, sh=False, flat=True)
    lights(g, x + 1, x + w - 9, 80)
    arch(g, x + 20, 98, 12, clip=hull), arch(g, x + w - 24, 98, 12, clip=hull)
    wheel(g, x + 20, 98), wheel(g, x + w - 24, 98)


@sym("1f68c", "bus: a blue city bus in side view with a windscreen at the front, a framed door, a row of sky-glass windows, a pearl stripe and two wheels")
def _(g):
    bus_side(g, "blue", "pearl")


@sym("1f68e", "trolleybus: a teal bus with a front windscreen, a framed door, sky-glass windows and two long steel trolley poles reaching up to an overhead wire")
def _(g):
    bus_side(g, "teal", "pearl", top=38)
    I(g, "M 76 40 L 56 12 M 88 40 L 72 12", "#5C678F", w=3.4)
    I(g, "M 6 12 H 122", WIRE, w=3)


@sym("1f690", "minibus: a short purple van in side view with a sloped front windscreen at the left, a framed side door, two side windows, a pearl stripe and two wheels")
def _(g):
    ground(g)
    hull = "M 10 72 L 28 39 Q 31 34 38 34 H 104 Q 116 34 116 46 V 88 Q 116 100 104 100 H 22 Q 10 100 10 88 Z"
    P(g, hull, "purple", gloss=True, bbox=(10, 34, 116, 100))
    P(g, rpoly([(18, 68), (31.5, 43), (44, 43), (44, 68)], 3), "glass", sh=False)
    P(g, Shape().fill(rr(73, 43, 17, 23, 4)).fill(rr(94, 43, 17, 23, 4)), "glass", sh=False)
    rail_door(g, 49, 40, 19, 56)
    P(g, rr(70, 72, 44, 8, 3), "pearl", sh=False, flat=True)
    P(g, rr(12, 72, 35, 8, 3), "pearl", sh=False, flat=True)
    lights(g, 11, 107, 82)
    arch(g, 30, 98, 12, clip=hull), arch(g, 94, 98, 12, clip=hull)
    wheel(g, 30, 98), wheel(g, 94, 98)


def front_view(g, ramp, glass_ramp="glass", tall=0, sign=None, bar=False, wide=True):
    ground(g)
    P(g, rr(26, 90, 15, 25, 4), "slate", sh=True)
    P(g, rr(87, 90, 15, 25, 4), "slate", sh=True)
    P(g, rr(22, 22 - tall, 84, 74 + tall, 16), ramp, gloss=True)
    P(g, rr(30, 30 - tall, 68, 32, 9), "glass", sh=False, crown=0.5)
    I(g, "M 64 30 V 62", "#FFFFFF", w=1.8, op=0.6)
    P(g, rr(46, 70, 36, 11, 4), "plum", sh=False, flat=True)
    P(g, circ(34, 74, 7), "cream" if ramp == "yellow" else "yellow", sh=False, flat=True)
    P(g, circ(94, 74, 7), "cream" if ramp == "yellow" else "yellow", sh=False, flat=True)
    P(g, rr(24, 90, 80, 9, 4), "steel", sh=False)
    P(g, rr(15, 50, 7, 14, 3), ramp, sh=False)
    P(g, rr(106, 50, 7, 14, 3), ramp, sh=False)


@sym("1f698", "oncoming automobile: a red car seen from the front with a wide windshield, two yellow headlights, a dark grille and a silver bumper")
def _(g):
    front_view(g, "red")


@sym("1f696", "oncoming taxi: a yellow car seen from the front with a roof sign, a windshield, headlights and a bumper")
def _(g):
    front_view(g, "yellow")
    taxi_sign(g, 46, 8, 36, 15)


@sym("1f694", "oncoming police car: a blue car with a white lower panel seen from the front with a red-and-blue light bar")
def _(g):
    front_view(g, "blue")
    P(g, rr(26, 82, 76, 7, 3), "pearl", sh=False, flat=True)
    P(g, rr(44, 10, 40, 12, 4), "red", sh=True, flat=True)
    P(g, rr(64, 10, 20, 12, 4), "blue", sh=False, flat=True)
    glow(g, 64, 16, 30, "#FF4545", 0.25)


@sym("1f68d", "oncoming bus: a tall pearl-and-orange bus seen from the front with a big windshield, a destination sign and round headlights")
def _(g):
    ground(g)
    P(g, rr(16, 10, 96, 96, 16), "orange", gloss=True)
    P(g, rr(26, 18, 76, 14, 4), "plum", sh=False, flat=True)
    I(g, rr(34, 23, 60, 4, 2), "#FFE03D", op=0.9)
    P(g, rr(24, 36, 80, 38, 8), "glass", sh=False)
    I(g, "M 64 36 V 74", "#FFFFFF", w=1.8, op=0.6)
    P(g, circ(34, 86, 7), "yellow", sh=False, flat=True)
    P(g, circ(94, 86, 7), "yellow", sh=False, flat=True)
    P(g, rr(48, 82, 32, 12, 4), "plum", sh=False, flat=True)
    P(g, rr(22, 98, 84, 8, 3), "steel", sh=False)
    P(g, rr(22, 104, 16, 12, 3), "slate", sh=True)
    P(g, rr(90, 104, 16, 12, 3), "slate", sh=True)


@sym("2708", "airplane: a periwinkle-blue airliner seen from above flying up and to the right, with swept wings, tailplane, two blue engines and a dark cockpit window")
def _(g):
    body = dict(highlight="#E3EAFF", core="#AFC0F2", falloff="#7B90D8", deep="#4C5CA8", bounce="#9CA8FF")
    g.xf = mm(R(45, 64, 64), S(0.91, 0.91, 64, 64))
    for x in (33, 95):
        P(g, rr(x - 8, 45, 16, 30, 8), "blue", sh=True)
    sil = Shape()
    for d in ("M 57 46 L 7 78 Q 4 80 4 84 V 91 L 57 77 Z", "M 71 46 L 121 78 Q 124 80 124 84 V 91 L 71 77 Z",
              "M 58 95 L 38 109 Q 36 111 36 113 V 119 L 64 111 Z", "M 70 95 L 90 109 Q 92 111 92 113 V 119 L 64 111 Z"):
        sil.fill(d, 1.5)
    sil.fill(rr(52, 4, 24, 116, 12))
    P(g, sil, body, sh=True, bbox=(4, 4, 124, 120))
    I(g, "M 57 19 Q 64 13 71 19 L 70 25 Q 64 22 58 25 Z", "#262A82", r=1.5)
    I(g, rr(61.5, 94, 5, 24, 2.5), "#2B62F0")
    g.xf = None


@sym("1f6e9", "small airplane: a red single-engine propeller plane seen from above with straight rounded wings, a tapered fuselage, a yellow spinner and a glass canopy, flying up and to the right")
def _(g):
    g.xf = mm(R(45, 64, 64), S(0.9, 0.9, 64, 64))
    P(g, ell(64, 17, 31, 4.5), "slate", sh=False)
    sil = Shape().fill("M 64 16 C 75 16 80 28 79 46 L 70 110 Q 69 117 64 117 Q 59 117 58 110 L 49 46 C 48 28 53 16 64 16 Z")
    sil.fill(rr(5, 41, 118, 25, 11)).fill(rr(36, 95, 56, 17, 8))
    P(g, sil, "red", sh=True, bbox=(5, 16, 123, 117))
    for x in (18, 102):
        I(g, rr(x, 42, 8, 23, 1), "#FBFAFF")
    P(g, "M 64 36 C 71 36 73 44 72 54 Q 71 62 64 62 Q 57 62 56 54 C 55 44 57 36 64 36 Z", "glass", sh=True, crown=0.8)
    P(g, "M 64 7 C 70 9 73 15 73 21 H 55 C 55 15 58 9 64 7 Z", "yellow", sh=True)
    g.xf = None


def plane_side(g):
    """Airliner in side view, nose to the right, level; the caller tilts it."""
    P(g, "M 70 52 L 48 24 C 47 22 48 20 51 20 L 58 20 L 88 50 Z", "storm", sh=False, bbox=(47, 20, 88, 52))
    P(g, "M 22 50 L 8 22 C 7 19 9 17 12 17 L 20 17 L 44 46 Z", "blue", sh=False, bbox=(7, 17, 44, 50))
    hull = "M 14 47 C 34 42 70 41 96 42 C 110 43 121 50 122 56 C 122 62 112 66 98 67 L 44 67 C 30 66 18 58 12 51 C 11 49 12 47.5 14 47 Z"
    P(g, hull, "pearl", hem=True, bbox=(11, 41, 122, 67), gloss=False, crown=0.7)
    I(g, "M 14 57 C 50 60 90 60 122 57 L 122 61 C 90 64 50 64 24 62 Z", "#3DA0FF", op=0.85, clip=hull)
    P(g, "M 101 46.5 C 107 47 112 49.5 114 53 L 102 53 C 100 53 99 51.5 99 50 C 99 48 99.6 46.4 101 46.5 Z", "navy", sh=False, flat=True)
    dots = Shape()
    for x in range(42, 94, 7):
        dots.fill(rr(x, 49, 3.8, 4.8, 1.8))
    I(g, dots, "#3A5FC8", op=0.85)
    P(g, "M 12 50 L 2 42 C 1 40 2 39 4 39 L 12 39 L 32 50 Z", "storm", sh=False, bbox=(1, 39, 32, 50))
    P(g, rr(60, 70, 21, 11, 5.5), "blue", sh=False, bbox=(60, 70, 81, 81), gloss=False)
    P(g, "M 82 59 L 40 88 C 38 90 34 90 33 87 L 33 84 L 56 58 C 64 56 76 56 82 59 Z", "storm", hem=True, bbox=(33, 56, 82, 90), gloss=False, crown=0.6)


def runway(g):
    P(g, rr(6, 104, 116, 14, 4), "slate", sh=False)
    for x in range(14, 112, 22):
        I(g, rr(x, 109.6, 12, 3, 1.5), "#E6EAF8")


@sym("1f6eb", "airplane departure: a white airliner in side view climbing away to the upper right, nose up, above a dark runway with white centre dashes")
def _(g):
    runway(g)
    g.xf = mm(T(1, -1), mm(R(-24, 64, 54), S(0.92, 0.92, 64, 54)))
    plane_side(g)
    g.xf = None


@sym("1f6ec", "airplane arrival: a white airliner in side view descending to the lower right, nose down, toward a dark runway with white centre dashes")
def _(g):
    runway(g)
    g.xf = mm(T(0, -4), mm(R(20, 64, 54), S(0.92, 0.92, 64, 54)))
    plane_side(g)
    g.xf = None


# ----------------------------------------------------------------- trains
def rails(g, y=110, x=6, w=116):
    I(g, rr(x, y, w, 3.4, 1.7), "#5C678F")
    for x in range(10, 120, 14):
        I(g, rr(x, y + 3.4, 7, 3.4, 1), "#6E3A26", op=0.7)


def wheels_small(g, xs, y=None, r=7):
    y = 110 - r if y is None else y
    for x in xs:
        P(g, circ(x, y, r), "slate", sh=True)
        P(g, circ(x, y, r * 0.5), "steel", sh=False)


def bogies(g, spans, top):
    for x0, x1 in spans:
        P(g, rr(x0, top, x1 - x0, 101 - top, 3), "slate", sh=False)


WIRE = "#7682B4"


def rail_door(g, x, y, w, h):
    P(g, rr(x, y, w, h, 3), "steel", sh=True)
    P(g, rr(x + 2.5, y + 2.5, w - 5, h - 4, 2), "pearl", sh=False)
    P(g, rr(x + 4, y + 5, w - 8, h * 0.36, 2.5), "glass", sh=False)
    I(g, rr(x + w - 7.5, y + h * 0.66, 3, 8, 1.5), "#5C678F")


def train_windows(g, n, x0, x1, y, h):
    w = (x1 - x0) / n
    P(g, sum((Shape().fill(rr(x0 + i * w, y, w - 4, h, 3)) for i in range(n)), Shape()), "glass", sh=False)


@sym("1f683", "railway car: a pearl carriage in side view with a blue stripe, a row of glass windows, a framed door and bogie wheels on the rail")
def _(g):
    g.xf = T(0, -10)
    rails(g)
    P(g, rr(6, 30, 116, 64, 12), "pearl", hem=True, gloss=True)
    train_windows(g, 4, 16, 94, 42, 18)
    rail_door(g, 95, 40, 20, 52)
    P(g, rr(8, 66, 112, 10, 3), "blue", sh=False, flat=True)
    bogies(g, ((14, 44), (84, 114)), 92)
    wheels_small(g, (22, 36, 92, 106))
    g.xf = None


@sym("1f684", "high-speed train: a white aerodynamic train with a long pointed nose at the left, a blue stripe and a dark cab window")
def _(g):
    g.xf = T(0, -15)
    rails(g)
    hull = "M 4 90 C 6 70 30 46 66 42 H 114 Q 124 42 124 52 V 90 Q 124 96 118 96 H 10 Q 4 96 4 90 Z"
    bogies(g, ((24, 52), (88, 116)), 95)
    P(g, hull, "pearl", hem=True, gloss=True, bbox=(4, 42, 124, 96))
    P(g, rr(0, 82, 128, 14, 0), "blue", sh=False, flat=True, clip=hull)
    P(g, "M 22 66 C 30 54 44 49 62 48 V 66 Z", "navy", sh=False, flat=True)
    train_windows(g, 4, 70, 116, 52, 14)
    wheels_small(g, (32, 44, 96, 108), r=6.5)
    g.xf = None


@sym("1f685", "bullet train: a white train with a very long smooth snout at the left, an orange-and-blue lower stripe and rows of windows")
def _(g):
    g.xf = T(0, -16)
    rails(g)
    hull = "M 4 92 C 6 72 52 48 84 44 H 116 Q 124 44 124 52 V 92 Q 124 98 118 98 H 10 Q 4 98 4 92 Z"
    bogies(g, ((28, 60), (88, 116)), 96)
    P(g, hull, "pearl", hem=True, gloss=True, bbox=(4, 44, 124, 98))
    P(g, rr(0, 84, 128, 14, 0), "blue", sh=False, flat=True, clip=hull)
    P(g, rr(0, 77, 128, 4.5, 0), "orange", sh=False, flat=True, clip=hull)
    P(g, "M 40 64 C 52 54 66 50 80 50 L 80 64 H 40 Z", "navy", sh=False, flat=True)
    train_windows(g, 3, 86, 120, 54, 14)
    wheels_small(g, (36, 52, 96, 108), r=6)
    g.xf = None


@sym("1f686", "train seen from the front: a pearl train nose with a big glass windscreen, a blue stripe, two round yellow headlamps and rails converging below")
def _(g):
    I(g, "M 30 122 L 56 98 M 98 122 L 72 98", "#5C678F", w=3)
    P(g, rr(26, 10, 76, 96, 20), "pearl", hem=True, gloss=True)
    P(g, rr(34, 20, 60, 36, 10), "glass", sh=False)
    I(g, "M 64 20 V 56", "#FFFFFF", w=1.8, op=0.6)
    P(g, rr(26, 68, 76, 9, 3), "blue", sh=False, flat=True)
    P(g, circ(42, 88, 7), "yellow", sh=False, flat=True)
    P(g, circ(86, 88, 7), "yellow", sh=False, flat=True)
    P(g, rr(52, 84, 24, 8, 3), "slate", sh=False, flat=True)


@sym("1f687", "metro: a blue train nose emerging from a dark arched tunnel with glowing headlights and rails converging toward the viewer")
def _(g):
    P(g, "M 12 118 V 50 C 12 20 36 8 64 8 C 92 8 116 20 116 50 V 118 Z", "slate", bbox=(12, 8, 116, 118), crown=0.2)
    P(g, "M 22 118 V 52 C 22 28 40 18 64 18 C 88 18 106 28 106 52 V 118 Z", "plum", sh=False, flat=True)
    glow(g, 64, 80, 44, "#FFFCE0", 0.35)
    P(g, rr(34, 46, 60, 60, 14), "blue", gloss=True)
    P(g, rr(40, 52, 48, 22, 8), "glass", sh=False)
    P(g, circ(46, 88, 5.5), "yellow", sh=False, flat=True)
    P(g, circ(82, 88, 5.5), "yellow", sh=False, flat=True)
    I(g, "M 24 120 L 44 108 M 104 120 L 84 108", "#9CA8FF", w=3)


@sym("1f688", "light rail: a short pearl tram train with a teal stripe, rounded ends, a diamond pantograph on the roof and glass windows")
def _(g):
    g.xf = T(0, -4)
    rails(g)
    I(g, "M 6 18 H 122", WIRE, w=3)
    I(g, "M 58 18 L 70 30 L 82 18", "#5C678F", w=2.4)
    I(g, "M 70 30 V 34", "#5C678F", w=3)
    bogies(g, ((20, 48), (80, 108)), 93)
    P(g, rr(6, 34, 116, 60, 18), "pearl", hem=True, gloss=True)
    P(g, rr(8, 66, 112, 10, 3), "teal", sh=False, flat=True)
    train_windows(g, 5, 16, 108, 44, 18)
    wheels_small(g, (28, 40, 88, 100))
    g.xf = None


@sym("1f68a", "tram: a red tram in side view with a pearl stripe, glass windows, a zig-zag pantograph and an overhead wire")
def _(g):
    g.xf = T(0, -2)
    rails(g)
    I(g, "M 6 14 H 122", WIRE, w=3)
    I(g, "M 52 14 L 64 24 L 76 14 M 64 24 V 34", "#5C678F", w=2.6)
    bogies(g, ((20, 48), (80, 108)), 93)
    P(g, rr(6, 34, 116, 60, 14), "red", gloss=True)
    P(g, rr(8, 72, 112, 8, 3), "pearl", sh=False, hem=True)
    train_windows(g, 5, 16, 108, 44, 20)
    wheels_small(g, (28, 40, 88, 100))
    g.xf = None


@sym("1f68b", "tram car: a green tram in side view with big glass windows, a pearl roof band, a framed door and a trolley pole reaching to the wire")
def _(g):
    g.xf = T(0, -2)
    rails(g)
    I(g, "M 6 14 H 122", WIRE, w=3)
    I(g, "M 84 38 L 70 14", "#5C678F", w=3)
    bogies(g, ((22, 50), (78, 106)), 95)
    P(g, rr(10, 34, 108, 62, 16), "green", gloss=True)
    P(g, rr(14, 36, 100, 8, 4), "pearl", sh=False, hem=True)
    train_windows(g, 3, 18, 90, 50, 22)
    rail_door(g, 91, 47, 20, 47)
    wheels_small(g, (30, 42, 86, 98))
    g.xf = None


@sym("1f69d", "monorail: a pearl train with a purple stripe straddling a long rose-violet concrete beam carried on a single pillar")
def _(g):
    g.xf = T(0, -10)
    P(g, rr(52, 96, 24, 30, 3), "rock", sh=True)
    P(g, rr(6, 82, 116, 16, 5), "rock", sh=True)
    body = "M 16 72 C 18 54 36 34 66 32 H 102 Q 112 32 112 42 V 76 Q 112 82 106 82 H 22 Q 16 82 16 72 Z"
    for x in (24, 82):
        P(g, rr(x, 76, 24, 18, 5), "slate", sh=True)
    P(g, body, "pearl", hem=True, gloss=True, bbox=(16, 32, 112, 82))
    P(g, rr(0, 66, 128, 7, 0), "purple", sh=False, flat=True, clip=body)
    P(g, "M 29 57 C 37 46 48 40 60 40 V 57 Z", "navy", sh=False, flat=True)
    train_windows(g, 3, 66, 108, 42, 15)
    g.xf = None


@sym("1f69e", "mountain railway: a red carriage climbing an inclined rack track up a green hillside, with a snow-capped peak behind")
def _(g):
    P(g, rpoly([(5, 108), (27, 8), (84, 92)], 5), "rock", sh=True)
    P(g, "M 27 8 Q 29 10 45 34 L 38 31 L 31 40 L 24 32 L 19 36 L 24.5 12 Q 25.5 8 27 8 Z", "pearl", hem=True, sh=False)
    P(g, "M 5 112 C 5 106 9 105 14 102.5 L 110 56 C 118 52 122 70 122 92 C 122 112 118 120 106 120 H 18 C 9 120 5 118 5 112 Z", "green", bbox=(5, 54, 122, 120))
    L(g, "M 10 105.5 L 112 55.5", 4.6, "steel", sh=False)
    for i in range(10):
        x = 14 + i * 10.4
        y = 105.5 - (x - 10) * 0.49
        I(g, f"M {f(x)} {f(y + 3)} l 3 6", "#6E3A26", w=3.6)
    g.xf = mm(T(70.5, 78), mm(R(-26.1, 0, 0), S(0.9, 0.9)))
    for x in (-30, -16, 16, 30):
        P(g, circ(x, -8, 7), "slate", sh=True)
        P(g, circ(x, -8, 3), "steel", sh=False)
    P(g, rr(-42, -55, 84, 44, 12), "red", sh=True, gloss=True)
    P(g, rr(-35, -59, 70, 8, 4), "slate", sh=False)
    P(g, Shape().fill(rr(-34, -45, 19, 17, 4)).fill(rr(-9.5, -45, 19, 17, 4)).fill(rr(15, -45, 19, 17, 4)), "glass", sh=False)
    P(g, rr(-42, -23, 84, 6, 2), "pearl", sh=False, flat=True)
    g.xf = None


@sym("1f689", "station: a cream station building with a red gable roof, a clock face, a blue station plaque and a platform with a yellow edge and rails")
def _(g):
    P(g, rr(16, 46, 96, 52, 4), "cream")
    P(g, rpoly([(6, 52), (64, 14), (122, 52)], 5), "red", gloss=True)
    P(g, circ(64, 38, 9), "pearl", sh=False, hem=True)
    I(g, "M 64 38 V 32 M 64 38 H 69", INKC, w=2.2)
    P(g, rr(36, 56, 56, 12, 4), "blue", sh=False, flat=True)
    windows(g, [(24, 74, 14, 18), (90, 74, 14, 18)])
    P(g, "M 54 98 V 82 Q 54 74 64 74 Q 74 74 74 82 V 98 Z", "wood", sh=False)
    P(g, rr(4, 98, 120, 12, 3), "steel")
    P(g, rr(4, 98, 120, 3, 1.5), "yellow", sh=False, flat=True)
    I(g, rr(4, 114, 120, 3, 1.5), "#5C678F")


@sym("1f68f", "bus stop: a large blue sign with a white front view of a bus, standing on a short thick steel post and a grey-violet base")
def _(g):
    P(g, rr(57, 80, 14, 34, 4), "steel", sh=False)
    P(g, rr(36, 108, 56, 12, 5), "rock", sh=True)
    P(g, rr(20, 6, 88, 80, 16), "blue", gloss=True)
    P(g, Shape().fill(rr(34, 34, 8, 14, 3.5)).fill(rr(86, 34, 8, 14, 3.5)).fill(rr(45, 64, 11, 14, 4)).fill(rr(72, 64, 11, 14, 4)), "pearl", sh=False)
    P(g, rr(39, 15, 50, 55, 11), "pearl", sh=True)
    I(g, rr(53, 20, 22, 4, 2), "#2B62F0")
    I(g, rr(45, 28, 38, 22, 5), "#2B62F0")
    I(g, Shape().disc(50, 60, 4.2) + Shape().disc(78, 60, 4.2), "#2B62F0")


@sym("1f6e3", "motorway: a slate road in perspective rising to the horizon between green verges, with yellow edge lines and white dashed centre markings")
def _(g):
    P(g, poly_d([(0, 118), (56, 10), (72, 10), (128, 118)]), "green", sh=False, bbox=(0, 10, 128, 118))
    P(g, poly_d([(10, 118), (56, 10), (72, 10), (118, 118)]), "slate", sh=True, bbox=(10, 10, 118, 118), crown=0.2)
    I(g, "M 16 116 L 57 14 M 112 116 L 71 14", "#FFE03D", w=2.6)
    for i, (y0, y1, w0, w1) in enumerate(((100, 118, 6, 7), (74, 90, 4.4, 5.4), (50, 62, 3, 3.8), (30, 38, 2, 2.4))):
        I(g, poly_d([(64 - w0 / 2, y1), (64 + w0 / 2, y1), (64 + w1 / 2 * 0.7, y0), (64 - w1 / 2 * 0.7, y0)]), "#E6EAF8")


@sym("1f6e4", "railway track: two steel rails with brown wooden sleepers running away in perspective over sandy ballast")
def _(g):
    P(g, rpoly([(4, 118), (54, 8), (74, 8), (124, 118)], 3), "sand", bbox=(4, 8, 124, 118), sh=True)
    y = 110.0
    while y > 11:
        half = 6 + 32 * (y - 8) / 110
        h = half * 0.17 + 0.6
        P(g, rr(64 - half * 1.28, y - h, half * 2.56, h, min(1.5, h / 3)), "wood", sh=False)
        y -= half * 0.42
    I(g, "M 26 117 L 58 9 M 102 117 L 70 9", "#5C678F", w=4)
    I(g, "M 26 117 L 58 9 M 102 117 L 70 9", "#D4DDF2", w=1.6, op=0.9)


@sym("1f6e2", "oil drum: a blue barrel with raised steel rings, a pearl label disc with a yellow droplet and a pour spout on the lid")
def _(g):
    P(g, rr(30, 14, 68, 104, 12), "blue", bbox=(30, 14, 98, 118), gloss=True)
    for y in (30, 54, 90, 104):
        P(g, rr(28, y, 72, 6, 3), "steel", sh=False)
    P(g, circ(64, 72, 14), "pearl", sh=False, hem=True)
    P(g, drop_d(64, 74, 6.5), "yellow", sh=False, flat=True)
    P(g, circ(80, 22, 3.6), "steel", sh=False)


@sym("26fd", "fuel pump: a red pump with a glass display, a pearl label, a steel base and a black hose curving up to a nozzle holstered on the right")
def _(g):
    P(g, rr(18, 106, 66, 11, 4), "steel")
    P(g, rr(24, 14, 54, 94, 8), "red", gloss=True)
    P(g, rr(32, 24, 38, 24, 5), "glass", sh=False)
    P(g, rr(36, 28, 30, 8, 2), "pearl", sh=False)
    P(g, circ(51, 70, 9), "pearl", sh=False, hem=True)
    P(g, drop_d(51, 72, 4.4), "red", sh=False, flat=True)
    L(g, "M 76 94 C 104 104 116 84 100 54", 6.5, "plum", sh=False, flat=True)
    L(g, "M 86 50 V 36 L 78 32", 6, "steel", sh=False)
    P(g, rpoly([(82, 38), (102, 40), (106, 58), (92, 60), (82, 50)], 4), "slate", sh=True)
    P(g, rr(75, 44, 15, 20, 4), "steel", sh=True)


@sym("1f6de", "wheel: a black-violet tyre with raised tread ridges around a silver rim with five spokes and a centre hub")
def _(g):
    P(g, circ(64, 64, 56), "slate", bbox=(8, 8, 120, 120))
    for i in range(24):
        a = math.radians(i * 15)
        I(g, f"M {f(64 + 49 * math.cos(a))} {f(64 + 49 * math.sin(a))} L {f(64 + 54 * math.cos(a))} {f(64 + 54 * math.sin(a))}", "#26111F", w=4.4, op=0.8)
    P(g, circ(64, 64, 38), "steel", sh=False, bbox=(26, 26, 102, 102))
    P(g, circ(64, 64, 29), "slate", sh=False, flat=True)
    sh_ = Shape()
    for i in range(5):
        a = math.radians(i * 72 - 90)
        sh_.line(64, 64, 64 + 29 * math.cos(a), 64 + 29 * math.sin(a), 9)
    P(g, sh_, "steel", sh=False)
    P(g, circ(64, 64, 9), "steel", sh=False)
    I(g, Shape().disc(64, 64, 3), "#5C678F")


@sym("1f6a8", "police car light: a glowing red dome siren on a dark base with warm yellow-red flash rays around it")
def _(g):
    glow(g, 64, 62, 56, "#FF4545", 0.35)
    for a in (-155, -125, -90, -55, -25):
        x0, y0 = arc_pt(64, 76, 36, a)
        x1, y1 = arc_pt(64, 76, 48, a)
        I(g, f"M {f(x0)} {f(y0)} L {f(x1)} {f(y1)}", "#FF832B", w=5)
    P(g, rr(26, 88, 76, 18, 5), "slate")
    P(g, "M 32 90 V 66 C 32 36 96 36 96 66 V 90 Z", "red", bbox=(32, 40, 96, 90), gloss=True, crown=0.7, shine=True)
    HL(g, "M 42 78 V 62 Q 44 52 54 48", 4, 0.6)


def lamp(g, cx, cy, ramp, on, r=11):
    if on:
        glow(g, cx, cy, r * 2.6, {"red": "#FF4545", "green": "#3BD466", "yellow": "#FFE03D"}[ramp], 0.5)
        P(g, circ(cx, cy, r), ramp, sh=False, bbox=(cx - r, cy - r, cx + r, cy + r), gloss=True, shine=True)
    else:
        P(g, circ(cx, cy, r), {"red": "plum", "green": "plum", "yellow": "plum"}[ramp], sh=False, flat=True)
        I(g, circ(cx, cy, r), {"red": "#C9164B", "green": "#12A67C", "yellow": "#E38D1E"}[ramp], op=0.3)


@sym("1f6a5", "horizontal traffic light: a dark rounded housing with a dim red lamp, a dim amber lamp and a glowing green lamp")
def _(g):
    P(g, rr(8, 36, 112, 56, 24), "slate", gloss=True)
    lamp(g, 36, 64, "red", False, 13), lamp(g, 64, 64, "yellow", False, 13), lamp(g, 92, 64, "green", True, 13)


@sym("1f6a6", "vertical traffic light: a dark rounded housing with a glowing red lamp on top and dim amber and green lamps below, on a short post")
def _(g):
    P(g, rr(58, 108, 12, 10, 3), "slate", sh=False)
    P(g, rr(34, 6, 60, 104, 24), "slate", gloss=True)
    lamp(g, 64, 28, "red", True, 14), lamp(g, 64, 58, "yellow", False, 14), lamp(g, 64, 88, "green", False, 14)


@sym("1f6d1", "stop sign: a red octagon with softly rounded corners, a pearl inner border and the bold white word STOP")
def _(g):
    pts = [(64 + 58 * math.cos(math.radians(22.5 + 45 * i)), 64 + 58 * math.sin(math.radians(22.5 + 45 * i))) for i in range(8)]
    P(g, rpoly(pts, 10), "red", bbox=(6, 6, 122, 122), gloss=True)
    pts2 = [(64 + 49 * math.cos(math.radians(22.5 + 45 * i)), 64 + 49 * math.sin(math.radians(22.5 + 45 * i))) for i in range(8)]
    I(g, Shape().stroke(rpoly(pts2, 8), 2.6), "#FFFFFF", op=0.9)
    I(g, Shape().glyphs("STOP", 64, 64, 22, grow=1.6), "#FFFFFF")


@sym("1f6a7", "construction barrier: a pearl board with red diagonal stripes on two orange legs and an amber warning lamp on top")
def _(g):
    for x in (22, 94):
        P(g, rr(x, 66, 10, 50, 3), "steel")
    P(g, rr(6, 40, 116, 34, 6), "pearl", hem=True, bbox=(6, 40, 122, 74))
    brd = rr(6, 40, 116, 34, 6)
    for x in range(-10, 130, 28):
        P(g, poly_d([(x, 74), (x + 14, 74), (x + 28, 40), (x + 14, 40)]), "red", sh=False, clip=brd, flat=True)
    glow(g, 64, 26, 24, "#FFB326", 0.5)
    P(g, rr(52, 22, 24, 18, 6), "orange", sh=True)
    P(g, circ(64, 30, 6), "yellow", sh=False, flat=True)


# ----------------------------------------------------------------- two wheelers & small
@sym("1f3cd", "motorcycle: a red bike in left-facing side view with its tank and tail on one frame, a black seat, a steel engine and exhaust, a fork-mounted headlight, handlebar and two big wheels")
def _(g):
    g.xf = T(0, -9)
    for cx in (28, 100):
        L(g, circle_d(cx, 90, 19), 9, "slate", sh=True, bbox=(cx - 23, 67, cx + 23, 113), flat=True)
        P(g, circ(cx, 90, 8), "steel", sh=False)
    L(g, "M 100 90 L 70 80", 8, "steel", sh=False)
    P(g, rr(46, 66, 36, 30, 10), "steel", sh=True)
    I(g, "M 54 80 H 74 M 54 87 H 74", "#5C678F", w=2.6)
    L(g, "M 62 93 L 88 96", 6, "steel", sh=False)
    L(g, "M 86 96 L 114 92", 10, "steel", sh=True)
    L(g, "M 28 90 L 45 46", 8, "steel", sh=True)
    L(g, "M 8.5 80 C 13 66 30 60 46 72", 6, "red", sh=False, flat=True)
    P(g, "M 40 48 C 50 38 68 39 76 52 L 80 56 L 108 52 Q 120 52 118 60 L 102 70 L 84 72 L 76 80 L 58 78 C 52 70 46 62 38 58 Z", "red", bbox=(38, 40, 119, 80), gloss=True)
    P(g, "M 72 52 C 78 46 84 50 92 48 L 106 46 Q 113 46 112 52 Q 111 58 104 58 H 80 Q 74 58 72 52 Z", "slate", sh=True)
    L(g, "M 46 46 L 46 36 L 60 33", 5.5, "slate", sh=False, flat=True)
    P(g, circ(34, 54, 10), "slate", sh=True)
    P(g, circ(32, 54, 7), "yellow", sh=False, flat=True)
    g.xf = None


@sym("1f6f5", "motor scooter: a teal step-through scooter in left-facing side view with one continuous body of leg shield, floorboard and rear cowl, a handlebar with headlight on the steering column, a long seat and small wheels")
def _(g):
    g.xf = T(-2, -7)
    for cx in (28, 100):
        P(g, circ(cx, 98, 15), "slate", sh=True)
        P(g, circ(cx, 98, 7), "steel", sh=False)
    L(g, "M 28 98 L 35 46", 8, "steel", sh=True)
    P(g, "M 29 44 C 45 40 55 52 56 68 L 57 84 H 68 C 68 66 80 57 98 57 C 114 57 122 70 121 92 Q 121 96 116 96 H 114 C 110 79 90 79 85 100 Q 83 103 79 103 H 50 C 44 103 42 98 41 90 C 39 70 34 58 26 52 Z", "teal", bbox=(26, 41, 121, 103), gloss=True)
    L(g, "M 12 92 C 16 80 32 76 44 88", 7, "teal", sh=True, flat=True)
    P(g, rr(66, 47, 50, 13, 6.5), "slate", sh=True)
    L(g, "M 36 37 L 52 33", 7, "slate", sh=False, flat=True)
    P(g, rr(20, 31, 25, 19, 9), "teal", sh=True)
    P(g, circ(22, 40, 7), "yellow", sh=False, flat=True)
    P(g, rr(112, 66, 8, 9, 3), "red", sh=False, flat=True)
    g.xf = None


@sym("1f6fa", "auto rickshaw: a three-wheeler in left-facing side view with a single front wheel under a rounded green nose, a sloped windscreen, an enclosed yellow canvas canopy and an open passenger compartment with a seat")
def _(g):
    P(g, "M 30 68 L 40 28 C 43 18 52 14 64 14 H 100 C 115 14 121 24 121 40 V 70 H 30 Z", "yellow", bbox=(30, 14, 121, 70), gloss=True)
    P(g, "M 10 86 C 10 70 20 62 34 62 H 121 V 88 Q 121 98 111 98 H 46 C 44 76 18 74 10 86 Z", "green", bbox=(10, 62, 121, 98), gloss=True)
    I(g, "M 62 38 Q 62 28 72 28 H 92 Q 102 28 102 38 V 88 H 62 Z", "#3B1A2E")
    P(g, rr(68, 62, 34, 17, 7), "blue", sh=False, clip="M 62 38 Q 62 28 72 28 H 92 Q 102 28 102 38 V 88 H 62 Z")
    P(g, rpoly([(36, 58), (44, 30), (54, 28), (54, 58)], 3), "glass", sh=False)
    P(g, rr(36, 11, 78, 8, 4), "green", sh=False)
    P(g, circ(17, 75, 6), "yellow", sh=False, flat=True)
    P(g, circ(28, 101, 13), "slate", sh=True)
    P(g, circ(28, 101, 6), "steel", sh=False)
    L(g, "M 12 96 C 14 80 40 78 46 96", 6, "green", sh=True, flat=True)
    wheel(g, 95, 98, 17)


@sym("1f6b2", "bicycle: a red diamond frame with thin spoked wheels, black tyres, handlebars, a seat and pedals in side view")
def _(g):
    ground(g)
    for cx in (28, 100):
        L(g, circle_d(cx, 84, 24), 6, "slate", sh=True, bbox=(cx - 27, 57, cx + 27, 111), flat=True)
        for i in range(8):
            a = math.radians(i * 45)
            I(g, f"M {cx} 84 L {f(cx + 22 * math.cos(a))} {f(84 + 22 * math.sin(a))}", "#92A0C4", w=1.2)
        P(g, circ(cx, 84, 4), "steel", sh=False)
    L(g, "M 100 84 L 84 50 L 48 50 L 64 84 Z", 7, "red", sh=True, flat=True)
    L(g, "M 48 50 L 28 84", 5, "steel", sh=False)
    L(g, "M 48 50 L 44 38 H 32", 5, "steel", sh=False)
    L(g, "M 84 50 L 78 40", 4, "steel", sh=False)
    P(g, rr(68, 34, 22, 7, 3.5), "slate", sh=True)
    P(g, circ(64, 84, 9), "steel", sh=False)
    L(g, "M 64 84 L 74 100", 5, "steel", sh=True)
    L(g, "M 67 101 H 82", 6.5, "slate", sh=False, flat=True)
    I(g, Shape().disc(64, 84, 3), "#5C678F")


@sym("1f6f4", "kick scooter: a blue scooter with a thick stem running through a fork into the front wheel, a wide handlebar, a low broad deck and two big yellow-hubbed wheels")
def _(g):
    g.xf = T(-1, -3)
    for cx in (26, 104):
        P(g, circ(cx, 103, 15), "slate", sh=True)
        P(g, circ(cx, 103, 7), "yellow", sh=False)
    L(g, "M 104 103 L 96 92", 8, "steel", sh=False)
    P(g, "M 36 76 L 48 87 H 92 C 96 80 112 80 120 93 L 115 97 C 110 91 103 90 98 98 Q 96 100 92 100 H 46 Q 42 100 39 97 L 32 88 Z", "blue", sh=True, gloss=True)
    L(g, "M 37 76 L 46 22", 10, "blue", sh=True)
    L(g, "M 26 103 L 37 75", 8, "steel", sh=True)
    L(g, "M 28 19 L 66 25", 9, "steel", sh=True)
    L(g, "M 26 19 L 36 20.5 M 57 23.5 L 68 25", 12, "slate", sh=False, flat=True)
    I(g, Shape().disc(26, 103, 2.6), "#A64E29")
    g.xf = None


@sym("1f6f9", "skateboard: a broad orange deck seen at three-quarter view from below on the diagonal, with two silver trucks and four separate yellow wheels")
def _(g):
    g.xf = mm(T(64, 64), R(-40, 0, 0))
    deck = rr(-62, -18, 124, 36, 18)
    P(g, Shape().fill(deck).tf(T(2, 5)), "brick", sh=False, bbox=(-62, -13, 62, 23))
    P(g, deck, "orange", gloss=True, bbox=(-62, -18, 62, 18))
    I(g, "M -20 -17.5 L -2 -17.5 L 14 17.5 L -4 17.5 Z", "#FFE03D", clip=deck)
    I(g, "M 3 -17.5 L 9 -17.5 L 25 17.5 L 19 17.5 Z", "#FFE03D", clip=deck)
    for x in (-37, 37):
        P(g, rr(x - 9, -11, 18, 22, 5), "steel", sh=True)
        P(g, rr(x - 4, -24, 8, 48, 4), "steel", sh=False)
        for y in (-25, 25):
            P(g, rr(x - 12, y - 9, 24, 18, 8), "yellow", sh=True, bbox=(x - 12, y - 9, x + 12, y + 9))
            I(g, Shape().disc(x, y, 3.4), "#A64E29")
    g.xf = None


@sym("1f6fc", "roller skate: a pink boot in left-facing side view with white laces, a steel plate, metallic wheel trucks and four yellow wheels")
def _(g):
    boot = "M 70 22 Q 70 14 78 14 H 104 Q 112 14 112 22 V 80 H 22 C 8 80 8 62 26 60 C 46 57 68 54 70 40 Z"
    P(g, boot, "pink", bbox=(8, 14, 112, 80), gloss=True)
    for x in (30, 52, 80, 102):
        P(g, rr(x - 4, 84, 8, 15, 2), "storm", hem=True, sh=False)
    P(g, rr(14, 79, 100, 7, 3.5), "steel", hem=True, sh=False)
    for x in (30, 52, 80, 102):
        P(g, circ(x, 98, 8), "yellow", sh=True)
        I(g, Shape().disc(x, 98, 2.5), "#E38D1E")
    I(g, "M 44 67 L 52 57 M 57 65 L 64 54 M 74 24 H 94 M 74 34 H 94 M 73 44 H 93", "#FFFFFF", w=3.6, op=0.9)


FRAME = dict(highlight="#D4DDF2", core="#92A0C4", falloff="#6C78A8", deep="#4A5480", bounce="#9CA8FF")


@sym("1f9bd", "manual wheelchair: a blue seat and back on a sturdy frame with a large rear wheel and thick hand rim, a small front caster and a footplate, side view facing left")
def _(g):
    L(g, circle_d(80, 80, 32), 9, "slate", sh=True, bbox=(44, 44, 116, 116), flat=True)
    L(g, circle_d(80, 80, 21.5), 4.5, FRAME, sh=False, flat=True)
    for i in range(6):
        a = math.radians(i * 60 - 90)
        I(g, f"M 80 80 L {f(80 + 21 * math.cos(a))} {f(80 + 21 * math.sin(a))}", "#92A0C4", w=2.6)
    P(g, circ(80, 80, 6), FRAME, sh=False)
    L(g, "M 48 70 V 106", 7, FRAME, sh=False)
    L(g, "M 42 68 L 30 74 L 17 102 H 27", 8, FRAME, sh=True)
    P(g, circ(48, 106, 11), "slate", sh=True)
    P(g, circ(48, 106, 4.5), "steel", sh=False)
    L(g, "M 54 50 H 78 M 58 50 V 66", 7, FRAME, sh=False)
    P(g, rr(38, 62, 52, 13, 6.5), "blue", sh=True)
    P(g, rr(76, 16, 14, 58, 7), "blue", sh=True)
    L(g, "M 82 24 L 102 18", 7.5, "slate", sh=False, flat=True)


@sym("1f9bc", "motorized wheelchair: a blue padded seat and tall back over a drive wheel, a small front caster, a footplate and a joystick on the armrest, side view facing left")
def _(g):
    g.xf = T(7, -2)
    P(g, circ(78, 92, 24), "slate", sh=True)
    P(g, circ(78, 92, 11), "steel", sh=False)
    I(g, Shape().disc(78, 92, 3.6), "#5C678F")
    L(g, "M 46 74 L 20 90", 8, FRAME, sh=False)
    L(g, "M 46 80 L 38 106", 7, FRAME, sh=True)
    P(g, rr(6, 86, 26, 9, 4), "slate", sh=True)
    P(g, circ(38, 106, 10), "slate", sh=True)
    P(g, circ(38, 106, 4), "steel", sh=False)
    P(g, rr(46, 75, 42, 14, 6), FRAME, sh=False)
    P(g, rr(80, 14, 18, 62, 9), "blue", sh=True, gloss=True)
    P(g, rr(40, 64, 54, 15, 7.5), "blue", sh=True, gloss=True)
    L(g, "M 82 48 V 66", 6, FRAME, sh=False)
    L(g, "M 46 45 L 43 32", 5.5, "slate", sh=False, flat=True)
    P(g, circ(42, 28, 7), "red", sh=False, flat=True)
    P(g, rr(38, 43, 54, 10, 5), "slate", sh=True)
    g.xf = None




@sym("1f682", "steam locomotive: a dark violet boiler with a funnel, a red cab with a glass window, red drive wheels, a steel cowcatcher, a yellow lamp and soft periwinkle steam puffs")
def _(g):
    steam = Shape().disc(31, 20, 7.0).disc(42, 15, 8.0).disc(54, 13, 6.5)
    P(g, steam, "storm", hem=True, sh=False, bbox=(24, 7, 61, 27))
    rails(g, x=4, w=120)
    P(g, rpoly([(22, 26), (40, 26), (38, 50), (24, 50)], 3), "slate", sh=True)
    P(g, rr(8, 48, 80, 42, 18), "slate", gloss=True)
    P(g, rr(84, 32, 38, 60, 5), "red", gloss=True)
    P(g, rr(80, 26, 46, 8, 4), "slate", sh=False)
    P(g, rr(92, 42, 22, 18, 4), "glass", sh=False)
    P(g, rr(32, 40, 12, 10, 4), "gold", sh=False)
    P(g, circ(11, 66, 5), "yellow", sh=False, flat=True)
    P(g, poly_d([(6, 96), (28, 96), (28, 110), (4, 110)]), "steel", sh=True)
    P(g, rr(6, 88, 100, 8, 3), "slate", sh=False)
    for cx, r_ in ((46, 14), (72, 14), (102, 15)):
        P(g, circ(cx, 98, r_), "red", sh=True, bbox=(cx - r_, 84, cx + r_, 112))
        P(g, circ(cx, 98, r_ * 0.4), "steel", sh=False)
        I(g, Shape().ring(cx, 98, r_ * 0.7, 1.4), "#FFB58A", op=0.7)
