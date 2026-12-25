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
from animals.bird import ticks  # noqa: E402
from animals.plant import taper  # noqa: E402
from reg import sym          # noqa: E402

RAMPS["orchid"] = dict(highlight="#FFF4FC", core="#F7BDEF", falloff="#D872D0", deep="#A02E9A", bounce="#E87DFF")
RAMPS["magenta"] = dict(highlight="#FFB0E0", core="#EE3FA4", falloff="#B01C74", deep="#5E0E4A", bounce="#FF6BD0")
RAMPS["baldskin"] = dict(highlight="#FFC9BE", core="#F58F90", falloff="#CC5C74", deep="#8A3050", bounce="#FF8FA8")
RAMPS["plume"] = dict(highlight="#8C7AA8", core="#5A4678", falloff="#3A2A55", deep="#1E1129", bounce="#7A4E94")
RAMPS["plumel"] = dict(highlight="#B49CC8", core="#7C6498", falloff="#54407A", deep="#2E1E3D", bounce="#9A6EC0")
RAMPS["granite"] = dict(highlight="#D8D2F0", core="#ADA6C9", falloff="#777098", deep="#4A3F6C", bounce="#9A86C4")
RAMPS["granite2"] = dict(highlight="#C4C8EC", core="#8F96BC", falloff="#5F6690", deep="#3A3F6A", bounce="#7C86BE")
RAMPS["elixir"] = dict(highlight="#D9B8FF", core="#9A5CF0", falloff="#6A34C8", deep="#3E1A86", bounce="#E07DFF")
RAMPS["ruby"] = dict(highlight="#FFB0B8", core="#F0304E", falloff="#B0124A", deep="#6E0A3A", bounce="#FF78A8")


# ------------------------------------------------------------------ Food & Drink: ORNATE BOTTLE
@sym("1fa7f", "ornate bottle: an upright round-bellied glass apothecary bottle standing on a golden foot with a grooved base, with a wooden cork in a golden lip, a narrow neck with a golden scalloped collar, filled with violet elixir and decorated with golden filigree scrolls around a faceted ruby in a golden setting")
def _(g):
    body = ("M 54 26 L 74 26 L 74 48 C 92 53 102 67 101 84 C 100 104 84 117 64 117 "
            "C 44 117 28 104 27 84 C 26 67 36 53 54 48 Z")
    bb = (26, 26, 102, 117)
    glass_deep, elixir_deep, gold_deep = RAMPS["glass"]["deep"], RAMPS["elixir"]["deep"], RAMPS["gold"]["deep"]
    P(g, "M 48 108 L 80 108 L 88 122 L 40 122 Z", "gold", sh=True, r=3.5, bbox=(40, 108, 88, 122), gloss=True)
    I(g, "M 30 119.7 H 98", gold_deep, w=1.4, op=0.42, clip="M 46 108 L 82 108 L 90 122 L 38 122 Z")
    P(g, "M 52 6 L 76 6 L 74 26 L 54 26 Z", "wood", sh=True, bbox=(52, 6, 76, 26), r=3, shine=False)
    P(g, body, "glass", sh=True, bbox=bb, crown=0.4, gloss=False, shadow=gold_deep)
    P(g, rr(14, 68, 100, 58, 0), "elixir", sh=False, bbox=(27, 62, 101, 117), clip=body, crown=0.6)
    I(g, ell(64, 68, 34.4, 4.2), "#D9B8FF", clip=body)
    # drawn here and not with hem=True, which the liquid would cover
    I(g, body, "#A7B2DB", w=3, op=0.38, clip=body)
    for x, y, r_ in ((73.5, 110, 1.4), (69, 107.4, 2)):
        I(g, Shape().disc(x, y, r_), "#E9D6FF", op=0.75)
    scrolls = [(Shape()
                .stroke(f"M {64 + s * 9} 91 C {64 + s * 14} 76 {64 + s * 32} 76 {64 + s * 31.5} 88 C {64 + s * 31} 95 {64 + s * 22} 95 {64 + s * 22.5} 88.5", 3.6)
                .stroke(f"M {64 + s * 11} 92 C {64 + s * 13} 106 {64 + s * 24} 107 {64 + s * 25.8} 101", 3.6)) for s in (-1, 1)]
    for scroll in scrolls:
        soft(g, scroll.tf((1, 0, 0, 1, 0.8, 1.4)), elixir_deep, 0.4, 1.1, clip=body)
        P(g, scroll, "yellow", sh=False, flat=True)
    P(g, circ(64, 90, 14), "gold", sh=True, bbox=(50, 76, 78, 104), gloss=True, shadow=elixir_deep)
    hexa = [(64, 79.5), (73.5, 85), (73.5, 95), (64, 100.5), (54.5, 95), (54.5, 85)]
    ruby = rpoly(hexa, 3)
    I(g, ruby, gold_deep, w=2.2, op=0.4)
    P(g, ruby, "ruby", sh=False, bbox=(54, 79, 74, 101), gloss=False)
    table = [(64 + (x - 64) * 0.54, 90 + (y - 90) * 0.54) for x, y in hexa]
    for k, tint, op in ((5, "#FFB0B8", 0.6), (0, "#FFB0B8", 0.3), (4, "#FFB0B8", 0.12), (1, "#6E0A3A", 0.18), (3, "#6E0A3A", 0.22), (2, "#6E0A3A", 0.42)):
        j = (k + 1) % 6
        I(g, poly_d([hexa[k], hexa[j], table[j], table[k]]), tint, op=op, clip=ruby)
    I(g, poly_d(table), "#FF5A74", op=0.4)
    soft(g, Shape().disc(54.5, 50.5, 5).disc(64, 50.5, 5).disc(73.5, 50.5, 5).tf((1, 0, 0, 1, 1, 1.8)), glass_deep, 0.3, 1.6, clip=body)
    for x in (54.5, 64, 73.5):
        P(g, circ(x, 50.5, 5), "gold", sh=False, bbox=(x - 5, 45, x + 5, 56))
        g.sh.append(sh_of(circ(x, 50.5, 5)))
    P(g, rr(48, 42, 32, 8.5, 4.2), "gold", sh=True, bbox=(48, 42, 80, 50.5), gloss=True)
    P(g, rr(46, 21, 36, 9, 4.5), "gold", sh=True, bbox=(46, 21, 82, 30), gloss=True, shadow=glass_deep)
    soft(g, Shape().stroke("M 36.8 63.3 C 39.2 60.4 42.6 58.4 47 56.7", 3.2), "#FFFFFF", 0.85, 0.9, clip=body)
    HL(g, "M 59 33.5 L 59 39", 2.8, 0.8)


# ------------------------------------------------------------------ Animals & Nature: ORCHID
@sym("1facb", "orchid: a pink-and-lilac moth orchid bloom seen from the front with a rounded dorsal sepal, two broad veined wing petals and two creased lower sepals around a magenta three-lobed lip with a golden throat and pale column, on a green stem with a small bud on an arching side stalk and two broad leaves with a midrib")
def _(g):
    for d, rib, bb in (
            ("M 63 123 C 46 127 22 121 13 109 C 9 103 13 98 20 99 C 40 101 56 108 63 123 Z", "M 63 123 C 52 114 38 108.5 23 106.5", (10, 98, 64, 125)),
            ("M 65 123 C 82 127 106 123 115 112 C 119 106 115 101 108 102 C 88 103 72 109 65 123 Z", "M 65 123 C 76 115 90 110.5 105 109", (64, 101, 118, 125))):
        P(g, d, "leaf", sh=True, bbox=bb)
        I(g, rib, "#0D696B", w=2.0, op=0.45, clip=d)
    L(g, "M 67 104 C 84 104 100 98 106 84", 3.8, "green", sh=False, flat=True, bbox=(40, 60, 108, 140))
    L(g, "M 64 122 C 62 108 68 100 67 84", 5.4, "green", sh=True, flat=False)
    P(g, Shape().fill(ell(108, 78, 7, 9.5)).tf(R(20, 108, 78)), "orchid", sh=True, bbox=(100, 68, 116, 88), gloss=True)
    I(g, taper(105.2, 86, 109.6, 72.4, 1.8, -1.4), "#A02E9A", op=0.32)
    P(g, ell(64, 27, 13, 21), "orchid", sh=True, bbox=(51, 6, 77, 48), crown=0.7)
    I(g, taper(64, 44, 64, 14, 2.8), "#C2489F", op=0.36)
    for s in (-1, 1):
        P(g, Shape().fill(ell(64 + s * 18, 76, 11.5, 20)).tf(R(-s * 34, 64 + s * 18, 76)), "orchid", sh=True, bbox=(64 + s * 18 - 16, 56, 64 + s * 18 + 16, 96), crown=0.7)
        I(g, taper(64 + s * 9, 62.5, 64 + s * 25.4, 87, 2.8, s * 0.4), "#C2489F", op=0.36)
    for s in (-1, 1):
        cx = 64 + s * 27
        P(g, Shape().fill(ell(cx, 47, 28, 20)).tf(R(s * 12, cx, 47)), "orchid", sh=True, bbox=(cx - 28, 26, cx + 28, 68), crown=0.7)
        veins = ((5, 54.5, 42, 39.6, 2.2), (6, 55.6, 47.5, 51, 1.2), (8, 58, 40, 62, -0.6))
        I(g, " ".join(taper(64 + s * x0, y0, 64 + s * x1, y1, 2.8, -s * bow) for x0, y0, x1, y1, bow in veins), "#C2489F", op=0.42)
    I(g, ell(64, 58, 9, 8), "#B01C74")
    for s in (-1, 1):
        P(g, Shape().fill(ell(64 + s * 10, 64, 7, 11)).tf(R(s * 38, 64 + s * 10, 64)), "magenta", sh=True, bbox=(64 + s * 10 - 10, 53, 64 + s * 10 + 10, 75), crown=0.5)
    P(g, "M 64 62 C 57 63 56 70 53 77 C 50 85 57 91 64 91 C 71 91 78 85 75 77 C 72 70 71 63 64 62 Z", "magenta", sh=True, bbox=(52, 62, 76, 91), gloss=False, crown=0.6)
    P(g, "M 56 62 C 58 58 70 58 72 62 C 72 68 68 71 64 71 C 60 71 56 68 56 62 Z", "yellow", sh=True, bbox=(56, 59, 72, 71))
    P(g, "M 64 47 C 60 47 58.5 51 58 55 C 57.5 60 60 62 64 62 C 68 62 70.5 60 70 55 C 69.5 51 68 47 64 47 Z", "orchid", sh=True, bbox=(57, 47, 71, 62), crown=0.6)


# ------------------------------------------------------------------ Animals & Nature: VULTURE
@sym("1faca", "vulture: a hunched dark-plumed vulture in left-facing side view perched on a branch, with a small bald pink head slung low on a bare wrinkled neck, a long ivory beak hooked at the dark tip, a pale feather ruff, a folded wing with a scalloped covert row and layered feather tips, a short tail and yellow toes with dark claws curled over the bark")
def _(g):
    g.xf = (1, 0, 0, 1, 0, -9)
    plum = "#1E1129"

    def lay(d, ramp, shade, on, op=0.3, **kw):
        # P() casts in the part's own deep hue, which glows orange or white on the plum plumage
        soft(g, sh_of(d).tf((1, 0, 0, 1, 1, 1.8)), shade, op, 1.6, clip=on)
        P(g, d, ramp, sh=False, **kw)
        g.sh.append(sh_of(d).tf(g.xf))

    tail = "M 84 84 L 106 84 C 110 96 114 108 114 115 C 113 120 107 120 104 118 C 101 121 96 121 94 118 C 91 120 86 119 85 115 Z"
    P(g, tail, "plume", sh=True, bbox=(84, 84, 114, 120), crown=0.4)
    ticks(g, [((93, 100), (94, 109), (94, 118.6)), ((101, 100), (103.4, 109), (104, 118.6))], plum, 0.55, w=1.8, clip=tail)
    branch = ribbon_d(bez_pts((13, 109), (40, 104), (88, 107), (115, 103)), 9, 9)
    lay(branch, "wood", plum, tail, bbox=(8, 98, 120, 114), crown=0.6)
    ticks(g, [((11, 108), (28, 105.4), (50, 104.6)), ((22, 110.4), (44, 107.6), (70, 107.6)), ((88, 107.2), (102, 106.8), (117, 104.2))], "#7A3E26", 0.4, w=1.3, clip=branch)
    for x in (57, 79):
        L(g, f"M {x} 80 L {x} 102", 6, "gold", sh=True, bbox=(x - 5, 70, x + 5, 116))
    body = "M 48 60 C 48 40 62 28 79 29 C 98 30 105.6 47 108.4 67 C 111.2 88 103 100 84 100 C 64 100 48 84 48 60 Z"
    P(g, body, "plume", sh=True, bbox=(48, 29, 111, 100), crown=0.7)
    wing = ("M 66 46 C 80 38 98 48 106 68 C 111 82 114 102 107.4 104.4 C 103 105.6 99 100 97 95 C 98 102 94 106 89 102 "
            "C 85 99 83 95 82 91 C 81 96 76 97 72 92 C 63 82 56 54 66 46 Z")
    P(g, wing, "plumel", sh=True, bbox=(60, 42, 112, 105), gloss=False, crown=0.6)
    ticks(g, [((72, 62), (76, 78), (82, 91.6)), ((84, 60), (93, 76), (97, 95.6))], "#2E1E3D", 0.5, w=2.0, clip=wing)
    covert = "M 60 40 L 112 40 L 112 74 C 108 80 101 79 98.4 73.4 C 96.4 79.6 88.6 80.4 85.4 74.2 C 83 79.6 75.4 79.4 73 72 C 68 74 62 72 60 66 Z"
    soft(g, sh_of(covert).tf((1, 0, 0, 1, 0.6, 1.8)), plum, 0.4, 1.4, clip=wing)
    P(g, covert, "plumel", sh=False, bbox=(60, 42, 112, 88), clip=wing)
    neck = taper_d((37, 42), (46, 42), (50, 50), (58, 60), 13, 18)
    P(g, neck, "baldskin", sh=True, bbox=(32, 34, 66, 70), crown=0.6)
    ticks(g, [((51.6, 38), (50.6, 46.6), (43.4, 53)), ((55, 40), (53, 48.6), (45.4, 55.6))], "#8A3050", 0.4, w=1.3, clip=neck)
    ruff = ("M 57 40 C 57.6 36 61.5 31.4 67.2 30.9 C 74.4 30.4 76 36.4 70.2 40.6 C 76 40.4 79.4 43.5 79.1 47 C 78.7 50.5 75 51.8 71.6 51.4 "
            "C 77 55.5 79.4 60.5 76.5 63.2 C 73.8 65.8 69 63.8 66.2 61.2 C 69.5 66 71 72.5 67.4 74.4 C 64 75.8 60 72 58 68.6 "
            "C 58.4 73.5 56 78.4 52 78.4 C 47.4 78.4 45.6 72.5 45.2 68 C 44.8 64 44.6 60.8 46.6 58.6 C 52 53.5 56 47 57 40 Z")
    lay(ruff, "pearl", plum, body, op=0.4, bbox=(42, 30, 80, 80), crown=0.6)
    # hem and clefts share one opaque tint: a translucent hem=True edge doubles up where a cleft crosses it
    I(g, ruff, "#D2D9EF", w=3.2, clip=ruff)
    I(g, " ".join(taper(*c, 3.2) for c in ((70.4, 40.6, 62, 42.6), (71.8, 51.4, 61.6, 49.6), (66.4, 61.4, 58, 55), (58, 69, 53.4, 60.6))), "#D2D9EF", clip=ruff)
    P(g, circ(36, 41, 13), "baldskin", sh=True, bbox=(23, 28, 49, 54), crown=0.7)
    beak = "M 30 35 C 18 33 9 38 8 48 C 7.5 54 9 59 12.5 61 C 15 59 14 54 17 52 C 21 50 27 52 31 49 C 34 45 34 38 30 35 Z"
    P(g, beak, "sand", sh=True, bbox=(8, 34, 33, 61), crown=0.6)
    I(g, taper(33.4, 45.4, 18.4, 48.2, 1.4, -0.5), "#7A3E26", op=0.5, clip=beak)
    I(g, ell(9, 58, 9, 8), "#54407A", op=0.9, clip=beak)
    I(g, ell(21, 41.5, 2.4, 1.4), "#7A3E26", op=0.8)
    I(g, Shape().disc(38.5, 38, 4.0), "#FFE03D")
    I(g, Shape().disc(38, 38.2, 2.7), "#26111F")
    I(g, Shape().disc(36.9, 37.1, 1.1), "#FFFFFF")
    for x in (57, 79):
        toes = Shape()
        for dx in (-5.7, 0, 5.7):
            toes.stroke(f"M {x} 101.4 Q {x + dx} 101.4 {x + dx} 104.6 L {x + dx} 109", 4.2)
        lay(toes, "gold", "#7A3E26", branch, bbox=(x - 8, 100, x + 8, 112))
        for dx in (-5.7, 0, 5.7):
            I(g, Shape().disc(x + dx, 109.7, 1.3), INKC)


# ------------------------------------------------------------------ Travel & Places: INUKSHUK
def slab(g, pts, ramp, ridge, r=6, crack=None, on=(), **kw):
    """A stone with the planes of 1faa8. ridge: left exit, ridge points, top exit, bottom exit, the exits past the outline.
    on: (path, ramp) of each stone it rests on, which take its shade."""
    xs, ys = [p[0] for p in pts], [p[1] for p in pts]
    x0, y0, x1, y1 = min(xs), min(ys), max(xs), max(ys)
    d, deep = rpoly(pts, r), RAMPS[ramp]["deep"]
    for under, under_ramp in on:
        soft(g, Shape().fill(d).tf((1, 0, 0, 1, 0.6, 2.8)), RAMPS[under_ramp]["deep"], 0.45, 1.3, clip=under)
    P(g, d, ramp, sh=True, bbox=(x0, y0, x1, y1), **kw)
    *lit_edge, top, foot = ridge
    corner = lit_edge[-1]
    I(g, poly_d([(x0 - 4, y0 - 4), (x0 - 4, lit_edge[0][1]), *lit_edge, top, (top[0], y0 - 4)]), RAMPS[ramp]["highlight"], op=0.36, clip=d)
    I(g, poly_d([top, corner, foot, (x1 + 4, y1 + 4), (x1 + 4, y0 - 4)]), deep, op=0.2, clip=d)
    if crack:
        I(g, poly_d(crack), deep, op=0.62, clip=d)
    return d, ramp


@sym("1f6da", "inukshuk: a stone figure built of balanced violet-grey and slate-blue slabs with sunlit tops and shaded right sides, the two longest cracked at the top edge, with two stacked-stone legs, a hip and a torso stone, a long horizontal arm stone and a small head stone, standing in a drift of snow")
def _(g):
    P(g, "M 18 116 C 18 108 34 104 46 107 C 56 102 72 102 82 107 C 96 104 110 108 110 116 Z", "pearl", sh=True, hem="#7E8BC4", bbox=(18, 103, 110, 121), crown=0.6)
    foot_l = slab(g, [(29, 96), (49, 93), (57, 101), (55, 116), (27, 116), (24, 106)], "granite",
                  [(20, 102), (34, 104), (46, 101.5), (51, 90), (48, 120)])
    foot_r = slab(g, [(74, 94), (96, 95), (103, 104), (101, 116), (72, 116), (69, 104)], "granite2",
                  [(65, 106), (80, 102.5), (90, 103.5), (93, 91), (93, 120)])
    knee_l = slab(g, [(31, 77), (48, 74), (55, 82), (52, 95), (33, 97), (28, 87)], "granite2",
                  [(24, 89), (36, 85), (47, 84), (48, 70), (45, 100)], on=[foot_l], shadow=None)
    knee_r = slab(g, [(75, 74), (94, 76), (99, 86), (95, 97), (76, 95), (71, 84)], "granite",
                  [(67, 82), (79, 85), (88, 84), (92, 71), (89, 101)], on=[foot_r], shadow=None)
    hip = slab(g, [(30, 59), (60, 57), (96, 58), (101, 67), (94, 77), (34, 78), (26, 69)], "granite",
               [(22, 69), (48, 66), (70, 67.5), (90, 65), (95, 54), (87, 82)], on=[knee_l, knee_r], shadow=None,
               crack=[(37, 56), (37.8, 62.6), (35.9, 65.8), (37.8, 71.4), (37.7, 66.2), (39.9, 62.9), (40.4, 56)])
    torso = slab(g, [(47, 42), (78, 41), (84, 50), (79, 60), (49, 60), (43, 52)], "granite2",
                 [(39, 52), (53, 50), (73, 51), (78, 37), (71, 64)], on=[hip], shadow=None)
    arms = slab(g, [(10, 28), (44, 24), (92, 25), (117, 29), (119, 38), (104, 43), (26, 44), (9, 39)], "granite",
                [(5, 35), (26, 32), (58, 33.5), (104, 32), (112, 24), (98, 48)], r=5, on=[torso], shadow=None,
                crack=[(95, 22), (93.6, 28.8), (95, 32.2), (93.4, 38), (97.1, 32), (96.2, 28.6), (98.4, 22)])
    slab(g, [(54, 9), (69, 6), (78, 14), (75, 27), (54, 27), (49, 18)], "granite2",
         [(45, 20), (56, 16.5), (69, 17), (72, 2), (68, 31)], on=[arms], shadow=None)
    P(g, "M 10 116 C 10 109 20 105 29 108 C 37 111 41 114 49 112 C 58 109 66 111 72 113 C 81 115 88 113 95 109 C 105 105 118 108 118 116 C 118 121 108 122 98 122 L 30 122 C 20 122 10 121 10 116 Z", "pearl", sh=True, hem="#7E8BC4", bbox=(10, 105, 118, 122), crown=0.5, shadow="#3A3F6A")
