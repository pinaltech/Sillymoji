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
    L = [VB(0, 1 / 3, "green"), VB(2 / 3, 1, "red")] + heraldry.mexican_eagle(*P(0.5, 0.5), 1.02)
    return ("a vertical tricolor of emerald, pearl white and crimson-red with an amber eagle in left-facing profile, wings raised and a green snake in its beak, perched on a prickly pear above an open green wreath on the white band", L, "pearl")


@fix("1f3f4-e0067-e0062-e0077-e006c-e0073-e007f", "Wales")
def wales():
    cx, cy = P(0.5, 0.5)
    K = 1.20
    u = lambda x, y: (cx + x * K, cy + y * K + 3.5)
    L = [(rect(0, Y_MID(), 130, flaglib.Y0 + flaglib.H + 12), "green", None)]
    wing = dens([u(-2, -4), u(-6, -18), u(0, -13), u(2, -24), u(6, -14), u(11, -22), u(12, -11), u(18, -15), u(14, -2)], 1.0)
    L.append((wing, "red", ("red", 1.6)))
    torso = cr([u(-8, -2), u(0, -5), u(9, -3), u(14, 3), u(8, 9), u(-3, 9), u(-9, 4), u(-8, -2), u(0, -5)], 8)
    L.append((torso, "red", ("red", 3.0)))
    L.append(line([u(-5, 0), u(-11, -5), u(-16, -10), u(-16, -16)], "red", 6.4, True))
    L.append((dens([u(-15, -19), u(-22, -22), u(-31, -19), u(-32, -16.5), u(-25, -16.5), u(-19, -14), u(-15, -14.5)], 1.0), "red", ("red", 1.6)))
    L.append((dens([u(-32, -16), u(-25, -14), u(-20, -12.4), u(-24, -13), u(-31, -14.4)], 1.0), "red", ("red", 1.0)))
    L.append((dens([u(-17, -21), u(-13, -28), u(-14.4, -20)], 1.0), "red", ("red", 0.8)))
    L.append((dens([u(-14, -20), u(-8, -25), u(-11, -18)], 1.0), "red", ("red", 0.8)))
    L.append(line([u(11, 3), u(19, 8), u(26, 4), u(24, -4), u(30, -8), u(34, -4)], "red", 3.4, True))
    L.append((dens([u(30, -8), u(35, -12), u(36, -5)], 1.0), "red", ("red", 1.0)))
    for pts in ([(-6, 7), (-12, 8), (-16, 3)], [(-3, 8), (-7, 13), (-12, 14)], [(7, 8), (9, 14), (5, 17)], [(11, 6), (15, 12), (12, 16)]):
        L.append(line([u(*p) for p in pts], "red", 3.0, True))
    L.append(line([u(-31, -15.6), u(-35, -14), u(-37, -17)], "red", 1.4, True))
    for x in (-6, -1, 4, 9):
        L.append((dens([u(x, -5 + 0.2 * x), u(x + 2, -9 + 0.2 * x), u(x + 4, -5 + 0.2 * x)], 0.8), "red", ("red", 0.4)))
    for tx, ty in ((2, -22), (9, -20), (-4, -16), (16, -14)):
        L.append(line([u(2, -4), u(tx, ty)], "pearl", 0.5))
    L.append((circ(*u(-23.2, -19.4), 1.0, 12), "pearl", None))
    return ("a pearl-white upper half and an emerald-green lower half with a crimson-red dragon passant: a horned head with open jaws and forked tongue, a spined back, raised wing with struts, four clawed legs and a long tail ending in an arrow tip", L, "pearl")


def Y_MID():
    return flaglib.Y0 + flaglib.H / 2


@fix("1f1f9-1f1f2", "Turkmenistan")
def turkmenistan():
    X0, Y0, W, H = flaglib.X0, flaglib.Y0, flaglib.W, flaglib.H
    g1 = (X0 + W * 0.09, X0 + W * 0.25)
    octg = lambda x, y, r: [(x + r * math.cos(math.radians(22.5 + 45 * i)), y + r * math.sin(math.radians(22.5 + 45 * i))) for i in range(8)]
    L = [(rect(g1[0], 0, g1[1], 130), "red", None)]
    for fy in (0.2, 0.5, 0.8):
        L.append((dens(octg((g1[0] + g1[1]) / 2, Y0 + H * fy, 6.2), 1.5), "wine", ("wine", 0.6)))
        L.append((circ((g1[0] + g1[1]) / 2, Y0 + H * fy, 1.7, 16), "gold", None))
    # Waxing white crescent opening upper-left (rotated -140 deg from +x)
    xc, yc = X0 + W * 0.49, Y0 + H * 0.27
    raw_c = flaglib.crescent((0, 0), 9.2, (3.2, 0), 7.6)
    ca, sa = math.cos(math.radians(-140)), math.sin(math.radians(-140))
    cres = [(xc + x * ca - y * sa, yc + x * sa + y * ca) for x, y in raw_c]
    L.append((dens(cres, 1.0), "pearl", ("pearl", 0.6)))
    # Five white stars to the left of the crescent (between carpet stripe and crescent)
    for sx, sy in ((41.8, 38.5), (41.8, 46.8), (48.0, 35.8), (48.0, 43.0), (48.0, 50.2)):
        L.append((flaglib.star(sx, sy, 2.1, 0), "pearl", ("pearl", 0.4)))
    return ("an emerald cloth with a crimson carpet band of wine-red guls near the hoist, and five small white stars beside an upper-left-opening white crescent in the upper field", L, "green")


def run(only):
    for stem, (nm, fn) in FIX.items():
        if only and not any(o in nm.lower() for o in only):
            continue
        desc, layers, base = fn()
        layers = emblem.settle(stem, layers)
        title = f"Flag: {nm} ({A.title_codes(stem)})"
        full = f"Sillymoji flag of {nm} emoji: a softly waving cloth with {desc}, with satin wave overlay and periwinkle hem.".replace("&", "and")
        flaglib.build(stem, title, full, layers, keys_used(layers, base), base=base)
    print("flags written:", len(FIX) if not only else "selected")


if __name__ == "__main__":
    run([a.lower() for a in sys.argv[1:]])
