"""Trace a flag from pixels: for PNG/GIF/JPG sources and for SVGs picosvg cannot flatten (run from the venv: numpy, Pillow, resvg).

Colours are reduced to a small palette and every colour area is outlined at sub-pixel accuracy, giving the same layer list as
trace_flag.py: fractions of the cloth, painted back to front.

usage: .venv/bin/python scripts/flags/trace_raster.py CODE path/to/flag.(svg|png|gif|jpg)
"""
import json
import os
import subprocess
import sys
import tempfile

import numpy as np
from PIL import Image, ImageFilter

from trace_flag import area, simplify_closed

WIDTH = 1400
MAX_COLOURS = 12
MIN_POLY = 0.00009      # about 0.8 px² at 128 px; anything smaller is speckle


def load(path, smooth=True):
    if path.endswith(".svg"):
        out = tempfile.mktemp(suffix=".png")
        try:
            subprocess.run([os.path.join(os.path.dirname(sys.executable), "resvg"), "-w", str(WIDTH), path, out], check=True, capture_output=True)
            im = Image.open(out).convert("RGBA")
        finally:
            if os.path.exists(out):
                os.unlink(out)
    else:
        im = Image.open(path).convert("RGBA")
        # some uploads carry a transparent margin around the flag
        box = im.getchannel("A").point(lambda v: 255 * (v > 128)).getbbox()
        im = im.crop(box or (0, 0, *im.size))
    if im.width > 4 * im.height:      # a streamer is drawn from its hoist end only
        im = im.crop((0, 0, round(im.height * 116 / 72), im.height))
    flat = Image.new("RGBA", im.size, "#FFFFFF")
    flat.alpha_composite(im)
    aspect = im.width / im.height
    im = flat.convert("RGB").resize((WIDTH, round(WIDTH / aspect)), Image.LANCZOS)
    return (im if path.endswith(".svg") or not smooth else im.filter(ImageFilter.MedianFilter(5))), aspect


def lab(rgb):
    c = np.asarray(rgb, float) / 255
    c = np.where(c > 0.04045, ((c + 0.055) / 1.055) ** 2.4, c / 12.92)
    xyz = c @ np.array([[0.4124, 0.2126, 0.0193], [0.3576, 0.7152, 0.1192], [0.1805, 0.0722, 0.9505]]) / [0.9505, 1, 1.089]
    f = np.where(xyz > 0.008856, np.cbrt(xyz), 7.787 * xyz + 16 / 116)
    return np.stack([116 * f[..., 1] - 16, 500 * (f[..., 0] - f[..., 1]), 200 * (f[..., 1] - f[..., 2])], -1)


def palette(px):
    """Dominant colours, counted only where the image is locally flat so blended edge pixels never become a colour."""
    g = px.astype(int)
    flat = np.zeros(px.shape[:2], bool)
    d = np.maximum(np.abs(g[2:, 1:-1] - g[:-2, 1:-1]).max(-1), np.abs(g[1:-1, 2:] - g[1:-1, :-2]).max(-1))
    flat[1:-1, 1:-1] = d < 14
    pts = g[flat] if flat.sum() > 1000 else g.reshape(-1, 3)
    bins = (pts // 12) @ [10000, 100, 1]
    _, inv, cnt = np.unique(bins, return_inverse=True, return_counts=True)
    mean = np.stack([np.bincount(inv, pts[:, i]) for i in range(3)], -1) / cnt[:, None]
    cols, weight = [], []
    for i in np.argsort(-cnt):
        if cnt[i] < len(pts) * 0.0002:
            break
        dist = [np.linalg.norm(lab(mean[i]) - lab(c)) for c in cols]
        if dist and min(dist) < 17:
            weight[int(np.argmin(dist))] += cnt[i]
        else:
            cols.append(mean[i])
            weight.append(cnt[i])
    keep = [i for i in np.argsort(-np.array(weight)) if weight[i] > len(pts) * 0.0015][:MAX_COLOURS]
    return np.array([cols[i] for i in keep])


# corner bits: 1 = top left, 2 = top right, 4 = bottom right, 8 = bottom left; edges: 0 top, 1 right, 2 bottom, 3 left
SEGS = {1: [(3, 0)], 2: [(0, 1)], 3: [(3, 1)], 4: [(1, 2)], 5: [(3, 0), (1, 2)], 6: [(0, 2)], 7: [(3, 2)],
        8: [(2, 3)], 9: [(2, 0)], 10: [(0, 1), (2, 3)], 11: [(2, 1)], 12: [(1, 3)], 13: [(1, 0)], 14: [(0, 3)]}


def contours(f, iso=0.5):
    """Marching squares over a scalar field; closed rings of (x, y) in pixel-centre coordinates."""
    b = f > iso
    code = b[:-1, :-1] * 1 + b[:-1, 1:] * 2 + b[1:, 1:] * 4 + b[1:, :-1] * 8
    nxt = {}

    def key(y, x, e):
        return ((y, x, 0), (y, x + 1, 1), (y + 1, x, 0), (y, x, 1))[e]

    for y, x in zip(*np.nonzero((code > 0) & (code < 15))):
        for a, c in SEGS[int(code[y, x])]:
            nxt[key(y, x, a)] = key(y, x, c)

    def pos(k):
        y, x, vert = k
        a, c = f[y, x], f[y + vert, x + 1 - vert]
        t = (iso - a) / (c - a)
        return (x + (0 if vert else t), y + (t if vert else 0))

    rings = []
    while nxt:
        start = next(iter(nxt))
        k, ring = start, []
        while k in nxt:
            ring.append(pos(k))
            k = nxt.pop(k)
        if len(ring) > 3:
            rings.append(ring)
    return rings


def mask_rings(mask, h, w):
    pad = 6
    m = Image.fromarray((np.pad(mask, pad, mode="edge") * 255).astype("uint8")).filter(ImageFilter.GaussianBlur(1.3))
    f = np.pad(np.asarray(m, float) / 255, 1)
    out = []
    for r in contours(f):
        out.append([((x - pad - 0.5) / w, (y - pad - 0.5) / h) for x, y in r])
    return out


# flags whose emblem depends on a hairline (white shields on white, a drawn wreath) that colour reduction would drop
# (colour the line is drawn on, colour to give the line)
LINES = {c: ("#ffffff", "#66719c") for c in ("ee39", "ee82", "uyco")} | {"huba": ("#5ab532", "#2f5a12")}


def hairlines(path, label, cols, ground):
    """Long thin strokes lost in `label`, thickened to about 0.8 px at 128 px, as a mask."""
    on = int(np.argmin(np.linalg.norm(lab(cols) - lab([int(ground[i:i + 2], 16) for i in (1, 3, 5)]), axis=-1)))
    plab = lab(np.asarray(load(path, smooth=False)[0]))      # smoothing would erase the hairline itself
    lost = (np.linalg.norm(plab - lab(cols)[label], axis=-1) > 9) & (label == on)
    lim = Image.fromarray(label.astype("uint8"))
    lost &= np.asarray(lim.filter(ImageFilter.MaxFilter(7))) == np.asarray(lim.filter(ImageFilter.MinFilter(7)))
    return np.asarray(Image.fromarray((lost * 255).astype("uint8")).filter(ImageFilter.MaxFilter(9))) > 0


def trace(path, budget=1800, lines=None):
    im, aspect = load(path)
    px = np.asarray(im)
    h, w = px.shape[:2]
    cols = palette(px)
    plab, best, label = lab(px), np.full((h, w), np.inf), np.zeros((h, w), int)
    for i, c in enumerate(cols):
        d = ((plab - lab(c)) ** 2).sum(-1)
        label[d < best] = i
        best = np.minimum(best, d)
    # blended edge pixels fall on whatever colour lies in between; the local majority removes those slivers
    lim = Image.fromarray(label.astype("uint8")).filter(ImageFilter.ModeFilter(7))
    label = np.asarray(lim).astype(int)
    order = [i for i in np.argsort(-np.bincount(label.ravel(), minlength=len(cols))) if (label == i).any()]
    rank = np.zeros(len(cols), int)
    rank[order] = range(len(order))
    ranked = rank[label]
    hexes = ["#%02x%02x%02x" % tuple(int(round(v)) for v in cols[i]) for i in order]
    raw = []
    for k in range(1, len(order)):
        own = Image.fromarray(((ranked == k) * 255).astype("uint8"))
        # grow under the colours painted later, so neighbouring areas never leave a gap
        grown = np.asarray(own.filter(ImageFilter.MaxFilter(17))) > 0
        rings = [r for r in mask_rings((ranked == k) | (grown & (ranked > k)), h, w) if abs(area(r)) > MIN_POLY]
        if rings:
            raw.append((hexes[k], rings))
    if lines:
        ground, colour = lines
        rings = mask_rings(hairlines(path, label, cols, ground), h, w)
        # lettering and specks are small; an outline or a wreath spans a good part of the emblem
        big = [r for r in rings if max(y for _, y in r) - min(y for _, y in r) > 0.1]
        boxes = [(min(x for x, _ in r), min(y for _, y in r), max(x for x, _ in r), max(y for _, y in r)) for r in big]
        keep = [r for r in rings if any(b[0] <= x <= b[2] and b[1] <= y <= b[3] for b in boxes for x, y in r[:1])]
        if keep:
            raw.append((colour, keep))
    eps = 0.0014
    while True:
        layers = [{"fill": c, "polys": [p for p in (simplify_closed(r, eps) for r in rs) if len(p) > 2], "rule": "evenodd"} for c, rs in raw]
        if sum(len(p) for l in layers for p in l["polys"]) <= budget or eps > 0.01:
            break
        eps *= 1.3
    for l in layers:
        l["polys"] = [[[round(min(1.02, max(-0.02, x)), 4), round(min(1.02, max(-0.02, y)), 4)] for x, y in p] for p in l["polys"]]
    full = [[0, 0], [1, 0], [1, 1], [0, 1], [0, 0]]
    return [{"fill": hexes[0], "polys": [full], "aspect": round(aspect, 3)}] + [l for l in layers if l["polys"]]


if __name__ == "__main__":
    code, path = sys.argv[1], sys.argv[2]
    print(json.dumps({"code": code, "layers": trace(path, lines=LINES.get(code))}, separators=(",", ":")))
