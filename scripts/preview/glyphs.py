"""Emoji 19.0 (UTC #189, L2/26-237) - the four new characters drawn with the scripts/world part-stack kit.

ORNATE BOTTLE U+1FA7F, ORCHID U+1FACB, VULTURE U+1FACA, INUKSHUK U+1F6DA.  Rules: Spec 03 (315 deg rig),
04 (palette), 06 (group directives), 12 (renderer rules), 20-24 (part stack / camera simplification).
"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "world"))
import reg
for _l in open(os.path.join(HERE, "worklist.txt")):
    _p = _l.rstrip("\n").split("\t")
    reg.WORK[_p[0]] = dict(name=_p[1], group=_p[2], sub=_p[3])
from animals.kit import *          # noqa: E402  (objlib kit + animals helpers)
from food.drink import glass    # noqa: E402
from reg import sym          # noqa: E402

RAMPS["orchid"] = dict(highlight="#FFF4FC", core="#F7BDEF", falloff="#D872D0", deep="#A02E9A", bounce="#E87DFF")
RAMPS["magenta"] = dict(highlight="#FFB0E0", core="#EE3FA4", falloff="#B01C74", deep="#5E0E4A", bounce="#FF6BD0")
RAMPS["baldskin"] = dict(highlight="#FFC9BE", core="#F58F90", falloff="#CC5C74", deep="#8A3050", bounce="#FF8FA8")
RAMPS["plume"] = dict(highlight="#8C7AA8", core="#5A4678", falloff="#3A2A55", deep="#1E1129", bounce="#7A4E94")
RAMPS["plumel"] = dict(highlight="#B49CC8", core="#7C6498", falloff="#54407A", deep="#2E1E3D", bounce="#9A6EC0")
RAMPS["granite"] = dict(highlight="#F1EDFA", core="#C9C1E0", falloff="#9187B6", deep="#5A4E80", bounce="#A592D8")
RAMPS["granite2"] = dict(highlight="#E7E3F6", core="#B4BADC", falloff="#7F88B8", deep="#4C5382", bounce="#8FA0E8")
RAMPS["elixir"] = dict(highlight="#D9B8FF", core="#9A5CF0", falloff="#6A34C8", deep="#3E1A86", bounce="#E07DFF")
RAMPS["ruby"] = dict(highlight="#FFB0B8", core="#F0304E", falloff="#B0124A", deep="#6E0A3A", bounce="#FF78A8")


# ------------------------------------------------------------------ Food & Drink: ORNATE BOTTLE
@sym("1fa7f", "ornate bottle: an upright round-bellied glass apothecary bottle with a wooden cork in a golden lip, a narrow neck with a golden scalloped collar, filled with violet elixir and decorated with golden filigree scrolls around a faceted ruby")
def _(g):
    body = ("M 54 26 L 74 26 L 74 48 C 94 54 103 70 102 87 C 101 108 84 122 64 122 "
            "C 44 122 27 108 26 87 C 25 70 34 54 54 48 Z")
    bb = (25, 26, 103, 122)
    P(g, "M 52 6 L 76 6 L 74 26 L 54 26 Z", "wood", sh=True, bbox=(52, 6, 76, 26), r=3, gloss=True, crown=0.7)
    P(g, body, "glass", sh=True, hem=True, bbox=bb, crown=0.4, gloss=False)
    P(g, rr(14, 70, 100, 58, 0), "elixir", sh=False, bbox=(26, 64, 102, 122), clip=body, crown=0.6)
    I(g, ell(64, 70, 36.5, 4.2), "#D9B8FF", clip=body)
    for x, y, r_ in ((44, 77, 1.8), (83, 77.5, 2.2), (77, 113, 1.6)):
        I(g, Shape().disc(x, y, r_), "#E9D6FF", op=0.75)
    for s in (-1, 1):
        scroll = (Shape()
                  .stroke(f"M {64 + s * 12} 90 C {64 + s * 17} 79 {64 + s * 32} 80 {64 + s * 31.5} 91 C {64 + s * 31} 98 {64 + s * 22} 98 {64 + s * 22.5} 91.5", 3.6)
                  .stroke(f"M {64 + s * 12} 99 C {64 + s * 15} 109 {64 + s * 25} 110 {64 + s * 27} 104", 3.6))
        P(g, scroll, "yellow", sh=False, flat=True)
    P(g, circ(64, 93, 14), "gold", sh=True, bbox=(50, 79, 78, 107), gloss=True)
    P(g, rpoly([(64, 82.5), (73.5, 88), (73.5, 98), (64, 103.5), (54.5, 98), (54.5, 88)], 3), "ruby", sh=False, bbox=(54, 82, 74, 104), gloss=False)
    I(g, rpoly([(64, 85.5), (70.5, 89.5), (64, 93), (57.5, 89.5)], 1.2), "#FFB0B8", op=0.75)
    for x in (54.5, 64, 73.5):
        P(g, circ(x, 50.5, 5), "gold", sh=True, bbox=(x - 5, 45, x + 5, 56))
    P(g, rr(48, 42, 32, 8.5, 4.2), "gold", sh=True, bbox=(48, 42, 80, 50.5), gloss=True)
    P(g, rr(46, 21, 36, 9, 4.5), "gold", sh=True, bbox=(46, 21, 82, 30), gloss=True)
    HL(g, "M 34 66 C 37 61 41 58 46 56", 3.6, 0.85)
    HL(g, "M 59 33.5 L 59 39", 2.8, 0.8)


# ------------------------------------------------------------------ Animals & Nature: ORCHID
@sym("1facb", "orchid: a pink-and-lilac moth orchid bloom seen from the front with a rounded dorsal sepal, two broad veined wing petals and two lower sepals around a magenta three-lobed lip with a golden throat and pale column, on an arching green stem with a small bud and two strap leaves")
def _(g):
    P(g, "M 63 123 C 46 127 22 121 13 109 C 9 103 13 98 20 99 C 40 101 56 108 63 123 Z", "leaf", sh=True, bbox=(10, 98, 64, 125))
    P(g, "M 65 123 C 82 127 106 123 115 112 C 119 106 115 101 108 102 C 88 103 72 109 65 123 Z", "leaf", sh=True, bbox=(64, 101, 118, 125))
    L(g, "M 67 104 C 84 104 100 98 106 84", 3.8, "green", sh=False, flat=True)
    L(g, "M 64 122 C 62 108 68 100 67 84", 5.4, "green", sh=True, flat=False)
    P(g, Shape().fill(ell(108, 78, 7, 9.5)).tf(R(20, 108, 78)), "orchid", sh=True, bbox=(100, 68, 116, 88), gloss=True)
    P(g, ell(64, 27, 13, 21), "orchid", sh=True, bbox=(51, 6, 77, 48), crown=0.7)
    for s in (-1, 1):
        P(g, Shape().fill(ell(64 + s * 18, 76, 11.5, 20)).tf(R(-s * 34, 64 + s * 18, 76)), "orchid", sh=True, bbox=(64 + s * 18 - 16, 56, 64 + s * 18 + 16, 96), crown=0.7)
    for s in (-1, 1):
        cx = 64 + s * 27
        P(g, Shape().fill(ell(cx, 47, 28, 20)).tf(R(s * 12, cx, 47)), "orchid", sh=True, bbox=(cx - 28, 26, cx + 28, 68), crown=0.7)
        for d in (f"M {64 + s * 15} 50 Q {64 + s * 28} 41 {64 + s * 42} 41", f"M {64 + s * 16} 54 Q {64 + s * 30} 50 {64 + s * 45} 51", f"M {64 + s * 17} 58 Q {64 + s * 28} 59 {64 + s * 38} 60"):
            I(g, d, "#C2489F", w=1.8, op=0.32)
    I(g, "M 64 18 L 64 34", "#C2489F", w=1.8, op=0.28)
    I(g, ell(64, 58, 9, 8), "#B01C74")
    for s in (-1, 1):
        P(g, Shape().fill(ell(64 + s * 10, 64, 7, 11)).tf(R(s * 38, 64 + s * 10, 64)), "magenta", sh=True, bbox=(64 + s * 10 - 10, 53, 64 + s * 10 + 10, 75), crown=0.5)
    P(g, "M 64 62 C 57 63 56 70 53 77 C 50 85 57 91 64 91 C 71 91 78 85 75 77 C 72 70 71 63 64 62 Z", "magenta", sh=True, bbox=(52, 62, 76, 91), gloss=False, crown=0.6)
    P(g, "M 56 62 C 58 58 70 58 72 62 C 72 68 68 71 64 71 C 60 71 56 68 56 62 Z", "yellow", sh=True, bbox=(56, 59, 72, 71))
    P(g, "M 64 47 C 60 47 58.5 51 58 55 C 57.5 60 60 62 64 62 C 68 62 70.5 60 70 55 C 69.5 51 68 47 64 47 Z", "orchid", sh=True, bbox=(57, 47, 71, 62), crown=0.6)
    HL(g, "M 20 43 C 25 36 33 33 42 33", 3.2, 0.6)
    HL(g, "M 57 17 C 55 22 55 27 56 31", 2.6, 0.6)


# ------------------------------------------------------------------ Animals & Nature: VULTURE
@sym("1faca", "vulture: a hunched dark-plumed vulture in left-facing side view perched on a branch, with a small bald pink head slung low on a bare neck, a long ivory beak hooked at the dark tip, a pale feather ruff, a folded wing with layered feather tips and curled talons")
def _(g):
    g.xf = (1, 0, 0, 1, 0, -9)
    P(g, "M 84 84 L 106 84 C 110 96 114 108 114 115 C 113 120 107 120 104 118 C 101 121 96 121 94 118 C 91 120 86 119 85 115 Z", "plume", sh=True, bbox=(84, 84, 114, 120), crown=0.4)
    P(g, Shape().stroke("M 13 109 C 40 104 88 107 115 103", 9), "wood", sh=True, bbox=(8, 98, 120, 114), crown=0.6)
    for x in (63, 85):
        L(g, f"M {x} 92 L {x} 102", 6, "gold", sh=False, flat=True)
    body = "M 48 60 C 48 40 62 28 79 29 C 98 30 110 52 111 76 C 111 92 100 100 84 100 C 64 100 48 84 48 60 Z"
    P(g, body, "plume", sh=True, bbox=(48, 29, 111, 100), crown=0.7)
    wing = ("M 66 46 C 80 38 98 48 106 68 C 111 82 114 98 109 104 C 104 106 99 100 97 95 C 98 102 94 106 89 102 "
            "C 85 99 83 95 82 91 C 81 96 76 97 72 92 C 63 82 56 54 66 46 Z")
    P(g, wing, "plumel", sh=True, bbox=(60, 42, 112, 105), gloss=False, crown=0.6)
    for d in ("M 88 62 Q 98 76 101 93", "M 78 64 Q 87 77 90 93", "M 70 66 Q 74 78 79 87"):
        I(g, d, "#2E1E3D", w=2.0, op=0.4)
    P(g, taper_d((37, 42), (46, 42), (50, 50), (58, 60), 13, 18), "baldskin", sh=True, bbox=(32, 34, 66, 70), crown=0.6)
    ruff = Shape().stroke("M 65 41 C 67 54 60 66 47 71", 12).disc(65, 41, 7).disc(66, 50, 7.4).disc(63, 59, 7.8).disc(56.5, 66.5, 7.8).disc(47, 71, 7.4)
    P(g, ruff, "pearl", sh=True, hem=True, bbox=(39, 34, 74, 79), crown=0.6)
    P(g, circ(36, 41, 13), "baldskin", sh=True, bbox=(23, 28, 49, 54), crown=0.7)
    beak = "M 30 35 C 18 33 9 38 8 48 C 7.5 54 9 59 12.5 61 C 15 59 14 54 17 52 C 21 50 27 52 31 49 C 34 45 34 38 30 35 Z"
    P(g, beak, "sand", sh=True, bbox=(8, 34, 33, 61), crown=0.6)
    I(g, ell(9, 58, 9, 8), "#54407A", op=0.9, clip=beak)
    I(g, ell(21, 41.5, 2.4, 1.4), "#7A3E26", op=0.8)
    I(g, Shape().disc(38.5, 38, 4.0), "#FFE03D")
    I(g, Shape().disc(38, 38.2, 2.7), "#26111F")
    I(g, Shape().disc(36.9, 37.1, 1.1), "#FFFFFF")
    for x in (63, 85):
        toes = Shape()
        for dx in (-5.7, 0, 5.7):
            toes.stroke(f"M {x + dx} 102.5 L {x + dx} 109", 4.2)
        P(g, toes, "gold", sh=True, bbox=(x - 8, 100, x + 8, 112))
    HL(g, "M 68 50 C 78 45 90 52 97 62", 3, 0.4)


# ------------------------------------------------------------------ Travel & Places: INUKSHUK
def slab(g, pts, ramp, r=6, cracks=()):
    xs, ys = [p[0] for p in pts], [p[1] for p in pts]
    P(g, rpoly(pts, r), ramp, sh=True, hem=True, bbox=(min(xs), min(ys), max(xs), max(ys)), crown=0.7)
    for d in cracks:
        I(g, d, "#3C3258", w=1.6, op=0.3)


@sym("1f6da", "inukshuk: a stone figure built of balanced lavender-grey slabs, with two stacked-stone legs, a hip and a torso stone, a long horizontal arm stone and a small head stone, standing in a drift of snow")
def _(g):
    P(g, "M 18 116 C 18 108 34 104 46 107 C 56 102 72 102 82 107 C 96 104 110 108 110 116 Z", "pearl", sh=True, hem=True, bbox=(18, 103, 110, 121), crown=0.6)
    slab(g, [(29, 96), (49, 93), (57, 101), (55, 116), (27, 116), (24, 106)], "granite", cracks=("M 48 98 L 45.5 103 L 46 107",))
    slab(g, [(74, 94), (96, 95), (103, 104), (101, 116), (72, 116), (69, 104)], "granite2")
    slab(g, [(31, 77), (48, 74), (55, 82), (52, 95), (33, 97), (28, 87)], "granite2")
    slab(g, [(75, 74), (94, 76), (99, 86), (95, 97), (76, 95), (71, 84)], "granite", cracks=("M 91 80 L 88.5 84",))
    slab(g, [(30, 59), (60, 57), (96, 58), (101, 67), (94, 77), (34, 78), (26, 69)], "granite", cracks=("M 82 61 L 79.5 66 L 80 69 L 77.5 74",))
    slab(g, [(47, 42), (78, 41), (84, 50), (79, 60), (49, 60), (43, 52)], "granite2")
    slab(g, [(10, 28), (44, 24), (92, 25), (117, 29), (119, 38), (104, 43), (26, 44), (9, 39)], "granite", r=5, cracks=("M 33 41 L 35 36 L 34 33", "M 99 28.5 L 96.5 33 L 97 36"))
    slab(g, [(54, 9), (69, 6), (78, 14), (75, 27), (54, 27), (49, 18)], "granite2")
    P(g, "M 10 116 C 10 109 20 105 29 108 C 37 111 41 114 49 112 C 58 109 66 111 72 113 C 81 115 88 113 95 109 C 105 105 118 108 118 116 C 118 121 108 122 98 122 L 30 122 C 20 122 10 121 10 116 Z", "pearl", sh=True, hem=True, bbox=(10, 105, 118, 122), crown=0.5)
    for d in ("M 54 12 Q 60 9.5 67 9.5", "M 18 30 Q 28 28.5 42 28", "M 49 46 Q 54 44.5 62 44.5", "M 33 62.5 Q 42 61 54 61", "M 34 80 Q 38 78 44 78", "M 77 78 Q 82 77.5 86 78.5", "M 32 99 Q 37 97 43 97", "M 76 98 Q 82 97.5 88 98"):
        HL(g, d, 2.4, 0.55)
