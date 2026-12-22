"""Second-pass redraws of the weakest Animals & Nature glyphs (§22.2)."""
import math
from animals.kit import *
from animals.kit import _tok
from reg import sym
from animals.quad import _far_ramp, quad, belly_patch, ear_f, ear_p, tail_up, spots


@sym("1f98d", "gorilla: a dark violet-grey head with a tufted sagittal crest, heavy sculpted brow ridge shading warm dark-brown eyes, a broad flat nose with flared nostrils, a wide slate muzzle with a calm mouth line and small rounded ears")
def _(g):
    for s in (-1, 1):
        ear_rd(g, 64 + s * 46, 68, 9.5, "fur_dark", "rock")
    # Rugged gorilla head with natural tufted crown crest (matte fur, no plastic helmet gloss!)
    head_d = ("M 20 74 C 16 44 26 24 42 16 C 48 10 56 8 64 9 C 72 8 80 10 86 16 "
              "C 102 24 112 44 108 74 C 106 102 88 116 64 116 C 40 116 22 102 20 74 Z")
    P(g, head_d, "fur_dark", bbox=(16, 8, 112, 116), gloss=False, crown=0.35)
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
    # Calm sculpted mouth line
    I(g, "M 45 100 Q 64 106 83 100", "#26111F", w=3.2)
    rim_all(g, op=0.58)


@sym("1f9a7", "orangutan: a shaggy copper-orange orangutan head with tousled hair tufts along the crown and hanging side locks, a wide tan face framed by cheek flanges, an organic brow ridge, warm dark eyes, small nostrils and a gentle smile")
def _(g):
    # Shaggy, tousled reddish-orange orangutan fur silhouette (tufted crown + hanging locks, no plastic parka ring!)
    hair = ("M 16 74 C 10 54 14 34 26 22 C 30 14 40 12 46 15 C 54 8 66 8 72 13 C 80 9 92 12 96 20 "
            "C 110 30 116 52 112 76 C 114 92 108 108 98 116 C 92 108 88 106 84 114 C 76 118 52 118 44 114 "
            "C 40 106 36 108 30 116 C 20 108 14 92 16 74 Z")
    P(g, hair, "orange", bbox=(10, 8, 118, 118), gloss=False, crown=0.4)
    # Soft organic shaggy hair strands clipped strictly inside fur silhouette
    for d in ("M 28 24 C 20 46 18 76 24 104", "M 38 18 C 30 42 28 74 32 102",
              "M 90 18 C 98 42 100 74 96 102", "M 100 24 C 108 46 110 76 104 104",
              "M 54 14 C 52 24 54 32 56 36", "M 74 14 C 76 24 74 32 72 36"):
        I(g, d, "#B83428", w=2.4, op=0.36, clip=hair)
    # Wide cheek flanges (characteristic adult orangutan framing)
    P(g, "M 32 42 C 36 28 92 28 96 42 C 106 54 106 78 96 94 C 88 106 76 110 64 110 C 52 110 40 106 32 94 C 22 78 22 54 32 42 Z",
      "wood", sh=True, bbox=(22, 28, 106, 110), gloss=False, crown=0.4)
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
    # Subtle snout mound, nostrils and friendly mouth
    I(g, ell(59, 73, 2.3, 1.8), "#54222D", op=0.9)
    I(g, ell(69, 73, 2.3, 1.8), "#54222D", op=0.9)
    I(g, "M 49 87 Q 64 95 79 87", "#54222D", w=3.0)
    # Shaggy chin beard tufts
    P(g, "M 44 102 C 50 112 58 116 64 114 C 70 116 78 112 84 102 C 74 107 54 107 44 102 Z",
      "orange", sh=False, flat=True)


@sym("1f984", "unicorn: a white unicorn head in left-facing profile with a long gold spiral horn, a pointed ear, a soft muzzle with a pink nose and nostril, a long-lashed glossy eye, pink cheek blush and a flowing pink, purple and teal mane streaming to the right")
def _(g):
    for d, c in (("M 60 18 C 88 10 118 30 112 66 C 108 90 114 104 104 120 C 100 100 94 86 96 64 C 98 44 84 28 58 24 Z", "teal"),
                 ("M 56 22 C 84 18 110 38 104 70 C 100 94 104 106 96 120 C 90 104 88 90 90 70 C 92 50 78 34 54 30 Z", "purple"),
                 ("M 52 28 C 76 28 98 46 92 74 C 88 92 90 102 84 114 C 80 100 80 88 82 72 C 84 54 70 42 50 38 Z", "pink")):
        P(g, d, c, sh=True, gloss=True, bbox=(50, 10, 118, 120))
    # Smooth equine head & clean tapered jaw/neck curve (light-mode-safe white_fur + hem)
    head = ("M 14 86 C 12 74 20 68 28 64 L 40 36 C 48 22 70 20 82 30 C 96 44 94 78 82 104 "
            "C 75 116 62 118 52 114 C 46 106 42 100 32 100 C 20 101 14 95 14 86 Z")
    P(g, head, "white_fur", hem=True, bbox=(12, 20, 96, 118), gloss=True, crown=0.65)
    P(g, ell(26, 88, 13.5, 11.5), "pink", sh=False, bbox=(12, 76, 40, 100), flat=False)
    I(g, ell(20, 86, 2.4, 3.4), "#B02E6E")
    I(g, "M 15 92 Q 24 97 33 95", "#B02E6E", w=2.2)
    ear_pt(g, 62, 28, 20, 28, 14, "white_fur", "pink", hem=True)
    # Gold spiral horn with spiral bands cleanly clipped inside the horn cone
    horn_d = rpoly([(46, 38), (62, 38), (40, 4)], 2)
    P(g, horn_d, "gold", sh=True, bbox=(36, 4, 66, 38), gloss=True)
    I(g, "M 42 33 L 62 27 M 40 25 L 58 19 M 38 17 L 54 11 M 37 10 L 48 6", "#D97D14", w=2.2, clip=horn_d)
    eye(g, 58, 62, 7)
    I(g, "M 50 58 L 42 52 M 54 55 L 50 46 M 60 54 L 60 45", "#26111F", w=2)
    soft(g, ell(66, 84, 9, 6), "#FF6BA6", 0.5, 2)
    P(g, spark_d(104, 28, 8, 1), "yellow", sh=False, flat=True)


def trunk_shape(base, tip_curl, w0=24, w1=9):
    P0, P3 = base, tip_curl
    p1 = (P0[0] - 8, P0[1] + 26)
    p2 = (P3[0] - 12, P3[1] - 20)
    return taper_d(P0, p1, p2, P3, w0, w1), (P0, p1, p2, P3)


def trunk_ridges(g, ctrl, w0, w1, col="#4A3B61", op=0.42):
    P0, p1, p2, P3 = ctrl
    for t in (0.28, 0.42, 0.56, 0.70, 0.82):
        x, y = bez(P0, p1, p2, P3, t)
        w = (w0 + (w1 - w0) * t) * 0.42
        I(g, f"M {f(x - w)} {f(y - 1.5)} Q {f(x)} {f(y + 3.5)} {f(x + w)} {f(y - 1.5)}", col, w=1.8, op=op)


@sym("1f418", "elephant: a grey elephant in left-facing side view with a huge flapped ear with a pink inner, a seamlessly attached tapering ridged trunk curling up at the tip, a warm ivory tusk, separated pillar legs with visible toenails, a tail and a glossy eye")
def _(g):
    # Far-side legs (recessed darker slate-gray for clear 3D separation)
    for x in (66, 100):
        P(g, rr(x - 8, 68, 16, 40, 6), "rock", sh=True)
        for dx in (-4, 0, 4):
            I(g, ell(x + dx, 106.5, 2.3, 2.5), "#D8CEBE", op=0.95)
    # Tail clearly tinted so upper shaft never disappears on #FFFFFF
    L(g, "M 110 56 C 122 60 120 82 115 94", 4.2, "rock", sh=False)
    P(g, Shape().disc(115, 96, 3.6), "fur_dark", sh=False, flat=True)
    # Near-side legs
    for x in (52, 86):
        P(g, rr(x - 8.5, 68, 17, 42, 6.5), "fur_gray", sh=True)
        for dx in (-4.5, 0, 4.5):
            I(g, ell(x + dx, 108.5, 2.4, 2.6), "#E4DAC8", op=0.98)
    # Torso
    P(g, ell(76, 58, 39, 29), "fur_gray", bbox=(37, 29, 115, 87), gloss=True, crown=0.65)
    # Unified head + trunk silhouette (zero flat horizontal top cap or corner!)
    td, ctrl = trunk_shape((30, 56), (14, 104), 22, 9)
    head_trunk = Shape().disc(39, 50, 22).fill(td)
    P(g, head_trunk, "fur_gray", sh=True, bbox=(8, 28, 61, 108), gloss=True, crown=0.6)
    trunk_ridges(g, ctrl, 22, 9)
    # Warm ivory tusk emerging smoothly from cheek/trunk junction
    P(g, "M 32 66 C 21 75 21 91 29 97 C 28 88 33 78 40 72 Z", "cream", hem=True, sh=True, bbox=(20, 66, 40, 97))
    # Big floppy elephant ear
    P(g, Shape().fill(ell(60, 54, 16.5, 23)).tf(R(8, 60, 54)), "fur_gray", sh=True, bbox=(42, 30, 78, 78), gloss=True)
    P(g, Shape().fill(ell(60, 56, 9.5, 16)).tf(R(8, 60, 56)), "rose", sh=False, flat=True)
    eye_s(g, 33, 45, 3.6)
    I(g, "M 28 39 Q 34 35 40 39", "#4A3B61", w=2.2, op=0.6)


@sym("1f9a3", "mammoth: a shaggy rust-brown woolly mammoth in left-facing side view with a high domed head, a seamlessly merged tapering ridged trunk, a long pointed ivory tusk sweeping upward, a shaggy skirt over thick legs and a tucked curved tail")
def _(g):
    # Tail tucked behind the rear flank
    L(g, "M 108 68 C 122 72 121 90 115 98", 5.6, "brown", sh=True, flat=False)
    # Far and near legs
    for x in (63, 99):
        P(g, rr(x - 9, 80, 18, 28, 6), "plum", sh=True)
    for x in (50, 86):
        P(g, rr(x - 9.5, 80, 19, 30, 6), "brown", sh=True)
    # Shaggy body with organic uneven hem
    P(g, "M 34 40 C 30 10 72 6 86 24 C 110 28 120 56 113 84 L 104 104 L 94 92 L 82 106 L 70 92 L 58 106 L 46 92 L 38 102 Z",
      "wood", bbox=(28, 6, 120, 106), gloss=True, crown=0.65)
    # Organic varied shaggy fur lines (not identical parallel bars!)
    for d in ("M 50 56 Q 47 76 44 92", "M 61 64 Q 58 82 56 98", "M 73 58 Q 70 76 68 90",
              "M 85 62 Q 83 80 80 98", "M 96 54 Q 95 74 92 90", "M 105 64 Q 104 78 101 94"):
        I(g, d, "#54222D", w=2.0, op=0.36)
    # Unified domed head + tapering trunk (trunk starts cleanly inside head contour so zero corner notch!)
    td, ctrl = trunk_shape((40, 56), (18, 108), 20, 8.5)
    head_d = "M 31 44 C 29 14 60 8 75 24 C 83 34 64 66 40 70 C 31 64 31 54 31 44 Z"
    P(g, Shape().fill(head_d).fill(td), "brown", sh=True, bbox=(12, 8, 83, 112), gloss=True, crown=0.55)
    trunk_ridges(g, ctrl, 20, 8.5, "#3B1A2E", 0.45)
    # Naturally tapering curved ivory tusk ending in a crisp tip (warm cream-ivory so it pops on #FFFFFF)
    tusk_d = ("M 37 74 C 14 82 8 60 22 40 C 26 35 30 34 29 38 C 19 54 20 71 39 66 Z")
    P(g, tusk_d, "cream", sh=True, hem=True, bbox=(8, 34, 40, 82), gloss=True)
    I(g, "M 41 41 Q 49 34 57 38", "#54222D", w=2.4, op=0.6)
    eye_s(g, 45, 44, 3.4)


@sym("1f429", "poodle: a light-mode-safe white curly poodle in left-facing side view with a seamlessly blended topknot, a shaved cream muzzle with a plum nose, fluffy ear puffs, a ruffed chest, a fluffy haunch, tapered shaved legs with pom-pom cuffs and a pom-pom tail")
def _(g):
    # Far legs (recessed warm sand for depth)
    for x, bend in ((61, 0), (96, 5)):
        P(g, ribbon_d([(x, 72), (x + bend, 90), (x, 105)], 8, 6), "sand", sh=True)
        P(g, ell(x, 105, 7.2, 6.5), "white_fur", hem=True, sh=True, bbox=(x - 8, 98, x + 8, 112), gloss=False)
    # Tail stem + puff
    L(g, "M 98 64 C 105 63 108 61 110 58", 4.6, "sand", sh=False)
    P(g, circ(111, 56, 10.5), "white_fur", hem=True, sh=True, bbox=(100, 45, 122, 67), gloss=True)
    # Near legs (slightly tapered cream with fluffy ankle puffs)
    for x, bend in ((50, 0), (84, 5.5)):
        P(g, ribbon_d([(x, 72), (x + bend, 90), (x, 106)], 9, 6.6), "cream", sh=True)
        P(g, ell(x, 106, 7.8, 6.8), "white_fur", hem=True, sh=True, bbox=(x - 8, 99, x + 8, 113), gloss=True)
    # Fluffy poodle body + chest ruff
    P(g, Shape().disc(74, 62, 22).disc(91, 65, 17).disc(58, 66, 16).fill(ell(76, 66, 31, 19)).disc(46, 65, 14).disc(48, 52, 12),
      "white_fur", hem=True, sh=True, bbox=(32, 40, 109, 86), gloss=True, crown=0.6)
    # Shaved head + snout
    P(g, "M 18 50 C 16 41 28 35 40 41 C 50 47 46 61 40 69 C 30 73 18 65 18 50 Z", "cream", sh=True, bbox=(16, 35, 50, 73), gloss=True)
    P(g, "M 8 61 C 8 55 14 53 22 55 C 26 59 24 65 18 67 C 12 67 8 65 8 61 Z", "cream", sh=True, bbox=(8, 53, 26, 67))
    # Topknot seated flush onto head crown
    P(g, Shape().disc(34, 34, 10).disc(44, 30, 10.5).disc(26, 39, 7.8),
      "white_fur", hem=True, sh=True, bbox=(18, 19, 55, 47), gloss=True)
    # Fluffy hanging ear puffs
    P(g, Shape().disc(49, 49, 10.5).disc(46, 62, 9.5).disc(51, 73, 7.5),
      "white_fur", hem=True, sh=True, bbox=(36, 38, 60, 81), gloss=True)
    I(g, ell(10, 60, 3.6, 3.0), "#26111F")
    eye_s(g, 27, 51, 3.1)
    # Pink collar bow cleanly at the throat WITH a center knot
    P(g, Shape().fill(rpoly([(36, 72), (27, 65), (27, 79)], 2.5)).fill(rpoly([(36, 72), (45, 65), (45, 79)], 2.5)),
      "pink", sh=False, flat=True)
    P(g, circ(36, 72, 3.6), "rose", sh=False, flat=True)


@sym("1f9ae", "guide dog: a golden labrador in left-facing side view with two straight front legs, two angled hind legs, a white harness with a red chest strap and a dark steel handle sweeping back toward a handler, a floppy ear, a cream muzzle and a happy tongue")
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
    barrel = smooth_d([(38, 58), (48, 44), (72, 41), (96, 45), (106, 60), (99, 75), (82, 76), (66, 81), (48, 82), (39, 74)], closed=True)
    neck = rpoly([(24, 37), (40, 34), (62, 42), (58, 76), (30, 60)], 8)
    P(g, Shape().fill(barrel).fill(neck).fill(circ(28, 46, 17)), "gold", bbox=(10, 28, 106, 84), crown=0.6)
    L(g, "M 62 38 Q 67 62 62 86", 8, "white_fur", sh=False, hem=True, clip=barrel)
    L(g, "M 62 62 Q 48 72 34 68", 7.6, "white_fur", sh=False, hem=True, clip=barrel)
    L(g, "M 60 63 Q 48 72 34 68", 3.2, "red", sh=False, flat=True, clip=barrel)
    L(g, "M 60 42 L 84 20 Q 90 14 97 19 L 100 22 Q 105 27 98 33 L 74 43", 4.8, "rock", sh=True, flat=False)
    L(g, "M 86 18 L 99 27", 7.4, "slate", sh=True, flat=True)
    L(g, "M 53 45.5 Q 65 40.5 79 42", 6.4, "white_fur", sh=True, hem=True)
    muzzle(g, 16, 53, 10, 8, "cream")
    nose(g, 9, 50, 4.4, 3.4, "plum")
    eye_s(g, 23, 43, 3.4)
    ear_f("wood", 11, 26)(g, 28, 46, 18)
    P(g, "M 9.6 57 C 9.6 63.4 13 66.4 18 66 C 24 65.4 27.4 61 27 54 Z", "cream", sh=False, bbox=(9, 48, 27, 66), crown=0.3)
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


@sym("1f422", "turtle: a green turtle in left-facing side view with a domed brown shell patterned with harmonious warm scutes over a smooth curved cream-olive plastron rim, an organically necked smiling head, stubby green legs with warm tan claws and a small pointed tail")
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
    P(g, "M 98 88 C 108 89 116 92 120 95 C 114 98 104 98 98 95 Z", "lime", sh=True)
    # Organic neck connecting head cleanly under front shell edge
    P(g, "M 16 74 C 24 72 34 76 38 86 L 26 90 C 20 86 16 82 16 74 Z", "lime", sh=True)
    # Domed shell with harmonious dome-following scutes (no clashing dark pentagon!)
    sh = "M 18 88 C 20 34 112 34 114 88 Z"
    P(g, sh, "wood", bbox=(18, 36, 114, 88), gloss=True, crown=0.65)
    hexp = lambda cx, cy, rx, ry: rpoly([(cx + rx * math.cos(math.radians(60 * i)), cy + ry * math.sin(math.radians(60 * i))) for i in range(6)], 3.2)
    for cx, cy, rx, ry in ((66, 55, 14, 10), (42, 60, 12, 9), (90, 60, 12, 9), (34, 76, 12, 8), (66, 75, 14, 8.5), (98, 76, 12, 8)):
        P(g, hexp(cx, cy, rx, ry), "sand", sh=False, flat=False, bbox=(cx - rx, cy - ry, cx + rx, cy + ry), gloss=False, clip=sh, op=0.32)
        I(g, hexp(cx, cy, rx, ry), "#6E3A26", w=2.0, op=0.45, clip=sh)
    # Smooth curved warm-sand plastron rim (replaces neon-green square-window bar!)
    P(g, "M 18 86 C 42 83 90 83 114 86 C 116 90 112 94 106 94 L 26 94 C 20 94 16 90 18 86 Z",
      "sand", sh=True, bbox=(16, 83, 116, 94), gloss=False, crown=0.35)
    # Smiling turtle head with dark-green nostril (no blue dot!)
    P(g, ell(18, 71, 13.5, 12.5), "lime", bbox=(4, 58, 32, 84), gloss=True, sh=True)
    eye_s(g, 13, 67, 3.0)
    I(g, Shape().disc(8, 72, 1.3), "#1B6E3A")
    I(g, "M 8 77 Q 14 82 21 77", INKC, w=2.2)


@sym("1f98e", "lizard: a green lizard seen from above on a diagonal with a single organic flowing head, slender oval torso and sinuous tapering tail, jointed legs ending in three-toed feet rooted under the torso, bulging eyes and subtle dorsal stripes")
def _(g):
    g.xf = R(-20, 64, 64)
    # Four jointed legs rooted cleanly UNDER the torso
    for sx in (-1, 1):
        for y, fwd in ((46, -1), (82, 1)):
            x0 = 64 + sx * 10
            pts = [(x0, y), (64 + sx * 30, y + fwd * -5), (64 + sx * 38, y + fwd * 10)]
            L(g, f"M {pts[0][0]} {pts[0][1]} Q {pts[1][0]} {pts[1][1]} {pts[2][0]} {pts[2][1]}", 6.8, "green", sh=True, flat=False)
            for k in (-1, 0, 1):
                I(g, f"M {pts[2][0]} {pts[2][1]} l {sx * 2.5 + k * 4.5} {fwd * 6.5 + 2}", "#12A67C", w=3.2)
    # Unified seamless organic body: wedge head + smooth oval torso + sinuous tapering tail (ZERO sharp rectangle or gap!)
    tail_d = ribbon_d(bez_pts((64, 84), (62, 106), (86, 112), (112, 102)), 18, 3)
    head_d = "M 64 9 C 73 9 79 18 78 28 C 77 35 75 39 71 43 H 57 C 53 39 51 35 50 28 C 49 18 55 9 64 9 Z"
    torso_d = ell(64, 62, 14.5, 27)
    body_shape = Shape().fill(tail_d).fill(torso_d).fill(head_d)
    P(g, body_shape, "green", sh=True, bbox=(44, 10, 116, 114), gloss=True, crown=0.65)
    # Dorsal markings cleanly clipped inside torso ellipse
    I(g, "M 64 42 V 84", "#0D696B", w=2.8, op=0.5, clip=torso_d)
    for y in (48, 60, 72):
        I(g, f"M 53 {y} L 61 {y + 3} M 75 {y} L 67 {y + 3}", "#0D696B", w=2.4, op=0.55, clip=torso_d)
    for x, y in ((57, 54), (71, 64), (58, 74)):
        I(g, Shape().disc(x, y, 2.0), "#FFFAD1", op=0.9)
    # Bulging lizard eyes
    for s in (-1, 1):
        P(g, circ(64 + s * 9.5, 19, 4.8), "lime", sh=True, flat=False)
        I(g, Shape().disc(64 + s * 9.5, 19, 2.5), "#26111F")
        I(g, Shape().disc(64 + s * 9.5 - 0.8, 18, 0.9), "#FFFFFF")
    g.xf = None


@sym("1fab8", "coral: a vibrant pink-coral reef cluster with seamlessly unified organic branching arms, smooth rounded branch tips dotted with tiny subtle pores, and a natural warm rocky reef base")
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
                 (62, 62), (44, 72), (82, 74), (66, 92)):
        I(g, circ(x, y, 2.2), "#FFE3EE", op=0.65)
        I(g, circ(x + 0.4, y + 0.5, 1.0), "#B02E6E", op=0.45)


@sym("1fabc", "jellyfish: a translucent pink-lavender jellyfish with a glossy domed bell, softly clipped upper-left specular highlight, organic inner bell lobes, undulating scalloped rim and cohesive pink-lavender flowing tentacles")
def _(g):
    # Cohesive translucent pink-lavender tentacles rooted cleanly up under the bell rim (visible on BOTH #FFFFFF and #1E1F22!)
    for i, x in enumerate((32, 43, 54, 64, 74, 85, 96)):
        d = f"M {x} 58 C {x - 7} 78 {x + 7} 92 {x} 104 C {x - 5} 111 {x + 3} 116 {x + 1} 121"
        L(g, d, 3.4, "rose" if i % 2 else "purple", sh=False, flat=True, op=0.72)
    for x in (48, 64, 80):
        P(g, taper_d((x, 58), (x - 10, 80), (x + 10, 92), (x, 112), 10, 3.5), "pink", sh=False, flat=True, op=0.76)
        I(g, f"M {x} 64 C {x - 7} 82 {x + 7} 92 {x} 107", "#FFE3EE", w=1.5, op=0.72)
    # Translucent jellyfish bell with gentle undulating scallops
    bell = ("M 14 66 C 14 14 114 14 114 66 C 106 60 98 60 90 66 C 82 60 72 60 64 66 "
            "C 56 60 46 60 38 66 C 30 60 22 60 14 66 Z")
    P(g, bell, "pink", bbox=(14, 14, 114, 68), gloss=True, crown=0.85, op=0.84)
    # Soft translucent inner dome + organic horseshoe lobes (replaces geometric ship-wheel!)
    P(g, "M 30 60 C 30 30 98 30 98 60 C 84 53 74 53 64 59 C 54 53 44 53 30 60 Z",
      "rose", sh=False, flat=True, op=0.42, clip=bell)
    for s in (-1, 1):
        I(g, ell(64 + s * 13, 44, 9.5, 5.5), "#FFE3EE", op=0.45, clip=bell)
    # Specular highlight arc strictly inside AND clipped to the bell dome (zero floating highlight!)
    I(g, "M 26 52 C 28 33 44 22 64 20", "#FFFFFF", w=4.0, op=0.62, clip=bell)
