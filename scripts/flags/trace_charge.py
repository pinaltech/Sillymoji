"""Trace the charges of heraldry.py (eagles, dragons, figures) from Wikimedia Commons originals into charges.json.

Every part is a set of source colours, softened to what 128px can show and outlined in cloth pixels around the middle of its crop box.
usage: .venv/bin/python scripts/flags/trace_charge.py DIR [NAME ...]      (DIR holds the originals as <Name>.svg, e.g. Bhutan.svg)
"""
import io
import json
import os
import subprocess
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

from charge_recipes import RECIPES
from trace_flag import area, simplify_closed
from trace_raster import contours, lab

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "charges.json")
RES = 12      # source pixels per cloth pixel


def render(path, box, height):
    x0, y0, x1, y1 = box
    h = round(height * RES / (y1 - y0))
    png = subprocess.run(["rsvg-convert", "--unlimited", "-h", str(h), path], capture_output=True, check=True).stdout
    im = Image.open(io.BytesIO(png)).convert("RGBA")
    flat = Image.new("RGBA", im.size, "#FFFFFF")
    flat.alpha_composite(im)
    w, h = im.size
    return np.asarray(flat.convert("RGB").crop((round(x0 * w), round(y0 * h), round(x1 * w), round(y1 * h))))


def rgb(c):
    return [int(c[i:i + 2], 16) for i in (1, 3, 5)]


def trace(name, folder):
    src, box, height, classes, parts, *extra = RECIPES[name]
    px = render(os.path.join(folder, src + ".svg"), box, height)
    flat = [(k, c) for k, cols in classes.items() for c in cols]
    dist = np.stack([np.linalg.norm(lab(px) - lab(rgb(c)), axis=-1) for _, c in flat])
    near = dist.argmin(0)
    h, w = near.shape
    lines = [i for i, (k, _) in enumerate(flat) if k == "~"]
    if lines:
        soft = [np.asarray(Image.fromarray(((near == i) * 255).astype("uint8")).filter(ImageFilter.GaussianBlur(0.35 * RES)), float) if i not in lines
                else np.full((h, w), -1.0) for i in range(len(flat))]
        near = np.where(np.isin(near, lines), np.stack(soft).argmax(0), near)
    for shape, k in ([] if not extra else extra[0]):
        ink = Image.new("L", (w, h))
        ImageDraw.Draw(ink).polygon([(x * w, y * h) for x, y in shape], fill=255)
        near[np.asarray(ink) > 0] = [n for n, _ in flat].index(k)
    out = {}
    for part, (names, blur, level, small, *eps) in parts.items():
        mask = np.isin(near, [i for i, (k, _) in enumerate(flat) if k in names.split()])
        pad = RES * 3
        im = Image.fromarray((np.pad(mask, pad) * 255).astype("uint8")).filter(ImageFilter.GaussianBlur(blur * RES))
        rings = [[((x - pad - w / 2 + 0.5) / RES, (y - pad - h / 2 + 0.5) / RES) for x, y in r] for r in contours(np.asarray(im, float) / 255, level)]
        rings = [simplify_closed(r, eps[0] if eps else 0.07) for r in rings if abs(area(r)) > small]
        out[part] = [[[round(x, 2), round(y, 2)] for x, y in r] for r in rings if len(r) > 2]
    return out


def main(folder, names):
    data = json.load(open(OUT)) if os.path.exists(OUT) else {}
    for n in names or RECIPES:
        data[n] = trace(n, folder)
        print(n, {k: (len(v), sum(map(len, v))) for k, v in data[n].items()})
    rows = [json.dumps(n) + ":{\n" + ",\n".join(f"  {json.dumps(k)}:{json.dumps(v, separators=(',', ':'))}" for k, v in data[n].items()) + "}" for n in sorted(data) if n in RECIPES]
    open(OUT, "w").write("{" + ",\n".join(rows) + "}\n")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2:])
