"""Emblem handling for the RGI flags: crests, discs and stars ride the cloth without being sheared by it (spec 13.1).

The cloth wave only moves points up and down, so around mid-cloth it slants whatever it carries and turns a disc into a
tilted egg.  `rigid()` returns layers whose *flat* coordinates are pre-distorted so that, after flaglib.warp(), the shape
is an undistorted copy, shifted and slightly rotated with the cloth.
"""
import math

import flaglib
from flaglib import A, X0, Y0, W, H

# share of the local cloth slope an emblem follows: 1 tilts upright crests as if they were falling over
LEAN = 0.45


def multi(pts):
    return bool(pts) and isinstance(pts[0], list)


def subs(pts):
    return pts if multi(pts) else [pts]


def bbox(pts):
    xs = [p[0] for s in subs(pts) for p in s]
    ys = [p[1] for s in subs(pts) for p in s]
    return min(xs), min(ys), max(xs), max(ys)


def union(boxes):
    return min(b[0] for b in boxes), min(b[1] for b in boxes), max(b[2] for b in boxes), max(b[3] for b in boxes)


def rigid_pts(pts, c, lean=LEAN):
    slope = -A * 2 * math.pi / W * math.cos(2 * math.pi * (c[0] - X0) / W)
    a = math.atan(slope) * lean
    ca, sa = math.cos(a), math.sin(a)
    wx, wy = flaglib.warp(*c)

    def one(p):
        dx, dy = p[0] - c[0], p[1] - c[1]
        x, y = wx + dx * ca - dy * sa, wy + dx * sa + dy * ca
        return x, y + A * math.sin(2 * math.pi * (x - X0) / W)
    return [[one(p) for p in s] for s in pts] if multi(pts) else [one(p) for p in pts]


def rigid(layers, c=None, lean=LEAN):
    if c is None:
        x0, y0, x1, y1 = union([bbox(it[0]) for it in layers])
        c = ((x0 + x1) / 2, (y0 + y1) / 2)
    return [(rigid_pts(it[0], c, lean),) + tuple(it[1:]) for it in layers]


def _is_field(it):
    """Stripes, crosses, triangles and cantons reach the cloth edge or span most of it: they keep the wave."""
    x0, y0, x1, y1 = bbox(it[0])
    return (x0 < X0 + 0.5 or x1 > X0 + W - 0.5 or y0 < Y0 + 0.5 or y1 > Y0 + H - 0.5
            or x1 - x0 > 0.56 * W or y1 - y0 > 0.86 * H)


def _clusters(boxes, gap):
    parent = list(range(len(boxes)))

    def find(i):
        while parent[i] != i:
            i = parent[i]
        return i
    for i, a in enumerate(boxes):
        for j in range(i):
            b = boxes[j]
            if a[0] - gap < b[2] and b[0] - gap < a[2] and a[1] - gap < b[3] and b[1] - gap < a[3]:
                parent[find(i)] = find(j)
    return [find(i) for i in range(len(boxes))]


# every emblem layer moves as one piece (star rings, crescent with its stars, split crests)
WHOLE = {
    "1f1ea-1f1fa", "1f1e8-1f1f0", "1f1e8-1f1fb", "1f1fd-1f1f0", "1f1f9-1f1ef", "1f1f2-1f1f5", "1f1f0-1f1ff", "1f1fb-1f1e8",
    "1f1ed-1f1f3", "1f1f2-1f1f4", "1f1fa-1f1f3", "1f1fc-1f1eb", "1f1f8-1f1e6", "1f1f9-1f1f7", "1f1f5-1f1f0", "1f1ee-1f1f6",
    "1f1e6-1f1ff", "1f1fb-1f1ea", "1f1f9-1f1eb", "1f1ea-1f1f8", "1f1ea-1f1e6",
}
# geometry that must keep following the stripes or borders it touches
KEEP = {"1f1ec-1f1e9": {"green"}, "1f1f2-1f1fb": {"green"}, "1f1e6-1f1ec": {"cobalt", "pearl", "ink"}, "1f1f2-1f1fc": {"red"},
        "1f1ec-1f1f1": {"red", "pearl"}, "1f1ec-1f1ee": {"red", "pearl"}, "1f1f0-1f1ee": {"pearl", "cobalt"}}


def settle(stem, layers, gap=1.2):
    """Replace every emblem in a flag's layer list by its rigid version; cloth geometry is returned untouched."""
    if stem == "1f3c1":
        return layers
    keep = KEEP.get(stem, set())
    idx = [i for i, it in enumerate(layers)
           if not isinstance(it[0], flaglib.Field) and it[1] not in keep and not _is_field(it)]
    if not idx:
        return layers
    boxes = [bbox(layers[i][0]) for i in idx]
    groups = [0] * len(idx) if stem in WHOLE else _clusters(boxes, gap)
    out = list(layers)
    for g in set(groups):
        members = [k for k, v in enumerate(groups) if v == g]
        x0, y0, x1, y1 = union([boxes[k] for k in members])
        c = ((x0 + x1) / 2, (y0 + y1) / 2)
        for k in members:
            it = layers[idx[k]]
            out[idx[k]] = (rigid_pts(it[0], c),) + tuple(it[1:])
    return out
