"""Drinks (20)."""
from food.kit import *
from animals.kit import ribbon_d
from reg import sym
import re

RAMPS["icecube"] = dict(highlight="#FFFFFF", core="#CDEBFF", falloff="#8EC4F4", deep="#4A7EDA", bounce="#A8C0F8")
RAMPS["orangeside"] = dict(highlight="#F0904A", core="#D8602E", falloff="#B0402E", deep="#7A2230", bounce="#E8706E")
RAMPS["orangetop"] = dict(highlight="#FFE8B0", core="#FFC870", falloff="#FFA848", deep="#E07A2E", bounce="#FFC890")
RAMPS["boba2"] = dict(highlight="#8A6A70", core="#4A2A30", falloff="#2E161E", deep="#180A10", bounce="#7A4A50")
RAMPS["lidplastic"] = dict(highlight="#FFFFFF", core="#E2E8FA", falloff="#B8C4EC", deep="#7A88C0", bounce="#C8D0F8")
RAMPS["lager"] = dict(highlight="#FFF6B0", core="#FFCE3A", falloff="#F2A024", deep="#C06A1A", bounce="#FFD060")
RAMPS["redwine"] = dict(highlight="#E85068", core="#A8103A", falloff="#7A0A30", deep="#46061E", bounce="#D0405E")
RAMPS["indigo"] = dict(highlight="#8FA6F0", core="#3A4EB8", falloff="#262F88", deep="#141A50", bounce="#6A6AD8")
RAMPS["celadon"] = dict(highlight="#E8FFF4", core="#9CD4BE", falloff="#6AAE98", deep="#2E6A5E", bounce="#9CE8D0")
RAMPS["cupglaze"] = dict(highlight="#FFD0C0", core="#F08A6A", falloff="#D0584A", deep="#8A2A3A", bounce="#FF8FA0")
RAMPS["foam"] = dict(highlight="#FFFFFF", core="#FFFDF4", falloff="#FFF0CC", deep="#E8C890", bounce="#FFD8A8")
RAMPS["bottleg"] = dict(highlight="#7FD89A", core="#1F9A5A", falloff="#0F6A50", deep="#073A40", bounce="#2FB8A0")
RAMPS["foil"] = dict(highlight="#FFFAD1", core="#FFCF38", falloff="#E38D1E", deep="#A64E29", bounce="#FF8C6B")
RAMPS["greentea"] = dict(highlight="#E4FF9A", core="#A8DC3C", falloff="#6AB83E", deep="#2F7A4A", bounce="#7CE0A8")
RAMPS["pinkdrink"] = dict(highlight="#FFD4E6", core="#FF6EA6", falloff="#DE3885", deep="#9C1E63", bounce="#E87DFF")
RAMPS["whisky"] = dict(highlight="#FFE29A", core="#E8943A", falloff="#B8561E", deep="#6E2E26", bounce="#E8785E")
RAMPS["champ"] = dict(highlight="#FFFBD0", core="#FFE98A", falloff="#F5C85A", deep="#C88A2E", bounce="#FFB07A")
RAMPS["orangej"] = dict(highlight="#FFE082", core="#FF9A2A", falloff="#F0602A", deep="#B82E42", bounce="#FF7388")
RAMPS["water"] = dict(highlight="#B0F3FF", core="#3DBBFF", falloff="#2B6AF0", deep="#3C46C9", bounce="#9CA8FF")
RAMPS["boba"] = dict(highlight="#8A6A8A", core="#4A2A44", falloff="#2E1630", deep="#1D0B17", bounce="#7A4E94")
RAMPS["milktea"] = dict(highlight="#FFF0DC", core="#F0CCA0", falloff="#D9A06A", deep="#9A5E3A", bounce="#F0A080")
RAMPS["yerba"] = dict(highlight="#D8F27A", core="#7CB83E", falloff="#4A8A3A", deep="#2A5A3A", bounce="#5CD0A0")

GL = "#8FA6E8"


def glass(g, d, op=0.4, bbox=None, sh=True, hem=GL):
    P(g, d, "glassw", op=op, hem=hem, sh=False, bbox=bbox, crown=0.4, gloss=False)
    if sh:
        receive(g, d)


def bubbles(g, pts, r=1.8, op=0.8):
    for x, y in pts:
        I(g, Shape().ring(x, y, r, 0.9), "#FFFFFF", op=op)


def mug(g, x0=22, y0=26, w=70, h=92):
    """Beer mug body + handle + beer + foam; returns nothing (drawn in place)."""
    cx = x0 + w / 2
    hd = f"M {x0 + w - 4} {y0 + 22} C {x0 + w + 32} {y0 + 18} {x0 + w + 32} {y0 + 66} {x0 + w - 6} {y0 + 66}"
    P(g, Shape().stroke(hd, 11), "glassw", op=0.68, hem="#7E96E0", sh=True, bbox=(x0 + w - 6, y0 + 16, x0 + w + 24, y0 + 72), crown=0.4, gloss=False)
    I(g, hd, "#8FA6E8", w=12.2, op=0.32)
    I(g, hd, "#E9F8FF", w=7.2, op=0.65)
    P(g, rr(x0 + 4, y0 + 16, w - 8, h - 20, 8), "lager", sh=False, bbox=(x0 + 4, y0 + 16, x0 + w - 4, y0 + h - 4), gloss=False, crown=0.8)
    for bx, by in ((cx - 14, y0 + 66), (cx + 6, y0 + 52), (cx - 4, y0 + 78), (cx + 16, y0 + 70), (cx - 16, y0 + 40)):
        I(g, Shape().ring(bx, by, 1.8, 0.9), "#FFF4C8", op=0.85)
    body = rr(x0, y0 + 6, w, h, 12)
    # dimpled-mug facets (subtle vertical flutes) + thinner glass so the beer stays golden
    fl = Shape()
    for k in range(1, 5):
        fl = fl + Shape().stroke(f"M {f(x0 + k * w / 5)} {f(y0 + 24)} L {f(x0 + k * w / 5)} {f(y0 + h - 6)}", 1.4)
    I(g, fl, "#FFF4C8", op=0.35)
    glass(g, body, 0.1, bbox=(x0, y0 + 6, x0 + w, y0 + h + 6))
    P(g, rr(x0 + 2, y0 + h - 8, w - 4, 14, 7), "glassw", op=0.38, hem=False, sh=False, bbox=(x0, y0 + h - 8, x0 + w, y0 + h + 6), crown=0.2, gloss=False)
    I(g, body, "#8FA6E8", w=2.0, op=0.58)
    s = Shape()
    for dx, dy, r in ((-24, 6, 11), (-8, 0, 13), (10, 2, 13), (25, 5, 11), (-16, 12, 9), (4, 12, 9), (18, 14, 8)):
        s.disc(cx + dx, y0 + 8 + dy, r)
    P(g, s, "foam", hem=True, sh=True, bbox=(x0 - 4, y0 - 8, x0 + w + 4, y0 + 30), gloss=False, crown=0.9)
    I(g, f"M {x0 + 10} {y0 + 34} L {x0 + 10} {y0 + h - 8}", "#FFFFFF", w=3.2, op=0.85)


def flute(g, cx, top, bot, w_top, w_bot, fill=0.78):
    wt, wb = w_top / 2, w_bot / 2
    body = f"M {cx - wt} {top} L {cx + wt} {top} L {cx + wb} {bot} C {cx + wb} {bot + 4} {cx - wb} {bot + 4} {cx - wb} {bot} Z"
    ft = top + (bot - top) * (1 - fill)
    ww = lambda y: wt + (wb - wt) * ((y - top) / (bot - top))
    liq = f"M {cx - ww(ft)} {ft} L {cx + ww(ft)} {ft} L {cx + wb - 1} {bot} C {cx + wb - 1} {bot + 3} {cx - wb + 1} {bot + 3} {cx - wb + 1} {bot} Z"
    P(g, liq, "champ", sh=False, bbox=(cx - wt, ft, cx + wt, bot + 3), gloss=False, crown=0.8)
    P(g, ell(cx, ft, ww(ft), 2.8), "foam", hem=True, sh=False, bbox=(cx - ww(ft), ft - 3, cx + ww(ft), ft + 3), crown=0.6)
    glass(g, body, 0.22, bbox=(cx - wt, top, cx + wt, bot + 4), hem=False)
    I(g, open_rim(body), "#8FA6E8", w=2.2, op=0.65)
    I(g, ell(cx, top, wt, 3.2), "#8FA6E8", w=1.6, op=0.55)
    return ww


@sym("1f37c", "baby bottle: a clear glass baby bottle filled with white milk and measurement tick marks, a ribbed pink screw collar and a soft amber silicone nipple on top")
def _(g):
    P(g, "M 64 4 C 54 4 52 14 52 22 L 52 38 L 76 38 L 76 22 C 76 14 74 4 64 4 Z", "honey", sh=True, bbox=(52, 4, 76, 38), gloss=True, crown=0.8)
    P(g, "M 36 61 L 92 61 L 92 98 C 92 108 86 114 76 114 L 52 114 C 42 114 36 108 36 98 Z", "milk", hem=False, sh=False, bbox=(36, 52, 92, 114), gloss=False, crown=0.6)
    P(g, ell(64, 61, 28, 4.3), "milk", sh=False, bbox=(36, 57, 92, 66), flat=True)
    glass(g, rr(34, 46, 60, 72, 18), 0.4, bbox=(34, 46, 94, 118))
    I(g, Shape().stroke(ell(64, 61, 27.2, 3.6), 1.5), "#C8C0E8", op=0.8)
    collar = rr(30, 34, 68, 18, 8)
    P(g, collar, "pinkdrink", sh=True, shadow=PAPER_SHADE, bbox=(30, 34, 98, 52), gloss=True, crown=0.8)
    # grip ribs crowd toward the sides, as on a turned cylinder
    ribs = Shape()
    for a in (-46, -27, -9, 9, 27, 46):
        x = 64 + 34 * math.sin(math.radians(a))
        ribs = ribs + Shape().stroke(f"M {f(x)} 33 L {f(x)} 53", 1.5)
    I(g, ribs, "#B82A70", op=0.35, clip=collar)
    for y in (69, 80, 91, 102):
        I(g, f"M 78 {y} L 86 {y}", "#5C678F", w=2.2, op=0.8)
    I(g, "M 42 69 L 42 106", "#FFFFFF", w=3.4, op=0.85)


@sym("1f95b", "glass of milk: a tall tapered drinking glass filled with creamy white milk with a soft lavender hem, an elliptical milk surface and a bright vertical highlight")
def _(g):
    body = "M 28 20 L 100 20 L 90 112 C 89 118 85 122 80 122 L 48 122 C 43 122 39 118 38 112 Z"
    P(g, "M 31 40 L 97 40 L 90 112 C 89 118 85 120 80 120 L 48 120 C 43 120 39 118 38 112 Z", "milk", hem=True, sh=False, bbox=(28, 28, 100, 122), gloss=False, crown=0.7)
    P(g, ell(64, 40, 33, 7), "milk", hem=True, sh=False, bbox=(31, 33, 97, 47), flat=True)
    glass(g, body, 0.25, bbox=(28, 20, 100, 122), hem=False)
    P(g, ell(64, 20, 36, 8), "glassw", op=0.35, hem=False, sh=False, bbox=(28, 12, 100, 28), crown=0.3, gloss=False)
    I(g, open_rim(body), "#7A90D8", w=2.4, op=0.75)
    I(g, ell(64, 20, 36, 8), "#7A90D8", w=2.2, op=0.75)
    # thick glass base
    P(g, "M 39 112 L 89 112 C 89 118 85 122 80 122 L 48 122 C 43 122 39 118 39 112 Z", "glassw", op=0.55, sh=False, bbox=(39, 112, 89, 122), gloss=False, crown=0.3)
    I(g, Shape().stroke(ell(64, 40, 32, 6.5), 1.6), "#C8C0E8", op=0.8)
    I(g, "M 40 46 L 46 108", "#FFFFFF", w=4, op=0.85)


@sym("1f375", "teacup without handle: a tall handleless celadon-green ceramic cup with a pale rim, two fine incised lines below it and a foot line, filled with green tea, and two wisps of steam rising")
def _(g):
    steam(g, 58.5, 26, 18, 2, 0)
    # tall yunomi: slightly tapered straight walls, foot ring, celadon glaze, rim showing pale clay
    cup = "M 26 40 L 102 40 L 96 104 C 95 112 88 116 80 116 L 48 116 C 40 116 33 112 32 104 Z"
    P(g, cup, "celadon", sh=True, bbox=(26, 40, 102, 116), gloss=True, crown=0.8)
    I(g, "M 28 106 C 44 112 84 112 100 106", "#4E7A6A", w=2, op=0.4, clip=cup)
    I(g, "M 26 53 C 42 63 86 63 102 53 M 26 58 C 42 68 86 68 102 58", "#4E7A6A", w=1.5, op=0.32, clip=cup)
    P(g, ell(64, 40, 38, 9), "ceramic", sh=False, bbox=(26, 31, 102, 49), gloss=False, crown=0.9)
    P(g, ell(64, 41, 33, 6.8), "greentea", sh=False, bbox=(31, 34, 97, 48), gloss=False)


@sym("2615", "hot beverage: a coral ceramic coffee cup with a white rim and a curved handle on a white saucer, filled with dark brown coffee with a lighter crema ring along the edge, and three curls of steam rising")
def _(g):
    steam(g, 50, 34, 24, 3, 0)
    P(g, ell(64, 104, 58, 12), "ceramic", hem=True, sh=True, bbox=(6, 92, 122, 116), gloss=False, crown=0.8)
    I(g, Shape().stroke(ell(64, 103, 47, 8.2), 1.5), "#A7B2DB", op=0.6)
    cup = "M 16 50 L 106 50 C 106 88 92 108 62 108 C 32 108 16 88 16 50 Z"
    handle = tube_outline_d([((98, 60), (124, 54), (124, 90), (96, 88))], [(0, 9), (1, 9)])
    cast(g, cup, PAPER_SHADE, ell(64, 104, 58, 12))
    P(g, Shape().stroke("M 98 60 C 124 54 124 90 96 88", 9), "cupglaze", sh=True, bbox=(96, 54, 122, 92), gloss=False, crown=0.6, shadow=PAPER_SHADE)
    cast(g, cup, RAMPS["cupglaze"]["deep"], handle)
    P(g, cup, "cupglaze", sh=True, bbox=(16, 50, 106, 108), gloss=True, crown=0.8, shadow=None)
    P(g, ell(61, 50, 45, 12), "ceramic", sh=False, bbox=(16, 38, 106, 62), gloss=False, crown=0.9)
    P(g, ell(61, 51, 39, 9), "coffee", sh=False, bbox=(22, 42, 100, 60), gloss=False, crown=0.5)
    I(g, ell(61, 51, 39, 9), "#C98A68", w=4.6, op=0.75, clip=ell(61, 51, 39, 9))


@sym("1fad6", "teapot: a round teal ceramic teapot with a domed lid, a curved spout on the left, a looped handle on the right, a gold ball knob and a cream band of small teal four-dot flowers")
def _(g):
    P(g, Shape().stroke("M 92 70 C 104 56 126 58 123 78 C 121 94 108 100 92 98", 9), "teal", sh=True, bbox=(92, 56, 128, 102), gloss=False, crown=0.5)
    # tapered S-spout rising from the lower left of the body
    spout = "M 34 92 C 22 88 18 70 10 54 C 8 50 14 46 18 50 C 24 62 30 74 40 78 Z"
    P(g, spout, "teal", sh=True, bbox=(8, 46, 40, 92), gloss=False, crown=0.5)
    I(g, Shape().fill(ell(13.6, 50.4, 3.4, 1.8)).tf(R(-28, 13.6, 50.4)), "#0E5A86", op=0.75, clip=spout)
    body = ell(64, 86, 42, 30)
    P(g, body, "teal", sh=True, bbox=(22, 56, 106, 116), gloss=True, crown=0.8)
    # cream band with small four-dot flowers (evenly spaced along the band, never a face)
    band = "M 22 84 C 40 92 88 92 106 84 L 105 94 C 88 102 40 102 23 94 Z"
    I(g, band, "#FFF3C9", op=0.95, clip=body)
    for k in range(6):
        x, y = bez((22, 89), (40, 97), (88, 97), (106, 89), (0.15, 0.302, 0.435, 0.565, 0.698, 0.85)[k])
        fl = Shape()
        for j in range(4):
            fl.disc(x + 2.2 * math.cos(math.radians(j * 90 + 45)), y + 2.2 * math.sin(math.radians(j * 90 + 45)), 1.4)
        I(g, fl, "#1FB2A6", op=0.9, clip=body)
    # small lid + knob
    P(g, ell(64, 58, 20, 6), "teal", sh=True, bbox=(44, 52, 84, 64), gloss=False)
    P(g, "M 46 58 C 46 46 54 42 64 42 C 74 42 82 46 82 58 Z", "teal", sh=True, bbox=(46, 42, 82, 58), gloss=True, crown=0.8)
    ball(g, 64, 39, 5.5, "gold", crown=0.6)


@sym("1f376", "sake: an indigo-glazed tokkuri sake flask with a narrow neck, a white rim and two white wave lines, standing behind a small white sake cup filled with clear sake")
def _(g):
    # indigo-glazed tokkuri with a pale rim and a white wave band
    flask = "M 36 6 L 62 6 L 62 28 C 62 40 78 48 78 74 C 78 100 74 118 48 118 C 22 118 18 100 18 74 C 18 48 36 40 36 28 Z"
    P(g, flask, "indigo", sh=True, bbox=(18, 6, 78, 118), gloss=True, crown=0.8)
    P(g, rr(34, 4, 30, 8, 4), "ceramic", sh=False, bbox=(34, 4, 64, 12), gloss=False)
    I(g, "M 6 72 Q 20 80 34 72 Q 48 64 62 72 Q 76 80 90 72", "#E6F0FF", w=3, op=0.85, clip=flask)
    I(g, "M 6 80 Q 20 88 34 80 Q 48 72 62 80 Q 76 88 90 80", "#E6F0FF", w=2, op=0.6, clip=flask)
    # white ochoko cup with a cobalt janome (bullseye) visible through the clear sake
    P(g, "M 66 78 L 118 78 C 118 102 108 116 92 116 C 76 116 66 102 66 78 Z", "ceramic", hem=True, sh=True, bbox=(66, 78, 118, 116), gloss=False, crown=0.8, shadow=RAMPS["indigo"]["deep"])
    P(g, ell(92, 78, 26, 8), "ceramic", hem=True, sh=False, bbox=(66, 70, 118, 86), gloss=False, crown=0.9)
    # open mouth: shaded far wall, then clear sake standing below the lip
    mouth = ell(92, 78.5, 22.5, 6.2)
    I(g, mouth, "#8E9AD0")
    I(g, ell(92, 82.5, 22.5, 6), "#D4ECFF", clip=mouth)
    I(g, "M 79 81.5 Q 86 84 94 83.5", "#FFFFFF", w=1.8, op=0.95, clip=mouth)


@sym("1f37e", "bottle with popping cork: a tilted dark green champagne bottle with a gold foil neck and a cream label with gold trim, a cork flying off the top right ahead of four arcing jets of golden champagne and flying drops")
def _(g):
    rot = R(30, 52, 76)
    g.xf = rot
    bottle = "M 38 56 C 38 42 44 36 44 24 L 44 18 L 60 18 L 60 24 C 60 36 66 42 66 56 L 66 116 C 66 122 62 124 58 124 L 46 124 C 42 124 38 122 38 116 Z"
    P(g, bottle, "bottleg", sh=True, bbox=(38, 18, 66, 124), gloss=True, crown=0.7)
    P(g, rr(42, 14, 20, 32, 4), "foil", sh=False, bbox=(42, 14, 62, 46), gloss=True, crown=0.7)
    I(g, "M 43 60 L 43 116", "#FFFFFF", w=2.6, op=0.45)
    P(g, "M 30 74 H 72 V 104 H 30 Z", "cream2", sh=False, bbox=(40, 74, 68, 104), gloss=False, clip=bottle)
    I(g, Shape().disc(54, 89, 5), "#E38D1E", op=0.9)
    I(g, "M 30 78.5 H 72 M 30 99.5 H 72", "#E38D1E", w=1.5, op=0.7, clip=bottle)
    I(g, "M 42 40.5 L 62 40.5", "#A64E29", w=1.5, op=0.45, clip=rr(42, 14, 20, 32, 4))
    g.xf = None
    mx, my = apply(rot, 52, 14)                         # bottle mouth
    # champagne bursts out as jets of liquid that fan from the neck, arc over under their own weight and break into drops
    jets = (((0, 0), (12, -11), (26, -13), (39, 1), 17), ((0, 0), (4, -16), (8, -30), (22, -36), 15), ((0, 0), (14, -6), (28, -2), (32, 16), 14), ((0, 0), (-3, -12), (-8, -26), (-20, -26), 12))
    for p0, p1, p2, p3, w in jets:
        q = [(mx + x, my + y) for x, y in (p0, p1, p2, p3)]
        P(g, ribbon_d([bez(*q, k / 12) for k in range(13)], w, 4.6), "beer", sh=False, bbox=(mx - 26, my - 40, mx + 42, my + 20), gloss=False, crown=0.8)
        m = [bez(*q, t) for t in (0.12, 0.35, 0.6, 0.85)]
        I(g, catmull(m), "#FFFFFF", w=2.4, op=0.75)
    for x, y, r_ in ((44, 0, 4), (30, -42, 3.6), (36, 24, 3.6), (-27, -23, 3.2), (17, -42, 2.6), (42, 12, 2.6), (-14, -34, 2.4), (47, -9, 2.6)):
        P(g, circ(mx + x, my + y, r_), "beer", sh=False, bbox=(mx + x - r_, my + y - r_, mx + x + r_, my + y + r_), gloss=True)
    cx, cy = mx + 36, my - 27                           # the cork leads the burst along the bottle axis
    g.xf = R(38, cx, cy)
    P(g, rr(cx - 7, cy - 9, 14, 17, 4), "wood", sh=True, bbox=(cx - 7, cy - 9, cx + 7, cy + 9), gloss=True)
    P(g, rr(cx - 8.5, cy - 12, 17, 7, 3.4), "wood", sh=False, bbox=(cx - 9, cy - 12, cx + 9, cy - 5), gloss=False)
    g.xf = None
    P(g, spark_d(24, 26, 8, 1.4), "gold", sh=False, flat=True)
    P(g, spark_d(108, 98, 7, 1.4), "gold", sh=False, flat=True)


@sym("1f377", "wine glass: a stemmed wine glass with a rounded bowl holding deep red wine with a crimson surface ellipse, a slim stem, a round foot and white highlights")
def _(g):
    # tulip bowl: widest at the middle, narrowing toward the rim
    body = "M 40 10 L 88 10 C 98 30 100 56 86 70 C 78 78 50 78 42 70 C 28 56 30 30 40 10 Z"
    wine = "M 31 40 L 97 40 C 98 54 94 64 86 70 C 78 78 50 78 42 70 C 34 64 30 54 31 40 Z"
    P(g, wine, "redwine", sh=False, bbox=(30, 34, 98, 78), gloss=False, crown=0.9, clip=body)
    P(g, ell(64, 40, 33, 5), "redwine", sh=False, bbox=(31, 35, 97, 45), gloss=False, crown=0.0, flat=True, clip=body)
    I(g, Shape().stroke(ell(64, 40, 32, 4.4), 1.4), "#FF8DA0", op=0.7, clip=body)
    glass(g, body, 0.18, bbox=(30, 10, 100, 78), hem=False)
    I(g, open_rim(body), "#7A90D8", w=2.0, op=0.7)
    P(g, ell(64, 10, 24, 4), "glassw", op=0.4, hem=GL, sh=False, bbox=(40, 6, 88, 14), gloss=False, crown=0.2)
    I(g, ell(64, 10, 23.6, 3.4), "#7A90D8", w=1.6, op=0.42)
    P(g, rr(61, 76, 6, 34, 3), "glassw", op=0.6, hem=GL, sh=True, bbox=(61, 76, 67, 110), gloss=False)
    P(g, ell(64, 114, 30, 7), "glassw", op=0.6, hem=GL, sh=True, bbox=(34, 107, 94, 121), gloss=False)
    I(g, "M 44 18 C 38 36 40 54 50 66", "#FFFFFF", w=3.2, op=0.85)


@sym("1f378", "cocktail glass: a martini glass with a wide triangular bowl filled with a pink cocktail with a lit surface, a green olive on a wooden pick, a slim stem and a round foot")
def _(g):
    P(g, "M 22 24 L 106 24 L 64 74 Z", "pinkdrink", sh=False, bbox=(22, 24, 106, 74), gloss=False, crown=0.9)
    glass(g, "M 14 14 L 114 14 L 68 72 L 68 108 L 64 108 L 60 108 L 60 72 Z", 0.3, bbox=(14, 14, 114, 108))
    P(g, ell(64, 24, 41, 5), "pinkdrink", sh=False, bbox=(23, 19, 105, 29), gloss=False, crown=0.0, flat=True, op=0.85)
    P(g, ell(64, 14, 50, 5), "glassw", op=0.4, hem=GL, sh=False, bbox=(14, 9, 114, 19), gloss=False)
    P(g, rr(60, 70, 8, 40, 3), "glassw", op=0.6, hem=GL, sh=True, bbox=(60, 70, 68, 110), gloss=False)
    P(g, ell(64, 114, 30, 7), "glassw", op=0.6, hem=GL, sh=True, bbox=(34, 107, 94, 121), gloss=False)
    L(g, "M 84 4 L 56 44", 3.2, "wood", sh=True, flat=True)
    ball(g, 62, 40, 7, "olive", crown=0.6)
    I(g, Shape().disc(62, 40, 2.4), "#E8402E")
    I(g, "M 30 20 L 56 52", "#FFFFFF", w=3, op=0.8)


@sym("1f379", "tropical drink: a curvy hurricane glass filled with a layered orange-to-pink sunset drink, a segmented orange citrus slice on the left rim, a red cherry, a pink paper cocktail umbrella anchored inside the glass and a striped straw")
def _(g):
    L(g, "M 97 16 L 75 56", 2.8, "wood", sh=False, flat=True)
    body = "M 30 32 C 30 58 44 64 44 82 C 44 94 36 100 36 108 C 36 116 44 118 64 118 C 84 118 92 116 92 108 C 92 100 84 94 84 82 C 84 64 98 58 98 32 Z"
    drink = "M 32 46 C 34 60 46 68 46 82 C 46 94 38 100 38 108 C 38 114 46 116 64 116 C 82 116 90 114 90 108 C 90 100 82 94 82 82 C 82 68 94 60 96 46 Z"
    P(g, drink, "orangej", sh=False, bbox=(30, 46, 98, 116), gloss=False, crown=0.8)
    P(g, "M 38 88 C 40 96 38 104 38 108 C 38 114 46 116 64 116 C 82 116 90 114 90 108 C 90 102 88 96 86 88 C 70 97 54 97 38 88 Z", "pinkdrink", sh=False, bbox=(36, 86, 92, 118), gloss=False, crown=0.6, clip=drink)
    P(g, ell(64, 46, 32, 5.5), "orangej", sh=False, bbox=(32, 40, 96, 52), flat=True, op=0.9)
    glass(g, body, 0.14, bbox=(28, 32, 100, 118), hem=False)
    P(g, ell(64, 32, 34, 6), "glassw", op=0.25, hem=False, sh=False, bbox=(30, 26, 98, 38), gloss=False)
    I(g, open_rim(body), "#8FA6E8", w=1.9, op=0.55)
    I(g, ell(64, 32, 34, 6), "#8FA6E8", w=1.7, op=0.55)
    # the straw and the orange slice lie over clear glass and over the drink, so each casts one shadow per surface
    clear = "M 30 32 A 34 6 0 0 1 98 32 L 96 46 A 32 5.5 0 0 0 32 46 Z"
    full = drink + " " + arc(64, 46, 32, 270, -90, ry=5.5) + " Z"
    for d in (Shape().stroke("M 55 48 L 65 8", 5.2), circ(30, 32, 15.5)):
        cast(g, d, PAPER_SHADE, clear)
        cast(g, d, RAMPS["orangej"]["deep"], full)
    L(g, "M 55 48 L 65 8", 5.2, "tomato", sh=True, flat=False, shadow=None)
    bands = Shape()
    for t in (0.2, 0.42, 0.64, 0.86):
        x, y = 55 + 10 * t, 48 - 40 * t
        bands = bands + Shape().fill(rr(x - 2.2, y - 2.6, 4.4, 5.2, 0.2)).tf(R(-76, x, y))
    I(g, bands, "#FFFFFF", op=0.95)
    I(g, "M 88 27 C 89 22 93 20 99 21", "#2F7A55", w=2.2)
    ball(g, 87.5, 33, 7, "tomato", crown=0.6, shadow=PAPER_SHADE)
    P(g, "M 78 14 C 90 4 110 10 116 28 Q 104 20 96 22 Q 86 16 78 14 Z", "pink", sh=True, bbox=(78, 6, 116, 28), gloss=True)
    I(g, "M 101 11 L 96 22 M 101 11 L 87 17 M 101 11 L 108 23", "#B02E6E", w=1.4, op=0.55)
    g.xf = R(-28, 30, 32)
    P(g, circ(30, 32, 15.5), "orange", sh=True, shadow=None, bbox=(14, 16, 46, 48), gloss=True)
    P(g, circ(30, 32, 12.2), "white", sh=False, bbox=(18, 20, 42, 44), flat=True)
    P(g, circ(30, 32, 10.2), "orangej", sh=False, bbox=(20, 22, 40, 42), gloss=False, crown=0.6)
    for i in range(6):
        a = math.radians(i * 60)
        I(g, f"M 30 32 L {f(30 + 10.5 * math.cos(a))} {f(32 + 10.5 * math.sin(a))}", "#FFFDF0", w=1.6, op=0.9)
    I(g, Shape().disc(30, 32, 2.0), "#FFFDF0")
    g.xf = None
    I(g, "M 38 46 C 39 58 48 64 50 74", "#FFFFFF", w=3.2, op=0.8)


@sym("1f37a", "beer mug: a glass beer stein with a thick base and a loop handle, filled with golden amber beer with rising bubbles and a fluffy white foam head spilling over the rim")
def _(g):
    mug(g, 14, 22, 72, 96)


@sym("1f37b", "clinking beer mugs: two glass beer mugs tilted toward each other and clinking, golden beer and foamy heads with foam bubbles and two gold sparkles above them")
def _(g):
    g.xf = mm(R(14, 50, 80), S(-0.74, 0.74, 50, 80))
    I(g, rr(17, 30, 66, 90, 12), "#E6F2FF")
    mug(g, 17, 24, 66, 90)
    g.xf = mm(R(-14, 80, 80), S(0.74, 0.74, 80, 80))
    # an opaque backing hides the rear mug behind the front one; the rear gets it too so both bases match
    I(g, rr(47, 30, 66, 90, 12), "#E6F2FF")
    mug(g, 47, 24, 66, 90)
    g.xf = None
    for x, y, r in ((64, 24, 4), (56, 14, 3), (74, 16, 3), (64, 8, 2.4)):
        I(g, Shape().disc(x, y, r), "#FFFFFF")
        I(g, Shape().ring(x, y, r + 0.6, 1), "#E8C890", op=0.8)
    for x, y in ((50, 34), (80, 32)):
        P(g, spark_d(x, y, 5, 1.2), "gold", sh=False, flat=True)


@sym("1f942", "clinking glasses: two tilted champagne flutes meeting at the top, pale golden sparkling wine with rising bubbles and a spray of gold sparkles above where the glasses touch")
def _(g):
    for s in (-1, 1):
        cx = 64 + s * 30
        g.xf = R(-s * 12, cx, 112)
        flute(g, cx, 28, 80, 30, 22, 0.75)
        stem = rr(cx - 2.5, 80, 5, 26, 2)
        foot = ell(cx, 110, 15, 4)
        P(g, stem, "glassw", op=0.6, hem=False, sh=True, bbox=(cx - 2.5, 80, cx + 2.5, 106), gloss=False)
        I(g, stem, "#8FA6E8", w=1.5, op=0.55)
        P(g, foot, "glassw", op=0.6, hem=False, sh=True, bbox=(cx - 15, 106, cx + 15, 114), gloss=False)
        I(g, foot, "#8FA6E8", w=1.6, op=0.55)
        bubbles(g, [(cx - 3, 70), (cx + 4, 58), (cx - 2, 46), (cx + 3, 40)], 1.6)
        I(g, f"M {cx - 8} 34 L {cx - 5} 62", "#FFFFFF", w=2.8, op=0.85)
        g.xf = None
    for x, y, r in ((64, 16, 8), (50, 8, 4.5), (80, 8, 4.5)):
        P(g, spark_d(x, y, r, 1.5), "gold", sh=False, flat=True)


@sym("1f943", "tumbler glass: a short heavy-bottomed whisky tumbler filled with amber liquor and two clear ice cubes, with a thick glass base, a bright rim ellipse and a vertical highlight")
def _(g):
    body = "M 22 30 L 106 30 L 98 112 C 97 118 93 120 88 120 L 40 120 C 35 120 31 118 30 112 Z"
    P(g, "M 25 50 L 103 50 L 98.8 95 C 98 101 95 104 89 104 L 39 104 C 33 104 30 101 29.2 95 Z", "whisky", sh=False, bbox=(22, 40, 106, 108), gloss=False, crown=0.8)
    P(g, ell(64, 50, 38, 6), "champ", sh=False, bbox=(25, 44, 103, 56), flat=True, op=0.9)
    for x, y, a in ((48, 64, -10), (78, 72, 14)):
        g.xf = R(a, x, y)
        P(g, rr(x - 14, y - 12, 28, 26, 5), "ice", sh=False, hem=GL, bbox=(x - 14, y - 12, x + 14, y + 14), gloss=True, crown=0.9, op=0.88)
        I(g, f"M {x - 14} {y - 5} L {x + 7} {y - 5} L {x + 7} {y + 14} M {x + 7} {y - 5} L {x + 13} {y - 11}", GL, w=1.6, op=0.6, clip=rr(x - 14, y - 12, 28, 26, 5))
        g.xf = None
    glass(g, body, 0.12, bbox=(22, 30, 106, 120), hem=False)
    P(g, ell(64, 30, 42, 7), "glassw", op=0.4, hem=GL, sh=False, bbox=(22, 23, 106, 37), gloss=False)
    I(g, open_rim(body), "#7A90D8", w=2.2, op=0.7)
    I(g, ell(64, 30, 42, 7), "#7A90D8", w=2, op=0.7)
    I(g, "M 34 40 L 38 96", "#FFFFFF", w=4, op=0.85)


@sym("1fad7", "pouring liquid: a tipped glass jug of blue water with a pointed spout and a handle at the upper left pouring a long glossy blue ribbon of liquid in a smooth arc into a clear tumbler at the lower right, which is part full with a rippling surface, and three round droplets")
def _(g):
    # pitcher authored upright with its spout at (70, 8), then tipped 55 degrees about that spout onto the stream
    ca, sa = math.cos(math.radians(55)), math.sin(math.radians(55))

    def pour(d):
        nums = iter(re.findall(r"[A-Z]|-?[\d.]+", d))
        out = []
        for t in nums:
            if t.isalpha():
                out.append(t)
                continue
            u, v = float(t) - 70, float(next(nums)) - 8
            out.append(f"{f(70 + .85 * (u * ca - v * sa))} {f(50 + .85 * (u * sa + v * ca))}")
        return " ".join(out)
    jug = pour("M 20 12 L 54 12 C 60 12 64 8 70 8 C 70 14 63 17 60 24 C 66 36 70 48 66 61 C 63 69 57 73 50 73 L 28 73 C 20 73 14 69 12 61 C 8 48 12 34 18 24 C 19 20 20 16 20 12 Z")
    handle = pour("M 17 25 C -6 22 -6 60 13 58")
    P(g, Shape().stroke(handle, 7), "glassw", op=0.75, hem=GL, sh=False, bbox=(0, 0, 40, 50), crown=0.2, gloss=False)
    I(g, handle, "#8FA6E8", w=7, op=0.55)
    I(g, handle, "#E9F8FF", w=3.4)
    glass(g, jug, 0.45, bbox=(4, 6, 74, 76))
    # the water stays level however far the jug is tipped, and reaches the spout
    P(g, jug, "water", sh=False, bbox=(4, 34, 74, 76), gloss=False, crown=0.8, op=0.92, clip="M 0 39 L 128 39 L 128 128 L 0 128 Z")
    I(g, "M 0 39.5 L 128 39.5", "#B0F3FF", w=2.4, clip=jug)
    I(g, jug, "#7A90D8", w=2.4, op=0.85)
    I(g, pour("M 55 12 C 60 12 64 8 70 8"), "#5C74C8", w=3)
    tbody = "M 58 72 L 120 72 L 111 113 C 110 118 106 121 101 121 L 77 121 C 72 121 68 118 67 113 Z"
    P(g, "M 65 96 L 113 96 L 109 113 C 108 118 104 120 99 120 L 79 120 C 74 120 70 118 69 113 Z", "water", sh=False, bbox=(64, 92, 114, 121), gloss=False, crown=0.8)
    P(g, ell(89, 96, 24, 4.5), "water", sh=False, bbox=(65, 91, 113, 101), crown=0.95)
    ribbon = "M 67 47 C 82 46 93 62 93 97 C 93 99 84 99 84 97 C 84 70 78 57 68 53 C 65 51 65 47.5 67 47 Z"
    P(g, ribbon, "water", sh=True, bbox=(67, 46, 93, 124), gloss=False, crown=0.75)
    I(g, "M 71 50 C 82 53 88 68 88.5 94", "#E6FCFF", w=2.2, op=0.85)
    I(g, Shape().stroke(arc(89, 96, 21, 0, 360, ry=4), 1.8), "#E0FBFF", op=0.9)
    for x, y, r in ((74, 85, 3.6), (103, 86, 3.2), (101, 62, 3)):
        P(g, circ(x, y, r), "water", sh=False, bbox=(x - r, y - r, x + r, y + r))
        I(g, Shape().disc(x - r * .3, y - r * .3, r * .3), "#FFFFFF", op=0.95)
    glass(g, tbody, 0.22, bbox=(58, 72, 120, 121), hem=False)
    P(g, ell(89, 72, 31, 5), "glassw", op=0.35, hem=False, sh=False, bbox=(58, 67, 120, 77), gloss=False)
    I(g, open_rim(tbody), "#8FA6E8", w=1.9, op=0.55)
    I(g, ell(89, 72, 31, 5), "#8FA6E8", w=1.6, op=0.55)
    I(g, "M 66 80 L 72 111", "#FFFFFF", w=2.8, op=0.82)


@sym("1f964", "cup with straw: a takeaway soda cup with a domed lid, a red and yellow striped bent straw and a tapered white body with a red wave band and a cream disc on it, with condensation droplets")
def _(g):
    P(g, "M 22 44 L 106 44 L 96 113 C 95 118 91 120 86 120 L 42 120 C 37 120 33 118 32 113 Z", "white", hem=True, sh=True, bbox=(22, 44, 106, 120), gloss=False, crown=0.8)
    P(g, "M 26 70 Q 44 60 64 70 Q 84 80 102 70 L 98 100 Q 82 110 64 100 Q 46 90 30 100 Z", "redware", sh=False, bbox=(26, 60, 102, 110), gloss=True, crown=0.8)
    P(g, ell(64, 83, 11, 10.5), "cream2", sh=False, bbox=(53, 72, 75, 94), gloss=False, flat=True, op=0.92)
    P(g, rr(16, 34, 96, 12, 6), "lidplastic", hem=True, sh=True, bbox=(16, 34, 112, 46), gloss=True)
    P(g, "M 30 34 C 30 18 46 16 64 16 C 82 16 98 18 98 34 Z", "lidplastic", hem=True, sh=True, bbox=(30, 16, 98, 34), gloss=True, crown=0.9)
    I(g, ell(66, 22, 6.2, 2.2), "#5C678F", op=0.6)
    L(g, "M 66 22 L 77 7 L 106 7", 6.2, "yellow", sh=True, flat=False, shadow=PAPER_SHADE)
    # square-cut bands at an even pitch on both legs of the straw (round caps read as pills)
    bands = Shape()
    for x, y, a in ((69.2, 17.6, -53.7), (74, 11.1, -53.7), (84, 7, 0), (92, 7, 0), (100, 7, 0)):
        bands = bands + Shape().fill(rr(x - 2, y - 3.1, 4, 6.2, 0.2)).tf(R(a, x, y))
    I(g, bands, "#E8402E", op=0.95)
    # condensation: tiny teardrops with a highlight, not flat dots
    for x, y in ((40, 54), (88, 56), (86, 111), (38, 106)):
        I(g, Shape().fill(ell(x, y, 1.8, 2.6)), "#C8D4F8", op=0.9)
        I(g, Shape().disc(x - 0.6, y - 0.8, 0.7), "#FFFFFF", op=0.9)


@sym("1f9cb", "bubble tea: a clear plastic cup of creamy brown milk tea with a layer of black tapioca pearls at the bottom, a sealed dome lid and a wide pink straw poking out")
def _(g):
    P(g, "M 26 42 L 102 42 L 94 112 C 93 118 89 120 84 120 L 44 120 C 39 120 35 118 34 112 Z", "milktea", sh=False, bbox=(26, 42, 102, 120), gloss=False, crown=0.8)
    # both straw parts are cut square at the lid line: round ends overlap there as a darker pill
    P(g, Shape().stroke("M 72.8 36 L 64 102", 9.0), "pinkdrink", sh=False, flat=True, op=0.58, clip="M 0 40 L 128 40 L 128 128 L 0 128 Z")
    import random
    rnd = random.Random(9)
    pearls = [(42, 110), (55, 112), (68, 111), (82, 110), (48, 101), (61, 102), (75, 101), (88, 101), (54, 92), (70, 93), (83, 91), (44, 93), (63, 84)]
    for x, y in pearls:
        x, y = x + rnd.uniform(-1.5, 1.5), y + rnd.uniform(-1.5, 1.5)
        ball(g, x, y, 6.2, "boba2", crown=0.6, sh=False)
    P(g, "M 26 42 L 102 42 L 100 56 L 28 56 Z", "foam", sh=False, bbox=(26, 42, 102, 56), gloss=False, op=0.62)
    cbody = "M 22 38 L 106 38 L 96 112 C 95 118 91 122 86 122 L 42 122 C 37 122 33 118 32 112 Z"
    glass(g, cbody, 0.22, bbox=(22, 38, 106, 122))
    I(g, cbody, "#8FA6E8", w=1.9, op=0.55)
    P(g, Shape().stroke("M 71 48 L 75 23", 9.0), "pinkdrink", sh=False, flat=True, op=0.72, clip="M 0 0 L 128 0 L 128 40 L 0 40 Z")
    dome = "M 22 40 C 22 22 40 18 64 18 C 88 18 106 22 106 40 Z"
    P(g, dome, "glassw", op=0.45, hem=False, sh=True, bbox=(22, 18, 106, 40), gloss=False, crown=0.8)
    I(g, dome, "#8FA6E8", w=1.8, op=0.55)
    I(g, ell(75, 22, 6.2, 2.2), "#5C678F", op=0.55)
    L(g, "M 75 22 L 79 7", 9.2, "pinkdrink", sh=True, flat=False, shadow=PAPER_SHADE)
    I(g, "M 73.5 21 L 77 9", "#FFD4E6", w=2.2, op=0.85)
    I(g, "M 34 28 C 40 24 50 22 60 22", "#FFFFFF", w=3, op=0.9)
    I(g, "M 32 52 L 38 100", "#FFFFFF", w=3.6, op=0.8)


@sym("1f9c3", "beverage box: an orange juice carton at a tilt with a lit front face showing an orange fruit with a leaf, a white label band, a deeper right side face with a folded carton flap, a slanted top plane and a bent pink straw")
def _(g):
    # box in 3/4: front (lit), side (shade), top (brightest, flat parallelogram)
    top = [(22, 40), (72, 24), (110, 36), (60, 52)]
    front = [(22, 40), (60, 52), (60, 120), (22, 108)]
    side = [(60, 52), (110, 36), (110, 102), (60, 120)]
    # crisp inner folds, rounded only on the outer silhouette: separately rounded faces left white gaps at the corners
    box = rpoly([(22, 40), (72, 24), (110, 36), (110, 102), (60, 120), (22, 108)], 4)
    P(g, box, "orangej", sh=True, bbox=(22, 40, 60, 120), gloss=False, crown=0.7)
    P(g, poly_d(side), "orangeside", sh=False, bbox=(60, 36, 110, 120), gloss=False, crown=0.4, clip=box)
    P(g, poly_d(top), "orangetop", sh=False, bbox=(22, 24, 110, 52), gloss=False, flat=True, clip=box)
    # folded-down ear of the carton
    I(g, "M 60 52 L 85 59 L 107.6 38.3", "#8E2E2A", w=1.5, op=0.4, clip=poly_d(side))
    # white label band wrapping front + side
    I(g, poly_d([(22, 62), (60, 74), (60, 102), (22, 90)]), "#FFF6E8", op=0.95)
    I(g, poly_d([(60, 74), (110, 58), (110, 86), (60, 102)]), "#F2DCC8", op=0.95)
    ball(g, 41, 82, 9.5, "orange", crown=0.6, sh=False)
    leaf2(g, 41, 72, 51, 67, 3.6, "leaf", sh=False, vein=False)
    I(g, ell(70, 36, 4.6, 2), "#8F1245", op=0.75)
    L(g, "M 70 36 L 77 12 L 104 10", 5.4, "pinkdrink", sh=True, flat=False)


@sym("1f9c9", "mate: a round brown calabash gourd with a silver rim band, filled with green yerba mate leaves, with a silver bombilla straw angled out of the top and a dark band with two cream lines around the gourd")
def _(g):
    # round gourd body, narrowing to a neck at the mouth
    gourd = "M 40 44 C 22 52 16 74 20 92 C 26 112 44 120 64 120 C 84 120 102 112 108 92 C 112 74 106 52 88 44 Z"
    P(g, gourd, "wood", sh=True, bbox=(16, 44, 112, 120), gloss=True, crown=0.8)
    band = "M 10 76 Q 64 92 118 76 L 118 89 Q 64 105 10 89 Z"
    I(g, band, "#8A4E2C", clip=gourd)
    I(g, "M 10 79 Q 64 95 118 79", "#F2D2A0", w=2.2, clip=gourd)
    I(g, "M 10 86 Q 64 102 118 86", "#F2D2A0", w=2.2, clip=gourd)
    # metal rim band around the mouth, yerba heaped above it
    P(g, ell(64, 44, 26, 7), "tin", sh=False, bbox=(38, 37, 90, 51), gloss=True, crown=0.9)
    P(g, "M 40 44 C 42 30 54 24 64 24 C 76 24 86 32 88 44 C 76 48 52 48 40 44 Z", "yerba", sh=True, bbox=(40, 24, 88, 48), gloss=False, crown=0.6)
    # bombilla: metal straw with a flattened mouthpiece, darker metal so it holds on white
    L(g, "M 62 40 L 98 8", 4.6, "cutlery", sh=True, flat=False)
    P(g, Shape().fill(ell(99, 7, 5.4, 2.6)).tf(R(-42, 99, 7)), "cutlery", sh=False, bbox=(93, 2, 105, 12), gloss=True)
    I(g, "M 66 34 L 95 9", "#FFFFFF", w=1.4, op=0.7)
    # chopped leaf and stem, some of it over the foot of the straw so the straw is buried
    for col, op, flecks in (("#2A5A3A", 0.55, ((53, 33, 40), (64.5, 27.5, -20), (81, 36, 60), (46, 41, -30), (73, 42.5, 15), (55, 37, -55))),
                            ("#C8FA75", 0.9, ((49, 37, -35), (59, 30, 25), (75, 35.5, 50), (82, 41, -15), (53.5, 42.5, 10), (61, 41.5, -20), (68, 38, 70)))):
        s = Shape()
        for i, (x, y, a) in enumerate(flecks):
            s = s + Shape().fill(ell(x, y, 2.3 + 0.35 * (i % 3), 1.1 + 0.2 * (i % 2))).tf(R(a, x, y))
        I(g, s, col, op=op)


def cube(g, x, y, s, ramp="ice", glints=True):
    dx, dy = s * 0.36, s * 0.3
    hm = "#6A84D8" if ramp != "ice" else GL
    # whole-cube silhouette first, so no white gap opens where the three rounded faces meet
    P(g, rpoly([(x, y), (x + dx, y - dy), (x + s + dx, y - dy), (x + s + dx, y + s - dy), (x + s, y + s), (x, y + s)], 5), ramp, sh=False,
      bbox=(x, y - dy, x + s + dx, y + s), gloss=False, crown=0.0)
    P(g, rpoly([(x, y), (x + dx, y - dy), (x + s + dx, y - dy), (x + s, y)], 3), ramp, sh=False, hem=hm, bbox=(x, y - dy, x + s + dx, y), gloss=False, crown=0.9, op=0.8)
    P(g, rpoly([(x + s, y), (x + s + dx, y - dy), (x + s + dx, y + s - dy), (x + s, y + s)], 3), ramp, sh=False, hem=hm, bbox=(x + s, y - dy, x + s + dx, y + s), gloss=False, crown=0.0, flat=True, op=0.9)
    P(g, rr(x, y, s, s, 6), ramp, sh=True, hem=hm, bbox=(x, y, x + s, y + s), gloss=True, crown=0.9, op=0.88)
    if not glints:
        return
    I(g, f"M {x + 5} {y + 6} L {x + 5} {y + s * 0.5}", "#FFFFFF", w=3, op=0.95)
    dots(g, [(x + s * 0.66, y + s * 0.72), (x + s * 0.76, y + s * 0.58)], s * 0.035, "#FFFFFF", 0.8)


@sym("1f9ca", "ice: two glassy pale-blue ice cubes at a tilt, the larger one in front with a lit top face, a deeper side face, a soft periwinkle hem and bright white highlights and small trapped bubbles")
def _(g):
    cube(g, 62, 34, 38, "icecube", glints=False)     # the front cube would cut them into stray specks
    cube(g, 18, 58, 54, "icecube")
