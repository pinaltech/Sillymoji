"""Re-trace the arms of subdivision flags apart from the fields they lie on; rewrites only those entries of subdiv_traced.json.

usage: .venv/bin/python scripts/flags/retrace_charges.py [--src DIR] CODE ...      (no CODE = every recipe)

`trace_raster.py` cuts a charge out of the field under it.  The field follows the wave while the charge settles, so the hole and
the charge part, and slivers of the wrong colour show between them.  Here every field is a plain shape without holes, and every
charge is a stack of its own: each colour runs on under the colours painted after it, down to one solid silhouette.
"""
import glob
import json
import math
import os
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

import trace_raster as tr
from trace_flag import area, simplify_closed

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "subdiv_traced.json")
WIDTH = 2400
W, K = "#ffffff", "#000000"


def rgb(h):
    return tuple(int(h[i:i + 2], 16) for i in (1, 3, 5))


def hexa(c):
    return "#%02x%02x%02x" % tuple(int(round(v)) for v in c)


def near(plab, colour):
    return np.linalg.norm(plab - tr.lab(rgb(colour)), axis=-1)


def flood(free, seed):
    """The part of `free` that is joined to `seed`, spread along whole rows and columns at a time."""
    seen = seed & free
    while True:
        before = seen.sum()
        for ax in (0, 1):
            f, s = (free.T, seen.T) if ax else (free, seen)
            run = np.cumsum(~f, axis=1) + (np.arange(len(f)) * (f.shape[1] + 1))[:, None]
            hit = np.zeros(run.max() + 1, bool)
            hit[run[s]] = True
            s = hit[run] & f
            seen = s.T if ax else s
        if seen.sum() == before:
            return seen


def grow(mask, px):
    return np.asarray(Image.fromarray((mask * 255).astype("uint8")).filter(ImageFilter.MaxFilter(px | 1))) > 0


def rect(x0, y0, x1, y1):
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]


def f(fill, *polys, **kw):
    return {"fill": fill, "polys": [[[round(x, 4), round(y, 4)] for x, y in p] for p in polys], **kw}


def paint(layers, w, h):
    im = Image.new("RGB", (w, h), layers[0]["fill"])
    d = ImageDraw.Draw(im)
    for l in layers[1:]:
        for p in l["polys"]:
            d.polygon([(x * w, y * h) for x, y in p], fill=l["fill"])
    return np.asarray(im)


def colours_of(px, mask, most, apart=17, least=0.004):
    g = px.astype(int)
    d = np.zeros(mask.shape)
    d[1:-1, 1:-1] = np.maximum(np.abs(g[2:, 1:-1] - g[:-2, 1:-1]).max(-1), np.abs(g[1:-1, 2:] - g[1:-1, :-2]).max(-1))
    pts = g[mask & (d < 16)]
    if len(pts) < 500:
        pts = g[mask]
    _, inv, cnt = np.unique((pts // 12) @ [10000, 100, 1], return_inverse=True, return_counts=True)
    mean = np.stack([np.bincount(inv, pts[:, i]) for i in range(3)], -1) / cnt[:, None]
    cols, weight = [], []
    for i in np.argsort(-cnt)[:400]:
        dist = [np.linalg.norm(tr.lab(mean[i]) - tr.lab(c)) for c in cols]
        if dist and min(dist) < apart:
            weight[int(np.argmin(dist))] += cnt[i]
        else:
            cols.append(mean[i])
            weight.append(cnt[i])
    return [hexa(cols[i]) for i in np.argsort(-np.array(weight)) if weight[i] > len(pts) * least][:most]


def charge(px, under, box, colours=None, to=None, solid=False, most=9, apart=17, least=0.004, mode=7, tol=14, blur=1.3, small=0.00004,
           drop=(), but=(), wave=False, scale=1, outline=None):
    """Raw layers [(colour, rings, wave)] of what differs from the field inside `box`.

    solid: fill the pockets that show the field's colour (a shield part-coloured like the flag) instead of leaving them open;
    a list of boxes limits this to those places.  to: colours to give instead of the traced ones.  drop: colours in the box
    that are not part of the charge.  but: boxes left to another charge.  scale: shrink about the centre, for charges that grow past their panel when they settle.
    outline: (colour, width in pixels) of a line round the silhouette.
    """
    h, w = px.shape[:2]
    pad = 10
    x0, y0, x1, y1 = [int(round(v)) for v in (box[0] * w, box[1] * h, box[2] * w, box[3] * h)]
    x0, y0, x1, y1 = max(0, x0), max(0, y0), min(w, x1), min(h, y1)
    p, u = px[y0:y1, x0:x1], under[y0:y1, x0:x1]
    plab = tr.lab(p)
    same = np.linalg.norm(plab - tr.lab(u), axis=-1) < tol
    if drop:
        dist = np.stack([near(plab, c) for c in list(colours) + list(drop)])
        same |= dist.argmin(0) >= len(colours)
    # where two fields meet, a blended or displaced edge is not part of a charge
    m = Image.fromarray(((~same) * 255).astype("uint8"))
    a = u.astype(int)
    edge = np.zeros(same.shape, bool)
    edge[1:] |= (a[1:] != a[:-1]).any(-1)
    edge[:, 1:] |= (a[:, 1:] != a[:, :-1]).any(-1)
    same = np.where(grow(edge, 9), np.asarray(m.filter(ImageFilter.MedianFilter(15))) == 0, same)
    if solid:
        rim = np.zeros(same.shape, bool)
        rim[[0, -1], :] = rim[:, [0, -1]] = True
        out = flood(same, rim)
        if solid is not True:
            for b in solid:
                keep = np.zeros(same.shape, bool)
                keep[max(0, int(b[1] * h) - y0):int(b[3] * h) - y0, max(0, int(b[0] * w) - x0):int(b[2] * w) - x0] = True
                same &= ~(keep & ~out)
        else:
            same = out
    mask = ~same
    for b in but:
        mask[max(0, int(b[1] * h) - y0):max(0, int(b[3] * h) - y0), max(0, int(b[0] * w) - x0):max(0, int(b[2] * w) - x0)] = False
    line = grow(mask, outline[1]) & ~(~grow(~mask, outline[1])) if outline else None
    cols = colours or colours_of(p, mask, most, apart, least)
    label = np.stack([near(plab, c) for c in cols]).argmin(0).astype("uint8")
    if mode:
        label = np.asarray(Image.fromarray(label).filter(ImageFilter.ModeFilter(mode)))
    label = label.astype(int)
    count = np.bincount(label[mask], minlength=len(cols))
    order = [i for i in np.argsort(-count) if count[i]]
    rank = np.zeros(len(cols), int)
    rank[order] = range(len(order))
    ranked = np.where(mask, rank[label], -1)

    def rings_of(m):
        m = np.pad(m, pad)
        a = np.asarray(Image.fromarray((m * 255).astype("uint8")).filter(ImageFilter.GaussianBlur(blur)), float) / 255
        a = np.pad(a, 1)
        return [[((x - pad - 0.5 + x0) / w, (y - pad - 0.5 + y0) / h) for x, y in r] for r in tr.contours(a)]

    raw = []
    core = ~grow(~mask, 5)
    for k, i in enumerate(order):
        own = ranked == k
        m = own | (core if k == 0 else grow(own, 9) & (ranked > k))
        raw.append(((to or {}).get(cols[i], cols[i]), rings_of(m)))
    if outline:
        raw.append((outline[0], rings_of(line)))
    raw = [(c, [r for r in rings if abs(area(r)) > small]) for c, rings in raw]
    pts = [q for _, rings in raw for r in rings for q in r]
    cx, cy = [(min(v) + max(v)) / 2 for v in zip(*pts)]
    return [(c, [[(cx + (x - cx) * scale, cy + (y - cy) * scale) for x, y in r] for r in rings], wave) for c, rings in raw if rings]


def stack(raw, budget, eps=0.0006, top=0.0024):
    while True:
        layers = [{"fill": c, "polys": [p for p in (simplify_closed(r, eps) for r in rs) if len(p) > 2], "rule": "evenodd", **({"wave": True} if wave else {})} for c, rs, wave in raw]
        if sum(len(p) for l in layers for p in l["polys"]) <= budget or eps > top:
            break
        eps *= 1.12
    for l in layers:
        l["polys"] = [[[round(min(1.02, max(-0.02, x)), 4), round(min(1.02, max(-0.02, y)), 4)] for x, y in p] for p in l["polys"]]
    return [l for l in layers if l["polys"]]


def edge(layers, *skip):
    """The shapes of a traced flag that reach the cloth's edge, without their holes; `skip` names fills to leave out."""
    out = []
    for l in layers[1:]:
        polys = [p for p in l["polys"] if min(min(v) for v in zip(*p)) < 0.004 or max(max(v) for v in zip(*p)) > 0.996]
        if polys and l["fill"] not in skip:
            out.append({"fill": l["fill"], "polys": polys})
    return out


def without(layers, *boxes):
    """The traced flag without the shapes that lie inside one of the boxes."""
    out = []
    for l in layers[1:]:
        polys = [p for p in l["polys"] if not any(all(b[0] <= x <= b[2] and b[1] <= y <= b[3] for x, y in p) for b in boxes)]
        if polys:
            out.append({**l, "polys": polys})
    return out


def wavy(mean, amp, period, x0, thick):
    """A horizontal wavy bar; its first crest is at `x0`."""
    xs = [-0.01 + 1.02 * i / 80 for i in range(81)]
    mid = [mean - amp * math.cos(2 * math.pi * (x - x0) / period) for x in xs]
    return [(x, y - thick / 2) for x, y in zip(xs, mid)] + [(x, y + thick / 2) for x, y in reversed(list(zip(xs, mid)))]


Q1, Q2, Q3, Q4 = rect(0, 0, 0.5, 0.5), rect(0.5, 0, 1, 0.5), rect(0, 0.5, 0.5, 1), rect(0.5, 0.5, 1, 1)
B1, B2, B3, B4 = (0.02, 0.012, 0.485, 0.488), (0.515, 0.012, 0.98, 0.488), (0.02, 0.512, 0.485, 0.99), (0.515, 0.512, 0.98, 0.99)
LINE = "#66719c"
NOGRAD = ((0.1, 0.7, 0.2, 0.95), (0.2, 0.79, 0.285, 0.95), (0.285, 0.832, 0.36, 0.95), (0.36, 0.79, 0.44, 0.95), (0.44, 0.7, 0.54, 0.95))      # the arc of lettering round the foot of the arms

# code: base colour, fields (a list, or a function of the layers the flag has now), charges (keywords of `charge`), then options
RECIPES = {
    "ruark": ("#fefefe", lambda l: [x for x in l if x["fill"] == "#029ad2"][:2], [dict(box=(0.35, 0.24, 0.66, 0.7), to={"#d4b26b": "#bfab82"})]),
    "ruce": (W, lambda l: l[1:3], [dict(box=(0, 0, 0.09, 1), wave=True)]),
    "ruchu": ("#0039a6", [f(W, [(0, 0), (0.5774, 0.5), (0, 1)])], [dict(box=(0.04, 0.26, 0.35, 0.74))]),
    "ruirk": (W, [f("#0099ff", rect(0, 0, 0.2425, 1), rect(0.75, 0, 1, 1))], [dict(box=(0.25, 0.15, 0.745, 0.85))]),
    "ruiva": ("#e21c2a", [f("#009fe0", rect(0.5, 0, 1, 1)), f(W, *[wavy(y, 0.016, 0.2, 0.1, 0.032) for y in (0.7372, 0.8027, 0.8682)])],
              [dict(box=(0.19, 0.03, 0.83, 0.695), solid=[(0.375, 0.17, 0.625, 0.62)], mode=3, blur=1.2, small=0.00009)], {"budget": 3200}),
    "rukem": ("#d90000", lambda l: l[1:2], [dict(box=(0.04, 0.03, 0.29, 0.48))]),
    "rukrs": ("#d62718", lambda l: l[1:4], [dict(box=(0.35, 0.29, 0.66, 0.708), solid=[(0.42, 0.41, 0.58, 0.63)])]),
    "rulip": ("#d20000", [], [dict(box=(0, 0.735, 1, 1), colours=["#008e1f", K], drop=["#d20000", "#ffd700"], wave=True),
                              dict(box=(0.14, 0.02, 0.86, 0.765), colours=["#ffd700", K], drop=["#d20000", "#008e1f"])]),
    "rumag": ("#c42730", [], [dict(box=(0, 0.74, 1, 1), wave=True), dict(box=(0.03, 0.05, 0.3, 0.52), mode=3, blur=1, small=0.00001)]),
    "rungr": (W, [f("#006ec7", rect(0, 0, 0.2665, 1)), f("#d42e12", rect(0.7336, 0, 1, 1))], [dict(box=(0.28, 0.22, 0.72, 0.78))]),
    "runiz": (W, [], [dict(box=(0.28, 0.17, 0.72, 0.84))]),
    "ruoms": ("#e00000", [f(W, rect(0.3333, 0, 0.6667, 1))], [dict(box=(0.4, 0, 0.6, 1), wave=True)]),
    "ruore": ("#e21c2a", [], [dict(box=(0.31, 0.18, 0.69, 0.82))]),
    "ruorl": ("#e21c2a", [f("#008ed1", rect(0, 0.7987, 1, 1))], [dict(box=(0.35, 0.1, 0.67, 0.72), to={"#bc9d62": "#a8916a"})]),
    "rupnz": ("#fddb00", [f("#0d8940", rect(0, 0, 0.156, 1))], [dict(box=(0.36, 0.12, 0.74, 0.86))]),
    "rupsk": ("#038cd4", [], [dict(box=(0, 0, 0.14, 1), colours=[W], drop=["#038cd4"], wave=True), dict(box=(0.3, 0, 0.84, 0.16), wave=True, to={"#e8b886": "#f3d3b4"}),
                              dict(box=(0.5, 0.14, 0.62, 0.38), to={"#f2bc88": "#f3d3b4"}), dict(box=(0.26, 0.335, 0.85, 0.985), to={"#ddab5d": "#bb9f73"})]),
    "rusak": ("#47a5ae", [], [dict(box=(0.2, 0.08, 0.8, 0.92), small=0.000012, mode=3, blur=1)]),
    "rusam": ("#0093dd", [f("#da251d", rect(0, 0, 1, 0.333)), f(W, rect(0, 0.333, 1, 0.667))], [dict(box=(0.28, 0.15, 0.72, 0.85))]),
    "rusar": (W, [f("#ff0000", rect(0, 0.6667, 1, 1))], [dict(box=(0.36, 0.03, 0.65, 0.5))]),
    "ruspe": ("#e20613", [], [dict(box=(0.14, 0.08, 0.86, 0.92))]),
    "rusta": ("#ffcc00", lambda l: edge(l), [dict(box=(0.305, 0.34, 0.478, 0.66))]),
    "rutam": ("#da251d", [f("#398fca", rect(0.5, 0, 1, 1))], [dict(box=(0.28, 0.05, 0.72, 0.86), tol=6)]),
    "rutom": (W, [], [dict(box=(0.2, 0.06, 0.8, 0.94))]),
    "ruuly": ("#009bde", [], [dict(box=(0.34, 0.02, 0.66, 0.97), colours=[W, "#f3cd00", "#35bef2", "#ce8a14", "#880523", "#a7acc4"], mode=3)]),
    "runen": (W, lambda l: [f("#0038a8", rect(0, 0.68, 1, 0.88)), f("#008000", rect(0, 0.88, 1, 1))] + l[3:], []),
    "ua09": ("#2f2f92", [], [dict(box=(0.15, 0.14, 0.45, 0.57), to={"#c09f60": "#bfab82"})]),
    "ua12": ("#1059d3", lambda l: edge(l), [dict(box=(0.48, 0.03, 0.98, 0.58), colours=["#ffcc00"], drop=["#1059d3", W]), dict(box=(0.01, 0.32, 0.335, 0.97), to={"#fdeec6": "#f3d3b4"})]),
    "ua30": ("#d4af35", [f("#205aa9", rect(0.02, 0.03, 0.98, 0.97))], [dict(box=(0.3, 0.1, 0.7, 0.9))]),
    "ua32": ("#1059d3", [f("#ffcc00", rect(0.3335, 0, 0.6665, 1))], [dict(box=(0.34, 0.2, 0.66, 0.78))]),
    "ua48": (W, lambda l: [f("#f0c848", rect(0, 0.5, 1, 0.8))] + edge(l, "#f0c848"), [dict(box=(0.34, 0.18, 0.66, 0.74), solid=True)]),
    "ua59": ("#76c5f0", [], [dict(box=(0.34, 0.22, 0.66, 0.78))]),
    "ua63": ("#990033", [], [dict(box=(0.26, 0.2, 0.75, 0.85), mode=3, blur=1)], {"budget": 3000}),
    "ua71": ("#005bbb", [], [dict(box=(0.28, 0.12, 0.72, 0.91), to={"#c7ad56": "#bfab82"})]),
    "ua74": (W, lambda l: l[1:3], [dict(box=(0.02, 0.01, 0.38, 0.588))]),
    "byhm": ("#336fb7", [], [dict(box=(0.28, 0.13, 0.72, 0.87), to={"#fdc581": "#f7d9b8"})]),
    "byho": ("#4ca669", [], [dict(box=(0.3, 0.1, 0.72, 0.92))]),
    "byma": ("#ff0000", [], [dict(box=(0.25, 0.08, 0.76, 0.96))]),
    "bymi": ("#e81c25", [], [dict(box=(0.3, 0.08, 0.72, 0.92))]),
    "pl18": (W, [f("#48a5f7", rect(0, 0, 0.1875, 1), rect(0.8125, 0, 1, 1))], [dict(box=(0.32, 0.16, 0.68, 0.84))]),
    "pl28": ("#d12421", lambda l: edge(l), [dict(box=(0.05, 0.17, 0.38, 0.83))]),
    "pl30": (W, [f("#e3001b", rect(0, 0, 0.4609, 1))], [dict(box=(0.03, 0.03, 0.44, 0.97))]),
    "cz20": (W, [f("#d8372d", Q1, Q4)], [dict(box=(0, 0.58, 0.496, 0.92), wave=True), dict(box=B1), dict(box=B2), dict(box=B4)]),
    "cz31": ("#ba2b1a", lambda l: without(l, (0, 0, 0.5, 0.5)), [dict(box=B1)]),
    "cz32": ("#ba2b1a", [f("#009600", Q2, Q3), f(W, rect(0, 0.6, 0.5, 0.7)), f("#ffd500", rect(0, 0.8, 0.5, 0.9))], [dict(box=B1), dict(box=B2), dict(box=B4)]),
    "cz41": ("#007bc3", [f("#ec2128", Q1, Q4)], [dict(box=B1), dict(box=B2), dict(box=B3), dict(box=(0.515, 0.512, 0.98, 0.785)), dict(box=(0.503, 0.775, 1, 1), colours=["#ffffff"], drop=["#ec2128", K, "#7b7b7b"], wave=True)]),
    "cz42": ("#003296", lambda l: without(l, B1, B4), [dict(box=B1), dict(box=B4)]),
    "cz51": ("#0032ff", [f("#ba2b1a", Q1, Q4)], [dict(box=B1), dict(box=B2), dict(box=B3), dict(box=B4)]),
    "cz52": ("#0055ff", [f("#ff0000", Q1, Q4)], [dict(box=B1), dict(box=B2), dict(box=B3), dict(box=B4)]),
    "cz53": ("#e1192f", [f("#0068ae", Q2, Q3),
                         f("#f6d705", [(0.249 + 0.0705 * math.cos(math.pi * i / 24), 0.846 + 0.1057 * math.sin(math.pi * i / 24)) for i in range(48)], wave=True)], [dict(box=(0, 0.503, 0.497, 1), wave=True, but=[(0.175, 0.72, 0.323, 0.965)]), dict(box=B1), dict(box=B2), dict(box=B4)]),
    "cz63": (W, [f("#ff0000", Q4), f("#0032ff", Q1)], [dict(box=B1), dict(box=B2), dict(box=B3), dict(box=B4)]),
    "cz64": ("#ba2b1a", lambda l: [f("#0c5391", Q1, Q4)] + edge(l, "#0c5391"), [dict(box=B1), dict(box=B3), dict(box=B4)]),
    "cz80": ("#0c5391", [f("#e9cc0c", Q1), f(W, rect(0.5, 0.5, 0.625, 1)), f("#ba2b1a", rect(0.6244, 0.5, 0.75, 1)), f("#56876c", rect(0, 0.875, 0.5, 1))],
             [dict(box=B1), dict(box=B2), dict(box=B3), dict(box=(0.753, 0.512, 0.98, 0.99))]),
    "huba": ("#5ab532", [], [dict(box=(0.27, 0.06, 0.73, 0.83)), dict(box=(0.33, 0.83, 0.67, 0.93), colours=["#fcef3c"])]),
    "hube": (W, [f("#2b5df1", rect(0, 0, 1, 0.5))], [dict(box=(0.27, 0.1, 0.73, 0.83), solid=True), dict(box=(0.35, 0.84, 0.65, 0.93), colours=[K])]),
    "hubk": (W, [f("#2b5df2", rect(0, 0, 1, 0.5))], [dict(box=(0.32, 0.07, 0.68, 0.92), solid=True)]),
    "hubu": (W, lambda l: without(l, (0.3, 0.25, 0.7, 0.75)), [dict(box=(0.32, 0.3, 0.68, 0.72), to={"#ccab6a": "#bfab82"})]),
    "hubz": ("#e20909", [f("#2b5df2", rect(0, 0, 1, 0.5))], [dict(box=(0.3, 0.06, 0.7, 0.94), solid=True, mode=3, blur=1)], {"budget": 3000}),
    "hucs": ("#5ab532", [], [dict(box=(0.2, 0.1, 0.8, 0.79)), dict(box=(0.3, 0.79, 0.76, 0.88), colours=[W])]),
    "hufe": (W, [f("#f5ba00", [(0, 0), (1, 0), (0.6667, 0.5), (0, 0.5)]), f("#006e34", [(0, 0.5), (0.6667, 0.5), (1, 1), (0, 1)])],
             [dict(box=(0.1, 0.15, 0.46, 0.85), solid=True, mode=3, blur=1)]),
    "hugs": ("#2b5df2", [f("#e20909", rect(0, 0, 1, 0.5))], [dict(box=(0.33, 0.06, 0.67, 0.89), solid=True)]),
    "hujn": (W, [f("#2b5df2", rect(0, 0, 1, 0.5))],
             [dict(box=(0.28, 0.07, 0.72, 0.83), but=[(0.2, 0.56, 0.345, 1), (0.655, 0.56, 0.8, 1)], solid=[(0.35, 0.2, 0.65, 0.76)], to={"#a04d4d": "#85504a"}, mode=5)]
             + [dict(box=b, colours=["#fcef3c", K], mode=0, blur=1) for b in ((0.23, 0.56, 0.345, 0.95), (0.345, 0.83, 0.655, 0.95), (0.655, 0.56, 0.77, 0.95))]),
    "huke": (W, [], [dict(box=(0.1, 0.1, 0.9, 0.97), to={"#a04d4d": "#85504a"}, mode=3, blur=1, small=0.00002)]),
    "huno": ("#2b5df2", [], [dict(box=(0.1, 0.05, 0.54, 0.92), but=NOGRAD)]
             + [dict(box=b, colours=["#fcef3c"], mode=0, blur=1) for b in NOGRAD]),
    "hupe": ("#fcef3c", [f("#2b5df2", rect(0, 0, 1, 0.5))], [dict(box=(0.13, 0.07, 0.54, 0.92), solid=[(0.18, 0.3, 0.44, 0.82)], mode=5)]),
    "huso": ("#ffcc33", [f("#006c3d", rect(0, 0, 1, 0.5))],
             [dict(box=(0.3, 0.15, 0.72, 0.8), but=[(0.3, 0.78, 0.72, 0.95)], solid=True)]
             + [dict(box=b, colours=[K]) for b in ((0.3, 0.78, 0.7, 0.95),)]),
    "husz": (W, lambda l: without(l, (0.2, 0.12, 0.8, 0.85)), [dict(box=(0.23, 0.14, 0.77, 0.83))]),
    "huto": (W, [f("#2b5df2", rect(0, 0, 1, 0.5))], [dict(box=(0.25, 0.08, 0.75, 0.92), solid=[(0.36, 0.1, 0.64, 0.7)], mode=3, blur=1)]),
    "huva": ("#2b5df2", [f(W, rect(0, 0, 1, 0.5))], [dict(box=(0.24, 0.08, 0.76, 0.94), solid=True)]),
    "huve": ("#5ab532", [f(W, rect(0, 0, 1, 0.5))], [dict(box=(0.18, 0.18, 0.56, 0.86), solid=True)]),
    "hr04": ("#ff0000", [f("#ffcc00", rect(0, 0.5, 1, 1))], [dict(box=(0.35, 0.14, 0.65, 0.86), solid=True)]),
    "hr05": ("#ed2025", [f(W, rect(0, 0.2, 1, 0.4), rect(0, 0.6, 1, 0.8))], [dict(box=(0.12, 0.16, 0.42, 0.86), solid=True)]),
    "hr07": ("#009900", [f("#ffcc00", rect(0, 0, 1, 0.5))], [dict(box=(0.33, 0.12, 0.67, 0.88), solid=True)]),
    "hr08": ("#66ccff", lambda l: edge(l), [dict(box=(0.35, 0.18, 0.65, 0.82))]),
    "hr10": ("#0084e7", [f(W, rect(0, 0.3333, 1, 0.6667))], [dict(box=(0.35, 0.14, 0.65, 0.86), solid=True)]),
    "hr11": ("#009900", [f("#ffcc00", rect(0, 0.25, 1, 0.75))], [dict(box=(0.4, 0.256, 0.6, 0.742), solid=True)]),
    "hr13": ("#0000ff", [f(W, [(0, 0)] + [(1, 0)] + [(i / 96, 0.5 + 0.025 * math.cos(12 * math.pi * i / 96)) for i in range(96, -1, -1)])],
             [dict(box=(0.36, 0.14, 0.64, 0.88), solid=True)]),
    "hr15": ("#00e5ff", lambda l: edge(l), [dict(box=(0.36, 0.14, 0.64, 0.86))]),
    "hr16": (W, lambda l: l[1:5], [dict(box=(0.38, 0.24, 0.62, 0.76), solid=True, to={"#663300": "#52392a"})]),
    "hr17": ("#007fab", lambda l: l[1:2], [dict(box=(0.01, 0.1, 0.325, 0.9), scale=0.9)]),
    "hr18": ("#59b5e8", [f("#009938", rect(0, 0.5, 1, 1))], [dict(box=(0.34, 0.14, 0.66, 0.86), solid=True)]),
    "hr19": (W, [f("#ff0000", rect(0, 0, 1, 0.5))], [dict(box=(0.39, 0.25, 0.61, 0.78), solid=True)]),
}
RECIPES.update({c: (W, [f("#009739", rect(0, 0.5, 1, 1))], [dict(box=(0.38, 0.03, 0.62, 0.485), solid=True, outline=(LINE, 5), mode=3 if c in ("ee44", "ee51", "ee59") else 7)], {"budget": 1800})
                for c in ("ee37", "ee39", "ee44", "ee49", "ee51", "ee57", "ee59", "ee65", "ee67", "ee70", "ee74", "ee78", "ee82", "ee84", "ee86")})


def county(panel, fill, *more, scale=0.86, frame=None):
    """A Lithuanian county: double crosses on a blue border, one charge on a panel."""
    x0, y0 = panel
    fields = [f(frame or fill, rect(x0, y0, 1 - x0, 1 - y0), wave=True)]
    if frame:
        fields.append(f(fill, rect(x0 + 0.0063, y0 + 0.008, 1 - x0 - 0.0063, 1 - y0 - 0.008), wave=True))
    x1, y1 = x0 + 0.015, y0 + 0.018
    crosses = [dict(box=b, colours=["#f9d40b", K]) for b in ((0, 0, 1, y0 - 0.006), (0, 1 - y0 + 0.006, 1, 0.996), (0, y0, x0 - 0.005, 1 - y0), (1 - x0 + 0.005, y0, 1, 1 - y0))]
    return fields + list(more), crosses + [dict(box=(x1, y1, 1 - x1, 1 - y1 - (0.06 if more else 0)), scale=scale, mode=3, blur=1)]


BLUE = "#0466b4"
RECIPES.update({
    "ltal": (BLUE, *county((0.114, 0.138), BLUE, frame="#d2dde0"), {"budget": 2800}),
    "ltkl": (BLUE, *county((0.1136, 0.1362), W), {"budget": 2800}),
    "ltku": (BLUE, *county((0.1136, 0.1362), "#ed1b25"), {"budget": 2800}),
    "ltmr": (BLUE, *county((0.1309, 0.1539), "#da2c27"), {"budget": 2800}),
    "ltpn": (BLUE, *county((0.1309, 0.1539), "#dcdedd", f("#ee1c23", [(0.1309, 0.8463), (0.1309, 0.7734)] + [
        (0.1309 + 0.7382 * (i + d) / 23, 0.7734 + (0.024 if i % 2 else 0)) for i in range(23) for d in (0, 1)] + [(0.8691, 0.8463)], wave=True)), {"budget": 2800}),
    "ltsa": (BLUE, *county((0.1138, 0.1377), "#dddddd"), {"budget": 2800}),
    "ltta": (BLUE, *county((0.1136, 0.1362), "#ed1b25"), {"budget": 2800}),
    "ltte": (BLUE, *county((0.1136, 0.1362), "#ed1b25"), {"budget": 2800}),
    "ltut": (BLUE, *county((0.1138, 0.1377), "#ed1b25"), {"budget": 2800}),
    "ltvl": (BLUE, *county((0.1136, 0.1362), "#ed1b25"), {"budget": 2800}),
})


def build(code, layers, src):
    base, fields, charges, opts = (*RECIPES[code], {})[:4]
    found = sorted(glob.glob(os.path.join(src, code + ".*")))
    if not found:
        sys.exit(f"{code}: no Commons source in {src}")
    tr.WIDTH = WIDTH
    im, aspect = tr.load(found[0], smooth=False)
    px = np.asarray(im)
    ground = {"fill": base, "polys": [[[0, 0], [1, 0], [1, 1], [0, 1], [0, 0]]], "aspect": round(aspect, 3)}
    out = [ground] + (fields(layers) if callable(fields) else fields)
    under = paint(out, px.shape[1], px.shape[0])
    return out + stack([l for c in charges for l in charge(px, under, **c)], opts.get("budget", 2600))


def main(argv):
    src = os.path.join(HERE, "commons_src")
    if argv[:1] == ["--src"]:
        src, argv = argv[1], argv[2:]
    data = json.load(open(OUT))
    for code in argv or RECIPES:
        data[code] = build(code, data[code], src)
        print(code, sum(len(p) for l in data[code] for p in l["polys"]), "points,", [l["fill"] for l in data[code]])
    with open(OUT, "w") as fh:
        fh.write(json.dumps(data, separators=(",", ":")))


if __name__ == "__main__":
    main(sys.argv[1:])
