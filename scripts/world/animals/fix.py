"""Second-pass redraws of the weakest Animals & Nature glyphs (§22.2)."""
import math
from animals.kit import *
from animals.kit import _tok
from reg import sym
from animals.quad import _far_ramp, quad, ear_f, ear_p, tail_up, spots
from animals.bird import ticks


@sym("1f98d", "gorilla: a dark violet-grey head with a tufted sagittal crest streaked with fur, heavy sculpted brow ridge shading warm dark-brown eyes, a broad flat nose with flared nostrils, a wide slate muzzle with a calm mouth line and small rounded ears")
def _(g):
    for s in (-1, 1):
        ear_rd(g, 64 + s * 46, 68, 9.5, "fur_dark", "rock")
        dark_rim(g, circ(64 + s * 46, 68, 9.5), op=0.58, k=(1.7, 2.0))
    # Rugged gorilla head with natural tufted crown crest (matte fur, no plastic helmet gloss!)
    head_d = ("M 20 74 C 16 44 26 24 42 16 C 48 10 56 8 64 9 C 72 8 80 10 86 16 "
              "C 102 24 112 44 108 74 C 106 102 88 116 64 116 C 40 116 22 102 20 74 Z")
    P(g, head_d, "fur_dark", bbox=(16, 8, 112, 116), gloss=False, crown=0.35)
    for s in (-1, 1):
        ticks(g, [((64 + s * u0, v0), (64 + s * u1, v1), (64 + s * u2, v2)) for u0, v0, u1, v1, u2, v2 in
                  ((4, 12, 6, 21, 4, 30), (11, 13.4, 14, 23, 10.6, 36), (18.4, 17, 22, 25, 18, 33), (25.6, 22, 30, 30, 26, 39))],
              "#2A1A40", 0.6, w=2.8)
    # Sculpted cheek/muzzle face mask integrated cleanly into lower face
    P(g, "M 28 78 C 28 58 44 50 64 50 C 84 50 100 58 100 78 C 98 102 84 112 64 112 C 44 112 30 102 28 78 Z",
      "rock", sh=True, bbox=(28, 50, 100, 112), gloss=False, crown=0.3)
    # Soft arched organic brow ridge (not a flat visor bar!)
    brow_d = "M 24 54 C 34 40 50 38 64 44 C 78 38 94 40 104 54 C 94 50 78 50 64 55 C 50 50 34 50 24 54 Z"
    P(g, brow_d, "fur_dark", sh=True, bbox=(24, 38, 104, 56), gloss=False, crown=0.25)
    # Deep-set expressive eyes with warm dark-brown irises, dark pupils & crisp catchlights (not glowing robot bulbs)
    for s in (-1, 1):
        ex = 64 + s * 17
        I(g, ell(ex, 61, 8.2, 6.2), "#26111F")
        P(g, circ(ex, 61, 4.8), "brown", sh=False, flat=True)
        I(g, circ(ex, 61, 2.7), "#1E1129")
        I(g, circ(ex - 1.5, 59.3, 1.5), "#FFFFFF", op=0.95)
    # Broad flat gorilla nose with flared wings and deep nostrils
    P(g, "M 48 80 C 48 72 56 68 64 69 C 72 68 80 72 80 80 C 80 87 72 90 64 89 C 56 90 48 87 48 80 Z",
      "fur_dark", sh=True, bbox=(48, 68, 80, 90), gloss=False, crown=0.3)
    I(g, ell(56.5, 81.5, 3.2, 2.3), "#1E1129")
    I(g, ell(71.5, 81.5, 3.2, 2.3), "#1E1129")
    for s in (-1, 1):
        ticks(g, [((64 + s * 9.6, 70.4), (64 + s * 16, 74), (64 + s * 23.4, 70))], "#3C3258", 0.6, w=2.0)
    # Calm sculpted mouth line
    I(g, "M 45 100 Q 64 106 83 100", "#26111F", w=3.2)
    dark_rim(g, head_d, op=0.58, k=(2.0, 2.3))


@sym("1f9a7", "orangutan: a shaggy copper-orange orangutan head with tousled hair tufts along the crown and hanging side locks, a wide tan face framed by creased cheek flanges, an organic brow ridge, warm dark eyes, small nostrils and a gentle smile")
def _(g):
    # Shaggy, tousled reddish-orange orangutan fur silhouette (tufted crown + hanging locks, no plastic parka ring!)
    hair = ("M 16 74 C 10 54 14 34 26 22 C 30 14 40 12 46 15 C 54 8 66 8 72 13 C 80 9 92 12 96 20 "
            "C 110 30 116 52 112 76 C 115 94 112 114 100 115 C 93 115 89 111 87 107 C 85 116 74 119 68 112 "
            "L 60 112 C 54 119 43 116 41 107 C 39 111 35 115 28 115 C 16 114 13 94 16 74 Z")
    P(g, hair, "orange", bbox=(10, 8, 118, 118), gloss=False, crown=0.4)
    # Soft organic shaggy hair strands clipped strictly inside fur silhouette
    for d in ("M 30 16 C 20 44 18 78 24 118", "M 42 10 C 30 42 28 76 33 118",
              "M 86 8 C 98 42 100 76 95 118", "M 98 18 C 108 46 110 78 104 118",
              "M 55 6 C 52 22 54 32 56 36", "M 73 6 C 76 22 74 32 72 36"):
        I(g, d, "#B83428", w=2.4, op=0.36, clip=hair)
    # Wide cheek flanges (characteristic adult orangutan framing)
    P(g, "M 32 42 C 36 28 92 28 96 42 C 106 54 106 78 96 94 C 88 106 76 110 64 110 C 52 110 40 106 32 94 C 22 78 22 54 32 42 Z",
      "wood", sh=True, bbox=(22, 28, 106, 110), gloss=False, crown=0.4)
    for s in (-1, 1):
        ticks(g, [((64 + s * 35, 50), (64 + s * 39, 64), (64 + s * 34, 80)), ((64 + s * 32.4, 60), (64 + s * 33.6, 72), (64 + s * 28, 86))], "#7A4022", 0.5, w=2.2)
    # Inner warm-tan face
    P(g, "M 38 46 C 42 34 86 34 90 46 C 92 66 90 88 78 100 C 70 106 58 106 50 100 C 38 88 36 66 38 46 Z",
      "sand", sh=False, bbox=(36, 34, 92, 106), crown=0.45)
    # Soft sculpted organic brow ridge (replaces harsh brown forehead rectangle!)
    P(g, "M 38 47 C 46 38 56 38 64 43 C 72 38 82 38 90 47 C 82 45 72 45 64 48 C 56 45 46 45 38 47 Z",
      "wood", sh=True, bbox=(38, 38, 90, 49), gloss=False, crown=0.25)
    # Warm dark ape eyes with catchlights
    for s in (-1, 1):
        ex = 64 + s * 14
        I(g, ell(ex, 58, 5.5, 5.2), "#26111F")
        I(g, circ(ex - 1.5, 56.5, 1.6), "#FFFFFF", op=0.95)
        ticks(g, [((ex - 6, 65.4), (ex, 68.6), (ex + 6, 65.4))], "#A8702E", 0.6, w=1.8)
    # Subtle snout mound, nostrils and friendly mouth
    I(g, ell(59, 73, 2.3, 1.8), "#54222D", op=0.9)
    I(g, ell(69, 73, 2.3, 1.8), "#54222D", op=0.9)
    I(g, "M 49 87 Q 64 95 79 87", "#54222D", w=3.0)
    # Shaggy chin beard tufts
    P(g, "M 44 102 C 46 113 58 117 64 112 C 70 117 82 113 84 102 C 74 107 54 107 44 102 Z",
      "orange", sh=False, flat=True)
    ticks(g, [((54, 106.4), (54, 110), (57, 113.4)), ((64, 106), (63.4, 109), (64, 111.4)), ((74, 106.4), (74, 110), (71, 113.4))], "#B83428", 0.55)


@sym("1f984", "unicorn: a white unicorn head in left-facing profile with a long gold spiral horn, a pointed ear, a soft muzzle with a pink nose and nostril, a long-lashed glossy eye, pink cheek blush and a flowing pink, purple and teal mane with strand lines streaming to the right")
def _(g):
    for d, c in (("M 60 18 C 88 10 118 30 112 66 C 108 90 114 104 104 120 C 100 100 94 86 96 64 C 98 44 84 28 58 24 Z", "teal"),
                 ("M 56 22 C 84 18 110 38 104 70 C 100 94 104 106 96 120 C 90 104 88 90 90 70 C 92 50 78 34 54 30 Z", "purple"),
                 ("M 52 28 C 76 28 98 46 92 74 C 88 92 90 102 84 114 C 80 100 80 88 82 72 C 84 54 70 42 50 38 Z", "pink")):
        P(g, d, c, sh=True, gloss=True, bbox=(50, 10, 118, 120))
    ticks(g, [((92, 24), (110, 38), (107.6, 62)), ((105, 74), (103.6, 88), (105.4, 104))], "#0B7FA8", 0.5, w=2.4)
    ticks(g, [((84, 28), (101, 42), (99.6, 64)), ((95, 74), (92.6, 90), (95, 106))], "#4B1FA8", 0.5, w=2.4)
    ticks(g, [((88.6, 62), (87.6, 78), (84.6, 98))], "#B02E6E", 0.5, w=2.2)
    # Smooth equine head & clean tapered jaw/neck curve (light-mode-safe white_fur + hem)
    head = ("M 14 86 C 12 74 20 68 28 64 L 40 36 C 48 22 70 20 82 30 C 96 44 94 78 82 104 "
            "C 75 116 62 118 52 114 C 46 106 42 100 32 100 C 20 101 14 95 14 86 Z")
    P(g, head, "white_fur", hem=True, bbox=(12, 20, 96, 118), gloss=True, crown=0.65)
    soft(g, ell(21, 89, 14, 12), "#F59AC8", 0.5, 2.4, clip=head)
    I(g, ell(20, 86, 2.2, 3.0), "#B02E6E")
    I(g, "M 16 95 Q 22 98 28 96", "#B02E6E", w=2.0)
    ear_pt(g, 62, 28, 20, 28, 14, "white_fur", "pink", hem=True)
    # Gold spiral horn with spiral bands cleanly clipped inside the horn cone
    horn_d = rpoly([(46, 38), (62, 38), (40, 4)], 2)
    P(g, horn_d, "gold", sh=True, bbox=(36, 4, 66, 38), gloss=True, shadow=PAPER_SHADE)
    I(g, "M 42 33 L 62 27 M 40 25 L 58 19 M 38 17 L 54 11 M 37 10 L 48 6", "#D97D14", w=2.2, clip=horn_d)
    eye(g, 58, 62, 7)
    I(g, "M 50 58 L 42 52 M 54 55 L 50 46 M 60 54 L 60 45", "#26111F", w=2)
    soft(g, ell(66, 84, 9, 6), "#FF6BA6", 0.5, 2)
    P(g, spark_d(104, 28, 8, 1), "yellow", sh=False, flat=True)


def trunk_ridges(g, ctrl, w0, w1, col="#4A3B61", op=0.42):
    P0, p1, p2, P3 = ctrl
    for t in (0.28, 0.42, 0.56, 0.70, 0.82):
        x, y = bez(P0, p1, p2, P3, t)
        w = (w0 + (w1 - w0) * t) * 0.42
        I(g, f"M {f(x - w)} {f(y - 1.5)} Q {f(x)} {f(y + 3.5)} {f(x + w)} {f(y - 1.5)}", col, w=1.8, op=op)


@sym("1f418", "elephant: a grey elephant in left-facing side view with a huge flapped ear with a pink inner, a seamlessly attached tapering ridged trunk curling up at the tip, a warm ivory tusk, separated pillar legs with knee creases and visible toenails, a tail and a glossy eye")
def _(g):
    # Far-side legs (recessed darker slate-gray for clear 3D separation)
    for x in (66, 100):
        P(g, rr(x - 8, 68, 16, 40, 6), "rock", sh=True)
        for dx in (-4, 0, 4):
            I(g, ell(x + dx, 104.6, 2.3, 2.3), "#D8CEBE", op=0.95)
    # Tail clearly tinted so upper shaft never disappears on #FFFFFF
    L(g, "M 110 56 C 122 60 120 82 115 94", 4.2, "rock", sh=False)
    P(g, Shape().disc(115, 96, 3.6), "fur_dark", sh=False, flat=True)
    # Near-side legs
    for x in (52, 86):
        P(g, rr(x - 8.5, 68, 17, 42, 6.5), "fur_gray", sh=True)
        for dx in (-4.5, 0, 4.5):
            I(g, ell(x + dx, 106.4, 2.4, 2.4), "#E4DAC8", op=0.98)
        ticks(g, [((x - 6.6, 91), (x, 94.6), (x + 5, 91.4)), ((x - 5, 96.4), (x + 1, 99.4), (x + 6.6, 96))], "#4A3B61", 0.45, w=2.0)
    # Torso
    P(g, ell(76, 58, 39, 29), "fur_gray", bbox=(37, 29, 115, 87), gloss=True, crown=0.65)
    P(g, ribbon_d([(35, 66), (30, 84), (36, 96), (48, 93)], 11, 4), "cream", hem=True, sh=True, bbox=(24, 62, 52, 102))
    trunk = ((30, 56), (22, 78), (10, 90), (14, 102))
    head_trunk = Shape().disc(39, 50, 22).fill(ribbon_d(bez_pts(*trunk), 23, 11))
    P(g, head_trunk, "fur_gray", sh=True, bbox=(8, 28, 61, 110), gloss=True, crown=0.6)
    trunk_ridges(g, trunk, 22, 11)
    # Big floppy elephant ear
    P(g, Shape().fill(ell(60, 54, 16.5, 23)).tf(R(8, 60, 54)), "fur_gray", sh=True, bbox=(42, 30, 78, 78), gloss=True)
    P(g, Shape().fill(ell(60, 56, 9.5, 16)).tf(R(8, 60, 56)), "rose", sh=False, flat=True)
    ticks(g, [((64.4, 42.6), (55, 52), (55.6, 69))], "#B02E6E", 0.22, w=2.4)
    eye_s(g, 33, 45, 3.6)
    I(g, "M 28 39 Q 34 35 40 39", "#4A3B61", w=2.2, op=0.6)


RAMP_MAMMOTH_FAR_TUSK = dict(highlight="#F0DFB4", core="#D8BE84", falloff="#B08E58", deep="#76592F", bounce="#E2C896")


@sym("1f9a3", "mammoth: a shaggy rust-brown woolly mammoth in left-facing side view with a high domed head, a seamlessly merged tapering ridged trunk, a long pointed ivory tusk sweeping upward, a shaggy skirt over thick legs with toenails and a tucked curved tail")
def _(g):
    L(g, "M 108 70 C 120 74 120 90 115 98", 6.0, "brown", sh=True, flat=False)
    for x in (66, 100):
        P(g, rr(x - 9, 80, 18, 30, 7), "plum", sh=True)
    for x in (52, 86):
        P(g, rr(x - 9.5, 80, 19, 33, 7), "brown", sh=True)
        for dx in (-5, 0, 5):
            I(g, ell(x + dx, 109.6, 2.4, 2.4), "#D9BE94", op=0.95)
    P(g, ribbon_d([(32, 70), (18, 84), (7, 76), (9, 62)], 8, 3.6), RAMP_MAMMOTH_FAR_TUSK, sh=False, bbox=(5, 60, 36, 88))
    coat = ("M 24 46 C 20 24 34 9 52 10 C 66 11 72 22 74 30 C 80 34 86 30 96 34 C 110 40 118 58 116 76 "
            "C 118 90 112 102 104 100 C 101 108 92 108 88 100 C 84 108 74 108 70 100 C 66 108 56 108 52 98 "
            "C 48 102 40 100 40 92 C 40 82 46 72 46 66 C 34 68 26 60 24 46 Z")
    trunk = ((35, 50), (30, 76), (16, 86), (19, 106))
    P(g, Shape().fill(coat).fill(ribbon_d(bez_pts(*trunk), 23, 11)), "brown", bbox=(12, 8, 118, 112), gloss=True, crown=0.6)
    trunk_ridges(g, trunk, 22, 11, "#3B1A2E", 0.45)
    for d in ("M 58 74 Q 57 87 52.4 97", "M 74 66 Q 74 84 70.2 99", "M 90 62 Q 91 82 88.2 99", "M 104 62 Q 108 82 104.4 99", "M 40 14 Q 48 18 50 26", "M 56 14 Q 62 19 62 27"):
        I(g, d, "#54222D", w=2.6, op=0.45)
    P(g, "M 64 36 C 76 34 80 46 76 58 C 73 66 64 66 62 58 C 60 50 58 40 64 36 Z", "wood", sh=True, bbox=(58, 34, 80, 66), gloss=False)
    P(g, ribbon_d([(42, 62), (36, 82), (20, 88), (9, 78), (11, 66)], 11, 4), "cream", sh=True, hem=True, bbox=(6, 60, 48, 94), gloss=False)
    eye_s(g, 42, 40, 3.8)
    I(g, "M 37 33 Q 43 29 49 33", "#3B1A2E", w=2.4, op=0.6)


def curl_shade(g, cx, cy, rx, ry, a0, a1, n):
    """Shade on the lower right of one wool puff: it ends at the puff outline and its inner edge is a row of curls."""
    at = lambda a, k: (cx + rx * k * math.cos(math.radians(a)), cy + ry * k * math.sin(math.radians(a)))
    d = "M " + " ".join(f(v) for v in at(a0, 0.95))
    for i in range(n):
        end = at(a0 + (a1 - a0) * (i + 1) / n, 0.95 if i == n - 1 else 0.66)
        d += " Q " + " ".join(f(v) for v in (*at(a0 + (a1 - a0) * (i + 0.5) / n, 0.98), *end))
    rim = [at(a1 + (a0 - a1) * k / 12, 0.95) for k in range(1, 13)]
    I(g, d + " L " + " L ".join(f"{f(u)} {f(v)}" for u, v in rim) + " Z", "#6B77AE", op=0.42)


RAMP_POODLE = dict(highlight="#F3F4FF", core="#D5DAF6", falloff="#A9B2E2", deep="#6873AC", bounce="#C4B8F4")
RAMP_POODLE_FAR = dict(highlight="#C6CCEC", core="#A4ADDC", falloff="#848EC4", deep="#56609A", bounce="#A89CD8")


@sym("1f429", "poodle: a light-mode-safe white poodle with scalloped curl edges on every pom-pom and coat mass in left-facing side view with a seamlessly blended topknot, a shaved cream muzzle with a plum nose, fluffy ear puffs, a ruffed chest, a fluffy haunch, tapered shaved legs with pom-pom cuffs and a pom-pom tail")
def _(g):
    for x, fx in ((66, 64), (92, 98)):
        P(g, ribbon_d([(x, 70), (fx, 104)], 10, 8), RAMP_POODLE_FAR, sh=False)
        P(g, ell(fx, 104, 8.5, 7.5), RAMP_POODLE_FAR, sh=False, bbox=(fx - 9, 96, fx + 9, 112))
    for x, fx in ((50, 46), (84, 87)):
        P(g, ribbon_d([(x, 70), (fx, 108)], 11, 9), RAMP_POODLE, sh=True)
        P(g, ell(fx - 1, 109, 10.5, 8.5), RAMP_POODLE, hem=True, sh=True, bbox=(fx - 12, 100, fx + 10, 118), gloss=False)
    coat = (Shape().disc(54, 66, 21).disc(91, 63, 17).fill(rr(56, 56, 36, 22, 11))
            .fill(ribbon_d([(98, 56), (108, 48), (110, 40)], 9, 7)).disc(111, 35, 10.5)
            .fill(ribbon_d([(34, 48), (46, 62)], 20, 24)).disc(34, 44, 15)
            .fill("M 28 42 C 18 42 8 46 8 54 C 8 61 14 63 22 62 L 36 60 Z")
            .disc(37, 26, 13.5))
    P(g, coat, RAMP_POODLE, hem=True, sh=True, bbox=(8, 12, 122, 90), gloss=False, crown=0.6)
    L(g, "M 28 58 Q 38 69 50 72", 5.0, "pink", sh=False, flat=True, clip="M 30.6 60.7 L 33.2 64.2 L 32.4 74 L 60 80 L 60 56 L 40 56 Z")
    P(g, Shape().disc(48, 46, 8.5).disc(50, 57, 9.5).disc(50, 68, 8.5), RAMP_POODLE_FAR, sh=True, bbox=(40, 38, 60, 78), gloss=False)
    for cx, cy, rx, ry, a0, a1, n in ((37, 26, 13.5, 13.5, -60, 45, 4), (111, 35, 10.5, 10.5, -50, 95, 4), (91, 63, 17, 17, -45, 100, 5), (54, 66, 21, 21, 30, 150, 5),
                                      (45, 109, 10.5, 8.5, -30, 140, 5), (86, 109, 10.5, 8.5, -30, 140, 5), (48, 46, 8.5, 8.5, 0, 180, 4), (50, 57, 9.5, 9.5, 0, 180, 4)):
        curl_shade(g, cx, cy, rx, ry, a0, a1, n)
    I(g, "M 27 36 Q 37 40 47 34 M 76 58 Q 76 68 82 76", "#6B77AE", w=2.2, op=0.6)
    I(g, ell(10.8, 52, 4.0, 3.4), "#26111F")
    I(g, "M 13 59 Q 19 61 25 58", INKC, w=1.9)
    eye_s(g, 30, 45, 3.8)
    P(g, circ(37, 69.4, 4.2), "gold", sh=True, bbox=(33, 65, 41, 73.4), gloss=False, shadow=PAPER_SHADE)


@sym("1f9ae", "guide dog: a golden labrador in left-facing side view with two straight front legs, two angled hind legs, toe lines on the near paws, a white harness with a red chest strap and a dark steel handle sweeping back toward a handler, a floppy ear, a cream muzzle and a happy tongue")
def _(g):
    far = _far_ramp("gold")
    coat = (10, 24, 108, 114)

    def front(x, bot, fur, sh):
        leg = Shape().fill(rpoly([(x - 7, 66), (x + 7, 66), (x + 4.4, bot), (x - 4.4, bot)], 3.5)).fill(ell(x - 1.6, bot - 1, 6.6, 4))
        P(g, leg, fur, sh=sh, bbox=coat, crown=0)

    def hind(dx, bot, fur, sh):
        d = smooth_d([(80 + dx, 60), (82 + dx, 78), (89 + dx, 90), (87 + dx, bot), (96 + dx, bot), (101 + dx, 91), (103 + dx, 80), (105 + dx, 62)], closed=True)
        P(g, Shape().fill(d).fill(ell(89.7 + dx, bot - 1, 6.6, 4)), fur, sh=sh, bbox=coat, crown=0)

    front(61, 106, far, False)
    hind(-12, 106, far, False)
    tail_up("gold", 8)(g, 102, 58)
    front(47, 110, "gold", True)
    hind(0, 110, "gold", True)
    for fx in (45.4, 89.7):
        I(g, f"M {f(fx - 3.2)} 108.2 V 111 M {f(fx + 0.4)} 108.2 V 111.4", INKC, w=1.5, op=0.55)
    barrel = smooth_d([(38, 58), (48, 44), (72, 41), (96, 45), (106, 60), (99, 75), (82, 76), (66, 81), (48, 82), (39, 74)], closed=True)
    neck = rpoly([(24, 37), (40, 34), (62, 42), (58, 76), (30, 60)], 8)
    P(g, Shape().fill(barrel).fill(neck).fill(circ(28, 46, 17)), "gold", bbox=(10, 28, 106, 84), crown=0.6)
    L(g, "M 62 38 Q 67 62 62 86", 8, "white_fur", sh=False, hem=True, clip=barrel)
    L(g, "M 62 62 Q 48 72 34 68", 7.6, "white_fur", sh=False, hem=True, clip=barrel)
    L(g, "M 60 63 Q 48 72 34 68", 3.2, "red", sh=False, flat=True, clip=barrel)
    L(g, "M 60 42 L 84 20 Q 90 14 97 19 L 100 22 Q 105 27 98 33 L 76 41.6", 4.8, "rock", sh=True, flat=False)
    L(g, "M 86 18 L 99 27", 7.4, "slate", sh=True, flat=True)
    L(g, "M 53 45.5 Q 65 40.5 79 42", 6.4, "white_fur", sh=True, hem=True)
    muzzle(g, 16, 53, 10, 8, "cream")
    nose(g, 9, 50, 4.4, 3.4, "plum")
    eye_s(g, 23, 43, 3.4)
    ear_f("wood", 11, 26)(g, 28, 46, 18)
    P(g, "M 9.6 57 C 9.6 63.4 13 66.4 18 66 C 24 65.4 27.4 61 27 54 Z", "cream", sh=False, bbox=(9, 48, 27, 66), crown=0.3)
    I(g, Shape().disc(17, 52, 1.1) + Shape().disc(20.4, 54, 1.1) + Shape().disc(21, 50.4, 1.1), "#8A5626", op=0.65)
    I(g, "M 8.4 56.6 Q 14 59.6 24 56 C 22.6 60.6 19 62.6 15.6 62.2 C 12 61.8 9.4 59.8 8.4 56.6 Z", INKC)
    P(g, "M 11 61 C 11.6 59 18 58.8 18.6 61 L 18.2 66.4 C 17.8 71.4 11 71.2 10.8 66.4 Z", "tongue", sh=True, bbox=(11, 59, 19, 71), crown=0.4)
    I(g, "M 14.6 62.4 V 66.6", _tok.TONGUE_EDGE, w=1.2, op=0.55)


@sym("1f43e", "paw prints: two brown animal paw prints, each with a soft rounded bean-shaped main pad and four plump oval toe pads fanning above it, one tilted left and one lower right")
def _(g):
    def paw(cx, cy, rot, s):
        g.xf = mm(R(rot, cx, cy), S(s, s, cx, cy))
        # Soft rounded main paw pad (no sharp top peak!)
        pad_d = (f"M {f(cx)} {f(cy - 4)} C {f(cx + 12)} {f(cy - 4)} {f(cx + 21)} {f(cy + 8)} {f(cx + 18)} {f(cy + 20)} "
                 f"C {f(cx + 15)} {f(cy + 30)} {f(cx + 6)} {f(cy + 29)} {f(cx)} {f(cy + 25)} "
                 f"C {f(cx - 6)} {f(cy + 29)} {f(cx - 15)} {f(cy + 30)} {f(cx - 18)} {f(cy + 20)} "
                 f"C {f(cx - 21)} {f(cy + 8)} {f(cx - 12)} {f(cy - 4)} {f(cx)} {f(cy - 4)} Z")
        P(g, pad_d, "brown", sh=True, bbox=(cx - 22, cy - 6, cx + 22, cy + 32), gloss=True, crown=0.65)
        # Four plump rounded oval toe beans (no sharp pointed tips!)
        for dx, dy, a in ((-24, -3, -28), (-8.5, -17, -10), (8.5, -17, 10), (24, -3, 28)):
            P(g, Shape().fill(ell(cx + dx, cy + dy, 6.8, 9.2)).tf(R(a, cx + dx, cy + dy)),
              "brown", sh=True, bbox=(cx + dx - 10, cy + dy - 10, cx + dx + 10, cy + dy + 10), gloss=True)
        g.xf = None
    paw(41, 54, -18, 0.86)
    paw(87, 90, 16, 0.86)


@sym("1f422", "turtle: a green turtle in left-facing side view with a domed brown shell patterned with harmonious warm scutes over a smooth curved cream-olive plastron rim divided into scutes, an organically necked smiling head, stubby green legs with warm tan claws and a small pointed tail")
def _(g):
    # Far legs darkened slightly
    for x in (48, 92):
        P(g, rr(x - 7.5, 82, 15, 22, 6), "green", sh=True)
    # Near legs with warm tan claws (visible on #FFFFFF!)
    for x in (38, 84):
        P(g, rr(x - 8.5, 82, 17, 25, 7), "lime", sh=True)
        for dx in (-4.5, 0, 4.5):
            I(g, ell(x + dx, 105.5, 2.2, 2.5), "#D9A062", op=0.95)
    # Small pointed tail
    P(g, "M 98 88 C 108 89 116 92 120 95 C 114 98 104 98 94 92 Z", "lime", sh=True)
    turtle_head = Shape().fill(ell(17, 68, 12.5, 12)).fill(ribbon_d([(20, 72), (30, 80), (44, 82)], 17, 17))
    P(g, turtle_head, "lime", sh=True, bbox=(5, 58, 52, 92), gloss=False)
    I(g, Shape().fill(ell(21, 60.6, 2.4, 1.8)) + Shape().fill(ell(25.4, 66, 2, 2.4)) + Shape().fill(ell(20.4, 68, 1.6, 1.8)), "#4FA81E", op=0.6)
    # Domed shell with harmonious dome-following scutes (no clashing dark pentagon!)
    sh = "M 27 88 C 28 34 112 34 114 88 Z"
    P(g, sh, "wood", bbox=(18, 36, 114, 88), gloss=True, crown=0.65)
    hexp = lambda cx, cy, rx, ry: rpoly([(cx + rx * math.cos(math.radians(60 * i)), cy + ry * math.sin(math.radians(60 * i))) for i in range(6)], 3.2)
    for cx, cy, rx, ry in ((66, 55, 14, 10), (42, 60, 12, 9), (90, 60, 12, 9), (34, 76, 12, 8), (66, 75, 14, 8.5), (98, 76, 12, 8)):
        P(g, hexp(cx, cy, rx, ry), "sand", sh=False, flat=False, bbox=(cx - rx, cy - ry, cx + rx, cy + ry), gloss=False, clip=sh, op=0.32)
        I(g, hexp(cx, cy, rx, ry), "#6E3A26", w=2.0, op=0.45, clip=sh)
    # Smooth curved warm-sand plastron rim (replaces neon-green square-window bar!)
    rim_d = "M 27 86 C 48 83 90 83 114 86 C 116 90 112 94 106 94 L 35 94 C 29 94 25 90 27 86 Z"
    P(g, rim_d,
      "sand", sh=True, bbox=(16, 83, 116, 94), gloss=False, crown=0.35)
    for cx, lean in ((40, -1.4), (53, -0.8), (66, 0), (79, 0.4), (92, 0.8), (104, 1.4)):
        I(g, f"M {f(cx)} 82 L {f(cx + lean)} 96", "#A8622E", w=1.8, op=0.55, clip=rim_d)
    eye_s(g, 12.5, 64.5, 3.2)
    I(g, Shape().disc(8, 72, 1.3), "#1B6E3A")
    I(g, "M 8 77 Q 14 82 21 77", INKC, w=2.2)


@sym("1f98e", "lizard: a green lizard seen from above on a diagonal with a single organic flowing head, slender oval torso and sinuous tapering tail, jointed legs ending in round-toed feet rooted under the torso, bulging eyes and a few bold back spots")
def _(g):
    g.xf = R(-20, 64, 64)
    # Four jointed legs rooted cleanly UNDER the torso
    for sx in (-1, 1):
        for y, fwd in ((46, -1), (82, 1)):
            x0 = 64 + sx * 10
            # the hind foot on the tail side is tucked up, clear of the tail tip
            pts = [(x0, y), (64 + sx * 30, y + fwd * -5), (64 + sx * 38, y + (4 if sx > 0 and fwd > 0 else fwd * 10))]
            L(g, f"M {pts[0][0]} {pts[0][1]} Q {pts[1][0]} {pts[1][1]} {pts[2][0]} {pts[2][1]}", 6.8, "green", sh=True, flat=False)
            fx, fy = pts[2]
            toes = Shape().disc(fx, fy, 4.8)
            for k in (-1, 0, 1):
                tx, ty = fx + sx * 2.5 + k * 5.2, fy + fwd * 6.5 + 2 - abs(k) * fwd * 1.5
                toes.line(fx, fy, tx, ty, 4.0).disc(tx, ty, 2.7)
            P(g, toes, "green", sh=False, flat=True)
    # Unified seamless organic body: wedge head + smooth oval torso + sinuous tapering tail (ZERO sharp rectangle or gap!)
    tail_d = ribbon_d(bez_pts((64, 84), (62, 106), (86, 112), (112, 102)), 18, 3)
    head_d = "M 64 9 C 73 9 79 18 78 28 C 77 35 75 39 71 43 H 57 C 53 39 51 35 50 28 C 49 18 55 9 64 9 Z"
    torso_d = ell(64, 62, 14.5, 27)
    body_shape = Shape().fill(tail_d).fill(torso_d).fill(head_d)
    P(g, body_shape, "green", sh=True, bbox=(44, 10, 116, 114), gloss=True, crown=0.65)
    # Dorsal markings cleanly clipped inside torso ellipse
    for x, y, rx, ry in ((60, 45, 4.6, 3.8), (69, 56, 5.4, 4.4), (58, 66, 5.0, 4.6), (68, 77, 4.4, 3.8), (62, 90, 3.6, 3.2), (73, 102, 3.0, 2.6)):
        I(g, ell(x, y, rx, ry), "#0D696B", op=0.6)
        I(g, Shape().disc(x - 1, y - 1, rx * 0.34), "#E4F76A")
    # Bulging lizard eyes
    for s in (-1, 1):
        P(g, circ(64 + s * 9.5, 19, 4.8), "lime", sh=True, flat=False)
        I(g, Shape().disc(64 + s * 9.5, 19, 2.5), "#26111F")
        I(g, Shape().disc(64 + s * 9.5 - 0.8, 18, 0.9), "#FFFFFF")
    g.xf = None


@sym("1fab8", "coral: a vibrant pink-coral reef cluster with seamlessly unified organic branching arms, smooth rounded branch tips dotted with tiny subtle pores of mixed sizes, and a natural warm rocky reef base")
def _(g):
    # Natural warm rocky reef holdfast (replaces flat sci-fi purple portal & cyan halo!)
    P(g, "M 26 112 C 30 100 48 98 64 100 C 80 98 98 100 102 112 C 98 118 82 119 64 119 C 46 119 30 118 26 112 Z",
      "rock", sh=True, bbox=(26, 98, 102, 119), gloss=False, crown=0.35)
    # Single unified branching coral silhouette (zero overlapping tube butt-ends!)
    branches = Shape()
    for d, w in (("M 64 104 C 64 84 62 66 56 44 C 53 32 52 24 54 16", 15),
                 ("M 64 96 C 78 84 90 68 94 40 C 95 34 96 30 96 26", 13),
                 ("M 64 100 C 48 88 34 76 28 50 C 27 44 26 40 27 36", 13),
                 ("M 56 58 C 46 48 38 38 34 24", 10.5),
                 ("M 88 64 C 98 56 108 48 112 36", 10),
                 ("M 64 78 C 72 62 76 48 76 34", 10)):
        branches = branches.stroke(d, w)
    # Smooth rounded holdfast base where trunk grips the rock (zero sharp corners)
    branches = branches.fill(ell(64, 106, 15, 7))
    P(g, branches, "rose", sh=True, bbox=(18, 10, 118, 114), gloss=True, crown=0.65)
    for x, y in ((54, 17), (34, 25), (27, 37), (76, 35), (96, 27), (112, 37),
                 (62, 62), (38.6, 75), (82, 74), (66, 92)):
        I(g, circ(x, y, 2.2), "#FFE3EE", op=0.65)
        I(g, circ(x + 0.4, y + 0.5, 1.0), "#B02E6E", op=0.45)
    for x, y, r_ in ((58, 32, 1.5), (52, 28, 1.2), (59, 47, 1.7), (29.6, 49.6, 1.6), (32.6, 61.4, 1.3), (42, 39, 1.3), (47.6, 49, 1.6), (94, 40, 1.3), (91, 52, 1.7), (74, 48, 1.4),
                     (71, 61, 1.6), (105, 48, 1.5), (97, 57, 1.2), (74.6, 82, 1.3), (62, 76, 1.3)):
        I(g, circ(x, y, r_), "#C43A7E", op=0.4)


@sym("1fabc", "jellyfish: a translucent pink-lavender jellyfish with a domed bell, organic inner bell lobes, undulating scalloped rim and cohesive pink-lavender flowing tentacles")
def _(g):
    # Cohesive translucent pink-lavender tentacles rooted cleanly up under the bell rim (visible on BOTH #FFFFFF and #1E1F22!)
    for i, x in enumerate((32, 43, 54, 64, 74, 85, 96)):
        d = f"M {x} 58 C {x - 7} 78 {x + 7} 92 {x} 104 C {x - 5} 111 {x + 3} 116 {x + 1} 121"
        L(g, d, 3.4, "rose" if i % 2 else "purple", sh=False, flat=True, op=0.72)
    for x in (48, 64, 80):
        P(g, Shape().fill(taper_d((x, 58), (x - 10, 80), (x + 10, 92), (x, 112), 10, 3.5)).disc(x, 112, 1.75), "pink", sh=False, flat=True, op=0.76)
        I(g, f"M {x} 64 C {x - 7} 82 {x + 7} 92 {x} 107", "#FFE3EE", w=1.5, op=0.72)
    # Translucent jellyfish bell with gentle undulating scallops
    bell = ("M 14 66 C 14 14 114 14 114 66 C 106 60 98 60 90 66 C 82 60 72 60 64 66 "
            "C 56 60 46 60 38 66 C 30 60 22 60 14 66 Z")
    P(g, bell, "pink", bbox=(14, 14, 114, 68), gloss=True, crown=0.85, op=0.84)
    # Soft translucent inner dome + organic horseshoe lobes (replaces geometric ship-wheel!)
    P(g, "M 30 60 C 30 30 98 30 98 60 C 84 53 74 53 64 59 C 54 53 44 53 30 60 Z",
      "rose", sh=False, flat=True, op=0.42, clip=bell)
