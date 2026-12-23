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
    P(g, rr(40, 22, 60, 5, 2.5), "steel", sh=False)
    lights(g, 7, 113, 62)
    arch(g, 34, 92, 14, clip=hull), arch(g, 96, 92, 14, clip=hull)
    wheel(g, 34, 92, 14), wheel(g, 96, 92, 14)


@sym("1f6fb", "pickup truck: an orange side view with a glass cab at the left, an open cargo bed at the right and big wheels")
def _(g):
    ground(g)
    hull = rr(6, 62, 116, 30, 10)
    P(g, hull, "orange", gloss=True, bbox=(6, 36, 122, 92))
    P(g, "M 12 64 L 28 40 Q 31 36 37 36 H 62 Q 67 36 70 42 L 76 64 Z", "orange", sh=False, bbox=(6, 36, 122, 92))
    P(g, rpoly([(24, 60), (33, 43), (48, 43), (48, 60)], 3), "glass", sh=False)
    P(g, rpoly([(53, 60), (53, 43), (62, 43), (68, 60)], 3), "glass", sh=False)
    P(g, rr(80, 54, 42, 20, 3), "wood", sh=False)
    P(g, rr(80, 52, 42, 5, 2), "orange", sh=False)
    lights(g, 7, 113, 68)
    arch(g, 34, 92, 12, clip=hull), arch(g, 98, 92, 12, clip=hull)
    wheel(g, 34, 92), wheel(g, 98, 92)


@sym("1f3ce", "racing car: a low red wedge in side view with a small cockpit, a white race number roundel, a rear wing and big wheels")
def _(g):
    ground(g)
    P(g, "M 6 92 Q 8 78 26 74 L 52 62 Q 62 50 80 52 L 92 66 L 112 70 Q 122 72 122 92 Z", "red", bbox=(6, 50, 122, 92), gloss=True)
    P(g, rpoly([(58, 62), (68, 52), (82, 54), (88, 66), (66, 66)], 3), "glass", sh=False)
    P(g, circ(66, 80, 8.5), "pearl", sh=False, hem=True)
    I(g, Shape().glyphs("7", 66, 80, 8, grow=0.3), INKC)
    L(g, "M 108 50 L 112 72 M 115 50 L 117 72", 4.2, "slate", sh=False)
    P(g, rpoly([(100, 44), (122, 42), (122, 52), (102, 52)], 3), "slate", sh=True)
    P(g, rr(8, 84, 22, 5, 2.5), "yellow", sh=False, flat=True)
    wheel(g, 34, 94, 15), wheel(g, 98, 94, 16)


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
    arch(g, 26, 96, 12, clip=cab), arch(g, 82, 96, 12, clip=trailer), arch(g, 104, 96, 12, clip=trailer)
    wheel(g, 26, 96, 12), wheel(g, 82, 96, 12), wheel(g, 104, 96, 12)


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
    P(g, rr(8, 86, 12, 4, 2), "steel", sh=False)


def bus_side(g, ramp, trim, n=5, x=6, w=116, top=32, glass_h=22):
    ground(g)
    h = 100 - top
    hull = rr(x, top, w, h, 14)
    P(g, hull, ramp, gloss=True)
    P(g, rr(x + 2, top + 40, w - 4, 8, 3), trim, sh=False, flat=True)
    ww = (w - 36) / n
    P(g, sum((Shape().fill(rr(x + 10 + i * ww, top + 10, ww - 4, glass_h, 4)) for i in range(n)), Shape()), "glass", sh=False)
    P(g, rr(x + w - 22, top + 10, 14, min(44, h - 20), 4), "glass", sh=False)
    lights(g, x + 1, x + w - 9, 78)
    arch(g, 32, 98, 12, clip=hull), arch(g, 98, 98, 12, clip=hull)
    wheel(g, 32, 98), wheel(g, 98, 98)


@sym("1f68c", "bus: a blue city bus in side view with a row of sky-glass windows, a pearl stripe, a glass door and two wheels")
def _(g):
    bus_side(g, "blue", "pearl")


@sym("1f68e", "trolleybus: a teal bus with sky-glass windows and two long steel trolley poles reaching up to an overhead wire")
def _(g):
    bus_side(g, "teal", "pearl", top=38)
    I(g, "M 60 40 L 40 12 M 66 40 L 50 12", "#5C678F", w=3.4)
    I(g, "M 4 12 H 124", "#3B1A2E", w=2.4)


@sym("1f690", "minibus: a short tall purple van in side view with three sky-glass windows, a pearl stripe and two wheels")
def _(g):
    bus_side(g, "purple", "pearl", n=3, x=14, w=100, top=36)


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


def plane_up(g, body="pearl", accent="blue", prop=False, sc=1.0):
    """Top-down airplane pointing up, centred on (64,64)."""
    wing = "M 58 52 L 6 82 Q 4 88 10 88 L 58 74 Z"
    P(g, wing, body, hem=True, sh=True, bbox=(6, 52, 58, 88))
    P(g, "M 70 52 L 122 82 Q 124 88 118 88 L 70 74 Z", body, hem=True, sh=False, bbox=(70, 52, 122, 88))
    P(g, "M 58 100 L 34 118 Q 32 122 38 122 L 58 112 Z", body, hem=True, sh=False)
    P(g, "M 70 100 L 94 118 Q 96 122 90 122 L 70 112 Z", body, hem=True, sh=False)
    P(g, rr(57, 6, 14, 116, 7), body, hem=True, sh=True, bbox=(57, 6, 71, 122), gloss=True)
    P(g, rr(58.5, 14, 11, 12, 5), "glass", sh=False)
    for x in (22, 106):
        P(g, rr(x - 5, 62 + (6 if x == 22 else 6), 10, 18, 4), accent, sh=False, flat=True)


@sym("2708", "airplane: a white jet seen from above flying up and to the right, with periwinkle-hemmed swept wings, tail fins, blue engines and a glass cockpit")
def _(g):
    g.xf = mm(T(0, 0), mm(R(45, 64, 64), S(0.84, 0.84, 64, 64)))
    plane_up(g)
    g.xf = None


@sym("1f6e9", "small airplane: a white single-engine plane seen from above with short fat straight wings, a red propeller spinner and nose, flying up and to the right")
def _(g):
    g.xf = mm(R(45, 64, 64), S(0.86, 0.86, 64, 64))
    P(g, rr(10, 46, 108, 26, 12), "pearl", hem=True, sh=True)
    P(g, rr(36, 98, 56, 12, 5), "pearl", hem=True, sh=False)
    P(g, rr(52, 12, 24, 104, 12), "pearl", hem=True, sh=True, bbox=(52, 12, 76, 116), gloss=True)
    P(g, rr(56, 34, 16, 16, 6), "glass", sh=False)
    # propeller blades cross the nose and the spinner caps their hub (the bar used to float in front of the nose)
    P(g, rr(30, 11, 68, 5, 2.5), "steel", sh=False)
    P(g, circ(64, 13.5, 7.5), "red", sh=True)
    P(g, rr(14, 52, 8, 14, 3), "red", sh=False, flat=True)
    P(g, rr(106, 52, 8, 14, 3), "red", sh=False, flat=True)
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
def rails(g, y=110):
    I(g, rr(4, y, 120, 3.4, 1.7), "#5C678F")
    for x in range(10, 120, 14):
        I(g, rr(x, y + 3.4, 7, 3.4, 1), "#6E3A26", op=0.7)


def wheels_small(g, xs, y=98, r=7):
    for x in xs:
        P(g, circ(x, y, r), "slate", sh=True)
        P(g, circ(x, y, r * 0.5), "steel", sh=False)


def train_windows(g, n, x0, x1, y, h):
    w = (x1 - x0) / n
    P(g, sum((Shape().fill(rr(x0 + i * w, y, w - 4, h, 3)) for i in range(n)), Shape()), "glass", sh=False)


@sym("1f683", "railway car: a pearl carriage in side view with a blue stripe, a row of glass windows, a sliding door and bogie wheels on the rail")
def _(g):
    rails(g)
    P(g, rr(6, 30, 116, 64, 12), "pearl", hem=True, gloss=True)
    P(g, rr(8, 64, 112, 10, 3), "blue", sh=False, flat=True)
    train_windows(g, 5, 16, 100, 42, 18)
    P(g, rr(101, 40, 13, 45, 3), "glass", sh=False)
    P(g, rr(14, 92, 24, 6, 2), "slate", sh=False)
    P(g, rr(90, 92, 24, 6, 2), "slate", sh=False)
    wheels_small(g, (22, 34, 94, 106))


@sym("1f684", "high-speed train: a white aerodynamic train with a long pointed nose at the left, a blue stripe and a dark cab window")
def _(g):
    rails(g)
    P(g, "M 4 90 C 6 70 30 46 66 42 H 114 Q 124 42 124 52 V 90 Q 124 96 118 96 H 10 Q 4 96 4 90 Z", "pearl", hem=True, gloss=True, bbox=(4, 42, 124, 96))
    P(g, "M 6 82 H 124 V 90 Q 124 96 118 96 H 10 Q 4 96 6 82 Z", "blue", sh=False, flat=True)
    P(g, "M 22 66 C 30 54 44 49 62 48 L 62 62 H 20 Z", "navy", sh=False, flat=True)
    train_windows(g, 4, 70, 116, 52, 14)
    wheels_small(g, (32, 44, 96, 108), 100, 6)


@sym("1f685", "bullet train: a white train with a very long smooth snout at the left, an orange-and-blue lower stripe and rows of windows")
def _(g):
    rails(g)
    P(g, "M 4 92 C 6 72 52 48 84 44 H 116 Q 124 44 124 52 V 92 Q 124 98 118 98 H 10 Q 4 98 4 92 Z", "pearl", hem=True, gloss=True, bbox=(4, 44, 124, 98))
    P(g, "M 5 84 H 124 V 92 Q 124 98 118 98 H 10 Q 4 98 5 84 Z", "blue", sh=False, flat=True)
    P(g, rr(8, 78, 116, 4, 2), "orange", sh=False, flat=True)
    P(g, "M 40 64 C 52 54 66 50 80 50 L 80 64 H 36 Z", "navy", sh=False, flat=True)
    train_windows(g, 3, 86, 120, 54, 14)
    wheels_small(g, (36, 52, 96, 108), 102, 6)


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
    rails(g)
    I(g, "M 4 18 H 124", "#3B1A2E", w=2.4)
    I(g, "M 58 18 L 70 30 L 82 18", "#5C678F", w=2.4)
    I(g, "M 70 30 V 34", "#5C678F", w=3)
    P(g, rr(6, 34, 116, 60, 18), "pearl", hem=True, gloss=True)
    P(g, rr(8, 66, 112, 10, 3), "teal", sh=False, flat=True)
    train_windows(g, 5, 16, 108, 44, 18)
    wheels_small(g, (28, 40, 88, 100), 98, 7)


@sym("1f68a", "tram: a red tram in side view with a pearl stripe, glass windows, a zig-zag pantograph and an overhead wire")
def _(g):
    rails(g)
    I(g, "M 4 14 H 124", "#3B1A2E", w=2.4)
    I(g, "M 52 14 L 64 24 L 76 14 M 64 24 V 34", "#5C678F", w=2.6)
    P(g, rr(6, 34, 116, 60, 14), "red", gloss=True)
    P(g, rr(8, 72, 112, 8, 3), "pearl", sh=False, hem=True)
    train_windows(g, 5, 16, 108, 44, 20)
    wheels_small(g, (28, 40, 88, 100), 98, 7)


@sym("1f68b", "tram car: a green tram in side view with big glass windows, a pearl roof band and a trolley pole reaching to the wire")
def _(g):
    rails(g)
    I(g, "M 4 14 H 124", "#3B1A2E", w=2.4)
    I(g, "M 84 38 L 70 14", "#5C678F", w=3)
    P(g, rr(10, 34, 108, 62, 16), "green", gloss=True)
    P(g, rr(14, 36, 100, 8, 4), "pearl", sh=False, hem=True)
    train_windows(g, 4, 20, 100, 50, 22)
    P(g, rr(100, 48, 12, 44, 3), "glass", sh=False)
    wheels_small(g, (30, 42, 86, 98), 100, 7)


@sym("1f69d", "monorail: a pearl train with a purple stripe gliding along a rose-violet concrete beam on a single pillar")
def _(g):
    P(g, rr(52, 96, 24, 22, 3), "rock", sh=True)
    P(g, rr(4, 86, 120, 12, 5), "rock", sh=True)
    P(g, "M 4 82 C 6 62 28 38 60 36 H 114 Q 124 36 124 46 V 82 Q 124 88 118 88 H 10 Q 4 88 4 82 Z", "pearl", hem=True, gloss=True, bbox=(4, 36, 124, 88))
    P(g, rr(8, 70, 114, 7, 3), "purple", sh=False, flat=True)
    P(g, "M 18 60 C 26 48 40 44 56 44 L 56 58 H 16 Z", "navy", sh=False, flat=True)
    train_windows(g, 4, 62, 114, 46, 14)


@sym("1f69e", "mountain railway: a red-and-pearl train climbing a steep rack track on a slope with sleepers, tilted upward to the right")
def _(g):
    P(g, "M 8 118 V 84 L 120 28 V 118 Z", "green", bbox=(8, 28, 120, 118), sh=True)
    g.xf = R(-24, 64, 70)
    for x in range(0, 140, 10):
        I(g, rr(x - 6, 100, 5, 10, 1.5), "#6E3A26", op=0.85)
    I(g, rr(-10, 98, 160, 4, 2), "#5C678F")
    P(g, rr(14, 56, 100, 42, 10), "red", gloss=True)
    P(g, rr(16, 78, 96, 6, 3), "pearl", sh=False, hem=True)
    P(g, Shape().fill(rr(22, 62, 20, 14, 3)).fill(rr(48, 62, 20, 14, 3)).fill(rr(74, 62, 20, 14, 3)), "glass", sh=False)
    wheels_small(g, (30, 52, 82, 100), 98, 5.5)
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


@sym("1f68f", "bus stop: a steel pole with a blue sign holding a white bus pictogram, standing on a short grey-violet base")
def _(g):
    ground(g, 64, 28)
    P(g, rr(61, 36, 7, 80, 3), "steel")
    P(g, rr(34, 8, 60, 38, 8), "blue", gloss=True)
    P(g, rr(42, 16, 44, 18, 5), "pearl", sh=False)
    P(g, Shape().fill(rr(48, 20, 32, 11, 3)), "blue", sh=False, flat=True)
    I(g, Shape().disc(54, 34, 2.8) + Shape().disc(74, 34, 2.8), "#FFFFFF")
    P(g, rr(46, 108, 36, 8, 3), "rock", sh=True)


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


@sym("26fd", "fuel pump: a red pump with a glass display, a pearl label, a steel base and a black hose curving to a nozzle on the right")
def _(g):
    P(g, rr(18, 106, 66, 11, 4), "steel")
    P(g, rr(24, 14, 54, 94, 8), "red", gloss=True)
    P(g, rr(32, 24, 38, 24, 5), "glass", sh=False)
    P(g, rr(36, 28, 30, 8, 2), "pearl", sh=False)
    P(g, circ(51, 70, 9), "pearl", sh=False, hem=True)
    P(g, drop_d(51, 72, 4.4), "red", sh=False, flat=True)
    L(g, "M 78 52 C 104 54 104 90 90 98", 6.5, "plum", sh=False, flat=True)
    P(g, rpoly([(84, 94), (100, 94), (104, 78), (92, 76)], 3), "steel", sh=False)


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
@sym("1f3cd", "motorcycle: a red-tanked bike in side view with a black seat, a steel engine, a yellow headlight, handlebars and two big wheels")
def _(g):
    ground(g)
    for cx in (28, 100):
        L(g, circle_d(cx, 88, 19), 8, "slate", sh=True, bbox=(cx - 23, 65, cx + 23, 111), flat=True)
        P(g, circ(cx, 88, 8), "steel", sh=False)
    L(g, "M 28 88 L 44 50", 6, "steel", sh=False)
    P(g, rr(50, 72, 34, 18, 5), "steel", sh=True)
    L(g, "M 84 54 L 100 88", 6, "steel", sh=False)
    P(g, "M 44 60 C 44 46 62 44 78 52 L 84 64 L 52 68 Z", "red", bbox=(44, 44, 84, 68), gloss=True)
    P(g, rr(72, 52, 28, 9, 4.5), "slate", sh=True)
    L(g, "M 44 50 L 40 38 H 28", 5, "steel", sh=False)
    P(g, circ(26, 56, 6), "yellow", sh=False, flat=True)
    L(g, "M 62 90 H 112", 5, "steel", sh=False)


@sym("1f6f5", "motor scooter: a teal step-through scooter in side view with a front shield, a flat floor, a cushioned seat, a headlight and small wheels")
def _(g):
    ground(g)
    for cx in (30, 100):
        P(g, circ(cx, 98, 12), "slate", sh=True)
        P(g, circ(cx, 98, 6), "steel", sh=False)
    L(g, "M 30 98 L 38 38", 6, "steel", sh=False)
    L(g, "M 34 38 H 18", 5, "steel", sh=False)
    P(g, "M 36 46 C 46 44 50 54 50 72 L 46 90 L 34 90 C 40 70 34 58 30 52 Z", "teal", sh=True, gloss=True)
    P(g, rr(44, 82, 38, 11, 5), "teal", sh=False)
    P(g, "M 78 80 C 78 58 94 52 108 60 C 114 66 112 82 106 92 H 88 Z", "teal", sh=True, bbox=(78, 52, 114, 92))
    P(g, rr(66, 52, 40, 10, 5), "slate", sh=True)
    P(g, rr(22, 36, 16, 12, 5), "teal", sh=True)
    P(g, circ(24, 42, 5.5), "yellow", sh=False, flat=True)


@sym("1f6fa", "auto rickshaw: a green three-wheeler with a yellow canopy roof, open sides, a front windscreen, a headlight and a small steering bar")
def _(g):
    ground(g)
    P(g, rr(28, 20, 88, 14, 7), "yellow", gloss=True)
    L(g, "M 36 34 V 70 M 106 34 V 70", 4.5, "steel", sh=False)
    hull = rr(8, 62, 112, 34, 14)
    P(g, hull, "green", gloss=True)
    P(g, rr(42, 58, 62, 18, 6), "slate", sh=False)
    P(g, rpoly([(30, 62), (34, 38), (44, 38), (44, 62)], 3), "glass", sh=False)
    P(g, circ(14, 68, 5.5), "yellow", sh=False, flat=True)
    arch(g, 28, 98, 12, clip=hull), arch(g, 94, 98, 12, clip=hull)
    wheel(g, 28, 98, 12), wheel(g, 94, 98, 12)


@sym("1f6b2", "bicycle: a red diamond frame with thin spoked wheels, black tyres, handlebars, a seat and pedals in side view")
def _(g):
    ground(g)
    for cx in (28, 100):
        L(g, circle_d(cx, 84, 24), 6, "slate", sh=True, bbox=(cx - 27, 57, cx + 27, 111), flat=True)
        for i in range(8):
            a = math.radians(i * 45)
            I(g, f"M {cx} 84 L {f(cx + 22 * math.cos(a))} {f(84 + 22 * math.sin(a))}", "#92A0C4", w=1.2)
        P(g, circ(cx, 84, 4), "steel", sh=False)
    L(g, "M 100 84 L 84 50 L 48 50 L 64 84 Z", 5.5, "red", sh=True, flat=True)
    L(g, "M 48 50 L 28 84", 5, "steel", sh=False)
    L(g, "M 48 50 L 44 38 H 32", 5, "steel", sh=False)
    L(g, "M 84 50 L 78 40", 4, "steel", sh=False)
    P(g, rr(68, 34, 22, 7, 3.5), "slate", sh=True)
    P(g, circ(64, 84, 5), "steel", sh=False)
    L(g, "M 58 92 H 72", 5, "slate", sh=False, flat=True)


@sym("1f6f4", "kick scooter: a blue deck with a tall steel stem and horizontal handlebar at the left and two small yellow-rimmed wheels")
def _(g):
    ground(g)
    L(g, "M 34 94 L 38 22", 7, "steel", sh=True)
    L(g, "M 26 22 H 54", 7, "slate", sh=False, flat=True)
    P(g, rr(26, 90, 82, 9, 4.5), "blue", sh=True, gloss=True)
    P(g, circ(32, 106, 9), "slate", sh=True)
    P(g, circ(32, 106, 4), "yellow", sh=False)
    P(g, circ(102, 106, 9), "slate", sh=True)
    P(g, circ(102, 106, 4), "yellow", sh=False)
    P(g, "M 100 90 L 116 84 L 118 90 L 106 99 Z", "blue", sh=False)


@sym("1f6f9", "skateboard: an orange deck with upturned nose and tail, silver trucks and four chunky yellow wheels")
def _(g):
    ground(g, 64, 50)
    for x in (36, 92):
        P(g, rr(x - 11, 75, 22, 7, 2), "steel", hem=True, sh=False)
        P(g, rr(x - 6, 80, 12, 14, 3), "storm", hem=True, sh=False)
        P(g, rr(x - 10, 91, 20, 6, 2), "steel", hem=True, sh=False)
        P(g, circ(x - 8, 94, 8), "yellow", sh=True, flat=False)
        P(g, circ(x + 8, 94, 8), "yellow", sh=False, flat=False)
    P(g, "M 6 58 Q 8 76 26 78 H 102 Q 120 76 122 58 L 114 58 Q 112 70 100 70 H 28 Q 16 70 14 58 Z", "orange", bbox=(6, 58, 122, 78), gloss=True)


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


@sym("1f9bd", "manual wheelchair: a steel-framed chair with a big spoked rear wheel and a small front caster, a blue seat and back, armrest and footrest, side view facing left")
def _(g):
    ground(g)
    L(g, circle_d(76, 78, 28), 6, "slate", sh=True, bbox=(44, 46, 108, 110), flat=True)
    L(g, circle_d(76, 78, 22), 2, "steel", sh=False, flat=True)
    for i in range(8):
        a = math.radians(i * 45)
        I(g, f"M 76 78 L {f(76 + 22 * math.cos(a))} {f(78 + 22 * math.sin(a))}", "#92A0C4", w=1.2)
    P(g, circ(76, 78, 4.5), "steel", sh=False)
    P(g, circ(26, 102, 9), "slate", sh=True)
    P(g, circ(26, 102, 4), "steel", sh=False)
    L(g, "M 62 70 L 34 70 L 22 100", 5, "steel", sh=False)
    L(g, "M 26 102 L 30 78", 4, "steel", sh=False)
    P(g, rr(50, 60, 40, 9, 4.5), "blue", sh=True)
    P(g, rr(82, 22, 9, 46, 4.5), "blue", sh=True)
    L(g, "M 86 24 L 100 18", 5, "steel", sh=False)
    L(g, "M 58 52 H 84", 5, "steel", sh=False)
    L(g, "M 58 52 V 62", 4, "steel", sh=False)


@sym("1f9bc", "motorized wheelchair: a blue chair with a wide padded seat and back, a dark battery pod, a joystick on the armrest, a rear drive wheel and a front caster")
def _(g):
    ground(g)
    P(g, circ(78, 90, 20), "slate", sh=True)
    P(g, circ(78, 90, 10), "steel", sh=False)
    P(g, circ(24, 104, 8), "slate", sh=True)
    P(g, rr(40, 82, 52, 18, 6), "slate", sh=True)
    P(g, rr(46, 56, 44, 14, 6), "blue", sh=True, gloss=True)
    P(g, rr(80, 14, 14, 56, 7), "blue", sh=True, gloss=True)
    L(g, "M 52 70 V 84", 5, "steel", sh=False)
    L(g, "M 50 70 L 26 86 L 24 100", 5, "steel", sh=False)
    P(g, rr(46, 44, 38, 6, 3), "steel", sh=False)
    L(g, "M 50 44 V 30", 4, "slate", sh=False, flat=True)
    P(g, circ(50, 28, 4.5), "red", sh=False, flat=True)




@sym("1f682", "steam locomotive: a dark violet boiler with a funnel, a red cab with a glass window, red drive wheels, a steel cowcatcher, a yellow lamp and soft periwinkle steam puffs")
def _(g):
    steam = Shape().disc(31, 20, 7.0).disc(42, 15, 8.0).disc(54, 13, 6.5)
    P(g, steam, "storm", hem=True, sh=False, bbox=(24, 7, 61, 27))
    rails(g)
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
