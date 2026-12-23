"""Birds (21 new; the penguin seed stays as authored)."""
from animals.kit import *
from reg import sym

# Custom ramps for crisp bird light-mode and dark-mode separation
RAMP_BELLY_SKY = dict(highlight="#F2F8FF", core="#D8EAFF", falloff="#A9CBF8", deep="#75A3E6", bounce="#C4DFFF")
RAMP_CROW = dict(highlight="#6A6D8F", core="#3D3D5C", falloff="#24223B", deep="#151326", bounce="#5A608A")
RAMP_BEAK_SLATE = dict(highlight="#B0B8D4", core="#7881A3", falloff="#4E5675", deep="#2F344D", bounce="#949EC2")
RAMP_QUILL = dict(highlight="#FFFDF7", core="#EAE2D2", falloff="#C4B69F", deep="#8E7E68", bounce="#DDD2BE")
RAMP_DODO_BILL = dict(highlight="#FFF5C8", core="#EED282", falloff="#C89E4A", deep="#7A5A28", bounce="#F5E0A0")
RAMP_WING_SHADOW = dict(highlight="#F5F7FF", core="#DCE4F8", falloff="#AEBCE6", deep="#7A8CC7", bounce="#B8C6F0")


def beak(g, x, y, ln=14, h=7, ramp="orange", hook=False, up=0):
    pts = [(x, y - h / 2), (x - ln, y + up), (x, y + h / 2)]
    P(g, rpoly(pts, 2), ramp, sh=True, bbox=(x - ln, y - h, x, y + h), flat=False)


def float_on(g, y):
    """Water drawn over the lower body of a swimming bird: the surface at y hides the hull, with rings spreading from it."""
    d = (f"M 8 {y + 6} Q 20 {y - 1} 32 {y + 3} Q 46 {y + 7} 60 {y + 2} Q 76 {y - 3} 92 {y + 2} Q 106 {y + 6} 117 {y + 2.8} C 120.6 {y + 1.8} 121.8 {y + 4} 121.4 {y + 7} "
         f"C 119.8 {y + 18} 110 {y + 26} 92 {y + 28} C 74 {y + 30} 54 {y + 30} 36 {y + 28} C 16 {y + 26} 5 {y + 16} 8 {y + 6} Z")
    P(g, d, "blue", sh=False, bbox=(6, y - 2, 122, y + 30), gloss=False, crown=0.5)
    I(g, f"M 12 {y + 6} Q 21 {y + 1.5} 32 {y + 5} Q 46 {y + 9} 60 {y + 4} Q 76 {y - 1} 92 {y + 4} Q 105 {y + 7.5} 116 {y + 5}", "#E6FCFF", w=2.6, op=0.85, clip=d)
    for x0, x1, dy in ((24, 58, 13), (72, 104, 12), (42, 84, 21)):
        I(g, f"M {x0} {y + dy} Q {(x0 + x1) / 2} {y + dy + 4} {x1} {y + dy}", "#E6FCFF", w=2.2, op=0.6)


def feet(g, x, y, ramp="orange", w=4.0, sep=14, h=14):
    """Two cleanly separated bird legs with angled 3-toe feet (no touching flat T-bars)."""
    for dx in (-sep / 2, sep / 2):
        lx = x + dx
        by = y + h
        L(g, f"M {f(lx)} {f(y)} L {f(lx)} {f(by)}", w, ramp, sh=False, flat=True)
        L(g, f"M {f(lx)} {f(by)} L {f(lx - 6)} {f(by + 2.2)} M {f(lx)} {f(by)} L {f(lx - 1.5)} {f(by + 3.4)} M {f(lx)} {f(by)} L {f(lx + 4.5)} {f(by + 2.0)}", max(2.6, w - 1.0), ramp, sh=False, flat=True)


def _taper_curve(pts, w0, w1):
    return ribbon_d(pts, w0, w1)


def sbird(g, body, belly, wing, tail, bk="orange", head_r=17, bx=64, by=76, brx=31, bry=25, hx=35, hy=52, feet_c="orange", tail_len=24, crest=None, hem=None, gloss_body=True):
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
    P(g, unified, body, hem=hm, bbox=(hx - head_r, hy - head_r, bx + brx, by + bry), gloss=gloss_body, crown=0.68)
    if belly:
        # Clipped belly leaving a thin rim of the body silhouette visible underneath on #FFFFFF
        P(g, Shape().fill(ell(bx - 9, by + 9, brx * 0.68, bry * 0.5)).tf(R(-10, bx, by)), belly, sh=False, bbox=(bx - brx, by - 4, bx + brx, by + bry), gloss=False, crown=0.45)
    if crest:
        crest(g, hx, hy, head_r)
    beak(g, hx - head_r + 2, hy + 3, 13, 8, bk)
    eye_s(g, hx - 5, hy - 3, 3.4)
    P(g, Shape().fill(ell(bx + 2, by - 2, 21, 12.5)).tf(R(-20, bx + 2, by - 2)), wing, sh=True, hem=(wing in ("pearl", "white_fur")), gloss=True, bbox=(bx - 21, by - 16, bx + 25, by + 14))


@sym("1f426", "bird: a small blue songbird in left-facing side view with a sky-shaded belly rimmed cleanly on light mode, a darker wing, an orange beak, a tapered tail and orange feet")
def _(g):
    sbird(g, "blue", RAMP_BELLY_SKY, "navy", "navy")


@sym("1f426-200d-2b1b", "black bird: a glossy charcoal-indigo crow-like bird in left-facing side view with a slate beak, clipped wing sheen, long tapered tail and dark-mode rim light")
def _(g):
    sbird(g, RAMP_CROW, None, "fur_dark", "fur_dark", bk=RAMP_BEAK_SLATE, feet_c=RAMP_BEAK_SLATE, tail_len=26)
    # Wing sheen strictly clipped inside the wing contour (zero stray arc crossing rear body!)
    wd = ell(66, 74, 21, 12.5)
    g.xf = R(-20, 66, 74)
    soft(g, Shape().stroke("M 51 71 C 61 65 73 66 82 71", 3.0), "#D6DEFF", 0.45, 0.9, clip=wd)
    g.xf = None
    rim_all(g, op=0.55, k=(2.4, 2.8), color="#B8C4FF")


@sym("1f99c", "parrot: a red macaw parrot in left-facing side view with a dark hooked beak, white cheek patch, layered blue-and-yellow wing, long sweeping macaw tail and perching claws")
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
    eye_s(g, 33, 41, 3.2)
    # Tapered layered blue macaw wing with curved golden-yellow upper shoulder feathers
    wing_d = "M 48 64 C 54 50 74 52 86 68 C 94 79 98 92 92 98 C 80 96 64 90 54 80 C 48 74 46 68 48 64 Z"
    P(g, wing_d, "blue", sh=True, bbox=(46, 50, 98, 98), gloss=True, crown=0.65)
    P(g, "M 49 62 C 56 52 72 54 80 65 C 72 69 58 70 50 67 Z", "yellow", sh=False, bbox=(48, 52, 82, 70), gloss=False, clip=wing_d)
    I(g, "M 64 74 Q 78 80 90 92 M 58 78 Q 70 84 82 93", "#1A3A8A", w=1.8, op=0.45, clip=wing_d)


@sym("1f414", "chicken: a white hen in left-facing side view with a red comb and wattle, a yellow beak, unified neck/body, shaded wing and upturned tail feathers")
def _(g):
    def comb(g, hx, hy, r_):
        P(g, Shape().disc(hx - 6, hy - r_ + 2, 5).disc(hx + 2, hy - r_ - 1, 6).disc(hx + 10, hy - r_ + 3, 5), "red", sh=True)
    # Upturned white hen tail tuft in light-mode-safe white_fur + hem
    for p1, p2, p3, w in (((100, 62), (106, 48), (104, 40), 14), ((104, 70), (114, 58), (116, 50), 13), ((104, 78), (118, 72), (120, 64), 11)):
        P(g, taper_d((88, 76), p1, p2, p3, 20, w * 0.8), "white_fur", hem=True, sh=True, bbox=(88, 40, 120, 80))
    # Unified head+body silhouette in white_fur + hem (zero circular neck seam, crisp on #FFFFFF!)
    sbird(g, "white_fur", None, "fur_gray", None, bk="yellow", crest=comb, hy=54, hem=True)
    P(g, drop_d(25, 70, 4.6), "red", sh=False, flat=True)


@sym("1f413", "rooster: a red-and-orange rooster in left-facing side view with a tall red comb, wattle, gold beak, arching sickle tail feathers and separated golden toes")
def _(g):
    # Lush arching sickle tail feathers (roots hidden cleanly behind body; zero stray tail-base lump!)
    for (p1, p2, p3), ramp, w in (
        (((98, 56), (100, 30), (112, 18)), "fur_dark", 15),
        (((106, 60), (122, 40), (120, 30)), "green", 13),
        (((106, 72), (124, 62), (122, 50)), "fur_dark", 11),
        (((102, 82), (120, 84), (120, 72)), "green", 9),
    ):
        P(g, taper_d((86, 74), p1, p2, p3, w * 1.5, 4), ramp, sh=True, bbox=(86, 18, 124, 86), gloss=(ramp == "fur_dark"))
    def comb(g, hx, hy, r_):
        P(g, Shape().disc(hx - 4, hy - r_ + 2, 5).disc(hx + 4, hy - r_ - 2, 6).disc(hx + 12, hy - r_ + 2, 5), "red", sh=True)
    sbird(g, "orange", "gold", "red", None, bk="gold", crest=comb, feet_c="gold", tail_len=0)
    P(g, drop_d(25, 70, 5), "red", sh=False, flat=True)
    rim_all(g, op=0.45, k=(2.2, 2.6), color="#C6CEFF")


@sym("1f983", "turkey: a brown turkey in left-facing side view with a scalloped fan of tail feathers in brown, orange and cream, a red head with hanging snood and wattle")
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
    # Soft red-rose head & neck blending smoothly into brown chest
    P(g, Shape().fill(circ(32, 56, 12)).fill(ell(36, 64, 9, 8)), "rose", sh=False, bbox=(20, 44, 46, 72), gloss=True)
    eye_s(g, 28, 53, 3.0)
    P(g, drop_d(24, 68, 4.4), "red", sh=False, flat=True)
    L(g, "M 24 50 Q 18 56 22 64", 3.4, "red", sh=False, flat=True)


@sym("1f9a4", "dodo: a plump grey-brown dodo in left-facing side view with a sturdy curved neck, elongated hooked bill, tiny wing, plush ruffled tail tuft and separated 3-toed feet")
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
    # Unified sturdy curved neck + plump dodo torso
    dodo_body = (
        Shape()
        .fill(ell(70, 78, 33, 28))
        .fill(rpoly([(36, 48), (54, 44), (62, 74), (38, 78)], 10))
    )
    P(g, dodo_body, "fur_tan", sh=True, bbox=(34, 44, 104, 106), gloss=True, crown=0.65)
    # Smoothly integrated slate-taupe head (no disconnected floating crest arc!)
    P(g, ell(41, 46, 15.5, 14.5), "fur_gray", sh=True, bbox=(25, 31, 57, 61), gloss=True, crown=0.65)
    # Signature elongated hooked dodo bill (pale yellow-cream ridge + darker hooked tip)
    bill_d = "M 32 41 C 18 40 9 47 9 58 C 10 64 15 65 18 60 C 19 56 22 54 27 55 C 31 56 33 55 34 52 Z"
    P(g, bill_d, RAMP_DODO_BILL, sh=True, bbox=(9, 40, 34, 65), gloss=True, crown=0.62)
    P(g, "M 18 43 C 11 45 8 52 9 59 C 11 64 15 64 18 60 C 17 55 18 51 20 48 Z", "brown", sh=False, bbox=(8, 43, 21, 64), gloss=False, clip=bill_d)
    # Tiny dodo wing
    P(g, Shape().fill(ell(72, 78, 17, 10.5)).tf(R(-24, 72, 78)), "wood", sh=True, bbox=(54, 64, 90, 92), gloss=True)
    eye_s(g, 42, 43, 3.2)


@sym("1f985", "eagle: a brown eagle in left-facing side view perched, with a crisp white head, strong yellow hooked beak, tucked stern brow, broad folded wings and yellow talons")
def _(g):
    for x in (52, 70):
        L(g, f"M {x} 95 L {x - 2} 109", 5.2, "yellow", sh=False, flat=False)
        for d in (f"M {x - 2} 109 Q {x - 8} 109.5 {x - 9} 115", f"M {x - 2} 109 Q {x - 2.5} 113 {x - 3} 116", f"M {x - 2} 109 Q {x + 3} 110 {x + 4} 115"):
            L(g, d, 3.0, "gold", sh=False, flat=True)
        for tx, ty in ((x - 9, 115), (x - 3, 116), (x + 4, 115)):
            I(g, Shape().disc(tx, ty, 1.3), "#3B1A2E")
    P(g, "M 76 80 L 110 104 C 111 108 106 112 100 111 L 88 112 C 80 113 74 110 70 102 L 66 88 Z", "brown", sh=True, bbox=(66, 80, 112, 113), gloss=False)
    P(g, ell(64, 72, 29, 31), "brown", bbox=(35, 41, 93, 103), gloss=True, crown=0.6)
    P(g, "M 54 54 C 72 44 96 56 106 78 C 110 86 113 94 108 96 C 102 97 96 92 94 88 C 96 94 94 98 88 97 C 82 96 76 90 74 86 C 72 92 66 93 60 88 C 50 80 46 64 54 54 Z", "brown", sh=True, bbox=(48, 46, 114, 98), gloss=True, crown=0.5)
    P(g, "M 56 56 C 70 50 88 58 96 74 C 84 78 68 78 58 72 C 52 68 52 60 56 56 Z", "wood", sh=False, bbox=(52, 50, 96, 78), gloss=True, crown=0.6)
    for d in ("M 74 68 Q 90 76 104 90", "M 66 74 Q 80 82 90 93", "M 60 78 Q 70 84 76 90"):
        I(g, d, "#3B1A2E", w=2.0, op=0.45)
    # Light-mode-safe white_fur + hem on bald eagle head so top/right contour pops on #FFFFFF!
    head_d = "M 25 46 C 24 28 36 20 46 21 C 58 22 64 34 62 48 C 56 56 50 52 44 58 C 38 52 30 56 25 46 Z"
    P(g, head_d, "white_fur", hem=True, sh=True, bbox=(24, 20, 64, 58), gloss=True, crown=0.6)
    P(g, "M 29 36 C 14 35 10 49 18 59 C 22 59 24 53 23 48 C 22 44 27 43 32 45 Z", "yellow", sh=True, bbox=(10, 35, 32, 59), gloss=True)
    I(g, Shape().disc(37, 39, 4.0), "#FFE03D")
    I(g, Shape().disc(36.5, 39.2, 2.5), "#26111F")
    I(g, Shape().disc(35.3, 38.0, 1.15), "#FFFFFF")
    # Furrowed stern brow cleanly tucked INSIDE the head contour (zero overhang at x=28!)
    I(g, "M 30 34.5 Q 37 35.5 44 37.5", "#3B1A2E", w=2.8, clip=head_d)


@sym("1f986", "duck: a mallard in left-facing side view sitting in rippling water that covers the bottom of its body, with a glossy green head, curved white collar, yellow bill, brown chest and curled tail")
def _(g):
    # Raised slightly for better vertical canvas balance
    body_d = ell(70, 74, 40, 23.5)
    P(g, body_d, "fur_gray", bbox=(30, 50, 110, 98), gloss=True)
    # Curled dark tail with soft dark-mode rim highlight
    P(g, "M 103 68 C 115 60 117 50 109 46 C 111 56 105 60 99 64 Z", "fur_dark", sh=True, bbox=(99, 46, 117, 68))
    P(g, ell(52, 76, 24, 15), "brown", sh=False, clip=body_d, flat=True)
    P(g, "M 32 48 C 32 60 29 66 31 74 L 56 74 C 60 70 62 66 64 64 C 56 60 51 56 50 48 Z", "brown", sh=False, flat=True, bbox=(28, 61, 76, 91))
    P(g, Shape().fill(ell(76, 70, 24, 12)).tf(R(-18, 76, 70)), "storm", sh=True, bbox=(52, 56, 100, 84), gloss=True)
    # Glossy emerald head + curved neck with clipped curved white collar band
    neck_d = "M 31 46 C 31.6 51 31 55 30.4 58.4 Q 41 64 52 58.4 C 51.4 54 50.6 51 51 46 Z"
    P(g, Shape().fill(circ(40, 41, 15.5)).fill(neck_d), "green", sh=True, bbox=(24, 25, 56, 70), gloss=True, crown=0.7)
    I(g, "M 28 57 Q 41 62.4 54 57", "#FAF9FF", w=4.6, clip=neck_d)
    P(g, ell(25, 45, 12.5, 5.2), "yellow", sh=True, bbox=(12, 39, 38, 51), gloss=True)
    eye_s(g, 38, 38, 3.1)
    rim_all(g, op=0.4, k=(2.2, 2.6), color="#C6CEFF")
    float_on(g, 85)


@sym("1f9a2", "swan: a graceful white swan in left-facing side view with a clean S-curved neck, black facial lore, orange bill, layered raised wings and wavy blue water")
def _(g):
    # Clean continuous S-curved neck flowing directly into base of head (42, 24) — ZERO dangling hook behind head!
    neck_pts = [(48, 76), (38, 66), (33, 50), (35, 34), (43, 24)]
    neck_d = _taper_curve(neck_pts, 15.5, 10.5)
    body_d = "M 43 80 C 43 62 78 53 106 58 C 119 61 117 79 104 89 C 90 99 56 100 47 90 C 44 87 43 84 43 80 Z"
    # Unified head + S-neck + body in light-mode-safe white_fur + hem (reads crisply on #FFFFFF!)
    swan_sh = Shape().fill(body_d).fill(neck_d).fill(circ(42, 24, 10.5))
    P(g, swan_sh, "white_fur", hem=True, sh=True, bbox=(28, 13, 118, 99), gloss=True, crown=0.58)
    # Iconic black facial lore connecting eye to orange bill
    P(g, rpoly([(35, 22), (20, 28), (35, 30)], 2), "orange", sh=True, bbox=(20, 21, 36, 31))
    I(g, "M 39 24 L 32 25", "#26111F", w=3.2)
    I(g, Shape().disc(39, 23.5, 2.2), "#26111F")
    I(g, Shape().disc(38.4, 22.8, 0.8), "#FFFFFF")
    # Gracefully layered raised swan wing feathers (replacing flat bandage strip!)
    P(g, "M 64 76 C 68 44 92 38 108 54 C 98 58 88 66 78 78 Z", RAMP_WING_SHADOW, hem=True, sh=True, bbox=(64, 38, 108, 78), gloss=False)
    P(g, "M 58 80 C 66 52 88 48 104 62 C 94 68 82 76 66 84 Z", "white_fur", hem=True, sh=True, bbox=(58, 48, 104, 84), gloss=True, crown=0.55)
    P(g, "M 56 84 C 66 64 86 60 100 72 C 88 80 74 86 58 88 Z", "white_fur", hem=True, sh=True, bbox=(56, 60, 100, 88), gloss=False)
    # Sleek wavy water ripple
    water_d = (
        "M 14 96 Q 28 91 42 96 Q 56 101 70 95 Q 84 90 98 96 Q 108 99 114 96 "
        "C 116 105 106 111 92 111 H 36 C 22 111 12 105 14 96 Z"
    )
    P(g, water_d, "blue", sh=False, bbox=(12, 91, 116, 111), gloss=False, crown=0.35)
    for x in (26, 62, 92):
        I(g, f"M {x} 103 q 6 -3.5 12 0", "#E6FCFF", w=2.0, op=0.75)


@sym("1fabf", "goose: a white goose in left-facing side view with a unified curved neck, orange bill, and a tapered feathered slate wing, swimming in rippling water that covers the bottom of its body")
def _(g):
    # Unified head + gracefully curved neck + plump torso + upturned tail in light-mode-safe white_fur + hem!
    goose_sh = Shape().fill("M 34 10 C 41 10 45.4 15 45 22 C 44.6 27 43.6 30 44.4 36 C 46 46 51 56.5 57 63.6 C 70 57.6 90 57.6 103 61.8 C 108 61.4 113 57 117.4 56.2 "
                            "C 120.4 55.8 121.4 58.4 120.8 61 C 119.6 67.4 118.6 73 117 79 C 115.6 88.4 108 96 96 100 L 52 100 C 42 96.4 37 89.4 37 80 "
                            "C 37 75.6 38.2 72 40.4 69 C 34.6 58.6 30 47.4 28.4 36 C 27.9 32.6 27.8 31 26.4 29 C 23.9 26.4 22.8 23.6 23 20.6 C 23.4 14.6 28 10 34 10 Z")
    P(g, goose_sh, "white_fur", hem=True, sh=True, bbox=(22, 10, 120, 102), gloss=True, crown=0.56)
    # Orange bill with goose knob
    P(g, rpoly([(25, 19), (10, 25), (25, 28)], 2), "orange", sh=True, bbox=(10, 18, 26, 29))
    I(g, Shape().disc(32, 18.5, 2.3), "#26111F")
    I(g, Shape().disc(31.3, 17.8, 0.8), "#FFFFFF")
    # Tapered feathered slate-grey wing with soft internal contact shadow (not a blurry plain oval!)
    wing_d = "M 52 78 C 56 62 82 58 102 68 C 106 72 102 79 94 82 C 82 86 64 88 52 78 Z"
    P(g, wing_d, "fur_gray", sh=True, bbox=(52, 58, 106, 88), gloss=True, crown=0.6)
    I(g, "M 68 72 Q 84 72 98 73 M 64 78 Q 78 78 92 78", "#5E6B94", w=1.6, op=0.45, clip=wing_d)
    float_on(g, 90)


@sym("1f9a9", "flamingo: a bright pink flamingo in left-facing side view standing on one webbed leg with a tucked bent leg, clean S-curved neck and pale-to-black bent bill")
def _(g):
    # Standing leg with webbed flamingo foot at bottom (y=116)
    L(g, "M 75 84 V 115", 4.4, "rose", sh=False, flat=True)
    P(g, rpoly([(75, 114), (66, 118), (82, 118)], 2), "rose", sh=False, bbox=(66, 114, 82, 118))
    # Clearly articulated bent/tucked leg with visible knee joint & drooping webbed foot
    L(g, "M 65 86 L 56 101 L 70 97", 4.0, "rose", sh=False, flat=True)
    P(g, rpoly([(70, 97), (76, 94), (74, 102)], 1.6), "rose", sh=False, bbox=(69, 94, 77, 103))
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
    beak_d = "M 39 17 C 26 16 21 23 26 30 C 30 32 33 27 35 24 Z"
    P(g, beak_d, "white_fur", sh=True, bbox=(21, 16, 39, 32), gloss=False)
    P(g, "M 31 17 C 23 18 21 24 26 30 C 30 32 32 27 33 24 Z", "fur_dark", sh=False, bbox=(21, 17, 33, 32), gloss=False, clip=beak_d)
    I(g, Shape().disc(43, 18, 2.1), "#26111F")
    I(g, Shape().disc(42.4, 17.4, 0.7), "#FFFFFF")
    # Layered rose wing & dark-mode-safe tail tip
    P(g, Shape().fill(ell(80, 76, 24, 12)).tf(R(-14, 80, 76)), "rose", sh=True, bbox=(56, 62, 104, 90), gloss=True)
    P(g, rpoly([(102, 68), (118, 63), (111, 80)], 3), "fur_dark", sh=False, bbox=(102, 63, 118, 80))
    rim_all(g, op=0.45, k=(2.2, 2.6), color="#D0C6FF")


@sym("1f99a", "peacock: a peacock with a lush emerald feather fan dotted with gold-and-blue eye spots, graceful curved blue neck, golden crest, rounded torso with folded wings and 3-toed feet")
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


@sym("1f989", "owl: a front-facing brown owl with integrated pointed ear tufts, big yellow glossy eyes, orange beak, speckled cream chest, tucked wings and 3-toed talons")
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
    for x, y in ((54, 80), (64, 76), (74, 80), (58, 92), (70, 92), (64, 101)):
        I(g, f"M {x} {y} q 2 4 0 7.5", "#A8582E", w=2.3, op=0.8)
    # Tapered wings tucked cleanly BELOW eye discs along torso sides (y=66..106)
    P(g, "M 22 68 C 16 80 20 98 34 105 C 34 92 32 78 28 68 Z", "wood", sh=True, bbox=(16, 68, 35, 106), gloss=True)
    P(g, "M 106 68 C 112 80 108 98 94 105 C 94 92 96 78 100 68 Z", "wood", sh=True, bbox=(93, 68, 112, 106), gloss=True)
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
    P(g, circ(64, 44, 28), "yellow", bbox=(36, 16, 92, 72), gloss=True, crown=0.7)
    P(g, rpoly([(58, 46), (70, 46), (64, 56)], 2), "orange", sh=True)
    eyes(g, 40, 11, 4.4)
    blush(g, 44, 54, 5, 3.4)
    blush(g, 84, 54, 5, 3.4)
    L(g, "M 52 18 Q 56 10 62 14 M 64 14 Q 68 8 74 14", 3, "yellow", sh=False, flat=True)
    # Soft warm interior shadow across lower chick chest right above broken shell rim
    soft(g, ell(64, 68, 26, 6), "#B57840", 0.35, 2.0)
    # Light-mode-safe white_fur cracked eggshell with crisp hem so jagged teeth read on #FFFFFF down to 16px!
    shell_d = "M 18 72 L 30 60 L 40 74 L 52 58 L 64 74 L 76 58 L 88 74 L 98 60 L 110 72 C 112 100 92 118 64 118 C 36 118 16 100 18 72 Z"
    P(g, shell_d, "white_fur", hem=True, sh=True, bbox=(16, 58, 112, 118), gloss=True, crown=0.55)
    I(g, "M 77 76 L 73 88 L 81 96 L 77 106", "#7E8DC2", w=2.4, op=0.85)


@sym("1f424", "baby chick: a round fluffy yellow chick in left-facing side view with a small orange beak, a tuft on its head, a small wing and thin orange legs")
def _(g):
    ground(g, 66, 34, 114)
    feet(g, 66, 94, "orange", 4)
    P(g, circ(68, 66, 36), "yellow", bbox=(32, 30, 104, 102), gloss=True, crown=0.7)
    P(g, rpoly([(34, 62), (18, 68), (34, 74)], 2.4), "orange", sh=True)
    eye_s(g, 46, 56, 4)
    blush(g, 48, 72, 6, 4)
    L(g, "M 60 32 Q 58 22 66 24 M 68 32 Q 70 20 78 26", 3.4, "yellow", sh=False, flat=True)
    P(g, Shape().fill(ell(78, 74, 14, 9)).tf(R(-24, 78, 74)), "gold", sh=True, gloss=True)


@sym("1f425", "front-facing baby chick: a round fluffy yellow chick seen from the front with two glossy eyes, a small orange beak, rosy cheeks, tiny wings and orange feet")
def _(g):
    ground(g, 64, 36, 114)
    for dx in (-12, 12):
        L(g, f"M {64 + dx} 100 V 110 M {64 + dx - 5} 112 H {64 + dx + 5}", 4, "orange", sh=False, flat=True)
    for s in (-1, 1):
        P(g, Shape().fill(ell(64 + s * 38, 70, 10, 18)).tf(R(s * 24, 64 + s * 38, 70)), "gold", sh=True, gloss=True)
    P(g, circ(64, 64, 40), "yellow", bbox=(24, 24, 104, 104), gloss=True, crown=0.7)
    eyes(g, 58, 15, 6.4)
    P(g, rpoly([(54, 72), (74, 72), (64, 82)], 3), "orange", sh=True)
    blush(g, 36, 76, 7, 4.4)
    blush(g, 92, 76, 7, 4.4)
    L(g, "M 58 26 Q 54 14 64 18 M 66 26 Q 68 12 78 18", 3.4, "yellow", sh=False, flat=True)


@sym("1f54a", "dove: a white dove in flight in left-facing view with crisp cool-shaded wings and unified body, orange beak, trailing orange legs and sharp green olive twig")
def _(g):
    # Sharp crisp green olive branch & leaves (no excessive blur!)
    L(g, "M 29 63 Q 19 60 10 52", 2.8, "green", sh=False, flat=True)
    for x0, y0, x1, y1 in ((22, 60, 14, 48), (19, 59, 10, 67), (14, 55, 8, 46)):
        d_ = f"M {x0} {y0} Q {(x0 + x1) / 2 - 3} {(y0 + y1) / 2 - 3} {x1} {y1} Q {(x0 + x1) / 2 + 3} {(y0 + y1) / 2 + 3} {x0} {y0} Z"
        P(g, d_, "leaf", sh=False, bbox=(8, 45, 24, 68), gloss=False)
    # Legs trail back in flight; rooted inside the torso so the body hides their tops
    for x0, y0, x1, y1 in ((74, 80, 90, 98), (55, 75, 73, 96)):
        L(g, f"M {x0} {y0} L {x1} {y1}", 4.2, "orange", sh=True, flat=True)
        L(g, f"M {x1} {y1} L {x1 - 0.5} {y1 + 7} M {x1} {y1} L {x1 + 5.5} {y1 + 5.5} M {x1} {y1} L {x1 + 7} {y1 + 0.5}", 3.4, "orange", sh=False, flat=True)
    # Far wing in deeper cool shadow white_fur
    P(g, "M 64 64 C 50 48 54 26 74 18 C 74 36 78 48 82 60 Z", RAMP_WING_SHADOW, hem=True, sh=True, bbox=(50, 18, 84, 64), gloss=False)
    # Unified head + neck + chest + flying torso + fanned tail in white_fur + hem (ZERO neck seam, crisp on #FFFFFF!)
    dove_body = (
        Shape()
        .fill(circ(42, 61, 12.5))
        .fill("M 42 54 C 54 52 72 56 88 62 C 108 70 119 85 117 98 C 96 89 76 89 58 83 C 46 78 38 72 42 54 Z")
    )
    P(g, dove_body, "white_fur", hem=True, sh=True, bbox=(29, 48, 118, 99), gloss=True, crown=0.55)
    # Raised front wing in crisp white_fur + hem
    P(g, "M 66 64 C 60 36 74 14 108 12 C 102 30 96 46 84 62 Z", "white_fur", hem=True, sh=True, bbox=(60, 12, 108, 64), gloss=True, crown=0.58)
    P(g, rpoly([(32, 61), (22, 59), (32, 67)], 1.5), "orange", sh=False, flat=True)
    eye_s(g, 40, 58, 2.8)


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


@sym("1fabd", "wing: a lush asymmetric outstretched pearl-white angel wing with three softly overlapping scalloped tiers of plump flight feathers")
def _(g):
    # Cohesive overlapping angel wing — ZERO splayed gaps between feathers!
    # Tier 1 (Back / longest overlapping primary flight feathers fanning gracefully from upper-left arch)
    tier1 = Shape()
    for rot, cx_, cy_, rx, ry in (
        (-8, 76, 30, 38, 12.5),
        (4, 78, 46, 36, 12.5),
        (16, 74, 62, 34, 12.0),
        (28, 66, 76, 31, 11.5),
        (42, 56, 88, 27, 11.0),
        (58, 44, 96, 22, 10.0),
    ):
        tier1 = tier1 + Shape().fill(ell(cx_, cy_, rx, ry)).tf(R(rot, cx_, cy_))
    tier1 = tier1 + Shape().fill("M 18 76 C 14 44 30 18 68 18 L 80 48 L 42 98 C 28 96 20 88 18 76 Z")
    P(g, tier1, RAMP_WING_SHADOW, hem=True, sh=True, bbox=(14, 16, 118, 114), gloss=False, crown=0.55)
    # Soft feather-separation lines between primary tips
    for d in ("M 66 36 Q 86 36 106 38", "M 64 50 Q 84 54 102 58", "M 58 64 Q 76 70 90 78", "M 48 76 Q 62 84 74 94"):
        I(g, d, "#8596CC", w=1.8, op=0.55)

    # Tier 2 (Middle overlapping secondary flight feathers layered smoothly over primary roots)
    tier2 = Shape()
    for rot, cx_, cy_, rx, ry in (
        (-6, 62, 34, 28, 11.5),
        (8, 60, 48, 26, 11.5),
        (22, 54, 62, 24, 11.0),
        (38, 46, 74, 21, 10.5),
        (54, 36, 82, 18, 9.5),
    ):
        tier2 = tier2 + Shape().fill(ell(cx_, cy_, rx, ry)).tf(R(rot, cx_, cy_))
    tier2 = tier2 + Shape().fill("M 16 72 C 12 42 28 18 62 18 L 68 46 L 34 86 C 22 84 18 80 16 72 Z")
    P(g, tier2, "white_fur", hem=True, sh=True, bbox=(12, 16, 94, 98), gloss=True, crown=0.56)
    for d in ("M 48 40 Q 64 41 80 44", "M 44 54 Q 58 56 72 62", "M 38 66 Q 50 70 60 76"):
        I(g, d, "#94A4D6", w=1.6, op=0.48)

    # Tier 3 (Front plump curved wing shoulder & upper covert feathers)
    tier3 = (
        Shape()
        .fill("M 15 66 C 12 38 28 18 58 18 C 68 18 76 23 78 30 C 66 35 54 44 42 58 C 32 68 20 74 15 66 Z")
        .fill(ell(52, 34, 18, 9.5)).tf(R(-8, 52, 34))
        + Shape().fill(ell(44, 46, 16, 9.0)).tf(R(10, 44, 46))
        + Shape().fill(ell(34, 58, 14, 8.5)).tf(R(26, 34, 58))
    )
    P(g, tier3, "white_fur", hem=True, sh=True, bbox=(12, 16, 80, 76), gloss=True, crown=0.62)


@sym("1f426-200d-1f525", "phoenix: a soaring fiery bird in left-facing side view with swept-back flame crest plumes, layered flame-tipped wings and flowing tail streamers")
def _(g):
    # Tighter warm glow inside safe zone
    glow(g, 64, 64, 48, "#FF832B", 0.32)
    # Graceful flowing flame tail streamers (strictly inside x<=118, y<=116!)
    P(g, "M 64 82 C 84 96 102 104 116 112 C 98 112 80 104 60 92 Z", "flame", sh=False, bbox=(60, 82, 116, 112), gloss=False)
    P(g, "M 66 76 C 88 80 104 88 116 78 C 108 94 92 100 62 90 Z", "fire", sh=False, bbox=(62, 76, 116, 100), gloss=False)
    P(g, "M 68 86 C 86 92 98 102 102 114 C 86 108 74 98 60 92 Z", "yellow", sh=False, bbox=(60, 86, 102, 114), gloss=False)
    # Far back flame wing with feathered flame tips
    P(g, "M 52 60 C 44 38 56 20 76 14 C 74 24 72 30 80 26 C 78 38 74 50 66 64 Z", "fire", sh=True, bbox=(44, 14, 82, 64), gloss=False)
    # Swept-back tapered flame crest plumes streaming up-right behind head (ZERO insect antennae!)
    P(g, "M 32 44 C 38 30 50 22 60 18 C 54 28 50 36 42 48 Z", "flame", sh=False, bbox=(32, 18, 60, 48), gloss=False)
    P(g, "M 36 46 C 44 34 56 30 66 28 C 58 36 52 42 44 50 Z", "yellow", sh=False, bbox=(36, 28, 66, 50), gloss=False)
    # Streamlined soaring angled torso unified cleanly with neck & head
    phoenix_body = (
        Shape()
        .fill(circ(35, 52, 13))
        .fill("M 30 58 C 36 48 56 54 78 68 C 88 75 90 86 78 92 C 60 96 40 84 30 58 Z")
    )
    P(g, phoenix_body, "orange", sh=True, bbox=(22, 39, 90, 96), gloss=True, crown=0.68)
    # Golden head/chest blaze
    P(g, circ(35, 52, 11.5), "yellow", sh=False, bbox=(23, 40, 47, 64), gloss=True)
    # Front soaring flame-scalloped wing with distinct primary flame feathers
    wing_f = (
        "M 52 66 C 52 34 78 14 110 14 "
        "C 104 24 98 28 108 32 C 100 40 94 44 104 48 "
        "C 94 56 84 64 70 74 C 60 76 52 72 52 66 Z"
    )
    P(g, wing_f, "flame", sh=True, bbox=(52, 14, 110, 76), gloss=True, crown=0.65)
    P(g, "M 56 66 C 60 44 76 30 96 28 C 88 42 80 56 66 70 Z", "yellow", sh=False, bbox=(56, 28, 96, 70), gloss=False, clip=wing_f)
    # Sharp golden beak & sparkling eye
    P(g, rpoly([(25, 50), (11, 54), (25, 59)], 1.6), "gold", sh=True, bbox=(11, 50, 26, 60))
    eye_s(g, 31, 49, 3.0)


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
    P(g, beak, "orange", sh=True, bbox=(53, 44, 75, 62), gloss=False, crown=0.8)
    I(g, "M 55 51.6 Q 64 55.6 73 51.6", "#B82E42", w=1.9, op=0.6, clip=beak)
    rim_all(g, op=0.4, k=(2.2, 2.6), color="#C6CEFF")
