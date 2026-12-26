"""Sillymoji COLRv1 pre-processor (Spec 29.2): rewrites the parts of a master SVG that `picosvg` / `COLRv1` cannot express.

* `<mask>`: a union of white shapes minus the near-black ones, so it becomes a `<clipPath>` holding ONE compound path (Spec 12.1).
* `<mask>` with a gradient (a fade): split off and composited with its mask, see `split_fades`.
* `feGaussianBlur`: a radial gradient or traced levels, see blur.py.
* `objectBoundingBox` gradients: pinned to user space, see `pin_gradients`.
"""
import copy, math, re
import xml.etree.ElementTree as ET
import pathops
from pathops import Path, LineCap, LineJoin, FillType
from fontTools.svgLib.path import parse_path
from fontTools.pens.svgPathPen import SVGPathPen

import blur

NS = "http://www.w3.org/2000/svg"
ET.register_namespace("", NS)
Q = lambda t: "{%s}%s" % (NS, t)
IDENT = (1, 0, 0, 1, 0, 0)
WIDE_BLUR = 2.5  # px at 128; from here on the bands are wide enough to see one by one
STEP, STEP_WIDE = 4.5, 2  # L* between neighbouring bands; every step less costs the extended font thousands of glyphs
MAX_STEPS = 12
CONTRAST = 50  # L* between a blurred paint and what it lies on, on the high side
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
    if evenodd:  # printing a path drops its fill rule, so turn the holes around
        p.fillType = FillType.EVEN_ODD
        p.simplify(fix_winding=True)
        # Skia misjudges a hole that touches the edge in a point
        parts = list(p.contours)
        holes = [sum(blur.nested_in(a, b) for b in parts if b is not a) % 2 == 1 for a in parts]
        if any(holes):
            p = Path()
            for part, hole in zip(parts, holes):
                if part.clockwise == hole:
                    part.reverse()
                part.draw(pathops.PathPen(p))
    p.fillType = FillType.WINDING
    return p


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
            for leaf, tf in walk_leaves(ch, mm(m, parse_tf(ch.get("transform"))), inh):
                if ch.get("opacity"):
                    leaf.set("opacity", str(f_(leaf.get("opacity", 1)) * f_(ch.get("opacity"))))
                yield leaf, tf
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


def n_(v):
    return ("%.3f" % v).rstrip("0").rstrip(".")


def steps(opacity, sigma):
    """How many levels a blur needs: as many as keep the shades STEP apart, but no more than give each band about 0.7 px at 128 px."""
    def count(peak):
        span = opacity * peak * CONTRAST
        return max(3, min(MAX_STEPS, math.ceil(span / (STEP if sigma < WIDE_BLUR else STEP_WIDE)), math.ceil(sigma * (5 if span > 30 else 3.5))))
    return count


def radial_glow(path, sd, col, opacity, defs):
    """One gradient-filled ellipse for a blurred ellipse, or None if the shape is something else."""
    if col.startswith("url"):
        return None
    shape = blur.ellipse_of(path)
    fit = shape and blur.radial(*(round(v, 3) for v in shape[2:4]), sd, max(0.05, min(0.15, STEP_WIDE / (opacity * CONTRAST))))
    if not fit:
        return None
    cx, cy, _, _, angle = shape
    a, b, stops = fit
    gid = "blur-%d" % len(defs)
    ca, sa = math.cos(angle), math.sin(angle)
    g = ET.SubElement(defs, Q("radialGradient"), {
        "id": gid, "gradientUnits": "userSpaceOnUse", "cx": "0", "cy": "0", "r": n_(a),
        "gradientTransform": "matrix(%s)" % " ".join("%.6f" % v for v in (ca, sa, -sa * b / a, ca * b / a, cx, cy))})
    for at, share in stops:
        ET.SubElement(g, Q("stop"), {"offset": n_(at), "stop-color": col, "stop-opacity": n_(opacity * share)})
    outline = mkpath(shape_d(ET.Element(Q("ellipse"), {"rx": str(a), "ry": str(b)})))
    return ET.Element(Q("path"), {"d": to_d(xform(outline, (ca, sa, -sa, ca, cx, cy))), "fill": "url(#%s)" % gid})


def stack(out, col, o, layers):
    below = 0.0
    for d, share in layers:
        a = 1 - (1 - o * share) / (1 - below) if below < 1 else 0
        below = o * share
        ET.SubElement(out, Q("path"), {"d": d, "fill": col, "fill-opacity": "%.3f" % a})


def same(a, b):
    return abs(a.area - b.area) < 0.01 and all(abs(x - y) < 0.01 for x, y in zip(a.bounds, b.bounds))


def fade_layers(el, cuts, group_opacity):
    """A flat leaf under a soft-edged mask, or None if it is something else."""
    col = paint_of(el, "stroke") or paint_of(el, "fill")
    if shape_d(el) is None or not col or not col.startswith("#") or (paint_of(el, "stroke") and paint_of(el, "fill") not in (None, col)):
        return None
    o = f_(el.get("opacity", 1)) * f_(el.get("stroke-opacity" if paint_of(el, "stroke") else "fill-opacity", 1))
    base = leaf_geom(el, IDENT)
    cuts = [(p, s) for p, s in cuts if near(base, p, s)]
    if not cuts:
        return el
    layers = []
    for d, share in blur.fade(base.bounds, cuts, steps(o * group_opacity, min(s for _, s in cuts))):
        try:
            part = to_d(pathops.op(mkpath(d), base, pathops.PathOp.INTERSECTION, fix_winding=True))
        except pathops.PathOpsError:
            return None
        if part:
            layers.append((part, share))
    out = ET.Element(Q("g"))
    stack(out, col, o, layers)
    return out


def soft_cuts(mask, sig):
    """[(path, sigma)] of the blurred near-black groups of a mask."""
    out = []
    for g in mask:
        ref = re.search(r"#([^)]+)\)", g.get("filter") or "")
        if ref:
            leaves = list(walk_leaves(g, parse_tf(g.get("transform")))) if local(g.tag) == "g" else [(g, IDENT)]
            if all(_is_cutout(leaf) for leaf, _ in leaves):
                out.append((union_all([leaf_geom(leaf, m) for leaf, m in leaves]), sig.get(ref.group(1), 1.0), g))
    return out


def near(path, cut, sd):
    a, b = path.bounds, cut.bounds
    return a[0] - 3 * sd < b[2] and b[0] < a[2] + 3 * sd and a[1] - 3 * sd < b[3] and b[1] < a[3] + 3 * sd


def blur_layers(el, sd, defs, region, cuts=()):
    """Replace a filtered element by flat layers whose alphas compose to the blurred shape (see blur.py)."""
    eop = f_(el.get("opacity", 1))
    if local(el.tag) == "g":
        shapes = list(walk_leaves(el))
    else:
        c = ET.Element(el.tag, dict(el.attrib))
        for k in ("transform", "opacity"):
            c.attrib.pop(k, None)
        shapes = [(c, IDENT)]
    groups = {}
    for ch, m in shapes:
        col = paint_of(ch, "fill") or paint_of(ch, "stroke") or "#000000"
        fo = f_(ch.get("fill-opacity", ch.get("stroke-opacity", 1))) * f_(ch.get("opacity", 1))
        g = leaf_geom(ch, m)
        if g is not None:
            groups.setdefault((col, round(fo, 3)), []).append(g)
    out = ET.Element(Q("g"))
    for k in ("id", "clip-path", "mask", "transform"):
        if el.get(k):
            out.set(k, el.get(k))
    for (col, fo), gs in groups.items():
        o = max(0.0, min(1.0, eop * fo))
        if o <= 0:
            continue
        base = union_all(gs)
        local_cuts = [(p, s) for p, s in cuts if near(base, p, sd + s)]
        glow = None if local_cuts else radial_glow(base, sd, col, o, defs)
        if glow is not None:
            out.append(glow)
            continue
        stack(out, col, o, blur.bands(base, sd, steps(o, sd), region, local_cuts))
    return out


def pin_gradients(root, defs):
    """nanoemoji measures an objectBoundingBox gradient on the shape left after clipping, which moves and squeezes it. Resolve such
    gradients against the drawn shape instead."""
    boxed = {g.get("id"): g for g in defs.iter() if local(g.tag) in ("linearGradient", "radialGradient") and g.get("gradientUnits", "objectBoundingBox") == "objectBoundingBox"}
    made = {}

    def visit(el, inherited):
        paints = {k: el.get(k) or inherited.get(k) for k in ("fill", "stroke")}
        if local(el.tag) in ("path", "circle", "ellipse", "rect"):
            for k, v in paints.items():
                ref = re.fullmatch(r"url\(#([^)]+)\)", v or "")
                if not ref or ref.group(1) not in boxed:
                    continue
                x0, y0, x1, y1 = mkpath(shape_d(el)).bounds
                w, h = x1 - x0, y1 - y0
                if w <= 0 or h <= 0:
                    continue
                key = (ref.group(1), n_(x0), n_(y0), n_(w), n_(h))
                if key not in made:
                    made[key] = "pin-%d" % len(made)
                    defs.append(pinned(boxed[ref.group(1)], made[key], x0, y0, w, h))
                el.set(k, "url(#%s)" % made[key])
        for ch in el:
            if local(ch.tag) not in ("linearGradient", "radialGradient", "filter"):
                visit(ch, paints)

    visit(root, {})


def pinned(grad, gid, x0, y0, w, h):
    if grad.get("gradientTransform") or any(k.endswith("href") for k in grad.attrib):
        raise ValueError("unsupported objectBoundingBox gradient " + grad.get("id"))
    frac = lambda k, default: f_(v[:-1]) / 100 if (v := grad.get(k, default)).endswith("%") else f_(v)
    g = ET.Element(grad.tag, dict(grad.attrib))
    g.set("id", gid)
    g.set("gradientUnits", "userSpaceOnUse")
    if local(grad.tag) == "radialGradient":
        cx, cy, r = (frac(k, "50%") for k in ("cx", "cy", "r"))
        fx, fy = frac("fx", str(cx)), frac("fy", str(cy))
        g.set("cx", n_(x0 + cx * w))
        g.set("fx", n_(x0 + fx * w))
        g.set("r", n_(r * w))
        if abs(w - h) < 1e-3:
            g.set("cy", n_(y0 + cy * h))
            g.set("fy", n_(y0 + fy * h))
        else:
            g.set("cy", n_(cy * w))
            g.set("fy", n_(fy * w))
            g.set("gradientTransform", "matrix(1 0 0 %.6f 0 %s)" % (h / w, n_(y0)))
    else:
        x1, y1, x2, y2 = (frac(k, d) for k, d in (("x1", "0%"), ("y1", "0%"), ("x2", "100%"), ("y2", "0%")))
        dx, dy = (x2 - x1) * w, (y2 - y1) * h
        if x1 != x2 and y1 != y2 and abs(w - h) >= 1e-3:
            # stretching the box also tilts the lines of equal colour: keep their direction and project the end point onto their normal
            nx, ny = (x2 - x1) / w, (y2 - y1) / h
            k = (dx * nx + dy * ny) / (nx * nx + ny * ny)
            dx, dy = nx * k, ny * k
        g.set("x1", n_(x0 + x1 * w))
        g.set("y1", n_(y0 + y1 * h))
        g.set("x2", n_(x0 + x1 * w + dx))
        g.set("y2", n_(y0 + y1 * h + dy))
    g.extend(ET.Element(st.tag, dict(st.attrib)) for st in grad)
    return g


def is_fade(mask):
    return any((el.get(k) or "").startswith("url") for el in mask.iter() for k in ("fill", "stroke"))


def split_fades(root, defs):
    """COLRv1 fades a group by compositing it into another one (PaintComposite, SRC_IN). picosvg has no such thing, so every element with
    a gradient mask or a blurred see-through gradient leaves a marker behind and is compiled apart, like its mask."""
    fades = {}
    masks = {m.get("id"): m for m in defs.findall(Q("mask")) if is_fade(m)}
    paints = {ref for m in masks.values() for el in m.iter() for k in ("fill", "stroke") for ref in re.findall(r"#([^)]+)\)", el.get(k) or "")}
    if any(g.get("id") in paints and st.get("stop-color", "").upper() != "#FFFFFF" for g in defs for st in g if local(g.tag).endswith("Gradient")):
        raise ValueError("a gradient mask must fade by the opacity of white")  # compositing reads the alpha, not the luminance
    clear = {g.get("id") for g in defs if any(st.get("stop-opacity", "1") not in ("1", "1.0", "100%") for st in g)}
    parent = {c: p for p in root.iter() for c in p}
    for el in list(root.iter()):
        tf = {"transform": el.get("transform")} if el.get("transform") else {}
        ref = re.search(r"#([^)]+)\)", el.get("mask") or "")
        paint = re.search(r"#([^)]+)\)", el.get("fill") or "")
        if ref and ref.group(1) in masks:
            art = copy.deepcopy(el)
            del art.attrib["mask"]
            body = ET.Element(Q("g"), tf)
            body.extend(copy.deepcopy(list(masks[ref.group(1)])))
        elif el.get("filter") and shape_d(el) and paint and paint.group(1) in clear:
            # stacked levels would add up the gradient's own transparency, so the blurred shape masks an even one
            art = ET.Element(Q("rect"), {"x": "0", "y": "0", "width": "128", "height": "128", "fill": el.get("fill"), **tf})
            body = copy.deepcopy(el)
            body.set("fill", "#FFFFFF")
        else:
            continue
        chain = []
        up = parent[el]
        while up is not root:
            if up is defs:
                raise ValueError("fade inside <defs>")
            chain.append(up)
            up = parent[up]
        marker = "#01FE%02X" % len(fades)
        fades[marker] = []
        for leaf, attrs in ((art, ("transform", "clip-path", *INH)), (body, ("transform",))):
            doc = ET.Element(root.tag, dict(root.attrib))
            doc.append(copy.deepcopy(defs))
            at = doc
            for g in reversed(chain):
                at = ET.SubElement(at, g.tag, {k: v for k, v in g.attrib.items() if k in attrs})
            at.append(leaf)
            fades[marker].append(doc)
        spot = ET.Element(Q("rect"), {"x": "0", "y": "0", "width": "128", "height": "128", "fill": marker})
        owner = parent[el]
        owner.insert(list(owner).index(el), spot)
        owner.remove(el)
    return fades


def flatten(root):
    """Masks become clips and blurs become layers, in place."""
    defs = root.find(Q("defs"))
    for el in root.iter(Q("path")):
        if el.get("fill-rule") == "evenodd" and not paint_of(el, "stroke"):  # nanoemoji ignores the rule
            del el.attrib["fill-rule"]
            el.set("d", to_d(mkpath(el.get("d"), True)))
    sig, region = {}, {}
    for flt in list(defs.findall(Q("filter"))):
        b = flt.find(Q("feGaussianBlur"))
        x, y, w, h = (f_(flt.get(k, d)) for k, d in (("x", 0), ("y", 0), ("width", 128), ("height", 128)))
        sig[flt.get("id")] = f_(b.get("stdDeviation")) if b is not None else 1.0
        region[flt.get("id")] = (x, y, x + w, y + h)
        defs.remove(flt)
    cuts = {}
    for mk in list(defs.findall(Q("mask"))):
        mid = mk.get("id")
        soft = soft_cuts(mk, sig)
        cp = ET.Element(Q("clipPath"), {"id": mid})
        ET.SubElement(cp, Q("path")).set("d", to_d(build_clip(mk)))
        defs.remove(mk)
        defs.append(cp)
        if soft:
            for _, _, g in soft:
                mk.remove(g)
            whole = build_clip(mk)
            cuts[mid] = [(p, s) for p, s, _ in soft], whole
            cp = ET.Element(Q("clipPath"), {"id": mid + "-open"})
            ET.SubElement(cp, Q("path")).set("d", to_d(whole))
            defs.append(cp)
    for el in root.iter():
        if el.get("mask"):
            el.set("clip-path", el.attrib.pop("mask"))

    def visit(par):
        mid = re.sub(r"^url\(#|\)$", "", par.get("clip-path") or "")
        faded = [None if el.get("filter") else fade_layers(el, cuts[mid][0], f_(par.get("opacity", 1))) for el in par] if mid in cuts else []
        # a soft-edged mask folds into the levels of a blur and turns a flat leaf into levels; around anything else it cuts at its unblurred outline
        fold = mid in cuts and all(f is not None or el.get("filter") and not el.get("transform") for f, el in zip(faded, par))
        if fold:
            leaves = [leaf_geom(el, IDENT) for el in par if not el.get("filter")]
            if len(leaves) == len(par) and same(union_all(leaves), cuts[mid][1]):
                del par.attrib["clip-path"]  # cutting twice along the very same outline makes Skia lose parts
            else:
                par.set("clip-path", "url(#%s-open)" % mid)
            for i, f in enumerate(faded):
                if f is not None:
                    par[i] = f
        for i, el in enumerate(list(par)):
            fv = el.get("filter")
            if el is defs:
                continue
            if fv:
                fid = re.search(r"#([^)]+)\)", fv).group(1)
                if sig.get(fid, 1.0) <= 0:  # invalid, so renderers skip the filter
                    del el.attrib["filter"]
                    visit(el)
                    continue
                par[i] = blur_layers(el, sig.get(fid, 1.0), defs, region.get(fid), cuts[mid][0] if fold else ())
            else:
                visit(el)

    visit(root)
    return ET.tostring(root, encoding="unicode")


def convert(svg):
    """The font-safe SVG, and for each marker colour in it the SVGs of the faded artwork and of its mask."""
    root = ET.fromstring(svg)
    defs = root.find(Q("defs"))
    if defs is None:
        defs = ET.Element(Q("defs"))
        root.insert(0, defs)
    pin_gradients(root, defs)
    fades = split_fades(root, defs)
    return flatten(root), {marker: [flatten(doc) for doc in docs] for marker, docs in fades.items()}
