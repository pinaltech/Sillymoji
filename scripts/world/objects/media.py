"""Sound, music, instruments, phones and computers (51)."""
import math
from objlib import *
from reg import sym


# ----------------------------------------------------------------- sound
def speaker(g, waves=0, mute=False, dx=0):
    g.xf = T(dx, 0)
    P(g, rpoly([(10, 48), (34, 48), (62, 22), (62, 106), (34, 80), (10, 80)], 6), "steel", bbox=(10, 22, 62, 106), gloss=True)
    P(g, rr(10, 48, 24, 32, 5), "slate", sh=False, flat=True)
    g.xf = None
    for i in range(waves):
        r_ = 22 + i * 17
        L(g, arc(60 + dx, 64, r_, -42, 42), 7, "teal", sh=True)
    if mute:
        L(g, "M 78 46 L 112 82 M 112 46 L 78 82", 9, "red", sh=True)


sym("1f507", "muted speaker: a steel speaker with a dark box and cone with a bold red cross beside it")(lambda g: speaker(g, 0, True))
sym("1f508", "low volume speaker: a steel speaker with a dark box and cone and one small teal sound wave")(lambda g: speaker(g, 1, dx=8))
sym("1f509", "medium volume speaker: a steel speaker with two teal sound waves")(lambda g: speaker(g, 2, dx=2))
sym("1f50a", "high volume speaker: a steel speaker with three teal sound waves")(lambda g: speaker(g, 3, dx=-6))


RAMPS["wine_d"] = dict(highlight="#B82448", core="#8F1245", falloff="#6E0E38", deep="#4A0A28", bounce="#B8406A")


@sym("1f4e2", "loudspeaker: a red bullhorn with a dark handle pointing right and three yellow sound arcs")
def _(g):
    # pistol grip starts inside the cone neck (drawn first, so the cone covers its root)
    P(g, rpoly([(28, 60), (46, 60), (44, 104), (30, 104)], 5), "slate", sh=True, bbox=(28, 60, 46, 104))
    P(g, rpoly([(10, 46), (44, 46), (84, 20), (84, 94), (44, 70), (10, 70)], 6), "red", bbox=(10, 20, 84, 94), gloss=True)
    P(g, rr(8, 44, 18, 28, 6), "slate", sh=False, flat=True)
    for i, r_ in enumerate((14, 28, 42)):
        L(g, arc(84, 57, r_, -38, 38), 6.5, "yellow", sh=False, flat=True)


@sym("1f4e3", "megaphone: a tilted orange cone megaphone with a pearl stripe, a dark handle and three yellow sound arcs")
def _(g):
    g.xf = R(-18, 64, 64)
    P(g, rpoly([(28, 54), (44, 54), (42, 98), (30, 98)], 5), "slate", sh=True, bbox=(28, 54, 44, 98))
    P(g, rpoly([(10, 42), (42, 42), (84, 16), (84, 90), (42, 64), (10, 64)], 6), "orange", bbox=(10, 16, 84, 90), gloss=True)
    P(g, poly_d([(48, 40), (60, 33), (60, 73), (48, 66)]), "pearl", sh=False, flat=True)
    for r_ in (14, 28, 42):
        L(g, arc(84, 53, r_, -38, 38), 6.5, "yellow", sh=False, flat=True)
    g.xf = None


@sym("1f4ef", "postal horn: a gold coiled horn with a mouthpiece at the upper left, a round coil and a flared bell at the right, with a red cord and tassel")
def _(g):
    L(g, "M 56 44 H 48 C 36 44 36 22 22 22 H 16", 8, "gold", sh=False)
    L(g, circle_d(52, 70, 26), 10, "gold", bbox=(16, 34, 88, 106), sh=True)
    P(g, rr(8, 16, 12, 12, 4), "gold", sh=False)
    P(g, rpoly([(70, 56), (114, 24), (114, 100), (74, 84)], 5), "gold", bbox=(70, 24, 114, 100), gloss=True)
    P(g, ell(114, 62, 6, 38), "gold", sh=False)
    L(g, "M 46 96 C 40 108 70 116 80 106", 3.4, "red", sh=False, flat=True)
    P(g, rr(78, 100, 8, 14, 3), "red", sh=False, flat=True)

@sym("1f514", "bell: a glossy gold bell with a flared lip, a round clapper below and a small ring on top")
def _(g):
    L(g, circle_d(64, 16, 6), 4, "gold", sh=False)
    P(g, "M 64 22 C 40 22 34 44 34 62 C 34 78 24 86 14 96 H 114 C 104 86 94 78 94 62 C 94 44 88 22 64 22 Z", "gold", bbox=(14, 22, 114, 96), gloss=True, crown=0.7)
    P(g, rr(10, 94, 108, 10, 5), "gold", sh=True)
    P(g, circ(64, 112, 9), "gold", sh=True)
    HL(g, "M 44 36 C 40 50 40 66 38 78", 4.5, 0.65)


@sym("1f515", "bell with slash: a gold bell crossed by a bold red diagonal slash")
def _(g):
    L(g, circle_d(64, 16, 6), 4, "gold", sh=False)
    P(g, "M 64 22 C 40 22 34 44 34 62 C 34 78 24 86 14 96 H 114 C 104 86 94 78 94 62 C 94 44 88 22 64 22 Z", "gold", bbox=(14, 22, 114, 96), gloss=True)
    P(g, rr(10, 94, 108, 10, 5), "gold", sh=True)
    P(g, circ(64, 112, 9), "gold", sh=True)
    L(g, "M 16 14 L 112 112", 11, "red", sh=True)


# ----------------------------------------------------------------- music
@sym("1f3bc", "musical score: a pearl sheet with five plum staff lines, a treble clef swirl and two note heads joined by a beam")
def _(g):
    P(g, rr(10, 20, 108, 88, 10), "pearl", hem=True, bbox=(10, 20, 118, 108))
    for y in (44, 54, 64, 74, 84):
        I(g, f"M 20 {y} H 108", "#3B1A2E", w=1.8, op=0.85)
    I(g, "M 36 74 C 37 70 43 70 43.5 75 C 44 80 40 83 35 82.5 C 29 82 25 77 26 70 C 27 61 38 57 42 48 C 45 42 46 36 45 31 C 44 25 40 24 37 28 C 34 33 34 40 35.5 47 L 42.5 91 C 44 99 37 103 32 99", "#3B1A2E", w=3.4)
    I(g, Shape().disc(33.5, 97, 3.6), "#3B1A2E")
    for x, y in ((62, 74), (90, 64)):
        P(g, Shape().fill(ell(x, y, 8, 6)).tf(R(-20, x, y)), "plum", sh=False, flat=True)
    I(g, "M 69 71 V 40 M 97 61 V 30 M 69 40 L 97 30", "#3B1A2E", w=3)


@sym("1f3b5", "musical note: a blue eighth note with a round tilted head, a straight stem and a curved flag")
def _(g):
    P(g, rr(56, 14, 9, 80, 4), "blue", sh=True)
    P(g, "M 62 14 C 70 34 98 40 100 70 C 90 54 74 56 62 46 Z", "blue", sh=False)
    P(g, Shape().fill(ell(46, 94, 21, 15)).tf(R(-22, 46, 94)), "blue", bbox=(24, 76, 70, 112), gloss=True)


@sym("1f3b6", "musical notes: two purple eighth notes joined by a thick beam with round tilted heads and straight stems")
def _(g):
    g.place = T(8.5, 2.5)
    P(g, rr(36, 28, 8, 66, 3), "purple", sh=True)
    P(g, rr(92, 20, 8, 66, 3), "purple", sh=False)
    P(g, poly_d([(36, 22), (100, 12), (100, 32), (36, 42)]), "purple", sh=True)
    P(g, Shape().fill(ell(28, 96, 19, 13)).tf(R(-22, 28, 96)), "purple", bbox=(8, 82, 48, 110), gloss=True)
    P(g, Shape().fill(ell(84, 88, 19, 13)).tf(R(-22, 84, 88)), "purple", bbox=(64, 74, 104, 102), gloss=True)


@sym("1f399", "studio microphone: a steel mesh capsule in a slate U-shaped holder on a stem and round base")
def _(g):
    P(g, rr(18, 114, 92, 6, 3), "slate", sh=False)
    L(g, "M 64 100 V 114", 7, "slate", sh=False)
    L(g, "M 26 54 C 26 108 102 108 102 54", 6, "slate", sh=True, flat=True)
    P(g, rr(44, 8, 40, 76, 20), "steel", bbox=(44, 8, 84, 84), gloss=True)
    for y in (22, 34, 46, 58, 70):
        I(g, f"M 46 {y} H 82", "#5C678F", w=1.8, op=0.55)
    for x in (54, 64, 74):
        I(g, f"M {x} 14 V 80", "#5C678F", w=1.8, op=0.4)
    P(g, rr(44, 48, 40, 7, 3), "slate", sh=False, flat=True)


@sym("1f39a", "level slider: a dark mixing-desk panel with three vertical slider slots, pearl, red and blue fader caps at different heights and tick marks")
def _(g):
    P(g, rr(12, 14, 104, 100, 14), "slate", gloss=True)
    for i, (x, y, ramp) in enumerate(((36, 70, "pearl"), (64, 34, "red"), (92, 54, "blue"))):
        P(g, rr(x - 3, 28, 6, 72, 3), "plum", sh=False, flat=True)
        for t in range(6):
            I(g, f"M {x + 8} {30 + t * 14} h 6", "#9CA8FF", w=1.8, op=0.6)
        P(g, rr(x - 12, y, 24, 16, 5), ramp, sh=True, hem=(ramp == "pearl"))
        I(g, f"M {x - 7} {y + 8} H {x + 7}", "#26111F", w=2, op=0.6)


@sym("1f39b", "control knobs: a dark panel with three round steel knobs with pointer lines at different angles and small indicator dots above them")
def _(g):
    P(g, rr(8, 24, 112, 80, 14), "slate", gloss=True)
    for i, (x, a) in enumerate(((30, -130), (64, -60), (98, -20))):
        for k in range(5):
            ang = math.radians(-135 + k * 22.5)
            I(g, Shape().disc(x + 20.5 * math.cos(ang), 67 + 20.5 * math.sin(ang), 1.9), "#FFE03D" if k <= i + 1 else "#9CA8FF", op=0.9)
        P(g, circ(x, 67, 14.5), "steel", sh=True, bbox=(x - 14.5, 52.5, x + 14.5, 81.5), gloss=True)
        P(g, circ(x, 67, 9.5), "pearl", sh=False)
        ang = math.radians(a)
        I(g, f"M {x} 67 L {f(x + 11 * math.cos(ang))} {f(67 + 11 * math.sin(ang))}", "#E53650", w=3.2)
        I(g, f"M {x - 7} 91 H {x + 7}", "#9CA8FF", w=2.4, op=0.5)


@sym("1f3a4", "microphone: a steel mesh ball head with a clipped crosshatch grid on a slate handle with a red grip ring, tilted up to the left")
def _(g):
    g.xf = R(-35, 64, 64)
    P(g, rr(52, 62, 24, 54, 11), "slate", sh=True, bbox=(52, 62, 76, 116), gloss=True)
    P(g, rr(50, 78, 28, 10, 3), "red", sh=False, flat=True)
    head_cl = circle_d(64, 38, 27.5)
    P(g, circ(64, 38, 28), "steel", hem=True, sh=True, bbox=(36, 10, 92, 66), gloss=True)
    for k in range(-2, 3):
        I(g, f"M {64 + k * 10} 10 V 66", "#5C678F", w=1.7, op=0.5, clip=head_cl)
        I(g, f"M 36 {38 + k * 10} H 92", "#5C678F", w=1.7, op=0.5, clip=head_cl)
    P(g, rr(42, 56, 44, 8, 3), "slate", sh=False, flat=True)
    g.xf = None


@sym("1f3a7", "headphones: a slate headband arch over two red ear cups with pearl cushions")
def _(g):
    L(g, "M 22 84 C 14 18 114 18 106 84", 9, "slate", sh=True, flat=True)
    for sgn in (-1, 1):
        x = 64 + sgn * 46
        P(g, rr(x - 14, 56, 28, 56, 14), "red", sh=True, gloss=True)
        P(g, rr(x - 10 + (sgn * 3), 62, 20, 44, 10), "pearl", sh=False, hem=True)


@sym("1f4fb", "radio: a red portable radio with a pearl speaker grille circle, a glowing dial window, two knobs, a carry handle and a steel antenna")
def _(g):
    I(g, "M 100 36 L 116 8", "#5C678F", w=3.4)
    L(g, "M 30 36 C 30 14 98 14 98 36", 6, "slate", sh=False, flat=True)
    P(g, rr(8, 34, 112, 80, 14), "red", gloss=True)
    P(g, circ(40, 78, 24), "pearl", sh=False, hem=True)
    for r_ in (8, 14, 20):
        I(g, Shape().ring(40, 78, r_, 1.6), "#C9164B", op=0.4)
    P(g, rr(72, 44, 40, 16, 4), "yellow", sh=False, flat=True)
    I(g, "M 80 48 V 56 M 90 48 V 56 M 100 48 V 56", "#B82E42", w=1.6)
    P(g, circ(82, 90, 9), "pearl", sh=False)
    P(g, circ(104, 90, 9), "pearl", sh=False)
    I(g, "M 82 90 L 86 84 M 104 90 L 100 84", "#C9164B", w=2.4)


# ----------------------------------------------------------------- instruments
@sym("1f3b7", "saxophone: a curved gold saxophone with a plum mouthpiece at the upper left, steel keys down the body and a flared bell turning up at the right")
def _(g):
    bore = tube_outline_d([((30, 22), (44, 8), (56, 14), (54, 34)), ((54, 34), (52, 54), (48, 70), (49, 88)),
                    ((49, 88), (50, 118), (88, 120), (91, 92)), ((91, 92), (93, 78), (93, 66), (96, 52))],
                   [(0, 7), (0.22, 11), (0.55, 21), (0.8, 27), (0.93, 31), (1, 44)])
    L(g, "M 18 34 L 31 21", 9, "plum", sh=True, flat=True)
    P(g, bore, "gold", sh=True, gloss=True, bbox=(24, 10, 118, 116))
    bell = R(14, 96, 52)
    P(g, Shape().fill(ell(96, 52, 23, 10)).tf(bell), "gold", sh=True, bbox=(73, 40, 119, 66))
    P(g, Shape().fill(ell(96, 51.5, 17.5, 6)).tf(bell), "plum", sh=False, flat=True)
    I(g, "M 62 44 C 60 62 58 74 59 88", "#A64E29", w=2.6, op=0.8)
    for x, y in ((54, 46), (52.5, 61), (50.5, 76), (50, 90)):
        P(g, circ(x, y, 5), "steel", hem=True, sh=True)
    HL(g, "M 62 100 C 68 108 78 108 83 101", 3, 0.7)

@sym("1f3ba", "trumpet: a gold trumpet lying sideways with a mouthpiece at the left, a looped tube, three steel-capped valves and a wide flared bell at the right")
def _(g):
    L(g, "M 16 46 H 92", 8, "gold", sh=True)
    L(g, "M 34 46 V 78 Q 34 86 42 86 H 78 Q 86 86 86 78 V 46", 8, "gold", sh=False)
    P(g, rpoly([(88, 40), (122, 14), (122, 94), (88, 62)], 6), "gold", bbox=(88, 14, 122, 94), gloss=True)
    P(g, rr(6, 40, 12, 12, 4), "steel", hem=True, sh=False)
    for x in (48, 60, 72):
        P(g, rr(x - 4, 28, 8, 30, 4), "storm", hem=True, sh=True)
        P(g, circ(x, 26, 5), "steel", hem=True, sh=False)
    g.place = T(0, 9.5)


@sym("1fa8a", "trombone: a gold trombone lying sideways with a tuning crook at the left, a wide flared bell at the upper right, a long lower slide with braces and a silver mouthpiece plugged directly into the leadpipe")
def _(g):
    # Cross braces connecting upper bell section and lower slide
    L(g, "M 54 38 V 74 M 64 74 V 94 M 84 74 V 94", 4.4, "gold", sh=False)
    # Main continuous gold tubing: tuning crook left -> bell tube right; lower slide right U-bend
    L(g, "M 96 38 H 18 C 8 38 8 56 18 56 H 46 V 94 H 110 C 120 94 120 74 110 74 H 32", 7.6, "gold", sh=True, bbox=(8, 34, 120, 98))
    # Wide flared gold bell at upper right
    P(g, rpoly([(92, 30), (120, 12), (120, 64), (92, 46)], 5), "gold", bbox=(92, 12, 120, 64), gloss=True)
    # Silver mouthpiece plugged directly into the leadpipe end at (32, 74)
    P(g, "M 18 68 L 28 71 H 36 V 77 H 28 L 18 80 Z", "steel", hem=True, sh=True)
    P(g, rr(15, 67, 5, 14, 2.5), "steel", hem=True, sh=False)


@sym("1fa97", "accordion: a red left and right end box with pearl keys, a pleated plum-and-pearl bellows between them and two dark straps")
def _(g):
    P(g, rr(10, 22, 28, 84, 8), "red", sh=True, gloss=True)
    P(g, rr(90, 22, 28, 84, 8), "red", sh=True, gloss=True)
    top = [(34 + i * 7.5, 32 if i % 2 else 26) for i in range(9)]
    bellows = poly_d(top + [(x, 128 - y) for x, y in reversed(top)])
    P(g, bellows, "plum", sh=True)
    for i in (0, 2, 4, 6):
        a, b = top[i], top[i + 1]
        P(g, poly_d([(a[0], a[1]), (b[0], b[1]), (b[0], 128 - b[1]), (a[0], 128 - a[1])]), "pearl", sh=False)
    for y in range(34, 98, 12):
        P(g, circ(104, y, 4.2), "pearl", sh=False)
        P(g, circ(24, y, 4.2), "gold", sh=False)
    L(g, "M 38 22 C 50 6 78 6 90 22", 3.4, "plum", sh=False, flat=True)


@sym("1f3b8", "guitar: an orange acoustic guitar with a balanced elongated figure-eight body, a plum sound hole with rosette, a wooden neck with frets, a plum headstock with steel pegs and strings, tilted up to the right")
def _(g):
    g.xf = R(40, 64, 64)
    # Balanced acoustic body (68px long x 50px wide, ~1.36:1) with smooth waist
    body_d = (
        "M 64 54 "
        "C 49 54 44 60 45 68 "
        "C 46 73 50 76 50 80 "
        "C 50 85 39 91 39 103 "
        "C 39 116 49 122 64 122 "
        "C 79 122 89 116 89 103 "
        "C 89 91 78 85 78 80 "
        "C 78 76 82 73 83 68 "
        "C 84 60 79 54 64 54 Z"
    )
    P(g, body_d, "orange", bbox=(39, 54, 89, 122), gloss=True, crown=0.62)
    I(g, Shape().stroke(circ(64, 80, 10.2), 1.7), "#FFF4CC", op=0.7)
    P(g, circ(64, 80, 7.8), "plum", sh=False, flat=True)
    P(g, rr(54.5, 104, 19, 5.0, 2.2), "wood", sh=True, bbox=(54.5, 104, 73.5, 109))
    I(g, "M 58 106.5 H 70", "#FFF4CC", w=1.3, op=0.82)
    P(g, rr(60.2, 11, 7.6, 54, 2.2), "wood", sh=True, bbox=(60.2, 11, 67.8, 65))
    for y in range(19, 61, 8):
        I(g, f"M 60.2 {y} h 7.6", "#C98A55", w=1.5)
    for x in (55.6, 72.4):
        for y in (3.0, 6.8, 10.6):
            I(g, Shape().disc(x, y, 1.7), "#92A0C4")
    P(g, rr(57.2, 0, 13.6, 13, 3.6), "plum", sh=False, bbox=(57.2, 0, 70.8, 13))
    I(g, "M 62 11 V 106 M 64 11 V 106 M 66 11 V 106", "#E6EAF8", w=0.8, op=0.82)
    g.xf = None


@sym("1f3b9", "musical keyboard: a dark case with a row of seven pearl piano keys and a set of five slate black keys on top, seen from the front")
def _(g):
    P(g, rr(6, 24, 116, 80, 10), "slate", gloss=True)
    for i in range(7):
        P(g, rr(12 + i * 15.2, 32, 13.4, 66, 4), "pearl", sh=False)
    for i in (0, 1, 3, 4, 5):
        P(g, rr(12 + (i + 1) * 15.2 - 5.5, 32, 11, 38, 3), "plum", sh=True)


@sym("1f3bb", "violin: an orange-brown violin body with a waist, two f-holes, a dark fingerboard and scroll, and a wooden bow laid diagonally across it")
def _(g):
    g.xf = R(30, 64, 64)
    for y in (13, 20):
        L(g, f"M 55 {y} H 73", 3.6, "brown", sh=False, flat=True)
    P(g, Shape().disc(64, 9, 6).fill(rr(60, 8, 8, 22, 3)), "brown", sh=True, bbox=(56, 2, 72, 30))
    body = ("M 64 50 C 78 47 88 54 88 64 C 88 71 83 73 80 75 C 76 79 76 85 81 89 C 90 92 93 98 93 104 C 93 116 79 121 64 121 "
            "C 49 121 35 116 35 104 C 35 98 38 92 47 89 C 52 85 52 79 48 75 C 45 73 40 71 40 64 C 40 54 50 47 64 50 Z")
    P(g, body, "orange", bbox=(35, 48, 93, 121), gloss=True, crown=0.7)
    I(g, "M 50 91 C 45 95 53 100 48 106 M 78 91 C 83 95 75 100 80 106", "#54222D", w=2.6)
    P(g, poly_d([(60.5, 24), (67.5, 24), (69.5, 76), (58.5, 76)]), "plum", sh=True, flat=True)
    P(g, rpoly([(58.5, 97), (69.5, 97), (67, 116), (61, 116)], 2), "plum", sh=False, flat=True)
    P(g, rr(55, 91, 18, 4, 1.5), "sand", sh=False, flat=True)
    I(g, "M 62.2 24 L 61.4 98 M 65.8 24 L 66.6 98", "#E6EAF8", w=1, op=0.8)
    g.xf = None
    L(g, "M 14 102 L 116 54", 4, "wood", sh=True)
    I(g, "M 18 100 L 112 56", "#E6EAF8", w=1.6, op=0.9)


@sym("1fa95", "banjo: a round pearl drum-head body with a steel rim and tension hooks, a long wooden neck with frets and a plum headstock, tilted up to the right")
def _(g):
    g.xf = R(36, 64, 64)
    P(g, rr(58, 4, 12, 56, 3), "wood", sh=True)
    P(g, rr(54, 0 + 4, 20, 12, 4), "plum", sh=True)
    P(g, circ(64, 84, 34), "steel", sh=True, bbox=(30, 50, 98, 118), gloss=True)
    P(g, circ(64, 84, 28), "pearl", sh=False)
    for a in range(0, 360, 30):
        x, y = arc_pt(64, 84, 31, a)
        I(g, Shape().disc(x, y, 2.2), "#5C678F")
    P(g, rr(54, 96, 20, 5, 2), "wood", sh=False)
    I(g, "M 61 10 V 96 M 67 10 V 96", "#E6EAF8", w=0.9, op=0.8)
    g.xf = None


@sym("1f941", "drum: a red snare drum with a pearl top head, zig-zag tension cords around the shell and two wooden drumsticks crossed above it")
def _(g):
    P(g, "M 16 56 V 100 Q 16 118 64 118 Q 112 118 112 100 V 56 Z", "red", bbox=(16, 40, 112, 118), gloss=True)
    P(g, ell(64, 56, 48, 14), "pearl", sh=True, hem=True)
    I(g, "M 22 66 L 36 108 L 50 66 L 64 112 L 78 66 L 92 108 L 106 66", "#FFFFFF", w=2.6, op=0.85)
    P(g, rr(14, 54, 100, 8, 4), "steel", sh=False)
    L(g, "M 26 8 L 78 50", 7, "wood", sh=True)
    L(g, "M 102 8 L 50 50", 7, "wood", sh=True)
    P(g, circ(26, 8 + 4, 7), "wood", sh=False)
    P(g, circ(102, 8 + 4, 7), "wood", sh=False)


@sym("1fa98", "long drum: a tall brown barrel-shaped drum with a pearl head on top and a zig-zag sand-coloured rope lacing down its side")
def _(g):
    P(g, "M 32 28 C 20 54 20 84 34 112 H 94 C 108 84 108 54 96 28 Z", "brown", bbox=(20, 28, 108, 112), gloss=True)
    P(g, ell(64, 28, 32, 10), "pearl", hem=True, sh=True)
    P(g, ell(64, 112, 30, 6), "wood", sh=False)
    I(g, "M 34 38 L 46 100 L 58 40 L 70 100 L 82 40 L 94 98", "#F2BE8A", w=3.4)
    I(g, "M 26 56 Q 64 68 102 56", "#6E3A26", w=2, op=0.5)


@sym("1fa87", "maracas: a red and a blue maraca with round decorated heads and wooden handles, tilted toward each other")
def _(g):
    for x, ramp, rot in ((44, "red", -16), (84, "blue", 16)):
        g.xf = R(rot, x, 100)
        P(g, rr(x - 5, 66, 10, 46, 4), "wood", sh=True)
        P(g, ell(x, 40, 22, 28), ramp, bbox=(x - 22, 12, x + 22, 68), gloss=True)
        for dx, dy in ((-10, 24), (10, 40), (-6, 46), (12, 22)):
            I(g, Shape().disc(x + dx, dy, 2.8), "#FFE03D" if ramp == "red" else "#FFFFFF", op=0.95)
        I(g, f"M {x - 22} 38 Q {x} 52 {x + 22} 38", "#FFE03D" if ramp == "red" else "#FFFFFF", w=2.2, op=0.8)
        P(g, rr(x - 7, 104, 14, 8, 4), "wood", sh=False)
        g.xf = None


@sym("1fa88", "flute: a long silver flute tilted diagonally with a mouthpiece at the upper left, rows of round steel keys and a slim end cap")
def _(g):
    g.xf = R(-38, 64, 64)
    P(g, rr(4, 54, 120, 20, 10), "steel", sh=True, gloss=True)
    P(g, circ(26, 64, 6), "slate", sh=False, flat=True)
    for x in range(44, 112, 12):
        P(g, circ(x, 64, 5), "pearl", sh=False, hem=True)
        I(g, Shape().ring(x, 64, 5, 1.2), "#5C678F", op=0.7)
    P(g, rr(116, 52, 8, 24, 4), "steel", sh=False)
    g.xf = None


@sym("1fa89", "harp: a gold curved pillar, a tilted wooden soundboard and a sweeping gold neck holding a full fan of warm champagne-gold strings")
def _(g):
    neck_top = [((20, 24), (38, 6), (48, 46), (68, 36)), ((68, 36), (82, 29), (86, 14), (102, 14))]

    def bez(seg, t):
        return tuple((1 - t) ** 3 * seg[0][i] + 3 * (1 - t) ** 2 * t * seg[1][i] + 3 * (1 - t) * t * t * seg[2][i] + t ** 3 * seg[3][i] for i in (0, 1))

    curve = [bez(s, k / 60) for s in neck_top for k in range(61)]
    for x in (35, 45, 55, 65, 75, 85):
        y0 = min(curve, key=lambda p: abs(p[0] - x))[1]
        y1 = 34 + (x - 30) * 1.2
        I(g, f"M {x} {f(y0 + 3)} L {x} {f(y1 + 3)}", "#E3A52E", w=2.6)
    P(g, "M 17 26 Q 22 16 31 28 L 100 104 Q 102 112 92 114 L 80 112 Z", "wood", sh=True, bbox=(17, 20, 102, 114), gloss=True)
    P(g, rr(94, 14, 14, 100, 6), "gold", sh=True, gloss=True)
    P(g, tube_outline_d(neck_top, [(0, 9), (0.3, 12), (0.6, 11), (1, 13)]), "gold", sh=True, bbox=(16, 8, 108, 48), gloss=True)
    P(g, circ(101, 14, 9), "gold", sh=True)
    P(g, circ(21, 24, 6.5), "gold", sh=False)
    P(g, rr(72, 108, 42, 13, 5), "gold", sh=True)

# ----------------------------------------------------------------- phones
def smartphone(g, x, y, w, h):
    """Current smartphone: thin metal frame with side keys, a black border, an edge-to-edge screen with a camera cut-out, rows of square
    app icons, a dock and a gesture bar."""
    for yy, hh in ((0.2, 0.07), (0.31, 0.11)):
        P(g, rr(x - 1.8, y + h * yy, 4, h * hh, 1.6), "steel", sh=False, flat=True)
    P(g, rr(x + w - 2.2, y + h * 0.26, 4, h * 0.15, 1.6), "steel", sh=False, flat=True)
    P(g, rr(x, y, w, h, 14), "steel", bbox=(x, y, x + w, y + h), gloss=False, crown=0.4)
    I(g, rr(x + 2.2, y + 2.2, w - 4.4, h - 4.4, 12), "#26111F")
    sx, sy, sw, sh_ = x + 5, y + 5, w - 10, h - 10
    scr = rr(sx, sy, sw, sh_, 9.5)
    vgrad(g, scr, ((0, "#5B6BFF"), (42, "#A866F5"), (74, "#FF7FB0"), (100, "#FFC27A")), sy, sy + sh_)
    soft(g, circ(sx + sw * 0.15, sy + sh_ * 0.12, sw * 0.5), "#8FE3FF", 0.6, 7, clip=scr)
    I(g, rr(x + w / 2 - 8.5, sy + 4, 17, 5, 2.5), "#26111F")
    s_, gap = sw * 0.185, sw * 0.052
    cols = ("green", "yellow", "blue", "red", "teal", "pearl", "orange", "purple", "pink", "lime", "navy", "gold")
    for k in range(12):
        ix = sx + gap + (k % 4) * (s_ + gap)
        P(g, rr(ix, sy + sh_ * 0.17 + (k // 4) * (s_ + gap * 2.1), s_, s_, s_ * 0.27), cols[k], sh=False, flat=True)
    dy = sy + sh_ - s_ - gap * 3.1
    I(g, rr(sx + gap * 0.5, dy - gap * 0.8, sw - gap, s_ + gap * 1.6, s_ * 0.45), "#FFFFFF", op=0.35)
    for k, c in enumerate(("green", "blue", "pearl", "orange")):
        P(g, rr(sx + gap + k * (s_ + gap), dy, s_, s_, s_ * 0.27), c, sh=False, flat=True)
    I(g, rr(x + w / 2 - 10, sy + sh_ - 3.4, 20, 1.8, 0.9), "#FFFFFF", op=0.9)
    I(g, f"M {sx + sw * 0.52} {sy} L {sx + sw} {sy} L {sx + sw} {sy + sh_ * 0.3} Z", "#FFFFFF", op=0.12, clip=scr)


@sym("1f4f1", "mobile phone: a modern smartphone with a thin steel frame, a screen that reaches the edges with a camera cut-out, rows of coloured app icons over a violet to peach wallpaper and a dock")
def _(g):
    smartphone(g, 33, 4, 62, 120)


@sym("1f4f2", "mobile phone with arrow: a modern smartphone with app icons on its screen and a big green arrow coming in from the left and pointing at it")
def _(g):
    smartphone(g, 56, 6, 60, 116)
    a = rpoly([(8, 53), (40, 53), (40, 36), (76, 64), (40, 92), (40, 75), (8, 75)], [5, 2, 5, 5, 5, 2, 5])
    # the white edge is its own larger outline: a fill plus a stroke of the same path does not survive the COLRv1 build
    P(g, rpoly([(4.5, 49.5), (36.5, 49.5), (36.5, 28.8), (81.6, 64), (36.5, 99.2), (36.5, 78.5), (4.5, 78.5)], [8, 2, 8, 8, 8, 2, 8]), "pearl", bbox=(4, 29, 82, 99), gloss=False)
    P(g, a, "green", sh=False, bbox=(8, 36, 76, 92), gloss=True)


STEPPED_HANDSET = ("M 10 42 C 10 22 30 26 38 30 H 90 C 98 26 118 22 118 42 V 52 C 118 56 108 56 108 50 V 44 H 90 V 54 H 38 V 44 H 20 V 50 C 20 56 10 56 10 52 Z", (10, 22, 118, 56))


def desk_phone(g, handset, bbox):
    P(g, rr(40, 40, 9, 20, 3), "red", sh=False)
    P(g, rr(79, 40, 9, 20, 3), "red", sh=False)
    P(g, rr(8, 76, 112, 40, 14), "red", gloss=True)
    P(g, rpoly([(24, 78), (104, 78), (92, 56), (36, 56)], 6), "red", sh=False)
    P(g, circ(64, 90, 17), "pearl", sh=False, hem=True)
    for i in range(8):
        a = math.radians(i * 40 - 20)
        I(g, Shape().disc(64 + 11 * math.cos(a), 90 + 11 * math.sin(a), 2.6), "#C9164B")
    I(g, Shape().disc(64, 90, 3), "#C9164B")
    P(g, handset, "red", bbox=bbox, gloss=True)


@sym("260e", "telephone: a red desk telephone with a curved handset seated smoothly on twin cradle prongs, a round pearl rotary dial with holes and a wide base")
def _(g):
    desk_phone(g, "M 8 47 C 8 30 22 22 36 24 C 54 27 74 27 92 24 C 106 22 120 30 120 47 C 120 58 112 60 104 59 C 96 58 93 54 91 50 C 88 45 84 43 78 43 H 50 C 44 43 40 45 37 50 C 35 54 32 58 24 59 C 16 60 8 58 8 47 Z", (8, 23, 120, 60))


@sym("1f4de", "telephone receiver: a classic red handset lying diagonally, one smooth curved piece with a round earpiece at the top and mouthpiece at the bottom right, both facing inward with speaker holes, and two ringing arcs")
def _(g):
    g.xf = R(-135, 64, 58)
    body = ("M 4 66 C 4 36 32 22 64 22 C 96 22 124 36 124 66 L 124 80 C 124 88 119 92 112 92 L 99 92 C 93 92 90 87 90 80 L 90 62 "
            "C 90 50 80 44 64 44 C 48 44 38 50 38 62 L 38 80 C 38 87 35 92 29 92 L 16 92 C 9 92 4 88 4 80 Z")
    P(g, body, "red", bbox=(4, 22, 124, 92), gloss=False, crown=0.6)
    for x in (21, 107):
        P(g, rr(x - 15.5, 84, 31, 10, 4.5), "wine_d", sh=False, bbox=(x - 16, 84, x + 16, 94), flat=True)
        for dx in (-7.5, -2.5, 2.5, 7.5):
            I(g, Shape().disc(x + dx, 89, 1.5), "#FFB58A", op=0.8)
    g.xf = None
    for r_ in (13, 25):
        L(g, arc(74, 48, r_, -72, 18), 5.5, "teal", sh=False, flat=True)


@sym("1f4df", "pager: a slate pager with a green glowing display showing text lines, three buttons below and a belt clip on the back")
def _(g):
    P(g, rr(88, 38, 20, 34, 5), "steel", sh=True)
    P(g, rr(14, 28, 98, 72, 12), "slate", gloss=True)
    P(g, rr(24, 38, 78, 32, 6), "lime", sh=False, crown=0.5)
    for y in (46, 54, 62):
        I(g, f"M 30 {y} H {70 + (y % 3) * 8}", "#1F8A5A", w=2.6, op=0.85)
    for x in (30, 54, 78):
        P(g, circ(x + 6, 86, 6), "pearl", sh=False)


@sym("1f4e0", "fax machine: a fax with a corded handset resting along its left side, a printed page feeding out of the top, a keypad, a small screen and a red button")
def _(g):
    I(g, "M 22 102 C 20 116 28 122 34 116 C 38 110 32 108 34 114 C 37 122 46 120 46 112 C 46 106 40 108 43 114 C 47 120 54 116 54 108", "#5C678F", w=3.2)
    P(g, rr(56, 8, 46, 56, 3), "pearl", hem=True, sh=True)
    for y, x1 in ((19, 93), (28, 88), (37, 93), (46, 80)):
        I(g, f"M 65 {y} H {x1}", "#92A0C4", w=3)
    body = rr(34, 50, 86, 62, 10)
    P(g, body, "storm", hem=True, gloss=True, sh=True)
    P(g, rr(48, 48, 62, 12, 5), "slate", sh=True)
    for r_ in range(3):
        for c in range(3):
            P(g, circ(54 + c * 13, 74 + r_ * 12, 4.4), "slate", sh=False, flat=True)
    P(g, rr(94, 68, 20, 14, 3), "lime", sh=False)
    P(g, circ(104, 98, 6.5), "red", sh=False)
    hand = Shape().fill(rr(14, 36, 14, 56, 7)).fill(rr(8, 20, 30, 26, 10)).fill(rr(8, 80, 30, 26, 10))
    P(g, hand, "slate", sh=True, bbox=(8, 20, 38, 106))
    dark_rim(g, hand, op=0.5)

# ----------------------------------------------------------------- computers
@sym("1f50b", "battery: a green cell with a pearl terminal cap on top, a glowing yellow lightning bolt and a shiny left highlight")
def _(g):
    P(g, rr(52, 8, 24, 14, 5), "steel", sh=True)
    P(g, rr(34, 20, 60, 100, 12), "green", gloss=True)
    P(g, bolt_d(64, 72, 1.0), "yellow", sh=False, flat=True, bbox=(52, 44, 80, 100))
    HL(g, "M 42 34 V 100", 4, 0.5)


@sym("1faab", "low battery: a dark violet cell with a pearl terminal cap and only one red charge bar left at the bottom")
def _(g):
    P(g, rr(52, 8, 24, 14, 5), "steel", sh=True)
    P(g, rr(34, 20, 60, 100, 12), "rock", gloss=True)
    P(g, rr(42, 90, 44, 22, 6), "red", sh=False, gloss=True)
    I(g, "M 42 36 H 86 M 42 52 H 86 M 42 68 H 86", "#3C3258", w=2.4, op=0.7)


@sym("1f50c", "electric plug: a long moulded blue plug with two slim steel prongs, a finger grip, a ribbed strain relief and a long cord that loops away behind it, tilted diagonally")
def _(g):
    g.xf = R(42, 64, 64)
    L(g, "M 64 96 C 64 122 88 118 94 132 C 100 148 80 158 64 150 C 46 141 34 150 22 146", 7.5, "rock", sh=False, bbox=(18, 92, 104, 158))
    for x in (51, 77):
        P(g, rr(x - 3.6, -20, 7.2, 40, 2.6), "steel", bbox=(x - 4, -20, x + 4, 20), gloss=False, crown=0.8)
        I(g, Shape().disc(x, -12, 1.7), "#5C678F", op=0.8)
    P(g, "M 42 16 C 42 12 45 10 49 10 L 79 10 C 83 10 86 12 86 16 L 86 40 C 86 58 74 62 72 76 L 72 82 L 56 82 L 56 76 C 54 62 42 58 42 40 Z", "blue", bbox=(42, 10, 86, 82), gloss=False, crown=0.9)
    P(g, rr(39, 8, 50, 9, 4), "navy", sh=True, bbox=(39, 8, 89, 17))
    I(g, "M 52 34 H 76 M 53 41 H 75 M 55 48 H 73", "#1D3FA8", w=2.8, op=0.55)
    for k, w in enumerate((17, 15, 13)):
        P(g, rr(64 - w / 2, 80 + k * 6.4, w, 5.4, 2.4), "navy", sh=False, flat=True)
    g.xf = None


@sym("1f4bb", "laptop: a slim open laptop seen from the front and slightly above: a steel lid with a thin black border and a bright wallpaper screen with a dock, a hinge, and a wide steel deck with rows of dark keys and a trackpad")
def _(g):
    P(g, rr(18, 12, 92, 66, 7), "steel", bbox=(18, 12, 110, 78), gloss=False)
    I(g, rr(20, 14, 88, 62, 5.5), "#26111F")
    scr = rr(23.5, 18, 81, 53, 2.5)
    vgrad(g, scr, ((0, "#3A6BFF"), (45, "#8A6BFF"), (75, "#FF86B8"), (100, "#FFC98A")), 18, 71)
    P(g, "M 23 58 C 38 46 52 60 68 52 C 84 44 94 50 106 44 L 106 72 L 23 72 Z", "purple", sh=False, clip=scr, flat=True, op=0.75)
    P(g, "M 23 66 C 42 56 60 70 80 62 C 92 57 100 60 106 58 L 106 72 L 23 72 Z", "navy", sh=False, clip=scr, flat=True, op=0.8)
    P(g, circ(86, 33, 6.5), "cream", sh=False, flat=True)
    I(g, rr(43, 62, 42, 7.4, 2.6), "#FFFFFF", op=0.45)
    for k, c in enumerate(("blue", "green", "yellow", "red", "purple")):
        P(g, rr(45.5 + k * 7.8, 63.3, 5, 5, 1.4), c, sh=False, flat=True)
    I(g, "M 72 18 L 104.5 18 L 104.5 40 Z", "#FFFFFF", op=0.13, clip=scr)
    I(g, Shape().disc(64, 16, 0.9), "#8FA6E8")
    P(g, rr(24, 76, 80, 5, 2), "slate", sh=False, flat=True)
    P(g, "M 19 79 L 109 79 L 124 108 L 4 108 Z", "steel", bbox=(4, 79, 124, 108), gloss=False, crown=0.7)
    # keyboard and trackpad share the deck's vanishing point
    ex = lambda x, y: 64 + (x - 64) * (45 + (y - 79) / 29 * 15) / 45
    q = lambda x0, x1, y0, y1, r: rpoly([(ex(x0, y0), y0), (ex(x1, y0), y0), (ex(x1, y1), y1), (ex(x0, y1), y1)], r)
    I(g, q(26, 102, 81.6, 96.6, 1.5), "#26111F", op=0.9)
    keys = []
    for r_, (y0, y1) in enumerate(((82.6, 85.3), (86.2, 89), (89.9, 92.8))):
        for k in range(12):
            keys.append(q(27 + k * 6.17, 27 + k * 6.17 + 5, y0, y1, 0.6))
    for a, b in ((27, 32), (33.2, 38.2), (39.4, 44.4), (45.6, 81.4), (82.6, 87.6), (88.8, 93.8), (95, 100)):
        keys.append(q(a, b, 93.6, 95.9, 0.6))
    I(g, " ".join(keys), "#76688F")
    P(g, q(49, 79, 98.4, 106, 1.4), "storm", sh=False, bbox=(40, 98, 88, 106), flat=True)
    I(g, Shape().stroke(q(49, 79, 98.4, 106, 1.4), 0.9), "#7E8DC2", op=0.8)
    P(g, "M 4 107 L 124 107 L 124 111 C 124 114 121 116 117 116 L 11 116 C 7 116 4 114 4 111 Z", "steel", bbox=(4, 100, 124, 116), gloss=False, crown=0.2)
    I(g, rr(53, 107, 22, 3.4, 1.7), "#7E8DC2", op=0.75)


@sym("1f5a5", "desktop computer: a slate monitor with a glowing sky-glass screen on a steel neck and wide oval base")
def _(g):
    P(g, ell(64, 112, 34, 7), "steel", sh=True)
    P(g, rr(56, 86, 16, 26, 3), "steel", sh=True)
    P(g, rr(8, 12, 112, 78, 10), "slate", gloss=True)
    P(g, rr(15, 19, 98, 60, 5), "glass", sh=False, crown=0.5)
    soft(g, ell(64, 82, 46, 8), "#8A6BFF", 0.45, 4, clip=rr(15, 19, 98, 60, 5))
    P(g, circ(64, 84, 2.6), "pearl", sh=False)
    HL(g, "M 22 26 H 52", 3.2, 0.7)


@sym("1f5a8", "printer: a pearl printer with a slate top panel and green status light, a white sheet feeding in at the back and a printed sheet coming out the front")
def _(g):
    P(g, rr(32, 8, 64, 36, 3), "pearl", hem=True, sh=True)
    P(g, rr(8, 36, 112, 62, 12), "steel", gloss=True)
    P(g, rr(8, 36, 112, 18, 10), "slate", sh=False)
    P(g, circ(100, 46, 3.4), "lime", sh=False, flat=True)
    P(g, rr(28, 76, 72, 38, 3), "pearl", hem=True, sh=True)
    I(g, "M 38 88 H 90 M 38 98 H 78", "#A7B2DB", w=2.2)
    P(g, rr(20, 62, 88, 5, 2), "plum", sh=False, flat=True)


@sym("2328", "keyboard: a slate keyboard with four rows of pearl keys and a long space bar, seen from the front")
def _(g):
    P(g, rr(4, 26, 120, 76, 12), "slate", gloss=True)
    for r_ in range(3):
        for c in range(10):
            P(g, rr(11 + c * 10.8, 34 + r_ * 15, 8.6, 11, 2.5), "pearl", sh=False, hem=False)
    P(g, rr(26, 80, 76, 13, 3), "pearl", sh=False)
    P(g, rr(11, 80, 12, 13, 3), "pearl", sh=False)
    P(g, rr(105, 80, 12, 13, 3), "pearl", sh=False)


@sym("1f5b1", "computer mouse: a pearl oval mouse seen from above with a centre scroll wheel, two button seams and a thin cable at the top")
def _(g):
    L(g, "M 64 38 C 64 20 80 20 80 6", 4, "slate", sh=False, flat=True)
    P(g, "M 64 36 C 92 36 98 60 98 82 C 98 112 80 122 64 122 C 48 122 30 112 30 82 C 30 60 36 36 64 36 Z", "pearl", hem=True, bbox=(30, 36, 98, 122), gloss=True)
    I(g, "M 64 36 V 76 M 32 74 Q 64 82 96 74", "#A7B2DB", w=2.4)
    P(g, rr(58, 48, 12, 20, 6), "blue", sh=False)


@sym("1f5b2", "trackball: a slate base with a big red ball in the middle and two pearl buttons at the top")
def _(g):
    P(g, rr(8, 30, 112, 82, 20), "slate", gloss=True)
    P(g, circ(50, 73, 30), "plum", sh=False, flat=True)
    P(g, circ(50, 71, 27), "red", sh=True, gloss=True, bbox=(23, 44, 77, 98))
    P(g, rr(88, 42, 22, 26, 8), "pearl", sh=False)
    P(g, rr(88, 74, 22, 26, 8), "pearl", sh=False)


@sym("1f4bd", "computer disk: a sleek silver MiniDisc cartridge with a circular viewing window showing an iridescent optical disc inside and a blue sliding side shutter")
def _(g):
    # Sleek metallic silver/translucent MiniDisc caddy
    P(g, rr(12, 12, 104, 104, 10), "steel", hem=True, bbox=(12, 12, 116, 116), gloss=True)
    # Recessed dark inner disc bay
    P(g, circ(58, 64, 38), "slate", sh=False, flat=True)
    # Iridescent MiniDisc peeking through the circular window
    disc_cl = circle_d(58, 64, 35)
    P(g, Shape().fill(circle_d(58, 64, 35) + " " + circle_d(58, 64, 9), eo=True), "pearl", sh=False, bbox=(23, 29, 93, 99), gloss=True)
    sector = lambda a0, a1, c, op: I(g, Shape().fill(f"M 58 64 L {f(arc_pt(58,64,34,a0)[0])} {f(arc_pt(58,64,34,a0)[1])} " + arc(58, 64, 34, a0, a1, move=False) + " Z"), c, op=op, clip=disc_cl)
    sector(-55, -5, "#DE6BFF", 0.5)
    sector(-5, 35, "#5CEAD4", 0.45)
    sector(125, 175, "#FF6BA6", 0.4)
    sector(175, 220, "#9CA8FF", 0.45)
    I(g, Shape().ring(58, 64, 15, 4), "#FFFFFF", op=0.65)
    P(g, circ(58, 64, 8), "slate", sh=False, flat=True)
    # Blue metallic sliding side shutter along the right edge
    P(g, rr(94, 24, 22, 80, 4), "blue", sh=True, gloss=True)
    P(g, rr(98, 42, 8, 44, 2), "navy", sh=False, flat=True)
    # Small insertion arrow at top-left
    P(g, rpoly([(22, 24), (30, 24), (26, 17)], 1), "blue", sh=False, flat=True)


@sym("1f4be", "floppy disk: a blue floppy with a steel shutter, a pearl label with ruled lines and a clipped corner")
def _(g):
    P(g, "M 14 10 H 98 L 118 30 V 110 Q 118 118 110 118 H 18 Q 10 118 10 110 V 18 Q 10 10 18 10 Z", "blue", bbox=(10, 10, 118, 118), gloss=True)
    P(g, rr(32, 10, 50, 34, 3), "steel", sh=True)
    P(g, rr(62, 16, 10, 22, 2), "slate", sh=False, flat=True)
    P(g, rr(22, 62, 84, 50, 5), "pearl", hem=True, sh=False)
    I(g, "M 32 76 H 96 M 32 88 H 96 M 32 100 H 74", "#A7B2DB", w=2.4)


def disc_shape(cx=64, cy=64, R_=54, r_=10):
    return Shape().fill(circle_d(cx, cy, R_) + " " + circle_d(cx, cy, r_), eo=True)


@sym("1f4bf", "optical disc: a silver CD with a clear centre hole, a hub ring and shimmering pink, teal and violet rainbow bands across its face")
def _(g):
    P(g, disc_shape(), "steel", bbox=(10, 10, 118, 118), gloss=True)
    sector = lambda a0, a1, c, op: I(g, Shape().fill(arc(64, 64, 52, a0, a1) + " L {} {} ".format(*map(f, arc_pt(64, 64, 10, a1))) + " ".join(f"L {f(x)} {f(y)}" for x, y in (arc_pt(64, 64, 10, a1 + (a0 - a1) * k / 8) for k in range(1, 9))) + " Z"), c, op=op)
    sector(-60, -10, "#DE6BFF", 0.45)
    sector(-10, 30, "#5CEAD4", 0.4)
    sector(120, 170, "#FF6BA6", 0.35)
    sector(170, 215, "#9CA8FF", 0.4)
    I(g, Shape().ring(64, 64, 20, 5), "#FFFFFF", op=0.55)
    HL(g, arc(64, 64, 46, 200, 250), 3.6, 0.7)


@sym("1f4c0", "DVD: a gold-tinted disc with a clear centre hole, a hub ring and a shimmering rainbow band")
def _(g):
    P(g, disc_shape(), "gold", bbox=(10, 10, 118, 118), gloss=True)
    sector = lambda a0, a1, c, op: I(g, Shape().fill(arc(64, 64, 52, a0, a1) + " L {} {} ".format(*map(f, arc_pt(64, 64, 10, a1))) + " ".join(f"L {f(x)} {f(y)}" for x, y in (arc_pt(64, 64, 10, a1 + (a0 - a1) * k / 8) for k in range(1, 9))) + " Z"), c, op=op)
    sector(-70, -20, "#DE6BFF", 0.4)
    sector(110, 160, "#5CEAD4", 0.4)
    I(g, Shape().ring(64, 64, 20, 5), "#FFFFFF", op=0.6)
    HL(g, arc(64, 64, 46, 200, 250), 3.6, 0.7)


@sym("1f9ee", "abacus: a wooden frame with four horizontal rods, each threaded with round red beads pushed to either side")
def _(g):
    P(g, rr(10, 14, 108, 100, 10), "wood", bbox=(10, 14, 118, 114), gloss=True)
    P(g, rr(18, 22, 92, 84, 5), "sand", sh=False, flat=True)
    for i, y in enumerate((38, 58, 78, 98)):
        I(g, f"M 18 {y} H 110", "#6E3A26", w=2.4)
    cfg = ((4, 0), (3, 1), (5, 0), (2, 2))
    for i, y in enumerate((38, 58, 78, 98)):
        n = (4, 3, 5, 2)[i]
        for k in range(n):
            P(g, circ(26 + k * 11, y, 7.2), "red", sh=True)
        for k in range(2 if n < 5 else 0):
            P(g, circ(98 - k * 11, y, 7.2), "red", sh=True)
