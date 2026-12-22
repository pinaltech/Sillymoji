"""One-off flag tracer (run from the venv: needs picosvg, fontTools, lxml).

Reads a Wikimedia Commons flag SVG, flattens it with picosvg (shapes, transforms, clips and strokes -> plain filled paths), samples the curves,
simplifies the polygons and writes a compact layer list in flag-cloth fractions.  `gen_subdiv.py` redraws those layers with the Sillymoji
waving-cloth kit (own colour ramps, satin, hem) - the Commons file itself is never shipped.

usage: .venv/bin/python scripts/flags/trace_flag.py CODE path/to/flag.svg      -> prints JSON {"code":..., "layers":[...]} or exits 1
"""
import json, math, re, sys
from lxml import etree
from picosvg.svg import SVG
from fontTools.svgLib.path import parse_path
from fontTools.pens.recordingPen import RecordingPen
from PIL import ImageColor

NS = "{http://www.w3.org/2000/svg}"


def color(val, grads):
    if not val or val == "none":
        return None
    m = re.match(r"url\(#([^)]+)\)", val)
    if m:
        return grads.get(m.group(1))
    try:
        r, g, b = ImageColor.getrgb(val)[:3]
        return "#%02x%02x%02x" % (r, g, b)
    except Exception:
        return None


def gradients(root):
    out = {}
    for g in root.iter(NS + "linearGradient", NS + "radialGradient"):
        stops = list(g.iter(NS + "stop"))
        href = g.get("{http://www.w3.org/1999/xlink}href") or g.get("href")
        if not stops and href:
            ref = root.xpath(f'//*[@id="{href[1:]}"]')
            stops = list(ref[0].iter(NS + "stop")) if ref else []
        if stops:
            st = stops[len(stops) // 2]
            sty = st.get("style", "")
            c = st.get("stop-color") or (re.search(r"stop-color:\s*([^;]+)", sty).group(1) if "stop-color" in sty else None)
            col = color(c, {})
            if col:
                out[g.get("id")] = col
    return out


def flatten(d):
    pen = RecordingPen()
    parse_path(d, pen)
    polys, cur, pos = [], [], None
    for op, args in pen.value:
        if op == "moveTo":
            if len(cur) > 2:
                polys.append(cur)
            cur = [args[0]]
            pos = args[0]
        elif op == "lineTo":
            cur.append(args[0]); pos = args[0]
        elif op == "curveTo":
            p0, (c1, c2, p3) = pos, args
            n = 10
            for i in range(1, n + 1):
                t = i / n; u = 1 - t
                cur.append((u**3 * p0[0] + 3 * u * u * t * c1[0] + 3 * u * t * t * c2[0] + t**3 * p3[0],
                            u**3 * p0[1] + 3 * u * u * t * c1[1] + 3 * u * t * t * c2[1] + t**3 * p3[1]))
            pos = p3
        elif op == "qCurveTo":
            pts = list(args)
            p0 = pos
            # implied on-curve points between consecutive off-curve points
            offs, end = pts[:-1], pts[-1]
            segs = []
            a = p0
            for i, c in enumerate(offs):
                b = end if i == len(offs) - 1 else ((c[0] + offs[i + 1][0]) / 2, (c[1] + offs[i + 1][1]) / 2)
                segs.append((a, c, b)); a = b
            for a, c, b in segs:
                for i in range(1, 9):
                    t = i / 8; u = 1 - t
                    cur.append((u * u * a[0] + 2 * u * t * c[0] + t * t * b[0], u * u * a[1] + 2 * u * t * c[1] + t * t * b[1]))
            pos = end
        elif op in ("closePath", "endPath"):
            if len(cur) > 2:
                polys.append(cur)
            cur = []
    if len(cur) > 2:
        polys.append(cur)
    return polys


def size(v, default):
    m = re.match(rf"\s*({NUM})\s*(px|pt)?", v or "")
    if not m:
        return default
    return float(m.group(1)) * (1.3333 if m.group(2) == "pt" else 1)


def clip_box(p, lo=-0.02, hi=1.02):
    # Some Commons files carry typos like "v50016" that throw a vertex hundreds of cloths away; picosvg's later clip
    # to the 128 viewBox then fails in skia-pathops, so every polygon is cut to the cloth (plus a hairline) here.
    for axis in (0, 1):
        for bound, keep in ((lo, lambda v: v >= lo), (hi, lambda v: v <= hi)):
            out = []
            for i, cur in enumerate(p):
                prev = p[i - 1]
                if keep(cur[axis]) != keep(prev[axis]):
                    t = (bound - prev[axis]) / (cur[axis] - prev[axis])
                    out.append(tuple(prev[k] + t * (cur[k] - prev[k]) for k in (0, 1)))
                if keep(cur[axis]):
                    out.append(cur)
            p = out
            if not p:
                return p
    return p


def area(p):
    return sum(p[i][0] * p[(i + 1) % len(p)][1] - p[(i + 1) % len(p)][0] * p[i][1] for i in range(len(p))) / 2.0


def rdp(pts, eps):
    if len(pts) < 4:
        return pts
    a, b = pts[0], pts[-1]
    dx, dy = b[0] - a[0], b[1] - a[1]
    L = math.hypot(dx, dy) or 1e-9
    dm, im = 0, 0
    for i in range(1, len(pts) - 1):
        d = abs(dy * pts[i][0] - dx * pts[i][1] + b[0] * a[1] - b[1] * a[0]) / L
        if d > dm:
            dm, im = d, i
    if dm > eps:
        return rdp(pts[:im + 1], eps)[:-1] + rdp(pts[im:], eps)
    return [a, b]


def simplify_closed(p, eps):
    # split closed ring at its two farthest-apart vertices for stable RDP
    n = len(p)
    if n < 6:
        return p
    i0 = 0
    j0 = max(range(n), key=lambda k: (p[k][0] - p[i0][0]) ** 2 + (p[k][1] - p[i0][1]) ** 2)
    a = p[i0:j0 + 1] if i0 < j0 else p[j0:i0 + 1]
    b = p[j0:] + p[:i0 + 1] if i0 < j0 else p[i0:] + p[:j0 + 1]
    out = rdp(a, eps)[:-1] + rdp(b, eps)[:-1]
    if len(out) >= 3:
        return out
    k = max(range(n), key=lambda t: abs((p[j0][0] - p[i0][0]) * (p[t][1] - p[i0][1]) - (p[j0][1] - p[i0][1]) * (p[t][0] - p[i0][0])))
    return [p[i0], p[k], p[j0]] if k not in (i0, j0) else [p[i0], p[j0], p[(j0 + 1) % n]]


PROPS = ("fill", "stroke", "stroke-width", "fill-opacity", "stroke-opacity", "opacity", "fill-rule", "clip-rule", "stop-color", "stop-opacity", "display")
NUM = r"-?(?:\d+\.?\d*|\.\d+)(?:[eE][-+]?\d+)?"
UNIT = re.compile(rf"^({NUM})(px|pt)$")


def preprocess(path):
    """Inline <style> rules and style attributes, strip units, drop text/raster elements so picosvg accepts the file."""
    parser = etree.XMLParser(huge_tree=True, recover=True, remove_comments=True)
    root = etree.parse(path, parser).getroot()
    if not root.get("viewBox"):
        # width="1e3" is valid SVG; picosvg and the old "strip letters" fallback both misread it as 13
        w, h = size(root.get("width"), 300.0), size(root.get("height"), 200.0)
        root.set("viewBox", f"0 0 {w:g} {h:g}")
        root.set("width", f"{w:g}")
        root.set("height", f"{h:g}")
    rules = []
    for st in list(root.iter(NS + "style")):
        for sel, body in re.findall(r"([^{}]+)\{([^}]*)\}", st.text or ""):
            decls = dict((k.strip(), v.strip()) for k, v in (d.split(":", 1) for d in body.split(";") if ":" in d))
            for one in sel.split(","):
                rules.append((one.strip(), decls))
        st.getparent().remove(st)
    def matches(el, sel):
        tag = el.tag.replace(NS, "") if isinstance(el.tag, str) else ""
        cls = (el.get("class") or "").split()
        m = re.match(r"^([a-zA-Z]*)((?:\.[\w-]+)*)(#[\w-]+)?$", sel)
        if not m:
            return False
        t, cl, ident = m.groups()
        if t and t != tag:
            return False
        if cl and not all(c in cls for c in cl.strip(".").split(".")):
            return False
        return not ident or el.get("id") == ident[1:]
    for el in list(root.iter()):
        if not isinstance(el.tag, str):
            continue
        tag = el.tag.replace(NS, "")
        if tag in ("text", "title", "desc", "metadata", "image", "namedview", "switch", "foreignObject") or tag.endswith("namedview"):
            el.getparent().remove(el)
            continue
        for sel, decls in rules:
            if matches(el, sel):
                for k, v in decls.items():
                    if k in PROPS:
                        el.set(k, v)
        sty = el.get("style")
        if sty:
            for d in sty.split(";"):
                if ":" in d:
                    k, v = (x.strip() for x in d.split(":", 1))
                    if k in PROPS:
                        el.set(k, v)
            del el.attrib["style"]
        for k, v in list(el.attrib.items()):
            m = UNIT.match(v)
            if m:
                el.set(k, str(float(m.group(1)) * (1.3333 if m.group(2) == "pt" else 1)))
    return etree.tostring(root).decode()


def trace(path, budget=1800):
    import tempfile, os
    with tempfile.NamedTemporaryFile("w", suffix=".svg", delete=False) as fh:
        fh.write(preprocess(path))
        tmp = fh.name
    try:
        s = SVG.parse(tmp).topicosvg()
    finally:
        os.unlink(tmp)
    root = etree.fromstring(s.tostring().encode())
    vb = root.get("viewBox")
    if vb:
        vx, vy, vw, vh = [float(x) for x in vb.replace(",", " ").split()]
    else:
        vx, vy, vw, vh = 0, 0, size(root.get("width"), 300.0), size(root.get("height"), 200.0)
    grads = gradients(root)
    layers = []
    for el in root.iter(NS + "path"):
        if el.getparent() is not None and el.getparent().tag in (NS + "defs", NS + "clipPath", NS + "mask"):
            continue
        sty = el.get("style", "")
        fill = el.get("fill")
        if fill is None and "fill:" in sty:
            fill = re.search(r"fill:\s*([^;]+)", sty).group(1).strip()
        if fill is None:
            fill = "#000000"
        col = color(fill, grads)
        op = float(el.get("fill-opacity", el.get("opacity", "1")) or 1)
        if col is None or op < 0.3:
            continue
        rule = el.get("fill-rule") or (re.search(r"fill-rule:\s*(\w+)", sty).group(1) if "fill-rule" in sty else "nonzero")
        polys = flatten(el.get("d", ""))
        polys = [[((x - vx) / vw, (y - vy) / vh) for x, y in p] for p in polys]
        polys = [clip_box(p) for p in polys]
        polys = [p for p in polys if len(p) > 2]
        if polys:
            layers.append({"fill": col, "polys": polys, "rule": rule})
    if not layers:
        raise ValueError("no paths")
    def tot(ls):
        return sum(len(p) for l in ls for p in l["polys"])
    for l in layers:
        l["area"] = sum(abs(area(p)) for p in l["polys"])
    layers = [l for i, l in enumerate(layers) if l["area"] > 0.00012 or i == 0][:] or layers[:1]
    if len(layers) > 100:                                 # keep the 70 biggest layers (and the background), preserving paint order
        thr = sorted((l["area"] for l in layers), reverse=True)[99]
        layers = [l for i, l in enumerate(layers) if l["area"] >= thr or i == 0]
    eps = 0.0025
    while True:
        out = []
        for l in layers:
            ps = [simplify_closed(p, eps) for p in l["polys"] if abs(area(p)) > 0.00004]
            ps = [p for p in ps if len(p) >= 3]
            if ps:
                out.append({"fill": l["fill"], "polys": ps, "area": l["area"], "rule": l["rule"]})
        if tot(out) <= budget:
            break
        eps *= 1.4
        if eps > 0.012 and len(layers) > 6:                # still too big: drop the smallest 15% of layers
            thr = sorted(l["area"] for l in layers)[max(1, len(layers) * 15 // 100)]
            layers = [l for i, l in enumerate(layers) if l["area"] > thr or i == 0]
        if eps > 0.2:
            break
    for l in out:
        l.pop("area", None)
        if l["rule"] == "nonzero":
            l.pop("rule")
        l["polys"] = [[[round(x, 4), round(y, 4)] for x, y in p] for p in l["polys"]]
    out[0]["aspect"] = round(vw / vh, 3)
    return out


if __name__ == "__main__":
    code, path = sys.argv[1], sys.argv[2]
    try:
        print(json.dumps({"code": code, "layers": trace(path)}, separators=(",", ":")))
    except Exception as e:  # noqa
        sys.stderr.write(f"{code}: {type(e).__name__}: {e}\n")
        sys.exit(1)
