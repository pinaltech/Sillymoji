"""Repairs of single western and northern European subdivision flags; rewrites only those entries of subdiv_traced.json.

usage: .venv/bin/python scripts/flags/retrace_europe.py [--src DIR] CODE ...      (no CODE = every recipe)

Like retrace.py, a recipe that edits the current layers must run on the entry as it was before the repair.
"""
import glob
import json
import math
import os
import sys
import tempfile

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

import emblem
import flaglib
import trace_flag
import trace_raster as tr
from retrace import K, W, cover, erase, layer, raster, rect, rgb
from trace_flag import area, simplify_closed

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "subdiv_traced.json")
SRC = os.path.join(HERE, "commons_src")
CLOTH = flaglib.W / flaglib.H


def source(code):
    found = glob.glob(os.path.join(SRC, code + ".*"))
    return found[0] if found else sys.exit(f"{code}: no Commons source in {SRC}")


def picture(code, width=None):
    path = source(code)
    old, tr.WIDTH = tr.WIDTH, width or (2800 if path.endswith(".svg") else 1600)
    im, aspect = tr.load(path, smooth=False)
    tr.WIDTH = old
    return im, aspect


def spread(seed, free):
    """Flood fill: every free pixel reachable from `seed`, by filling whole runs along rows and columns until nothing changes."""
    seed = seed & free
    while True:
        before = seed.sum()
        for axis in (0, 1):
            s, f = (seed, free) if axis else (seed.T, free.T)
            run = np.cumsum(np.diff(f, axis=1, prepend=False).ravel() | (np.arange(f.size) % f.shape[1] == 0)).reshape(f.shape)
            hit = np.zeros(run.max() + 1, bool)
            hit[run[s]] = True
            s = hit[run] & f
            seed = s if axis else s.T
        if seed.sum() == before:
            return seed


def charge(code, colours, ground, box, shape=None, mode=5, eps=0.0008, small=0.00001, width=None, wipe=(), budget=1700, only=False, main=None):
    """Trace one emblem as a stack that stands on its own: a solid silhouette in the main colour, then the other colours over it.

    `ground` lists the field colours round it (they are flooded from the edge of `box`), `shape` polygons always belong to the emblem
    (`only`: they are its whole outline).  `main` picks another silhouette colour than the largest one.
    The fields under it stay whole, so nothing shows through or doubles when the emblem settles.
    """
    im, aspect = picture(code, width)
    im = erase(im.copy(), wipe)
    w, h = im.size
    x0, y0, x1, y1 = (round(v * n) for v, n in zip(box, (w, h, w, h)))
    px = np.asarray(im)[y0:y1, x0:x1]
    lab, table = tr.lab(px), list(dict.fromkeys(list(colours) + list(ground)))
    label = np.argmin([((lab - tr.lab(rgb(c))) ** 2).sum(-1) for c in table], axis=0)
    if mode:
        label = np.asarray(Image.fromarray(label.astype("uint8")).filter(ImageFilter.ModeFilter(mode))).astype(int)
    free = np.isin(label, [table.index(g) for g in ground])
    rim = np.zeros(free.shape, bool)
    rim[[0, -1], :] = rim[:, [0, -1]] = True
    fore = ~spread(rim, free)
    if shape:
        m = Image.new("L", (x1 - x0, y1 - y0), 0)
        for p in shape:
            ImageDraw.Draw(m).polygon([(x * w - x0, y * h - y0) for x, y in p], fill=255)
        fore = np.asarray(m) > 0 if only else fore | (np.asarray(m) > 0)
    counts = np.bincount(label[fore], minlength=len(table))
    order = [i for i in np.argsort(-counts) if counts[i]]
    if main:
        order.sort(key=lambda i: table[i] != main)
    rank = np.full(len(table), 99)
    rank[order] = range(len(order))
    ranked = np.where(fore, rank[label], -1)

    def rings(mask):
        pad = 6
        img = Image.fromarray((np.pad(mask, pad) * 255).astype("uint8")).filter(ImageFilter.GaussianBlur(1.0))
        f = np.pad(np.asarray(img, float) / 255, 1)
        return [[((x - pad - 0.5 + x0) / w, (y - pad - 0.5 + y0) / h) for x, y in r] for r in tr.contours(f)]
    stack = []
    for k in range(len(order)):
        own = Image.fromarray(((ranked == k) * 255).astype("uint8"))
        near = np.asarray(own.filter(ImageFilter.MaxFilter(9))) > 0
        mask = fore if k == 0 else (ranked == k) | (near & (ranked > k))
        found = [r for r in rings(mask) if abs(area(r)) > small]
        if found:
            stack.append((table[order[k]], found))
    while True:
        out = [layer(c, *[p for p in (simplify_closed(r, eps) for r in rs) if len(p) > 2], rule="evenodd") for c, rs in stack]
        if sum(len(p) for l in out for p in l["polys"]) <= budget:
            return out
        eps *= 1.15


def points(layers):
    return [p for l in layers for ring in l["polys"] for p in ring]


def bake(layers, aspect, scale=1.0, move=(0, 0), lean=emblem.LEAN, grow=None):
    """Settle these layers as one piece here (see gen_subdiv.settle) and pin them, for groups the generator would pull apart or misplace.

    `move` is in shares of the cloth.  Without `grow` the piece keeps at least its share of the height, as in the generator.
    """
    xs, ys = zip(*points(layers))
    c = ((min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2)
    s = CLOTH / aspect
    room = 2 * min(c[1] - 3 / flaglib.H, 1 - 3 / flaglib.H - c[1]) / (max(ys) - min(ys))
    sy = (grow or (min(s ** 0.5, max(1.0, room)) if s > 1 else s ** 0.5)) * scale
    sx = sy / s
    at = (flaglib.X0 + flaglib.W * (c[0] + move[0]), flaglib.Y0 + flaglib.H * (c[1] + move[1]))

    def one(ring):
        flat = [(at[0] + (x - c[0]) * sx * flaglib.W, at[1] + (y - c[1]) * sy * flaglib.H) for x, y in ring]
        return [((x - flaglib.X0) / flaglib.W, (y - flaglib.Y0) / flaglib.H) for x, y in emblem.rigid_pts(flaglib.dens(flat, 2.0), at, lean)]
    return [{**layer(l["fill"], *map(one, l["polys"]), wave=True), **({"rule": l["rule"]} if "rule" in l else {})} for l in layers]


def base(fill, aspect):
    return {**layer(fill, rect(0, 0, 1, 1)), "aspect": aspect}


def fine(code, tolerance=0.4, budget=8000):
    """The vector trace with a finer curve tolerance than the first import used."""
    coarse = trace_flag.simplify_closed
    trace_flag.simplify_closed = lambda p, eps: coarse(p, eps * tolerance)
    try:
        return trace_flag.trace(source(code), budget)
    finally:
        trace_flag.simplify_closed = coarse


def recolour(layers, table):
    return [{**l, "fill": table.get(l["fill"], l["fill"])} for l in layers]


def within(layers, x0, y0, x1, y1):
    """The polygons that lie wholly inside a box."""
    out = []
    for l in layers:
        polys = [p for p in l["polys"] if all(x0 <= x <= x1 and y0 <= y <= y1 for x, y in p)]
        if polys:
            out.append({**l, "polys": polys})
    return out


def ellipse(cx, cy, rx, ry, a0=0, a1=360, n=40):
    return [(cx + rx * math.cos(math.radians(a0 + (a1 - a0) * i / n)), cy + ry * math.sin(math.radians(a0 + (a1 - a0) * i / n))) for i in range(n + 1)]


def shield(x0, y0, x1, y1, round_from):
    """Square shoulders and a half-elliptic foot that starts at height `round_from`."""
    return [(x0, y0), (x1, y0)] + ellipse((x0 + x1) / 2, round_from, (x1 - x0) / 2, y1 - round_from, 0, 180)


# ---------------------------------------------------------------- one function per flag, `old` = its current layers
def dest(old):
    crest = charge("dest", ["#fcd116", K, W, "#159a34", "#e30613"], [], (0.33, 0.17, 0.67, 0.84),
                   shape=[shield(0.346, 0.19, 0.654, 0.826, 0.57)], only=True, mode=7)
    return [base("#fcd116", old[0]["aspect"]), layer(K, rect(0, 0.5, 1, 1))] + crest


def bewlx(old):
    crest = charge("bewlx", ["#e30018", W, "#005ea8", K, "#f5c800"], ["#ef2b2d", W, "#00a3dd"], (0.39, 0.2, 0.61, 0.76), mode=5)
    return [base(W, old[0]["aspect"]), layer("#ef2b2d", rect(0, 0, 1, 1 / 3)), layer("#00a3dd", rect(0, 2 / 3, 1, 1))] + crest


def bewlg(old):
    """The import samples a curve in ten steps, which shows on the long one between the white and gold fields; it is redrawn from its Bezier."""
    traced = fine("bewlg", budget=3600)
    p = ((0, 1), (0.0246, 1), (0.5, 0.8688), (0.5, 0.46))
    curve = [tuple((1 - t) ** 3 * p[0][k] + 3 * (1 - t) ** 2 * t * p[1][k] + 3 * (1 - t) * t * t * p[2][k] + t ** 3 * p[3][k] for k in (0, 1)) for t in (i / 40 for i in range(41))]
    return [traced[0], layer(W, curve + [(0, 0.46)])] + traced[2:]


def frcvl(old):
    found = {l["fill"]: l for l in raster(source("frcvl"), ["#002395", W, "#ed2939", "#ffd203"])}
    return [base(W, old[0]["aspect"]), old[1], found["#ed2939"]] + old[2:6] + [found["#ffd203"]]


def it78(old):
    disc = charge("it78", ["#d5d6d8", "#deb308", "#32b457", K, "#00aeef"], ["#0a4fa2"], (0.34, 0.25, 0.66, 0.75))
    return [old[0]] + within(old[1:], 0, 0, 1, 0.24) + within(old[1:], 0, 0.76, 1, 1) + disc


def it75(old):
    crest = charge("it75", [W, "#f82920", "#00a05e", "#f2ce26", "#009ee0", "#866238", K], [W], (0.36, 0.19, 0.64, 0.82), budget=2200)
    text = [l for l in old[1:] if l["fill"] == "#f2ce26" and all(y < 0.12 for _, y in points([l]))]
    return [old[0]] + [l for l in old[1:] if max(y for _, y in points([l])) > 0.99] + text + crest


def esan(old):
    green, pale = "#006633", "#ffe39f"
    arch = ellipse(0.5, 0.392, 0.074, 0.11, 180, 360) + ellipse(0.5, 0.392, 0.059, 0.088, 360, 180)
    solid = [ellipse(0.5, 0.392, 0.079, 0.119, 180, 360) + ellipse(0.5, 0.392, 0.053, 0.079, 360, 180), rect(0.4227, 0.39, 0.4494, 0.63),
             rect(0.551, 0.39, 0.578, 0.63), rect(0.418, 0.63, 0.582, 0.722)]
    wipe = [("poly", pale, arch), ("rect", green, 0.426, 0.636, 0.575, 0.661), ("rect", W, 0.426, 0.663, 0.575, 0.686),
            ("rect", green, 0.426, 0.688, 0.575, 0.711)]
    crest = charge("esan", [W, green, "#ffb20f", pale, K, "#b9bccb", "#e8700a"], [W, green], (0.4, 0.26, 0.6, 0.74), shape=solid, wipe=wipe, mode=7)
    return [base(green, old[0]["aspect"]), layer(W, rect(0, 1 / 3, 1, 2 / 3))] + crest


def escb(old):
    crest = charge("escb", ["#da121a", "#0071bc", "#eac102", K, "#e3e4e5", "#d4702a"], [W, "#da121a"], (0.39, 0.25, 0.61, 0.8), mode=7, budget=2200)
    ring = cover(0.4997, 0.673, 0.036, 0.043, -180, 180, "#8e93a8")([{"aspect": old[0]["aspect"]}])[1:]
    return [base(W, old[0]["aspect"]), layer("#da121a", rect(0, 0.5, 1, 1))] + crest + ring


def esce(old):
    gyrons = [[(0, 0), (0.5, 0), (0.5, 0.5)], [(1, 0), (1, 0.5), (0.5, 0.5)], [(0, 0.5), (0.5, 0.5), (0, 1)], [(0.5, 0.5), (1, 1), (0.5, 1)]]
    plumes = [ellipse(x, y, 0.0105, 0.016) for x, y in ((0.4135, 0.289), (0.4276, 0.311), (0.413, 0.313), (0.585, 0.292), (0.5706, 0.315), (0.584, 0.319))]
    crest = charge("esce", [W, "#ed1c24", "#eac102", "#0069af", K], [W, K], (0.36, 0.24, 0.64, 0.77),
                   shape=[shield(0.4075, 0.418, 0.5925, 0.75, 0.6)] + plumes, mode=9)
    return [base(W, old[0]["aspect"]), layer(K, *gyrons)] + crest


def gbnir(old):
    # the thin outline of the white star breaks up in the source bitmap, so the star is drawn
    mid = 0.499
    star = [(0.5, 0.254), (0.532, 0.389), (0.6066, 0.376), (0.564, mid), (0.6066, 0.622), (0.532, 0.609),
            (0.5, 0.744), (0.468, 0.609), (0.3934, 0.622), (0.436, mid), (0.3934, 0.376), (0.468, 0.389)]
    rim = [(0.5 + (x - 0.5) * 1.035, mid + (y - mid) * 1.035) for x, y in star]
    corners = [("rect", W, 0.45, 0.34, 0.472, 0.4), ("rect", W, 0.5255, 0.34, 0.56, 0.4), ("rect", W, 0.45, 0.59, 0.4745, 0.63), ("rect", W, 0.526, 0.59, 0.56, 0.63)]
    hand = charge("gbnir", ["#cc0000", K], [W], (0.465, 0.35, 0.545, 0.62), mode=5, wipe=corners)
    crown = charge("gbnir", ["#cc0000", W, K, "#ffcc00"], [W, "#cc0000"], (0.42, 0.05, 0.58, 0.3), mode=5)
    fields = [base(W, old[0]["aspect"]), layer("#cc0000", rect(0, 0.4, 1, 0.6)), layer("#cc0000", rect(0.45, 0, 0.55, 1))]
    return fields + [layer(K, rim), layer(W, star)] + hand + crown


def derp(old):
    crest = charge("derp", ["#dd0000", K, "#ffd90f", W], [K, "#dd0000"], (0, 0.02, 0.28, 0.54),
                   shape=[shield(0.0215, 0.13, 0.2535, 0.516, 0.3)], mode=7, budget=2200)
    a = old[0]["aspect"]
    return [base("#ffce00", a), layer("#dd0000", rect(0, 1 / 3, 1, 2 / 3)), layer(K, rect(0, 0, 1, 1 / 3))] + bake(crest, a, 0.93, (0.012, 0.022))


def pt20(old):
    a, blue = old[0]["aspect"], "#1e3061"
    crest = charge("pt20", ["#e83028", W, "#0c2b5c", "#ffca26"], [blue], (0.05, 0.08, 0.19, 0.3), mode=9)
    return old[:2] + crest + bake(recolour(old[17:], {"#613a21": "#c98a12"}), a)


def chge(old):
    red, gold = "#ef3340", "#ffd100"
    eagle = charge("chge", [K, red, W], [gold], (0, 0, 0.503, 1), mode=7, budget=1400)
    key = charge("chge", [gold, K], [red], (0.51, 0, 1, 1), mode=7)
    return [base(gold, old[0]["aspect"]), layer(red, rect(0.5, 0, 1, 1))] + [{**l, "wave": True} for l in eagle] + key


def esas(old):
    cross = charge("esas", ["#f2c500", "#de8a10", "#e8242a", "#0a9048", "#e3e4e5"], ["#0066ff"], (0.14, 0.14, 0.52, 0.87), mode=7, small=0.00002, budget=2200)
    return [old[0]] + cross


def it65(old):
    curve = [i / 12 for i in range(-12, 13)]
    scroll = [(0.5 + 0.1395 * t, 0.782 - 0.055 * t * t) for t in curve] + [(0.5 + 0.1395 * t, 0.818 - 0.053 * t * t) for t in curve[::-1]]
    return [l for l in old if l["fill"] != K and min(y for _, y in points([l])) < 0.72] + [layer(W, scroll)]


def smooth(code):
    return lambda old: raster(source(code))


def finer(code, budget=6000):
    return lambda old: fine(code, budget=budget)


def split(layers, x0, y0, x1, y1):
    """Polygons inside a box, and the rest."""
    def rest(l):
        return [p for p in l["polys"] if not all(x0 <= x <= x1 and y0 <= y <= y1 for x, y in p)]
    return within(layers, x0, y0, x1, y1), [{**l, "polys": rest(l)} for l in layers if rest(l)]


PALE, BLUE, RED, GOLD = "#eeeeee", "#003d8f", "#d40000", "#ffcd50"      # the Swedish county flags


def seo(old):
    """The first and last quarter are counterchanged, field against charge, so they ride the wave whole."""
    first = charge("seo", [PALE, BLUE, GOLD, RED], [], (0, 0, 0.5, 0.5), shape=[rect(0, 0, 0.5, 0.5)], only=True, mode=3, budget=1500, main=PALE)
    last = charge("seo", [K, GOLD, RED, PALE], [], (0.5, 0.5, 1, 1), shape=[rect(0.5, 0.5, 1, 1)], only=True, mode=3, budget=1100)
    tower = charge("seo", [RED, BLUE, GOLD, K], [PALE], (0.505, 0.01, 0.995, 0.49), mode=3)
    ox = charge("seo", [RED, GOLD], [PALE], (0.01, 0.51, 0.49, 0.99), mode=3)
    return [base(PALE, 1.0)] + [{**l, "wave": True} for l in first + last] + tower + ox


def seh(old):
    out = [base(GOLD, 1.0), layer(BLUE, rect(0.5, 0, 1, 0.5)), layer(BLUE, rect(0, 0.5, 0.5, 1))]
    for x, y in ((0, 0), (0.5, 0.5)):
        out += charge("seh", [RED, BLUE, K, W], [GOLD], (x + 0.005, y + 0.005, x + 0.495, y + 0.495), mode=3, budget=900)
    for x, y in ((0.5, 0), (0, 0.5)):
        out += bake(charge("seh", [GOLD, RED], [BLUE], (x + 0.005, y + 0.005, x + 0.495, y + 0.495), mode=3, budget=700), 1.0, grow=1.06)
    return out


def sex(old):
    out = [base(PALE, 1.0), layer(K, rect(0.5, 0, 1, 0.5)), layer(K, rect(0, 0.5, 0.5, 1))]
    for x, y in ((0, 0), (0.5, 0.5)):
        out += [l for p in next(l for l in old if l["fill"] == BLUE)["polys"] if (min(v for v, _ in p) < 0.5) == (x == 0) for l in bake([layer(BLUE, p)], 1.0, grow=1.0)]
        out += charge("sex", [RED, GOLD], [PALE, BLUE], (x + 0.005, y + 0.005, x + 0.495, y + 0.495), mode=3, budget=700)
    for x, y in ((0.5, 0), (0, 0.5)):
        out += charge("sex", [GOLD, RED], [K], (x + 0.005, y + 0.005, x + 0.495, y + 0.495), mode=3, budget=600)
    return out


def sez(old):
    elk = charge("sez", [PALE, GOLD], [BLUE], (0.2, 0.01, 0.8, 0.49), mode=3, budget=1200)
    tools = charge("sez", [K, RED], [PALE], (0.02, 0.505, 0.98, 0.99))
    return [base(PALE, 1.0), layer(BLUE, rect(0, 0, 1, 0.5))] + bake(elk, 1.0, grow=0.95) + tools


def bewht(old):
    # the quartering lines were traced as wedges that thin out towards the edges
    out = [base("#ffcc00", old[0]["aspect"]), layer("#1d1d1d", rect(0.4966, 0, 0.5034, 1)), layer("#1d1d1d", rect(0, 0.4945, 1, 0.5055))]
    for x, y in ((0, 0), (0.5, 0), (0, 0.5), (0.5, 0.5)):
        cols = ["#1d1d1d", "#aa0101", W] if x == y else ["#f00000", "#1d1d1d", "#0013e8", W]
        out += charge("bewht", cols, ["#ffcc00"], (x + 0.01, y + 0.01, x + 0.49, y + 0.49), mode=3, budget=900)
    return out


def no03(old):
    return [old[0]] + charge("no03", ["#1e1e1c", "#d0cebc", "#c2a940", "#d51317", "#ffedbc", "#bf8746", "#004899"], ["#004899"],
                             (0.22, 0.13, 0.65, 0.83), mode=3, width=2400, eps=0.0005, budget=3800, small=0.000005)


def roses(code, colour, field, boxes):
    """Five petals and a heart with the field between them; the first trace closed them into discs."""
    return [l for b in boxes for l in charge(code, [colour], [field], b, mode=0, width=2560, eps=0.0004)]


def see(old):
    boxes = [(x, y, x + 0.12, y + 0.12) for x in (0.02, 0.86) for y in (0.02, 0.86)]
    return [l for l in old if l["fill"] != PALE] + roses("see", PALE, RED, boxes)


def set_(old):
    top, rest = split(old[1:], 0.2, 0, 0.8, 0.33)
    arrows = [l for l in top if l["fill"] != PALE] + within([{**l, "polys": [p for p in l["polys"] if len(p) < 12]} for l in top if l["fill"] == PALE], 0, 0, 1, 1)
    rose = roses("set", PALE, RED, [(0.45, 0.028, 0.55, 0.13), (0.235, 0.104, 0.333, 0.204), (0.667, 0.104, 0.765, 0.204), (0.45, 0.204, 0.55, 0.306)])
    eagle, rest = split(rest, 0.01, 0.4, 0.49, 0.94)
    flames = []
    for box in ((0.51, 0.45, 0.65, 0.73), (0.68, 0.4, 0.82, 0.67), (0.85, 0.45, 0.99, 0.73)):
        one, rest = split(rest, *box)
        flames += bake(one, 1.0, grow=1.0)
    return [old[0]] + rest + bake(arrows + rose, 1.0, grow=0.9) + bake(eagle, 1.0, grow=0.93) + flames


def seu(old):
    return old[:2] + [l for flame in old[2:] for l in bake([flame], 1.0, grow=1.0)]


def sef(old):
    crowns = [l for crown in old[31:34] for l in bake([crown], 1.0, grow=0.88)]
    # the foot of the wall reaches down behind the water
    castle = [{**l, "polys": [[(x, y + 0.08 if y > 0.7 and l["fill"] != K else y) for x, y in p] for p in l["polys"]]} for l in old[2:19]] + old[19:31]
    return old[:2] + bake(castle, 1.0, grow=0.92, move=(0, 0.03)) + old[34:] + crowns


def seac(old):
    out, fish = old, []
    for box in ((0.53, 0.505, 0.97, 0.67), (0.53, 0.672, 0.97, 0.835), (0.53, 0.837, 0.97, 0.999)):
        one, out = split(out, *box)
        fish += bake(one, 1.0, grow=1.0)
    return out + fish


def sen(old):
    return [base(BLUE, 1.0)] + charge("sen", [PALE, RED], [BLUE], (0.15, 0.04, 0.86, 0.97), mode=3)


def fi07(old):
    """The image shows an upright banner on a transparent ground; the first trace took that ground for white bands."""
    blue = "#1153d4"
    marks = charge("fi07", [W, "#d5a92d"], [blue], (0.255, 0.01, 0.745, 0.99), mode=3)
    marks = [{**l, "polys": [[((x - 0.25) * 2, y) for x, y in p] for p in l["polys"]]} for l in marks]
    marten, crosses = split(marks, 0, 0.28, 1, 0.72)
    out = [base(blue, 0.715)] + bake(marten, 0.715, grow=1.1)
    return out + [l for c in crosses for p in c["polys"] for l in bake([layer(W, p)], 0.715, grow=1.0)]


def whole(first=1, **kw):
    """All charges move as one piece."""
    return lambda old: old[:first] + bake(old[first:], old[0]["aspect"], **kw)


def chsh(old):
    traced = fine("chsh")
    return traced[:1] + bake(traced[1:], 1.0, 0.92, (0, -0.02))


def chgr(old):
    """A smaller ibex, so that its horns stay clear of the line above."""
    ibex, rest = split(old[4:], 0, 0.462, 1, 0.99)
    fields = [base(W, old[0]["aspect"]), layer(K, rect(0, 0, 0.246, 0.456)), layer(K, rect(0, 0.446, 1, 0.456)), layer(K, rect(0.492, 0, 1, 0.456))]
    return fields + rest + bake(sorted(ibex, key=lambda l: l["fill"] != K), old[0]["aspect"], grow=0.88)


def chvs(old):
    red = old[0]["fill"]
    out = [base(red, 1.0), layer(W, rect(0, 0, 0.5, 1))]

    def star(x, y):
        return [(x + (0.1056 if i % 2 == 0 else 0.0403) * math.sin(math.pi * i / 5), y - (0.1056 if i % 2 == 0 else 0.0403) * math.cos(math.pi * i / 5)) for i in range(10)]
    for i in range(4):
        out += bake([layer(red, star(0.23, 0.2196 + 0.1874 * i))], 1.0, grow=1.0) + bake([layer(W, star(0.776, 0.2196 + 0.1874 * i))], 1.0, grow=1.0)
    for i in range(5):
        # halves of one star, cut along the edge between the fields after it has settled
        whole_star = bake([layer(W, star(0.5, 0.1336 + 0.1874 * i))], 1.0, grow=1.0)[0]["polys"][0]
        out += [layer(red, flaglib.clip(whole_star, 0, -1, 0.5, 2), wave=True), layer(W, flaglib.clip(whole_star, 0.5, -1, 1, 2), wave=True)]
    return out


def frhdf(old):
    return whole()(fine("frhdf"))


def frpdl(old):
    return old[:3] + bake(old[3:], old[0]["aspect"])


def frbre(old):
    out = old[:2]
    for l in old[2:]:
        x0, y0 = (min(v) for v in zip(*points([l])))
        out += bake([l], old[0]["aspect"], grow=0.94, move=(0.008 if x0 < 0.05 else 0, 0.022 if y0 < 0.1 else 0.006 if y0 < 0.2 else -0.004))
    return out


def frbfc(old):
    """Whole lilies in the first quarter, where the first trace kept only their middles."""
    lilies = within([l for l in raster(source("frbfc")) if l["fill"] == "#ffd203"], 0.05, 0.08, 0.46, 0.42)
    keep = [l for l in old if not (l["fill"] == "#ffd203" and within([l], 0.05, 0.08, 0.46, 0.42))]
    return keep + [{**l, "wave": True} for l in lilies]


def fi11(old):
    """A plum sheet lay over the red field; the field itself is cut along the battlements, so no red runs under the gold."""
    gold = old[2]["polys"][0]
    k = next(i for i, p in enumerate(gold) if p[1] > 0.99 and gold[(i + 1) % len(gold)][1] < 0.99)
    line = [p for p in gold[k + 1:] + gold[:k + 1] if p[1] < 0.99]
    ends = [(1, 0), (0, 0)] if line[0][0] < line[-1][0] else [(0, 0), (1, 0)]
    return [base(old[2]["fill"], old[0]["aspect"]), layer(old[0]["fill"], line + ends)]


def fi15(old):
    """The swallow tail is cut from the cloth of the real flag; on the shared cloth its fields run out to the edge."""
    return [base("#ffd52b", old[0]["aspect"]), layer(K, rect(0, 0.115, 1, 0.885))] + old[1:-2]


def fi17(old):
    return [base("#ffd90f", old[0]["aspect"]), layer("#0556c7", rect(0, 0, 1, 0.5))] + old[2:]


def streamer(code, taper, **kw):
    """The hoist end of a tapering streamer, stretched back to a full rectangle before it is traced."""
    def step(old):
        im, _ = picture(code)
        w, h = im.size
        e, t = 0.008 * h, taper * h / 2
        im = im.transform((w, h), Image.QUAD, (e, e, e, h - e, w, h - t - e, w, t + e), Image.BICUBIC)
        with tempfile.NamedTemporaryFile(suffix=".png") as fh:
            im.save(fh.name)
            return raster(fh.name, **kw)
    return step


def esvc(old):
    return old[:1] + [{**l, "wave": True} for l in old[1:]]


def iec(old):
    return recolour(old, {"#ec8e78": "#f7c0ae"})


RECIPES = {f.__name__.rstrip("_"): f for f in (
    dest, bewlx, bewlg, frcvl, it78, it75, esan, escb, esce, gbnir, derp, pt20, chge, esas, it65, seo, seh, sex, sez, bewht, no03, see, set_, seu, sef, seac,
    sen, fi07, chsh, chgr, chvs, frhdf, frpdl, frbre, frbfc, fi11, fi15, fi17, esvc, iec)}
RECIPES.update({c: smooth(c) for c in ("frnaq", "it25", "it57", "it77", "no39", "chtg")})
RECIPES.update({c: finer(c) for c in ("nlfl", "nlfr", "fi05", "fi18")})
RECIPES["frocc"] = lambda old: raster(source("frocc"), min_poly=0.000008, eps=0.0005, mode=0, blur=0.8)      # keeps the hyphen and the dot of the i
RECIPES.update({c: finer(c, 3200) for c in ("it62", "frnor")})
RECIPES.update({"fi16": whole(), "fi13": whole(2, scale=0.93), "it42": whole(3, scale=0.93), "no46": whole(scale=0.94), "no56": whole(scale=0.93),
                "fi02": streamer("fi02", 0.076), "fi09": streamer("fi09", 0.102)})


def main(argv):
    global SRC
    if argv[:1] == ["--src"]:
        SRC, argv = argv[1], argv[2:]
    data = json.load(open(OUT))
    for code in argv or RECIPES:
        data[code] = RECIPES[code](data[code])
        print(code, len(points(data[code])), "points,", len(data[code]), "layers")
    with open(OUT, "w") as fh:
        fh.write(json.dumps(data, separators=(",", ":")))


if __name__ == "__main__":
    main(sys.argv[1:])
