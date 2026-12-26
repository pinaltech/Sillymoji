"""Later repairs of single subdivision flags; rewrites only those entries of subdiv_traced.json.

usage: .venv/bin/python scripts/flags/retrace_details.py [--src DIR] CODE ...      (no CODE = every recipe)

Like retrace.py, a recipe that edits the current layers must run on the entry as it was before the repair.
"""
import json
import sys

import fetch_commons
import retrace_europe as europe
import trace_raster as tr
from retrace import K, W, layer, letters, rect
from retrace_europe import base, charge, ellipse, fine, points, source
from trace_flag import area


# ---------------------------------------------------------------- rounder outlines
def extent(p):
    return min(x for x, _ in p), min(y for _, y in p), max(x for x, _ in p), max(y for _, y in p)


def finest(code):
    """Every outline of the source, almost unsimplified."""
    path = source(code)
    if path.endswith(".svg") and code not in fetch_commons.RASTER:
        try:
            return fine(code, 0.24, 10 ** 6)
        except Exception:      # noqa: BLE001  (picosvg cannot flatten it: the first import traced its pixels too)
            pass
    coarse = tr.simplify_closed
    tr.simplify_closed = lambda p, eps: coarse(p, min(eps, 0.0006))
    try:
        return tr.trace(path, 10 ** 6, tr.LINES.get(code))
    finally:
        tr.simplify_closed = coarse


def rounder(code):
    """Swap each large outline for the same one with more points.  Small marks keep theirs, and repairs made since the import stay."""
    def step(old):
        found = [(l["fill"], p, extent(p), abs(area(p))) for l in finest(code) for p in l["polys"]]

        def swap(fill, p):
            box, size = extent(p), abs(area(p))
            if len(p) < 7 or max(box[2] - box[0], box[3] - box[1]) < 0.09:
                return p
            close = [(max(abs(a - b) for a, b in zip(box, b2)) + abs(size - a2), len(q), q) for f, q, b2, a2 in found
                     if f == fill and len(q) > len(p) and max(abs(a - b) for a, b in zip(box, b2)) < 0.012 and abs(size - a2) < 0.06 * size + 0.0002]
            if not close:
                return p
            q = min(close)[2]
            return q if (area(q) > 0) == (area(p) > 0) else q[::-1]
        return [{**l, "polys": [[[round(x, 4), round(y, 4)] for x, y in swap(l["fill"], p)] for p in l["polys"]]} for l in old]
    return step


def finer(code, budget=4500):
    """The whole flag again, with the points that the first import had to save."""
    def step(old):
        path = source(code)
        if path.endswith(".svg"):
            return fine(code, 0.24, budget)
        coarse = tr.simplify_closed
        tr.simplify_closed = lambda p, eps: coarse(p, eps * 0.45)
        try:
            return tr.trace(path, budget)
        finally:
            tr.simplify_closed = coarse
    return step


# ---------------------------------------------------------------- one function per flag, `old` = its current layers
def ke20(old):
    green = "#149941"
    def px(*pts):
        return [(x / 1400, y / 913) for x, y in pts]
    motto = px((462, 688), (620, 722), (700, 726), (800, 713), (938, 684), (944, 716), (800, 749), (690, 761), (610, 749), (466, 719))
    name = px((575, 175), (700, 146), (825, 175), (805, 258), (715, 240), (608, 256))
    crest = charge("ke20", [W, "#d2b18d", "#392816", K, "#957958", "#335daa", "#0a4f1f", "#8cd3f6", green], [green], (0.17, 0, 0.83, 0.99),
                   main=W, mode=5, budget=3400, eps=0.0006, wipe=[("poly", "#d2b18d", motto), ("poly", green, name)])
    return [base(green, old[0]["aspect"])] + crest


def ngab(old):
    red, gold = "#ad1519", "#fabd00"
    fields = [base(red, old[0]["aspect"]), layer(gold, rect(0, 0.25, 1, 0.75))]
    crest = charge("ngab", ["#101a21", "#cfb686", "#365a37", red, gold, "#8bb7c8", "#f9f1e0", "#8a6a4a"], [red, gold], (0.14, 0.05, 0.86, 0.93),
                   main="#101a21", mode=5, budget=4200, eps=0.0006)
    return fields + crest


def idjt(old):
    crest = charge("idjt", [K, W, "#12b04a", "#e81a24", "#3a8ccf", "#ffee00"], ["#ffcd00"], (0.31, 0.24, 0.69, 0.73), main=K, mode=3, budget=2600, eps=0.0005,
                   wipe=[("rect", "#ffcd00", 0.43, 0.65, 0.57, 0.69)])
    return [old[0]] + crest


def ke42(old):
    wheel = charge("ke42", ["#8a4a32", "#eeecf2", "#030349", "#0a4c3f", "#3a1a24", "#d99a60"], ["#fdad04"], (0.39, 0.25, 0.75, 0.78),
                   main="#8a4a32", mode=3, budget=2200, eps=0.0006)
    rest = [{**l, "polys": [p for p in l["polys"] if not (extent(p)[0] > 0.38 and extent(p)[1] > 0.24)]} for l in old]
    return [l for l in rest if l["polys"]] + wheel


def lk2(old):
    return letters(source("lk2"), old, [("rect", 0.07, 0.8045, 0.5, 0.925), ("rect", 0.5, 0.82, 0.935, 0.905)], ["#663333"], [W, "#cf0a2c", "#e78595"], grow=5, fill="#5e2e2e", small=0.01)


def phakl(old):
    seal = letters(source("phakl"), old[:2], [("rect", 0.414, 0.455, 0.586, 0.74)], [K], ["#ffbb34", "#fe0202"], grow=3)
    shield = {**seal[-1], "polys": [p for p in seal[-1]["polys"] if extent(p)[1] < 0.67]}      # without scraps of the scroll below it
    return seal[:-1] + [shield] + old[4:]


def phzsi(old):
    return letters(source("phzsi"), finer("phzsi")(old), [("ring", 0.5, 0.5, 0.278, 0.377)], [K], ["#fed702", "#7a857d"], grow=3)


def usmo(old):
    """The two discs under the stars are true ellipses instead of samples of one."""
    def true(l):
        x0, y0, x1, y1 = extent(l["polys"][0])
        disc = len(l["polys"]) == 1 and len(l["polys"][0]) == 41 and y1 - y0 > 0.35
        return {**l, "polys": layer("", ellipse((x0 + x1) / 2, (y0 + y1) / 2, (x1 - x0) / 2, (y1 - y0) / 2, n=96)[:-1])["polys"]} if disc else l
    return [true(l) for l in finer("usmo")(old)]


def rukhm(old):
    """The image ends in an empty strip beside the fly, which was drawn as a white field."""
    end = extent(old[1]["polys"][0])[2]
    return [base(W, round(old[0]["aspect"] * end, 3))] + [{**l, "polys": [[[round(x / end, 4), y] for x, y in p] for p in l["polys"]]} for l in old[1:]]


def ngek(old):
    """The book and the ribbon are drawn: in the source they are a few pixels of blended colour."""
    cx, cy, a = 0.501, 0.456, old[0]["aspect"]

    def px(*pts):
        return [((x - 1002) / 496, (y - 10) / 331) for x, y in pts]

    def disc(r):
        return ellipse(cx, cy, r / a, r, n=96)
    scene = charge("ngek", ["#975622", "#039632", "#ffce29", "#fff773", "#274305", "#7cc6ea"], [], (0.32, 0.2, 0.68, 0.71), shape=[disc(0.219)], only=True, mode=9, budget=900)
    page = [px((1206, 254), (1221, 220), (1236, 217), (1249, 220.5), (1249, 250)), px((1251, 250), (1251, 220.5), (1264, 217), (1279, 220), (1294, 254))]
    band = [(1184 + 132 * i / 12, 252 - 10 * (1 - (i / 6 - 1) ** 2)) for i in range(13)]
    band = px(*band, *[(x, y + 31) for x, y in band[::-1]])
    tails = [px((1150, 231), (1190, 235), (1200, 262), (1186, 274), (1157, 268), (1161, 250)), px((1350, 231), (1310, 235), (1300, 262), (1314, 274), (1343, 268), (1339, 250))]
    keep = [{**l, "polys": [p for p in l["polys"] if extent(p)[3] > 0.9]} for l in old[:3]]
    return [l for l in keep if l["polys"]] + [layer("#d4934d", disc(0.338)), layer(W, disc(0.312)), layer("#975622", disc(0.232))] + scene + [
        layer("#8a5a3a", px((1202, 257), (1219, 217), (1250, 217), (1281, 217), (1298, 257))), layer("#f8e6d0", *page), layer("#7a0a12", *tails), layer("#ef1018", band)]


def usoh(old):
    """The burgee fills the rectangle (spec 13.4): no wedge at the fly, and the outer stripes run along the edge, without the ground beside the taper."""
    red = old[1]["fill"]
    stripes = [layer(red, rect(0, y, 1, y + 0.155)) for y in (0, 0.4225, 0.845)]
    return [base(old[0]["fill"], old[0]["aspect"])] + stripes + rounder("usoh")(old)[3:]


RECIPES = {f.__name__: f for f in (ke20, ngab, idjt, ke42, lk2, phakl, phzsi, usmo, ngek, rukhm, usoh)}
RECIPES.update({c: finer(c) for c in ("usks", "ussd", "clrm", "phriz", "phdin", "aru")})
RECIPES.update({c: rounder(c) for c in "arx brce cllr cz51 etdd jp44 ke16 ngog pecus phcav phdao phmou phmsc phnco "
                                       "phsun phzan ruba ruin rukc rukk twcyq twmia usmt uswy veg vep".split()})


def main(argv):
    if argv[:1] == ["--src"]:
        europe.SRC, argv = argv[1], argv[2:]
    data = json.load(open(europe.OUT))
    for code in argv or RECIPES:
        before = len(points(data[code]))
        data[code] = RECIPES[code](data[code])
        print(code, before, "->", len(points(data[code])), "points,", len(data[code]), "layers")
    with open(europe.OUT, "w") as fh:
        fh.write(json.dumps(data, separators=(",", ":")))


if __name__ == "__main__":
    main(sys.argv[1:])
