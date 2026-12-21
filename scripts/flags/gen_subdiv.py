"""Subdivision (ISO 3166-2) tag-sequence flags for the Extended set: U+1F3F4 + tag letters + U+E007F  ->  extended/10-flags/<stem>.svg (flat, like src/10-flags)

Policy: only regions that actually have a flag are included (no flag -> no emoji): e.g. Indian states, Danish/Icelandic regions,
El Salvador/Honduras/Guatemala departments and most Caribbean parishes/districts are deliberately absent.

Usage: python3 scripts/flags/gen_subdiv.py [code-or-name-substring ...]     (no args = every region defined below)

Flags are drawn with the same waving-cloth kit as the country flags (flaglib.build).  Designs are *stylised*: the field, stripes, crosses and
the main charge are real; coats of arms and seals are reduced to a simple seal / shield / eagle / lion glyph.
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gen_lane_A as A
import flaglib
from flaglib import X0, Y0, W, H, rect, circ, ell, dens, band, fx, fy
from gen_lane_A import P, poly, line, sm, HB, VB, hstripes, vstripes, keys_used

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
flaglib.OUT = os.path.join(ROOT, "src", "extended", "10-flags")
flaglib.GRAD.update({
    "orange": ["#FFB36B", "#FF8A3D", "#E8602A"],
    "purple": ["#C58CFF", "#8E4BDB", "#5E2AA8"],
    "teal": ["#5CE0D0", "#1FB2A6", "#0D7F85"],
    "rose": ["#FFC2D6", "#FF7BA6", "#D6457A"],
    "lime": ["#F0FF9C", "#B6EB3F", "#5CC24A"],
})
C = {"r": "red", "w": "pearl", "b": "cobalt", "n": "navy", "g": "green", "dg": "pine", "y": "gold", "k": "ink", "lb": "azure", "o": "orange", "s": "silver",
     "br": "brown", "p": "purple", "t": "teal", "a": "amber", "pk": "rose", "m": "wine", "sf": "saffron"}
col = lambda t: C.get(t, t)

REG = []   # (code, name, base, overlays)


def r(code, name, base, *ov):
    REG.append((code, name, base, list(ov)))


# ---------------------------------------------------------------- bases
def base_layers(spec):
    kind, _, args = spec.partition(":")
    parts = args.split("/")
    cs = [col(c) for c in parts[0].split(",")]
    ws = [float(x) for x in parts[1].split(",")] if len(parts) > 1 else None
    if kind == "f":
        return [], cs[0]
    if kind == "h":
        return hstripes(cs, ws), cs[0]
    if kind == "v":
        return vstripes(cs, ws), cs[0]
    if kind == "nc":     # Nordic cross
        L = A.ncross(0.36, 15, cs[1])
        if len(cs) > 2:
            L += A.ncross(0.36, 7, cs[2])
        return L, cs[0]
    if kind == "cc":     # centred full cross
        L = A.ncross(0.5, 15, cs[1])
        if len(cs) > 2:
            L += A.ncross(0.5, 7, cs[2])
        return L, cs[0]
    if kind == "sw":     # short-armed cross
        cx, cy = P(0.5, 0.5)
        return [(rect(cx - 6, cy - 21, cx + 6, cy + 21), cs[1], None), (rect(cx - 21, cy - 6, cx + 21, cy + 6), cs[1], None)], cs[0]
    if kind == "x":      # saltire
        L = [poly(band(X0 - 10, Y0 - 10, X0 + W + 10, Y0 + H + 10, 8.5), cs[1]), poly(band(X0 - 10, Y0 + H + 10, X0 + W + 10, Y0 - 10, 8.5), cs[1])]
        if len(cs) > 2:
            L += [poly(band(X0 - 10, Y0 - 10, X0 + W + 10, Y0 + H + 10, 4), cs[2]), poly(band(X0 - 10, Y0 + H + 10, X0 + W + 10, Y0 - 10, 4), cs[2])]
        return L, cs[0]
    if kind == "d":      # diagonal split (upper-left / lower-right)
        return [poly([(X0 - 12, Y0 - 12), (X0 + W + 12, Y0 - 12), (X0 + W + 12, Y0 + H + 12)], cs[1])], cs[0]
    if kind == "q":      # quarters TL TR BL BR
        mx, my = X0 + W / 2, Y0 + H / 2
        return [(rect(mx, -10, 140, my), cs[1], None), (rect(-10, my, mx, 140), cs[2], None), (rect(mx, my, 140, 140), cs[3], None)], cs[0]
    raise ValueError(spec)


# ---------------------------------------------------------------- overlays
def shield_pts(cx, cy, w, h):
    return A.shield(cx, cy, w, h)


def overlay(o):
    k = o[0]
    if k == "disc":
        _, x, y, rr, c = o[:5]
        cx, cy = P(x, y)
        return [A.disc(cx, cy, rr, col(c), (col(c), 0.4))]
    if k == "ring":
        _, x, y, rr, c, w = o[:6]
        cx, cy = P(x, y)
        return [A.ring(cx, cy, rr, col(c), w)]
    if k == "star":
        _, x, y, R, c = o[:5]
        cx, cy = P(x, y)
        return [A.st(cx, cy, R, col(c))]
    if k == "stars":      # ring of stars: n, x, y, radius, R, colour
        _, n, x, y, rr, R, c = o[:7]
        cx, cy = P(x, y)
        return A.ring_stars(cx, cy, rr, n, R, col(c))
    if k == "sun":
        _, x, y, R, c = o[:5]
        n = o[5] if len(o) > 5 else 12
        cx, cy = P(x, y)
        return [(A.sun(cx, cy, R, n, 0.55), col(c), (col(c), 0.6))]
    if k == "crescent":
        _, x, y, R, c = o[:5]
        cx, cy = P(x, y)
        return [(dens(A.crescent((cx - 0.13 * R, cy), R, (cx + 0.17 * R, cy), 0.8 * R), 1.2), col(c), (col(c), 0.6))]
    if k == "rect":
        _, x0, y0, x1, y1, c = o[:6]
        return [(rect(X0 + W * x0, Y0 + H * y0, X0 + W * x1, Y0 + H * y1), col(c), None)]
    if k == "bar":
        _, ori, a, b, c = o[:5]
        return [(HB if ori == "h" else VB)(a, b, col(c))]
    if k == "tri":
        _, ax, c = o[:3]
        return [A.hoist_tri(ax, col(c), o[3] if len(o) > 3 else 0.5)]
    if k == "diamond":
        _, x, y, w, h, c = o[:6]
        cx, cy = P(x, y)
        return [poly([(cx, cy - h * H / 2), (cx + w * W / 2, cy), (cx, cy + h * H / 2), (cx - w * W / 2, cy)], col(c), (col(c), 0.5))]
    if k == "plus":
        _, x, y, s, c, w = o[:6]
        cx, cy = P(x, y)
        return [(rect(cx - w / 2, cy - s, cx + w / 2, cy + s), col(c), None), (rect(cx - s, cy - w / 2, cx + s, cy + w / 2), col(c), None)]
    if k == "shield":
        _, x, y, w, h, c = o[:6]
        cx, cy = P(x, y)
        e = col(o[6]) if len(o) > 6 else col(c)
        return [poly(sm(shield_pts(cx, cy, w, h), 4), col(c), (e, 0.8))]
    if k == "seal":
        _, x, y, rr = o[:4]
        cx, cy = P(x, y)
        return [A.disc(cx, cy, rr, "gold", ("gold", 0.6)), A.ring(cx, cy, rr * 0.72, "amber", 1.1), A.disc(cx, cy, rr * 0.38, "amber", ("amber", 0.4))]
    if k == "bend":
        _, c, hw = o[:3]
        sgn = o[3] if len(o) > 3 else 1
        if sgn > 0:
            return [poly(band(X0 - 10, Y0 - 10, X0 + W + 10, Y0 + H + 10, hw), col(c))]
        return [poly(band(X0 - 10, Y0 + H + 10, X0 + W + 10, Y0 - 10, hw), col(c))]
    if k == "eagle":
        _, x, y, s, c = o[:5]
        cx, cy = P(x, y)
        c = col(c)
        out = [(ell(cx, cy + 1.5 * s, 3.2 * s, 6 * s), c, (c, 0.5)), (circ(cx, cy - 7.5 * s, 2.4 * s, 18), c, (c, 0.4))]
        for sg in (-1, 1):
            out.append(poly([(cx + sg * 2.5 * s, cy - 3 * s), (cx + sg * 8 * s, cy - 9 * s), (cx + sg * 14 * s, cy - 8 * s), (cx + sg * 12 * s, cy - 2 * s), (cx + sg * 8 * s, cy + 2 * s), (cx + sg * 3 * s, cy + 3 * s)], c, (c, 0.5)))
            out.append(line([(cx + sg * 2 * s, cy + 6 * s), (cx + sg * 3 * s, cy + 11 * s)], c, 1.4 * s, True))
        return out
    if k == "lion":
        _, x, y, s, c = o[:5]
        cx, cy = P(x, y)
        return A.lion(cx, cy, s, col(c))
    if k == "crown":
        _, x, y, s, c = o[:5]
        cx, cy = P(x, y)
        return [poly([(cx - 5 * s, cy + 3 * s), (cx - 5 * s, cy - 3 * s), (cx - 2.5 * s, cy), (cx, cy - 4 * s), (cx + 2.5 * s, cy), (cx + 5 * s, cy - 3 * s), (cx + 5 * s, cy + 3 * s)], col(c), (col(c), 0.5))]
    if k == "rays":      # radiating lines: x, y, n, colour, width, a0, a1, length
        _, x, y, n, c, w, a0, a1, ln_ = o[:9]
        cx, cy = P(x, y)
        return [line([(cx, cy), (cx + ln_ * math.cos(math.radians(a0 + (a1 - a0) * i / (n - 1))), cy + ln_ * math.sin(math.radians(a0 + (a1 - a0) * i / (n - 1))))], col(c), w) for i in range(n)]
    if k == "tree":
        _, x, y, s, c = o[:5]
        cx, cy = P(x, y)
        return [line([(cx, cy + 8 * s), (cx, cy - 1 * s)], "brown", 2.4 * s), (circ(cx, cy - 5 * s, 6 * s, 24), col(c), (col(c), 0.5))]
    if k == "anchor":
        _, x, y, s, c = o[:5]
        cx, cy = P(x, y)
        c = col(c)
        return [line([(cx, cy - 8 * s), (cx, cy + 8 * s)], c, 1.8 * s), line([(cx - 4 * s, cy - 4 * s), (cx + 4 * s, cy - 4 * s)], c, 1.6 * s),
                line([(cx - 7 * s, cy + 3 * s), (cx, cy + 9 * s), (cx + 7 * s, cy + 3 * s)], c, 1.8 * s, True), A.ring(cx, cy - 10 * s, 2 * s, c, 1.4)]
    if k == "uj":        # Union Jack canton (top-left quarter)
        return A.ujack(X0, Y0, W / 2, H / 2)
    if k == "ujw":       # full-size Union Jack (e.g. Hawaii-like canton on a third)
        return A.ujack(X0, Y0, W * 0.42, H * 0.5)
    if k == "heart":
        _, x, y, s, c = o[:5]
        cx, cy = P(x, y)
        return [poly(sm([(cx, cy + 5 * s), (cx - 5.5 * s, cy - 1 * s), (cx - 3.5 * s, cy - 5 * s), (cx, cy - 2.5 * s), (cx + 3.5 * s, cy - 5 * s), (cx + 5.5 * s, cy - 1 * s)], 5), col(c), (col(c), 0.4))]
    if k == "bull":      # simple standing quadruped silhouette (bull / bear / bison)
        _, x, y, s, c = o[:5]
        cx, cy = P(x, y)
        c = col(c)
        return [(ell(cx, cy, 8 * s, 4.2 * s), c, (c, 0.5)), (ell(cx - 8 * s, cy - 1.6 * s, 3.4 * s, 2.8 * s), c, (c, 0.4)),
                line([(cx - 5 * s, cy + 3 * s), (cx - 5 * s, cy + 8 * s)], c, 1.8 * s), line([(cx + 5 * s, cy + 3 * s), (cx + 5 * s, cy + 8 * s)], c, 1.8 * s)]
    raise ValueError(o)


# ================================================================ DATA
# ---- United States ------------------------------------------------
r("usal", "Alabama", "x:w,r")
r("usak", "Alaska", "f:n", ("star", 0.86, 0.2, 4.5, "y"), ("star", 0.16, 0.76, 3, "y"), ("star", 0.26, 0.5, 3, "y"), ("star", 0.34, 0.62, 3, "y"), ("star", 0.46, 0.72, 3, "y"), ("star", 0.5, 0.42, 3, "y"), ("star", 0.62, 0.3, 3, "y"), ("star", 0.74, 0.38, 3, "y"), ("star", 0.8, 0.5, 3, "y"))
r("usaz", "Arizona", "h:r,n/1,1", ("rays", 0.5, 0.5, 9, "y", 3.2, 180, 360, 46), ("star", 0.5, 0.5, 9, "br"))
r("usar", "Arkansas", "f:r", ("diamond", 0.5, 0.5, 0.62, 0.96, "w"), ("diamond", 0.5, 0.5, 0.52, 0.8, "n"), ("star", 0.5, 0.36, 3, "w"), ("star", 0.5, 0.64, 3, "w"), ("star", 0.36, 0.5, 3, "w"), ("star", 0.64, 0.5, 3, "w"))
r("usca", "California", "f:w", ("bar", "h", 0.85, 1, "r"), ("star", 0.12, 0.14, 5, "r"), ("bull", 0.5, 0.5, 1.9, "br"), ("rect", 0.25, 0.68, 0.75, 0.74, "g"))
r("usco", "Colorado", "h:n,w,n", ("ring", 0.36, 0.5, 12, "r", 6), ("disc", 0.36, 0.5, 6.5, "y"))
r("usct", "Connecticut", "f:lb", ("shield", 0.5, 0.5, 26, 34, "w", "silver"), ("disc", 0.5, 0.46, 3, "n"))
r("usde", "Delaware", "f:b", ("diamond", 0.5, 0.5, 0.7, 0.86, "a"), ("shield", 0.5, 0.5, 18, 22, "w", "silver"))
r("usfl", "Florida", "x:w,r", ("seal", 0.5, 0.5, 11))
r("usga", "Georgia", "h:r,w,r", ("rect", 0, 0, 0.42, 0.55, "n"), ("ring", 0.2, 0.28, 8, "y", 2), ("stars", 13, 0.2, 0.28, 12, 1.6, "w"))
r("ushi", "Hawaii", "h:w,r,b,w,r,b,w,r", ("ujw",))
r("usid", "Idaho", "f:n", ("seal", 0.5, 0.5, 13))
r("usil", "Illinois", "f:w", ("seal", 0.5, 0.5, 13))
r("usin", "Indiana", "f:n", ("stars", 13, 0.5, 0.5, 20, 2.2, "y"), ("star", 0.5, 0.2, 3, "y"), ("rect", 0.47, 0.42, 0.53, 0.68, "y"), ("disc", 0.5, 0.38, 6, "y"))
r("usia", "Iowa", "v:n,w,r", ("eagle", 0.5, 0.5, 1.0, "br"))
r("usks", "Kansas", "f:n", ("seal", 0.5, 0.58, 11), ("disc", 0.5, 0.18, 4, "y"))
r("usky", "Kentucky", "f:n", ("seal", 0.5, 0.5, 13))
r("usla", "Louisiana", "f:b", ("disc", 0.5, 0.45, 6, "w"), ("disc", 0.5, 0.62, 2.2, "r"), ("disc", 0.45, 0.66, 2.2, "r"), ("disc", 0.55, 0.66, 2.2, "r"))
r("usme", "Maine", "f:n", ("shield", 0.5, 0.5, 24, 30, "g", "y"), ("star", 0.5, 0.2, 4, "y"))
r("usmd", "Maryland", "q:y,r,r,y", ("bend", "k", 3.5), ("plus", 0.75, 0.25, 7, "w", 3), ("plus", 0.25, 0.75, 7, "w", 3))
r("usma", "Massachusetts", "f:w", ("shield", 0.5, 0.5, 22, 28, "b", "y"), ("star", 0.5, 0.52, 4, "w"))
r("usmi", "Michigan", "f:n", ("seal", 0.5, 0.5, 13))
r("usmn", "Minnesota", "f:n", ("seal", 0.5, 0.5, 13), ("stars", 19, 0.5, 0.5, 21, 1.5, "w"))
r("usms", "Mississippi", "h:n,r,n", ("bar", "h", 0.4, 0.44, "y"), ("bar", "h", 0.56, 0.6, "y"), ("disc", 0.5, 0.5, 8, "w"), ("star", 0.5, 0.5, 5, "y"))
r("usmo", "Missouri", "h:r,w,n", ("seal", 0.5, 0.5, 12))
r("usmt", "Montana", "f:n", ("seal", 0.5, 0.5, 13))
r("usne", "Nebraska", "f:n", ("seal", 0.5, 0.5, 13))
r("usnv", "Nevada", "f:b", ("star", 0.2, 0.2, 5, "s"), ("star", 0.5, 0.5, 6, "s"), ("stars", 5, 0.2, 0.2, 9, 2, "s"))
r("usnh", "New Hampshire", "f:n", ("seal", 0.5, 0.5, 13))
r("usnj", "New Jersey", "f:a", ("shield", 0.5, 0.5, 22, 30, "b", "n"))
r("usnm", "New Mexico", "f:y", ("sun", 0.5, 0.5, 15, "r", 8), ("disc", 0.5, 0.5, 4.4, "y"))
r("usny", "New York", "f:n", ("shield", 0.5, 0.5, 26, 34, "w", "y"), ("disc", 0.5, 0.46, 5, "b"))
r("usnc", "North Carolina", "h:r,w", ("rect", 0, 0, 0.36, 1, "n"), ("star", 0.18, 0.5, 6, "w"))
r("usnd", "North Dakota", "f:n", ("eagle", 0.5, 0.5, 1.1, "y"))
r("usoh", "Ohio", "h:r,w,r,w,r", ("tri", 0.5, "n"), ("disc", 0.15, 0.5, 4, "w"), ("stars", 13, 0.15, 0.5, 10, 1.8, "w"))
r("usok", "Oklahoma", "f:lb", ("shield", 0.5, 0.5, 20, 26, "a", "y"), ("plus", 0.5, 0.5, 6, "n", 2))
r("usor", "Oregon", "f:n", ("seal", 0.5, 0.5, 13))
r("uspa", "Pennsylvania", "f:n", ("shield", 0.5, 0.5, 24, 30, "w", "y"), ("lion", 0.5, 0.5, 1.4, "n"))
r("usri", "Rhode Island", "f:w", ("anchor", 0.5, 0.45, 1.4, "y"), ("stars", 13, 0.5, 0.5, 24, 1.8, "y"))
r("ussc", "South Carolina", "f:b", ("crescent", 0.17, 0.2, 5, "w"), ("tree", 0.5, 0.55, 2.4, "w"))
r("ussd", "South Dakota", "f:lb", ("seal", 0.5, 0.5, 14), ("ring", 0.5, 0.5, 20, "y", 2.6))
r("ustn", "Tennessee", "f:r", ("bar", "v", 0.8, 0.84, "w"), ("bar", "v", 0.84, 1, "n"), ("disc", 0.4, 0.5, 15, "n"), ("star", 0.31, 0.46, 3.2, "w"), ("star", 0.4, 0.56, 3.2, "w"), ("star", 0.49, 0.46, 3.2, "w"))
r("ustx", "Texas", "h:w,r", ("rect", 0, 0, 0.34, 1, "n"), ("star", 0.17, 0.5, 8, "w"))
r("usut", "Utah", "f:n", ("seal", 0.5, 0.5, 13))
r("usvt", "Vermont", "f:n", ("shield", 0.5, 0.5, 24, 30, "lb", "y"), ("tree", 0.5, 0.5, 1.5, "g"))
r("usva", "Virginia", "f:n", ("seal", 0.5, 0.5, 13), ("ring", 0.5, 0.5, 19, "w", 1.6))
r("uswa", "Washington", "f:dg", ("seal", 0.5, 0.5, 13))
r("uswv", "West Virginia", "f:w", ("rect", 0, 0, 1, 0.1, "b"), ("rect", 0, 0.9, 1, 1, "b"), ("shield", 0.5, 0.5, 22, 28, "g", "y"))
r("uswi", "Wisconsin", "f:n", ("shield", 0.5, 0.5, 26, 32, "w", "y"), ("anchor", 0.5, 0.52, 1.0, "n"))
r("uswy", "Wyoming", "f:n", ("rect", 0, 0, 1, 0.07, "r"), ("bar", "h", 0.93, 1, "r"), ("ring", 0.5, 0.5, 20, "w", 5), ("bull", 0.5, 0.5, 1.6, "br"))
r("usdc", "Washington DC", "f:w", ("bar", "h", 0.28, 0.44, "r"), ("bar", "h", 0.62, 0.78, "r"), ("star", 0.2, 0.52, 7, "r"), ("star", 0.5, 0.52, 7, "r"), ("star", 0.8, 0.52, 7, "r"))
# ---- Canada -------------------------------------------------------
r("caab", "Alberta", "f:n", ("shield", 0.5, 0.5, 26, 32, "b", "y"), ("plus", 0.5, 0.5, 6, "r", 3))
r("cabc", "British Columbia", "h:n,w,b,w,b,w,b/3,1,1,1,1,1,1", ("uj",), ("sun", 0.5, 0.52, 15, "y", 14))
r("camb", "Manitoba", "f:r", ("uj",), ("shield", 0.7, 0.58, 22, 28, "g", "y"))
r("canb", "New Brunswick", "f:y", ("rect", 0, 0, 1, 0.3, "r"), ("lion", 0.5, 0.18, 0.7, "y"), ("shield", 0.5, 0.62, 28, 22, "y", "r"))
r("canl", "Newfoundland and Labrador", "f:w", ("tri", 0.34, "b"), ("tri", 0.34, "b", 0.5), ("bend", "y", 2, -1), ("rect", 0.68, 0, 1, 1, "r"))
r("cans", "Nova Scotia", "x:w,b", ("shield", 0.5, 0.5, 24, 28, "y", "r"), ("lion", 0.5, 0.5, 1.2, "r"))
r("cant", "Northwest Territories", "v:b,w,b/1,2,1", ("shield", 0.5, 0.5, 24, 28, "w", "br"))
r("canu", "Nunavut", "v:y,w", ("star", 0.5, 0.2, 5, "b"), ("diamond", 0.72, 0.62, 0.12, 0.34, "r"), ("rect", 0.62, 0.52, 0.82, 0.58, "r"))
r("caon", "Ontario", "f:r", ("uj",), ("shield", 0.72, 0.58, 22, 28, "g", "y"))
r("cape", "Prince Edward Island", "f:w", ("bar", "h", 0, 0.12, "r"), ("bar", "h", 0.88, 1, "r"), ("lion", 0.5, 0.35, 1.0, "r"), ("tree", 0.5, 0.65, 1.4, "g"))
r("caqc", "Quebec", "cc:n,w", ("heart", 0.2, 0.22, 1.1, "w"), ("heart", 0.8, 0.22, 1.1, "w"), ("heart", 0.2, 0.78, 1.1, "w"), ("heart", 0.8, 0.78, 1.1, "w"))
r("cask", "Saskatchewan", "h:g,y/3,1", ("shield", 0.2, 0.3, 14, 18, "y", "r"), ("star", 0.75, 0.32, 5, "y"))
r("cayt", "Yukon", "v:dg,w,b/1,2,1", ("shield", 0.5, 0.5, 24, 28, "w", "r"))
# ---- Australia ----------------------------------------------------
r("auact", "Australian Capital Territory", "f:n", ("rect", 0.5, 0, 1, 1, "y"), ("star", 0.25, 0.5, 8, "w"))
r("aunsw", "New South Wales", "f:n", ("uj",), ("star", 0.74, 0.56, 7, "w"), ("star", 0.62, 0.3, 4, "w"))
r("aunt", "Northern Territory", "v:k,a,w/1,1,1", ("star", 0.17, 0.5, 6, "w"), ("sun", 0.5, 0.5, 8, "k"))
r("auqld", "Queensland", "f:n", ("uj",), ("plus", 0.75, 0.6, 12, "w", 5), ("disc", 0.75, 0.6, 5, "n"))
r("ausa", "South Australia", "f:n", ("uj",), ("disc", 0.78, 0.55, 9, "y"), ("star", 0.78, 0.55, 5, "n"))
r("autas", "Tasmania", "f:r", ("disc", 0.5, 0.5, 18, "w"), ("lion", 0.5, 0.5, 1.5, "r"))
r("auvic", "Victoria", "f:n", ("uj",), ("star", 0.8, 0.74, 6, "w"), ("star", 0.58, 0.5, 4, "w"), ("star", 0.78, 0.3, 4, "w"), ("crown", 0.5, 0.78, 1.2, "y"))
r("auwa", "Western Australia", "f:n", ("uj",), ("disc", 0.75, 0.6, 8, "y"), ("ell",) if False else ("disc", 0.75, 0.6, 5, "k"))
# ---- Germany (Laender) ---------------------------------------------
r("debw", "Baden-Wuerttemberg", "h:k,y")
r("deby", "Bavaria", "h:w,b")
r("debe", "Berlin", "h:r,w,r", ("bull", 0.5, 0.5, 1.4, "k"))
r("debb", "Brandenburg", "h:r,w")
r("dehb", "Bremen", "h:r,w,r,w,r,w,r,w")
r("dehh", "Hamburg", "f:r", ("rect", 0.35, 0.28, 0.65, 0.78, "w"), ("rect", 0.4, 0.2, 0.46, 0.4, "w"), ("rect", 0.54, 0.2, 0.6, 0.4, "w"))
r("dehe", "Hesse", "h:r,w", ("lion", 0.5, 0.5, 1.2, "r"))
r("demv", "Mecklenburg-Western Pomerania", "h:b,w,y", ("bull", 0.5, 0.5, 1.4, "k"))
r("deni", "Lower Saxony", "h:k,r,y", ("shield", 0.5, 0.5, 18, 22, "r", "y"))
r("denw", "North Rhine-Westphalia", "h:g,w,r")
r("derp", "Rhineland-Palatinate", "h:k,r,y")
r("desl", "Saarland", "h:r,y,b")
r("desn", "Saxony", "h:w,dg")
r("dest", "Saxony-Anhalt", "h:y,k")
r("desh", "Schleswig-Holstein", "h:b,w,r")
r("deth", "Thuringia", "h:w,r")
# ---- Austria -------------------------------------------------------
r("at1", "Burgenland", "h:r,y")
r("at2", "Carinthia", "h:y,r,w")
r("at3", "Lower Austria", "h:b,y")
r("at4", "Upper Austria", "h:w,r")
r("at5", "Salzburg", "h:r,w")
r("at6", "Styria", "h:w,dg")
r("at7", "Tyrol", "h:w,r", ("eagle", 0.5, 0.5, 1.0, "r"))
r("at8", "Vorarlberg", "h:r,w")
r("at9", "Vienna", "h:r,w")
# ---- Switzerland ---------------------------------------------------
r("chzh", "Zurich", "d:w,b")
r("chbe", "Bern", "h:r,y,r/1,1,1", ("bar", "h", 0.35, 0.65, "y"), ("bull", 0.5, 0.5, 1.7, "k"))
r("chlu", "Lucerne", "h:w,b")
r("chur", "Uri", "f:y", ("bull", 0.5, 0.5, 1.9, "k"), ("rect", 0.45, 0.45, 0.58, 0.55, "r"))
r("chsz", "Schwyz", "f:r", ("plus", 0.12, 0.2, 6, "w", 3))
r("chow", "Obwalden", "h:r,w")
r("chnw", "Nidwalden", "h:r,w", ("plus", 0.5, 0.5, 8, "w", 3))
r("chgl", "Glarus", "f:r", ("disc", 0.5, 0.5, 11, "w"), ("disc", 0.5, 0.5, 6, "k"))
r("chzg", "Zug", "h:b,w")
r("chfr", "Fribourg", "h:k,w")
r("chso", "Solothurn", "h:r,w")
r("chbs", "Basel-Stadt", "h:w,k", ("bar", "v", 0.45, 0.55, "k"))
r("chbl", "Basel-Landschaft", "h:w,r", ("bar", "v", 0.45, 0.55, "r"))
r("chsh", "Schaffhausen", "h:g,y")
r("char", "Appenzell Ausserrhoden", "h:k,w")
r("chai", "Appenzell Innerrhoden", "h:k,w", ("bull", 0.5, 0.5, 1.5, "k"))
r("chsg", "St. Gallen", "v:g,w,g", ("bar", "v", 0.38, 0.62, "w"))
r("chgr", "Graubuenden", "v:g,w,g/1,1,1", ("bull", 0.5, 0.5, 1.2, "k"))
r("chag", "Aargau", "h:k,b")
r("chtg", "Thurgau", "h:g,w")
r("chti", "Ticino", "h:r,b")
r("chvd", "Vaud", "h:g,w", ("bar", "h", 0.3, 0.7, "w"))
r("chvs", "Valais", "h:w,r", ("star", 0.12, 0.22, 3, "r"), ("star", 0.12, 0.5, 3, "r"), ("star", 0.12, 0.78, 3, "r"))
r("chne", "Neuchatel", "v:g,w,r")
r("chge", "Geneva", "h:r,y", ("eagle", 0.5, 0.5, 0.9, "y"))
r("chju", "Jura", "h:w,r", ("disc", 0.5, 0.5, 4, "r"))
# ---- United Kingdom (Northern Ireland) / Ireland --------------------
r("gbnir", "Northern Ireland", "f:w", ("plus", 0.5, 0.5, 40, "r", 14), ("star", 0.5, 0.5, 11, "w"), ("disc", 0.5, 0.5, 5, "r"), ("crown", 0.5, 0.2, 1.4, "y"))
r("iec", "Connacht", "f:b", ("eagle", 0.5, 0.5, 1.2, "y"))
r("iel", "Leinster", "f:dg", ("disc", 0.5, 0.5, 14, "y"), ("ring", 0.5, 0.5, 10, "dg", 2))
r("iem", "Munster", "f:b", ("crown", 0.3, 0.3, 1.1, "y"), ("crown", 0.7, 0.3, 1.1, "y"), ("crown", 0.5, 0.7, 1.1, "y"))
r("ieu", "Ulster", "f:y", ("plus", 0.5, 0.5, 40, "r", 12), ("shield", 0.5, 0.5, 14, 17, "w", "r"))
# ---- Belgium & Netherlands -----------------------------------------
r("bebru", "Brussels-Capital Region", "f:b", ("heart", 0.5, 0.5, 2.4, "y"))
r("bevlg", "Flanders", "f:y", ("lion", 0.5, 0.5, 1.6, "k"))
r("bewal", "Wallonia", "f:y", ("bull", 0.5, 0.5, 1.7, "r"))
r("nldr", "Drenthe", "h:w,r,n/1,1,1", ("star", 0.5, 0.5, 7, "y"))
r("nlfl", "Flevoland", "h:b,w,g/2,1,2")
r("nlfr", "Friesland", "h:b,w,b,w,b/1,1,1,1,1", ("bend", "w", 5), ("bend", "b", 2.2))
r("nlge", "Gelderland", "h:y,b", ("lion", 0.5, 0.5, 1.3, "y"))
r("nlgr", "Groningen", "h:w,g")
r("nlli", "Limburg", "h:w,r,b", ("bar", "h", 0.3, 0.7, "r"))
r("nlnb", "North Brabant", "q:r,w,w,r")
r("nlnh", "North Holland", "h:y,r", ("lion", 0.5, 0.5, 1.2, "r"))
r("nlov", "Overijssel", "h:r,y")
r("nlut", "Utrecht", "h:r,w")
r("nlze", "Zeeland", "h:r,w,b,w,b", ("lion", 0.5, 0.4, 1.1, "y"))
r("nlzh", "South Holland", "h:y,r,w/1,1,1", ("lion", 0.5, 0.5, 1.2, "r"))
# ---- Spain -----------------------------------------------------------
r("esan", "Andalusia", "h:dg,w,dg")
r("esar", "Aragon", "h:y,r,y,r,y,r,y,r,y/1,1,1,1,1,1,1,1,1")
r("esas", "Asturias", "f:b", ("plus", 0.5, 0.5, 18, "y", 5))
r("escb", "Cantabria", "h:w,r")
r("esce", "Ceuta", "h:w,k", ("crown", 0.5, 0.5, 1.2, "y"))
r("escl", "Castile and Leon", "q:r,w,w,r", ("lion", 0.25, 0.25, 0.8, "r"), ("crown", 0.75, 0.25, 0.9, "y"), ("crown", 0.25, 0.75, 0.9, "y"), ("lion", 0.75, 0.75, 0.8, "r"))
r("escm", "Castilla-La Mancha", "f:r", ("crown", 0.5, 0.35, 1.5, "y"), ("star", 0.5, 0.7, 5, "y"))
r("escn", "Canary Islands", "v:w,b,y")
r("esct", "Catalonia", "h:y,r,y,r,y,r,y,r,y/1,1,1,1,1,1,1,1,1", ("rect", 0, 0, 0.38, 1, "b"), ("star", 0.19, 0.5, 8, "w"))
r("esex", "Extremadura", "h:g,w,k")
r("esga", "Galicia", "h:w,b", ("bend", "b", 5))
r("esib", "Balearic Islands", "h:y,r,y,r,y,r,y/1,1,1,1,1,1,1", ("rect", 0, 0, 0.3, 0.5, "r"), ("crown", 0.15, 0.25, 1.0, "y"))
r("esmc", "Murcia", "f:r", ("crown", 0.5, 0.5, 1.6, "y"))
r("esmd", "Madrid", "f:r", ("star", 0.25, 0.3, 4, "w"), ("star", 0.75, 0.3, 4, "w"), ("star", 0.25, 0.7, 4, "w"), ("star", 0.5, 0.5, 4, "w"), ("star", 0.75, 0.7, 4, "w"), ("star", 0.5, 0.2, 4, "w"), ("star", 0.5, 0.8, 4, "w"))
r("esme", "Melilla", "h:w,b", ("crown", 0.5, 0.5, 1.2, "y"))
r("esnc", "Navarre", "f:r", ("shield", 0.5, 0.5, 26, 30, "y", "g"))
r("espv", "Basque Country", "f:r", ("x:", ) if False else ("plus", 0.5, 0.5, 40, "dg", 12), ("bend", "w", 4, 1), ("bend", "w", 4, -1))
r("esri", "La Rioja", "h:r,w,dg,y/1,1,1,1")
r("esvc", "Valencia", "h:y,r,y,r,y,r,y,r,y/1,1,1,1,1,1,1,1,1", ("rect", 0, 0, 0.3, 1, "b"))
# ---- Italy -----------------------------------------------------------
r("it21", "Piedmont", "f:w", ("shield", 0.5, 0.5, 22, 26, "r", "y"))
r("it23", "Aosta Valley", "h:k,r")
r("it25", "Lombardy", "f:w", ("plus", 0.5, 0.5, 40, "g", 12))
r("it32", "Trentino-South Tyrol", "f:w", ("shield", 0.5, 0.5, 22, 28, "r", "y"))
r("it34", "Veneto", "f:r", ("lion", 0.5, 0.5, 1.5, "y"))
r("it36", "Friuli-Venezia Giulia", "f:lb", ("eagle", 0.5, 0.5, 1.1, "y"))
r("it42", "Liguria", "f:w", ("plus", 0.5, 0.5, 40, "r", 12))
r("it45", "Emilia-Romagna", "h:y,r")
r("it52", "Tuscany", "f:w", ("shield", 0.5, 0.5, 22, 26, "r", "y"))
r("it55", "Umbria", "f:r", ("shield", 0.5, 0.5, 22, 26, "w", "y"))
r("it57", "Marche", "h:w,g")
r("it62", "Lazio", "h:w,b")
r("it65", "Abruzzo", "h:g,b,w")
r("it67", "Molise", "h:b,r")
r("it72", "Campania", "h:w,b,g")
r("it75", "Apulia", "f:w", ("bar", "h", 0.35, 0.65, "r"), ("star", 0.5, 0.5, 6, "y"))
r("it77", "Basilicata", "h:b,y")
r("it78", "Calabria", "f:r", ("shield", 0.5, 0.5, 22, 28, "y", "k"))
r("it82", "Sicily", "d:r,y", ("disc", 0.5, 0.5, 9, "r"), ("star", 0.5, 0.5, 5, "y"))
r("it88", "Sardinia", "f:w", ("plus", 0.5, 0.5, 40, "r", 12), ("disc", 0.25, 0.28, 5, "k"), ("disc", 0.75, 0.28, 5, "k"), ("disc", 0.25, 0.72, 5, "k"), ("disc", 0.75, 0.72, 5, "k"))
# ---- France ----------------------------------------------------------
r("frara", "Auvergne-Rhone-Alpes", "f:b", ("shield", 0.5, 0.5, 22, 26, "y", "w"))
r("frbfc", "Bourgogne-Franche-Comte", "h:b,w,y")
r("frbre", "Brittany", "h:k,w,k,w,k,w,k,w,k/1,1,1,1,1,1,1,1,1", ("rect", 0, 0, 0.4, 0.5, "w"), ("star", 0.12, 0.12, 4, "k"), ("star", 0.28, 0.12, 4, "k"), ("star", 0.2, 0.3, 4, "k"))
r("frcvl", "Centre-Val de Loire", "f:b", ("plus", 0.5, 0.5, 40, "w", 12))
r("frcor", "Corsica", "f:w", ("disc", 0.5, 0.5, 12, "k"), ("star", 0.5, 0.5, 6, "w"))
r("frges", "Grand Est", "h:w,r,b")
r("frhdf", "Hauts-de-France", "f:b", ("lion", 0.5, 0.5, 1.5, "y"))
r("fridf", "Ile-de-France", "f:b", ("heart", 0.3, 0.4, 1.4, "y"), ("heart", 0.7, 0.4, 1.4, "y"), ("heart", 0.5, 0.7, 1.4, "y"))
r("frnor", "Normandy", "f:r", ("lion", 0.35, 0.3, 0.9, "y"), ("lion", 0.65, 0.5, 0.9, "y"), ("lion", 0.35, 0.72, 0.9, "y"))
r("frnaq", "Nouvelle-Aquitaine", "f:y", ("lion", 0.5, 0.5, 1.5, "r"))
r("frocc", "Occitania", "f:y", ("plus", 0.5, 0.5, 40, "r", 12))
r("frpdl", "Pays de la Loire", "f:b", ("stars", 5, 0.5, 0.5, 14, 4, "y"))
r("frpac", "Provence-Alpes-Cote d'Azur", "h:y,r")
# ---- Brazil ----------------------------------------------------------
r("brac", "Acre", "h:g,y", ("star", 0.5, 0.5, 8, "w"), ("tri", 0.4, "r"))
r("bral", "Alagoas", "h:r,w,b", ("star", 0.5, 0.5, 6, "y"))
r("brap", "Amapa", "h:y,w,b", ("rect", 0, 0, 0.3, 1, "g"))
r("bram", "Amazonas", "h:w,w,b,w,w,w/1,1,1,1,1,1", ("rect", 0, 0, 1, 0.5, "r"), ("rect", 0, 0.5, 1, 1, "w"), ("bar", "h", 0.5, 0.64, "b"), ("stars", 8, 0.2, 0.25, 8, 2, "w"))
r("brba", "Bahia", "h:r,w,r,w,r,w,r/1,1,1,1,1,1,1", ("rect", 0, 0, 0.4, 0.55, "b"), ("star", 0.2, 0.3, 4, "w"), ("star", 0.12, 0.2, 2.5, "w"), ("star", 0.28, 0.2, 2.5, "w"))
r("brce", "Ceara", "h:g,w,y", ("sun", 0.5, 0.5, 11, "y", 14), ("disc", 0.5, 0.5, 6, "w"))
r("brdf", "Federal District", "f:w", ("rect", 0, 0, 1, 0.16, "g"), ("bar", "h", 0.84, 1, "b"), ("diamond", 0.5, 0.5, 0.3, 0.6, "y"), ("star", 0.5, 0.5, 6, "g"))
r("bres", "Espirito Santo", "h:b,w,r/1,1,1", ("disc", 0.5, 0.5, 4, "w"))
r("brgo", "Goias", "h:g,y,g,y,g,y,g/1,1,1,1,1,1,1", ("rect", 0, 0, 0.45, 0.58, "g"), ("star", 0.22, 0.3, 6, "y"))
r("brma", "Maranhao", "h:r,w,k,w,r,w,k,w,r", ("rect", 0, 0, 0.4, 0.6, "b"), ("star", 0.2, 0.3, 5, "w"))
r("brmt", "Mato Grosso", "f:b", ("bar", "h", 0.38, 0.62, "w"), ("rect", 0, 0, 1, 0.38, "b"), ("star", 0.5, 0.5, 7, "y"))
r("brms", "Mato Grosso do Sul", "h:g,w,b", ("disc", 0.5, 0.5, 9, "y"))
r("brmg", "Minas Gerais", "f:w", ("tri", 0.5, "r"), ("bar", "h", 0.9, 1, "r"))
r("brpa", "Para", "h:r,w,r/1,1,1", ("rect", 0, 0, 0.5, 0.6, "r"), ("star", 0.25, 0.3, 7, "w"))
r("brpb", "Paraiba", "f:k", ("tri", 0.5, "r"), ("bar", "v", 0.7, 1, "r"))
r("brpr", "Parana", "h:r,w,g", ("disc", 0.5, 0.5, 11, "b"), ("stars", 5, 0.5, 0.5, 6, 1.6, "w"))
r("brpe", "Pernambuco", "h:b,w,r/1,2,1", ("rainbow",) if False else ("disc", 0.5, 0.5, 10, "y"), ("star", 0.5, 0.5, 6, "w"))
r("brpi", "Piaui", "h:lb,y,g/1,1,1", ("star", 0.5, 0.5, 7, "w"))
r("brrj", "Rio de Janeiro", "h:w,b,w,b,w,b,w,b/1,1,1,1,1,1,1,1", ("disc", 0.5, 0.5, 11, "w"), ("disc", 0.5, 0.5, 7, "b"))
r("brrn", "Rio Grande do Norte", "h:w,r,w,r,w,r,w/1,1,1,1,1,1,1", ("rect", 0, 0, 0.5, 0.5, "w"), ("disc", 0.25, 0.25, 7, "y"))
r("brrs", "Rio Grande do Sul", "h:g,r,y", ("disc", 0.5, 0.5, 11, "w"), ("shield", 0.5, 0.5, 12, 15, "y", "g"))
r("brro", "Rondonia", "h:b,g,w,y/1,1,1,1", ("star", 0.18, 0.5, 6, "y"))
r("brrr", "Roraima", "h:y,w,g", ("star", 0.5, 0.5, 8, "g"), ("bend", "b", 6))
r("brsc", "Santa Catarina", "h:r,w,r", ("shield", 0.5, 0.5, 18, 22, "g", "w"), ("star", 0.5, 0.5, 5, "w"))
r("brsp", "Sao Paulo", "h:w,r,w,r,w,r,w,r,w,r,w,r,w", ("rect", 0, 0, 0.42, 0.55, "w"), ("disc", 0.21, 0.28, 13, "r"), ("disc", 0.21, 0.28, 9, "w"), ("ring", 0.21, 0.28, 7, "k", 1.6), ("star", 0.21, 0.28, 5, "b"))
r("brse", "Sergipe", "h:g,y,b,w", ("star", 0.5, 0.5, 6, "w"))
r("brto", "Tocantins", "h:b,w,y", ("sun", 0.5, 0.5, 10, "y", 12))
# ---- Argentina (stylised: sun-and-sky designs) ---------------------------------
for _c, _n, _b, _s in (("c", "Buenos Aires City", "h:lb,w,lb", True), ("b", "Buenos Aires Province", "h:lb,w,lb", False), ("k", "Catamarca", "h:lb,w", False),
                       ("h", "Chaco", "h:r,w,g", False), ("u", "Chubut", "h:lb,w,lb", False), ("x", "Cordoba", "v:lb,w,lb", True), ("w", "Corrientes", "v:b,w,b", False),
                       ("e", "Entre Rios", "h:g,w,r", False), ("p", "Formosa", "h:b,w,g", False), ("y", "Jujuy", "h:b,w,lb", False), ("l", "La Pampa", "h:r,w,r", False),
                       ("f", "La Rioja", "h:lb,w,lb", False), ("m", "Mendoza", "h:lb,w,lb", True), ("n", "Misiones", "h:r,w,r", False), ("q", "Neuquen", "h:lb,w,g", False),
                       ("r", "Rio Negro", "h:lb,w,lb", False), ("a", "Salta", "h:lb,w,lb", False), ("j", "San Juan", "h:lb,w,lb", False), ("d", "San Luis", "h:lb,w,lb", False),
                       ("z", "Santa Cruz", "h:lb,w,lb", False), ("s", "Santa Fe", "h:r,w,r", False), ("g", "Santiago del Estero", "h:r,w,r", False),
                       ("v", "Tierra del Fuego", "h:lb,w,lb", False), ("t", "Tucuman", "h:lb,w,lb", True)):
    r("ar" + _c, _n, _b, *([("sun", 0.5, 0.5, 11, "y", 16), ("disc", 0.5, 0.5, 6, "o")] if _s else [("shield", 0.5, 0.5, 16, 20, "y", "r")]))
# ---- Japan (stylised prefecture flags: coloured field with a white-disc emblem) ----
JP = [("01", "Hokkaido", "n"), ("02", "Aomori", "w"), ("03", "Iwate", "dg"), ("04", "Miyagi", "p"), ("05", "Akita", "lb"), ("06", "Yamagata", "b"), ("07", "Fukushima", "lb"),
      ("08", "Ibaraki", "b"), ("09", "Tochigi", "lb"), ("10", "Gunma", "n"), ("11", "Saitama", "lb"), ("12", "Chiba", "b"), ("13", "Tokyo", "p"), ("14", "Kanagawa", "b"),
      ("15", "Niigata", "r"), ("16", "Toyama", "b"), ("17", "Ishikawa", "n"), ("18", "Fukui", "n"), ("19", "Yamanashi", "lb"), ("20", "Nagano", "n"), ("21", "Gifu", "lb"),
      ("22", "Shizuoka", "b"), ("23", "Aichi", "w"), ("24", "Mie", "b"), ("25", "Shiga", "w"), ("26", "Kyoto", "p"), ("27", "Osaka", "g"), ("28", "Hyogo", "lb"),
      ("29", "Nara", "g"), ("30", "Wakayama", "lb"), ("31", "Tottori", "b"), ("32", "Shimane", "n"), ("33", "Okayama", "w"), ("34", "Hiroshima", "w"),
      ("35", "Yamaguchi", "b"), ("36", "Tokushima", "n"), ("37", "Kagawa", "b"), ("38", "Ehime", "w"), ("39", "Kochi", "b"), ("40", "Fukuoka", "r"), ("41", "Saga", "b"),
      ("42", "Nagasaki", "w"), ("43", "Kumamoto", "r"), ("44", "Oita", "b"), ("45", "Miyazaki", "b"), ("46", "Kagoshima", "b"), ("47", "Okinawa", "b")]
for _i, (_c, _n, _b) in enumerate(JP):
    _fg = "n" if _b in ("w", "lb") else "w"
    _em = [("star", 0.5, 0.5, 12, "r" if _b != "r" else "n"), ("sun", 0.5, 0.5, 12, _fg, 8), ("diamond", 0.5, 0.5, 0.3, 0.6, "r"), ("plus", 0.5, 0.5, 12, "r", 6)][_i % 4]
    r("jp" + _c, _n, "f:" + _b, ("disc", 0.5, 0.5, 20, "w" if _b != "w" else "lb"), _em)

# ================================================================ wave 2: Russia, India, Nordic countries, Poland
LIGHT = {"w", "y", "lb", "s", "a", "o", "sf"}


def g(code, name, base, emblem=None):
    """Generic region flag: the given base field plus a deterministic emblem (shield / eagle / lion / crown / tree / anchor / sun / star)."""
    f = base.split(":")[1].split("/")[0].split(",")[0]
    ink, hi = ("n", "r") if f in LIGHT else ("w", "y")
    if emblem is None:
        k = sum(ord(ch) for ch in code) % 8
        emblem = [("shield", 0.5, 0.5, 24, 30, ink, hi), ("eagle", 0.5, 0.5, 1.1, hi), ("lion", 0.5, 0.5, 1.5, hi), ("crown", 0.5, 0.5, 1.8, hi),
                  ("tree", 0.5, 0.5, 2.0, "dg" if f not in ("g", "dg") else "w"), ("anchor", 0.5, 0.5, 1.7, ink), ("sun", 0.5, 0.5, 13, hi, 12), ("star", 0.5, 0.5, 11, hi)][k]
    r(code, name, base, emblem, *([("disc", 0.5, 0.5, 5, hi)] if emblem[0] == "shield" else []))


# ---- Russia (republics: known tricolours; oblasts/krais: stylised field + arms glyph) ----
r("ruad", "Adygea", "f:dg", ("stars", 12, 0.5, 0.5, 20, 2.2, "y"), ("rect", 0.3, 0.46, 0.7, 0.54, "y"))
r("rual", "Altai Republic", "h:w,lb,lb/1,1,1")
g("rualt", "Altai Krai", "f:r")
g("ruamu", "Amur Oblast", "f:b")
g("ruark", "Arkhangelsk Oblast", "f:w")
g("ruast", "Astrakhan Oblast", "f:b")
r("ruba", "Bashkortostan", "h:lb,w,dg", ("disc", 0.5, 0.5, 11, "w"), ("sun", 0.5, 0.5, 11, "y", 7))
g("rubel", "Belgorod Oblast", "f:r")
g("rubry", "Bryansk Oblast", "f:r")
r("rubu", "Buryatia", "h:b,w,y/1,1,1", ("disc", 0.2, 0.5, 6, "y"))
r("ruce", "Chechnya", "h:dg,w,r/3,1,1")
g("ruche", "Chelyabinsk Oblast", "f:w")
g("ruchu", "Chukotka", "f:b")
r("rucu", "Chuvashia", "f:r", ("tree", 0.5, 0.5, 3.0, "y"))
r("ruda", "Dagestan", "h:dg,b,r")
r("ruin", "Ingushetia", "h:dg,w,dg/1,1,1", ("sun", 0.5, 0.5, 8, "w", 9))
g("ruirk", "Irkutsk Oblast", "f:w")
g("ruiva", "Ivanovo Oblast", "f:r")
r("rukb", "Kabardino-Balkaria", "h:lb,w,dg", ("sun", 0.5, 0.5, 8, "y", 12))
g("rukgd", "Kaliningrad Oblast", "f:w")
r("rukl", "Kalmykia", "f:y", ("disc", 0.5, 0.5, 20, "b"), ("sun", 0.5, 0.5, 11, "w", 5))
g("ruklu", "Kaluga Oblast", "f:w")
g("rukam", "Kamchatka Krai", "f:b")
r("rukc", "Karachay-Cherkessia", "h:dg,b,r")
r("rukr", "Karelia", "h:r,b,dg")
g("rukem", "Kemerovo Oblast", "f:b")
g("rukha", "Khabarovsk Krai", "f:b")
r("rukk", "Khakassia", "h:b,w,r/1,1,1", ("sun", 0.5, 0.5, 9, "y", 9))
g("rukhm", "Khanty-Mansi Autonomous Okrug", "f:b")
g("rukir", "Kirov Oblast", "f:w")
r("ruko", "Komi Republic", "h:b,dg,w")
g("rukos", "Kostroma Oblast", "f:r")
g("rukda", "Krasnodar Krai", "h:b,r,dg")
g("rukya", "Krasnoyarsk Krai", "f:b")
g("rukgn", "Kurgan Oblast", "f:w")
g("rukrs", "Kursk Oblast", "f:b")
g("rulen", "Leningrad Oblast", "f:w")
g("rulip", "Lipetsk Oblast", "f:b")
g("rumag", "Magadan Oblast", "f:b")
r("rume", "Mari El", "h:w,y,r/1,1,1", ("star", 0.5, 0.5, 9, "r"))
r("rumo", "Mordovia", "h:r,w,dg/1,1,1", ("sun", 0.5, 0.5, 8, "r", 8))
g("rumos", "Moscow Oblast", "f:r")
r("rumow", "Moscow", "f:r", ("shield", 0.5, 0.5, 26, 32, "w", "y"), ("lion", 0.5, 0.5, 1.1, "r"))
g("rumur", "Murmansk Oblast", "f:b")
g("runen", "Nenets Autonomous Okrug", "f:b")
g("runiz", "Nizhny Novgorod Oblast", "f:w")
g("rungr", "Novgorod Oblast", "f:r")
g("runvs", "Novosibirsk Oblast", "f:b")
g("ruoms", "Omsk Oblast", "f:w")
g("ruore", "Orenburg Oblast", "f:b")
g("ruorl", "Oryol Oblast", "f:r")
g("rupnz", "Penza Oblast", "f:w")
g("ruper", "Perm Krai", "f:r")
g("rupri", "Primorsky Krai", "f:w")
g("rupsk", "Pskov Oblast", "f:b")
g("ruros", "Rostov Oblast", "f:b")
g("rurya", "Ryazan Oblast", "f:r")
r("rusa", "Sakha (Yakutia)", "h:b,r,w,dg/3,1,1,1", ("disc", 0.5, 0.2, 9, "w"))
g("rusak", "Sakhalin Oblast", "f:b")
g("rusam", "Samara Oblast", "f:b")
r("ruspe", "Saint Petersburg", "f:r", ("crown", 0.5, 0.3, 1.8, "y"), ("anchor", 0.5, 0.62, 1.5, "y"))
g("rusar", "Saratov Oblast", "f:r")
r("ruse", "North Ossetia-Alania", "h:w,r,y")
g("rusmo", "Smolensk Oblast", "f:w")
g("rusta", "Stavropol Krai", "f:w")
g("rusve", "Sverdlovsk Oblast", "f:w")
g("rutam", "Tambov Oblast", "f:b")
r("ruta", "Tatarstan", "h:dg,w,r/1,0.2,1")
g("rutom", "Tomsk Oblast", "f:b")
g("rutul", "Tula Oblast", "f:r")
r("ruty", "Tuva", "f:b", ("rect", 0, 0.38, 1, 0.62, "y"), ("disc", 0.5, 0.5, 6, "r"))
g("rutve", "Tver Oblast", "f:r")
g("rutyu", "Tyumen Oblast", "f:b")
r("ruud", "Udmurtia", "h:k,w,r/1,1,1", ("star", 0.5, 0.5, 8, "r"))
g("ruuly", "Ulyanovsk Oblast", "f:w")
g("ruvla", "Vladimir Oblast", "f:r")
g("ruvgg", "Volgograd Oblast", "f:r")
g("ruvlg", "Vologda Oblast", "f:w")
g("ruvor", "Voronezh Oblast", "f:r")
g("ruyan", "Yamalo-Nenets Autonomous Okrug", "f:b")
g("ruyar", "Yaroslavl Oblast", "f:w")
g("ruyev", "Jewish Autonomous Oblast", "f:w")
g("ruzab", "Zabaykalsky Krai", "f:b")
# ---- Norway (counties with their own county flag) ----
for _c, _n, _b in (("03", "Oslo", "nc:r,w,b"), ("11", "Rogaland", "nc:r,w,b"), ("15", "More og Romsdal", "nc:r,w,b"), ("18", "Nordland", "nc:b,w,r"),
                   ("42", "Agder", "nc:r,w"), ("46", "Vestland", "nc:b,w,r"), ("50", "Trondelag", "nc:r,w,b")):
    r("no" + _c, _n, _b)
# ---- Finland (regions) ----
FI_ = [("01", "Aland", "nc:b,y,r"), ("02", "South Karelia", "f:w"), ("03", "South Ostrobothnia", "f:b"), ("04", "South Savo", "f:w"), ("05", "Kainuu", "f:w"),
       ("06", "Kanta-Hame", "f:y"), ("07", "Central Ostrobothnia", "f:w"), ("08", "Central Finland", "f:w"), ("09", "Kymenlaakso", "f:b"), ("10", "Lapland", "f:b"),
       ("11", "Pirkanmaa", "f:r"), ("12", "Ostrobothnia", "f:w"), ("13", "North Karelia", "f:w"), ("14", "North Ostrobothnia", "f:w"), ("15", "North Savo", "f:b"),
       ("16", "Paijat-Hame", "f:b"), ("17", "Satakunta", "f:r"), ("18", "Uusimaa", "f:r"), ("19", "Southwest Finland", "f:y")]
for _c, _n, _b in FI_:
    if _c == "01":
        r("fi" + _c, _n, _b)
    else:
        g("fi" + _c, _n, _b)
# ---- Poland (voivodeships) ----
r("pl02", "Lower Silesia", "f:y", ("eagle", 0.5, 0.5, 1.2, "k"))
r("pl04", "Kuyavian-Pomeranian", "h:b,w", ("shield", 0.5, 0.5, 20, 26, "r", "y"))
r("pl06", "Lublin", "f:r", ("lion", 0.5, 0.5, 1.5, "w"))
r("pl08", "Lubusz", "h:r,w", ("eagle", 0.5, 0.5, 1.0, "r"))
r("pl10", "Lodz", "h:w,r", ("shield", 0.5, 0.5, 20, 26, "b", "y"))
r("pl12", "Lesser Poland", "h:r,y", ("eagle", 0.5, 0.5, 1.0, "w"))
r("pl14", "Masovian", "f:r", ("eagle", 0.5, 0.5, 1.2, "w"))
r("pl16", "Opole", "f:y", ("eagle", 0.5, 0.5, 1.2, "r"))
r("pl18", "Subcarpathian", "h:y,r", ("eagle", 0.5, 0.5, 1.0, "k"))
r("pl20", "Podlaskie", "f:r", ("shield", 0.5, 0.5, 22, 28, "w", "y"), ("star", 0.5, 0.5, 6, "r"))
r("pl22", "Pomeranian", "h:k,y", ("shield", 0.5, 0.5, 20, 26, "w", "r"))
r("pl24", "Silesian", "h:b,y", ("eagle", 0.5, 0.5, 1.0, "y"))
r("pl26", "Swietokrzyskie", "h:y,b", ("shield", 0.5, 0.5, 20, 26, "w", "r"))
r("pl28", "Warmian-Masurian", "h:b,w", ("lion", 0.5, 0.5, 1.4, "r"))
r("pl30", "Greater Poland", "h:w,r", ("eagle", 0.5, 0.5, 1.2, "w"))
r("pl32", "West Pomeranian", "f:w", ("lion", 0.5, 0.5, 1.5, "r"))

# ================================================================ wave 3: the rest of the Americas (stylised banners in each country's national colours)
def ctry(prefix, cols, regions):
    """Every region gets a banner in the national colours (stripes, cross or diagonal, rotated by index) plus a deterministic generic emblem."""
    c = cols
    c2 = [c[i % len(c)] for i in range(3)]
    for i, item in enumerate(regions.split(";")):
        code, name = item.split(":")
        a, b, d = c2
        base = [f"h:{a},{b},{d}", f"v:{a},{b},{d}", f"h:{b},{a}", f"f:{a}", f"cc:{a},{b}", f"d:{a},{b}", f"v:{b},{a}", f"f:{d}", f"h:{d},{a},{b}", f"x:{a},{b}"][i % 10]
        g(prefix + code, name, base)


ctry("bo", ["r", "y", "dg"], "b:Beni;c:Cochabamba;h:Chuquisaca;l:La Paz;n:Pando;o:Oruro;p:Potosi;s:Santa Cruz;t:Tarija")
ctry("cl", ["b", "w", "r"], "ai:Aysen;an:Antofagasta;ap:Arica and Parinacota;ar:Araucania;at:Atacama;bi:Biobio;co:Coquimbo;li:OHiggins;ll:Los Lagos;lr:Los Rios;ma:Magallanes;ml:Maule;nb:Nuble;rm:Santiago Metropolitan;ta:Tarapaca;vs:Valparaiso")
ctry("co", ["y", "b", "r"], "ama:Amazonas;ant:Antioquia;ara:Arauca;atl:Atlantico;bol:Bolivar;boy:Boyaca;cal:Caldas;caq:Caqueta;cas:Casanare;cau:Cauca;ces:Cesar;cho:Choco;cor:Cordoba;cun:Cundinamarca;dc:Bogota;gua:Guainia;guv:Guaviare;hui:Huila;lag:La Guajira;mag:Magdalena;met:Meta;nar:Narino;nsa:Norte de Santander;put:Putumayo;qui:Quindio;ris:Risaralda;sap:San Andres and Providencia;san:Santander;suc:Sucre;tol:Tolima;vac:Valle del Cauca;vau:Vaupes;vid:Vichada")
ctry("cr", ["b", "w", "r"], "a:Alajuela;c:Cartago;g:Guanacaste;h:Heredia;l:Limon;p:Puntarenas;sj:San Jose")
ctry("ec", ["y", "b", "r"], "a:Azuay;b:Bolivar;c:Carchi;d:Orellana;e:Esmeraldas;f:Canar;g:Guayas;h:Chimborazo;i:Imbabura;l:Loja;m:Manabi;n:Napo;o:El Oro;p:Pichincha;r:Los Rios;s:Morona-Santiago;sd:Santo Domingo de los Tsachilas;se:Santa Elena;t:Tungurahua;u:Sucumbios;w:Galapagos;x:Cotopaxi;y:Pastaza;z:Zamora-Chinchipe")
ctry("pa", ["r", "w", "b"], "1:Bocas del Toro;2:Cocle;3:Colon;4:Chiriqui;5:Darien;6:Herrera;7:Los Santos;8:Panama;9:Veraguas;10:West Panama;em:Embera;ky:Guna Yala;nb:Ngabe-Bugle;nt:Naso Tjer Di")
ctry("py", ["r", "w", "b"], "1:Concepcion;2:San Pedro;3:Cordillera;4:Guaira;5:Caaguazu;6:Caazapa;7:Itapua;8:Misiones;9:Paraguari;10:Alto Parana;11:Central;12:Neembucu;13:Amambay;14:Canindeyu;15:Presidente Hayes;16:Alto Paraguay;19:Boqueron;asu:Asuncion")
ctry("pe", ["r", "w", "r"], "ama:Amazonas;anc:Ancash;apu:Apurimac;are:Arequipa;aya:Ayacucho;caj:Cajamarca;cal:Callao;cus:Cusco;huv:Huancavelica;huc:Huanuco;ica:Ica;jun:Junin;lal:La Libertad;lam:Lambayeque;lim:Lima;lor:Loreto;mdd:Madre de Dios;moq:Moquegua;pas:Pasco;piu:Piura;pun:Puno;sam:San Martin;tac:Tacna;tum:Tumbes;uca:Ucayali")
ctry("uy", ["lb", "w", "lb"], "ar:Artigas;ca:Canelones;cl:Cerro Largo;co:Colonia;du:Durazno;fs:Flores;fd:Florida;la:Lavalleja;ma:Maldonado;mo:Montevideo;pa:Paysandu;rn:Rio Negro;rv:Rivera;ro:Rocha;sl:Salto;sj:San Jose;so:Soriano;ta:Tacuarembo;tt:Treinta y Tres")
ctry("ve", ["y", "b", "r"], "a:Capital District;b:Anzoategui;c:Apure;d:Aragua;e:Barinas;f:Bolivar;g:Carabobo;h:Cojedes;i:Falcon;j:Guarico;k:Lara;l:Merida;m:Miranda;n:Monagas;o:Nueva Esparta;p:Portuguesa;r:Sucre;s:Tachira;t:Trujillo;u:Yaracuy;v:Zulia;x:La Guaira;y:Delta Amacuro;z:Amazonas")
ctry("tt", ["r", "w", "k"], "tob:Tobago")
ctry("gd", ["r", "y", "dg"], "10:Southern Grenadine Islands")
ctry("kn", ["dg", "r", "y"], "n:Nevis")

# ================================================================ wave 4: rest of Europe, Asia, Africa (only regions that have a flag)
# ---- explicit designs ----
r("gbcon", "Cornwall", "cc:k,w")
r("gbken", "Kent", "f:r", ("bull", 0.5, 0.5, 1.9, "w"))
r("gbork", "Orkney", "nc:b,y,r")
r("gbzet", "Shetland", "nc:b,w")
r("pt20", "Azores", "v:b,w", ("eagle", 0.5, 0.5, 0.9, "y"), ("stars", 9, 0.5, 0.5, 20, 1.8, "y"))
r("pt30", "Madeira", "v:b,y,b/1,1,1", ("plus", 0.5, 0.5, 40, "r", 11))
r("mdga", "Gagauzia", "h:b,w,r", ("crescent", 0.14, 0.2, 5, "y"), ("star", 0.26, 0.2, 3, "y"))
r("mdsn", "Transnistria", "h:r,dg/5,2", ("star", 0.12, 0.2, 4, "y"))
r("geab", "Abkhazia", "h:dg,w,dg,w,dg,w,dg,w,dg", ("rect", 0, 0, 0.4, 0.5, "r"), ("stars", 7, 0.2, 0.25, 8, 1.4, "w"))
r("aznx", "Nakhchivan", "f:r", ("crescent", 0.5, 0.5, 11, "w"), ("star", 0.6, 0.5, 4, "w"))
r("rsvo", "Vojvodina", "h:r,b,w", ("shield", 0.5, 0.5, 18, 22, "r", "y"))
r("basrp", "Republika Srpska", "h:r,b,w")
r("grm", "Crete", "h:b,w,b,w,b,w,b,w,b", ("rect", 0, 0, 0.4, 0.56, "r"), ("plus", 0.2, 0.28, 11, "w", 4))
r("gr69", "Mount Athos", "f:y", ("eagle", 0.5, 0.5, 1.2, "k"))
r("uzqr", "Karakalpakstan", "h:lb,w,dg", ("crescent", 0.15, 0.2, 5, "w"))
r("iqkr", "Kurdistan Region", "h:r,w,dg", ("sun", 0.5, 0.5, 10, "y", 21))
# ---- generic banners in national colours (see ctry) ----
ctry("be", ["k", "y", "r"], "van:Antwerp;vbr:Flemish Brabant;vli:Limburg;vov:East Flanders;vwv:West Flanders;wbr:Walloon Brabant;wht:Hainaut;wlg:Liege;wlx:Luxembourg;wna:Namur")
ctry("ua", ["b", "y", "b"], "43:Crimea;71:Cherkasy Oblast;74:Chernihiv Oblast;77:Chernivtsi Oblast;12:Dnipropetrovsk Oblast;14:Donetsk Oblast;26:Ivano-Frankivsk Oblast;63:Kharkiv Oblast;65:Kherson Oblast;68:Khmelnytskyi Oblast;35:Kirovohrad Oblast;30:Kyiv;32:Kyiv Oblast;09:Luhansk Oblast;46:Lviv Oblast;48:Mykolaiv Oblast;51:Odesa Oblast;53:Poltava Oblast;56:Rivne Oblast;59:Sumy Oblast;61:Ternopil Oblast;05:Vinnytsia Oblast;07:Volyn Oblast;21:Zakarpattia Oblast;23:Zaporizhzhia Oblast;18:Zhytomyr Oblast;40:Sevastopol")
ctry("by", ["r", "dg", "w"], "br:Brest Region;ho:Gomel Region;hr:Grodno Region;ma:Mogilev Region;mi:Minsk Region;vi:Vitebsk Region;hm:Minsk")
ctry("hr", ["r", "w", "b"], "01:Zagreb County;02:Krapina-Zagorje County;03:Sisak-Moslavina County;04:Karlovac County;05:Varazdin County;06:Koprivnica-Krizevci County;07:Bjelovar-Bilogora County;08:Primorje-Gorski Kotar County;09:Lika-Senj County;10:Virovitica-Podravina County;11:Pozega-Slavonia County;12:Brod-Posavina County;13:Zadar County;14:Osijek-Baranja County;15:Sibenik-Knin County;16:Vukovar-Syrmia County;17:Split-Dalmatia County;18:Istria County;19:Dubrovnik-Neretva County;20:Medimurje County;21:Zagreb")
ctry("cz", ["w", "r", "b"], "10:Prague;20:Central Bohemian Region;31:South Bohemian Region;32:Plzen Region;41:Karlovy Vary Region;42:Usti nad Labem Region;51:Liberec Region;52:Hradec Kralove Region;53:Pardubice Region;63:Vysocina Region;64:South Moravian Region;71:Olomouc Region;72:Zlin Region;80:Moravian-Silesian Region")
ctry("sk", ["w", "b", "r"], "bc:Banska Bystrica Region;bl:Bratislava Region;ki:Kosice Region;ni:Nitra Region;pv:Presov Region;tc:Trencin Region;ta:Trnava Region;zi:Zilina Region")
ctry("hu", ["r", "w", "dg"], "bk:Bacs-Kiskun;ba:Baranya;be:Bekes;bz:Borsod-Abauj-Zemplen;bu:Budapest;cs:Csongrad-Csanad;fe:Fejer;gs:Gyor-Moson-Sopron;hb:Hajdu-Bihar;he:Heves;jn:Jasz-Nagykun-Szolnok;ke:Komarom-Esztergom;no:Nograd;pe:Pest;so:Somogy;sz:Szabolcs-Szatmar-Bereg;to:Tolna;va:Vas;ve:Veszprem;za:Zala")
ctry("ee", ["b", "k", "w"], "37:Harju County;39:Hiiu County;44:Ida-Viru County;49:Jogeva County;51:Jarva County;57:Laane County;59:Laane-Viru County;65:Polva County;67:Parnu County;70:Rapla County;74:Saare County;78:Tartu County;82:Valga County;84:Viljandi County;86:Voru County")
ctry("lt", ["y", "dg", "r"], "al:Alytus County;ku:Kaunas County;kl:Klaipeda County;mr:Marijampole County;pn:Panevezys County;sa:Siauliai County;ta:Taurage County;te:Telsiai County;ut:Utena County;vl:Vilnius County")
ctry("tw", ["r", "b", "w"], "cha:Changhua County;cyi:Chiayi;cyq:Chiayi County;hsq:Hsinchu County;hsz:Hsinchu;hua:Hualien County;ila:Yilan County;kee:Keelung;khh:Kaohsiung;kin:Kinmen County;lie:Lienchiang County;mia:Miaoli County;nan:Nantou County;nwt:New Taipei;pen:Penghu County;pif:Pingtung County;txg:Taichung;tnn:Tainan;tpe:Taipei;ttt:Taitung County;tao:Taoyuan;yun:Yunlin County")
ctry("kr", ["w", "r", "b"], "11:Seoul;26:Busan;27:Daegu;28:Incheon;29:Gwangju;30:Daejeon;31:Ulsan;50:Sejong;41:Gyeonggi Province;42:Gangwon Province;43:North Chungcheong;44:South Chungcheong;45:North Jeolla;46:South Jeolla;47:North Gyeongsang;48:South Gyeongsang;49:Jeju")
ctry("pk", ["dg", "w", "dg"], "ba:Balochistan;kp:Khyber Pakhtunkhwa;pb:Punjab;sd:Sindh;jk:Azad Kashmir;gb:Gilgit-Baltistan")
ctry("lk", ["y", "r", "dg"], "1:Western Province;2:Central Province;3:Southern Province;4:Northern Province;5:Eastern Province;6:North Western Province;7:North Central Province;8:Uva Province;9:Sabaragamuwa Province")
ctry("my", ["y", "r", "b"], "01:Johor;02:Kedah;03:Kelantan;04:Malacca;05:Negeri Sembilan;06:Pahang;07:Penang;08:Perak;09:Perlis;10:Selangor;11:Terengganu;12:Sabah;13:Sarawak;14:Kuala Lumpur;15:Labuan;16:Putrajaya")
ctry("id", ["r", "w", "r"], "ac:Aceh;su:North Sumatra;sb:West Sumatra;ri:Riau;kr:Riau Islands;ja:Jambi;ss:South Sumatra;bb:Bangka Belitung Islands;be:Bengkulu;la:Lampung;jk:Jakarta;jb:West Java;bt:Banten;jt:Central Java;yo:Yogyakarta;ji:East Java;ba:Bali;nb:West Nusa Tenggara;nt:East Nusa Tenggara;kb:West Kalimantan;kt:Central Kalimantan;ks:South Kalimantan;ki:East Kalimantan;ku:North Kalimantan;sa:North Sulawesi;st:Central Sulawesi;sn:South Sulawesi;sg:Southeast Sulawesi;go:Gorontalo;sr:West Sulawesi;ma:Maluku;mu:North Maluku;pa:Papua;pb:West Papua")
ctry("ae", ["r", "w", "dg"], "az:Abu Dhabi;aj:Ajman;fu:Fujairah;sh:Sharjah;du:Dubai;rk:Ras Al Khaimah;uq:Umm Al Quwain")
ctry("za", ["dg", "y", "b"], "ec:Eastern Cape;fs:Free State;gp:Gauteng;kzn:KwaZulu-Natal;lp:Limpopo;mp:Mpumalanga;nc:Northern Cape;nw:North West;wc:Western Cape")
ctry("ng", ["dg", "w", "dg"], "ab:Abia;ad:Adamawa;ak:Akwa Ibom;an:Anambra;ba:Bauchi;by:Bayelsa;be:Benue;bo:Borno;cr:Cross River;de:Delta;eb:Ebonyi;ed:Edo;ek:Ekiti;en:Enugu;fc:Federal Capital Territory;go:Gombe;im:Imo;ji:Jigawa;kd:Kaduna;kn:Kano;kt:Katsina;ke:Kebbi;ko:Kogi;kw:Kwara;la:Lagos;na:Nasarawa;ni:Niger;og:Ogun;on:Ondo;os:Osun;oy:Oyo;pl:Plateau;ri:Rivers;so:Sokoto;ta:Taraba;yo:Yobe;za:Zamfara")
ctry("et", ["dg", "y", "r"], "aa:Addis Ababa;af:Afar;am:Amhara;be:Benishangul-Gumuz;dd:Dire Dawa;ga:Gambela;ha:Harari;or:Oromia;sn:Southern Nations;so:Somali;ti:Tigray;si:Sidama;sw:South West Ethiopia")
ctry("km", ["dg", "w", "r"], "a:Anjouan;g:Grande Comore;m:Moheli")
ctry("mu", ["r", "b", "y"], "ro:Rodrigues")
ctry("st", ["dg", "y", "r"], "p:Principe")

# ================================================================ wave 5: regions confirmed (web research) to have flags
# ---- Philippines: provincial flags (Wikipedia 'Flags of the provinces of the Philippines'): field colour + provincial seal ----
def phseal(f):
    if f in ("y", "w", "lb", "s", "a", "o"):
        return [("disc", 0.5, 0.5, 14, "b"), ("ring", 0.5, 0.5, 10, "y", 1.8), ("disc", 0.5, 0.5, 4.5, "y")]
    return [("disc", 0.5, 0.5, 14, "w"), ("ring", 0.5, 0.5, 10, "b", 1.8), ("disc", 0.5, 0.5, 4.5, "y")]

r("phabr", "Abra", "f:g", *phseal("g"))
r("phagn", "Agusan del Norte", "f:y", *phseal("y"))
r("phags", "Agusan del Sur", "f:y", *phseal("y"))
r("phakl", "Aklan", "f:y", *phseal("y"))
r("phalb", "Albay", "f:w", *phseal("w"))
r("phant", "Antique", "f:g", *phseal("g"))
r("phapa", "Apayao", "f:y", *phseal("y"))
r("phaur", "Aurora", "f:g", *phseal("g"))
r("phbas", "Basilan", "f:dg", *phseal("dg"))
r("phban", "Bataan", "f:w", *phseal("w"))
r("phbtn", "Batanes", "f:m", *phseal("m"))
r("phben", "Benguet", "f:w", *phseal("w"))
r("phbil", "Biliran", "f:n", *phseal("n"))
r("phbul", "Bulacan", "f:g", *phseal("g"))
r("phcan", "Camarines Norte", "f:w", *phseal("w"))
r("phcas", "Camarines Sur", "f:b", *phseal("b"))
r("phcam", "Camiguin", "f:g", *phseal("g"))
r("phcap", "Capiz", "f:lb", *phseal("lb"))
r("phcat", "Catanduanes", "f:g", *phseal("g"))
r("phcav", "Cavite", "f:w", *phseal("w"))
r("phceb", "Cebu", "f:y", *phseal("y"))
r("phnco", "Cotabato", "f:w", *phseal("w"))
r("phcom", "Davao de Oro", "f:br", *phseal("br"))
r("phdav", "Davao del Norte", "f:lb", *phseal("lb"))
r("phdas", "Davao del Sur", "f:b", *phseal("b"))
r("phdvo", "Davao Occidental", "f:g", *phseal("g"))
r("phdao", "Davao Oriental", "f:n", *phseal("n"))
r("phdin", "Dinagat Islands", "f:w", *phseal("w"))
r("phgui", "Guimaras", "f:y", *phseal("y"))
r("phifu", "Ifugao", "f:b", *phseal("b"))
r("philn", "Ilocos Norte", "f:w", *phseal("w"))
r("phils", "Ilocos Sur", "f:m", *phseal("m"))
r("phili", "Iloilo", "f:w", *phseal("w"))
r("phisa", "Isabela", "f:g", *phseal("g"))
r("phkal", "Kalinga", "f:w", *phseal("w"))
r("phlun", "La Union", "f:w", *phseal("w"))
r("phlan", "Lanao del Norte", "f:y", *phseal("y"))
r("phlas", "Lanao del Sur", "f:y", *phseal("y"))
r("phmad", "Marinduque", "f:g", *phseal("g"))
r("phmas", "Masbate", "f:lb", *phseal("lb"))
r("phmdc", "Mindoro Occidental", "f:w", *phseal("w"))
r("phmdr", "Mindoro Oriental", "f:w", *phseal("w"))
r("phmgn", "Maguindanao del Norte", "f:w", *phseal("w"))
r("phmgs", "Maguindanao del Sur", "f:w", *phseal("w"))
r("phmsc", "Misamis Occidental", "f:y", *phseal("y"))
r("phmsr", "Misamis Oriental", "f:w", *phseal("w"))
r("phmou", "Mountain Province", "f:y", *phseal("y"))
r("phnec", "Negros Occidental", "f:lb", *phseal("lb"))
r("phner", "Negros Oriental", "f:n", *phseal("n"))
r("phnsa", "Northern Samar", "f:o", *phseal("o"))
r("phnue", "Nueva Ecija", "f:w", *phseal("w"))
r("phnuv", "Nueva Vizcaya", "f:g", *phseal("g"))
r("phplw", "Palawan", "f:y", *phseal("y"))
r("phpam", "Pampanga", "f:w", *phseal("w"))
r("phpan", "Pangasinan", "f:y", *phseal("y"))
r("phque", "Quezon", "f:b", *phseal("b"))
r("phqui", "Quirino", "f:o", *phseal("o"))
r("phriz", "Rizal", "f:lb", *phseal("lb"))
r("phrom", "Romblon", "f:w", *phseal("w"))
r("phwsa", "Samar", "f:w", *phseal("w"))
r("phsar", "Sarangani", "f:w", *phseal("w"))
r("phsig", "Siquijor", "f:g", *phseal("g"))
r("phslu", "Sulu", "f:g", *phseal("g"))
r("phsun", "Surigao del Norte", "f:b", *phseal("b"))
r("phsur", "Surigao del Sur", "f:w", *phseal("w"))
r("phtar", "Tarlac", "f:w", *phseal("w"))
r("phtaw", "Tawi-Tawi", "f:y", *phseal("y"))
r("phzmb", "Zambales", "f:w", *phseal("w"))
r("phzan", "Zamboanga del Norte", "f:y", *phseal("y"))
r("phzas", "Zamboanga del Sur", "f:y", *phseal("y"))
r("phzsi", "Zamboanga Sibugay", "f:w", *phseal("w"))

def _redo(code, name, base, *ov):
    REG[:] = [x for x in REG if x[0] != code]
    r(code, name, base, *ov)


_redo("phbtg", "Batangas", "h:b,w,r", ("shield", 0.5, 0.5, 18, 22, "w", "y"))
_redo("phboh", "Bohol", "v:n,w,r", ("disc", 0.5, 0.5, 13, "w"), ("ring", 0.5, 0.5, 9, "dg", 2), ("star", 0.86, 0.2, 4, "b"))
_redo("phbuk", "Bukidnon", "h:w,r,k", ("shield", 0.5, 0.5, 14, 18, "y", "y"), ("rect", 0.485, 0.28, 0.515, 0.72, "y"))
_redo("phcag", "Cagayan", "h:n,y,dg", ("shield", 0.3, 0.5, 14, 18, "n", "w"), ("stars", 29, 0.3, 0.5, 14, 1.3, "w"))
_redo("phlas", "Lanao del Sur", "f:g", *phseal("g"))
_redo("phlag", "Laguna", "f:y", ("shield", 0.5, 0.45, 18, 22, "dg", "dg"), ("star", 0.38, 0.85, 2.4, "dg"), ("star", 0.46, 0.85, 2.4, "dg"), ("star", 0.54, 0.85, 2.4, "dg"), ("star", 0.62, 0.85, 2.4, "dg"))
_redo("pheas", "Eastern Samar", "v:n,w,r", ("disc", 0.5, 0.5, 13, "n"), ("ring", 0.5, 0.5, 9, "y", 2))
_redo("phley", "Leyte", "h:n,w,r", ("disc", 0.5, 0.5, 14, "w"), ("ring", 0.5, 0.5, 10, "n", 1.8), ("disc", 0.5, 0.5, 4.5, "y"))
_redo("phsor", "Sorsogon", "h:b,w,b/1,2,1", ("disc", 0.5, 0.5, 13, "w"), ("ring", 0.5, 0.5, 9, "b", 2), ("disc", 0.5, 0.5, 4, "y"))
_redo("phsco", "South Cotabato", "h:n,w", ("tri", 0.42, "y"), ("disc", 0.14, 0.5, 8, "w"), ("ring", 0.14, 0.5, 5.5, "n", 1.4))
_redo("phsle", "Southern Leyte", "f:dg", ("rect", 0.28, 0, 0.3, 1, "w"), ("rect", 0, 0.34, 1, 0.37, "w"), ("disc", 0.29, 0.355, 8, "dg"), ("ring", 0.29, 0.355, 8, "w", 1.6))
_redo("phsuk", "Sultan Kudarat", "f:w", ("disc", 0.5, 0.5, 13, "lime"), ("disc", 0.5, 0.5, 6, "w"))

# ---- Kenya: county flags (Wikipedia 'Flags of counties of Kenya', gazetted designs); counties whose design is not documented are left out ----
r("ke01", "Baringo", "h:dg,y,br", ('shield', 0.5, 0.5, 14, 18, 'lb', 'w'))
r("ke02", "Bomet", "d:lb,dg", ('bend', 'w', 9))
r("ke03", "Bungoma", "h:b,r,k", ('tri', 0.3, 'dg'), ('disc', 0.12, 0.5, 5, 'w'))
r("ke04", "Busia", "h:dg,w,b", ('rect', 0.46, 0.3, 0.54, 0.7, 'br'), ('diamond', 0.5, 0.5, 0.14, 0.26, 'y'))
r("ke05", "Elgeyo-Marakwet", "h:br,w,dg", ('shield', 0.5, 0.5, 14, 18, 'y', 'br'))
r("ke06", "Embu", "h:dg,y", ('bar', 'h', 0.47, 0.53, 'w'))
r("ke07", "Garissa", "h:b,y,b,y,b,y,b", ('rect', 0, 0, 0.3, 1, 'r'), ('disc', 0.15, 0.5, 9, 'y'), ('ring', 0.15, 0.5, 7, 'b', 1.8))
r("ke08", "Homa Bay", "h:o,b,dg", ('shield', 0.5, 0.5, 15, 19, 'y', 'w'))
r("ke09", "Isiolo", "h:dg,y", ('tri', 0.42, 'w'), ('shield', 0.15, 0.5, 10, 13, 'dg', 'k'))
r("ke10", "Kajiado", "h:b,w,dg/3,1,3", ('shield', 0.5, 0.5, 14, 18, 'w', 'k'))
r("ke11", "Kakamega", "h:dg,w,y", ('shield', 0.5, 0.5, 14, 18, 'w', 'k'))
r("ke12", "Kericho", "h:dg,y,dg", ('disc', 0.5, 0.5, 9, 'w'))
r("ke13", "Kiambu", "h:br,w,dg", ('bar', 'h', 0.37, 0.41, 'b'), ('bar', 'h', 0.59, 0.63, 'b'), ('disc', 0.5, 0.5, 9, 'w'), ('ring', 0.5, 0.5, 7, 'br', 1.6))
r("ke14", "Kilifi", "h:y,dg,b", ('shield', 0.5, 0.5, 15, 19, 'dg', 'w'))
r("ke15", "Kirinyaga", "d:dg,y", ('bend', 'w', 9), ('disc', 0.5, 0.5, 9, 'w'))
r("ke16", "Kisii", "h:b,w,dg", ('disc', 0.5, 0.5, 8, 'y'))
r("ke20", "Laikipia", "f:dg", ('disc', 0.5, 0.5, 19, 'w'), ('shield', 0.5, 0.5, 13, 16, 'dg', 'w'))
r("ke21", "Lamu", "f:w", ('bar', 'h', 0.7, 0.8, 'b'), ('bar', 'h', 0.88, 0.98, 'b'), ('disc', 0.5, 0.3, 7, 'r'))
r("ke22", "Machakos", "h:k,b,y,r,dg", ('disc', 0.5, 0.5, 13, 'w'), ('disc', 0.5, 0.5, 6, 'br'))
r("ke23", "Makueni", "v:b,w,dg", ('shield', 0.5, 0.5, 13, 17, 'w', 'k'))
r("ke24", "Mandera", "f:r", ('tri', 0.45, 'k'), ('tri', 0.3, 'r'), ('tri', 0.18, 'dg'))
r("ke25", "Marsabit", "h:dg,b,w,b,dg/3,0.4,2,0.4,3")
r("ke27", "Migori", "f:dg", ('ring', 0.5, 0.5, 15, 'w', 5), ('stars', 8, 0.5, 0.5, 15, 2, 'y'))
r("ke28", "Mombasa", "v:b,w,b/1,2,1", ('shield', 0.5, 0.5, 13, 17, 'y', 'b'))
r("ke29", "Muranga", "h:k,y,dg", ('shield', 0.5, 0.5, 14, 18, 'w', 'y'))
r("ke30", "Nairobi City", "f:dg", ('tri', 0.78, 'w'), ('tri', 0.72, 'y'))
r("ke34", "Nyamira", "h:y,w,dg")
r("ke35", "Nyandarua", "f:dg", ('rect', 0, 0, 0.14, 0.2, 'lb'), ('rect', 0.86, 0.8, 1, 1, 'lb'), ('rect', 0.86, 0, 1, 0.2, 'k'), ('rect', 0, 0.8, 0.14, 1, 'k'), ('disc', 0.5, 0.5, 10, 'w'))
r("ke36", "Nyeri", "h:b,dg,br")
r("ke37", "Samburu", "h:b,w,r/3,1,3", ('shield', 0.5, 0.5, 14, 18, 'w', 'k'))
r("ke39", "Taita-Taveta", "d:o,dg")
r("ke40", "Tana River", "h:r,dg", ('bar', 'h', 0.4, 0.6, 'w'), ('bar', 'h', 0.38, 0.4, 'k'), ('bar', 'h', 0.6, 0.62, 'k'))
r("ke41", "Tharaka-Nithi", "h:dg,b,br")
r("ke42", "Trans Nzoia", "f:y", ('rect', 0, 0, 0.3, 1, 'dg'), ('rect', 0.3, 0, 0.33, 1, 'br'), ('shield', 0.58, 0.5, 15, 19, 'y', 'k'))
r("ke43", "Turkana", "f:lb", ('bar', 'h', 0.82, 1, 'br'), ('bend', 'dg', 3), ('shield', 0.5, 0.5, 12, 15, 'w', 'k'))
r("ke44", "Uasin Gishu", "h:dg,w,y", ('shield', 0.5, 0.5, 14, 18, 'w', 'k'))
r("ke45", "Vihiga", "f:dg", ('tri', 0.62, 'w'), ('tri', 0.58, 'y'), ('tri', 0.28, 'br'))
r("ke46", "Wajir", "h:br,w,dg/1,2,1", ('crescent', 0.5, 0.5, 9, 'y'))
# ---- Mexico: de jure and de facto state flags (Wikipedia 'State flags of Mexico'): coat of arms on white; Jalisco and Tlaxcala have their own designs ----
r("mxagu", "Aguascalientes", "f:w", ("shield", 0.5, 0.5, 24, 30, "w", "r"), ("disc", 0.5, 0.48, 7, "b"), ("star", 0.5, 0.48, 4, "y"))
r("mxbcn", "Baja California", "f:w", ("shield", 0.5, 0.5, 24, 30, "w", "r"), ("disc", 0.5, 0.48, 7, "b"), ("star", 0.5, 0.48, 4, "y"))
r("mxbcs", "Baja California Sur", "f:w", ("shield", 0.5, 0.5, 24, 30, "w", "r"), ("disc", 0.5, 0.48, 7, "b"), ("star", 0.5, 0.48, 4, "y"))
r("mxcam", "Campeche", "f:w", ("shield", 0.5, 0.5, 24, 30, "w", "r"), ("disc", 0.5, 0.48, 7, "b"), ("star", 0.5, 0.48, 4, "y"))
r("mxchp", "Chiapas", "f:w", ("shield", 0.5, 0.5, 24, 30, "w", "r"), ("disc", 0.5, 0.48, 7, "b"), ("star", 0.5, 0.48, 4, "y"))
r("mxchh", "Chihuahua", "f:w", ("shield", 0.5, 0.5, 24, 30, "w", "r"), ("disc", 0.5, 0.48, 7, "b"), ("star", 0.5, 0.48, 4, "y"))
r("mxcmx", "Mexico City", "f:w", ("shield", 0.5, 0.5, 24, 30, "w", "r"), ("disc", 0.5, 0.48, 7, "b"), ("star", 0.5, 0.48, 4, "y"))
r("mxcoa", "Coahuila", "f:w", ("shield", 0.5, 0.5, 24, 30, "w", "r"), ("disc", 0.5, 0.48, 7, "b"), ("star", 0.5, 0.48, 4, "y"))
r("mxcol", "Colima", "f:w", ("shield", 0.5, 0.5, 24, 30, "w", "r"), ("disc", 0.5, 0.48, 7, "b"), ("star", 0.5, 0.48, 4, "y"))
r("mxdur", "Durango", "f:w", ("shield", 0.5, 0.5, 24, 30, "w", "r"), ("disc", 0.5, 0.48, 7, "b"), ("star", 0.5, 0.48, 4, "y"))
r("mxgua", "Guanajuato", "f:w", ("shield", 0.5, 0.5, 24, 30, "w", "r"), ("disc", 0.5, 0.48, 7, "b"), ("star", 0.5, 0.48, 4, "y"))
r("mxgro", "Guerrero", "f:w", ("shield", 0.5, 0.5, 24, 30, "w", "r"), ("disc", 0.5, 0.48, 7, "b"), ("star", 0.5, 0.48, 4, "y"))
r("mxhid", "Hidalgo", "f:w", ("shield", 0.5, 0.5, 24, 30, "w", "r"), ("disc", 0.5, 0.48, 7, "b"), ("star", 0.5, 0.48, 4, "y"))
r("mxmex", "State of Mexico", "f:w", ("shield", 0.5, 0.5, 24, 30, "w", "r"), ("disc", 0.5, 0.48, 7, "b"), ("star", 0.5, 0.48, 4, "y"))
r("mxmic", "Michoacan", "f:w", ("shield", 0.5, 0.5, 24, 30, "w", "r"), ("disc", 0.5, 0.48, 7, "b"), ("star", 0.5, 0.48, 4, "y"))
r("mxmor", "Morelos", "f:w", ("shield", 0.5, 0.5, 24, 30, "w", "r"), ("disc", 0.5, 0.48, 7, "b"), ("star", 0.5, 0.48, 4, "y"))
r("mxnay", "Nayarit", "f:w", ("shield", 0.5, 0.5, 24, 30, "w", "r"), ("disc", 0.5, 0.48, 7, "b"), ("star", 0.5, 0.48, 4, "y"))
r("mxnle", "Nuevo Leon", "f:w", ("shield", 0.5, 0.5, 24, 30, "w", "r"), ("disc", 0.5, 0.48, 7, "b"), ("star", 0.5, 0.48, 4, "y"))
r("mxoax", "Oaxaca", "f:w", ("shield", 0.5, 0.5, 24, 30, "w", "r"), ("disc", 0.5, 0.48, 7, "b"), ("star", 0.5, 0.48, 4, "y"))
r("mxpue", "Puebla", "f:w", ("shield", 0.5, 0.5, 24, 30, "w", "r"), ("disc", 0.5, 0.48, 7, "b"), ("star", 0.5, 0.48, 4, "y"))
r("mxque", "Queretaro", "f:w", ("shield", 0.5, 0.5, 24, 30, "w", "r"), ("disc", 0.5, 0.48, 7, "b"), ("star", 0.5, 0.48, 4, "y"))
r("mxroo", "Quintana Roo", "f:w", ("shield", 0.5, 0.5, 24, 30, "w", "r"), ("disc", 0.5, 0.48, 7, "b"), ("star", 0.5, 0.48, 4, "y"))
r("mxslp", "San Luis Potosi", "f:w", ("shield", 0.5, 0.5, 24, 30, "w", "r"), ("disc", 0.5, 0.48, 7, "b"), ("star", 0.5, 0.48, 4, "y"))
r("mxsin", "Sinaloa", "f:w", ("shield", 0.5, 0.5, 24, 30, "w", "r"), ("disc", 0.5, 0.48, 7, "b"), ("star", 0.5, 0.48, 4, "y"))
r("mxson", "Sonora", "f:w", ("shield", 0.5, 0.5, 24, 30, "w", "r"), ("disc", 0.5, 0.48, 7, "b"), ("star", 0.5, 0.48, 4, "y"))
r("mxtab", "Tabasco", "f:w", ("shield", 0.5, 0.5, 24, 30, "w", "r"), ("disc", 0.5, 0.48, 7, "b"), ("star", 0.5, 0.48, 4, "y"))
r("mxtam", "Tamaulipas", "f:w", ("shield", 0.5, 0.5, 24, 30, "w", "r"), ("disc", 0.5, 0.48, 7, "b"), ("star", 0.5, 0.48, 4, "y"))
r("mxver", "Veracruz", "f:w", ("shield", 0.5, 0.5, 24, 30, "w", "r"), ("disc", 0.5, 0.48, 7, "b"), ("star", 0.5, 0.48, 4, "y"))
r("mxzac", "Zacatecas", "f:w", ("shield", 0.5, 0.5, 24, 30, "w", "r"), ("disc", 0.5, 0.48, 7, "b"), ("star", 0.5, 0.48, 4, "y"))
r("mxjal", "Jalisco", "v:b,y", ("disc", 0.5, 0.5, 16, "w"), ("ring", 0.5, 0.5, 12, "r", 2), ("star", 0.5, 0.5, 6, "dg"))
r("mxtla", "Tlaxcala", "d:w,r", ("shield", 0.5, 0.5, 20, 26, "w", "y"))
# ---- Sweden: all 21 counties have an arms flag (the county coat of arms across the whole flag) ----
ctry("se", ["b", "y", "b"], "ab:Stockholm County;ac:Vasterbotten County;bd:Norrbotten County;c:Uppsala County;d:Sodermanland County;e:Ostergotland County;f:Jonkoping County;g:Kronoberg County;h:Kalmar County;i:Gotland County;k:Blekinge County;m:Skane County;n:Halland County;o:Vastra Gotaland County;s:Varmland County;t:Orebro County;u:Vastmanland County;w:Dalarna County;x:Gavleborg County;y:Vasternorrland County;z:Jamtland County")
# ---- Norway: counties with a county flag by regulation ----
r("no34", "Innlandet", "f:dg", ("disc", 0.5, 0.5, 18, "g"), ("rect", 0.4, 0.4, 0.6, 0.44, "dg"), ("rect", 0.4, 0.5, 0.6, 0.54, "dg"), ("rect", 0.4, 0.6, 0.6, 0.64, "dg"))
r("no39", "Vestfold", "f:r", ("crown", 0.5, 0.5, 2.8, "y"))
r("no40", "Telemark", "f:y", ("rect", 0.48, 0.28, 0.52, 0.78, "k"), ("diamond", 0.57, 0.34, 0.16, 0.2, "k"))
r("no56", "Finnmark", "f:k", ("rect", 0.36, 0.44, 0.64, 0.72, "y"), ("rect", 0.36, 0.3, 0.43, 0.44, "y"), ("rect", 0.46, 0.3, 0.54, 0.44, "y"), ("rect", 0.57, 0.3, 0.64, 0.44, "y"))


# ================================================================ traced designs (Wikimedia Commons flag geometry redrawn in the cloth kit)
import colorsys, json
TRACED_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "subdiv_traced.json")
TRACED = json.load(open(TRACED_PATH)) if os.path.exists(TRACED_PATH) else {}
_CK = {}


def _hex(h):
    return tuple(int(h[i:i + 2], 16) for i in (1, 3, 5))


def _tohex(r, g, b):
    return "#%02X%02X%02X" % tuple(max(0, min(255, round(v * 255))) for v in (r, g, b))


# Commons colours are print-accurate and read dull next to the RGI cloth kit (§13.5), so traced fills snap to
# the shared flag ramps when close in hue and lightness, and otherwise get a ramp lifted to the same vibrancy.
SNAP = ("red", "green", "gold", "navy", "sky", "cobalt", "saffron", "wine", "amber")


def _hls(hx):
    return colorsys.rgb_to_hls(*[v / 255 for v in _hex(hx)])


def _lift(l):
    return l + (0.5 - l) * 0.3


def _snap(h, l, s_):
    best, bd, raw, l = None, 1.0, l, _lift(l)
    for k in SNAP:
        hk, lk, sk = _hls(flaglib.GRAD[k][1])
        # the maroon and brown ramps are only for colours that really are that dark
        if k in ("wine", "amber") and raw > 0.32:
            continue
        dh = min(abs(h - hk), 1 - abs(h - hk)) * 360
        d = (dh / 18) ** 2 + ((l - lk) / 0.26) ** 2
        if d < bd:
            best, bd = k, d
    return best


def ckey(hx):
    """Map an arbitrary flag colour to a ramp key; called per flag, `_CK` is reset in `build_one`."""
    if hx in _CK:
        return _CK[hx]
    h, l, s_ = _hls(hx)
    chroma = (max(_hex(hx)) - min(_hex(hx))) / 255
    if l < 0.17:
        k = "ink"
    elif l > 0.9 and (s_ < 0.3 or chroma < 0.08):
        k = "pearl"
    elif s_ < 0.1:
        k = "silver" if l > 0.45 else "ink"
    else:
        for src, k2 in _CK.items():
            if k2 not in ("ink", "pearl", "silver") and sum((a - b_) ** 2 for a, b_ in zip(_hex(hx), _hex(src))) < 28 ** 2:
                _CK[hx] = k2
                return k2
        k = _snap(h, l, s_) if s_ >= 0.35 and l <= 0.8 else None
        # two distinct source colours must not collapse into one ramp inside a single flag
        if k is None or k in _CK.values():
            k = "t" + hx[1:].upper()
            # pastels and tints are already light; lifting them would turn them into saturated mid-tones
            s2, l2 = (s_, l) if l > 0.8 else (max(s_, min(0.88, s_ * 1.2 + 0.12)), min(0.68, max(0.32, _lift(l))))
            core = colorsys.hls_to_rgb(h, l2, s2)
            hi = colorsys.hls_to_rgb(h, min(0.94, l2 + 0.14), s2 * 0.92)
            lo = colorsys.hls_to_rgb((h - 0.015) % 1, max(0.12, l2 - 0.13), min(1, s2 * 1.05))
            flaglib.GRAD[k] = [_tohex(*hi), _tohex(*core), _tohex(*lo)]
    _CK[hx] = k
    return k


def traced_layers(code):
    out, base = [], None
    for i, ly in enumerate(TRACED[code]):
        key = ckey(ly["fill"])
        polys = []
        for pl in ly["polys"]:
            pts = [(X0 + W * x, Y0 + H * y) for x, y in pl]
            if len(pts) > 1 and pts[0] == pts[-1]:
                pts = pts[:-1]
            if len(pts) >= 3:
                polys.append(dens(pts, 2.4))
        if not polys:
            continue
        full = len(ly["polys"]) == 1 and len(ly["polys"][0]) <= 5 and all(-0.01 <= x <= 1.01 and -0.01 <= y <= 1.01 for x, y in ly["polys"][0]) and \
            (max(x for x, _ in ly["polys"][0]) - min(x for x, _ in ly["polys"][0])) > 0.98 and (max(y for _, y in ly["polys"][0]) - min(y for _, y in ly["polys"][0])) > 0.98
        if i == 0 and full:
            base = key
            continue
        if len(polys) == 1:
            out.append((polys[0], key, None))
        else:
            out.append((polys, key, None, "m", ly.get("rule", "nonzero")))
    return out, (base or (out[0][1] if out else "pearl"))

# ================================================================ runner
def title_codes(stem):
    return " ".join("U+" + p.upper() for p in stem.split("-"))


def stem_of(code):
    return "-".join(["1f3f4"] + [f"{0xE0000 + ord(c):x}" for c in code] + ["e007f"])


def build_one(code, name, base, ov):
    stem = stem_of(code)
    if code in TRACED:
        _CK.clear()
        L, bk = traced_layers(code)
    else:
        L, bk = base_layers(base)
        for o in ov:
            L += overlay(o)
    title = f"Flag: {name} ({title_codes(stem)})".replace("&", "and")
    desc = f"Sillymoji flag of {name} subdivision tag sequence: a softly waving stylised cloth in the regional colours, with satin wave overlay and periwinkle hem.".replace("&", "and")
    used = []
    for it in L:
        for k in (it[1], it[2][0] if it[2] else None):
            if k and k not in used:
                used.append(k)
    if bk != "pearl" and bk not in used:
        used.append(bk)
    flaglib.build(stem, title, desc, L, used, base=bk)
    return stem


def main(filters):
    os.makedirs(flaglib.OUT, exist_ok=True)
    n = 0
    for code, name, base, ov in REG:
        if filters and not any(f.lower() in code or f.lower() in name.lower() for f in filters):
            continue
        build_one(code, name, base, ov)
        n += 1
    print("wrote", n, "of", len(REG), "subdivision flags")


if __name__ == "__main__":
    main(sys.argv[1:])
