"""Re-trace or repair single subdivision flags; rewrites only those entries of subdiv_traced.json.

usage: .venv/bin/python scripts/flags/retrace.py [--src DIR] CODE ...      (no CODE = every recipe)

A recipe starts from the Commons source (`trace`) or keeps the current layers, then applies `edit` and `LETTERS`.
Run it on the entries as they are before the repair: `edit` steps are not all idempotent.
"""
import glob
import json
import math
import os
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

import emblem
import flaglib
import trace_raster as tr
from trace_flag import area, simplify_closed

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "subdiv_traced.json")
W, K = "#ffffff", "#000000"


def rgb(h):
    return tuple(int(h[i:i + 2], 16) for i in (1, 3, 5))


def erase(im, shapes):
    """Paint over lettering and other detail that cannot survive 128px.  Coordinates are image fractions, radii shares of the height."""
    d = ImageDraw.Draw(im)
    w, h = im.size
    for kind, colour, *a in shapes:
        if kind == "rect":
            d.rectangle((a[0] * w, a[1] * h, a[2] * w, a[3] * h), fill=colour)
        elif kind == "poly":
            d.polygon([(x * w, y * h) for x, y in a[0]], fill=colour)
        elif kind == "disc":
            cx, cy, r = a[0] * w, a[1] * h, a[2] * h
            d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=colour)
        elif kind == "ring":
            cx, cy, r0, r1 = a[0] * w, a[1] * h, a[2] * h, a[3] * h
            d.ellipse((cx - r1, cy - r1, cx + r1, cy + r1), outline=colour, width=round(r1 - r0))
    return im


def thicken(im, lines):
    """Widen line art of one colour (inside a box) so that it survives the trace."""
    px = np.asarray(im).astype(float)
    for colour, px_wide, *box in lines:
        w, h = im.size
        x0, y0, x1, y1 = box or (0, 0, 1, 1)
        near = np.linalg.norm(tr.lab(px) - tr.lab(rgb(colour)), axis=-1) < 30
        keep = np.zeros(near.shape, bool)
        keep[int(y0 * h):int(y1 * h), int(x0 * w):int(x1 * w)] = True
        grown = np.asarray(Image.fromarray(((near & keep) * 255).astype("uint8")).filter(ImageFilter.MaxFilter(px_wide | 1))) > 0
        px[grown] = rgb(colour)
    return Image.fromarray(px.astype("uint8"))


def inside(shapes, x, y, aspect):
    """Is image point (x, y) in any ("rect", x0, y0, x1, y1) or ("ring", cx, cy, r0, r1) shape?  Radii are shares of the height."""
    for kind, *a in shapes:
        if kind == "rect" and a[0] <= x <= a[2] and a[1] <= y <= a[3]:
            return True
        if kind == "ring" and a[2] <= math.hypot((x - a[0]) * aspect, y - a[1]) <= a[3]:
            return True
    return False


def letters(path, layers, where, ink=None, ground=None, grow=5, fill=None, small=0.0012):
    """Remove the small pieces in `where` (broken lettering); with `ink` and `ground` colours, trace the words whole from the source."""
    aspect = layers[0]["aspect"]
    layers = [{**l, "polys": l["polys"] if i == 0 else [p for p in l["polys"] if not (abs(area(p)) < small and all(inside(where, x, y, aspect) for x, y in p))]}
              for i, l in enumerate(layers)]
    layers = [l for l in layers if l["polys"]]
    if not ink:
        return layers
    width, tr.WIDTH = tr.WIDTH, 2800
    im, _ = tr.load(path, smooth=False)
    tr.WIDTH = width
    plab = tr.lab(np.asarray(im))
    h, w = plab.shape[:2]

    def nearest(cols):
        return np.min([np.linalg.norm(plab - tr.lab(rgb(c)), axis=-1) for c in cols], axis=0)
    region = Image.new("L", (w, h), 0)
    d = ImageDraw.Draw(region)
    for kind, *a in where:
        if kind == "rect":
            d.rectangle((a[0] * w, a[1] * h, a[2] * w, a[3] * h), fill=255)
        else:
            for r, v in ((a[3], 255), (a[2], 0)):
                d.ellipse((a[0] * w - r * h, a[1] * h - r * h, a[0] * w + r * h, a[1] * h + r * h), fill=v)
    region = np.asarray(region) > 0
    mask = (nearest(ink) < nearest(ground)) & region
    img = Image.fromarray((mask * 255).astype("uint8"))
    if grow:
        img = img.filter(ImageFilter.MaxFilter(grow))
    pad = 6
    f = np.pad(np.asarray(Image.fromarray(np.pad(np.asarray(img), pad)).filter(ImageFilter.GaussianBlur(1.0)), float) / 255, 1)
    safe = np.asarray(Image.fromarray((region * 255).astype("uint8")).filter(ImageFilter.MinFilter(9))) > 0
    rings = []
    for ring in tr.contours(f):
        pts = [((x - pad - 0.5) / w, (y - pad - 0.5) / h) for x, y in ring]
        # ink-coloured ground reaches the region's edge; letters do not
        if abs(area(pts)) > 0.000006 and all(safe[min(h - 1, max(0, int(y * h))), min(w - 1, max(0, int(x * w)))] for x, y in pts):
            pts = simplify_closed(pts, 0.0007)
            if len(pts) > 2:
                rings.append(pts)
    return layers + [layer(fill or ink[0], *rings, rule="evenodd")]


def raster(path, colours=None, shapes=(), lines=(), budget=4200, min_poly=0.00006, mode=7, blur=1.1, eps=0.0012):
    im, aspect = tr.load(path)
    im = erase(im.copy(), shapes)
    im = thicken(im, lines)
    px = np.asarray(im)
    h, w = px.shape[:2]
    cols = np.array([rgb(c) for c in colours], float) if colours else tr.palette(px)
    plab, best, label = tr.lab(px), np.full((h, w), np.inf), np.zeros((h, w), int)
    for i, c in enumerate(cols):
        d = ((plab - tr.lab(c)) ** 2).sum(-1)
        label[d < best] = i
        best = np.minimum(best, d)
    if mode:
        label = np.asarray(Image.fromarray(label.astype("uint8")).filter(ImageFilter.ModeFilter(mode))).astype(int)
    order = [i for i in np.argsort(-np.bincount(label.ravel(), minlength=len(cols))) if (label == i).any()]
    rank = np.zeros(len(cols), int)
    rank[order] = range(len(order))
    ranked = rank[label]
    hexes = ["#%02x%02x%02x" % tuple(int(round(v)) for v in cols[i]) for i in order]
    pad = 6

    def rings_of(mask):
        m = Image.fromarray((np.pad(mask, pad, mode="edge") * 255).astype("uint8")).filter(ImageFilter.GaussianBlur(blur))
        f = np.pad(np.asarray(m, float) / 255, 1)
        return [[((x - pad - 0.5) / w, (y - pad - 0.5) / h) for x, y in r] for r in tr.contours(f)]

    raw = []
    for k in range(1, len(order)):
        own = Image.fromarray(((ranked == k) * 255).astype("uint8"))
        grown = np.asarray(own.filter(ImageFilter.MaxFilter(9))) > 0
        rings = [r for r in rings_of((ranked == k) | (grown & (ranked > k))) if abs(area(r)) > min_poly]
        if rings:
            raw.append((hexes[k], rings))
    while True:
        layers = [{"fill": c, "polys": [p for p in (simplify_closed(r, eps) for r in rs) if len(p) > 2], "rule": "evenodd"} for c, rs in raw]
        if sum(len(p) for l in layers for p in l["polys"]) <= budget or eps > 0.006:
            break
        eps *= 1.15
    for l in layers:
        l["polys"] = [[[round(min(1.02, max(-0.02, x)), 4), round(min(1.02, max(-0.02, y)), 4)] for x, y in p] for p in l["polys"]]
    full = [[0, 0], [1, 0], [1, 1], [0, 1], [0, 0]]
    return [{"fill": hexes[0], "polys": [full], "aspect": round(aspect, 3)}] + [l for l in layers if l["polys"]]


def drop(layers, test):
    """Remove every polygon for which `test(layer index, fill, x0, y0, x1, y1)` holds."""
    out = []
    for i, l in enumerate(layers):
        polys = []
        for p in l["polys"]:
            xs, ys = [x for x, _ in p], [y for _, y in p]
            if i == 0 or not test(i, l["fill"], min(xs), min(ys), max(xs), max(ys)):
                polys.append(p)
        if polys:
            out.append({**l, "polys": polys})
    return out


def recolor(layers, table):
    return [{**l, "fill": table.get(l["fill"], l["fill"])} for l in layers]


def rect(x0, y0, x1, y1):
    return [[x0, y0], [x1, y0], [x1, y1], [x0, y1]]


def layer(fill, *polys, **kw):
    return {"fill": fill, "polys": [[[round(x, 4), round(y, 4)] for x, y in p] for p in polys], **kw}


def star(cx, cy, r, aspect, turn=0):
    """Five-pointed star; `r` is a share of the flag's height, `turn` is in degrees clockwise from upright."""
    a = [math.radians(turn + 36 * i) for i in range(10)]
    return [[cx + (r if i % 2 == 0 else r * 0.382) * math.sin(t) / aspect, cy - (r if i % 2 == 0 else r * 0.382) * math.cos(t)] for i, t in enumerate(a)]


def with_base(layers, fill):
    return [{**layers[0], "fill": fill}]


def bevwv(layers):
    blue = [[(162, 0), (162, 216), (252, 216), (72, 0)], [(0, 108), (324, 108), (324, 180), (0, 36)],
            [(0, 180), (0, 216), (72, 216), (252, 0), (324, 0), (324, 36)]]
    return [layers[0]] + [layer("#0033cc", [(x / 324, y / 216) for x, y in p]) for p in blue] + [l for l in layers if l["fill"] == "#ff0000"]


def brsp(layers):
    stripes = [layer("#212125", rect(0, 2 * k / 13, 1, (2 * k + 1) / 13)) for k in range(7)]
    stars = [layer("#ffec00", star(x / 1950, y / 1300, 75 / 1300, 1.5)) for x in (100, 650) for y in (100, 400)]
    canton = [l for l in layers if l["fill"] == "#c40008"]
    charge = [l for l in layers if l["fill"] == "#294292" or (l["fill"] == "#ffffff" and len(l["polys"][0]) > 20)]
    return [layers[0]] + stripes + canton + stars + charge


def my10(layers):
    if len(layers) > 4 and layers[1]["polys"][0] == rect(0, 0, 0.5, 0.5):
        return layers
    return [layers[0], layer("#d2232a", rect(0, 0, 0.5, 0.5)), layer("#d2232a", rect(0.5, 0.5, 1, 1))] + layers[1:]


def usmd(layers):
    white, red = [], []
    for x, y in ((0.5, 0), (0, 0.5)):
        white += [rect(x, y, x + 0.25, y + 0.25), rect(x + 0.25, y + 0.25, x + 0.5, y + 0.5)]
        red += [rect(x + 0.25, y, x + 0.5, y + 0.25), rect(x, y + 0.25, x + 0.25, y + 0.5)]
    crosses = [l for l in layers[2:] if len(l["polys"][0]) > 6]
    return layers[:2] + [layer("#ffffff", q) for q in white] + [layer("#9d2235", q) for q in red] + crosses


def on_wave(layers, test):
    return [{**l, "wave": True} if test(i, l) else l for i, l in enumerate(layers)]


def extent(l):
    xs, ys = [x for p in l["polys"] for x, _ in p], [y for p in l["polys"] for _, y in p]
    return min(xs), min(ys), max(xs), max(ys)


def chgr(layers):
    return on_wave(layers, lambda i, l: l["fill"] in ("#0068b3", "#fddd04"))


def cz31(layers):
    def px(*pts):
        return [(x / 465, y / 310) for x, y in pts]
    walls = px((233, 311), (233, 270), (293, 270), (293, 222), (319, 222), (319, 270), (327, 270), (327, 209), (369, 209), (369, 270),
               (377, 270), (377, 222), (405, 222), (405, 270), (466, 270), (466, 311))
    roofs = [px((289, 228), (306, 194), (323, 228)), px((322, 216), (348, 178), (374, 216)), px((374, 228), (391, 194), (408, 228))]
    keep = [l for l in layers if not (extent(l)[0] >= 0.49 and extent(l)[1] >= 0.49 and l["fill"] != "#ba2b1a")]
    return keep + [layer("#ffffff", walls, wave=True), layer("#ffc800", *roofs, wave=True)]


def cz42(layers):
    def px(*pts):
        return [(x / 465, y / 310) for x, y in pts]
    top = [(x + dx, y) for x in (300, 321.5, 343, 364.5, 385) for dx, y in ((0, 46), (0, 33), (13, 33), (13, 46))]
    castle = px(*top, (398, 65), (388, 65), (388, 130), (310, 130), (310, 65), (300, 65))
    gate = [i for i, l in enumerate(layers) if extent(l)[0] > 0.7 and extent(l)[1] > 0.2 and extent(l)[3] < 0.42 and not (len(l["polys"]) == 2 and len(l["polys"][0]) == 5)]
    water = [l for l in layers[65:72]]
    out = [layers[0], layers[1], layer("#ffffff", castle, wave=True)]
    out += [{**layers[i], "wave": True} for i in gate]
    rest = [l for l in layers[59:] if l not in water]
    return out + water + rest


def usoh(layers):
    def at(x, y, turn):
        return star((4.944272 + x) / 26, (8 + y) / 16, 0.72 / 16, 1.625, turn)

    def spun(radius, deg):
        return radius * math.cos(math.radians(deg)), radius * math.sin(math.radians(deg))
    s3 = [(3.944272, 0.0), (5.944272, -9.650225), (5.944272, 9.650225)]
    s6 = [(3.944272, 63.434949), (3.944272, 92.576212)] + [(r, a + 121.717474) for r, a in s3] + [(3.944272, 150.858737)]
    stars = [at(7.944272, 0, 90), at(-3.944272, 0, 270)] + [at(*spun(r, a), 90 + a) for r, a in s3]
    for r, a in s6:
        x, y = spun(r, a)
        stars += [at(x, y, 90 + a), at(x, -y, 90 - a)]
    return layers[:6] + [layer("#ffffff", p) for p in stars]


def arm(layers):
    cx, cy = 0.5015, 0.252

    def sun(long, short, core):
        out = []
        for i in range(32):
            r = long if i % 4 == 0 else short if i % 4 == 2 else core
            a = math.radians(11.25 * i)
            out.append((cx + r * math.sin(a) / 0.847, cy - r * math.cos(a)))
        return out
    i = next(i for i, l in enumerate(layers) if l["fill"] == "#ffd42a")
    head = [l for l in layers[:i] if l["fill"] != "#ac8800"]
    return head + [layer("#ac8800", sun(0.158, 0.134, 0.078)), layer("#ffd42a", sun(0.146, 0.122, 0.07))] + layers[i:]


def huhb(layers):
    """Two crowned shields with their supporters on one base; the source arms shatter at any trace resolution."""
    border = drop(layers, lambda i, fill, x0, y0, x1, y1: y0 > 0.01 and y1 < 0.99 and x1 < 0.99)
    out = []

    def add(fill, pts, rim=0.0):
        if rim:
            cx, cy = sum(x for x, _ in pts) / len(pts), sum(y for _, y in pts) / len(pts)
            grown = []
            for x, y in pts:
                d = math.hypot(x - cx, y - cy) or 1
                grown.append((x + (x - cx) * rim / d, y + (y - cy) * rim / d))
            out.append(layer("#3b1a2e", put(grown)))
        out.append(layer(fill, put(pts)))
    # the group must stay under 56% of the flag's width, or it bends with the wave instead of settling as one piece
    scale = 0.92

    def put(pts):
        return [((256 + (x - 256) * scale) / 512, (160 + (y - 160) * scale) / 308) for x, y in pts]

    def oval(cx, cy, rx, ry):
        return [(cx + rx * math.cos(math.radians(a)), cy + ry * math.sin(math.radians(a))) for a in range(0, 360, 12)]

    def box(x0, y0, x1, y1):
        return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]

    def heater(cx, top, w, h):
        side = [(cx + w / 2, top), (cx + w / 2, top + h * 0.5), (cx + w * 0.42, top + h * 0.72), (cx + w * 0.24, top + h * 0.9)]
        return side + [(cx, top + h)] + [(2 * cx - x, y) for x, y in reversed(side)]

    for x, tunic in ((134, "#e20909"), (378, "#2b5cf0")):
        add("#f5b98a", oval(x, 141, 11, 12), rim=4)
        add(tunic, [(x - 9, 154), (x + 9, 154), (x + 16, 199), (x - 16, 199)], rim=4)
        add("#ffd42a", box(x - 10, 199, x + 10, 222), rim=4)
    for x, mantle in ((199, "#e20909"), (313, "#2b5cf0")):
        for d in (-1, 1):
            add(mantle, oval(x + d * 38, 121, 17, 26), rim=4)
    add("#ffd42a", oval(199, 169, 47, 53), rim=5)
    add("#2b5cf0", oval(199, 169, 35, 41))
    add("#ffffff", [(182, 196), (176, 190), (214, 140), (224, 136), (220, 146)])
    add("#ffd42a", oval(188, 185, 10, 10))
    add("#ffd42a", heater(313, 116, 98, 108), rim=5)
    add("#2b5cf0", heater(313, 127, 76, 85))
    add("#ffd42a", [(300, 138), (313, 148), (326, 138), (320, 160), (327, 176), (299, 176), (306, 160)])
    add("#ffffff", [(281, 190), (296, 170), (309, 185), (322, 168), (345, 190), (332, 201), (294, 201)])
    for x in (199, 313):
        add("#ffd42a", [(x - 32, 112), (x - 37, 74), (x - 17, 90), (x, 66), (x + 17, 90), (x + 37, 74), (x + 32, 112)], rim=5)
        add("#e20909", box(x - 24, 98, x + 24, 106))
    add("#e20909", [(192, 46), (206, 46), (211, 72), (187, 72)], rim=4)
    add("#f5b98a", oval(199, 39, 9, 9), rim=4)
    add("#ffd42a", [(224, 240), (288, 240), (274, 259), (256, 275), (238, 259)], rim=5)
    add("#9aa6d4", box(116, 222, 396, 240), rim=5)
    return border + out


RECIPES = {"chgr": {"edit": [chgr]}, "cz31": {"edit": [cz31]}, "cz42": {"edit": [cz42]}, "usoh": {"edit": [usoh]},
           "arm": {"edit": [arm]}, "kr49": {"recolor": {"#727376": "#373435"}}, "huhb": {"trace": {}, "edit": [huhb]},
           **{c: {"trace": {}} for c in ("phili", "usid", "usny", "usva", "uswv")},
           "mxbcn": {"trace": {"colours": [W, "#f7941e", "#e31e24", "#1a1210", "#f6c08a", "#0a8a4a", "#0a7ac0", "#8c3438", "#b8bcc4"],
                               "shapes": [("poly", "#e31e24", [(0.452, 0.262), (0.475, 0.243), (0.525, 0.243), (0.548, 0.262), (0.548, 0.298), (0.452, 0.298)])],
                               "budget": 5000}},
           "mxcoa": {"trace": {"colours": [W, "#d9a030", "#e8c478", "#3b1a2e", "#2f7d22", "#8cb428", "#3aa0e0", "#b0431a"],
                               "shapes": [("rect", "#d9a030", 0.335, 0.4, 0.388, 0.74), ("rect", "#d9a030", 0.355, 0.735, 0.645, 0.815),
                                          ("rect", "#d9a030", 0.612, 0.4, 0.662, 0.74)], "budget": 5000}},
           "phdvo": {"trace": {"colours": ["#007a3a", "#ffd400", "#648c3c", W, "#c3cf6e", "#2a78d0", "#aab0b8", "#c0392b", "#a8743c", "#222222"],
                               "budget": 5000}},
           "philn": {"trace": {"colours": [W, "#6a32f0", "#ffcc18", "#c01818", "#1a8838", "#151515", "#a8a8b4"]}},
           "pkkp": {"trace": {"colours": ["#004414", W],
                              # the fort gate and the peaks behind it, solid instead of brick and rock hairlines
                              "shapes": [("poly", W, [(0.425, 0.635), (0.425, 0.505), (0.437, 0.505), (0.437, 0.525), (0.449, 0.525), (0.449, 0.505),
                                                      (0.462, 0.505), (0.462, 0.555), (0.475, 0.555), (0.475, 0.535), (0.488, 0.535), (0.488, 0.555),
                                                      (0.512, 0.555), (0.512, 0.535), (0.525, 0.535), (0.525, 0.555), (0.538, 0.555), (0.538, 0.505),
                                                      (0.551, 0.505), (0.551, 0.525), (0.563, 0.525), (0.563, 0.505), (0.575, 0.505), (0.575, 0.635),
                                                      (0.521, 0.635), (0.521, 0.59), (0.51, 0.572), (0.49, 0.572), (0.479, 0.59), (0.479, 0.635)]),
                                         ("poly", W, [(0.397, 0.478), (0.432, 0.43), (0.447, 0.445), (0.477, 0.36), (0.496, 0.405), (0.517, 0.35),
                                                      (0.548, 0.43), (0.562, 0.415), (0.603, 0.478)])],
                              "lines": [(W, 11, 0.36, 0.22, 0.64, 0.68), (W, 11, 0.33, 0.73, 0.67, 0.85)], "mode": 5}},
           "pkpb": {"trace": {"colours": ["#004414", W],
                              "lines": [(W, 9, 0.18, 0.38, 0.33, 0.9), (W, 9, 0.67, 0.38, 0.82, 0.9), (W, 9, 0.33, 0.78, 0.67, 0.9)],
                              "mode": 5, "budget": 6000}},
           "ven": {"trace": {"shapes": [("rect", "#74acdf", 0.42, 0.17, 0.595, 0.545), ("rect", "#74acdf", 0.444, 0.12, 0.47, 0.17),
                                      # the statue: thin machete, straight and bent arm clear of a round head, gown
                                      ("poly", K, [(0.436, 0.25), (0.437, 0.14), (0.445, 0.11), (0.45, 0.15), (0.448, 0.25)]),
                                      ("poly", K, [(0.429, 0.265), (0.453, 0.265), (0.46, 0.36), (0.497, 0.43), (0.484, 0.48), (0.435, 0.375)]),
                                      ("poly", K, [(0.52, 0.43), (0.567, 0.362), (0.548, 0.25), (0.571, 0.24), (0.594, 0.37), (0.536, 0.48)]),
                                      ("disc", K, 0.441, 0.262, 0.027), ("disc", K, 0.559, 0.24, 0.029),
                                      ("disc", K, 0.507, 0.345, 0.054), ("rect", K, 0.498, 0.38, 0.517, 0.44),
                                      ("poly", K, [(0.48, 0.425), (0.536, 0.425), (0.531, 0.49), (0.543, 0.6), (0.473, 0.6), (0.485, 0.49)])], "mode": 5}},
           "idba": {"trace": {}}, "bevwv": {"edit": [bevwv]}, "brsp": {"edit": [brsp]}, "my10": {"edit": [my10]}, "usmd": {"edit": [usmd]}}


def ring(cx, cy, r0, r1):
    return ("ring", cx, cy, r0, r1)


def box(x0, y0, x1, y1):
    return ("rect", x0, y0, x1, y1)


# each entry is a list of letters() calls: (shapes, ink, ground, extra keywords)
LETTERS = {
    "brpi": [([box(0.02, 0.305, 0.37, 0.37)], [W], ["#0d1096"], {})],
    "clan": [([ring(0.5, 0.5, 0.172, 0.243)], ["#ffd700"], ["#0033aa"], {})],
    "clar": [([box(0.27, 0.755, 0.44, 0.9), box(0.56, 0.755, 0.73, 0.9), box(0.44, 0.8, 0.56, 0.9)], [K], [W], {})],
    "hube": [([box(0.35, 0.85, 0.65, 0.92)], [K, "#e8c83c"], [W], {"fill": K, "grow": 3})],
    "huso": [([box(0.3, 0.76, 0.41, 0.95), box(0.41, 0.825, 0.59, 0.95), box(0.59, 0.76, 0.72, 0.95)], [K], ["#ffcc33"], {})],
    "husz": [([box(0.18, 0.62, 0.37, 0.82), box(0.37, 0.705, 0.63, 0.82), box(0.63, 0.62, 0.83, 0.82)], [K, "#e8d020"], [W], {"fill": K, "grow": 3})],
    "idsr": [([box(0.339, 0.2015, 0.661, 0.2535)], [W], ["#ff0000"], {}), ([box(0.4, 0.69, 0.6, 0.768)], None, None, {})],
    "ke16": [([ring(0.5, 0.497, 0.205, 0.283)], None, None, {})],
    "mxmor": [([box(0.335, 0.13, 0.655, 0.228), box(0.335, 0.752, 0.655, 0.845), box(0.328, 0.13, 0.382, 0.845), box(0.607, 0.13, 0.664, 0.845)],
               [K], ["#eeeeee"], {}), ([box(0.41, 0.315, 0.59, 0.36)], None, None, {})],
    "ngek": [([ring(0.501, 0.44, 0.218, 0.288), box(0.3, 0.66, 0.7, 0.99)], None, None, {}), ([box(0.3, 0.8, 0.7, 0.99)], None, None, {"small": 1})],
    "ngkn": [([box(0.34, 0.82, 0.66, 0.93)], [K], [W], {}),
             ([box(0.42, 0.66, 0.58, 0.72)], None, None, {})],
    "ngni": [([box(0.32, 0.705, 0.68, 0.8)], [W], ["#0095da"], {}), ([box(0.32, 0.802, 0.68, 0.89)], None, None, {})],
    "phbtn": [([ring(0.501, 0.5, 0.271, 0.348)], None, None, {})],
    "phcom": [([ring(0.501, 0.501, 0.185, 0.292)], ["#4a2400"], ["#f2d230"], {})],
    "phkal": [([ring(0.5, 0.5, 0.264, 0.352)], [W], ["#d0021b"], {})],
    "phmdc": [([ring(0.501, 0.5, 0.279, 0.355)], [K], ["#0a8a3c"], {})],
    "phmgn": [([ring(0.5, 0.5, 0.247, 0.313)], [K], [W], {})],
    "phmgs": [([ring(0.5, 0.5, 0.233, 0.315)], [K], ["#fdfbec"], {})],
    "phmsc": [([ring(0.5, 0.5, 0.271, 0.346)], [K], [W], {})],
    "usct": [([box(0.27, 0.69, 0.355, 0.765), box(0.35, 0.745, 0.54, 0.855), box(0.565, 0.68, 0.73, 0.815)], ["#0c2d83"], [W, "#ffd200"], {})],
    "usde": [([box(0.25, 0.87, 0.75, 0.96)], [W], ["#669ea6"], {}), ([box(0.38, 0.665, 0.62, 0.735)], None, None, {})],
    "usil": [([box(0.36, 0.83, 0.64, 0.92)], ["#002060"], [W], {})],
    "usnd": [([box(0.3, 0.805, 0.7, 0.935)], [W], ["#a6192e"], {"grow": 3, "small": 0.005}), ([box(0.34, 0.31, 0.45, 0.385), box(0.55, 0.31, 0.64, 0.385)], None, None, {})],
    "mxbcn": [([box(0.36, 0.68, 0.45, 0.86), box(0.45, 0.726, 0.56, 0.86), box(0.56, 0.68, 0.645, 0.86)], None, None, {"small": 0.01})],
    "phdvo": [([ring(0.5, 0.595, 0.15, 0.192)], None, None, {}),
              ([ring(0.5, 0.63, 0.34, 0.54), box(0.3, 0.9, 0.7, 0.995)], [W], ["#007a3a"], {"small": 0.006, "grow": 7})],
    "phili": [([ring(0.5, 0.5, 0.215, 0.35)], None, None, {"small": 1}), ([ring(0.5, 0.5, 0.236, 0.328)], ["#0a0a50"], [W], {"grow": 5})],
    "philn": [([ring(0.5, 0.5, 0.255, 0.37)], None, None, {"small": 1}), ([ring(0.5, 0.5, 0.262, 0.336)], [K], [W], {})],
    "vem": [([box(0.0, 0.284, 0.2, 0.332)], None, None, {})],
}


def cover(cx, cy, r0, r1, a0, a1, fill):
    """Paint a clean band over a seal ring whose lettering cannot be traced; angles are clockwise from twelve o'clock."""
    def step(layers):
        aspect = layers[0]["aspect"]

        def arc(r, angles):
            return [(cx + r * math.sin(math.radians(a)) / aspect, cy - r * math.cos(math.radians(a))) for a in angles]
        angles = [a0 + (a1 - a0) * i / 40 for i in range(41)]
        return layers + [layer(fill, arc(r1, angles) + arc(r0, angles[::-1]))]
    return step


# applied after LETTERS
COVERS = {"ngek": cover(0.501, 0.44, 0.222, 0.284, -138, 138, "#fffffe"),
          "phbtn": cover(0.501, 0.5, 0.275, 0.343, -180, 180, "#ffcd00")}


def band(cx, cy, r0, r1, fill):
    return cover(cx, cy, r0, r1, -180, 180, fill)


AFTER = {"ven": [lambda l: upright_statue(l)],
         "mxbcn": [lambda l: recolor(l, {"#b8bcc4": "#c5cce6"})],
         "phdvo": [cover(0.5, 0.603, 0.155, 0.204, -180, 180, "#648c3c")],
         "mxcoa": [lambda l: recolor(l, {"#d9a030": "#ffd42a", "#e8c478": "#ffe680"})],
         "phili": [band(0.5, 0.5, 0.325, 0.339, "#0a0a50"), band(0.5, 0.5, 0.227, 0.239, "#0a0a50")],
         "philn": [band(0.5, 0.5, 0.343, 0.357, "#8890c0")]}


def solid_quarters(index, fields, holes):
    """Give quarter fields no charge-shaped holes: a hole stays on the wave when its charge settles and shows as a second copy."""
    def step(layers):
        l = layers[index]
        rest = [p for k, p in enumerate(l["polys"]) if k not in fields and not holes(k, p)]
        return layers[:index] + [{**l, "polys": [l["polys"][k] for k in fields]}, {**l, "polys": rest}] + layers[index + 1:]
    return step


def in_white_quarter(k, p):
    """A quartered flag's top left or bottom right."""
    x, y = sum(x for x, _ in p) / len(p), sum(y for _, y in p) / len(p)
    return (x < 0.5) == (y < 0.5)


def set_field(layers):
    """Solid red chief with whole white roses and arrow heads over it, without the dashes left by its old holes."""
    red = layers[1]
    white = [red["polys"][k] for k in (1, 2, 3, 6, 7, 8)]
    rest = [p for k, p in enumerate(red["polys"]) if k in (13, 14, 16, 17, 18, 19)]
    return [layers[0], layer("#d40000", rect(0, 0, 1, 0.34)), layer("#eeeeee", *white), {**red, "polys": rest}] + layers[2:]


def phmsr_strays(layers):
    aspect = layers[0]["aspect"]

    def stray(i, fill, x0, y0, x1, y1):
        return math.hypot(((x0 + x1) / 2 - 0.5) * aspect, (y0 + y1) / 2 - 0.5) > 0.352
    return drop(layers, stray)


HELMET = {"#c7c6c6": "#969cb4", "#8b8a89": "#666c88", "#bcc0c3": "#969cb4"}
def nle_helmet(layers):
    """The helmet is one polygon with the lion's quarter, so tint a copy clipped to the part above the shield."""
    i = next(i for i, l in enumerate(layers) if l["fill"] == "#bcc0c3")
    top = max(layers[i]["polys"], key=len)
    helmet = flaglib.clip([tuple(p) for p in top], 0.38, 0, 0.62, 0.316)
    return layers[:i + 1] + [layer(HELMET["#bcc0c3"], helmet)] + layers[i + 1:]


def upright_statue(layers):
    """The VE-N flag stays on the wave (its sun is cut into the stripes); only the statue moves as one piece."""
    def flat(p):
        return flaglib.X0 + flaglib.W * p[0], flaglib.Y0 + flaglib.H * p[1]
    def statue(ring):
        return max(y for _, y in ring) < 0.7       # the plum stripe below shares its colour
    i = next(i for i, l in enumerate(layers) if l["fill"] == K and any(map(statue, l["polys"])))
    mine = [ring for ring in layers[i]["polys"] if statue(ring)]
    c = flat([(min(v) + max(v)) / 2 for v in zip(*(p for ring in mine for p in ring))])
    rings = emblem.rigid_pts([flaglib.dens([flat(p) for p in ring], 2.0) for ring in mine], c)
    polys = [[((x - flaglib.X0) / flaglib.W, (y - flaglib.Y0) / flaglib.H) for x, y in ring] for ring in rings]
    rest = [ring for ring in layers[i]["polys"] if not statue(ring)]
    split = [{**layers[i], "polys": rest}] if rest else []
    return layers[:i] + split + [layer(K, *polys, rule="evenodd")] + layers[i + 1:]


def sen_lion(layers):
    """The lion's contour has the colour of the field, and the font build fills its two nearly coincident rings solid.  Keep the inner ring as the lion."""
    if layers[2]["fill"] != layers[0]["fill"]:  # already repaired
        return layers
    return [layers[0], {**layers[1], "polys": [min(layers[2]["polys"], key=lambda p: abs(area(p)))]}] + layers[3:]


RECIPES.update({
    "sen": {"edit": [sen_lion]},
    "seac": {"edit": [solid_quarters(1, (3,), lambda k, p: k == 4)]},
    "sex": {"edit": [solid_quarters(1, (0, 22), in_white_quarter)]},
    "set": {"edit": [set_field]},
    "phmsr": {"edit": [phmsr_strays]},
    "mxcol": {"recolor": HELMET},
    "mxnle": {"edit": [nle_helmet]},
})


def build(code, layers, src):
    r = RECIPES.get(code, {})
    if "trace" in r or code in LETTERS:
        found = glob.glob(os.path.join(src, code + ".*"))
        if not found:
            sys.exit(f"{code}: no Commons source in {src}")
    if "trace" in r:
        layers = raster(found[0], **r["trace"])
    if "recolor" in r:
        layers = recolor(layers, r["recolor"])
    for f in r.get("edit", ()):
        layers = f(layers)
    for where, ink, ground, kw in LETTERS.get(code, ()):
        layers = letters(found[0], layers, where, ink, ground, **kw)
    if code in COVERS:
        layers = COVERS[code](layers)
    for f in AFTER.get(code, ()):
        layers = f(layers)
    return layers


def main(argv):
    src = os.path.join(HERE, "commons_src")
    if argv[:1] == ["--src"]:
        src, argv = argv[1], argv[2:]
    data = json.load(open(OUT))
    for code in argv or {**RECIPES, **LETTERS}:
        data[code] = build(code, data[code], src)
        print(code, sum(len(p) for l in data[code] for p in l["polys"]), "points,", len(data[code]), "layers")
    with open(OUT, "w") as fh:
        fh.write(json.dumps(data, separators=(",", ":")))


if __name__ == "__main__":
    main(sys.argv[1:])
