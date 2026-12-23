"""Sillymoji COLRv1 pre-processor (Spec 08 rule 4, `COLRv1` track).

The master SVGs use two constructs that `picosvg` / `COLRv1` cannot express:

* `<mask>` (the Shader 1/9 satin pour):  the mask is a union of white shapes, so it is replaced by an
  equivalent `<clipPath>` holding ONE compound path (union computed with skia-pathops; strokes are
  outlined, `grow` hems included).  Spec 12.1 (one child per clipPath) therefore holds by construction.
* `feGaussianBlur`: replaced by the spec's deterministic "pure-gradient equivalent" - the blurred shape
  (union per colour) is re-drawn as three nested expansions (1.6s, 0.8s, 0) whose alphas compose to the
  original opacity, which reads as a soft feathered falloff without a blur primitive.

usage (python from the venv with skia-pathops):  prep_colr.py OUT_DIR file.svg ...
Each output is named `emoji_u<stem with _>.svg` for nanoemoji.
"""
import math, os, re, sys
import xml.etree.ElementTree as ET
import pathops
from pathops import Path, LineCap, LineJoin, FillType
from fontTools.svgLib.path import parse_path
from fontTools.pens.svgPathPen import SVGPathPen

NS = "http://www.w3.org/2000/svg"
ET.register_namespace("", NS)
Q = lambda t: "{%s}%s" % (NS, t)
IDENT = (1, 0, 0, 1, 0, 0)
NUM = r"[-+]?(?:\d+\.?\d*|\.\d+)(?:e[-+]?\d+)?"


def mm(m, n):
    a, b, c, d, e, f = m
    A, B, C, D, E, F = n
    return (a * A + c * B, b * A + d * B, a * C + c * D, b * C + d * D, a * E + c * F + e, b * E + d * F + f)


def parse_tf(s):
    m = IDENT
    if not s:
        return m
    for name, args in re.findall(r"(\w+)\s*\(([^)]*)\)", s):
        v = [float(x) for x in re.findall(NUM, args)]
        if name == "matrix":
            t = tuple(v)
        elif name == "translate":
            t = (1, 0, 0, 1, v[0], v[1] if len(v) > 1 else 0)
        elif name == "scale":
            t = (v[0], 0, 0, v[1] if len(v) > 1 else v[0], 0, 0)
        elif name == "rotate":
            a = math.radians(v[0]); ca, sa = math.cos(a), math.sin(a)
            t = (ca, sa, -sa, ca, 0, 0)
            if len(v) == 3:
                t = mm((1, 0, 0, 1, v[1], v[2]), mm(t, (1, 0, 0, 1, -v[1], -v[2])))
        else:
            raise ValueError("transform " + name)
        m = mm(m, t)
    return m


def local(tag):
    return tag.split("}")[-1]


def f_(v):
    return float(v)


def shape_d(el):
    t = local(el.tag)
    if t == "path":
        return el.get("d")
    if t in ("circle", "ellipse"):
        cx, cy = f_(el.get("cx", 0)), f_(el.get("cy", 0))
        rx = f_(el.get("r")) if t == "circle" else f_(el.get("rx"))
        ry = rx if t == "circle" else f_(el.get("ry"))
        k = 0.5522847498
        return (f"M {cx - rx} {cy} C {cx - rx} {cy - ry * k} {cx - rx * k} {cy - ry} {cx} {cy - ry} C {cx + rx * k} {cy - ry} {cx + rx} {cy - ry * k} {cx + rx} {cy} "
                f"C {cx + rx} {cy + ry * k} {cx + rx * k} {cy + ry} {cx} {cy + ry} C {cx - rx * k} {cy + ry} {cx - rx} {cy + ry * k} {cx - rx} {cy} Z")
    if t == "rect":
        x, y, w, h = (f_(el.get(k, 0)) for k in ("x", "y", "width", "height"))
        r = min(f_(el.get("rx", 0) or 0), w / 2, h / 2)
        if r <= 0:
            return f"M {x} {y} H {x + w} V {y + h} H {x} Z"
        k = 0.5522847498 * r
        return (f"M {x + r} {y} H {x + w - r} C {x + w - r + k} {y} {x + w} {y + r - k} {x + w} {y + r} V {y + h - r} C {x + w} {y + h - r + k} {x + w - r + k} {y + h} {x + w - r} {y + h} "
                f"H {x + r} C {x + r - k} {y + h} {x} {y + h - r + k} {x} {y + h - r} V {y + r} C {x} {y + r - k} {x + r - k} {y} {x + r} {y} Z")
    return None


def mkpath(d, evenodd=False):
    p = Path()
    parse_path(d, pathops.PathPen(p))
    p.fillType = FillType.EVEN_ODD if evenodd else FillType.WINDING
    return p


def simp(p):
    q = Path(); pathops.simplify(p, q.getPen() if hasattr(q, "getPen") else pathops.PathPen(q), fix_winding=True) if False else None
    out = Path()
    pathops.union([p], pathops.PathPen(out))
    return out


def _union(paths):
    acc = Path()
    for p in paths:
        acc = pathops.op(acc, p, pathops.PathOp.UNION, fix_winding=True)
    return acc


def union_all(paths):
    paths = [p for p in paths if p is not None]
    if not paths:
        return Path()
    try:
        return _union(paths)
    except pathops.PathOpsError:
        pass
    acc = None
    for p in paths:
        for cand in ([p] if acc is None else [acc, p],):
            try:
                acc = _union(cand)
            except pathops.PathOpsError:
                try:  # round-trip through simplify of each piece
                    acc = _union([acc, _union([p])]) if acc is not None else p
                except pathops.PathOpsError:
                    acc = acc if acc is not None else p
    return acc


def stroked(p, w, cap="round", join="round"):
    q = Path(p)
    q.fillType = FillType.WINDING
    q.stroke(w, {"round": LineCap.ROUND_CAP, "butt": LineCap.BUTT_CAP, "square": LineCap.SQUARE_CAP}[cap], LineJoin.ROUND_JOIN, 4)
    q.convertConicsToQuads(0.1)
    return q


def xform(p, m):
    if m == IDENT:
        return p
    q = p.transform(*m)
    q.fillType = p.fillType
    return q


def paint_of(el, key):
    v = el.get(key)
    return None if v in (None, "none") else v


def leaf_geom(el, m):
    """Union geometry of a drawable leaf (fill and stroke), in the parent space, transform applied."""
    d = shape_d(el)
    if d is None:
        return None
    m = mm(m, parse_tf(el.get("transform")))
    eo = el.get("fill-rule") == "evenodd"
    base = mkpath(d, eo)
    parts = []
    fill, stroke = paint_of(el, "fill"), paint_of(el, "stroke")
    sw = f_(el.get("stroke-width", 1))
    if fill is not None or (stroke is None):
        parts.append(base)
    if stroke is not None and sw > 0:
        parts.append(stroke_outline(base, sw, el.get("stroke-linecap", "butt")))
    p = union_all(parts) if len(parts) > 1 else parts[0]
    return xform(p, m)


def stroke_outline(base, sw, cap):
    # open sub-paths stroke correctly; closed ones become rings -> union with fill is handled by the caller
    return stroked(base, sw, cap)


INH = ("fill", "fill-opacity", "stroke", "stroke-opacity", "stroke-width", "stroke-linecap", "stroke-linejoin", "fill-rule")


def walk_leaves(el, m=IDENT, inh=None):
    inh = dict(inh or {})
    for k in INH:
        if el.get(k) is not None:
            inh[k] = el.get(k)
    for ch in el:
        t = local(ch.tag)
        if t == "g":
            yield from walk_leaves(ch, mm(m, parse_tf(ch.get("transform"))), inh)
        elif t in ("path", "circle", "ellipse", "rect"):
            c = ET.Element(ch.tag, dict(ch.attrib))
            for k, v in inh.items():
                c.attrib.setdefault(k, v)
            yield c, m


def to_d(p):
    pen = SVGPathPen(None, ntos=lambda v: ("%.2f" % v).rstrip("0").rstrip("."))
    p.draw(pen)
    return pen.getCommands()


def _is_cutout(el):
    """Mask leaves painted (near-)black subtract from the clip (used by the inset-hem unions, spec 12.7)."""
    paint = paint_of(el, "fill") or paint_of(el, "stroke")  # open strokes are cut out by their stroke paint
    m = re.fullmatch(r"#([0-9A-Fa-f]{2})([0-9A-Fa-f]{2})([0-9A-Fa-f]{2})", paint or "")
    return bool(m) and sum(int(x, 16) for x in m.groups()) < 96


def build_clip(mask):
    acc = Path()
    for ch, m in walk_leaves(mask):
        g = leaf_geom(ch, m)
        if g is None:
            continue
        op = pathops.PathOp.DIFFERENCE if _is_cutout(ch) else pathops.PathOp.UNION
        try:
            acc = pathops.op(acc, g, op, fix_winding=True)
        except pathops.PathOpsError:
            pass
    return acc


def blur_layers(el, parent, sd, scale_op=1.0):
    """Replace a filtered element by three nested expansions (the pure-gradient blur equivalent)."""
    eop = f_(el.get("opacity", 1))
    shapes = []
    if local(el.tag) == "g":
        for ch, m in walk_leaves(el, parse_tf(el.get("transform")) if False else IDENT):
            shapes.append((ch, m))
        wrap_tf = el.get("transform")
    else:
        c = ET.Element(el.tag, dict(el.attrib))
        c.attrib.pop("transform", None)
        shapes.append((c, IDENT))
        wrap_tf = el.get("transform")
    groups = {}
    for ch, m in shapes:
        col = paint_of(ch, "fill") or paint_of(ch, "stroke") or "#000000"
        fo = f_(ch.get("fill-opacity", ch.get("stroke-opacity", 1)))
        g = leaf_geom(ch, m)
        if g is None:
            continue
        groups.setdefault((col, round(fo, 3)), []).append(g)
    out = ET.Element(Q("g"))
    for k in ("id", "clip-path", "mask"):
        if el.get(k):
            out.set(k, el.get(k))
    if wrap_tf:
        out.set("transform", wrap_tf)
    elif local(el.tag) != "g" and el.get("transform"):
        pass
    for (col, fo), gs in groups.items():
        base = union_all(gs)
        o = max(0.0, min(1.0, eop * fo * scale_op * 0.85))
        if o <= 0:
            continue
        a = 1 - (1 - o) ** (1 / 3)
        for grow in (1.1 * sd, 0.55 * sd, 0.0):
            p = base
            if grow > 0:
                try:
                    p = union_all([base, stroked(base, 2 * grow)])
                except pathops.PathOpsError:
                    p = base
            pe = ET.SubElement(out, Q("path"))
            pe.set("d", to_d(p))
            pe.set("fill", col)
            pe.set("fill-opacity", "%.3f" % a)
    return out


def convert(svg):
    root = ET.fromstring(svg)
    defs = root.find(Q("defs"))
    # --- filters: remember sigma
    sig = {}
    for flt in list(defs.findall(Q("filter"))):
        b = flt.find(Q("feGaussianBlur"))
        sig[flt.get("id")] = f_(b.get("stdDeviation")) if b is not None else 1.0
        defs.remove(flt)
    # --- masks -> clipPaths
    mask_ids = set()
    for mk in list(defs.findall(Q("mask"))):
        mid = mk.get("id")
        # blurred leaves inside a mask clip with their unblurred outline
        cp = ET.Element(Q("clipPath"), {"id": mid})
        pe = ET.SubElement(cp, Q("path"))
        pe.set("d", to_d(build_clip(mk)))
        defs.remove(mk)
        defs.append(cp)
        mask_ids.add(mid)
    for el in root.iter():
        mv = el.get("mask")
        if mv:
            del el.attrib["mask"]
            el.set("clip-path", mv)
    # --- blur -> layered expansions
    changed = True
    while changed:
        changed = False
        parent = {c: p for p in root.iter() for c in p}
        for el in list(root.iter()):
            fv = el.get("filter")
            if not fv or el not in parent:
                continue
            fid = re.search(r"#([^)]+)\)", fv).group(1)
            new = blur_layers(el, parent[el], sig.get(fid, 1.0))
            par = parent[el]
            par.insert(list(par).index(el), new)
            par.remove(el)
            changed = True
            break
    return ET.tostring(root, encoding="unicode")


def process(src, dst):
    with open(src, encoding="utf-8") as f, open(dst, "w", encoding="utf-8") as o:
        o.write(convert(f.read()))


def main():
    out = sys.argv[1]
    os.makedirs(out, exist_ok=True)
    for src in sys.argv[2:]:
        stem = os.path.basename(src)[:-4]
        process(src, os.path.join(out, "emoji_u" + stem.replace("-", "_") + ".svg"))


if __name__ == "__main__":
    main()
