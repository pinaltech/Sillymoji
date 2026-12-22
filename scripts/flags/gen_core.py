"""Core flags: the first batch (UK, US, China, Germany, India, ...) that lanes A and B do not list.

Usage: python3 gen_core.py [stem-or-name-substring ...]   (no args = all)
"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import emblem
import flaglib
import heraldry
from flaglib import X0, Y0, W, H, circ, crescent, dens, fx, fy, hband, rect, rrect, star, sun, tri, ujack, vband
from gen_lane_A import keys_used, title_codes

flaglib.GRAD["lapis"] = ["#2EA6FF", "#2B67F3", "#2D32A6"]

CX, CY = X0 + W / 2, Y0 + H / 2
T = H / 3
CORE = {}


def flag(stem, name, subject=None):
    def deco(fn):
        CORE[stem] = (name, subject or name, fn)
        return fn
    return deco


def cross(w, key):
    return [(rect(0, CY - w / 2, 130, CY + w / 2), key, None), (rect(CX - w / 2, 0, CX + w / 2, 130), key, None)]


ARMS = [(-1, -1), (1, -1), (1, 1), (-1, 1)]


def saltire(hw, key, off=0.0):
    """Four arms from the centre to the corners; `off` slides each arm sideways for the counterchanged red."""
    out = []
    for dx, dy in ARMS:
        vx, vy = dx * W / 2, dy * H / 2
        length = math.hypot(vx, vy)
        ox, oy = vy / length * off, -vx / length * off
        ex, ey = CX + vx / length * 200, CY + vy / length * 200
        out.append((dens(flaglib.band(CX + ox, CY + oy, ex + ox, ey + oy, hw), 2.0), key, None))
    return out


@flag("1f1f7-1f1fa", "Russia")
def _():
    return "a softly waving cloth with pearl-white, cobalt-blue and crimson-red horizontal stripes", [hband(1, "cobalt"), hband(2, "red")], "pearl"


@flag("1f1fa-1f1e6", "Ukraine")
def _():
    return "a softly waving cloth with a sky-cobalt blue upper half and a sunny gold lower half", [hband(0, "sky", 2), hband(1, "gold", 2)], "pearl"


@flag("1f1e9-1f1ea", "Germany")
def _():
    return "a softly waving cloth with plum-ink, crimson-red and sunny gold horizontal stripes", [hband(0, "ink"), hband(1, "red"), hband(2, "gold")], "pearl"


@flag("1f1e8-1f1e6", "Canada")
def _():
    return ("a softly waving cloth with crimson-red hoist and fly bands on pearl white and a crimson eleven-pointed maple leaf at the center",
            [(rect(0, 0, X0 + W / 4, 130), "red", None), (rect(X0 + 3 * W / 4, 0, 130, 130), "red", None),
             heraldry.maple_leaf(CX, CY, 12.2)], "pearl")


@flag("1f1ec-1f1e7", "United Kingdom", "the United Kingdom")
def _():
    L = [(rect(0, 0, 130, 130), "navy", None)] + saltire(7.2, "pearl") + saltire(2.4, "red", 2.4) + cross(22, "pearl") + cross(12.5, "red")
    return ("a softly waving Union Flag with a cobalt-indigo field, pearl-white and counterchanged crimson saltires and a bordered crimson cross", L, "navy")


@flag("1f3f4-e0067-e0062-e0065-e006e-e0067-e007f", "England")
def _():
    return "a softly waving pearl-white cloth with a bold crimson St George's cross", cross(14, "red"), "pearl"


@flag("1f3f4-e0067-e0062-e0073-e0063-e0074-e007f", "Scotland")
def _():
    return ("a softly waving sky-cobalt blue cloth with a pearl-white diagonal St Andrew's saltire",
            [(rect(0, 0, 130, 130), "sky", None)] + saltire(7.0, "pearl"), "sky")


@flag("1f1e6-1f1fa", "Australia")
def _():
    L = ujack(X0, Y0, W / 2, H / 2)
    L.append((sun(fx(0.25), fy(0.76), 11, 7, 0.5), "pearl", ("pearl", 0.6)))
    for x, y, r in [(0.76, 0.13, 5.4), (0.62, 0.44, 5.0), (0.90, 0.36, 5.0), (0.76, 0.85, 5.8)]:
        L.append((sun(fx(x), fy(y), r, 7, 0.5), "pearl", ("pearl", 0.5)))
    L.append((star(fx(0.83), fy(0.62), 2.7), "pearl", ("pearl", 0.4)))
    return ("a softly waving cobalt-indigo cloth with a Union Flag canton, a large seven-pointed white Commonwealth Star and the white Southern Cross", L, "navy")


@flag("1f1f3-1f1ff", "New Zealand")
def _():
    L = ujack(X0, Y0, W / 2, H / 2)
    for x, y in [(0.76, 0.17), (0.62, 0.48), (0.90, 0.42), (0.76, 0.84)]:
        L.append((star(fx(x), fy(y), 6.0), "red", ("pearl", 1.6)))
    return "a softly waving cobalt-indigo cloth with a Union Flag canton and four crimson Southern Cross stars edged in pearl white", L, "navy"


@flag("1f1ee-1f1f3", "India")
def _():
    r = 10.2
    L = [hband(0, "saffron"), hband(2, "green"), (circ(CX, CY, r, 72), None, ("navy", 1.9)), (circ(CX, CY, 2.3, 24), "navy", None)]
    for i in range(24):
        a = math.radians(15 * i)
        L.append(([(CX + 2.3 * math.cos(a), CY + 2.3 * math.sin(a)), (CX + r * math.cos(a), CY + r * math.sin(a))], None, ("navy", 0.9), "o"))
    return ("a softly waving cloth with saffron, pearl-white and emerald horizontal stripes and a cobalt-indigo twenty-four-spoke Ashoka Chakra wheel on the white band", L, "pearl")


@flag("1f1f5-1f1f8", "Palestinian Territories", "the Palestinian Territories")
def _():
    return ("a softly waving cloth with plum-ink, pearl-white and emerald horizontal stripes and a hoist-side coral-red triangle",
            [hband(0, "ink"), hband(2, "green"), (dens([(0, 21.8), (41, 64), (0, 106.2)]), "red", None)], "pearl")


@flag("1f1fa-1f1f8", "United States", "the United States")
def _():
    sh = H / 13
    L = [hband(i, "red", 13) for i in range(0, 13, 2)]
    cw, ch = 46.4, 7 * sh
    L.append((rect(0, 0, X0 + cw, Y0 + ch), "navy", None))
    for r in range(5):
        n = 3 if r % 2 == 0 else 2
        for c in range(n):
            L.append((star(X0 + cw * (0.2 + 0.3 * c + (0 if n == 3 else 0.15)), Y0 + ch * (0.14 + 0.18 * r), 3.6), "pearl", ("pearl", 0.5)))
    return ("a softly waving cloth with seven coral-red stripes on pearl white, and a cobalt-indigo canton holding thirteen rounded white stars", L, "pearl")


@flag("1f1e8-1f1f3", "China")
def _():
    bx, by = X0 + W * 5 / 30, Y0 + H * 5 / 20
    L = [(star(bx, by, 11, 0), "gold", ("gold", 0.6))]
    for gx, gy in [(10, 2), (12, 4), (12, 7), (10, 9)]:
        x, y = X0 + W * gx / 30, Y0 + H * gy / 20
        L.append((star(x, y, 3.7, math.degrees(math.atan2(bx - x, -(by - y)))), "gold", ("gold", 0.6)))
    return "a softly waving vermilion-crimson cloth with one large and four small sunny-gold five-pointed stars in the upper hoist corner", L, "red"


@flag("1f1e6-1f1eb", "Afghanistan")
def _():
    dome = [(CX - 7.5 + 15 * i / 24, CY - math.sqrt(max(0, 7.5 ** 2 - (-7.5 + 15 * i / 24) ** 2))) for i in range(25)]
    w3 = W / 3
    L = [(rect(0, 0, X0 + w3, 130), "ink", None), (rect(X0 + w3, 0, X0 + 2 * w3, 130), "red", None), (rect(X0 + 2 * w3, 0, 130, 130), "green", None),
         (circ(CX, CY, 15.5), None, ("pearl", 3.0)),
         (rect(CX - 10, CY, CX + 10, CY + 8.5, 1.5), "pearl", ("pearl", 1.2)),
         (dens(dome + [(CX + 7.5, CY), (CX - 7.5, CY)], 1.2), "pearl", ("pearl", 1.2)),
         (rect(CX - 11.5, CY - 8, CX - 8.5, CY, 1.5), "pearl", ("pearl", 0.8)), (rect(CX + 8.5, CY - 8, CX + 11.5, CY, 1.5), "pearl", ("pearl", 0.8))]
    return "a softly waving vertical tricolor of plum-ink, crimson-red and emerald with a white wreathed mosque emblem at the center", L, "red"


@flag("1f1ee-1f1f7", "Iran")
def _():
    left = crescent((CX - 2.5, CY + 1), 8.4, (CX + 0.6, CY + 1), 7.4)
    right = [(2 * CX - x, y) for x, y in left][::-1]
    L = [hband(0, "green"), hband(2, "red"), (dens(left, 1.2), "red", ("red", 0.8)), (dens(right, 1.2), "red", ("red", 0.8)),
         (rrect(CX - 1.1, CY - 10.5, 2.2, 19, 1.1), "red", None),
         (dens([(CX, CY - 12.5), (CX + 1.8, CY - 9.5), (CX, CY - 6.5), (CX - 1.8, CY - 9.5)], 1.0), "red", ("red", 0.6))]
    return ("a softly waving cloth with emerald, pearl-white and crimson-red horizontal stripes and a simplified crimson tulip emblem of paired crescents and a center stem on the white band", L, "pearl")


@flag("1f1f9-1f1fc", "Taiwan", "the Republic of China (Taiwan)")
def _():
    sx, sy = X0 + W / 4, Y0 + H / 4
    L = [(rect(0, 0, X0 + W / 2, Y0 + H / 2), "navy", None), (sun(sx, sy, 12.5, 12, 0.58), "pearl", ("pearl", 0.6)),
         (circ(sx, sy, 6.4, 48), "navy", None), (circ(sx, sy, 4.7, 48), "pearl", None)]
    return "a softly waving crimson-red cloth with a cobalt-indigo canton holding a twelve-rayed white sun", L, "red"


@flag("1f1ee-1f1f1", "Israel")
def _():
    L = [(rect(0, 34.5, 128, 46.5), "lapis", None), (rect(0, 81.5, 128, 93.5), "lapis", None)]
    L += [(dens(tri(CX, CY, 22.5, r), 1.5), None, ("lapis", 4.6)) for r in (0, 180)]
    return ("a softly waving pearl-white cloth with two cobalt-blue horizontal stripes and a cobalt Star of David at the center", L, "pearl")


def run(filters):
    n = 0
    for stem, (name, subject, fn) in CORE.items():
        if filters and not any(f_ in stem or f_.lower() in name.lower() for f_ in filters):
            continue
        phrase, layers, base = fn()
        layers = emblem.settle(stem, layers)
        flaglib.build(stem, f"Flag: {name} ({title_codes(stem)})", f"Sillymoji flag of {subject} emoji: {phrase}, with satin wave overlay and periwinkle hem.",
                      layers, keys_used(layers, base), base=base)
        n += 1
    print(f"wrote {n} of {len(CORE)} core flags")


if __name__ == "__main__":
    run(sys.argv[1:])
