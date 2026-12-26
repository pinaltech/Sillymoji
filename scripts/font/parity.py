"""Gate 7 - COLRv1 parity: mean DeltaE (CIE76, over white) between the master SVG raster and the compiled glyph.

usage: parity.py FONT.ttf [--step N] [--size 48] [--out report.json]
Needs the venv (blackrenderer, skia-python, uharfbuzz, pillow, numpy) and `resvg` on PATH.
"""
import argparse, glob, io, json, os, subprocess, sys
from multiprocessing import Pool
import numpy as np
from PIL import Image
import uharfbuzz as hb
from blackrenderer.font import BlackRendererFont
from blackrenderer.backends import getSurfaceClass

A = None
os.environ["PATH"] = os.path.dirname(sys.executable) + os.pathsep + os.environ["PATH"]


def lab(rgb):
    c = rgb / 255.0
    c = np.where(c > 0.04045, ((c + 0.055) / 1.055) ** 2.4, c / 12.92)
    m = np.array([[0.4124, 0.3576, 0.1805], [0.2126, 0.7152, 0.0722], [0.0193, 0.1192, 0.9505]])
    xyz = c @ m.T / np.array([0.95047, 1.0, 1.08883])
    f = np.where(xyz > 0.008856, np.cbrt(xyz), 7.787 * xyz + 16 / 116)
    return np.stack([116 * f[..., 1] - 16, 500 * (f[..., 0] - f[..., 1]), 200 * (f[..., 1] - f[..., 2])], -1)


def over_white(img):
    a = np.asarray(img.convert("RGBA")).astype(float)
    al = a[..., 3:4] / 255.0
    return a[..., :3] * al + 255 * (1 - al)


def init(font_path, size):
    global A
    font = BlackRendererFont(font_path)
    A = dict(font=font, size=size, path=font_path)


def one(task):
    stem, svg = task
    font, out_size = A["font"], A["size"]
    size = out_size * 4  # supersample both sides, then box-filter down, so half-pixel offsets do not count as colour error
    text = "".join(chr(int(p, 16)) for p in stem.split("-"))
    buf = hb.Buffer(); buf.add_str(text); buf.guess_segment_properties()
    hb.shape(font.hbFont, buf, None)
    infos, pos = buf.glyph_infos, buf.glyph_positions
    if len(infos) != 1 or infos[0].codepoint == 0:
        return stem, None, "unshaped(%d glyphs)" % len(infos)
    name = font.glyphNames[infos[0].codepoint]
    adv = pos[0].x_advance or font.hbFont.get_glyph_h_advance(infos[0].codepoint)  # HarfBuzz zeroes combining marks
    upem = font.unitsPerEm
    ttf = font.ttFont
    asc, desc = ttf["hhea"].ascent, ttf["hhea"].descent
    h = asc - desc
    s = size / h
    Surface = getSurfaceClass("skia", ".png")
    surf = Surface()
    with surf.canvas((0, int(round(desc * s)), int(round(adv * s)), int(round(asc * s)))) as canvas:
        canvas.scale(s)
        font.drawGlyph(name, canvas, palette=font.getPalette(0))
    tmp = f"/tmp/parity_{os.getpid()}.png"
    surf.saveImage(tmp)
    g = Image.open(tmp).convert("RGBA")
    off = int(round((g.width - size) / 2))
    g = g.crop((off, 0, off + size, g.height))
    ref = subprocess.run(["resvg", "-w", str(size), svg, "-c"], capture_output=True) if False else None
    r = subprocess.run(["resvg", "-w", str(size), svg, tmp + ".r.png"], capture_output=True)
    m = Image.open(tmp + ".r.png").convert("RGBA")
    if g.size != m.size:
        g = g.resize(m.size)
    g = g.resize((out_size, out_size), Image.BOX); m = m.resize((out_size, out_size), Image.BOX)
    d = np.sqrt(((lab(over_white(g)) - lab(over_white(m))) ** 2).sum(-1))
    return stem, float(d.mean()), ""


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("font"); ap.add_argument("--step", type=int, default=1); ap.add_argument("--size", type=int, default=48)
    ap.add_argument("--src", default="src/regular"); ap.add_argument("--out", default=None)
    a = ap.parse_args()
    files = sorted(glob.glob(os.path.join(a.src, "**", "*.svg"), recursive=True))[:: a.step]
    tasks = [(os.path.basename(f)[:-4], f) for f in files]
    import multiprocessing as mp
    with mp.get_context("fork").Pool(16, initializer=init, initargs=(a.font, a.size)) as p:
        res = p.map(one, tasks, chunksize=8)
    ok = [(s, d) for s, d, e in res if d is not None]
    bad = [(s, e) for s, d, e in res if d is None]
    mean = float(np.mean([d for _, d in ok]))
    worst = sorted(ok, key=lambda t: -t[1])[:15]
    print(f"{len(ok)} glyphs compared, mean dE {mean:.2f}, max {worst[0][1]:.2f}; {len(bad)} not shaped")
    print("worst:", [(s, round(d, 1)) for s, d in worst])
    print("unshaped:", bad[:10])
    over = [s for s, d in ok if d >= 2.5]
    print(f"{len(over)} glyphs with dE >= 2.5")
    if a.out:
        os.makedirs(os.path.dirname(a.out) or ".", exist_ok=True)
        with open(a.out, "w") as f:
            json.dump(dict(mean=mean, over=over, unshaped=bad, worst=worst, all={s: round(d, 3) for s, d in ok}), f, indent=1)
    if over or bad:
        sys.exit(1)


main()
