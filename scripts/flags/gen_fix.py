"""Second-pass flags: Mexico and Wales (their first-batch generators in ref_flags_*.py are not runnable any more).

Usage: python3 gen_fix.py [mexico|wales]   (no args = both).  Writes src/10-flags/<stem>.svg via flaglib.build().
Re-run `python3 gen_lane_A.py 1f1e6-1f1f1 1f1e6-1f1f6 1f1e7-1f1f9` for the Albania / Antarctica / Bhutan redraws.
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gen_lane_A as A
import emblem
import flaglib
import heraldry
from gen_lane_A import P, poly, line, sm, circ, ell, dens, cr, VB, HB, rect, keys_used

FIX = {}


def fix(stem, name):
    def deco(fn):
        FIX[stem] = (name, fn)
        return fn
    return deco


@fix("1f1f2-1f1fd", "Mexico")
def mexico():
    L = [VB(0, 1 / 3, "green"), VB(2 / 3, 1, "red")] + heraldry.mexican_eagle(*P(0.5, 0.5), 0.94)
    return ("a vertical tricolor of emerald, pearl white and crimson-red with a brown eagle in left-facing profile on the white band, its wings raised, a green snake in its gold beak and claw, perched on a prickly pear above an open green wreath", L, "pearl")


@fix("1f3f4-e0067-e0062-e0077-e006c-e0073-e007f", "Wales")
def wales():
    cx, cy = P(0.5, 0.5)
    k = 0.178
    u = lambda pts: [(cx + x * k, cy + y * k) for x, y in pts]
    limb = lambda pts, w: line(u(pts), "red", w, True)
    L = [(rect(0, Y_MID(), 130, flaglib.Y0 + flaglib.H + 12), "green", None)]
    # tail first: it curls up from the rump and ends in an arrow head
    L.append(limb([(150, 20), (205, 14), (232, -14), (222, -44), (190, -48), (180, -28), (200, -16), (228, -32), (238, -72)], 2.8))
    L.append(poly(u([(256, -128), (264, -52), (240, -70), (212, -62)]), "red", ("red", 0.8), 1.0))
    trunk = [(-66, -120), (-52, -80), (-30, -40), (30, -20), (100, -18), (158, 0), (178, 26), (164, 48), (110, 42), (30, 50), (-50, 70), (-120, 66), (-150, 20), (-150, -30), (-130, -70), (-118, -100)]
    L.append(poly(sm(u(trunk), 5), "red", ("red", 0.8)))
    head = [(-212, -112), (-192, -126), (-160, -132), (-130, -142), (-100, -142), (-76, -166), (-56, -164), (-60, -140), (-52, -104), (-70, -84), (-118, -78), (-168, -86), (-172, -94), (-126, -100), (-176, -110), (-204, -106)]
    L.append(poly(u(head), "red", ("red", 0.8), 1.0))
    L.append(limb([(-140, -96), (-190, -94), (-226, -100)], 1.4))
    L.append(poly(u([(-250, -122), (-218, -112), (-222, -84)]), "red", ("red", 0.6), 1.0))
    wing = [(-60, 30), (-30, -30), (-18, -74), (36, -126), (104, -160), (94, -134), (98, -112), (146, -128), (200, -138), (168, -108), (154, -78), (158, -52), (156, -30), (122, -36), (90, -28), (70, -6), (62, 18), (30, 14), (0, 40)]
    L.append(poly(u(wing), "red", ("red", 0.8), 1.0))
    for tip in ((98, -112), (154, -78), (90, -28)):
        L.append(line(u([(-8, -62), tip]), "wine", 1.0))
    L.append(line(u([(-60, 34), (-30, -26), (-8, -62)]), "wine", 1.0))
    leg = lambda pts, foot, w=4.2: [limb(pts, w), limb(foot, 2.6)]
    L += leg([(-130, 14), (-190, 14), (-222, -10), (-226, -44)], [(-250, -60), (-228, -42), (-206, -64)])
    L += [limb([(-228, -42), (-230, -70)], 2.2)]
    L += leg([(-110, 50), (-130, 84), (-138, 130)], [(-186, 146), (-156, 134), (-124, 144)])
    L += leg([(40, 44), (88, 78), (50, 126)], [(-6, 142), (26, 130), (58, 140)])
    L += leg([(150, 30), (200, 66), (186, 128)], [(134, 144), (166, 132), (198, 142)])
    L.append((circ(*u([(-134, -126)])[0], 0.9, 12), "pearl", None))
    return ("a pearl-white upper half and an emerald-green lower half with a crimson-red dragon passant: an eared head with open jaws and arrow-tipped tongue, a raised scalloped wing, one forepaw lifted, clawed feet and a curling tail ending in an arrow tip", L, "pearl")


def Y_MID():
    return flaglib.Y0 + flaglib.H / 2


@fix("1f1f9-1f1f2", "Turkmenistan")
def turkmenistan():
    X0, Y0, W, H = flaglib.X0, flaglib.Y0, flaglib.W, flaglib.H
    x0, x1 = X0 + W * 0.12, X0 + W * 0.30
    mx = (x0 + x1) / 2
    L = [(rect(x0, 0, x1, 130), "red", None)]
    for i in range(5):
        y = Y0 + H * (0.11 + 0.195 * i)
        gul = [(-3.4, -5), (3.4, -5), (7, -2), (7, 2), (3.4, 5), (-3.4, 5), (-7, 2), (-7, -2)]
        L.append((dens([(mx + a, y + b) for a, b in gul], 1.5), "wine", ("wine", 0.6)))
        L.append((ell(mx, y, 2.4, 1.6), "gold", None))
    xc, yc = X0 + W * 0.507, Y0 + H * 0.24
    ca, sa = math.cos(math.radians(-145)), math.sin(math.radians(-145))
    cres = [(xc + x * ca - y * sa, yc + x * sa + y * ca) for x, y in flaglib.crescent((0, 0), 9.0, (2.8, 0), 7.7)]
    L.append((dens(cres, 1.0), "pearl", ("pearl", 0.6)))
    for fx, fy in ((0.405, 0.105), (0.449, 0.142), (0.405, 0.178), (0.361, 0.214), (0.405, 0.251)):
        L.append((flaglib.star(X0 + W * fx, Y0 + H * fy, 2.1, 0), "pearl", ("pearl", 0.4)))
    return ("an emerald field with a crimson carpet band of five wine-red guls near the hoist, and five small white stars beside an upper-left-opening white crescent in the upper field", L, "green")


def run(only):
    for stem, (nm, fn) in FIX.items():
        if only and not any(o in nm.lower() for o in only):
            continue
        desc, layers, base = fn()
        layers = emblem.settle(stem, layers)
        title = f"Flag: {nm} ({A.title_codes(stem)})"
        full = f"Sillymoji flag of {nm} emoji: a softly waving cloth with {desc}, with soft wave shading and periwinkle hem.".replace("&", "and")
        flaglib.build(stem, title, full, layers, keys_used(layers, base), base=base)
    print("flags written:", len(FIX) if not only else "selected")


if __name__ == "__main__":
    run([a.lower() for a in sys.argv[1:]])
