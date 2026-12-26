"""Clears broken lettering from the seals and ribbons of subdivision flags; rewrites only those entries of subdiv_traced.json.

usage: .venv/bin/python scripts/flags/retrace_lettering.py [--src DIR] [CODE ...]      (no CODE = every recipe)

Letters 2px tall came out of the first trace as crumbs.  Vector sources give them back whole; those of bitmaps go as a whole and leave
a clean ring or ribbon (spec 13.3, rules 4 and 5).  Every recipe must run on the entry as it was before.
"""
import json
import math
import os
import sys

from retrace import band, cover, layer
import retrace_europe as europe
import trace_flag

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "subdiv_traced.json")


def box(x0, y0, x1, y1):
    return lambda x, y, aspect: x0 <= x <= x1 and y0 <= y <= y1


def ring(cx, cy, r0, r1, y0=0.0, y1=1.0):
    """Radii are shares of the flag's height; y0 and y1 cut the ring to an arc."""
    return lambda x, y, aspect: r0 <= math.hypot((x - cx) * aspect, y - cy) <= r1 and y0 <= y <= y1


def wipe(fills, *regions, most=0.1):
    """Drop every outline that lies whole inside one region and is narrower than `most`, so that rings and ribbons keep their edges.
    A letter cut out of its ground is an outline of the ground's colour; no `fills` means every colour."""
    def step(layers):
        aspect, out = layers[0]["aspect"], []
        for i, l in enumerate(layers):
            polys = [p for p in l["polys"] if i == 0 or fills and l["fill"] not in fills or max(x for x, _ in p) - min(x for x, _ in p) > most or
                     not any(all(inside(x, y, aspect) for x, y in p) for inside in regions)]
            if polys:
                out.append({**l, "polys": polys})
        return out
    return step


def refill(fill, to, region):
    """Letters traced as one outline whose gaps in the ribbon show the field: they take the colour of the ribbon."""
    def step(layers):
        aspect, out, moved = layers[0]["aspect"], [], []
        for l in layers:
            hit = [p for p in l["polys"] if l["fill"] == fill and all(region(x, y, aspect) for x, y in p)]
            moved += hit
            out.append({**l, "polys": [p for p in l["polys"] if p not in hit]})
        return out + [layer(to, *moved)]       # last, so that no colour of the arms changes its ramp
    return step


def whole_disc(layers):
    """South Cotabato: the seal was a hole in the yellow field, so it stayed on the wave while the shield on it settled."""
    out = []
    for l in layers:
        hole = [p for p in l["polys"] if l["fill"] == "#fcd116" and 0.02 < min(x for x, _ in p) and max(x for x, _ in p) - min(x for x, _ in p) > 0.2]
        polys = [p for p in l["polys"] if p not in hole]
        if l["fill"] == "#0092df":      # bits of letters had grown onto the outline of the blue disc
            polys = [europe.ellipse(0.139, 0.488, 0.084, 0.168, n=96) if max(x for x, _ in p) - min(x for x, _ in p) > 0.16 else p for p in polys]
            polys = layer("", *polys)["polys"]
        out.append({**l, "polys": polys})
        if hole:
            out.append(layer(W, europe.ellipse(0.139, 0.489, 0.1085, 0.217, n=96)))
    return out


def whole(code, tolerance):
    """The vector source again, letters included: the first trace dropped every I, whose area is under its limit."""
    def step(layers):
        area = trace_flag.area
        trace_flag.area = lambda p: area(p) * 8
        try:
            return europe.fine(code, tolerance, 10 ** 6)
        finally:
            trace_flag.area = area
    return step


def borno(layers):
    """The name is white; the trace reads its dark shadow.  The motto on the ribbon of the arms is 1px tall."""
    out = []
    for i, l in enumerate(layers):
        name = [p for p in l["polys"] if i and l["fill"] == "#3c6f45" and max(y for _, y in p) < 0.81]
        rest = [p for p in l["polys"] if p not in name]
        out += [layer(W, *name)] * bool(name) + [{**l, "polys": rest}] * bool(rest)
    return wipe(["#252118", K], box(0.46, 0.51, 0.62, 0.58), most=0.04)(out)


W, K = "#ffffff", "#000000"
RECIPES = {
    "phsor": [wipe([W], ring(0.5, 0.5, 0.205, 0.283))],
    "phcat": [wipe(["#010100"], ring(0.5, 0.5, 0.245, 0.318))],
    "pheas": [wipe(["#e7c541"], ring(0.5, 0.5, 0.17, 0.25)), band(0.5, 0.5, 0.187, 0.238, "#1d3050")],
    "phsco": [wipe(["#29156e", "#0092df", "#fcd116", W], ring(0.1405, 0.489, 0.14, 0.23, 0, 0.42), ring(0.1405, 0.489, 0.14, 0.23, 0.57, 1), most=0.03), whole_disc],
    "etaa": [wipe(["#df463b"], ring(0.5, 0.5, 0.29, 0.38))],
    "etdd": [whole("etdd", 0.35)],
    "usfl": [whole("usfl", 0.7)],
    "ngba": [wipe([W], ring(0.5, 0.5, 0.235, 0.34))],
    "idbb": [wipe(["#034ea2"], box(0.4, 0.21, 0.6, 0.285), ring(0.5, 0.46, 0.115, 0.21, 0.24, 0.51)), wipe(None, box(0.42, 0.655, 0.58, 0.72))],
    "idkr": [wipe(["#77b830"], box(0.37, 0.71, 0.64, 0.82), most=0.2), refill("#030402", "#f8ed66", lambda x, y, aspect: y > 0.76 - 1.2 * abs(x - 0.5) and y < 0.82),
             lambda layers: layers + [layer("#f8ed66", [(0.385, 0.735), (0.43, 0.752), (0.43, 0.785), (0.385, 0.765)])]],
    "idku": [wipe(["#1d1b19"], box(0.36, 0.25, 0.64, 0.325), box(0.4, 0.66, 0.6, 0.75))],
    "idjb": [wipe(["#1d1919"], box(0.33, 0.55, 0.42, 0.8), box(0.4, 0.68, 0.6, 0.8), box(0.57, 0.55, 0.68, 0.8))],
    "idpb": [wipe(["#010100"], box(0.38, 0.7, 0.62, 0.8), most=0.05)],
    "idss": [wipe([W], box(0.4, 0.65, 0.6, 0.76))],
    "idbe": [wipe(["#016f92"], box(0.41, 0.6, 0.59, 0.69))],
    "idks": [wipe([W], box(0.38, 0.625, 0.46, 0.75), box(0.54, 0.625, 0.62, 0.75), box(0.4, 0.675, 0.6, 0.75))],
    "idji": [whole("idji", 0.45)],
    "idnb": [wipe(["#21409a", "#0db14b", "#6dcff6"], box(0.4, 0.58, 0.6, 0.67))],
    "idja": [whole("idja", 0.3)],
    "mxchh": [whole("mxchh", 0.3)],
    "mxoax": [wipe([K], box(0.38, 0.75, 0.62, 0.88))],
    "usma": [whole("usma", 0.35)],
    "usga": [whole("usga", 0.3)],
    "ke15": [wipe([W, "#184e21"], box(0.37, 0.62, 0.63, 0.745), most=0.24)],
    "ke29": [wipe([W], box(0.33, 0.05, 0.67, 0.16), box(0.25, 0.8, 0.75, 0.95))],
    "ngbe": [wipe(["#4c574d", "#12963a", "#282b1c", "#020202", "#59b12c"], box(0.38, 0.598, 0.62, 0.66))],
    "ngyo": [wipe(["#252118", K], box(0.4, 0.68, 0.62, 0.78))],
    "ngbo": [whole("ngbo", 0.45), borno],
    "pant": [wipe(["#004a98"], ring(0.5, 0.5, 0.27, 0.35, 0.5, 1), box(0.3, 0.1, 0.7, 0.32), most=0.11), cover(0.5, 0.5, 0.29, 0.329, -48, 48, "#004a98"),
             cover(0.5, 0.5, 0.29, 0.329, 95.5, 264.5, "#004a98")],
}


def main(argv):
    if argv[:1] == ["--src"]:
        europe.SRC, argv = argv[1], argv[2:]
    data = json.load(open(OUT))
    for code in argv or RECIPES:
        before = sum(len(l["polys"]) for l in data[code])
        for step in RECIPES[code]:
            data[code] = step(data[code])
        print(code, before, "->", sum(len(l["polys"]) for l in data[code]), "outlines")
    with open(OUT, "w") as fh:
        fh.write(json.dumps(data, separators=(",", ":")))


if __name__ == "__main__":
    main(sys.argv[1:])
