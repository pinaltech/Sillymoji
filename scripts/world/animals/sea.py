import math
"""Amphibian, reptiles, dragons, dinosaurs and marine life (27)."""
from animals.kit import *
from reg import sym

# Custom ramps for crisp light-mode and dark-mode separation across reptiles & sea life
RAMP_GOLD_HORN = dict(highlight="#FFF0A6", core="#F0B240", falloff="#C47B1A", deep="#7A440C", bounce="#FFD678")
RAMP_CLAW = dict(highlight="#FFF6DC", core="#E6CFA0", falloff="#B89968", deep="#6E5535", bounce="#F2DFB8")
RAMP_ICE_BELLY = dict(highlight="#EEF6FF", core="#CFE5FF", falloff="#9BC2F2", deep="#6B98D8", bounce="#C0DCFF")
RAMP_ORCA = dict(highlight="#5B658A", core="#2C3048", falloff="#181A2B", deep="#0F101C", bounce="#4A5478")
RAMP_SEAL_FAR = dict(highlight="#A3AED6", core="#838FC0", falloff="#6C78AA", deep="#4F5A88", bounce="#98A4D0")
RAMP_SHARK = dict(highlight="#B0C4E0", core="#748EB8", falloff="#4B6691", deep="#2B3E61", bounce="#96AED4")
RAMP_SHELL_WARM = dict(highlight="#FFF0D8", core="#F0C79C", falloff="#CF9568", deep="#945B3C", bounce="#F7D8B6")
RAMP_APERTURE = dict(highlight="#FF9AC2", core="#D64982", falloff="#8F1E50", deep="#520D2E", bounce="#E872A4")
RAMP_FAR_GREEN = dict(highlight="#78CF8E", core="#209B6A", falloff="#0E735E", deep="#084745", bounce="#4CB88C")


def _taper_pts(pts, w0, w1):
    return ribbon_d(pts, w0, w1)


def _sample_catmull(pts, segs=6):
    """Sample smooth polyline points along a Catmull-Rom spline through pts."""
    out = []
    n = len(pts)
    for i in range(n - 1):
        p0 = pts[max(0, i - 1)]
        p1 = pts[i]
        p2 = pts[i + 1]
        p3 = pts[min(n - 1, i + 2)]
        for k in range(segs):
            t = k / segs
            t2, t3 = t * t, t * t * t
            x = 0.5 * ((2 * p1[0]) + (-p0[0] + p2[0]) * t + (2 * p0[0] - 5 * p1[0] + 4 * p2[0] - p3[0]) * t2 + (-p0[0] + 3 * p1[0] - 3 * p2[0] + p3[0]) * t3)
            y = 0.5 * ((2 * p1[1]) + (-p0[1] + p2[1]) * t + (2 * p0[1] - 5 * p1[1] + 4 * p2[1] - p3[1]) * t2 + (-p0[1] + 3 * p1[1] - 3 * p2[1] + p3[1]) * t3)
            out.append((x, y))
    out.append(pts[-1])
    return out


@sym("1f438", "frog: a bright green frog face with two bulging glossy eyes on top of the head, a wide smiling mouth, two nostrils, rosy cheeks and a paler chin")
def _(g):
    for s in (-1, 1):
        P(g, circ(64 + s * 26, 34, 20), "green", sh=True, bbox=(18, 14, 110, 54), gloss=True)
    head(g, "green", cy=76, rx=52, ry=40)
    P(g, ell(64, 94, 36, 18), "lime", sh=False, flat=False)
    for s in (-1, 1):
        P(g, circ(64 + s * 26, 34, 14), "pearl", sh=False, hem=True)
        eye(g, 64 + s * 26, 34, 8)
    I(g, Shape().disc(58, 68, 2) + Shape().disc(70, 68, 2), "#0D696B")
    I(g, "M 26 86 Q 64 112 102 86", INKC, w=3.4)
    blush(g, 28, 88, 7, 4.4)
    blush(g, 100, 88, 7, 4.4)


@sym("1f40a", "crocodile: a sleek low-slung green crocodile in left-facing side view with embedded dorsal scutes, elongated snout with framed teeth, sweeping tail and rounded reptilian feet")
def _(g):
    # Dorsal scutes strictly seated INSIDE the curved back contour (zero floating spikes!)
    for sx, sy, rot in ((46, 61, -6), (56, 60, 0), (66, 61, 6), (76, 63, 12), (86, 67, 18), (96, 73, 22)):
        g.xf = R(rot, sx, sy)
        P(g, rpoly([(sx - 5, sy + 6), (sx, sy - 6), (sx + 5, sy + 6)], 1.6), "leaf", sh=False, bbox=(sx - 6, sy - 6, sx + 6, sy + 6))
        g.xf = None
    # Far-side reptilian legs behind body
    for x in (44, 78):
        P(g, rr(x - 5, 84, 11, 19, 5), RAMP_FAR_GREEN, sh=False, bbox=(x - 6, 84, x + 6, 104))
    # Unified sleek low-slung crocodile body + elongated snout + sweeping tapered tail
    body_d = (
        "M 8 73 C 8 64 20 63 36 63 L 48 59 C 64 56 84 60 100 72 "
        "C 109 78 115 84 119 91 C 107 93 96 92 84 91 "
        "C 62 93 34 91 10 81 Z"
    )
    P(g, body_d, "green", sh=True, bbox=(8, 56, 119, 94), gloss=True, crown=0.68)
    # Pale lime lower belly strip clipped strictly inside body_d
    P(g, "M 8 78 C 34 88 64 89 88 87.5 C 102 87 112 89.5 120 91 L 120 98 H 8 Z", "lime", sh=False, clip=body_d, flat=True)
    # Crisp dark mouthline framing bright white triangular teeth so they pop on #FFFFFF!
    I(g, "M 10 78 Q 25 84 42 79", "#0A4A48", w=3.2, clip=body_d)
    for x in (14, 21, 28, 35):
        I(g, rpoly([(x - 2.0, 79), (x + 2.0, 79), (x, 85)], 0.7), "#FFFFFF")
        I(g, f"M {x - 2} 79 L {x} 85 L {x + 2} 79", "#0A4A48", w=0.9, op=0.55)
    # Near-side rounded reptilian legs with 3-toed webbed feet seamlessly shaded into torso
    for x in (52, 86):
        leg = Shape().fill(rr(x - 6, 82, 13, 20, 6)).fill(ell(x - 3, 102, 10, 4.8))
        P(g, leg, "green", sh=True, bbox=(x - 14, 82, x + 10, 108), gloss=False, crown=0.55)
        for dx in (-9, -4, 1):
            I(g, Shape().disc(x + dx, 104, 1.5), "#0D5A58", op=0.65)
    # Yellow slit eye & snout nostril
    P(g, circ(45, 60, 5.8), "yellow", sh=False, bbox=(39, 54, 51, 66), gloss=True)
    I(g, ell(45, 60, 1.6, 4.4), INKC)
    I(g, Shape().disc(12, 68, 1.8), "#0D5A58")


@sym("1f40d", "snake: a green snake coiled in an S tapering smoothly to a pointed tail tip, with diamond markings, rounded head, snout nostril and forked red tongue")
def _(g):
    pts = [(32, 30), (56, 22), (86, 30), (100, 52), (84, 70), (50, 74), (30, 92), (48, 108), (82, 108), (112, 100)]
    dense = _sample_catmull(pts, segs=6)
    # Smoothly tapering snake body (thick mid-body tapering to slim pointed tail tip at (112, 100)!)
    snake_body = _taper_pts(dense, 17, 4.2)
    P(g, snake_body, "green", sh=True, bbox=(14, 16, 118, 118), gloss=True, crown=0.62)
    # Subtle lime dorsal stripe clipped inside body
    I(g, catmull(pts), "#9CF568", w=4.5, op=0.72, clip=snake_body)
    for x, y in pts[1:-2:2]:
        I(g, ell(x, y, 3.6, 3), "#0D696B", op=0.7, clip=snake_body)
    # Rounded head + forked red tongue + nostril on front snout (zero stray chin dot!)
    L(g, "M 18 33 L 10 35 M 11 35 L 7 32 M 11 35 L 7 38", 2.2, "red", sh=False, flat=True)
    P(g, ell(30, 30, 14, 12), "green", sh=True, bbox=(16, 18, 44, 42), gloss=True)
    eye_s(g, 28, 26, 3)
    I(g, Shape().disc(20, 30, 1.5), "#0D5A58")


@sym("1f432", "dragon face: a green dragon head with rich gold-amber curved horns, embedded swept ears, brow ridges, snout whiskers, sharp fangs and golden slit eyes")
def _(g):
    # Rich warm gold-amber horns popping boldly on #FFFFFF (inside y>=10)
    for s in (-1, 1):
        horn_pts = [(64 + s * 22, 38), (64 + s * 34, 24), (64 + s * 31, 10)]
        P(g, _taper_pts(horn_pts, 10.5, 4.2), RAMP_GOLD_HORN, sh=True, bbox=(22, 9, 106, 42), gloss=True)
        # Embedded swept dragon ears overlapping deeply into head sides (ZERO floating gaps!)
        ear_pt(g, 64 + s * 37, 52, 18, 22, s * 66, "green", "lime")
    # Small fiery golden-orange forehead crest tuft
    P(g, rpoly([(57, 35), (64, 21), (71, 35)], 2.5), "orange", sh=False, bbox=(56, 20, 72, 36))
    # Head & flared snout
    head(g, "green", cy=72, rx=44, ry=40)
    P(g, ell(64, 92, 31, 19), "lime", sh=False, bbox=(33, 73, 95, 111), gloss=False)
    # Curling golden dragon whiskers attached cleanly to the left & right edges of the snout!
    for s in (-1, 1):
        L(g, f"M {64 + s * 26} 90 Q {64 + s * 46} 90 {64 + s * 49} 106", 3.6, RAMP_GOLD_HORN, sh=False, flat=True)
        L(g, f"M {64 + s * 24} 95 Q {64 + s * 42} 99 {64 + s * 44} 112", 2.8, RAMP_GOLD_HORN, sh=False, flat=True)
    # Golden slit dragon eyes with sculpted green brow ridges
    for s in (-1, 1):
        P(g, ell(64 + s * 18, 60, 10.5, 7.8), "yellow", sh=False, bbox=(34, 52, 94, 68), gloss=True)
        I(g, ell(64 + s * 18, 60, 2.4, 6.8), "#26111F")
        I(g, Shape().disc(64 + s * 18 - 2.2, 57.5, 1.5), "#FFFFFF", op=0.9)
        L(g, f"M {64 + s * 8} 54 Q {64 + s * 18} 47 {64 + s * 30} 53", 4.2, "green", sh=False, flat=True)
        I(g, ell(64 + s * 12, 90, 4.2, 5.0), "#0D5A58")
    # Dark burgundy mouth framing clean sharp white fangs
    P(g, "M 42 103 Q 64 114 86 103 Q 64 107 42 103 Z", "plum", sh=False, bbox=(42, 102, 86, 114))
    I(g, "M 40 103 Q 64 114 88 103", INKC, w=2.8)
    for x in (48, 58, 70, 80):
        I(g, rpoly([(x - 2.8, 104), (x + 2.8, 104), (x, 111)], 0.8), "#FFFFFF")


@sym("1f409", "dragon: a green Chinese-style long dragon facing left coiled in tapered S curves with gold horns, front and hind clawed legs, orange dorsal ridge and flame-tufted tail")
def _(g):
    pts = [(42, 28), (62, 42), (94, 48), (102, 74), (80, 90), (50, 90), (26, 104)]
    dense = _sample_catmull(pts, segs=6)
    # Fiery orange flame tuft at tapered tail tip (x=14..32, y=98..114)
    P(g, "M 35 97 C 28 91 19 95 11 88 C 10 94 12 97 14 100 C 12 101 10 101 8 100 C 9 110 22 116 35 109 C 39 106 39 100 35 97 Z", "orange", sh=True, bbox=(8, 89, 36, 115))
    P(g, "M 33 100 C 27 96 22 99 17 96 C 17 100 19 101 20 103 C 18 104 16 104 14 104 C 18 110 27 110 33 107 Z", "yellow", sh=False, flat=True)
    # Dorsal spines sit on the body edge: along the back of the upper coil, then the top of the lower one
    for t, side in ((0.20, -1), (0.29, -1), (0.38, -1), (0.47, -1), (0.56, -1), (0.73, 1), (0.81, 1), (0.89, 1)):
        k = round(t * (len(dense) - 1))
        (ax, ay), (cx, cy) = dense[k - 1], dense[k + 1]
        ln = math.hypot(cx - ax, cy - ay)
        nx, ny = -(cy - ay) / ln * side, (cx - ax) / ln * side
        off = (19 - 12.5 * t) / 2 - 3
        g.xf = mm(T(dense[k][0] + nx * off, dense[k][1] + ny * off), R(math.degrees(math.atan2(nx, -ny)), 0, 0))
        P(g, rpoly([(-5.5, 3), (0.5, -9), (5.5, 3)], 1.8), "orange", sh=False, bbox=(-6, -9, 6, 3))
        g.xf = None
    # Clearly attached front leg+claw (upper chest curve) and hind thigh+claw (lower loop) with rich amber-gold claws!
    for lx, ly, dx in ((52, 44, -8), (76, 90, -5)):
        L(g, f"M {lx} {ly} Q {lx + dx} {ly + 10} {lx + dx - 3} {ly + 16}", 6.2, "green", sh=True, flat=False)
        fx, fy = lx + dx - 3, ly + 16
        for cdx in (-4, 0, 4):
            L(g, f"M {fx} {fy} L {fx + cdx} {fy + 5}", 2.2, RAMP_GOLD_HORN, sh=False, flat=True)
    # Smoothly tapering serpentine dragon body (ZERO blunt tube endcap!)
    body_d = _taper_pts(dense, 19, 6.5)
    P(g, body_d, "green", sh=True, bbox=(16, 16, 116, 116), gloss=True, crown=0.62)
    I(g, catmull(pts), "#9CF568", w=5.2, op=0.68, clip=body_d)
    # Rich amber-gold antlers/horns visible on #FFFFFF
    for dx in (-3, 7):
        L(g, f"M {42 + dx} 18 Q {46 + dx} 10 {55 + dx} 11", 3.8, RAMP_GOLD_HORN, sh=False, flat=True)
    # Fuller sculpted dragon head & snout jaw
    head_d = "M 14 28 C 14 19 26 16 40 16 C 52 16 58 24 54 34 C 46 40 28 40 16 34 Z"
    P(g, head_d, "green", sh=True, bbox=(14, 16, 58, 40), gloss=True, crown=0.68)
    P(g, "M 15 31 Q 26 37 40 35 Q 28 40 16 36 Z", "lime", sh=False, flat=True)
    # Flowing golden dragon whiskers from snout
    L(g, "M 22 33 Q 14 40 12 52", 2.8, RAMP_GOLD_HORN, sh=False, flat=True)
    L(g, "M 27 35 Q 20 45 21 56", 2.4, RAMP_GOLD_HORN, sh=False, flat=True)
    I(g, Shape().disc(34, 24, 3.6), "#FFE03D")
    I(g, ell(33.5, 24, 1.3, 2.9), "#26111F")
    I(g, Shape().disc(19, 26, 1.6), "#0D5A58")


@sym("1f995", "sauropod: a green long-necked dinosaur in left-facing side view with a distinct rounded snout, sweeping tapered tail, depth-shaded far legs and unified body")
def _(g):
    # Far-side legs (darker teal-green shifted slightly higher/left for crisp depth)
    for x in (48, 80):
        P(g, rr(x - 6, 78, 12, 29, 5), RAMP_FAR_GREEN, sh=False, bbox=(x - 6, 78, x + 6, 108))
    # Unified head with distinct snout + graceful neck + plump torso + sweeping tapered outward tail (ZERO drooping seam!)
    body_d = (
        "M 10 24 C 10 17 18 14 28 14 C 36 14 40 19 40 26 "
        "C 40 36 44 50 54 56 C 70 52 94 56 106 72 "
        "C 112 78 117 82 120 78 C 117 88 106 94 94 92 "
        "C 76 96 58 94 50 86 C 42 74 36 62 30 50 "
        "C 25 40 24 34 22 32 C 15 32 10 29 10 24 Z"
    )
    P(g, body_d, "green", sh=True, bbox=(10, 14, 120, 96), gloss=True, crown=0.68)
    # Soft lime belly clipped cleanly inside body_d
    P(g, "M 48 84 C 62 94 86 94 104 86 L 104 96 C 80 100 54 98 46 88 Z", "lime", sh=False, clip=body_d, flat=True)
    # Near-side pillar legs blended cleanly into torso above belly line
    for x in (58, 90):
        P(g, rr(x - 7, 76, 14, 34, 6), "green", sh=True, bbox=(x - 7, 76, x + 7, 110), gloss=False, crown=0.55)
    # Distinct head features: eye, snout nostril & friendly gentle smile
    eye_s(g, 25, 20, 2.8)
    I(g, Shape().disc(14, 22, 1.4), "#0D5A58")
    I(g, "M 13 27 Q 19 30 25 27", INKC, w=1.8)
    for cx, cy in ((66, 65), (80, 62), (92, 69)):
        I(g, ell(cx, cy, 4, 3), "#0D696B", op=0.48)


@sym("1f996", "T-Rex: a green tyrannosaur in left-facing side view with a filled dark mouth cavity and teeth, two tiny bent arms, smooth hip/thigh legs with ivory claws and a long tail")
def _(g):
    # Rear leg with proper footed ankle & warm-ivory claws (readable on #FFFFFF and #1E1F22!)
    P(g, rpoly([(44, 82), (42, 100), (30, 102), (30, 108), (52, 108), (54, 84)], 3), RAMP_FAR_GREEN, sh=False, bbox=(32, 82, 54, 108))
    for cx_ in (34, 39):
        P(g, rpoly([(cx_, 103), (cx_ - 3, 108), (cx_ + 2, 107)], 0.8), RAMP_CLAW, sh=False, bbox=(cx_ - 4, 102, cx_ + 3, 109))
    # Far tiny bent T-Rex arm peeking from chest
    L(g, "M 46 66 L 36 70 L 33 74", 4.6, RAMP_FAR_GREEN, sh=False, flat=True)
    # Unified tail + torso + neck + lower jaw + upper head silhouette (with filled burgundy mouth cavity!)
    # Draw dark burgundy mouth throat & pink tongue FIRST behind jaws so ZERO transparent gap cuts through!
    P(g, "M 19 36 L 54 36 L 54 58 L 19 54 Q 15 45 19 36 Z", "plum", sh=False, bbox=(14, 34, 54, 58), gloss=False)
    P(g, ell(32, 50, 12, 4.5), "tongue", sh=False, bbox=(20, 45, 44, 55), gloss=False)
    # the teeth go in before the jaws: each root is inside the gum line, so none floats
    for k, ln in enumerate((7, 6.4, 7.4, 6.2, 6.8, 5.6)):
        x, y = bez((13, 39), (25, 44), (40, 48), (52, 48), 0.05 + k * 0.145)
        I(g, rpoly([(x - 2.7, y - 3), (x + 2.7, y - 3), (x + 0.2, y + ln)], 0.8), "#FFFFFF")
    for x, y in ((18, 47.5), (25.5, 50.5), (33, 51.4)):
        I(g, rpoly([(x - 2.2, y + 3), (x + 2.2, y + 3), (x, y - 4)], 0.7), "#FFFFFF")
    # Unified body + sweeping tail + neck + jaws
    trex_body = (
        Shape()
        .fill("M 74 50.7 C 84 60 108 70 119 95 C 120 98 117 97 114 95 C 100 90 88 89 72 91 Z")
        .fill("M 40 48 C 52 38 74 44 84 62 C 89 78 80 96 64 98 C 54 99 47 95 44 87 C 39 76 38 60 40 48 Z")
        .fill("M 8 26 C 8 14 26 8 43 10 C 57 12 62 23 59 36 C 58 42 56 46 52 48 C 40 48 25 44 13 39 C 9 37 8 32 8 26 Z")
        .fill("M 16 46 C 26 51.4 40 53.4 51.5 47 L 56 47 C 54 62 34 65 21 58 C 14 54 9 48 11 45.5 C 12 44 14 45 16 46 Z")
    )
    P(g, trex_body, "green", sh=True, bbox=(8, 8, 120, 100), gloss=True, crown=0.68)
    # Smoothly blended foreground thigh/leg + rounded foot + warm-ivory claws
    fg_leg = (
        Shape()
        .fill(ell(66, 82, 14, 15))
        .fill("M 55 84 L 53 101 C 51 105 43 105 42 109 C 42 112 45 113 48 113 H 67 C 72 113 73 109 72 104 L 75 84 Z")
    )
    P(g, fg_leg, "green", sh=True, bbox=(44, 67, 80, 113), gloss=False, crown=0.6)
    for cx_ in (46, 52, 58):
        P(g, rpoly([(cx_, 108), (cx_ - 3.5, 114), (cx_ + 2.2, 113)], 0.8), RAMP_CLAW, sh=False, bbox=(cx_ - 4, 108, cx_ + 3, 115))
    # Near tiny bent T-Rex arm extending forward from chest with tiny 2-finger hand
    L(g, "M 54 68 L 43 73 L 39 78", 5.2, "leaf", sh=True, flat=False)
    I(g, "M 39 78 L 35 79 M 39 78 L 37 82", "#0D5A58", w=1.8)
    eye_s(g, 41, 22, 3.4)
    I(g, Shape().disc(14, 23, 1.7), "#0D5A58")


@sym("1f433", "spouting whale: a blue whale in left-facing side view with an ice-blue shaded belly, graceful tailstock and flukes, and a two-armed water fountain")
def _(g):
    # Water fountain spout
    for s in (-1, 1):
        L(g, f"M 44 45 C {44 + s * 1} 26 {44 + s * 6} 13 {44 + s * 15} 14 C {44 + s * 22} 15 {44 + s * 25} 21 {44 + s * 26} 27", 5.2, "glass", sh=False, flat=False, bbox=(16, 10, 72, 48))
        I(g, f"M 44 42 C {44 + s * 1} 26 {44 + s * 6} 15 {44 + s * 14} 16 C {44 + s * 19} 17 {44 + s * 22} 21 {44 + s * 23} 25", "#E6FCFF", w=1.6, op=0.8)
        P(g, drop_d(44 + s * 28, 33, 3.4), "glass", sh=False, bbox=(44 + s * 28 - 4, 28, 44 + s * 28 + 4, 38))
        P(g, drop_d(44 + s * 21, 36, 2.3), "glass", sh=False, bbox=(44 + s * 21 - 3, 32, 44 + s * 21 + 3, 40))
    P(g, drop_d(44, 12, 2.4), "glass", sh=False, bbox=(41, 8, 47, 16))
    # Unified whale body + graceful upward-curving tailstock + symmetric fanning flukes!
    whale_d = (
        "M 10 78 C 10 48 38 40 62 42 C 86 44 94 58 96 72 "
        "C 100 68 104 60 105 54 C 98 50 96 42 106 42 C 110 46 111 52 112 56 "
        "C 116 52 121 50 120 60 C 118 66 112 68 107 67 "
        "C 104 82 96 96 78 102 C 58 108 36 106 24 100 C 14 96 10 88 10 78 Z"
    )
    P(g, whale_d, "blue", sh=True, bbox=(10, 40, 120, 108), gloss=True, crown=0.7)
    # Cool ice-blue shaded belly clipped cleanly inside whale_d (separates cleanly on #FFFFFF!)
    P(g, "M 10 82 C 30 96 72 98 96 86 L 94 110 H 10 Z", RAMP_ICE_BELLY, sh=False, clip=whale_d, bbox=(10, 82, 98, 108), gloss=False, crown=0.45)
    P(g, Shape().fill(ell(62, 84, 15, 7)).tf(R(-20, 62, 84)), "navy", sh=True, bbox=(46, 74, 78, 94), gloss=True)
    eye_s(g, 29, 70, 3.4)
    I(g, "M 14 82 Q 22 90 34 88", INKC, w=2.4)
    HL(g, "M 28 56 C 42 48 58 48 72 52", 3.6, 0.48)


@sym("1f40b", "whale: a big blue whale in left-facing side view with a tapered tailstock, balanced flukes and an ice-blue grooved throat clipped cleanly inside the body")
def _(g):
    # Unified sleek whale silhouette with tapered tail peduncle & balanced twin flukes!
    whale_d = (
        "M 8 80 C 8 50 34 38 62 40 C 84 42 94 56 98 68 "
        "C 104 62 108 54 109 46 C 102 44 100 36 110 36 C 114 42 115 48 114 54 "
        "C 119 52 122 54 120 64 C 117 70 111 70 106 68 "
        "C 102 84 90 100 68 106 C 48 110 30 108 18 100 C 10 95 8 88 8 80 Z"
    )
    P(g, whale_d, "blue", sh=True, bbox=(8, 36, 122, 110), gloss=True, crown=0.7)
    # Ice-blue belly strictly clipped inside whale_d (crisp lower edge on #FFFFFF!)
    P(g, "M 8 84 C 28 98 72 100 98 84 L 100 112 H 8 Z", RAMP_ICE_BELLY, sh=False, clip=whale_d, bbox=(8, 82, 100, 110), gloss=False, crown=0.45)
    # All baleen belly grooves strictly clipped inside whale_d (ZERO vertical seam at x=16!)
    for y in (91, 96, 101):
        I(g, f"M 10 {y} Q 52 {y + 9} 94 {y - 4}", "#6E8EC4", w=1.6, op=0.68, clip=whale_d)
    P(g, Shape().fill(ell(58, 85, 16, 7)).tf(R(-24, 58, 85)), "navy", sh=True, bbox=(42, 74, 74, 96), gloss=True)
    eye_s(g, 24, 68, 3.4)
    I(g, "M 10 82 Q 20 86 34 82", INKC, w=2.4)
    HL(g, "M 26 54 C 42 46 60 46 76 52", 3.6, 0.48)


@sym("1f42c", "dolphin: an arching leaping bottlenose dolphin in left-facing view with a rounded forehead melon, protruding beak, swept crescent dorsal fin, tapered tailstock and sky-blue belly")
def _(g):
    # Splash droplets
    for x, y, r_ in ((102, 102, 4.0), (112, 109, 3.2), (94, 111, 3.0)):
        P(g, drop_d(x, y, r_), "glass", sh=False)
    # Unified arching leaping bottlenose dolphin: rounded melon (26,34) -> protruding bottlenose beak (10,48) -> swept crescent dorsal fin -> slender tapered tailstock -> swept flukes!
    dolph_d = (
        "M 10 47 C 10 43 16 42 21 41 C 22 30 34 22 48 24 C 54 24 60 27 64 30 "
        "C 68 20 76 14 82 14 C 78 22 76 30 78 36 "
        "C 92 46 102 64 106 82 "
        "C 111 76 118 72 120 74 C 118 82 114 86 108 87 "
        "C 112 92 112 98 106 98 C 102 94 100 90 99 86 "
        "C 84 74 70 62 56 54 C 44 56 30 56 20 52 C 13 52 10 50 10 47 Z"
    )
    P(g, dolph_d, "blue", sh=True, bbox=(10, 14, 120, 98), gloss=True, crown=0.68)
    # Soft sky-blue belly clipped strictly inside dolph_d (crisp contour on #FFFFFF!)
    P(g, "M 14 50 C 32 52 46 50 58 48 C 72 56 88 70 102 86 L 94 96 C 72 80 54 64 36 62 L 14 54 Z", RAMP_ICE_BELLY, sh=False, clip=dolph_d, bbox=(14, 48, 104, 96), gloss=False, crown=0.45)
    # Smooth downward-sweeping pectoral flipper integrated into lower flank
    P(g, "M 48 52 C 44 64 46 74 56 76 C 58 68 58 58 54 52 Z", "blue", sh=True, bbox=(44, 52, 60, 76), gloss=False)
    eye_s(g, 31, 37, 2.8)
    I(g, "M 13 48 Q 22 50 30 46", INKC, w=2.0)


@sym("1facd", "orca: a sleek glossy charcoal-black and white orca in left-facing side view with a unified swept dorsal fin, tapered tailstock, downward paddle flipper, crisp eye patch and flank saddle")
def _(g):
    # Single CRISP unified orca silhouette: sleek torso + backward-swept dorsal fin (ZERO seam!) + tapered tailstock + gracefully swept flukes!
    orca_d = (
        "M 8 76 C 8 52 30 42 54 42 "
        "C 58 28 65 16 74 14 C 72 26 73 36 78 44 "
        "C 90 50 98 62 104 72 "
        "C 109 64 114 56 118 54 C 118 64 115 70 110 74 "
        "C 116 76 120 80 118 88 C 112 86 106 82 102 78 "
        "C 90 92 72 102 48 104 C 28 104 14 96 10 88 C 8 84 8 80 8 76 Z"
    )
    P(g, orca_d, RAMP_ORCA, sh=True, bbox=(8, 14, 120, 104), gloss=False, crown=0.58)
    # Soft low-opacity 315-degree forehead sheen (NOT an opaque white dot!)
    soft(g, Shape().stroke("M 22 54 C 32 47 46 46 56 48", 3.4), "#C6D4FF", 0.34, 1.2, clip=orca_d)
    # Iconic white lower belly sweeping smoothly up into classic rear flank saddle patch (ice-blue shaded bottom so crisp on #FFFFFF!)
    belly_flank = (
        "M 10 80 C 26 90 48 92 62 84 C 72 74 84 70 92 75 "
        "C 90 84 80 90 70 96 C 54 106 28 106 10 92 Z"
    )
    P(g, belly_flank, RAMP_ICE_BELLY, sh=False, clip=orca_d, bbox=(10, 70, 94, 106), gloss=False, crown=0.45)
    # Crisp oval white eye patch positioned accurately just behind & slightly above the eye!
    P(g, Shape().fill(ell(40, 56, 9.5, 4.8)).tf(R(-12, 40, 56)), "white_fur", sh=False, bbox=(30, 50, 50, 62), gloss=False)
    # Rounded downward-and-backward sweeping pectoral paddle flipper
    P(g, "M 36 80 C 38 94 48 104 58 102 C 58 92 54 84 46 78 Z", RAMP_ORCA, sh=True, bbox=(36, 78, 58, 104), gloss=False, crown=0.55)
    eye_s(g, 24, 64, 3.0)
    I(g, "M 10 78 Q 20 82 30 78", "#E6EEFF", w=1.6, op=0.45)
    rim_all(g, op=0.52, k=(2.4, 2.8), color="#B8C8FF")


@sym("1f9ad", "seal: a streamlined curved grey seal in left-facing view with a unified smooth neck, a tapered rear lifting into two small hind flippers, short swept-back front flippers, plump muzzle pads and subtle whiskers")
def _(g):
    seal_d = (
        "M 24 44 C 24 28 42 22 52 30 C 58 36 60 48 66 56 "
        "C 73 67 82 79 95 80 L 99 90 "
        "C 93 100 86 106 68 106 C 50 106 34 104 24 88 C 18 76 22 58 24 44 Z"
    )
    P(g, "M 32 90 C 27 94 23 98 20.5 101.5 C 18.5 105 21 107 25 106.8 C 33 106.4 40 104 46 100 Z", RAMP_SEAL_FAR, sh=True, bbox=(18, 88, 46, 108))
    # Hind flippers and body are one silhouette so no seam shows at the ankle
    paddle = "M 90 80 C 100 80 105 76 113 76 C 121 76 125 81 123 86 C 120 92 106 91 90 90 Z"
    hind = Shape().fill(paddle).tf(R(-58, 96, 85)) + Shape().fill(paddle).tf(R(-8, 96, 85))
    P(g, Shape().fill(seal_d) + hind, "fur_gray", sh=True, bbox=(18, 22, 134, 122), gloss=True, crown=0.68)
    P(g, "M 14 72 C 26 90 54 99 92 97 C 88 110 74 112 60 112 H 14 Z", "white_fur", sh=False, clip=seal_d, bbox=(18, 72, 100, 112), gloss=False, crown=0.45)
    for x, y in ((58, 60), (68, 71), (81, 84), (62, 81)):
        I(g, ell(x, y, 3.2, 2.4), "#5C678F", op=0.52, clip=seal_d)
    # The root fades into the coat: a closed outline at the shoulder reads as an arm
    fin_d = "M 42 87 C 49 85 55 89 59.5 95 C 63 99.5 67 102 70.5 104.5 C 73 107 71.5 109 68 109 C 57 109.4 47 106 43 98 C 41 94 40.5 90 42 87 Z"
    fid = g.i("fin")
    g.defs.append(f'<linearGradient id="{fid}" gradientUnits="userSpaceOnUse" x1="47" y1="85" x2="64" y2="109"><stop offset="0%" stop-color="#A3AED6" stop-opacity="0" /><stop offset="38%" stop-color="#94A0CC" /><stop offset="100%" stop-color="#707CAE" /></linearGradient>')
    g.layer("fin", f'<path d="{fin_d}" fill="url(#{fid})" />')
    # Cute plump seal muzzle pads, glossy nose, big eyes & fine subtle whiskers
    P(g, ell(29.5, 48, 9, 6.4), "white_fur", sh=False, bbox=(20, 41, 39, 55), gloss=False)
    P(g, ell(24, 44.6, 3.9, 2.9), "fur_dark", sh=False, bbox=(20, 41, 28, 48))
    eye(g, 37, 36.5, 4.6)
    I(g, "M 24.5 51 Q 29 53.6 34 50.4", INKC, w=2.0)
    whiskers_side(g, 34, 48.5, 10, 3.4, col="#4A3B61", op=0.55)


def fish_shape(g, ramp, belly=None, stripes=None, rx=40, ry=24, tail_c=None, cx=58, cy=64, fin=None, size=1.0):
    P(g, f"M {cx + rx - 8} {cy} L {cx + rx + 18} {cy - 22} C {cx + rx + 13} {cy - 6} {cx + rx + 13} {cy + 6} {cx + rx + 18} {cy + 22} Z", tail_c or ramp, sh=True, bbox=(cx + rx - 8, cy - 22, cx + rx + 18, cy + 22))
    if fin:
        P(g, rpoly([(cx - 10, cy - ry + 4), (cx + 14, cy - ry - 14), (cx + 22, cy - ry + 6)], 4), fin, sh=True)
    cl = ell(cx, cy, rx, ry)
    P(g, cl, ramp, bbox=(cx - rx, cy - ry, cx + rx, cy + ry), gloss=True, crown=0.7)
    if belly:
        P(g, ell(cx, cy + ry * 0.5, rx * 0.9, ry * 0.5), belly, sh=False, clip=cl, bbox=(cx - rx, cy, cx + rx, cy + ry), gloss=False, crown=0.45)
    eye_s(g, cx - rx * 0.6, cy - ry * 0.2, 3.6)
    I(g, f"M {cx - rx + 6} {cy + 4} Q {cx - rx + 12} {cy + 8} {cx - rx + 18} {cy + 4}", INKC, w=2.2)
    P(g, Shape().fill(ell(cx - 4, cy + 8, 11, 5)).tf(R(20, cx - 4, cy + 8)), ramp, sh=True)
    return cl


@sym("1f41f", "fish: a blue fish in left-facing side view with an ice-blue shaded belly crisp on light mode, scale arcs, dorsal fin and fan tail")
def _(g):
    cl = fish_shape(g, "blue", RAMP_ICE_BELLY, fin="navy", tail_c="teal", cx=58)
    for r_ in range(2):
        for k in range(4):
            I(g, Shape().stroke(arc(46 + k * 12 - r_ * 6, 48 + r_ * 8, 6, -20, 90), 1.8), "#E6FCFF", op=0.6, clip=cl)


@sym("1f420", "tropical fish: a yellow-orange angelfish in left-facing side view with shaded cream and blue vertical stripes, tall dorsal and anal fins and a fan tail")
def _(g):
    P(g, rpoly([(56, 36), (80, 8), (86, 40)], 4), "orange", sh=True)
    P(g, rpoly([(56, 92), (78, 118), (86, 90)], 4), "orange", sh=True)
    cl = fish_shape(g, "yellow", None, rx=36, ry=30, tail_c="orange", cx=56)
    for x in (42, 60, 76):
        I(g, f"M {x} 34 Q {x + 6} 64 {x} 94", "#FFF8E8", w=5.6, clip=cl, op=0.92)
        I(g, f"M {x + 6} 34 Q {x + 12} 64 {x + 6} 94", "#2EA6FF", w=2.6, clip=cl, op=0.9)
    # Soft warm golden-amber bottom & top contour shading over stripes so contour stays unbroken on #FFFFFF!
    soft(g, "M 20 84 Q 56 102 92 84 L 92 98 H 20 Z", "#E37A1E", 0.36, 3.0, clip=cl)
    soft(g, "M 20 34 Q 56 26 92 34 L 92 38 Q 56 32 20 38 Z", "#F2A52C", 0.25, 1.8, clip=cl)


@sym("1f421", "blowfish: a round puffed-up yellow-orange pufferfish in left-facing side view covered in short pale spikes, with big glossy eyes, tiny fins, a small pursed mouth and a fan tail")
def _(g):
    P(g, "M 104 64 L 124 46 C 120 58 120 70 124 82 Z", "orange", sh=True)
    P(g, circ(60, 64, 42), "yellow", bbox=(18, 22, 102, 106), gloss=True, crown=0.7)
    P(g, ell(60, 86, 32, 14), "cream", sh=False, clip=circle_d(60, 64, 42), flat=True)
    for i in range(18):
        a = math.radians(i * 20)
        x0, y0 = 60 + 41 * math.cos(a), 64 + 41 * math.sin(a)
        P(g, rpoly([(x0 - 3 * math.sin(a), y0 + 3 * math.cos(a)), (x0 + 3 * math.sin(a), y0 - 3 * math.cos(a)), (60 + 52 * math.cos(a), 64 + 52 * math.sin(a))], 1), "orange", sh=False, flat=True)
    eye(g, 40, 54, 7.5)
    I(g, ell(24, 70, 4, 3.2), "#C9164B")
    P(g, Shape().fill(ell(62, 74, 10, 6)).tf(R(30, 62, 74)), "orange", sh=True)
    blush(g, 36, 76, 6, 3.6)


@sym("1f988", "shark: a medium slate-blue shark in left-facing side view with a unified swept dorsal fin, tapered tailstock, ice-blue belly, dark mouth with crisp teeth and gill slits")
def _(g):
    # Unified sleek shark body + seamlessly merged curved dorsal fin + tapered tailstock + crescent tail inside x<=118!
    shark_d = (
        "M 8 74 C 24 54 42 46 56 46 "
        "C 60 32 66 18 74 14 C 75 28 78 40 82 48 "
        "C 90 54 96 60 102 64 "
        "C 109 54 115 44 118 36 C 115 54 115 70 118 90 "
        "C 110 84 104 78 98 76 "
        "C 78 92 48 98 22 88 C 14 84 10 79 8 74 Z"
    )
    P(g, shark_d, RAMP_SHARK, sh=True, bbox=(8, 14, 118, 98), gloss=True, crown=0.65)
    # Cool ice-blue underbelly strictly clipped inside shark_d (crisp contour on #FFFFFF!)
    P(g, "M 8 78 C 34 94 70 96 98 76 L 98 102 H 8 Z", RAMP_ICE_BELLY, sh=False, clip=shark_d, bbox=(8, 74, 100, 98), gloss=False, crown=0.45)
    # Swept pectoral fin
    P(g, "M 54 82 C 62 94 72 106 78 106 C 78 96 76 86 70 80 Z", RAMP_SHARK, sh=True, bbox=(54, 80, 78, 106), gloss=False)
    for x in (40, 45, 50):
        I(g, f"M {x} 62 q 2.5 7 0 13", "#364A70", w=1.9, op=0.72)
    # Crisp dark mouth cavity with 4 clean triangular white teeth
    mouth_d = "M 12 78 Q 25 83 39 78 Q 26 88 12 78 Z"
    P(g, mouth_d, "plum", sh=False, bbox=(12, 77, 39, 88), gloss=False)
    for x in (16, 22, 28, 34):
        I(g, rpoly([(x - 2, 79), (x + 2, 79), (x, 84.5)], 0.5), "#FFFFFF")
    eye_s(g, 24, 68, 3.0)


@sym("1f419", "octopus: a purple octopus with a tall rounded domed head, glossy eyes, rosy blush and gracefully S-curved tapered tentacles staying cleanly inside the safe zone")
def _(g):
    # 8 gracefully S-curved tapered tentacles with curled tips strictly inside x=12..116, y=68..116 (ZERO clipping at x=120!)
    tentacles = [
        ([(36, 72), (24, 84), (16, 94), (14, 106), (22, 110)], 10.5, 4.4),
        ([(44, 74), (34, 90), (28, 104), (32, 114), (39, 112)], 10.5, 4.4),
        ([(54, 76), (48, 92), (45, 106), (48, 115), (54, 112)], 10.5, 4.4),
        ([(64, 76), (62, 92), (62, 106), (64, 115)], 10.5, 4.5),
        ([(74, 76), (80, 92), (83, 106), (80, 115), (74, 112)], 10.5, 4.4),
        ([(84, 74), (94, 90), (100, 104), (96, 114), (89, 112)], 10.5, 4.4),
        ([(92, 72), (104, 84), (112, 94), (114, 106), (106, 110)], 10.5, 4.4),
    ]
    for pts, w0, w1 in tentacles:
        dense = _sample_catmull(pts, segs=5)
        td = _taper_pts(dense, w0, w1)
        P(g, td, "purple", sh=True, bbox=(12, 68, 116, 118), gloss=False, crown=0.58)
        # Centered pale lavender suckers along each curved tentacle
        for idx in (5, 10, 14):
            if idx < len(dense):
                sx, sy = dense[idx]
                I(g, Shape().disc(sx, sy, 1.7), "#F0C8FF", op=0.88)
    # Taller, rounder bulbous octopus mantle raised to cy=46 (y=14..78)
    P(g, "M 24 54 C 22 14 106 14 104 54 C 102 74 86 80 64 80 C 42 80 26 74 24 54 Z", "purple", sh=True, bbox=(22, 14, 106, 80), gloss=True, crown=0.7)
    eyes(g, 54, 17, 8.0)
    I(g, "M 53 69 Q 64 76 75 69", INKC, w=3.0)
    blush(g, 37, 65, 7.5, 4.5)
    blush(g, 91, 65, 7.5, 4.5)


@sym("1f41a", "spiral shell: a warm sand sea-snail shell tilted with its tip to the upper right, plump whorls tapering up the spire, a terracotta spiral band and a wide rose opening framed by a cream lip")
def _(g):
    # Built upright on x=64, then tilted; P() applies g.xf to geometry only, so the key light stays at 315 degrees
    g.xf = mm(T(5, 1), mm(R(35, 64, 64), S(1.08, 1.08, 64, 64)))
    band = "#C4623F"
    body = ("M 64 48 C 88 48 101 63 100 82 C 99 98 87 108 76 116 C 71 120 64 119 60 115 "
            "C 48 109 29 100 28 82 C 27 63 42 48 64 48 Z")
    P(g, body, RAMP_SHELL_WARM, sh=True, bbox=(28, 48, 100, 118), gloss=True, crown=0.6)
    I(g, "M 24 78 Q 60 92 104 68", band, w=6, op=0.7, clip=body)
    # Largest whorl first: each smaller one then drops its contact shadow on the whorl below, which draws the suture
    for cy, rx, ry, w in ((54, 27, 15, 4.6), (38, 19, 11.5, 3.6), (25, 12.5, 8.5, 2.8), (13, 7.5, 9, 0)):
        d = ell(64, cy, rx, ry) if w else "M 56.5 17 C 57 11 60.5 4 64 4 C 67.5 4 71 11 71.5 17 C 71 22 57 22 56.5 17 Z"
        P(g, d, RAMP_SHELL_WARM, sh=True, bbox=(64 - rx, cy - ry, 64 + rx, cy + ry), gloss=False, crown=0.6)
        if w:
            I(g, f"M {64 - rx - 2} {cy + 1} Q 62 {cy + ry * 0.75} {64 + rx + 2} {cy - ry * 0.3}", band, w=w, op=0.7, clip=d)
    P(g, "M 58 66 C 74 60 92 68 93 84 C 94 99 82 111 73 117 C 65 117 55 106 51 94 C 47 82 49 70 58 66 Z",
      "cream", sh=True, bbox=(48, 62, 94, 117), gloss=False, crown=0.5)
    mouth = "M 62 71 C 74 67 87 73 87 85 C 87 97 78 106 72 111 C 66 109 59 101 56 92 C 53 82 55 74 62 71 Z"
    P(g, mouth, RAMP_APERTURE, sh=False, bbox=(54, 69, 88, 111), gloss=False, crown=0.0)
    # The throat is a one-sided blurred shadow: a hard inner ring turns the opening into an eye
    soft(g, "M 60 66 C 78 62 92 72 90 90 C 84 80 74 78 66 84 C 60 90 60 98 62 104 C 50 94 48 74 60 66 Z", "#3B1A2E", 0.85, 2.6, clip=mouth)
    g.xf = None


def pincer_d(cx, s):
    return (
        f"M {f(cx)} 34 "
        f"C {f(cx + s * 13)} 32 {f(cx + s * 15)} 18 {f(cx + s * 4)} 10 "
        f"C {f(cx + s * 7)} 16 {f(cx + s * 5)} 22 {f(cx + s * 1)} 23 "
        f"C {f(cx - s * 3)} 22 {f(cx - s * 6)} 16 {f(cx - s * 3)} 11 "
        f"C {f(cx - s * 12)} 19 {f(cx - s * 11)} 32 {f(cx)} 34 Z"
    )


@sym("1f980", "crab: a red crab seen from above with organic rounded open pincer claws, stalked glossy eyes, symmetrical cheek blushes and three cleanly separated curved legs per side")
def _(g):
    # Three cleanly separated curved jointed red crab legs per side (ZERO fused A-frame ladder truss!)
    for s in (-1, 1):
        legs_d = [
            f"M {64 + s * 28} 72 Q {64 + s * 46} 70 {64 + s * 54} 82",
            f"M {64 + s * 26} 82 Q {64 + s * 44} 86 {64 + s * 51} 100",
            f"M {64 + s * 22} 91 Q {64 + s * 36} 98 {64 + s * 41} 113",
        ]
        for ld in legs_d:
            L(g, ld, 5.2, "red", sh=True, flat=False)
        # Claw arm & organic rounded open pincer claw
        L(g, f"M {64 + s * 28} 60 C {64 + s * 44} 54 {64 + s * 46} 40 {64 + s * 40} 30", 7, "red", sh=True, flat=False)
        cx = 64 + s * 40
        claw = pincer_d(cx, s)
        P(g, claw, "red", sh=True, bbox=(min(cx - 14, cx + 14), 10, max(cx - 14, cx + 14), 35), gloss=True, crown=0.65)
    # Wide domed crab shell
    P(g, ell(64, 74, 37, 27), "red", bbox=(27, 47, 101, 101), gloss=True, crown=0.7)
    # Stalked glossy eyes with crisp white_fur globes
    for s in (-1, 1):
        L(g, f"M {64 + s * 11} 50 V 39", 3.6, "red", sh=False, flat=True)
        P(g, circ(64 + s * 11, 37, 6), "white_fur", sh=False, hem=True, bbox=(64 + s * 11 - 6, 31, 64 + s * 11 + 6, 43))
        I(g, Shape().disc(64 + s * 11, 37, 3), INKC)
        I(g, Shape().disc(64 + s * 11 - 1.0, 36, 1.0), "#FFFFFF")
    I(g, "M 53 74 Q 64 82 75 74", INKC, w=2.6)
    # Clean symmetrical soft cheek blushes (no asymmetrical stray dots!)
    blush(g, 45, 72, 6, 3.6, "#FF9A8A", 0.55)
    blush(g, 83, 72, 6, 3.6, "#FF9A8A", 0.55)


@sym("1f99e", "lobster: a red lobster seen from above with two big pincer claws, antennae, six firmly attached walking legs, segmented tail with fan and sparkling eyes")
def _(g):
    L(g, "M 56 34 Q 44 16 28 12 M 72 34 Q 84 16 100 12", 2.6, "red", sh=False, flat=True)
    for s in (-1, 1):
        L(g, f"M {64 + s * 14} 58 C {64 + s * 36} 56 {64 + s * 42} 40 {64 + s * 44} 30", 7, "red", sh=True, flat=False)
        cx = 64 + s * 42
        P(g, Shape().fill(pincer_d(cx, s)).tf(mm(R(s * 8, cx, 24), S(1.05, 1.4, cx, 24))), "red", sh=True, gloss=True)
        # All 6 walking legs extended deeply inward to x=56 / x=72 BEHIND body so ZERO gap appears!
        for k in range(3):
            L(g, f"M {64 + s * 8} {64 + k * 8} L {64 + s * 34} {74 + k * 10}", 3.8, "red", sh=False, flat=True)
    P(g, ell(64, 50, 20, 26), "red", bbox=(44, 24, 84, 76), gloss=True)
    for k in range(4):
        P(g, rr(52, 70 + k * 11, 24, 12, 5), "red", sh=(k == 0), gloss=False)
    P(g, Shape().fill(ell(52, 116, 10, 7)).fill(ell(64, 118, 10, 7)).fill(ell(76, 116, 10, 7)), "red", sh=True)
    for s in (-1, 1):
        ex = 64 + s * 9
        I(g, Shape().disc(ex, 30, 3.0), INKC)
        I(g, Shape().disc(ex - 1.0, 29.0, 1.1), "#FFFFFF", op=0.92)


@sym("1f990", "shrimp: a cohesive coral-orange curled shrimp in left-facing side view with anchored swimming legs, unified coral antennae, smooth segmented carapace and fanned tail")
def _(g):
    # Cohesive warm coral-orange antennae
    L(g, "M 28 38 C 18 24 14 14 10 10", 2.4, "orange", sh=False, flat=True)
    L(g, "M 26 42 C 16 32 10 26 8 24", 2.0, "orange", sh=False, flat=True)
    # Swimming legs firmly anchored deeply inside the inner ventral curve of the orange body (ZERO floating gaps!)
    for x0, y0, x1, y1 in ((62, 43, 50, 63), (78, 56, 61, 72), (82, 72, 62, 82)):
        L(g, f"M {x0} {y0} Q {(x0 + x1) / 2 - 2} {(y0 + y1) / 2 + 2} {x1} {y1}", 3.4, "orange", sh=False, flat=True)
    P(g, rpoly([(62, 99), (34, 98), (44, 110), (64, 104)], 3.5), "red", sh=True, bbox=(34, 94, 66, 114))
    P(g, rpoly([(64, 101), (42, 113), (56, 119), (70, 107)], 3.5), "orange", sh=True, bbox=(40, 100, 72, 120))
    body = ribbon_d(bez_pts((33, 44), (66, 10), (118, 54), (62, 102), 24), 32, 11)
    P(g, body, "orange", sh=True, bbox=(16, 20, 110, 112), gloss=True, crown=0.7)
    # Clean single curved segment stripes (fixed bottom stripe — no U-loop!)
    for d in (
        "M 70 26 C 68 42 62 54 58 62",
        "M 88 38 C 82 52 74 62 68 68",
        "M 98 58 C 88 68 80 74 72 78",
        "M 96 76 C 87 83 78 88 68 92",
    ):
        I(g, d, "#FFD0C0", w=4.2, op=0.85, clip=body)
        I(g, d, "#C93B2B", w=1.6, op=0.45, clip=body)
    P(g, ell(29, 45, 21, 20), "orange", sh=False, bbox=(16, 26, 50, 62), gloss=True, clip=body)
    I(g, "M 41 24 Q 54 42 45 60", "#C93B2B", w=1.8, op=0.45, clip=body)
    eye_s(g, 28, 40, 3.6)
    HL(g, "M 34 32 C 52 24 72 28 84 42", 3.6, 0.52)


@sym("1f991", "squid: a pink-purple squid with classic triangular arrow side fins, a rounded collar base, big glossy eyes and gracefully S-curved tapered tentacles")
def _(g):
    # Gracefully S-curved tapered tentacles ALL rooted cleanly inside x=48..80 BEHIND the rounded collar!
    tent_specs = [
        ([(50, 76), (40, 90), (34, 102), (38, 112)], 5.6, 2.2, "purple"),
        ([(55, 78), (50, 94), (48, 106), (52, 114)], 5.6, 2.2, "pink"),
        ([(61, 79), (59, 94), (60, 108), (58, 115)], 5.6, 2.2, "purple"),
        ([(67, 79), (69, 94), (68, 108), (70, 115)], 5.6, 2.2, "pink"),
        ([(73, 78), (78, 94), (80, 106), (76, 114)], 5.6, 2.2, "purple"),
        ([(78, 76), (88, 90), (94, 102), (90, 112)], 5.6, 2.2, "pink"),
    ]
    for pts, w0, w1, rmp in tent_specs:
        P(g, _taper_pts(_sample_catmull(pts, segs=4), w0, w1), rmp, sh=False, bbox=(30, 74, 98, 118), gloss=False)
    # Two longer graceful outer feeding tentacles with small paddle tips
    for s in (-1, 1):
        fpts = [(64 + s * 14, 75), (64 + s * 28, 88), (64 + s * 34, 102), (64 + s * 28, 115)]
        P(g, _taper_pts(_sample_catmull(fpts, segs=4), 4.6, 2.2), "pink", sh=False, bbox=(24, 74, 104, 118), gloss=False)
        P(g, ell(64 + s * 28, 115, 4.2, 2.8), "purple", sh=False, bbox=(22, 111, 106, 119), gloss=False)
    # Classic triangular arrow squid fins flanking the pointed apex (consistent 315-degree lighting, NOT floppy ears!)
    P(g, "M 64 8 L 96 32 C 88 38 78 36 74 30 Z", "purple", sh=True, bbox=(32, 8, 96, 38), gloss=False)
    P(g, "M 64 8 L 32 32 C 40 38 50 36 54 30 Z", "purple", sh=True, bbox=(32, 8, 96, 38), gloss=False)
    # Pointed squid mantle transitioning cleanly into a rounded head/collar base beneath eyes (ZERO flat horizontal chop!)
    mantle = "M 64 6 C 90 22 90 58 84 74 C 78 82 50 82 44 74 C 38 58 38 22 64 6 Z"
    P(g, mantle, "pink", sh=True, bbox=(38, 6, 90, 82), gloss=True, crown=0.7)
    eyes(g, 64, 15, 7.2)
    for x, y in ((64, 24), (56, 36), (72, 36), (64, 46)):
        I(g, Shape().disc(x, y, 2.4), "#E6BAFF", op=0.8)


@sym("1f9aa", "oyster: an open fluted fan-shaped bivalve oyster shell with scalloped upper and lower halves and a pearly lilac interior cradling a luminous white pearl")
def _(g):
    upper = "M 64 82 C 38 78 20 62 18 46 C 18 34 26 26 36 28 C 40 16 52 12 64 18 C 76 12 88 16 92 28 C 102 26 110 34 110 46 C 108 62 90 78 64 82 Z"
    P(g, upper, "rock", sh=True, bbox=(18, 12, 110, 82), gloss=True, crown=0.6)
    inner_u = "M 64 78 C 42 74 28 60 27 47 C 28 38 34 32 42 33 C 46 24 55 21 64 26 C 73 21 82 24 86 33 C 94 32 100 38 101 47 C 100 60 86 74 64 78 Z"
    P(g, inner_u, "pearl", hem=True, sh=False, bbox=(26, 20, 102, 78), gloss=True, crown=0.5)
    soft(g, ell(64, 52, 30, 18), "#E6BAFF", 0.45, 3.5, clip=inner_u)
    for a in (-44, -22, 0, 22, 44):
        rad = math.radians(a - 90)
        I(g, f"M 64 76 L {f(64 + 44 * math.cos(rad))} {f(76 + 44 * math.sin(rad))}", "#7E88B5", w=1.8, op=0.45, clip=inner_u)
    lower = "M 14 72 C 12 60 26 56 38 60 C 48 56 80 56 90 60 C 102 56 116 60 114 72 C 110 100 88 114 64 114 C 40 114 18 100 14 72 Z"
    P(g, lower, "rock", sh=True, bbox=(14, 56, 114, 114), gloss=True, crown=0.5)
    for a in (-42, -20, 0, 20, 42):
        rad = math.radians(a + 90)
        I(g, f"M 64 112 L {f(64 + 44 * math.cos(rad))} {f(112 - 36 * math.sin(rad))}", "#3C3258", w=2.0, op=0.35, clip=lower)
    cup = ell(64, 78, 42, 18)
    P(g, cup, "pearl", hem=True, sh=False, bbox=(22, 60, 106, 96), gloss=True, crown=0.5)
    soft(g, ell(64, 80, 32, 12), "#E6BAFF", 0.55, 3, clip=cup)
    P(g, circ(64, 72, 15.5), "pearl", hem=True, sh=True, bbox=(48, 56, 80, 88), gloss=True, crown=0.9)
    HL(g, arc(64, 72, 9.5, 200, 255), 3.4, 0.95)
