"""Birds (21 new; the penguin seed stays as authored)."""
from animals.kit import *
from reg import sym

# Custom ramps for crisp bird light-mode and dark-mode separation
RAMP_BELLY_SKY = dict(highlight="#F2F8FF", core="#D8EAFF", falloff="#A9CBF8", deep="#75A3E6", bounce="#C4DFFF")
RAMP_CROW = dict(highlight="#6A6D8F", core="#3D3D5C", falloff="#24223B", deep="#151326", bounce="#5A608A")
RAMP_BEAK_SLATE = dict(highlight="#B0B8D4", core="#7881A3", falloff="#4E5675", deep="#2F344D", bounce="#949EC2")
RAMP_QUILL = dict(highlight="#FFFDF7", core="#EAE2D2", falloff="#C4B69F", deep="#8E7E68", bounce="#DDD2BE")
RAMP_DODO_BILL = dict(highlight="#FFF5C8", core="#EED282", falloff="#C89E4A", deep="#7A5A28", bounce="#F5E0A0")
RAMP_WING_FLIGHT = dict(highlight="#D3DDF8", core="#B4C2EC", falloff="#8FA0D8", deep="#6072B4", bounce="#A6B4F2")
RAMP_WING_SHADOW = dict(highlight="#F5F7FF", core="#DCE4F8", falloff="#AEBCE6", deep="#7A8CC7", bounce="#B8C6F0")


def beak(g, x, y, ln=14, h=7, ramp="orange", hook=False, up=0, shadow="auto"):
    pts = [(x, y - h / 2), (x - ln, y + up), (x, y + h / 2)]
    P(g, rpoly(pts, 2), ramp, sh=True, bbox=(x - ln, y - h, x, y + h), flat=False, shadow=shadow)


def feet(g, x, y, ramp="orange", w=4.0, sep=14, h=14):
    """Two cleanly separated bird legs with angled 3-toe feet (no touching flat T-bars)."""
    for dx in (-sep / 2, sep / 2):
        lx = x + dx
        by = y + h
        L(g, f"M {f(lx)} {f(y)} L {f(lx)} {f(by)}", w, ramp, sh=False, flat=True)
        L(g, f"M {f(lx)} {f(by)} L {f(lx - 6)} {f(by + 2.2)} M {f(lx)} {f(by)} L {f(lx - 1.5)} {f(by + 3.4)} M {f(lx)} {f(by)} L {f(lx + 4.5)} {f(by + 2.0)}", max(2.6, w - 1.0), ramp, sh=False, flat=True)


def tick_d(a, c, b, w):
    """Feather or fur line along the quadratic a-c-b: w wide in the middle, pointed at both ends."""
    n = math.hypot(b[0] - a[0], b[1] - a[1])
    ox, oy = -(b[1] - a[1]) / n * w, (b[0] - a[0]) / n * w
    return (f"M {f(a[0])} {f(a[1])} Q {f(c[0] + ox)} {f(c[1] + oy)} {f(b[0])} {f(b[1])} "
            f"Q {f(c[0] - ox)} {f(c[1] - oy)} {f(a[0])} {f(a[1])} Z")


def ticks(g, lines, col, op=0.6, w=2.2, clip=None):
    I(g, " ".join(tick_d(a, c, b, w) for a, c, b in lines), col, op=op, clip=clip)


def scallops(g, pts, col, op=0.6, w=4.2, h=5.0, t=2.4, clip=None):
    """Crescent feather or curl edges, one per (x, y, rot): bulging down at rot 0 and to the right at rot -90."""
    marks = Shape()
    for x, y, rot in pts:
        y0, lo = y - h * 0.4, y - h * 0.4 + h * 1.1
        marks = marks + Shape().fill(f"M {f(x - w)} {f(y0)} C {f(x - w * 0.8)} {f(lo)} {f(x + w * 0.8)} {f(lo)} {f(x + w)} {f(y0)} "
                                     f"C {f(x + w * 0.5)} {f(lo - t * 1.1)} {f(x - w * 0.5)} {f(lo - t * 1.1)} {f(x - w)} {f(y0)} Z").tf(R(rot, x, y))
    I(g, marks, col, op=op, clip=clip)


def wing_feathers(g, cx, cy, rot, col, op=0.6, rx=21, ry=12.5):
    """Three flight-feather lines that fan from the shoulder to the rear edge of an oval wing, cut by the wing outline."""
    g.xf = R(rot, cx, cy)
    p = lambda u, v: (cx + u * rx, cy + v * ry)
    edge = ell(cx, cy, rx, ry)
    ticks(g, [(p(-0.3, -0.36), p(0.42, -0.62), p(1.3, -0.02)), (p(-0.44, 0.08), p(0.36, -0.02), p(1.24, 0.6)), (p(-0.36, 0.5), p(0.14, 0.56), p(0.86, 1.1))],
          col, op, w=2.5 * rx / 21, clip=edge)
    g.xf = None


def _taper_curve(pts, w0, w1):
    return ribbon_d(pts, w0, w1)


def sbird(g, body, belly, wing, tail, bk="orange", head_r=17, bx=64, by=76, brx=31, bry=25, hx=35, hy=52, feet_c="orange", tail_len=24, crest=None, hem=None, gloss_body=True, outline=None):
    feet(g, bx, by + bry - 3, feet_c)
    hm = (body in ("pearl", "white_fur")) if hem is None else hem
    if tail and tail_len:
        x0, x1 = bx + brx - 14, bx + brx + tail_len
        for ex, ey in ((x1 - 9, by + 9), (x1 - 6, by - 13), (x1 - 5, by - 2)):
            P(g, ribbon_d([(x0, by), ((x0 + ex) / 2, (by + ey) / 2 - 1.5), (ex, ey)], 8, 10), tail, sh=True,
              hem=(tail in ("pearl", "white_fur")), bbox=(x0, by - 18, x1, by + 14))
    # Unified head + smooth neck bridge + tilted torso silhouette (eliminates hard circular neck seam!)
    torso = Shape().fill(ell(bx, by, brx, bry)).tf(R(-10, bx, by))
    neck_bridge = Shape().fill(rpoly([(hx - head_r * 0.65, hy + head_r * 0.4), (hx + head_r * 0.85, hy - 2), (bx - 2, by - bry * 0.6), (bx - brx * 0.72, by + bry * 0.55)], 6))
    unified = torso + neck_bridge + Shape().fill(circ(hx, hy, head_r))
    if outline:
        unified = Shape().fill(outline)
    P(g, unified, body, hem=hm, bbox=(hx - head_r, hy - head_r, bx + brx, by + bry), gloss=gloss_body, crown=0.68)
    if belly:
        # Clipped belly leaving a thin rim of the body silhouette visible underneath on #FFFFFF
        P(g, Shape().fill(ell(bx - 9, by + 9, brx * 0.68, bry * 0.5)).tf(R(-10, bx, by)), belly, sh=False, bbox=(bx - brx, by - 4, bx + brx, by + bry), gloss=False, crown=0.45)
    if crest:
        crest(g, hx, hy, head_r)
    beak(g, hx - head_r + 2, hy + 3, 13, 8, bk, shadow=PAPER_SHADE if hm else "auto")
    eye_s(g, hx - 5, hy - 3, 3.4)
    if wing:
        P(g, Shape().fill(ell(bx + 2, by - 2, 21, 12.5)).tf(R(-20, bx + 2, by - 2)), wing, sh=True, hem=(wing in ("pearl", "white_fur")), gloss=True, bbox=(bx - 21, by - 16, bx + 25, by + 14))


SONGBIRD_OUTLINE = ("M 35 35 C 46 35 52 41 57 48 C 66 52 86 50 93 65 C 99 80 88 99 66 101 "
                    "C 46 103 29 91 23 74 C 20 67 18 61 18 52 C 18 43 25 35 35 35 Z")


@sym("1f426", "bird: a small blue songbird in left-facing side view with a sky-shaded belly rimmed cleanly on light mode, a darker wing with pale feather lines, an orange beak, a tapered tail and orange feet")
def _(g):
    sbird(g, "blue", RAMP_BELLY_SKY, "navy", "navy", outline=SONGBIRD_OUTLINE)
    wing_feathers(g, 66, 74, -20, "#7C8CF2", 0.75)


@sym("1f426-200d-2b1b", "black bird: a charcoal-indigo crow-like bird in left-facing side view with a slate beak, feather lines on the wing, long tapered tail and dark-mode rim light")
def _(g):
    sbird(g, RAMP_CROW, None, "fur_dark", "fur_dark", bk=RAMP_BEAK_SLATE, feet_c=RAMP_BEAK_SLATE, tail_len=26, outline=SONGBIRD_OUTLINE)
    wing_feathers(g, 66, 74, -20, "#9A8ABC", 0.75)
    rim_all(g, op=0.55, k=(1.8, 2.1), color="#B8C4FF")
    dark_rim(g, Shape().fill(SONGBIRD_OUTLINE), op=0.5, k=(0.8, -2.6), color="#9AA6E0")


@sym("1f99c", "parrot: a red macaw parrot in left-facing side view with a dark hooked beak, white cheek patch crossed by fine red feather lines, scalloped breast feathers, layered blue-and-yellow wing, long sweeping macaw tail and perching claws")
def _(g):
    # Solid mid-dark slate perching legs & claws anchored firmly behind lower belly (no white top fade!)
    feet(g, 58, 95, RAMP_BEAK_SLATE, w=4.2, sep=14, h=14)
    # Sleek downward-sweeping blue-and-red macaw tail
    P(g, "M 74 74 C 90 80 106 96 116 114 C 102 108 86 98 70 88 Z", "blue", sh=True, bbox=(70, 74, 116, 114), gloss=True)
    P(g, "M 76 70 C 92 74 108 86 118 100 C 104 96 90 88 74 82 Z", "red", sh=True, bbox=(74, 70, 118, 100), gloss=False)
    # Unified upright-angled parrot head + neck + chest + torso silhouette
    parrot_body = (
        Shape()
        .fill(circ(38, 42, 17))
        .fill(ell(58, 72, 26, 30)).tf(R(-18, 58, 72))
    )
    parrot_full = (
        Shape()
        .fill(circ(38, 42, 17))
        .fill(rpoly([(28, 46), (52, 36), (72, 68), (38, 86)], 10))
        .fill(ell(58, 74, 25, 26))
    )
    P(g, parrot_full, "red", sh=True, bbox=(21, 25, 85, 100), gloss=True, crown=0.68)
    # White cheek patch with subtle cool edge
    P(g, ell(34, 43, 9.5, 8.2), "white_fur", sh=False, bbox=(24, 34, 44, 52), gloss=False)
    # Crisp dark charcoal-slate hooked macaw beak (pops on BOTH #FFFFFF and #1E1F22!)
    P(g, "M 25 36 C 14 35 7 43 9 54 C 11 60 15 61 17 56 C 16 51 18 48 22 49 C 25 50 26 52 27 49 Z", RAMP_BEAK_SLATE, sh=True, bbox=(7, 35, 28, 61), gloss=True, crown=0.65)
    I(g, "M 13 42 Q 17 38 22 39", "#E6EEFF", w=1.6, op=0.6)
    ticks(g, [((27, 46.4), (32, 48.4), (38, 46.6)), ((29.4, 49.2), (33.6, 50.8), (38, 49.2))], "#E0455E", 0.75, w=1.3)
    eye_s(g, 33, 41, 3.2)
    scallops(g, [(40, 68, 0), (48, 69, 0), (44, 75.4, 0), (40.6, 82, 0), (48.6, 83, 0)], "#A81C46", 0.45, w=3.8)
    # Tapered layered blue macaw wing with curved golden-yellow upper shoulder feathers
    wing_d = "M 48 64 C 54 50 74 52 86 68 C 94 79 98 92 92 98 C 80 96 64 90 54 80 C 48 74 46 68 48 64 Z"
    P(g, wing_d, "blue", sh=True, bbox=(46, 50, 98, 98), gloss=True, crown=0.65)
    I(g, "M 73 66 Q 87 76 95 97 M 60 67 Q 72 82 91 99", "#1A3A8A", w=1.8, op=0.45, clip=wing_d)
    P(g, "M 49 62 C 56 52 72 54 80 65 C 72 69 58 70 50 67 Z", "yellow", sh=False, bbox=(48, 52, 82, 70), gloss=False, clip=wing_d)


HEN_OUTLINE = ("M 35 37 C 45 37 50 43 53 51 C 68 48 88 51 94 66 C 99 82 87 99 66 101 "
               "C 45 103 33 91 32.6 79 C 32 72 18 66 18 54 C 18 45 25 37 35 37 Z")


@sym("1f414", "chicken: a white hen in left-facing side view with a red comb and wattle, a yellow beak, unified neck/body, a shaded wing with feather lines and upturned tail feathers")
def _(g):
    def comb(g, hx, hy, r_):
        P(g, Shape().disc(hx - 6, hy - r_ + 2, 5).disc(hx + 2, hy - r_ - 1, 6).disc(hx + 10, hy - r_ + 3, 5), "red", sh=True, shadow=PAPER_SHADE)
    tuft = ("M 82 66 C 90 58 94 42 104 40 C 111 39 112 45 109 50 C 116 47 122 52 117 59 C 124 61 123 70 116 72 "
            "C 110 82 96 86 84 86 Z")
    P(g, tuft, "white_fur", hem=True, sh=True, bbox=(80, 38, 122, 88))
    I(g, "M 94 68 Q 102 58 108 51 M 96 74 Q 107 68 115 60", "#94A4D6", w=2.2, op=0.6, clip=tuft)
    # Unified head+body silhouette in white_fur + hem (zero circular neck seam, crisp on #FFFFFF!)
    sbird(g, "white_fur", None, "fur_gray", None, bk="yellow", crest=comb, hy=54, hem=True, outline=HEN_OUTLINE)
    wing_feathers(g, 66, 74, -20, "#5E6B94", 0.55)
    P(g, drop_d(25, 70, 4.6), "red", sh=False, flat=True)


@sym("1f413", "rooster: a red-and-orange rooster in left-facing side view with a tall red comb, wattle, gold beak, pointed hackle feathers on the neck, arching sickle tail feathers and separated golden toes")
def _(g):
    for d, ramp in (
        ("M 78 68 C 82 36 98 17 115 19 C 121 20 120 27 114 28 C 104 31 101 50 100 74 Z", "fur_dark"),
        ("M 80 68 C 94 46 114 43 121 57 C 124 63 119 67 115 62 C 108 55 103 66 98 80 Z", "green"),
        ("M 84 74 C 102 62 120 68 120 85 C 120 92 113 91 112 85 C 110 77 104 79 94 88 Z", "fur_dark"),
        ("M 82 80 C 98 78 110 86 110 98 C 110 105 103 104 102 98 C 100 92 92 92 84 92 Z", "green"),
    ):
        P(g, d, ramp, sh=True, bbox=(78, 16, 123, 104), gloss=(ramp == "fur_dark"))
        if ramp == "fur_dark":
            dark_rim(g, d, op=0.45, k=(2.2, 2.6), color="#C6CEFF")
    def comb(g, hx, hy, r_):
        P(g, Shape().disc(hx - 4, hy - r_ + 2, 5).disc(hx + 4, hy - r_ - 2, 6).disc(hx + 12, hy - r_ + 2, 5), "red", sh=True)
    sbird(g, "orange", "gold", None, None, bk="gold", crest=comb, feet_c="gold", tail_len=0, outline=SONGBIRD_OUTLINE)
    ticks(g, [((31, 60), (30, 67), (34, 74)), ((38, 57), (37.6, 64), (42, 71)), ((45, 52), (46, 59), (51, 64)), ((52, 50), (54, 55), (60, 57.6))], "#C4401F", 0.6, w=2.6)
    wing_d = ("M 50 68 C 56 56 76 55 90 64 C 98 70 100 76 94 77 C 97 82 92 85 86 83 C 87 88 80 90 75 87 "
              "C 63 90 50 82 50 68 Z")
    P(g, wing_d, "red", sh=True, bbox=(50, 56, 100, 90), gloss=False)
    I(g, "M 62 74 Q 76 76.6 92.8 76.4 M 64 81 Q 74 83.2 85 82.6", "#8C1A3C", w=2.2, op=0.6, clip=wing_d)
    P(g, drop_d(25, 70, 5), "red", sh=False, flat=True)


@sym("1f983", "turkey: a brown turkey in left-facing side view with a scalloped fan of tail feathers in brown, orange and cream, feather lines on the wing, a red head with hanging snood and wattle")
def _(g):
    # Scalloped multi-plume turkey tail fan (9 rounded feather tips instead of a smooth rainbow!)
    fan_outer = Shape()
    fan_mid = Shape()
    fan_inner = Shape()
    for i in range(9):
        a = -168 + i * 19.5
        rad = math.radians(a)
        for sh_acc, r_ in ((fan_outer, 46), (fan_mid, 38), (fan_inner, 29)):
            cx_ = 70 + r_ * 0.56 * math.cos(rad)
            cy_ = 76 + r_ * 0.56 * math.sin(rad)
            if sh_acc is fan_outer:
                fan_outer = fan_outer + Shape().fill(ell(cx_, cy_, r_ * 0.46, 9.5)).tf(R(a, cx_, cy_))
            elif sh_acc is fan_mid:
                fan_mid = fan_mid + Shape().fill(ell(cx_, cy_, r_ * 0.45, 8.2)).tf(R(a, cx_, cy_))
            else:
                fan_inner = fan_inner + Shape().fill(ell(cx_, cy_, r_ * 0.44, 7.0)).tf(R(a, cx_, cy_))
    P(g, fan_outer, "brown", sh=True, bbox=(22, 24, 120, 82), gloss=False, crown=0.55)
    P(g, fan_mid, "orange", sh=False, bbox=(28, 32, 114, 82), gloss=False, crown=0.55)
    P(g, fan_inner, "sand", sh=False, bbox=(36, 40, 106, 82), gloss=False, crown=0.55)
    # Turkey body with NO stray tail nubbin (tail=None)
    sbird(g, "brown", "wood", "wood", None, bk="yellow", bx=60, by=78, brx=29, bry=23, hx=32, hy=56, head_r=12, feet_c="orange", tail_len=0)
    wing_feathers(g, 62, 76, -20, "#6E3A26", 0.6)
    # Soft red-rose head & neck blending smoothly into brown chest
    P(g, Shape().fill(circ(32, 56, 12)).fill(ell(36, 64, 9, 8)), "rose", sh=False, bbox=(20, 44, 46, 72), gloss=True)
    eye_s(g, 28, 53, 3.0)
    P(g, drop_d(24, 68, 4.4), "red", sh=False, flat=True)
    L(g, "M 24 50 Q 18 56 22 64", 3.4, "red", sh=False, flat=True)


@sym("1f9a4", "dodo: a plump grey-brown dodo in left-facing side view with a sturdy curved neck, elongated hooked bill with a nostril, tiny feathered wing, plush ruffled tail tuft and separated 3-toed feet")
def _(g):
    # Cleanly separated two 3-toed orange dodo feet
    feet(g, 66, 98, "orange", w=5.0, sep=18, h=14)
    # Plush shaded cream-taupe ruffled feather tail tuft (no glowing wireframe "3"!)
    tuft = (
        Shape()
        .fill(ell(104, 68, 12, 9)).tf(R(-24, 104, 68))
        + Shape().fill(ell(109, 76, 10, 7.5)).tf(R(-8, 109, 76))
        + Shape().fill(ell(101, 61, 9, 7)).tf(R(-42, 101, 61))
    )
    P(g, tuft, "sand", sh=True, bbox=(92, 52, 120, 86), gloss=False, crown=0.55)
    ticks(g, [((94, 66), (103, 62), (112, 62)), ((96, 74), (106, 71.6), (117, 74))], "#B07A34", 0.65, w=2.4)
    dodo_body = ("M 40 30 C 52 30 59 38 59 47 C 59 55 63 55 72 52 C 90 49 104 62 103 79 C 102 96 89 106 70 106 "
                 "C 50 106 37 95 37 80 C 37 72 42 68 40 62 C 30 61 25 54 25 46 C 25 37 31 30 40 30 Z")
    P(g, dodo_body, "fur_tan", sh=True, bbox=(25, 30, 104, 106), gloss=True, crown=0.65)
    P(g, "M 24 26 H 48 C 56 36 55 52 46 57 C 38 63 30 60 24 60 Z", "fur_gray", sh=False, bbox=(24, 28, 56, 60), clip=dodo_body, crown=0.65)
    # Signature elongated hooked dodo bill (pale yellow-cream ridge + darker hooked tip)
    bill_d = "M 32 41 C 18 40 9 47 9 58 C 10 64 15 65 18 60 C 19 56 22 54 27 55 C 31 56 33 55 34 52 Z"
    P(g, bill_d, RAMP_DODO_BILL, sh=True, bbox=(9, 40, 34, 65), gloss=True, crown=0.62)
    P(g, "M 18 43 C 11 45 8 52 9 59 C 11 64 15 64 18 60 C 17 55 18 51 20 48 Z", "brown", sh=False, bbox=(8, 43, 21, 64), gloss=False, clip=bill_d)
    # Tiny dodo wing
    P(g, Shape().fill(ell(72, 78, 17, 10.5)).tf(R(-24, 72, 78)), "wood", sh=True, bbox=(54, 64, 90, 92), gloss=True)
    wing_feathers(g, 72, 78, -24, "#6E3A26", 0.55, rx=17, ry=10.5)
    ticks(g, [((24, 47.6), (26, 45.4), (29, 45.6))], "#7A5A28", 0.85, w=1.8)
    eye_s(g, 42, 43, 3.2)


@sym("1f985", "eagle: a brown eagle in left-facing side view perched, with a crisp white head, strong yellow hooked beak, tucked stern brow, scalloped breast feathers, broad folded wings and yellow talons")
def _(g):
    for x in (52, 70):
        L(g, f"M {x} 95 L {x - 2} 109", 5.2, "yellow", sh=False, flat=False)
        for d in (f"M {x - 2} 109 Q {x - 8} 109.5 {x - 9} 115", f"M {x - 2} 109 Q {x - 2.5} 113 {x - 3} 116", f"M {x - 2} 109 Q {x + 3} 110 {x + 4} 115"):
            L(g, d, 3.0, "gold", sh=False, flat=True)
        for tx, ty in ((x - 9, 115), (x - 3, 116), (x + 4, 115)):
            I(g, Shape().disc(tx, ty, 1.3), "#3B1A2E")
    tail_d = "M 76 80 L 110 104 C 111 108 106 112 100 111 L 88 112 C 80 113 74 110 70 102 L 66 88 Z"
    P(g, tail_d, "brown", sh=True, bbox=(66, 80, 112, 113), gloss=False)
    ticks(g, [((82, 92), (96, 100), (112, 113)), ((74, 94), (84, 104), (96, 118))], "#3B1A2E", 0.5, w=2.6, clip=tail_d)
    P(g, ell(64, 72, 29, 31), "brown", bbox=(35, 41, 93, 103), gloss=True, crown=0.6)
    scallops(g, [(43.6, 68, 0), (51.6, 68, 0), (47.6, 75, 0), (43.6, 82, 0), (51.6, 82, 0), (47.6, 89, 0), (55.6, 89, 0)], "#4F2219", 0.45, w=3.8)
    wing_d = "M 54 54 C 72 44 96 56 106 78 C 110 86 113 94 108 96 C 102 97 96 92 94 88 C 96 94 94 98 88 97 C 82 96 76 90 74 86 C 72 92 66 93 60 88 C 50 80 46 64 54 54 Z"
    P(g, wing_d, "brown", sh=True, bbox=(48, 46, 114, 98), gloss=True, crown=0.5)
    I(g, "M 88 70 Q 101 80 110 98 M 74 72 Q 86 79 94 88 M 60 70 Q 68 78 74 86", "#3B1A2E", w=2.0, op=0.45, clip=wing_d)
    P(g, "M 56 56 C 70 50 88 58 96 74 C 84 78 68 78 58 72 C 52 68 52 60 56 56 Z", "wood", sh=False, bbox=(52, 50, 96, 78), gloss=True, crown=0.6)
    # Light-mode-safe white_fur + hem on bald eagle head so top/right contour pops on #FFFFFF!
    head_d = "M 25 46 C 24 28 36 20 46 21 C 58 22 64 34 62 48 C 56 56 50 52 44 58 C 38 52 30 56 25 46 Z"
    P(g, head_d, "white_fur", hem=True, sh=True, bbox=(24, 20, 64, 58), gloss=True, crown=0.6)
    P(g, "M 29 36 C 14 35 10 49 18 59 C 22 59 24 53 23 48 C 22 44 27 43 32 45 Z", "yellow", sh=True, bbox=(10, 35, 32, 59), gloss=True, shadow=PAPER_SHADE)
    ticks(g, [((22, 43), (23, 40.4), (26, 40.4))], "#A8601A", 0.85, w=1.7)
    I(g, Shape().disc(37, 39, 4.0), "#FFE03D")
    I(g, Shape().disc(36.5, 39.2, 2.5), "#26111F")
    I(g, Shape().disc(35.3, 38.0, 1.15), "#FFFFFF")
    # Furrowed stern brow cleanly tucked INSIDE the head contour (zero overhang at x=28!)
    I(g, "M 30 34.5 Q 37 35.5 44 37.5", "#3B1A2E", w=2.8, clip=head_d)


@sym("1f986", "duck: a mallard in left-facing side view sitting in rippling water that covers the bottom of its body, with a green head, curved white collar, yellow bill, brown chest, a grey wing with a blue speculum and curled tail")
def _(g):
    # Raised slightly for better vertical canvas balance
    body_d = ell(70, 74, 40, 23.5)
    tail_d = "M 96 70 C 103 66 110 59 110.5 50 C 110.5 45 115 43.5 117 47 C 121 56 115 68 101 79 Z"
    P(g, tail_d, "fur_dark", sh=True, bbox=(96, 44, 120, 79))
    dark_rim(g, tail_d, op=0.45, k=(1.6, 1.9), color="#C6CEFF")
    P(g, body_d, "fur_gray", bbox=(30, 50, 110, 98), gloss=True)
    P(g, ell(52, 78, 24, 18), "brown", sh=False, clip=body_d, flat=True, bbox=(28, 61, 76, 91))
    P(g, "M 32 48 C 32 58 30 65 30 74 L 56 74 C 60 70 62 66 64 64 C 56 60 51 56 50 48 Z", "brown", sh=False, flat=True, bbox=(28, 61, 76, 91))
    P(g, Shape().fill(ell(76, 70, 24, 12)).tf(R(-18, 76, 70)), "storm", sh=True, bbox=(52, 56, 100, 84), gloss=True)
    g.xf = R(-18, 76, 70)
    I(g, "M 88 66.4 Q 97 66.4 107 69.8 L 106 77.2 Q 94 71.4 83 71 Z", "#3A55D0", clip=ell(76, 70, 24, 12))
    g.xf = None
    wing_feathers(g, 76, 70, -18, "#6E7AA8", 0.65, rx=24, ry=12)
    # Glossy emerald head + curved neck with clipped curved white collar band
    neck_d = "M 31 46 C 31.6 51 31 55 30.4 58.4 Q 41 64 52 58.4 C 51.4 54 50.6 51 51 46 Z"
    P(g, Shape().fill(circ(40, 41, 15.5)).fill(neck_d), "green", sh=True, bbox=(24, 25, 56, 70), gloss=True, crown=0.7)
    I(g, "M 28 57 Q 41 62.4 54 57", "#FAF9FF", w=4.6, clip=neck_d)
    P(g, ell(25, 45, 12.5, 5.2), "yellow", sh=True, bbox=(12, 39, 38, 51), gloss=True)
    ticks(g, [((21, 43.4), (23, 41.8), (26, 42.4))], "#A8601A", 0.8, w=1.7)
    eye_s(g, 38, 38, 3.1)
    float_on(g, 85)


@sym("1f9a2", "swan: a graceful white swan in left-facing side view with a clean S-curved neck, black facial lore, orange bill, layered raised wings and wavy blue water")
def _(g):
    swan_d = ("M 44 13 C 52 13 55 20 53 27 C 51 32 44 35 43 40 C 42 49 47 58 55 65 C 68 57 90 53 106 58 "
              "C 119 61 117 79 104 89 C 90 99 56 100 47 90 C 43 86 41 79 43 73 C 36 65 28 53 28 40 C 28 32 33 29 33 23 "
              "C 33 17 38 13 44 13 Z")
    P(g, swan_d, "white_fur", hem=True, sh=True, bbox=(28, 13, 118, 99), gloss=True, crown=0.58)
    P(g, rpoly([(36, 19), (18, 29), (36, 30)], 2), "orange", sh=True, bbox=(18, 19, 37, 31), shadow=PAPER_SHADE)
    I(g, rpoly([(34, 20), (41, 22.5), (34, 26)], 1), "#26111F")
    I(g, Shape().disc(41, 23, 2.6), "#26111F")
    I(g, Shape().disc(40.3, 22.2, 0.9), "#FFFFFF")
    # Gracefully layered raised swan wing feathers (replacing flat bandage strip!)
    P(g, "M 64 76 C 68 44 92 38 108 54 C 98 58 88 66 78 78 Z", RAMP_WING_SHADOW, hem=True, sh=True, bbox=(64, 38, 108, 78), gloss=False)
    P(g, "M 58 80 C 66 52 88 48 104 62 C 94 68 82 76 66 84 Z", "white_fur", hem=True, sh=True, bbox=(58, 48, 104, 84), gloss=True, crown=0.55)
    P(g, "M 56 84 C 66 64 86 60 100 72 C 88 80 74 86 58 88 Z", "white_fur", hem=True, sh=True, bbox=(56, 60, 100, 88), gloss=False)
    g.xf = mm(T(6.7, 86), S(0.9, 0.9, 0, 0))
    float_on(g, 0)
    g.xf = None


@sym("1fabf", "goose: a white goose in left-facing side view with a unified curved neck, orange bill, and a tapered feathered slate wing, feather lines on the tail, swimming in rippling water that covers the bottom of its body")
def _(g):
    # Unified head + gracefully curved neck + plump torso + upturned tail in light-mode-safe white_fur + hem!
    goose_d = ("M 34 10 C 41 10 45.4 15 45 22 C 44.6 27 43.6 30 44.4 36 C 46 46 51 56.5 57 63.6 C 70 57.6 90 57.6 103 61.8 C 108 61.4 113 57 117.4 56.2 "
                            "C 120.4 55.8 121.4 58.4 120.8 61 C 119.6 67.4 118.6 73 117 79 C 115.6 88.4 108 96 96 100 L 52 100 C 42 96.4 37 89.4 37 80 "
                            "C 37 75.6 38.2 72 40.4 69 C 34.6 58.6 30 47.4 28.4 36 C 27.9 32.6 27.8 31 26.4 29 C 23.9 26.4 22.8 23.6 23 20.6 C 23.4 14.6 28 10 34 10 Z")
    P(g, goose_d, "white_fur", hem=True, sh=True, bbox=(22, 10, 120, 102), gloss=True, crown=0.56)
    ticks(g, [((100, 67), (110, 66), (118.4, 61.4)), ((99, 74.6), (109, 74), (116.8, 70.4)), ((97, 82), (106, 83), (114, 80.8))], "#94A4D6", 0.8, w=2.4, clip=goose_d)
    # Orange bill with goose knob
    P(g, rpoly([(25, 19), (10, 25), (25, 28)], 2), "orange", sh=True, bbox=(10, 18, 26, 29), shadow=PAPER_SHADE)
    I(g, Shape().disc(32, 18.5, 2.3), "#26111F")
    I(g, Shape().disc(31.3, 17.8, 0.8), "#FFFFFF")
    ticks(g, [((18, 23.6), (19.6, 22.6), (22, 22.8))], "#A83A1E", 0.8, w=1.3)
    # Tapered feathered slate-grey wing with soft internal contact shadow (not a blurry plain oval!)
    wing_d = "M 52 78 C 56 62 82 58 102 68 C 106 72 102 79 94 82 C 82 86 64 88 52 78 Z"
    P(g, wing_d, "fur_gray", sh=True, bbox=(52, 58, 106, 88), gloss=True, crown=0.6)
    ticks(g, [((64, 68), (86, 60.6), (112, 69)), ((61, 74), (84, 69.6), (108, 78)), ((62, 80), (78, 78), (96, 86))], "#5E6B94", 0.55, w=2.5, clip=wing_d)
    float_on(g, 90)


@sym("1f9a9", "flamingo: a bright pink flamingo in left-facing side view standing on one webbed leg with a tucked bent leg, clean S-curved neck and pale-to-black bent bill")
def _(g):
    L(g, "M 77 90 V 115", 6.0, "rose", sh=False, flat=True)
    P(g, rpoly([(77, 112), (64, 119), (86, 119)], 2.4), "rose", sh=False, bbox=(64, 112, 86, 119))
    L(g, "M 68 92 L 52 104 L 73 101", 5.4, "rose", sh=False, flat=True)
    P(g, rpoly([(72, 100), (81, 98), (77, 108)], 2), "rose", sh=False, bbox=(71, 98, 81, 108))
    # Butter-smooth 15-point S-curved pink neck flowing cleanly into back/base of head (45, 20) — zero angular corners!
    def _cubic(p0, p1, p2, p3, steps=14):
        out = []
        for k in range(steps + 1):
            t = k / steps
            u = 1 - t
            x = u**3 * p0[0] + 3 * u**2 * t * p1[0] + 3 * u * t**2 * p2[0] + t**3 * p3[0]
            y = u**3 * p0[1] + 3 * u**2 * t * p1[1] + 3 * u * t**2 * p2[1] + t**3 * p3[1]
            out.append((x, y))
        return out
    neck_d = _taper_curve(_cubic((54, 72), (24, 66), (26, 28), (45, 20)), 9.2, 6.8)
    body_d = "M 43 80 C 45 62 80 57 107 64 C 118 68 115 81 104 89 C 90 98 56 99 46 89 C 43 86 42.6 83 43 80 Z"
    P(g, Shape().fill(body_d).fill(neck_d).fill(circ(45, 20, 8.2)), "pink", sh=True, bbox=(26, 11, 118, 99), gloss=True, crown=0.68)
    # Pale pink-white upper beak base transitioning cleanly into bent dark tip (readable on #1E1F22!)
    beak_d = "M 39 17 C 26 16 21 23 26 30 C 30 32 33 27 37 24 Z"
    P(g, beak_d, "white_fur", sh=True, bbox=(21, 16, 39, 32), gloss=False)
    P(g, "M 31 17 C 23 18 21 24 26 30 C 30 32 32 27 33 24 Z", "fur_dark", sh=False, bbox=(21, 17, 33, 32), gloss=False, clip=beak_d)
    I(g, Shape().disc(43, 18, 2.1), "#26111F")
    I(g, Shape().disc(42.4, 17.4, 0.7), "#FFFFFF")
    wing_d = ("M 56 74 C 66 60 92 62 118 66 C 116 72 110 73 106 73 C 108 78 101 82 95 81 C 95 86 88 89 82 87 "
              "C 70 90 58 85 56 74 Z")
    P(g, wing_d, "rose", sh=True, bbox=(56, 62, 118, 90), gloss=True)
    P(g, "M 100 60 H 122 V 76 C 112 74 104 70 100 60 Z", "fur_dark", sh=False, bbox=(100, 62, 118, 76), clip=wing_d)
    I(g, "M 70 76 Q 88 78 106 73 M 72 82 Q 82 84 95 81", "#B02E6E", w=2.0, op=0.6, clip=wing_d)


@sym("1f99a", "peacock: a peacock with a lush emerald feather fan dotted with gold-and-blue eye spots and dark plume shafts, graceful curved blue neck, golden crest, rounded torso with folded wings and 3-toed feet")
def _(g):
    # Lush layered emerald plume fan backing behind ocelli (soft organic feathered silhouette!)
    fan_back = Shape()
    for i in range(11):
        a = -172 + i * 16.4
        rad = math.radians(a)
        cx_ = 64 + 34 * math.cos(rad)
        cy_ = 74 + 34 * math.sin(rad)
        fan_back = fan_back + Shape().fill(ell(cx_, cy_, 26, 11)).tf(R(a, cx_, cy_))
    P(g, fan_back, "green", sh=True, bbox=(10, 14, 118, 92), gloss=False, crown=0.58)
    for i in range(11):
        a, a2 = math.radians(-172 + i * 16.4), math.radians(-163.8 + i * 16.4)
        at = lambda r_: (64 + r_ * math.cos(a), 74 + r_ * math.sin(a))
        ticks(g, [(at(16), at(27), at(38))], "#0D7A62", 0.55, w=2.2)
        if i < 10 and i not in (3, 4, 5, 6):
            x, y = 64 + 33 * math.cos(a2), 74 + 33 * math.sin(a2)
            I(g, circ(x, y, 3.2), "#1CC4D8")
            I(g, circ(x, y, 1.6), "#FFCF38")
    # Teal-gold-cobalt ocelli (eye spots) arranged along the outer arc, offset from head crest so crest pops cleanly!
    for i in range(11):
        if i == 5:
            continue  # Leave darker emerald negative space directly behind head/golden crest!
        a = math.radians(-172 + i * 16.4)
        x, y = 64 + 46 * math.cos(a), 74 + 46 * math.sin(a)
        P(g, ell(x, y, 7.2, 8.8), "teal", sh=False, bbox=(x - 8, y - 9, x + 8, y + 9), gloss=False)
        I(g, ell(x, y, 3.8, 4.8), "#FFCF38")
        I(g, ell(x, y, 1.8, 2.5), "#1D4BB8")
    # Shorter golden legs with 3-toed feet safely inside safe zone (y<=116)
    feet(g, 64, 101, "gold", w=3.6, sep=12, h=11)
    # Tapered organic blue peacock torso with rounded lower belly (NO flat horizontal skirt cut!) + slender curved neck + head
    peacock_body = (
        Shape()
        .fill(ell(64, 86, 17, 20))
        .fill(_taper_curve([(64, 72), (66, 58), (64, 42)], 13, 8.5))
        .fill(circ(64, 40, 8.8))
    )
    P(g, peacock_body, "blue", sh=True, bbox=(47, 31, 81, 106), gloss=True, crown=0.68)
    # Folded layered side wings embracing the rounded torso
    for s in (-1, 1):
        P(g, Shape().fill(ell(64 + s * 14, 86, 6.2, 13.5)).tf(R(s * -10, 64 + s * 14, 86)), "navy", sh=True, bbox=(46, 72, 82, 100), gloss=False)
    # Bright golden 3-plume crown crest popping cleanly against dark emerald space!
    L(g, "M 64 32 V 20 M 61 32 L 55 22 M 67 32 L 73 22", 2.2, "gold", sh=False, flat=True)
    for cx_, cy_ in ((64, 19), (55, 21), (73, 21)):
        P(g, circ(cx_, cy_, 2.5), "gold", sh=False, bbox=(cx_ - 3, cy_ - 3, cx_ + 3, cy_ + 3), gloss=False)
    P(g, rpoly([(57, 42), (46, 46), (57, 48)], 1.5), "gold", sh=False, flat=True)
    eye_s(g, 60, 38, 2.3)


@sym("1f989", "owl: a front-facing brown owl with integrated pointed ear tufts, big yellow glossy eyes, orange beak, speckled cream chest, tucked wings with scalloped feather tiers, dark brow streaks and 3-toed talons")
def _(g):
    # Symmetrical 3-toed warm-orange owl talons anchored cleanly at y=108..118
    for cx_ in (51, 77):
        for dx in (-4.5, 0, 4.5):
            L(g, f"M {f(cx_)} 108 L {f(cx_ + dx)} 117", 3.8, "orange", sh=False, flat=True)
    # Unified owl head + firmly embedded ear tufts + plump torso silhouette (ZERO floating ear tuft gap!)
    left_tuft = rpoly([(27, 44), (48, 36), (26, 16)], 4)
    right_tuft = rpoly([(101, 44), (80, 36), (102, 16)], 4)
    owl_body = (
        Shape()
        .fill("M 22 62 C 22 24 106 24 106 62 C 108 98 90 113 64 113 C 38 113 20 98 22 62 Z")
        .fill(left_tuft)
        .fill(right_tuft)
    )
    P(g, owl_body, "brown", sh=True, bbox=(20, 16, 108, 114), gloss=True, crown=0.68)
    # Cream speckled belly
    P(g, ell(64, 86, 24, 22), "cream", sh=False, bbox=(40, 64, 88, 108))
    for x, y in ((54, 80), (64, 76), (74, 80), (58, 92), (70, 92), (64, 98)):
        I(g, f"M {x} {y} q 2 4 0 7.5", "#A8582E", w=2.3, op=0.8)
    # Tapered wings tucked cleanly BELOW eye discs along torso sides (y=66..106)
    wing_d = "M 22 62 C 16.4 78 19.6 98 34 105 C 34 90 32 73 22 62 Z"
    P(g, wing_d, "wood", sh=True, bbox=(16, 68, 35, 106), gloss=True)
    P(g, "M 106 62 C 111.6 78 108.4 98 94 105 C 94 90 96 73 106 62 Z", "wood", sh=True, bbox=(93, 68, 112, 106), gloss=True)
    for m in (IDENT, S(-1, 1, 64, 0)):
        g.xf = m
        for x0, y, x1 in ((21.6, 76, 32), (21.6, 85, 34), (25, 94, 35)):
            I(g, f"M {x0} {y} Q {(x0 + x1) / 2} {y + 6} {x1} {y - 1}", "#6E3A26", w=2.0, op=0.6, clip=wing_d)
        ticks(g, [((30, 22), (31, 29), (36, 35)), ((57.4, 35.4), (59.6, 38.6), (60.2, 43.6))], "#5C2A1E", 0.6)
    g.xf = None
    ticks(g, [((64, 35.6), (64, 41), (64, 48))], "#5C2A1E", 0.6)
    # Pale facial discs & big glossy yellow eyes
    for s in (-1, 1):
        cx_ = 64 + s * 19
        P(g, circ(cx_, 51, 17), "cream", sh=False, bbox=(cx_ - 17, 34, cx_ + 17, 68))
        P(g, circ(cx_, 51, 10.8), "yellow", sh=True, bbox=(cx_ - 11, 40, cx_ + 11, 62), gloss=True)
        I(g, ell(cx_, 51, 5.2, 6.2), "#26111F")
        I(g, ell(cx_ - 2, 48, 2.0, 2.5), "#FFFFFF", op=0.95)
    P(g, rpoly([(58, 61), (70, 61), (64, 74)], 3), "orange", sh=True, bbox=(58, 61, 70, 74))


@sym("1f423", "hatching chick: a fluffy yellow chick poking out of a crisp cracked white eggshell with lavender-gray rim shading and warm interior shadow")
def _(g):
    # Back eggshell interior rim behind chick's lower chest for crisp depth
    P(g, "M 22 72 Q 64 58 106 72 L 102 82 H 26 Z", RAMP_WING_SHADOW, sh=False, bbox=(22, 58, 106, 82), gloss=False)
    L(g, "M 57 20 Q 54 10 62 11.6 M 64 20 Q 66 8 74 13.6", 3, "yellow", sh=False, flat=True)
    chick = circ(64, 44, 28)
    P(g, Shape().fill(chick).fill(ell(64, 66, 11, 10.4)), "yellow", bbox=(36, 16, 92, 72), gloss=True, crown=0.7)
    P(g, rpoly([(58, 46), (70, 46), (64, 56)], 2), "orange", sh=True)
    eyes(g, 40, 11, 4.4)
    for x in (44, 84):
        blush(g, x, 54, 5, 3.4, clip=chick)
    # Soft warm interior shadow across lower chick chest right above broken shell rim
    soft(g, ell(64, 68, 26, 6), "#B57840", 0.35, 2.0, clip=chick + " " + ell(64, 66, 11, 10.4))
    # Light-mode-safe white_fur cracked eggshell with crisp hem so jagged teeth read on #FFFFFF down to 16px!
    shell_d = "M 18 72 L 30 60 L 40 74 L 52 58 L 64 74 L 76 58 L 88 74 L 98 60 L 110 72 C 112 100 92 118 64 118 C 36 118 16 100 18 72 Z"
    P(g, shell_d, "white_fur", hem=True, sh=True, bbox=(16, 58, 112, 118), gloss=True, crown=0.55)
    I(g, "M 88 72 L 80 85 L 87 94 L 82 105", "#7E8DC2", w=2.4, op=0.85, clip=shell_d)


@sym("1f424", "baby chick: a round fluffy yellow chick in left-facing side view with a small orange beak, a tuft on its head, a small feathered wing, and thin orange legs")
def _(g):
    ground(g, 66, 34, 114)
    feet(g, 66, 94, "orange", 4)
    L(g, "M 60 32 Q 58 22 66 24 M 68 32 Q 70 20 78 26", 3.4, "yellow", sh=False, flat=True)
    P(g, circ(68, 66, 36), "yellow", bbox=(32, 30, 104, 102), gloss=True, crown=0.7)
    P(g, rpoly([(34, 62), (18, 68), (34, 74)], 2.4), "orange", sh=True)
    eye_s(g, 46, 56, 4)
    blush(g, 48, 72, 6, 4)
    P(g, Shape().fill(ell(78, 74, 14, 9)).tf(R(-24, 78, 74)), "gold", sh=True, gloss=True)
    wing_feathers(g, 78, 74, -24, "#B86A14", 0.6, rx=14, ry=9)


@sym("1f425", "front-facing baby chick: a round fluffy yellow chick seen from the front with two glossy eyes, a small orange beak, rosy cheeks, tiny wings and orange feet")
def _(g):
    ground(g, 64, 36, 114)
    for dx in (-12, 12):
        x = 64 + dx
        L(g, f"M {x} 100 V 109", 4, "orange", sh=False, flat=True)
        L(g, f"M {x} 108.6 L {x - 5.4} 111.8 M {x} 108.6 V 112.4 M {x} 108.6 L {x + 5.4} 111.8", 3.2, "orange", sh=False, flat=True)
    for s in (-1, 1):
        P(g, Shape().fill(ell(64 + s * 38, 70, 10, 18)).tf(R(s * 24, 64 + s * 38, 70)), "gold", sh=True, gloss=True)
    L(g, "M 58 26 Q 54 14 64 18 M 66 26 Q 68 12 78 18", 3.4, "yellow", sh=False, flat=True)
    P(g, circ(64, 64, 40), "yellow", bbox=(24, 24, 104, 104), gloss=True, crown=0.7)
    eyes(g, 58, 15, 6.4)
    P(g, rpoly([(54, 72), (74, 72), (64, 82)], 3), "orange", sh=True)
    blush(g, 36, 76, 7, 4.4)
    blush(g, 92, 76, 7, 4.4)


@sym("1f54a", "dove: a white dove in flight in left-facing view with crisp cool-shaded wings and unified body, orange beak, trailing orange legs and sharp green olive twig")
def _(g):
    far = ("M 58 68 C 42 56 32 36 36 16 C 37 9 45 9 47 16 C 52 13 58 18 56 25 C 62 22 69 28 65 35 "
           "C 73 34 79 42 73 49 L 82 68 Z")
    P(g, far, RAMP_WING_SHADOW, hem=True, sh=True, bbox=(32, 10, 82, 70), gloss=False)
    dove = ("M 36 53 C 46 53 50 61 61 63 C 82 65 96 76 114 76 C 121 77 121 85 114 86 C 120 90 116 98 108 96 "
            "C 92 93 82 100 66 99 C 46 98 34 86 29 78 C 23 74 22 69 23 65 C 23 58 29 53 36 53 Z")
    for x in (64, 76):
        L(g, f"M {x} 96 l 4 8 l 6 1", 3.6, "orange", sh=False, flat=True)
    P(g, dove, "white_fur", hem=True, sh=True, bbox=(22, 53, 121, 100), gloss=True, crown=0.55)
    near = ("M 52 76 C 50 46 70 20 108 10 C 116 9 118 18 110 21 C 116 24 113 33 104 32 C 110 37 105 46 96 44 "
            "C 101 50 95 58 87 56 C 90 68 80 80 68 81 C 60 82 53 81 52 76 Z")
    P(g, near, "white_fur", hem=True, sh=True, bbox=(50, 9, 118, 82), gloss=True, crown=0.58)
    I(g, "M 66 66 Q 76 46 102 32 M 70 72 Q 80 56 95 44", "#94A4D6", w=2.2, op=0.65, clip=near)
    P(g, rpoly([(26, 63), (14, 69), (26, 72)], 1.8), "orange", sh=True, bbox=(14, 63, 26, 72), shadow=PAPER_SHADE)
    eye_s(g, 36, 64, 3.4)
    L(g, "M 22 69 Q 14 82 14 100", 3.4, "green", sh=False, flat=True)
    for x, y, a in ((11, 81, 55), (21, 86, -48), (10, 93, 68), (20, 98, -55), (14, 104, 90)):
        P(g, Shape().fill(ell(x, y, 7.2, 3.8)).tf(R(a, x, y)), "leaf", sh=True, bbox=(x - 9, y - 9, x + 9, y + 9), gloss=False)


@sym("1fab6", "feather: a sleek curved teal-blue feather tilted diagonally with crisp notched vane splits, strictly clipped barbs and a warm ivory quill shaft")
def _(g):
    g.xf = R(34, 64, 64)
    # Sleek tapered plume vane with 4 unmistakable V-shaped barb splits/notches (reads as feather, NOT leaf!)
    vane = (
        "M 64 8 "
        "C 82 18 90 36 89 52 L 77 56 L 88 61 "
        "C 86 74 82 84 78 90 L 70 90 L 76 95 "
        "C 72 100 68 104 64 106 "
        "C 60 104 54 98 49 90 L 57 86 L 47 82 "
        "C 42 70 40 56 41 44 L 51 40 L 42 36 "
        "C 45 22 54 13 64 8 Z"
    )
    P(g, vane, "teal", sh=True, bbox=(38, 8, 92, 108), gloss=True, crown=0.68)
    # Internal barb lines STRICTLY clipped inside vane (zero protruding tips on #1E1F22!)
    for k in range(8):
        y = 22 + k * 10
        I(g, f"M 64 {y + 6} Q 75 {y} 88 {y + 1} M 64 {y + 6} Q 53 {y} 40 {y + 1}", "#B8F6FF", w=1.7, op=0.62, clip=vane)
    # Warm ivory-sand tapered rachis & lower quill shaft (crisp on BOTH #FFFFFF and #1E1F22!)
    quill = _taper_curve([(64, 120), (64, 96), (64, 56), (64, 14)], 4.6, 1.8)
    P(g, quill, RAMP_QUILL, sh=True, bbox=(60, 12, 68, 122), gloss=False)
    g.xf = None


def feather_d(a, c, b, w):
    """Feather blade along the quadratic a-c-b: narrow root, full belly past the middle, rounded nose at b."""
    left, right = [], []
    for t, k in ((0, 0.62), (0.3, 0.88), (0.6, 1.0), (0.82, 0.86), (0.95, 0.5)):
        x, y = ((1 - t) ** 2 * a[i] + 2 * t * (1 - t) * c[i] + t * t * b[i] for i in (0, 1))
        dx, dy = (2 * (1 - t) * (c[i] - a[i]) + 2 * t * (b[i] - c[i]) for i in (0, 1))
        n = math.hypot(dx, dy)
        left.append((x + dy / n * w * k / 2, y - dx / n * w * k / 2))
        right.append((x - dy / n * w * k / 2, y + dx / n * w * k / 2))
    return smooth_d(left + [b] + right[::-1], closed=True)


@sym("1fabd", "wing: a raised pearl-white wing with a smooth curved leading edge, a short row of pale covert feathers over six long periwinkle flight feathers that part toward their tips, each with a shaft line")
def _(g):
    # few long blades that part toward the tips: the outline is notched between them while the roots still overlap
    flight = (((18, 78), (14, 100), (26, 118), 18), ((24, 68), (28, 98), (51, 113), 20), ((30, 54), (44, 88), (76, 102), 21.5),
              ((38, 42), (66, 72), (102, 81), 22), ((48, 29), (84, 49), (118, 53), 21.5), ((62, 20), (94, 23), (121, 23.4), 19.6))
    for a, c, b, w in flight:
        P(g, feather_d(a, c, b, w), RAMP_WING_FLIGHT, hem=False, sh=True, bbox=(6, 6, 124, 124))
        p = [tuple((1 - t) ** 2 * a[i] + 2 * t * (1 - t) * c[i] + t * t * b[i] for i in (0, 1)) for t in (0.3, 0.62, 0.92)]
        ticks(g, [p], "#6E7FBC", 0.6, w=2.4)
    coverts = (((18, 62), (18, 78), (31, 89), 20), ((26, 48), (34, 70), (55, 78), 21), ((38, 36), (54, 55), (78, 60), 21), ((50, 24), (74, 36), (98, 36), 20))
    for a, c, b, w in coverts:
        P(g, feather_d(a, c, b, w), "white_fur", hem=True, sh=True, bbox=(4, 10, 112, 112))
    arm = "M 20 95 C 11 93 7 78 9 64 C 13 34 38 13 70 9 C 82 7.5 94 8 103 10 C 108 11.5 108 16 103 17 C 86 20 72 26 61 35 C 47 46 37 60 32 78 C 30 87 27 97 20 95 Z"
    P(g, arm, "white_fur", hem=True, sh=True, bbox=(8, 6, 112, 104))


@sym("1f426-200d-1f525", "phoenix: a soaring fiery bird in left-facing side view with swept-back flame crest plumes, a scalloped gold breast, layered flame-tipped wings and flowing tail streamers")
def _(g):
    glow(g, 64, 64, 48, "#FF832B", 0.28)
    tail = ("M 54 82 C 52 98 38 98 28 110 C 40 109 46 111 48 108 C 48 114 54 120 64 123 C 62 116 66 114 70 112 "
            "C 76 118 88 118 100 111 C 90 108 76 98 74 82 Z")
    P(g, tail, "flame", sh=True, bbox=(28, 80, 100, 123), gloss=False)
    P(g, "M 58 84 C 58 100 50 104 46 108 C 56 106 58 108 64 117 C 64 108 74 108 82 110 C 72 102 70 94 70 84 Z",
      "yellow", sh=False, bbox=(46, 82, 82, 117), gloss=False)
    ticks(g, [((64, 84), (63, 98), (64, 111)), ((60, 84), (58.6, 98), (52, 107)), ((68, 84), (69.4, 98), (77, 108))], "#F0701E", 0.7)
    wing = ("M 58 76 C 34 76 8 58 10 16 C 18 26 23 27 27 24 C 25 35 30 40 39 38 C 35 47 41 51 49 48 "
            "C 46 55 52 59 62 54 Z")
    inner = "M 57 70 C 40 68 24 56 19 38 C 28 48 40 57 58 58 Z"
    for flip in (False, True):
        shape = Shape().fill(wing)
        core = Shape().fill(inner)
        if flip:
            shape, core = shape.tf(S(-1, 1, 64, 0)), core.tf(S(-1, 1, 64, 0))
        P(g, shape, "flame", sh=True, bbox=(8, 14, 120, 78), gloss=False, crown=0.65)
        P(g, core, "yellow", sh=False, bbox=(18, 36, 110, 72), gloss=False)
    for d in ("M 50 27 C 50 16 58 9 70 9 C 64 15 64 21 62 28 Z", "M 57 30 C 62 22 72 20 80 23 C 72 26 70 32 62 36 Z"):
        P(g, d, "fire", sh=False, bbox=(50, 9, 80, 36), gloss=False)
    body = ("M 52 24 C 61 24 66 31 65 39 C 65 47 75 52 77 65 C 80 81 73 92 64 92 C 52 92 47 81 50 67 "
            "C 52 58 54 52 51 49 C 43 49 38 43 38 37 C 38 29 44 24 52 24 Z")
    P(g, body, "red", sh=True, bbox=(38, 24, 80, 92), gloss=True, crown=0.68)
    P(g, "M 56 52 C 70 58 74 72 70 82 C 67 89 58 89 55 82 C 52 72 54 62 56 52 Z", "gold", sh=False, bbox=(52, 52, 74, 89), clip=body)
    scallops(g, [(59.4, 65, 0), (65, 65, 0), (56.7, 71, 0), (62.3, 71, 0), (67.9, 71, 0), (59.5, 77, 0), (65.1, 77, 0)], "#D9601C", 0.6, w=2.7, h=4, t=2)
    P(g, rpoly([(41, 33), (25, 40), (41, 44)], 1.8), "gold", sh=True, bbox=(25, 33, 42, 44))
    eye_s(g, 48, 36, 3.6)


@sym("1f427", "penguin: a tall upright penguin with a dark slate back and head, a heart-topped white face running down into a long white belly, glossy eyes, an orange beak, rosy cheeks, two flippers at its sides and orange feet")
def _(g):
    for s in (-1, 1):
        P(g, Shape().fill(ell(64 + s * 15, 116, 13, 5.4)), "orange", sh=False, bbox=(64 + s * 15 - 13, 110, 64 + s * 15 + 13, 122))
    for s in (-1, 1):
        flip = f"M {64 + s * 34} 50 C {64 + s * 46} 58 {64 + s * 50} 78 {64 + s * 46} 94 C {64 + s * 44} 99 {64 + s * 39} 97 {64 + s * 36} 92 L {64 + s * 28} 66 Z"
        P(g, flip, "fur_dark", sh=True, bbox=(14, 6, 114, 116), gloss=False)
    body = "M 64 5 C 84 5 96 20 99 42 C 102 62 104 84 98 102 C 94 113 82 116 64 116 C 46 116 34 113 30 102 C 24 84 26 62 29 42 C 32 20 44 5 64 5 Z"
    P(g, body, "fur_dark", sh=True, bbox=(14, 6, 114, 116), gloss=True, crown=0.7)
    front = "M 64 27 C 55 18 36 22 35.5 40 C 35 50 38 56 38 64 C 34 80 35 96 43 104 C 51 110 77 110 85 104 C 93 96 94 80 90 64 C 90 56 93 50 92.5 40 C 92 22 73 18 64 27 Z"
    P(g, front, "white_fur", sh=False, bbox=(34, 18, 94, 110), crown=0.7)
    for s in (-1, 1):
        blush(g, 64 + s * 20, 54, 6.5, 4.4)
    eyes(g, 41, 13.5, 6.8)
    beak = "M 53 50 C 53 43.5 75 43.5 75 50 C 75 57 69 62.5 64 62.5 C 59 62.5 53 57 53 50 Z"
    P(g, beak, "orange", sh=True, bbox=(53, 44, 75, 62), gloss=False, crown=0.8, shadow=PAPER_SHADE)
    I(g, "M 55 51.6 Q 64 55.6 73 51.6", "#B82E42", w=1.9, op=0.6, clip=beak)
    rim_all(g, op=0.4, k=(2.2, 2.6), color="#C6CEFF")
