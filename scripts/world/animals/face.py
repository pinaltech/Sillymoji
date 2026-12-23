"""Mammal faces (27)."""
from animals.kit import *
from animals.kit import _tok
from reg import sym


@sym("1f435", "monkey face: a brown round head with round brown ears with pink inners, a sand heart-shaped face mask, glossy eyes, two nostril dots and a smile")
def _(g):
    for s in (-1, 1):
        ear_rd(g, 64 + s * 46, 66, 14, "brown", "skin")
    head(g, "brown")
    P(g, Shape().disc(50, 62, 18).disc(78, 62, 18).fill(ell(64, 84, 28, 24)), "sand", sh=False, bbox=(32, 44, 96, 108), crown=0.5)
    eyes(g, 62, 14, 6.4)
    I(g, Shape().disc(59, 80, 2) + Shape().disc(69, 80, 2), INKC, op=0.8)
    I(g, arc(64, 86, 14, 25, 155), INKC, w=3)


@sym("1f436", "dog face: a tan round head with floppy brown ears folding down from the crown over both sides, a cream muzzle with a big plum nose, happy curved smile and tongue, and glossy eyes")
def _(g):
    head(g, "fur_tan", rx=44)
    # the ears root on the crown line and fold down over the head, so no free ear top stands off the skull
    for s in (-1, 1):
        ear_d = Shape().fill("M 47 31.5 C 37 30 23 32 16 44 C 8 57 4 76 10 87 C 14 95 25 94 28 85 C 31 76 29 67 33 57 C 36 49 44 44 48 38 C 50 34.5 49.5 32 47 31.5 Z").tf(S(-1, 1, 64, 0) if s > 0 else IDENT)
        bb = (7, 31, 49, 93) if s < 0 else (79, 31, 121, 93)
        P(g, ear_d, "brown", sh=True, bbox=bb, gloss=True)
    muzzle(g, 64, 86, 24, 18)
    eyes(g, 62, 18, 7)
    nose(g, 64, 78, 10, 7)
    # the open mouth hangs from the smile line, so the tongue has a cavity to come out of
    mouth = "M 53 92.4 Q 58.5 95 64 91 Q 69.5 95 75 92.4 C 74 99.5 70 102.5 64 102.5 C 58 102.5 54 99.5 53 92.4 Z"
    I(g, mouth, INKC)
    tongue = "M 57.6 99 C 57.6 95.6 60.6 94.8 64 94.8 C 67.4 94.8 70.4 95.6 70.4 99 L 70.8 102.6 C 70.8 106.8 68 109 64 109 C 60 109 57.2 106.8 57.2 102.6 Z"
    P(g, tongue, "tongue", sh=True, bbox=(57, 95, 71, 109), crown=0.4)
    I(g, ell(64, 94.6, 8, 3.2), _tok.THROAT, op=0.55, clip=tongue)
    I(g, "M 64 99 V 104", _tok.TONGUE_EDGE, w=1.6, op=0.55)
    I(g, "M 64 85 V 91 M 50 90 Q 57 97 64 91 Q 71 97 78 90", INKC, w=3.0)


@sym("1f43a", "wolf: a grey-violet canine head with pointed upright ears, angular furry cheek tufts, sweeping white lower face fur leaving a dark widow's-peak brow, a tapered muzzle with a plum nose and glossy eyes")
def _(g):
    for s in (-1, 1):
        ear_pt(g, 64 + s * 28, 36, 28, 36, s * 10, "fur_gray", "white_fur")
    # Cheek tufts and chin shared by head and mask, so no grey sliver shows outside the white fur
    jaw = ("C 119 77 114 80 109 82 C 113 86 112 90 108 94 C 97 106 80 116 64 116 C 48 116 31 106 20 94 C 16 90 15 86 19 82 C 14 80 9 77 10 74")
    hd = f"M 16 62 C 16 34 38 24 64 24 C 90 24 112 34 112 62 C 113 67 116 70 118 74 {jaw} C 12 70 15 67 16 62 Z"
    P(g, hd, "fur_gray", bbox=(10, 24, 118, 116), gloss=True, crown=0.65)
    # Continuous sweeping lower facial fur leaving a classic dark widow's-peak brow dipping between the eyes
    mask_d = f"M 10 74 C 24 64 40 60 52 68 C 58 72 62 72 64 66 C 66 72 70 72 76 68 C 88 60 104 64 118 74 {jaw} Z"
    P(g, mask_d, "white_fur", hem=True, sh=False, bbox=(10, 60, 118, 116), clip=hd, crown=0.45)
    eyes(g, 60, 19.5, 7.6)
    nose(g, 64, 83, 8.5, 6.0)
    I(g, "M 64 89 V 96 M 53 101 Q 64 108 75 101", INKC, w=2.8)


@sym("1f98a", "fox: an orange triangular-cheeked head with big pointed ears, light-mode-safe white lower cheeks and pointed chin, a small plum nose and glossy eyes")
def _(g):
    for s in (-1, 1):
        ear_pt(g, 64 + s * 31, 40, 30, 38, s * 14, "orange", "white_fur")
    hd = "M 12 56 C 14 36 36 30 64 34 C 92 30 114 36 116 56 C 110 86 90 106 64 116 C 38 106 18 86 12 56 Z"
    P(g, hd, "orange", bbox=(12, 30, 116, 116), gloss=True, crown=0.7)
    # White lower cheeks & chin shaded with light-mode-safe white_fur + hem, clipped cleanly so zero orange leaks at chin
    cheeks = "M 12 66 C 28 66 46 78 64 96 C 82 78 100 66 116 66 C 110 90 90 108 64 118 C 38 108 18 90 12 66 Z"
    P(g, cheeks, "white_fur", hem=True, sh=False, bbox=(12, 66, 116, 116), clip=hd, crown=0.45)
    eyes(g, 58, 21, 7.9)
    nose(g, 64, 99, 11.4, 8.2)


@sym("1f99d", "raccoon: a grey tufted-cheek head with pointed pale-rimmed ears, a clipped dark bandit mask with symmetrical white brow arcs, a tapered white muzzle with a dark nose and glossy eyes")
def _(g):
    for s in (-1, 1):
        ear_pt(g, 64 + s * 30, 38, 26, 30, s * 16, "white_fur", "plum", hem=True)
    hd = ("M 16 66 C 18 36 40 28 64 28 C 88 28 110 36 112 66 C 113 70 115 73 117 76 C 118 80 110 85 104 89 "
          "C 96 104 80 114 64 114 C 48 114 32 104 24 89 C 18 85 10 80 11 76 C 13 73 15 70 16 66 Z")
    P(g, hd, "fur_gray", hem=True, bbox=(12, 28, 116, 114), gloss=True, crown=0.6)
    # Clipped dark bandit eye patches + dark forehead bridge stripe (zero overhang past head edge!)
    for s in (-1, 1):
        P(g, Shape().fill(ell(64 + s * 24, 68, 22, 15)).tf(R(s * -14, 64 + s * 24, 68)),
          "plum", sh=False, flat=True, clip=hd)
    I(g, "M 64 28 V 72", "#3B1A2E", w=7.5, op=0.85, clip=hd)
    # Symmetrical white brow arcs framing the bandit mask
    for s in (-1, 1):
        I(g, f"M {64 + s * 10} 50 Q {64 + s * 24} 44 {64 + s * 38} 54", "#FAF9FF", w=5.0, op=0.92, clip=hd)
    P(g, ell(64, 92, 22, 17), "white_fur", hem=True, sh=False, bbox=(42, 75, 86, 109), crown=0.45)
    eyes(g, 67, 21, 7.6)
    nose(g, 64, 85, 7.8, 5.6)
    I(g, "M 64 91 V 96 M 56 100 Q 64 106 72 100", INKC, w=2.6)


def cat_skull():
    # ears and skull are one silhouette, the ear sides running straight into the cheeks and the brow
    skull = Shape().fill(ell(64, 72, 48, 42))
    for s in (-1, 1):
        skull.fill(rpoly([(64 + s * 47.86, 68.8), (64 + s * 43, 14), (64 + s * 8, 38), (64 + s * 10, 66)], [0.01, 6, 3, 3]))
    return skull


def cat_features(g):
    P(g, ell(64, 88, 20, 14), "cream", sh=False, flat=False)
    eyes(g, 66, 18, 8)
    nose(g, 64, 82, 6, 4.4, "rose")
    I(g, "M 64 86 V 90 M 56 94 Q 64 100 64 90 Q 64 100 72 94", INKC, w=2.4)
    whiskers(g, 64, 88, 28, 7, 14)


@sym("1f431", "cat face: an orange round head with pointed ears with pink inners, a cream muzzle, a small pink nose, long whiskers and big glossy eyes")
def _(g):
    P(g, cat_skull(), "orange", bbox=(16, 14, 112, 114), gloss=True, crown=0.7)
    for s in (-1, 1):
        P(g, rpoly([(64 + s * 40.5, 46), (64 + s * 38.5, 24), (64 + s * 20, 38)], [3, 4, 3]), "pink", sh=False, flat=True)
    cat_features(g)


@sym("1f981", "lion: a ring of dark golden-brown mane around a sandy-gold face with round ears, a cream muzzle, a plum nose and glossy eyes")
def _(g):
    sh_ = Shape()
    for i in range(14):
        a = math.radians(i * 360 / 14 - 90)
        sh_.disc(64 + 40 * math.cos(a), 66 + 38 * math.sin(a), 20)
    P(g, sh_, "brown", bbox=(4, 6, 124, 126), gloss=True, crown=0.6)
    for s in (-1, 1):
        ear_rd(g, 64 + s * 27, 41, 12.5, "gold", "orange")   # rooted behind the face, not loose in the mane
    head(g, "gold", cx=64, cy=68, rx=36, ry=36)
    muzzle(g, 64, 86, 20, 16, "cream")
    eyes(g, 64, 15, 6.4)
    nose(g, 64, 78, 8, 6)
    I(g, "M 64 84 V 90 M 54 91 Q 58.6 98 64 90 Q 69.4 98 74 91", INKC, w=2.8)


@sym("1f42f", "tiger face: an orange round head with plum stripes on the forehead and cheeks, white cheeks and muzzle, round ears and glossy eyes")
def _(g):
    for s in (-1, 1):
        ear_rd(g, 64 + s * 38, 30, 13, "orange", "pearl")
    head(g, "orange", rx=48)
    hcl = ell(64, 70, 48, 42)
    for s in (-1, 1):
        for x, y, x2, y2 in ((17, 65, 29, 67), (18, 76, 33, 76), (24, 88, 38, 84)):
            I(g, f"M {64 + s * (64 - x)} {y} L {64 + s * (64 - x2)} {y2}", "#26111F", w=5.0, clip=hcl)
    I(g, "M 64 29 V 44 M 54 31 L 58 44 M 74 31 L 70 44", "#26111F", w=5, clip=hcl)
    P(g, Shape().disc(48, 89, 15.5).disc(80, 89, 15.5).fill(ell(64, 91, 18, 15)), "white_fur", hem=True, sh=False, flat=False, clip=hcl)
    eyes(g, 62, 19, 7)
    nose(g, 64, 80, 8, 6, "rose")
    I(g, "M 64 86 V 95 M 54 96 Q 64 103 74 96", INKC, w=2.8)


@sym("1f434", "horse face: a brown equine head with tall alert pointed ears, a soft layered dark mane and swept forelock, a pale blaze, and a velvety warm-tan muzzle with angled nostrils")
def _(g):
    # Tall, alert pointed equine ears
    for s in (-1, 1):
        ear_pt(g, 64 + s * 26, 38, 22, 34, s * 14, "brown", "sand")
    # Soft flowing dark mane tucked behind sides of crown/neck (not stiff headphone bands!)
    for s in (-1, 1):
        m_d = Shape().fill("M 36 28 C 20 38 18 62 24 78 C 30 70 32 54 38 40 Z").tf(S(-1, 1, 64, 0) if s > 0 else IDENT)
        bb = (18, 28, 38, 78) if s < 0 else (90, 28, 110, 78)
        P(g, m_d, "fur_dark", sh=True, bbox=bb, gloss=False)
    P(g, "M 40 22 C 29 27 25 46 28 66 C 30 84 32 98 38 107 C 46 119 82 119 90 107 C 96 98 98 84 100 66 C 103 46 99 27 88 22 C 78 17 50 17 40 22 Z",
      "brown", bbox=(26, 18, 102, 118), gloss=True, crown=0.65)
    # Pale facial blaze
    P(g, rr(59.5, 24, 9, 54, 4.5), "white_fur", sh=False, flat=True)
    # Organic swept forelock tuft (replaces rigid inverted triangle)
    P(g, "M 48 20 C 56 14 72 14 80 20 C 76 30 70 36 62 40 C 60 32 54 28 48 20 Z",
      "fur_dark", sh=True, bbox=(48, 14, 80, 40), gloss=False, crown=0.35)
    # Velvety warm tan/sand equine muzzle (replaces bright pig-pink!)
    P(g, ell(64, 95, 24, 17), "sand", sh=False, bbox=(40, 78, 88, 112), crown=0.5)
    for s in (-1, 1):
        I(g, Shape().fill(ell(64 + s * 10, 93, 3.0, 4.8)).tf(R(s * -24, 64 + s * 10, 93)), "#54222D")
        eye(g, 64 + s * 19, 58, 5.8)
    I(g, "M 54 104.5 Q 64 108.5 74 104.5", "#54222D", w=2.4, op=0.7)


@sym("1f9ac", "bison: a shaggy dark-brown bison head with a wide fluffy wool crown, tucked ears beneath tapered curved horns, a warm-brown face with expressive eyes, dark charcoal snout and shaggy chin beard")
def _(g):
    # Tucked ears beneath horns
    for s in (-1, 1):
        ear_pt(g, 64 + s * 42, 54, 18, 18, s * 68, "brown", "wood")
    # Tapered curved warm-ivory/slate horns emerging cleanly from BEHIND the wool crown (zero blunt forehead capsules!)
    for s in (-1, 1):
        h_d = Shape().fill("M 30 42 C 12 38 8 22 18 11 C 21 15 19 26 36 32 Z").tf(S(-1, 1, 64, 0) if s > 0 else IDENT)
        bb = (8, 11, 36, 42) if s < 0 else (92, 11, 120, 42)
        P(g, h_d, "sand", hem=True, sh=True, bbox=bb, gloss=True)
    # Shaggy lower jaw & beard tuft
    P(g, "M 22 62 C 20 90 36 112 52 116 L 64 120 L 76 116 C 92 112 108 90 106 62 Z",
      "brown", sh=True, bbox=(20, 62, 108, 120), gloss=False, crown=0.35)
    # Wide, fluffy scalloped dark-brown wool crown (replaces cleft bald dome!)
    crown_sh = (Shape().disc(64, 34, 24).disc(40, 38, 20).disc(88, 38, 20)
                .disc(26, 52, 15).disc(102, 52, 15).fill(ell(64, 48, 44, 24)))
    P(g, crown_sh, "brown", sh=True, bbox=(10, 10, 118, 72), gloss=False, crown=0.35)
    # Warm brown face well inside cheek boundaries
    P(g, "M 32 62 C 32 52 96 52 96 62 C 94 86 84 106 64 108 C 44 106 34 86 32 62 Z",
      "wood", sh=False, bbox=(32, 52, 96, 108), crown=0.45)
    # Eyes cleanly inside the face (not straddling the outer cheek boundary!)
    eyes(g, 69, 19, 6.8)
    # Warm dark charcoal-brown snout
    P(g, ell(64, 94, 20, 13), "fur_dark", sh=True, bbox=(44, 81, 84, 107), gloss=False, crown=0.3)
    I(g, ell(56.5, 94, 3.0, 2.3), "#1E1129")
    I(g, ell(71.5, 94, 3.0, 2.3), "#1E1129")


@sym("1face", "moose: a warm brown moose head with broad palmate antlers, elongated outward-angled moose ears with tan inners, a smoothly rounded bulbous lower muzzle with dark comma nostrils and glossy eyes")
def _(g):
    for s in (-1, 1):
        # Broad palmate antlers safely inside x=8..120
        pts = [(20, 40), (36, 37), (49, 35), (55, 25), (48, 25), (50, 14), (42, 22), (40, 11), (34, 22), (29, 13), (25, 26), (20, 30)]
        sh_ = Shape().fill(rpoly([(64 + s * x, y) for x, y in (pts if s > 0 else pts[::-1])], 3.2))
        P(g, sh_, "wood", sh=True, gloss=True, bbox=(8, 10, 120, 42))
        # Longer outward-angled leaf-shaped moose ears with warm tan inners (not bright pink bear ears!)
        ear_pt(g, 64 + s * 25, 48, 17, 26, s * 62, "brown", "sand")
    # Smoothly rounded moose head broadening organically into a bulbous lower muzzle (ZERO flat bottom cutoff!)
    hd = ("M 38 38 C 44 28 84 28 90 38 C 93 56 90 74 92 92 C 93 108 82 117 64 117 "
          "C 46 117 35 108 36 92 C 38 74 35 56 38 38 Z")
    P(g, hd, "brown", bbox=(34, 28, 94, 118), gloss=True, crown=0.65)
    # Smoothly integrated warm dark-brown bulbous snout with recessed comma nostrils
    P(g, ell(64, 98, 24, 17), "wood", sh=False, bbox=(40, 81, 88, 115), crown=0.4)
    P(g, ell(64, 101, 21, 13), "brown", sh=False, bbox=(43, 88, 85, 114), crown=0.3)
    for s in (-1, 1):
        I(g, Shape().fill(ell(64 + s * 9.5, 99, 3.0, 4.4)).tf(R(s * -24, 64 + s * 9.5, 99)), "#26111F")
        I(g, f"M {64 + s * 7} 94 Q {64 + s * 10} 92 {64 + s * 13} 95", "#C07A3E", w=1.6, op=0.6)
    I(g, "M 54 111 Q 64 114 74 111", "#26111F", w=2.2, op=0.65)
    eyes(g, 60, 19, 5.5)


@sym("1facf", "donkey: a warm slate-grey donkey head with two long broad outward-flared leaf-shaped ears, an overlapping fuzzy dark forelock, a cream-shaded 3D muzzle with angled nostrils and glossy eyes")
def _(g):
    # Long, broad outward-flared donkey ears (richer rock/fur_gray tones for crisp #FFFFFF separation)
    for s in (-1, 1):
        ear_pt(g, 64 + s * 22, 40, 24, 48, s * 22, "rock", "sand", hem=True)
    # Sculpted donkey head (narrower through cheeks, richer warm-slate coat)
    hd = ("M 36 32 C 28 54 30 90 40 108 C 48 119 80 119 88 108 C 98 90 100 54 92 32 "
          "C 82 22 46 22 36 32 Z")
    P(g, hd, "fur_gray", hem=True, bbox=(28, 22, 100, 119), gloss=True, crown=0.6)
    # Overlapping fuzzy dark forelock in front of forehead (eliminates flat horizontal lid seam!)
    fore = Shape().disc(57, 27, 7.5).disc(64, 24, 9.0).disc(71, 27, 7.5).disc(64, 32, 6.5)
    P(g, fore, "fur_dark", sh=True, bbox=(49, 15, 79, 39), gloss=False, crown=0.3)
    # Soft 3D warm-cream muzzle with angled nostrils & gentle mouth line
    P(g, ell(64, 98, 25, 19), "cream", hem=True, sh=False, bbox=(39, 79, 89, 117), crown=0.45)
    for s in (-1, 1):
        I(g, Shape().fill(ell(64 + s * 9.5, 97, 3.0, 4.6)).tf(R(s * -22, 64 + s * 9.5, 97)), INKC)
        eye(g, 64 + s * 20, 62, 5.8)
    I(g, "M 55 109 Q 64 113 73 109", INKC, w=2.2, op=0.65)


@sym("1f993", "zebra: a pearl-white head with bold plum stripes on the cheeks and forehead, a short upright striped mane, prominent upright ears and a dark muzzle with nostrils")
def _(g):
    P(g, rr(56, 10, 16, 16, 6), "plum", sh=True, bbox=(56, 10, 72, 26))
    for s in (-1, 1):
        P(g, Shape().fill(ell(64 + s * 28, 22, 11, 16)).tf(R(s * 18, 64 + s * 28, 32)), "pearl", hem=True, sh=True, bbox=(22, 6, 106, 40), gloss=False)
        P(g, Shape().fill(ell(64 + s * 28, 23, 5.5, 10)).tf(R(s * 18, 64 + s * 28, 32)), "plum", sh=False, flat=True)
    cl = "M 34 28 C 24 52 28 90 40 108 C 50 120 78 120 88 108 C 100 90 104 52 94 28 C 82 18 46 18 34 28 Z"
    P(g, cl, "pearl", hem=True, bbox=(24, 18, 104, 120), gloss=True, crown=0.7)
    I(g, "M 64 18 V 56", "#26111F", w=6.4, clip=cl)
    for y0, y1 in ((32, 37), (45, 50)):
        I(g, f"M 24 {y0} Q 40 {y1} 54 {y0 + 2}", "#26111F", w=5.2, clip=cl)
        I(g, f"M 104 {y0} Q 88 {y1} 74 {y0 + 2}", "#26111F", w=5.2, clip=cl)
    for y0, y1 in ((79, 84), (91, 95)):
        I(g, f"M 26 {y0} Q 40 {y1} 52 {y0}", "#26111F", w=5.2, clip=cl)
        I(g, f"M 102 {y0} Q 88 {y1} 76 {y0}", "#26111F", w=5.2, clip=cl)
    P(g, ell(64, 102, 22, 15), "plum", sh=False, bbox=(42, 87, 86, 117))
    eyes(g, 64, 19, 6.0)
    I(g, Shape().disc(56, 102, 2.6) + Shape().disc(72, 102, 2.6), "#B8C2E0", op=0.7)


@sym("1f42e", "cow face: a light-mode-safe white head with a brown patch over one eye, curved warm-ochre horns, wide side ears, a big pink muzzle with two nostrils and glossy eyes")
def _(g):
    for s in (-1, 1):
        L(g, f"M {64 + s * 22} 30 Q {64 + s * 34} 18 {64 + s * 28} 10", 7.8, "wood", sh=True, flat=False)
        P(g, Shape().fill(ell(64 + s * 43, 48, 15, 9)).tf(R(s * 18, 64 + s * 43, 48)), "brown", sh=True)
    head(g, "white_fur", cy=64, rx=41, ry=38, hem=True)
    P(g, ell(42, 54, 17, 15), "brown", sh=False, clip=ell(64, 64, 41, 38), flat=True)
    P(g, ell(64, 96, 30, 21), "rose", sh=True, bbox=(34, 75, 94, 117), gloss=True)
    I(g, ell(54, 96, 4.2, 6.8), "#9C1E63")
    I(g, ell(74, 96, 4.2, 6.8), "#9C1E63")
    eyes(g, 58, 19, 6.4)


@sym("1f437", "pig face: a pink round head with two cleanly seated triangular ears, a big rounded rose snout with two oval nostrils and glossy dark eyes")
def _(g):
    for s in (-1, 1):
        # Seated inward & downward so ears overlap solidly behind the head with zero transparent gap
        ear_pt(g, 64 + s * 27, 42, 34, 34, s * 32, "pink", "rose")
    head(g, "pink", rx=48)
    P(g, ell(64, 84, 22, 17), "rose", sh=True, bbox=(42, 67, 86, 101), gloss=True)
    I(g, ell(56, 84, 4, 7), "#9C1E63")
    I(g, ell(72, 84, 4, 7), "#9C1E63")
    eyes(g, 56, 22, 7.5)
    blush(g, 28, 80, 8, 5)
    blush(g, 100, 80, 8, 5)


@sym("1f417", "boar: a dark brown bristly head with a tufted dark-brown mane crest, seated brown pointed ears, a broad snout with upturned tusks emerging organically from behind the snout and glossy eyes")
def _(g):
    # Brown pointed ears seated directly onto the upper-side head contour
    for s in (-1, 1):
        ear_pt(g, 64 + s * 33, 46, 24, 26, s * 30, "brown", "wood")
    # Tufted dark-brown bristly boar crest (no puffy purple cloud wig or pill ridge!)
    mane = "M 36 42 C 36 28 42 18 50 22 C 54 12 62 10 64 16 C 66 10 74 12 78 22 C 86 18 92 28 92 42 Z"
    P(g, mane, "plum", sh=True, bbox=(36, 10, 92, 42), gloss=False, crown=0.35)
    head(g, "brown", cy=70, rx=44, ry=39)
    # Tusks drawn BEHIND the snout so their roots emerge organically with zero flat square cutoffs!
    for s in (-1, 1):
        P(g, taper_d((64 + s * 12, 95), (64 + s * 30, 97), (64 + s * 39, 86), (64 + s * 34, 70), 8.2, 2.0),
          "cream", hem=True, sh=True, bbox=(22, 68, 106, 102), gloss=True)
    P(g, ell(64, 88, 24, 18), "wood", sh=True, bbox=(40, 70, 88, 106), gloss=True)
    I(g, ell(56, 88, 3.4, 5.8), "#26111F")
    I(g, ell(72, 88, 3.4, 5.8), "#26111F")
    eyes(g, 59, 20, 6.9)


@sym("1f43d", "pig nose: a huge pink rounded-rectangle snout face-on with two big dark-rose oval nostrils and a soft highlight")
def _(g):
    P(g, rr(14, 28, 100, 76, 36), "pink", bbox=(14, 28, 114, 104), gloss=True, crown=0.8)
    P(g, ell(40, 66, 14, 22), "rose", sh=False, flat=True)
    P(g, ell(88, 66, 14, 22), "rose", sh=False, flat=True)
    I(g, ell(40, 68, 9, 16), "#9C1143")
    I(g, ell(88, 68, 9, 16), "#9C1143")
    HL(g, "M 30 40 H 56", 4, 0.7)


@sym("1f42d", "mouse face: a grey head with two huge round ears with pink inners, a pointed pale muzzle with a pink nose and smile, whiskers and glossy eyes")
def _(g):
    for s in (-1, 1):
        ear_rd(g, 64 + s * 38, 34, 22, "fur_gray", "rose", hem=True)
    head(g, "fur_gray", rx=42, ry=40, cy=74)
    P(g, "M 44 86 C 52 72 76 72 84 86 C 78 104 50 104 44 86 Z", "white_fur", sh=False, flat=True)
    eyes(g, 66, 17, 6.4)
    P(g, circ(64, 84, 6), "rose", sh=False)
    I(g, "M 64 90 V 95 M 55 96 Q 64 102 73 96", INKC, w=2.4)
    whiskers(g, 64, 90, 22, 5.5, 13)


@sym("1f439", "hamster: a round sand-orange head with a light-mode-safe white face and puffed cheeks, tiny round ears, a pink nose and big glossy eyes")
def _(g):
    for s in (-1, 1):
        ear_rd(g, 64 + s * 34, 30, 11, "sand", "rose")
    head(g, "fur_tan", rx=50, ry=42, cy=72)
    P(g, Shape().disc(40, 88, 19).disc(88, 88, 19).fill(ell(64, 84, 28, 27)), "white_fur", hem=True, sh=False, bbox=(20, 56, 108, 112), crown=0.45)
    eyes(g, 64, 18, 7.2)
    nose(g, 64, 76, 5.5, 4, "rose")
    I(g, "M 64 80 V 86 M 56 90 Q 64 96 64 86 Q 64 96 72 90", INKC, w=2.4)
    blush(g, 34, 78, 7, 4.4)
    blush(g, 94, 78, 7, 4.4)


@sym("1f430", "rabbit face: a light-mode-safe white head with two tall upright ears with pink inners, a pink nose, a split mouth with clearly framed buck teeth, whiskers and glossy eyes")
def _(g):
    for s in (-1, 1):
        P(g, Shape().fill(ell(64 + s * 20, 28, 12, 28)).tf(R(s * 8, 64 + s * 20, 52)), "white_fur", hem=True, sh=True, bbox=(28, 0, 100, 56))
        P(g, Shape().fill(ell(64 + s * 20, 28, 6, 22)).tf(R(s * 8, 64 + s * 20, 52)), "pink", sh=False, flat=True)
    head(g, "white_fur", cy=80, rx=44, ry=36, hem=True)
    eyes(g, 76, 17, 7)
    nose(g, 64, 88, 5.5, 4, "pink")
    # Dark mouth backing behind the two buck teeth so they read crisply at 48px-128px
    I(g, ell(64, 103, 9.5, 6.2), "#6E2E4E", op=0.85)
    P(g, Shape().fill(rr(58.5, 98, 5.2, 8.5, 1.8)).fill(rr(64.5, 98, 5.2, 8.5, 1.8)), "pearl", sh=False, hem=True)
    I(g, "M 64 92 V 96 M 54 98 Q 64 104 64 96 Q 64 104 74 98", INKC, w=2.4)
    whiskers(g, 64, 94, 24, 5.5, 14)


@sym("1f43b", "bear face: a brown round head with round ears with tan inners, a cream muzzle with a big plum nose and a smile, and glossy eyes")
def _(g):
    for s in (-1, 1):
        ear_rd(g, 64 + s * 36, 30, 16, "brown", "sand")
    head(g, "brown", rx=48)
    muzzle(g, 64, 86, 22, 17)
    eyes(g, 61, 19, 7.4)
    nose(g, 64, 80, 9, 6.5)
    I(g, "M 64 86 V 92", INKC, w=3)
    I(g, "M 54 94 Q 64 104 74 94", INKC, w=3)


@sym("1f43b-200d-2744", "polar bear: a light-mode-safe white round head with cool periwinkle hem, round ears, a pale cream muzzle with a plum nose and smile, glossy eyes")
def _(g):
    for s in (-1, 1):
        ear_rd(g, 64 + s * 36, 30, 16, "white_fur", "rose", hem=True)
    head(g, "white_fur", rx=48, hem=True)
    muzzle(g, 64, 86, 22, 17, "cream")
    eyes(g, 61, 19, 7.4)
    nose(g, 64, 80, 9, 6.5)
    I(g, "M 64 86 V 92 M 54 94 Q 64 104 74 94", INKC, w=3)


@sym("1f428", "koala: a grey round head with two huge fluffy round ears with white inner fur, a big plum oval nose, small glossy eyes and a tiny smile")
def _(g):
    for s in (-1, 1):
        bb = (6, 22, 46, 62) if s < 0 else (82, 22, 122, 62)
        P(g, circ(64 + s * 38, 42, 20), "fur_gray", hem=True, sh=True, bbox=bb, gloss=False)
        P(g, circ(64 + s * 38, 44, 11.5), "white_fur", sh=False, flat=True)
    head(g, "fur_gray", rx=42, ry=40, cy=72)
    eyes(g, 63, 20, 6.7)
    P(g, ell(64, 78, 10.5, 14), "plum", sh=False, bbox=(53, 64, 75, 92), crown=0.6)
    I(g, Shape().fill(ell(60, 72, 3.2, 4.6)), "#FFFFFF", op=0.5)
    I(g, "M 52 96 Q 64 104 76 96", INKC, w=2.8)


@sym("1f43c", "panda face: a light-mode-safe white round head with dark rim-lit round ears, tilted eye patches around glossy eyes, a dark nose and a smile")
def _(g):
    for s in (-1, 1):
        cx = 64 + s * 38
        P(g, circ(cx, 30, 15), "plum", sh=True, bbox=(cx - 15, 15, cx + 15, 45), gloss=True, crown=0.45)
        dark_rim(g, circ(cx, 30, 15), op=0.55)
    head(g, "white_fur", rx=48, hem=True)
    for s in (-1, 1):
        P(g, Shape().fill(ell(64 + s * 20, 64, 11, 15)).tf(R(s * 28, 64 + s * 20, 64)), "plum", sh=False, flat=True)
    eyes(g, 64, 20, 5.2)
    nose(g, 64, 82, 8, 6)
    I(g, "M 64 88 V 94 M 54 96 Q 64 106 74 96", INKC, w=3)
    blush(g, 32, 86, 7, 4.4)
    blush(g, 96, 86, 7, 4.4)
