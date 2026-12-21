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
from animals.plant import leaf_d   # noqa: E402
from animals.bird import beak, feet  # noqa: E402
from food.drink import glass    # noqa: E402
from reg import sym          # noqa: E402

RAMPS["orchid"] = dict(highlight="#FFF4FC", core="#F7BDEF", falloff="#D872D0", deep="#A02E9A", bounce="#E87DFF")
RAMPS["magenta"] = dict(highlight="#FFB0E0", core="#EE3FA4", falloff="#B01C74", deep="#5E0E4A", bounce="#FF6BD0")
RAMPS["baldskin"] = dict(highlight="#FFC9BE", core="#F58F90", falloff="#CC5C74", deep="#8A3050", bounce="#FF8FA8")
RAMPS["plume"] = dict(highlight="#8C7AA8", core="#5A4678", falloff="#3A2A55", deep="#1E1129", bounce="#7A4E94")
RAMPS["plumel"] = dict(highlight="#B49CC8", core="#7C6498", falloff="#54407A", deep="#2E1E3D", bounce="#9A6EC0")
RAMPS["granite"] = dict(highlight="#F1EDFA", core="#C9C1E0", falloff="#9187B6", deep="#5A4E80", bounce="#A592D8")
RAMPS["granite2"] = dict(highlight="#E7E3F6", core="#B4BADC", falloff="#7F88B8", deep="#4C5382", bounce="#8FA0E8")
RAMPS["elixir"] = dict(highlight="#FFF0A0", core="#FFB82E", falloff="#E8801E", deep="#A8441E", bounce="#FF8C6B")
RAMPS["ruby"] = dict(highlight="#FFB0B8", core="#F0304E", falloff="#B0124A", deep="#6E0A3A", bounce="#FF78A8")


# ------------------------------------------------------------------ Food & Drink: ORNATE BOTTLE
@sym("1fa7f", "ornate bottle: an upright round-bellied glass apothecary bottle with a narrow neck, a golden scalloped collar and a wooden cork, filled with glowing amber elixir and decorated with golden filigree scrolls around a faceted ruby")
def _(g):
    body = ("M 54 30 L 74 30 L 74 48 C 98 56 108 74 102 94 C 98 112 82 122 64 122 "
            "C 46 122 30 112 26 94 C 20 74 30 56 54 48 Z")
    bb = (24, 30, 104, 122)
    P(g, body, "glassw", sh=True, bbox=bb, crown=0.4, gloss=False)
    P(g, rr(14, 68, 100, 60, 0), "elixir", sh=False, bbox=(14, 68, 114, 128), clip=body, crown=0.6, gloss=True)
    I(g, Shape().fill(ell(64, 68, 36, 4.2)), "#FFF0A0", op=0.85, clip=body)
    for x, y, r_ in ((46, 106, 2.4), (80, 104, 1.8), (88, 90, 1.4)):
        I(g, Shape().ring(x, y, r_, 0.9), "#FFFFFF", op=0.7, clip=body)
    glass(g, body, 0.2, bbox=bb, sh=False)
    # golden filigree band + ruby
    for s in (-1, 1):
        I(g, f"M {64 + s * 12} 92 C {64 + s * 18} 78 {64 + s * 30} 78 {64 + s * 32} 90 C {64 + s * 33} 98 {64 + s * 24} 100 {64 + s * 23} 94", "#FFCF38", w=3.4, clip=body)
        I(g, f"M {64 + s * 14} 100 C {64 + s * 20} 110 {64 + s * 30} 108 {64 + s * 30} 102", "#FFCF38", w=3, clip=body)
        I(g, Shape().disc(64 + s * 32, 90, 3.0), "#FFFAD1", op=0.9)
    P(g, circ(64, 94, 13), "gold", sh=False, bbox=(51, 81, 77, 107), gloss=True)
    P(g, rpoly([(64, 83), (74, 90), (74, 99), (64, 106), (54, 99), (54, 90)], 3), "ruby", sh=False, bbox=(54, 83, 74, 106), gloss=True)
    I(g, Shape().fill(ell(60, 89, 2.6, 3.6)).tf(R(-30, 60, 89)), "#FFFFFF", op=0.9)
    # neck ring, collar, cork
    P(g, rr(50, 42, 28, 7, 3.5), "gold", sh=True, bbox=(50, 42, 78, 49), gloss=True)
    P(g, "M 46 22 L 82 22 L 78 32 L 50 32 Z", "gold", sh=True, bbox=(46, 22, 82, 32), gloss=True, r=2)
    for x in (52, 59, 66, 73):
        I(g, Shape().disc(x, 33.4, 3.2), "#FFCF38")
    P(g, "M 52 6 L 76 6 L 74 24 L 54 24 Z", "wood", sh=True, bbox=(52, 6, 76, 24), r=3, gloss=True, crown=0.7)
    I(g, "M 56 11 L 56 20", "#FFFFFF", w=2.4, op=0.45)
    HL(g, "M 34 82 C 32 92 36 102 42 108", 4.2, 0.75)
    HL(g, "M 56 54 C 46 58 40 64 38 70", 3.2, 0.6)


# ------------------------------------------------------------------ Animals & Nature: ORCHID
@sym("1facb", "orchid: a pink-and-lilac moth orchid bloom seen from the front with a rounded dorsal sepal, two broad wing petals and two lower sepals around a magenta three-lobed lip with a golden throat, on an arching green stem with a small bud and two strap leaves")
def _(g):
    # strap leaves + stem
    P(g, leaf_d(62, 124, 14, 104, 11), "leaf", sh=True, bbox=(8, 98, 68, 126))
    P(g, leaf_d(66, 124, 114, 108, 11), "leaf", sh=True, bbox=(60, 100, 120, 126))
    L(g, "M 64 124 C 62 108 70 100 70 88", 5, "green", sh=True, flat=False)
    # small bud on a side shoot
    L(g, "M 68 100 C 84 100 98 92 104 82", 3.6, "green", sh=False, flat=True)
    P(g, Shape().fill(ell(106, 76, 6.4, 9)).tf(R(20, 106, 76)), "orchid", sh=True, bbox=(98, 66, 114, 86), gloss=True)
    # bloom: sepals behind, wings, lip, column
    P(g, Shape().fill(ell(64, 22, 11, 17)), "orchid", sh=True, bbox=(53, 5, 75, 39), gloss=True, crown=0.7)
    low = Shape().fill(ell(44, 76, 11, 20)).tf(R(34, 44, 76)) + Shape().fill(ell(84, 76, 11, 20)).tf(R(-34, 84, 76))
    P(g, low, "orchid", sh=True, bbox=(28, 54, 100, 98), gloss=True, crown=0.7)
    wings = Shape().fill(ell(36, 48, 25, 20)).tf(R(-14, 36, 48)) + Shape().fill(ell(92, 48, 25, 20)).tf(R(14, 92, 48))
    P(g, wings, "orchid", sh=True, bbox=(8, 22, 120, 72), gloss=True, crown=0.7)
    P(g, Shape().fill(ell(36, 50, 14, 9)).tf(R(-14, 36, 50)) + Shape().fill(ell(92, 50, 14, 9)).tf(R(14, 92, 50)), "pearl", sh=False, flat=True, op=0.45)
    lip = "M 64 50 C 50 54 44 66 50 78 C 54 86 60 90 64 90 C 68 90 74 86 78 78 C 84 66 78 54 64 50 Z"
    P(g, lip, "magenta", sh=True, bbox=(46, 50, 82, 90), gloss=True, crown=0.6)
    P(g, Shape().fill(ell(64, 56, 9, 7)), "yellow", sh=False, bbox=(55, 49, 73, 63), gloss=True)
    I(g, Shape().disc(64, 56, 2.6), "#E8782A", op=0.9)
    for dx in (-8, 0, 8):
        I(g, Shape().disc(64 + dx * 0.9, 69 + abs(dx) * 0.3, 1.3), "#FFD0F0", op=0.8)
    HL(g, "M 22 48 C 27 40 37 36 46 36", 3.2, 0.65)
    HL(g, "M 58 14 C 56 22 56 28 58 32", 2.6, 0.6)


# ------------------------------------------------------------------ Animals & Nature: VULTURE
@sym("1faca", "vulture: a hunched dark-plumed vulture in left-facing side view perched on a branch, with a bald pink head, a heavy hooked ivory beak, a pale feather ruff around its bare neck, a folded wing with long feather tips and curled talons")
def _(g):
    ground(g, 66, 46, 119)
    # branch
    P(g, Shape().stroke("M 10 106 C 40 102 88 104 118 100", 9), "wood", sh=True, bbox=(10, 96, 118, 112), gloss=False, crown=0.6)
    # tail
    P(g, rpoly([(84, 86), (106, 96), (112, 118), (92, 118), (78, 104)], 5), "plume", sh=True, bbox=(78, 86, 112, 118), crown=0.6)
    # body
    P(g, Shape().fill(ell(70, 78, 34, 25)).tf(R(26, 70, 78)), "plume", sh=True, bbox=(36, 52, 104, 104), gloss=True, crown=0.7)
    # legs + curled talons gripping the branch
    for x in (60, 76):
        P(g, rr(x - 3.4, 90, 6.8, 14, 3), "gold", sh=False, flat=True)
        for dx in (-7, 0, 7):
            L(g, f"M {x} 104 C {x + dx * 0.6} 104 {x + dx} 100 {x + dx} 106", 3.2, "gold", sh=False, flat=True)
    # bare neck, ruff, head
    P(g, taper_d((40, 38), (40, 50), (46, 62), (54, 72), 13, 17), "baldskin", sh=True, bbox=(30, 30, 66, 80), crown=0.6)
    P(g, Shape().disc(50, 76, 11).disc(60, 80, 12).disc(70, 76, 11).disc(42, 68, 9).disc(66, 66, 9), "pearl", sh=True, hem=True, bbox=(32, 58, 84, 92), crown=0.6)
    P(g, circ(36, 36, 14), "baldskin", sh=True, bbox=(22, 22, 50, 50), gloss=True, crown=0.7)
    # hooked beak
    P(g, "M 26 28 C 16 26 8 32 8 42 C 8 50 12 56 18 60 C 16 52 20 46 28 44 Z", "sand", sh=True, bbox=(8, 26, 28, 60), gloss=True, r=1.5)
    I(g, Shape().disc(14, 40, 1.6), "#7A3E26", op=0.8)
    # brow + eye
    P(g, ell(33, 31, 7, 3), "brick", sh=False, flat=True, op=0.55)
    I(g, Shape().disc(33, 35, 3.8), "#FF8C24")
    I(g, Shape().disc(33, 35, 2.4), INKC)
    I(g, Shape().disc(32.2, 34.2, 0.9), "#FFFFFF")
    # folded wing with feather tips
    P(g, Shape().fill(ell(74, 76, 26, 15)).tf(R(30, 74, 76)), "plumel", sh=True, bbox=(46, 56, 104, 98), gloss=True, crown=0.7)
    for tip, base in (((100, 112), ((88, 90), (98, 82))), ((92, 114), ((80, 94), (90, 88))), ((82, 112), ((70, 98), (80, 94)))):
        P(g, rpoly([base[0], base[1], tip], 2.4), "plume", sh=False, flat=True)
    HL(g, "M 58 72 C 70 64 84 64 94 70", 3, 0.5)


# ------------------------------------------------------------------ Travel & Places: INUKSHUK
def stone(g, x, y, w, h, ramp, j=1.0, seed=0):
    """A rounded irregular boulder (one part) with a hairline crack and a soft top-left sheen."""
    a = (seed * 7) % 5 - 2
    b = (seed * 3) % 5 - 2
    pts = [(x + w * 0.10, y + h * 0.20 + a * j), (x + w * 0.50, y - 1.2 * j), (x + w * 0.92, y + h * 0.14 + b * j),
           (x + w + 0.4 * j, y + h * 0.66), (x + w * 0.78, y + h + 0.6 * j), (x + w * 0.22, y + h + a * 0.3 * j), (x - 0.6 * j, y + h * 0.68 + b * 0.4 * j)]
    P(g, rpoly(pts, min(h * 0.42, 8)), ramp, sh=True, hem=True, bbox=(x, y, x + w, y + h), crown=0.7, gloss=False)
    HL(g, f"M {f(x + w * 0.16)} {f(y + h * 0.42)} C {f(x + w * 0.2)} {f(y + h * 0.26)} {f(x + w * 0.34)} {f(y + h * 0.2)} {f(x + w * 0.5)} {f(y + h * 0.2)}", 2.6, 0.55)
    I(g, f"M {f(x + w * 0.62)} {f(y + h * 0.5)} L {f(x + w * 0.7)} {f(y + h * 0.78)}", "#3C3258", w=1.2, op=0.28)


@sym("1f6da", "inukshuk: a stone figure built of balanced lavender-grey boulders, with two stacked-stone legs, a hip and a torso stone, a long horizontal arm stone and a small head stone, standing on a drift of snow")
def _(g):
    P(g, ell(64, 116, 46, 7), "pearl", sh=False, hem=True, bbox=(18, 109, 110, 123), crown=0.6)
    stone(g, 26, 94, 32, 21, "granite", seed=1)
    stone(g, 70, 94, 32, 21, "granite2", seed=2)
    stone(g, 30, 74, 24, 21, "granite2", seed=3)
    stone(g, 74, 74, 24, 21, "granite", seed=4)
    stone(g, 28, 58, 72, 18, "granite", seed=5)
    stone(g, 46, 41, 36, 18, "granite2", seed=6)
    stone(g, 8, 25, 112, 17, "granite", j=1.4, seed=7)
    stone(g, 52, 6, 24, 20, "granite2", seed=8)
