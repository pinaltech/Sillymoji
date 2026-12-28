"""Parametric Sillymoji hand library (lane B).

A pose is a list of skin groups (Parts + seam polylines, in a shared local frame) plus optional
under/over decorations.  `build_pose` fits the composition into the 106x110 keyline, shades every
group with Shader 1 for its Fitzpatrick tone and returns a Doc.  Hands are drawn thumb-on-viewer-left
for palm views; `mirror` flips geometry only (lighting stays locked at 315 deg).
"""
import math
from kit_lane_B import *


class Group:
    """share: groups with the same share key are ONE continuous skin body split only for draw order (e.g. the heel of
    a fist and the thumb pad drawn over the finger rolls): they get one shared gradient box.
    shadow_on: optional tags of the groups this group's contact shadow may fall on (default: every group beneath)."""
    def __init__(self, parts, seams=(), slot=0, tag="h", shadow=True, share=None, shadow_on=None, **skin):
        self.share, self.shadow_on = share, shadow_on
        parts = list(parts)
        # Extended fingers are drawn BEFORE the palm so the palm's top edge covers their rounded base caps: the fingers then
        # grow out of the palm seamlessly instead of lying on top of it with visible bumps and contact-shadow arcs.
        if any(p.kind == "blob" and p.name == "palm" for p in parts):
            ext = [p for p in parts if getattr(p, "ext", False)]
            parts = ext + [p for p in parts if not getattr(p, "ext", False)]
        self.parts, self.seams, self.slot, self.tag, self.shadow = parts, list(seams), slot, tag, shadow
        self.skin = skin   # extra render_skin kwargs (bounce_k, shadow_k, ...)


class Pose:
    def __init__(self, groups, under=None, over=None, rot=0.0, mirror=False, box=(10, 10, 116, 117), maxsc=1.3,
                 desc="", center=(63, 63.5), sc=None, extra_bbox=None, before=None):
        self.groups, self.under, self.over = list(groups), under, over
        self.rot, self.mirror, self.box, self.maxsc, self.desc, self.center, self.sc = rot, mirror, box, maxsc, desc, center, sc
        self.before = before   # (group index, fn): a prop drawn between two groups, in front of the palm and behind the digits
        self.extra_bbox = extra_bbox  # extra local points (x,y) that must stay inside the box (decorations)


def all_parts(pose):
    ps = []
    for g in pose.groups:
        ps += g.parts
    if pose.extra_bbox:
        ps += [ell(x, y, 2.6, 2.6) for x, y in pose.extra_bbox]
    return ps


def _inside(pt, poly):
    x, y = pt
    c = False
    for (x0, y0), (x1, y1) in zip(poly, poly[1:] + poly[:1]):
        if (y0 > y) != (y1 > y) and x < x0 + (y - y0) * (x1 - x0) / (y1 - y0):
            c = not c
    return c


def _outline(p, n=10):
    """Dense polygon of a blob, following the same Catmull-Rom curve cr_d() draws."""
    P, k, out = p.pts, len(p.pts), []
    for i in range(k):
        p0, p1, p2, p3 = P[i - 1], P[i], P[(i + 1) % k], P[(i + 2) % k]
        c1 = [p1[j] + (p2[j] - p0[j]) / 6 * p.tension for j in (0, 1)]
        c2 = [p2[j] - (p3[j] - p1[j]) / 6 * p.tension for j in (0, 1)]
        for s in range(n):
            t = s / n
            out.append(tuple((1 - t) ** 3 * p1[j] + 3 * (1 - t) ** 2 * t * c1[j] + 3 * (1 - t) * t * t * c2[j] + t ** 3 * p2[j] for j in (0, 1)))
    return out


def _root_poke(p, contour):
    """How far the back half of a digit's round root cap sticks out of the palm (0 = hidden)."""
    (x, y, r), (x1, y1, _) = p.pts[0], p.pts[1]
    a = math.atan2(y - y1, x - x1)
    worst = 0.0
    for k in range(-8, 9):
        q = (x + r * math.cos(a + k * math.pi / 16), y + r * math.sin(a + k * math.pi / 16))
        if not _inside(q, contour):
            worst = max(worst, min(math.dist(q, c) for c in contour))
    return worst


def audit_pose(pose):
    """Construction audit (spec 15.5 A.1, A.4): returns a list of problems.
    * thenar-disc: an ellipse part drawn after a palm blob in the same group, centred inside the palm.
    * finger-on-palm: a chain drawn after the palm whose root sits inside the palm and whose tip leaves it (an extended
      digit lying on top of the hand; it must be ext() so the palm hides its root).  melt() digits and curled stubs
      shorter than 20 units (15.5 C.10) are lying digits by design and are not flagged.
    * root-knob: the round root of an ext or melted digit sticks out past the palm contour (A.3)."""
    out = []
    for gi, g in enumerate(pose.groups):
        palm = None
        contour = next((_outline(p) for p in g.parts if p.kind == "blob" and p.name == "palm"), None)
        for p in g.parts:
            if p.kind == "blob" and p.name == "palm" and palm is None:
                palm = [(q[0], q[1]) for q in p.pts]
                continue
            if p.kind == "chain" and contour and not getattr(p, "over_ok", False) and (getattr(p, "ext", False) or getattr(p, "melted_root", False)):
                k = _root_poke(p, contour)
                if k > 1.4:
                    out.append(f"group {gi} ({g.tag}): root-knob, the round root of the digit at ({p.pts[0][0]:.0f}, {p.pts[0][1]:.0f}) "
                               f"pokes {k:.1f} past the palm")
            if palm is None or getattr(p, "ext", False) or getattr(p, "melted", False) or getattr(p, "over_ok", False):
                continue
            if p.kind == "ell" and _inside((p.pts[0], p.pts[1]), palm):
                out.append(f"group {gi} ({g.tag}): thenar-disc ellipse at ({p.pts[0]:.0f}, {p.pts[1]:.0f}) on the palm")
            if p.kind == "chain" and len(p.pts) >= 2:
                root, tip = p.pts[0][:2], p.pts[-1][:2]
                # curled stubs (spec 15.5 C.10) are short and may poke past the edge; a raised digit is long
                if _inside(root, palm) and not _inside(tip, palm) and math.hypot(tip[0] - root[0], tip[1] - root[1]) > 20:
                    out.append(f"group {gi} ({g.tag}): finger-on-palm chain from ({root[0]:.0f}, {root[1]:.0f}) to ({tip[0]:.0f}, {tip[1]:.0f}) is not ext")
    return out


def build_pose(stem, title, pose, tones, desc=None):
    """tones: tuple of tone keys per slot ('' yellow, fb..ff)."""
    if getattr(pose, "custom_doc", None):
        return pose.custom_doc(stem, title, tones, desc or pose.desc)
    probs = audit_pose(pose)
    if probs:
        raise ValueError(f"{stem}: hand construction (spec 15.5): " + "; ".join(probs))
    d = Doc(stem, title, desc or pose.desc)
    pl = fit_place(all_parts(pose), pose.rot, pose.mirror, pose.box, pose.maxsc, pose.center, pose.sc)
    if pose.under:
        d.add(layer("layer-under", *pose.under(d, pl, tones)))
    shapes = [(g, SkinShape(g.parts, pl, g.seams), tones[g.slot % len(tones)]) for g in pose.groups]
    boxes = {}
    for g, sh, tn in shapes:
        if g.share:
            b = boxes.get(g.share, sh.bbox)
            boxes[g.share] = (min(b[0], sh.bbox[0]), min(b[1], sh.bbox[1]), max(b[2], sh.bbox[2]), max(b[3], sh.bbox[3]))
    prev = []
    for i, (g, sh, tn) in enumerate(shapes):
        if pose.before and i == pose.before[0]:
            d.add(layer("layer-prop", *pose.before[1](d, pl, tones)))
        # spec 12.8: no whole-hand drop shadow.  A group's contact shadow is clipped to the groups already drawn beneath it
        # (optionally only those named in shadow_on: a thumb pad must not shade the heel it is part of).
        recv = [p for pg, p in prev if g.shadow_on is None or pg.tag in g.shadow_on]
        smask = d.mask(f"under-{i}", "".join(p.all_els("#FFFFFF") for p in recv)) if (recv and g.shadow) else None
        els = render_skin(d, sh, tn, f"{g.tag}{i}", shadow=bool(smask), shadow_mask=smask, rim=(getattr(pose, "rim", False) and tn in ("fd", "fe", "ff")),
                          bbox=boxes.get(g.share), **g.skin)
        prev.append((g, sh))
        d.add(layer(f"layer-{g.tag}-{i}", *els))
    if pose.over:
        d.add(layer("layer-over", *pose.over(d, pl, tones)))
    return d


# ------------------------------------------------------------------ hand part builders (local frame)
FW = 8.6  # finger radius -> 17.2px fingers at unit scale (spec 16-19px)


def finger(bx, by, length, ang=0.0, r=FW, tip_r=None, joint=None, deep=0.0, **kw):
    """Straight plump finger from knuckle (bx,by) along direction ang (deg from up, + = clockwise).
    deep: how much further the hidden root reaches into the palm."""
    a = math.radians(ang)
    dx, dy = math.sin(a), -math.cos(a)
    bx, by, length = bx - dx * deep, by - dy * deep, length + deep
    tr = tip_r if tip_r else r * 0.96
    L = length - tr
    pts = [(bx, by, r), (bx + dx * L, by + dy * L, tr)]
    if joint:
        pts = [(bx, by, r), (bx + dx * L * 0.5, by + dy * L * 0.5, r * 1.01), pts[1]]
    c = chain(pts, **kw)
    c.ext = True  # extended finger: root is hidden under the palm (see Group)
    return c


def ext(part):
    """Mark a chain as an extended digit whose root is hidden under the palm (drawn before it)."""
    part.ext = True
    return part


def melt(pts, cast=True, sheen=True, split=0.45):
    """A digit lying ON the palm whose root melts into it: the tip half casts a shadow, the root half is drawn after it
    with no shadow/sheen (same skin gradient), so there is no round root cap or shadow arc where it joins the hand."""
    pts = list(pts)
    n = max(1, int(round((len(pts) - 1) * split)))
    root, tip = pts[:n + 1], pts[n:]
    parts = [chain(tip, cast=cast, sheen=sheen), chain(root, cast=False, sheen=False)]
    for p in parts:
        p.melted = True          # lying digit by design (audit_pose skips it)
    parts[1].melted_root = True  # dissolves into the palm: no tubular shading (kit tubular())
    return parts


def web_crease(a, b, floor=2.0, reach=8.0, touch=False):
    """Crease from the fork between two raised neighbours (finger() chains, left then right) down into the palm; it fades out
    because the second line is shorter.  floor: the palm's top edge, where the fork of a wide V ends.  Fingers that touch all
    the way up (touch) have no fork: open_hand() draws the seam between them and this only carries it on."""
    def edge(c, side):
        (x0, y0, r0), (x1, y1, r1) = c.pts[0], c.pts[-1]
        L = math.hypot(x1 - x0, y1 - y0)
        n = (-(y1 - y0) / L * side, (x1 - x0) / L * side)
        return [(x + n[0] * r, y + n[1] * r) for x, y, r in ((x0, y0, r0), (x1, y1, r1))]
    at = lambda e, y: e[0][0] + (e[1][0] - e[0][0]) * (y - e[0][1]) / (e[1][1] - e[0][1])
    left, right = edge(a, 1), edge(b, -1)
    mid = lambda y: ((at(left, y) + at(right, y)) / 2, y)
    y = -18.0
    if touch or at(right, y) - at(left, y) <= 0.4:
        y = floor - 2
    while y < floor and at(right, y) - at(left, y) > 0.4:
        y += 0.5
    end = max(floor, y + 3) + reach
    return [[mid(y - 1.5), mid(e)] for e in (end, (y + end) / 2)]


def finger_tip(bx, by, length, ang=0.0, tip_r=FW * 0.96):
    a = math.radians(ang)
    L = length - tip_r
    return (bx + math.sin(a) * L, by - math.cos(a) * L)


FX = (-25.8, -8.6, 8.6, 25.8)  # index, middle, ring, pinky knuckle x (palm view, thumb on viewer-left)
FBY = (0, -2, 0, 5)


def palm_blob(wide=35.0, top=-8.0, bottom=54.0, name="palm"):
    w = wide
    return blob([(-w + 2, 0), (-w, 16), (-w * 0.9, 34), (-w * 0.6, 47), (-w * 0.22, bottom - 1), (w * 0.22, bottom - 1),
                 (w * 0.6, 47), (w * 0.9, 34), (w, 16), (w - 2, 0), (w * 0.5, top), (0, top - 2), (-w * 0.5, top)], name=name)


def thumb_palm(thumb, left=(-34.4, 0.0, 0.0), right=(34.4, 5.0, 0.0), bottom=54.0, wrist=False, soft_web=0.0, top=-9.0):
    """Palm whose contour carries the thumb (spec 15.5 A.6): the thumb's outer edge runs into the heel of the palm as one
    convex curve and a soft web joins its inner edge to the index, so the thumb's round root never shows as a knob beside
    the wrist.  thumb: the root-first control points of the digit; left/right: outer edges of the index and pinky roots as
    (x, y, lean), so the palm leaves each finger along its own edge instead of stepping out as a shoulder.
    top: the palm's upper edge; below the knuckles (about 2) raised fingers fork where their own edges meet.
    wrist=True runs the palm down into a sleeve instead of closing it with a rounded heel."""
    c = smooth(thumb, 8)

    def edge(i, side, inset):
        (x0, y0, _), (x, y, r), (x1, y1, _) = c[i - 1], c[i], c[i + 1]
        L = math.hypot(x1 - x0, y1 - y0)
        dx, dy = (x1 - x0) / L, (y1 - y0) / L
        return (x + side * dy * (r - inset), y - side * dx * (r - inset)), (dx, dy)

    def bez(p0, p1, p2, p3):
        # sampled evenly: a Catmull-Rom blob through unevenly spaced points bulges at its corners
        n = max(3, round(math.dist(p0, p3) / 4))
        return [tuple((1 - t) ** 3 * a + 3 * (1 - t) ** 2 * t * b + 3 * (1 - t) * t * t * q + t ** 3 * e for a, b, q, e in zip(p0, p1, p2, p3))
                for t in [k / n for k in range(n)]]

    def line(p0, p1):
        return bez(p0, p0, p1, p1)

    def go(p, d, k):
        return (p[0] + d[0] * k, p[1] + d[1] * k)
    lean = [(math.sin(math.radians(e[2])), -math.cos(math.radians(e[2]))) for e in (left, right)]   # up each outer finger
    lf, rt = (left[0] + 0.5, left[1]), (right[0] - 0.5, right[1])
    outer, d = edge(8, 1, 0.3)
    wi = next((i for i in range(6, len(c) - 1) if edge(i, -1, 0)[0][0] < lf[0] - 1.5), len(c) - 3)
    web, dw = edge(wi, -1, 0.5)
    gap = max(math.dist(lf, web), 4)
    if soft_web:
        # fillet between the index edge and the thumb's inner edge; soft_web is its leg length
        det = lean[0][0] * -dw[1] + dw[0] * lean[0][1]
        t = ((web[0] - lf[0]) * -dw[1] + dw[0] * (web[1] - lf[1])) / det
        corner = go(lf, lean[0], t)
        p0, web = go(corner, lean[0], soft_web), go(corner, dw, soft_web)
        pts = (line(lf, p0) if lf[1] < p0[1] - 1 else []) + bez(p0, go(corner, lean[0], 0.3 * soft_web), go(corner, dw, 0.3 * soft_web), web)
    else:
        pts = bez(lf, go(lf, lean[0], -0.6 * gap), go(web, dw, -0.3 * gap), web)
    pts += line(web, c[8][:2]) + line(c[8][:2], outer)
    if wrist:
        cuff_l, cuff_r = (-22.5, 58.0), (22.5, 58.0)
        pts += bez(outer, go(outer, d, -10), (-22.5, 48), cuff_l) + line(cuff_l, (-22.5, 72)) + line((-22.5, 72), (22.5, 72)) + line((22.5, 72), cuff_r)
        pts += bez(cuff_r, (22.5, 46), go(rt, lean[1], -26), rt)
    else:
        heel = (4.0, bottom)
        pts += bez(outer, go(outer, d, -20), (heel[0] - 23, bottom), heel)
        pts += bez(heel, (heel[0] + 24, bottom), go(rt, lean[1], -0.5 * (bottom - rt[1])), rt)
    ridge = [(right[0] * 0.62, top + 1), (0.0, top - 1), (left[0] * 0.55, top)]
    for p, q in zip([rt] + ridge, ridge + [lf]):
        pts += line(p, q)
    return blob(pts, name="palm")


def root_edge(x, y, ang, side, r=FW):
    """Outer edge of a finger root leaning by ang degrees (side -1 = index side, 1 = pinky side)."""
    a = math.radians(ang)
    return (x + side * r * math.cos(a), y + side * r * math.sin(a), ang)


def open_hand(spread=0.0, tips=(50, 58, 52, 42), fingers=(1, 1, 1, 1), thumb=True, gap_seams=True, together=0.0,
              splay_thumb=0.0, palm_wide=35.0, thumb_len=1.0, back=False, wrist=False, angs=None, xoff=(0, 0, 0, 0), fold=True,
              soft_web=0.0):
    """Palm-facing hand, fingers up, thumb on viewer-left.  fingers: 1 extended / 0 omitted."""
    parts, seams = [], []
    xs = [x * (1 - together) + (-17.2 * 1.5 + 17.2 * i) * together + xoff[i] for i, x in enumerate(FX)]
    if angs is None:
        angs = [spread * (i - 1.5) / 1.5 for i in range(4)]
    tops = [None] * 4
    for i in range(4):
        if fingers[i]:
            tops[i] = finger_tip(xs[i], FBY[i], tips[i], angs[i])
    for i in (3, 2, 1, 0):  # right-to-left: left fingers cast their soft shadow onto their right neighbour
        if fingers[i]:
            parts.append(finger(xs[i], FBY[i], tips[i], angs[i], deep=9 - 5 * together, cast=True))
    raised = {i: p for i, p in zip([k for k in (3, 2, 1, 0) if fingers[k]], parts)}
    if gap_seams:
        for i in range(3):
            if fingers[i] and fingers[i + 1]:
                near = spread < 3 and math.hypot(tops[i][0] - tops[i + 1][0], tops[i][1] - tops[i + 1][1]) <= 2 * FW + 2.5
                seams += web_crease(raised[i], raised[i + 1], touch=near)
    if gap_seams and spread < 3:
        for i in range(3):
            if fingers[i] and fingers[i + 1]:
                # spec 15.5 D.15: a seam only where two extended fingers actually touch; web_crease() carries it into the palm
                if math.hypot(tops[i][0] - tops[i + 1][0], tops[i][1] - tops[i + 1][1]) > 2 * FW + 2.5:
                    continue
                xm = (xs[i] + xs[i + 1]) / 2
                top = min(tops[i][1], tops[i + 1][1]) + 14
                seams.append([(xm, top), (xm, 1.0)])
    if thumb:
        t = splay_thumb
        k = thumb_len
        tip = (-50 - t, 8 - 0.4 * t - (k - 1) * 8)
        # one smooth curved digit whose root is hidden under the palm's lower-left edge (the palm forms the thenar mound)
        pts = [(-15, 35, 10.8), (-34 - t * 0.4, 26 - t * 0.3, 10.4), (tip[0], tip[1], 9.2)]
        parts.insert(0, thumb_palm(pts, root_edge(xs[0], FBY[0], angs[0], -1), root_edge(xs[3], FBY[3], angs[3], 1), wrist=wrist, soft_web=soft_web, top=2.0))
        parts.insert(0, ext(chain(smooth(pts), cast=True, sheen=True)))
    else:
        parts.insert(0, palm_blob(palm_wide))
    return parts, seams



# ------------------------------------------------------------------ decorations
MOTION = "#F25782"


def arc_pts(cx, cy, r, a0, a1, n=7):
    return [(cx + r * math.cos(math.radians(a0 + (a1 - a0) * i / (n - 1))),
             cy + r * math.sin(math.radians(a0 + (a1 - a0) * i / (n - 1)))) for i in range(n)]


def motion_lines(lines, width=4.4, color=MOTION, op=0.92):
    """lines: local polylines (>=2 pts): crisp round-capped chromatic strokes (no floating drop shadows, spec 12.8)."""
    def fn(d, pl, tones):
        paths = []
        for ln in lines:
            W = [pl(*p) for p in ln]
            paths.append(poly_d(W) if len(W) == 2 else cr_d(W, closed=False))
        body = "".join(f'<path d="{p}" />' for p in paths)
        w = f(pl.r(width))
        return [f'<g fill="none" stroke="{color}" stroke-opacity="{op}" stroke-width="{w}" stroke-linecap="round">{body}</g>']
    return fn


def compose(*fns):
    fns = [g for g in fns if g]

    def fn(d, pl, tones):
        out = []
        for g in fns:
            out += g(d, pl, tones)
        return out
    return fn


def hem_seam(d, pl, rect, side, tag, ramp):
    """Hem of a sleeve cuff: one seam across the cuff, parallel to the opening the hand comes out of (side: top, bottom,
    left or right of the local rect) and clipped to the cuff that solid() has just drawn."""
    x0, y0, x1, y1 = rect
    k = 0.3 * (y1 - y0 if side in ("top", "bottom") else x1 - x0)
    a, b = {"top": ((x0, y0 + k), (x1, y0 + k)), "bottom": ((x0, y1 - k), (x1, y1 - k)),
            "left": ((x0 + k, y0), (x0 + k, y1)), "right": ((x1 - k, y0), (x1 - k, y1))}[side]
    return (f'<g clip-path="{d.ref("clip-" + tag)}"><path d="{poly_d([pl(*a), pl(*b)])}" fill="none" stroke="{RAMP_SHADOW[ramp]}" '
            f'stroke-opacity="0.42" stroke-width="1.5" /></g>')


def cuff(x0, y0, x1, y1, ramp="blue", r=7.0, tag="cuff", side="top"):
    """Sleeve cuff (local rect) with a hem seam along the edge the hand comes out of (side)."""
    def fn(d, pl, tones):
        pts = rrect_pts(pl, x0, y0, x1, y1, r)
        dd = poly_d(pts, close=True)
        xs, ys = [p[0] for p in pts], [p[1] for p in pts]
        # spec 12.8: no blurred drop shadow under the cuff (it read as a floating halo); the hand's own contact shadow grounds it
        o = solid(d, tag, dd, (min(xs), min(ys), max(xs), max(ys)), ramp, shadow=False)
        return o + [hem_seam(d, pl, (x0, y0, x1, y1), side, tag, ramp)]
    return fn


def wave_marks(local_lines, **kw):
    return motion_lines(local_lines, **kw)


def side_hand(thumb="front", pinky=True, cut=0.0):
    """Edge-on hand pointing up (index side to the viewer, palm facing left): fingers stack as a stepped mitten."""
    c = cut
    parts = [chain([(17, 6, 8.4), (18, -37 + c + 8.4, 8.4)], sheen=False)] if pinky else []
    parts += [chain([(10, 4, 9.2), (11, -50 + c + 9.2, 9.2)], cast=True, sheen=False),
              chain([(2, 3, 9.6), (3, -57 + c + 9.6, 9.6)], cast=True, sheen=False),
              chain([(-6, 4, 9.8), (-6, -51 + c + 9.8, 9.8)], cast=True, sheen=False)]
    parts.append(blob([(-16, 0), (-18, 22), (-14, 44), (-3, 54), (11, 54), (21, 44), (25, 22), (24, 2), (12, -6), (0, -8), (-10, -6)]))
    seams = [[(2.5, -34), (2.5, 2)], [(10.5, -30), (10.5, 2)], [(-1.5, -30), (-1.5, 2)]]
    if thumb == "front":
        parts.append(chain([(-10, 34, 10.6), (-26, 28, 9.8), (-41, 16, 9.0)], cast=True))
    return parts, seams


# ------------------------------------------------------------------ poses: open hands
def pose_open(spread=0.0, rot=0.0, mirror=False, over=None, under=None, extra=None, **kw):
    parts, seams = open_hand(spread=spread, **kw)
    return Pose([Group(parts, seams)], rot=rot, mirror=mirror, over=over, under=under, extra_bbox=extra)


def pose_wave():
    parts, seams = open_hand(spread=6)
    lines = [arc_pts(0, 10, 66, 205, 227, 5), arc_pts(0, 10, 78, 208, 230, 5)]
    return Pose([Group(parts, seams)], rot=16, under=motion_lines(lines, 4.4),
                extra_bbox=[p for ln in lines for p in ln])


def pose_back():
    parts, seams = open_hand(spread=2, fold=False)
    return Pose([Group(parts, seams)], mirror=True)


def pose_splayed():
    parts, seams = open_hand(spread=13, splay_thumb=10)
    return Pose([Group(parts, seams)])


def pose_raised():
    parts, seams = open_hand(spread=0)
    return Pose([Group(parts, seams)])


def pose_vulcan():
    parts, seams = open_hand(angs=[-6, -5, 16, 18.5], xoff=(-0.6, -0.6, 2.2, 1.4), palm_wide=38, splay_thumb=4, gap_seams=True)
    return Pose([Group(parts, seams)])


def side_hand_clear(curl=0.0, thumb_up=True):
    """Edge-on hand pointing up (palm facing local left) with a big, clearly separated thumb on the palm side."""
    parts, seams = side_hand(thumb=None, pinky=True)
    if curl:
        # finger tips fold toward the palm (local -x)
        for p in parts:
            if p.kind == "chain" and len(p.pts) == 2:
                (x0, y0, r0), (x1, y1, r1) = p.pts
                p.pts = [(x0, y0, r0), (x1 + curl * 0.35, (y0 + y1) / 2 - 4, r1), (x1 - curl, y1 + 6, r1 * 0.96)]
    # thumb: plump base mound first, then the thumb itself without a hard contact shadow so the base melts into the palm
    parts.append(ell(-12, 30, 13, 15, 12, cast=False))
    parts.append(chain([(-12, 34, 11.8), (-28, 30, 10.6), (-46, 16, 9.4)], cast=False, sheen=True))
    seams.append([(-8, 16), (-14, 28), (-22, 38)])
    return parts, seams


def flat_hand(back=False, cup=0.0):
    """Open hand with the four fingers held together (palm or back view), thumb relaxed alongside; local fingers-up frame."""
    tips = (47, 54, 50, 41)
    angs = [-1.5 - cup * 0.2, 0, 1.5 + cup * 0.2, 3 + cup * 0.4]
    parts, seams = open_hand(tips=tips, angs=angs, together=1.0, splay_thumb=-8, gap_seams=not back, palm_wide=33.0, wrist=True)
    return parts, seams


def _cuffed(parts, seams, rot, mirror=False, back=False):
    return Pose([Group(parts, seams)], rot=rot, mirror=mirror, over=cuff(-29, 56, 29, 80, tag="cuff"),
                extra_bbox=[(-29, 80), (29, 80)], box=(12, 14, 116, 114))


def pose_rightwards():
    """1faf1: hand reaching to the right, palm toward the viewer, thumb on top (ready to shake)."""
    parts, seams = flat_hand()
    return _cuffed(parts, seams, 90)


def pose_leftwards():
    p = pose_rightwards()
    p.mirror, p.rot = True, -90
    return p


def pose_palm_down():
    """1faf3: hand held out palm down, fingers pointing left, back of the hand up, thumb tucked beneath."""
    parts, seams = flat_hand(back=True)
    return _cuffed(parts, seams, -100, back=True)


def pose_palm_up(cupped=False):
    """1faf4: hand held out palm up and slightly cupped, fingers pointing left, thumb on the far side."""
    if cupped:
        return _cupped_hand()
    parts, seams = flat_hand(cup=6)
    return _cuffed(parts, seams, -76, mirror=True)


def _cupped_hand():
    """Seen from the side and a little above: the wrist and heel are low and the fingertips curl up.
    The palm stays plain: a shaded hollow reads as a dent."""
    palm = blob([(36, -7), (22, -6), (10, -5.4), (-4, -5.2), (-17, -4.6), (-24, 4), (-24, 20), (-12, 27), (6, 28), (22, 22), (36, 17)], name="palm")
    fingers = [ext(chain(smooth([(-6, 14 - 5.5 * k, 8.4 - 0.4 * k), (-31, 15 - 7.5 * k, 7.8 - 0.4 * k), (-48 + 4 * k, 3 - 8.5 * k, 6.8 - 0.3 * k)]),
                         cast=True, sheen=False)) for k in (2, 1, 0)]
    for c in fingers:
        c.over_ok = True   # the far fingers rise behind the palm's upper edge
    thumb = chain(smooth([(24, 2, 9.0), (14, -12, 8.0), (0, -19, 6.8)]), cast=False, sheen=False)

    return Pose([Group([thumb], tag="thumb", share="cup"), Group(fingers + [palm], tag="h", share="cup")], over=cuff_at(42, 5, 90, 17, 9, side="bottom"),
                extra_bbox=[(51, -12), (51, 22)], box=(10, 14, 118, 116))


def cuff_at(cx, cy, ang, hw, hh, ramp="blue", r=6.0, tag="cuff", side="top"):
    """Sleeve cuff centred on (cx, cy), turned by ang degrees; side is the hand's side before turning."""
    def fn(d, pl, tones):
        q = Place(cx, cy, ang)
        pts = [pl(*p) for p in rrect_pts(q, -hw, -hh, hw, hh, r)]
        xs, ys = [p[0] for p in pts], [p[1] for p in pts]
        o = solid(d, tag, poly_d(pts, close=True), (min(xs), min(ys), max(xs), max(ys)), ramp, shadow=False)
        return o + [hem_seam(d, lambda x, y: pl(*q(x, y)), (-hw, -hh, hw, hh), side, tag, ramp)]
    return fn


def pose_push_left(tidy=False):
    """1faf7: the hand turned side-on so it pushes left, not at the viewer. The forearm comes in from the right and the wrist bends
    up: the thumb side is nearest, the palm faces left, and the other fingers step out behind the index."""
    rows = ((-15, -20, -20.5, -33, 7.0), (-8, -12, -11, -44, 7.8), (0, -3, 0, -48, 8.4), (9, 7.5, 12, -42, 8.8))
    if tidy:  # fingertips climb in even steps toward the index
        rows = tuple(r[:3] + (y,) + r[4:] for r, y in zip(rows, (-35, -41, -46, -48)))
    fingers = [ext(chain(smooth([(x0, 6, r), (x1, y1 * 0.55, r), (x2, y1, r * 0.93)]), cast=True))
               for x0, x1, x2, y1, r in rows]
    palm = blob([(-23, 4), (-25, 20), (-23, 36), (-14, 47), (2, 52), (24, 53), (48, 53), (48, 22), (32, 21), (22, 13), (18.5, 0), (12, -6), (0, -8), (-14, -4)], name="palm")
    thumb = melt(smooth([(8, 33, 10.6), (-8, 30, 10.0), (-22, 18, 9.0), (-31, 4, 8.0)]), split=0.42, cast=not tidy)
    lines = [[(-52, -30), (-66, -32)], [(-54, -8), (-72, -8)], [(-52, 14), (-66, 16)]]
    return Pose([Group(fingers + [palm] + thumb)], under=motion_lines(lines, 4.8), over=cuff_at(56, 37.5, 90, 21, 11, side="bottom"),
                extra_bbox=[p for l in lines for p in l] + [(67, 17), (67, 58)], box=(9, 12, 119, 116))


def pose_push_right(tidy=False):
    p = pose_push_left(tidy)
    p.mirror = True
    return p


def curled(x0, x1, y, r, tag, bk=1.0, droop=1.0):
    """One curled finger as its own skin group (spec 15.3): own cylindrical gradient, own contact shadow onto the digit beneath."""
    return Group([chain([(x0, y, r), (x1, y + droop, r * 0.97)], cast=True, sheen=True)], tag=tag, bounce_k=bk, shadow_k=0.9)


def curled_v(x, y0, y1, r, tag, bk=1.0):
    return Group([chain([(x, y0, r), (x, y1, r * 0.97)], cast=True, sheen=True)], tag=tag, bounce_k=bk, shadow_k=0.9)


def _roll(x0, x1, y, r, tilt):
    """One curled finger seen from the palm side of a side-on fist: a short tapered roll from the fingertip tucked under the
    thenar (x0, thinner) to the rounded middle knuckle (x1, fuller), tilted so the four rolls fan instead of stacking."""
    t = math.tan(math.radians(tilt))
    return chain([(x0, y, r * 0.92), (x1, y + (x1 - x0) * t, r * 1.03)], cast=True, sheen=False)


# curled fingers of a side-on fist (thumbs-up frame: knuckles to viewer-right, fingertips tucked under the thenar at left)
SIDE_ROLLS = (("pinky", 44.5, 7.3, -10, 18.5, 6, 1.22), ("ring", 30.5, 8.5, -12, 26.5, 2.5, 1.12),
              ("middle", 15.0, 9.2, -13, 30.5, 0, 1.0), ("index", -0.5, 9.0, -14, 27.5, -3.5, 0.88))


ROLL_TAGS = tuple(t[0] for t in SIDE_ROLLS)


def side_fist_groups(thumb="up", wrist=False):
    """Side-on fist in the thumbs-up frame (spec 15.3 / 15.5 C): a heel mass behind, four curled finger rolls that fan
    and stagger (middle reaches furthest, pinky shortest and lowest, each its own gradient + contact shadow), and ONE
    curvy thumb/thenar body drawn last whose edge hides the tucked fingertips, so no roll ends in a cap on the palm.
    thumb='up' raises the thumb out of that contour (thumbs-up); thumb='fold' lays a short flat thumb over the index."""
    heel = blob([(-20, -5), (6, -7), (22, -3), (29, 12), (28, 34), (22, 49), (7, 56), (-14, 57), (-26, 40)], name="palm")
    gs = [Group([heel], tag="heel", shadow=False, share="fist")]
    for tag, y, r, x0, x1, tilt, bk in SIDE_ROLLS:
        gs.append(Group([_roll(x0, x1, y, r, tilt)], tag=tag, share="fist", shadow_k=0.72))
    if thumb == "up":
        # thumb rises smoothly from a fuller rounded thenar mound with a soft crotch curve (never a sharp corner or plank)
        pad = blob([(-16, 56), (-29, 46), (-34, 28), (-33, 8), (-28, -12), (-23, -30), (-18, -43), (-11, -47), (-4, -42),
                    (-3, -29), (-6, -15), (-8, -5), (-2, 5), (1, 17), (-1, 32), (-6, 46), (-11, 55)])
        gs.append(Group([pad], tag="thumb", shadow_k=0.45, share="fist", shadow_on=ROLL_TAGS))
    else:
        pad = blob([(-18, 56), (-30, 45), (-34, 26), (-33, 6), (-27, -8), (-17, -12), (-9, -6), (-3, 4), (1, 16), (-1, 32),
                    (-6, 45), (-11, 55)], name="palm")
        if wrist:
            pad.pts[:7] = [(-17, 55), (-28, 49), (-40, 45), (-52, 44), (-66, 44), (-66, 6), (-54, 6), (-44, 3), (-35.5, -2), (-27, -7.6), (-16, -14), (-6, -10)]
        th = melt(smooth([(-19, 0, 9.6), (-8, -9.5, 9.6), (5, -11.5, 9.0), (15, -10, 8.2)], 5), split=0.4, sheen=False)
        if wrist:
            # the root reaches back to the wrist with the pad inside it, so no corner shows where their edges meet
            th = melt(smooth([(-33.5, 7.4, 8), (-20.3, -1.7, 9.4), (-8, -9.5, 9.6), (5, -11.5, 9.0), (15, -10, 8.2)], 5), split=0.5, sheen=False)
        gs.append(Group([pad] + th, tag="thumb", shadow_k=0.48, share="fist", shadow_on=ROLL_TAGS))
    return gs


def thumb_up_groups():
    return side_fist_groups("up")


def front_fist_groups():
    """Raised fist (270a), palm side: four short curled fingers under a rounded knuckle row, a short flat thumb across the
    index and middle fingers, and a palm whose sides carry straight on from the outer fingers into the wrist."""
    palm = blob([(-31, -8), (-32.4, 6), (-31.5, 20), (-28, 33), (-23, 44), (-13, 51), (0, 53), (13, 51), (23, 44), (28, 33),
                 (31.5, 20), (32.4, 6), (31, -8), (16, -16), (-16, -16)], tension=0.9, name="palm")
    fingers = [chain([(x, y, 8.6), (x, 6.0 + dy, 8.4)], cast=True, sheen=False)
               for x, y, dy in ((24.0, -12, -1), (8.0, -17, 1), (-8.0, -19, 2), (-24.0, -15, 0))]
    thumb = melt(smooth([(-17, 32, 10.6), (-13, 24, 10.6), (-4, 18.5, 10.0), (9, 16.5, 8.8)]), split=0.36, sheen=False)
    return [Group([palm] + fingers + thumb, stub_seams(list(reversed(fingers)), t0=0.3, t1=0.9), tag="fist", shadow=False)]


def oncoming_groups():
    """Oncoming fist (1f44a): distinctly wider, foreshortened knuckles-forward punch with four broad forward-facing
    knuckle columns and a clear compact thumb tucked tightly underneath."""
    body = blob([(-41, -12), (-43, 6), (-37, 22), (-18, 31), (12, 32), (34, 23), (42, 8), (42, -10), (31, -21), (4, -24), (-24, -23)], name="palm")
    knuckles = []
    for x, y0, y1, r in ((30.5, -11, 7, 9.4), (10.5, -17, 9, 10.2), (-10.0, -19, 10, 10.5), (-30.5, -15, 8, 9.8)):
        knuckles.append(chain([(x, y0, r), (x, y1, r * 0.98)], cast=True, sheen=False))
    seams = stub_seams(list(reversed(knuckles)), stop=11.0, t0=0.35, t1=0.9)
    thumb = melt(smooth([(-27, 21, 10.6), (-14, 24.5, 10.6), (1, 24.5, 10.2), (14, 22.0, 9.6), (23, 18.0, 8.8)], 5), split=0.26, sheen=False)
    return [Group([body] + knuckles, seams, tag="fist", shadow=False, share="oncoming"),
            Group(thumb, [], tag="thumb", shadow=True, shadow_k=0.85, share="oncoming", shadow_on=("fist",))]


# ------------------------------------------------------------------ poses: partial / pointing / closed
def stub(x, y0, depth, r=FW, tilt=0.0):
    """Curled finger folded onto the palm (palm view)."""
    a = math.radians(tilt)
    return chain([(x, y0, r), (x + math.sin(a) * depth, y0 + math.cos(a) * depth, r * 0.97)], cast=True, sheen=False)


def seam_between(a, b, t0=0.35, t1=1.0, stop=None, gap=2.5):
    """Finger-separation groove (spec 15.5 D.15) between two touching, roughly parallel digits a and b (chains):
    it runs down the valley between them from just below the knuckle dip (t0 of a radius past the top centres) to the
    lower centres (t1), and stops at y=stop (above a folded thumb).  Returns None when the digits do not touch."""
    (ax0, ay0, ar0), (ax1, ay1, ar1) = a.pts[0], a.pts[-1]
    (bx0, by0, br0), (bx1, by1, br1) = b.pts[0], b.pts[-1]
    if math.hypot(ax0 - bx0, ay0 - by0) > ar0 + br0 + gap:
        return None
    top = ((ax0 + bx0) / 2, (ay0 + by0) / 2)
    bot = ((ax1 + bx1) / 2, (ay1 + by1) / 2)
    dx, dy = bot[0] - top[0], bot[1] - top[1]
    L = math.hypot(dx, dy) or 1.0
    ux, uy = dx / L, dy / L
    r = (ar0 + br0) / 2
    p0 = (top[0] + ux * r * t0, top[1] + uy * r * t0)
    p1 = (top[0] + dx * t1, top[1] + dy * t1)
    if stop is not None and p1[1] > stop:
        k = (stop - p0[1]) / (p1[1] - p0[1]) if p1[1] != p0[1] else 0
        p1 = (p0[0] + (p1[0] - p0[0]) * k, stop)
    return [p0, p1]


def stub_seams(stubs, stop=None, **kw):
    """Seams between each pair of neighbouring curled stubs (left-to-right order)."""
    out = []
    for a, b in zip(stubs, stubs[1:]):
        sm = seam_between(a, b, stop=stop, **kw)
        if sm:
            out.append(sm)
    return out


def thumb_across(x0=-28, y0=38, x1=10, y1=27, r=10.4, mid=None):
    """Folded thumb lying across the curled fingers: rooted inside the palm edge (x >= -23) so it never pokes out of the
    silhouette as a loose sausage, tapering slightly toward the tip."""
    x0 = max(x0, -20.0)
    m = mid or ((x0 + x1) / 2, (y0 + y1) / 2 + 2)
    return chain([(x0, y0, r + 0.4), (m[0], m[1], r * 0.96), (x1, y1, r * 0.86)], cast=True, sheen=True)


def thumb_fold(tip=(10.0, 26.0)):
    """Thumb folded across the curled fingers (palm view) with its root melted into the thenar side of the palm.
    Always sheen=False (spec 15.5 B.8, D.14) so it stays flat and never develops a bright bulbous highlight."""
    tx, ty = tip
    return melt([(-17, 35, 11.0), (-10, 31, 10.6), (tx - 9, ty + 2.5, 10.0), (tx, ty, 9.2)], split=0.34, sheen=False)


def thenar(x=-20, y=34, rx=11.5, ry=12.0):
    """Plump thumb-base mound that melts the folded thumb into the palm."""
    return ell(x, y, rx, ry, 18)


def raised_palm(left=-29.0, wide=36.0):
    """Palm of a hand with some fingers raised: its edge comes down off the index at x=left without a shoulder, and its top lies
    below the knuckles, so raised neighbours fork where their own edges meet."""
    w = wide
    return blob([(left + 1, 2), (-w, 17), (-w * 0.92, 34), (-w * 0.6, 47), (-w * 0.22, 53), (w * 0.22, 53), (w * 0.6, 47), (w * 0.9, 34), (w, 16),
                 (w - 2, 2), (w * 0.5, 0), (0, 2), (left * 0.5, 2)], name="palm")


def pose_victory():
    # Curled ring & pinky raised slightly above palm edge so knuckles read as distinct domes with a clean valley,
    # drawn right-to-left so ring casts its 315-deg shadow onto pinky (never combined into one blob)
    ring, pinky = stub(16.5, -6.5, 22, 8.5), stub(30, -0.5, 18, 7.6)
    index, middle = finger(-19.5, 0, 58, -11, deep=9, cast=True), finger(0.5, -2, 64, 9, deep=9, cast=True)
    parts = [raised_palm(), pinky, ring, middle, index] + thumb_fold((14, 24))
    return Pose([Group(parts, web_crease(index, middle) + stub_seams([middle_side(8.6), ring, pinky], t0=0.1, t1=0.9))])


def middle_side(x):
    """Stand-in for the raised middle finger beside a curled ring finger, so stub_seams() can draw the crease between them."""
    return chain([(x - 8.6, -6.5, 8.6), (x - 8.6, 15, 8.6)])


def pose_crossed():
    """Crossed fingers (1f91e): the index crosses in front of the middle finger and its root melts into the palm; the tips part
    widely above the crossing, so both fingers stay apart at small sizes."""
    middle = ext(chain([(6, 0, 9.4), (-1, -24, 9.2), (-15, -54, 8.8)], cast=False, sheen=False))
    ring, pinky = stub(15.5, -6.5, 22, 8.5), stub(29.5, -0.5, 18, 7.6)
    index = melt(smooth([(-17, 18, 9.6), (-15, 2, 9.6), (-6, -22, 9.4), (11, -53, 8.9)]), split=0.36, sheen=False)
    for c in index:
        c.over_ok = True
    parts = [middle, palm_blob(36), pinky, ring]
    parts += thumb_fold((14, 24))
    return Pose([Group(parts + index, stub_seams([ring, pinky], t0=0.1, t1=0.9))])


def beside(raised, curled, y0=-9.0, y1=11.0):
    """Crease between a raised finger and the curled neighbour beside it."""
    s = 1 if curled.pts[0][0] > raised.pts[0][0] else -1
    x = curled.pts[0][0] - s * curled.pts[0][2]
    return [[(x, y0), (x, y1)]]


def pose_lovesign():
    tp = [(-15, 35, 10.8), (-35, 30, 10.4), (-51, 21, 9.2)]
    parts = [thumb_palm(tp, root_edge(-25.8, 0, -7, -1), root_edge(25.8, 5, 12, 1), top=0.0)]
    # Distinct domed knuckles drawn right-to-left so middle casts its 315-deg shadow onto ring cleanly
    mid, ring = stub(-8.8, -8.5, 22, 8.3), stub(8.8, -6.5, 22, 8.2)
    index, pinky = finger(-25.8, 0, 56, -7, deep=9), finger(25.8, 5, 48, 12, deep=9)
    parts += [ring, mid, index, pinky]
    parts.insert(0, ext(chain(smooth(tp), cast=True, sheen=True)))
    return Pose([Group(parts, beside(index, mid) + stub_seams([mid, ring], t0=0.1, t1=0.9) + beside(pinky, ring))])


def pose_horns():
    mid, ring = stub(-8.8, -8.5, 22, 8.3), stub(8.8, -6.5, 22, 8.2)
    index, pinky = finger(-25.8, 0, 56, -6, deep=9), finger(25.8, 5, 52, 8, deep=9)
    parts = [raised_palm(-34.0, 35), ring, mid, index, pinky] + thumb_fold((12, 24))
    return Pose([Group(parts, beside(index, mid) + stub_seams([mid, ring], t0=0.1, t1=0.9) + beside(pinky, ring))])


def pose_callme():
    """Call-me hand (1f919): thumb and pinky stretched out, index/middle/ring folded on the palm as tidy stubs."""
    tp = [(-15, 35, 10.8), (-34, 26, 10.6), (-50, 13, 9.6)]
    # right = the pinky's lower edge, so it flows into the side of the palm the same way the thumb's does
    palm = thumb_palm(tp, (-33.0, 1.0, 0.0), (42.3, 1.2, 47.0))
    parts, seams = [palm], []
    # Right-to-left draw order so each curled finger casts its 315-deg shadow onto its right neighbour
    for x, top, ln in ((9.0, -7, 20), (-7.5, -9, 21), (-24.0, -6, 20)):
        parts.append(chain([(x, top, 8.5), (x + 1.0, top + ln, 8.2)], cast=True, sheen=False))
    parts.insert(0, ext(chain([(24, 6, 8.8), (37, -5, 8.5), (49, -17, 8.2)], cast=True, sheen=True)))   # pinky out
    parts.insert(0, ext(chain(smooth(tp), cast=True, sheen=True)))  # thumb out
    return Pose([Group(parts, seams)], rot=22, box=(8, 12, 120, 116))


def pose_ok():
    """OK hand (1f44c): natural anatomical OK gesture — three cleanly separated raised fingers (middle, ring, pinky)
    with open-air gaps down to the knuckles, a realistic rounded palm, an arched index finger curving forward from
    the upper-left knuckle, and a naturally upward-curving thumb whose rounded tip opposes the index fingertip across
    a tight, crisp ~2px separation gap (forming a true round O without fusing the digits)."""
    # Group 0: three cleanly separated raised fingers (2-point chains so tubular sheen is 100% unbroken tip-to-base)
    mid = chain([(3.5, 2, 7.5), (-6.5, -57, 6.8)], cast=True, sheen=True)
    rng = chain([(17.0, 3, 7.3), (24.5, -51, 6.6)], cast=True, sheen=True)
    pnk = chain([(30.5, 10, 6.7), (44.0, -34, 6.1)], cast=True, sheen=True)
    fingers_g = Group([pnk, rng, mid], [], tag="fingers", shadow=False, share="ok")

    # Group 1: realistic curved index finger arching smoothly around with matching tubular 3D sheen
    idx_pts = [(-1.0, 0.0, 7.6), (-14.0, -13.5, 7.3), (-28.5, -9.5, 7.0), (-34.0, -0.5, 6.7), (-32.0, 5.2, 6.5)]
    idx_g = Group([chain(smooth(idx_pts, 4), cast=True, sheen=True)], [], tag="idx",
                  shadow=True, shadow_k=0.58, share="ok", shadow_on=("fingers",))

    # Group 2: smooth rounded palm + upward-curving opposing thumb with matching tubular 3D sheen,
    # leaving a tight, crisp ~2px separation gap between the aligned rounded index fingertip and thumb tip
    palm = blob([(-7.5, 6), (-7.5, 16), (-9.5, 23.5), (-8, 33), (-6.0, 40.9), (3.0, 42.8), (13, 44.8), (25, 43.8), (36, 31), (39, 13), (35, 0),
                 (22, -6), (7, -7), (-5, -3)], name="palm")
    th_pts = [(3.0, 33.5, 8.6), (-12.5, 32.5, 8.4), (-26.5, 27.0, 7.6), (-31.8, 20.5, 6.8)]
    th = ext(chain(smooth(th_pts, 4), cast=True, sheen=True))
    palm_g = Group([palm, th], [], tag="palm", shadow=False, share="ok")

    return Pose([fingers_g, idx_g, palm_g], rot=-3, box=(10, 10, 118, 118))


def pose_ok_loop():
    """OK hand (1f44c): index and thumb bend at their joints toward each other and stop just short of touching, round a clear
    hole; three full-width fingers fan above a compact palm."""
    fingers = [finger(x, y, ln, a, r=8.4, deep=9, cast=True) for x, y, ln, a in ((25.0, 7.0, 54, 22), (13.6, 1.5, 65, 7), (0.5, 0, 68, -9))]
    index = ext(chain(bent([(-4, 11, 8.6), (-23, -12, 8.2), (-43, -8, 7.8), (-49.5, 7.5, 7.2)], 11), cast=True))
    thumb = ext(chain(bent([(6, 36, 11.0), (-20, 38, 9.4), (-45, 26, 7.8)], 13), cast=True))
    index.arch = thumb.arch = True
    palm = blob([(-10, 6), (-6, 1), (12, 2), (28, 2), (34, 13), (31, 30), (22, 45), (8, 50), (-6, 47), (-11, 38), (-10, 22)], name="palm")
    return Pose([Group(fingers + [index, thumb, palm], web_crease(fingers[2], fingers[1]) + web_crease(fingers[1], fingers[0], floor=6.0), tag="ok")])


def pose_pinched():
    """Pinched fingers (1f90c): the hand seen from the thumb side.  The fingers bend at the knuckle and lean back in to meet the
    thumb, so a clear opening stays between thumb and index: a closed bundle reads as an onion."""
    fingers = [ext(chain(bent(pts, 12), cast=True, sheen=False)) for pts in (
        [(24, 28, 8.4), (42, 2, 8.2), (18.5, -40, 6.6)],
        [(21, 24, 9.0), (35, -7, 9.0), (11.5, -47, 7.0)],
        [(17, 20, 9.4), (26, -11, 9.4), (4, -50, 7.4)],
        [(11, 18, 9.8), (15.5, -11, 9.6), (-3.5, -46, 7.6)])]
    for c in fingers:
        c.over_ok = True
    thumb = ext(chain(bent([(-7, 32, 13.4), (-20.5, -2, 11.6), (-14, -40, 8.8)], 13), cast=True, sheen=False))
    thumb.over_ok = True
    palm = blob([(-16, 20), (-8, 10), (6, 8), (21, 14), (28, 24), (28, 35), (23, 44), (19.4, 53), (18, 65), (-15, 65), (-15.4, 57), (-17.4, 48), (-19.8, 39.5), (-21, 31)], name="palm")
    return Pose([Group(fingers + [thumb, palm], tag="hand")], rot=12, over=cuff(-22, 54, 25, 71), extra_bbox=[(-22, 71), (25, 71)], box=(12, 10, 116, 118))


def smooth(pts, n=7):
    """Catmull-Rom resample of (x, y, r) chain points (keeps curved fingers round instead of angular)."""
    out = []
    n = max(n, 7)   # fewer steps show as straight facets on the silhouette at 128px and up
    P = pts
    for i in range(len(P) - 1):
        p0, p1, p2, p3 = P[max(0, i - 1)], P[i], P[i + 1], P[min(len(P) - 1, i + 2)]
        for k in range(n):
            t = k / n
            t2, t3 = t * t, t * t * t
            c = [0.5 * ((2 * p1[j]) + (-p0[j] + p2[j]) * t + (2 * p0[j] - 5 * p1[j] + 4 * p2[j] - p3[j]) * t2 + (-p0[j] + 3 * p1[j] - 3 * p2[j] + p3[j]) * t3) for j in range(3)]
            out.append(tuple(c))
    out.append(P[-1])
    return out


def bent(pts, k=7.0, n=8):
    """A finger as bones: straight between its joints, turning only within k of each joint.  smooth() bends a finger along
    its whole length, which reads as a tentacle."""
    out = [pts[0]]
    for a, b, c in zip(pts, pts[1:], pts[2:]):
        la, lc = math.dist(a[:2], b[:2]), math.dist(b[:2], c[:2])
        p, q = ([b[j] + (e[j] - b[j]) * min(0.45, k / l) for j in (0, 1, 2)] for e, l in ((a, la), (c, lc)))
        out += [tuple((1 - t) ** 2 * p[j] + 2 * t * (1 - t) * b[j] + t * t * q[j] for j in (0, 1, 2)) for t in (i / n for i in range(n + 1))]
    return out + [pts[-1]]


def pose_pinching():
    """Pinching hand (1f90f): seen from the thumb side, everything points left.  Index and thumb hold their pads apart; below the
    thumb the other three fingers are folded, their middle joints facing left like the index, their tips back in the palm."""
    back = blob([(0, -16), (12, -12), (25.6, -11.4), (33, -2), (36.5, 11), (36, 27), (31.4, 42), (22, 52), (10, 54), (1, 44), (-2, 24), (-9, 6), (-2.5, 6), (1.5, 1.5), (1.5, -3), (-2, -7), (-9, -13)], name="palm")
    index = ext(chain(bent([(19.5, -3, 10.8), (-8, -24, 10.2), (-38, -13.4, 8.8)], 12), cast=True))
    index.arch = True
    parts = [index, back]
    for y, r, x0, x1 in ((47, 7.6, 12, -7), (35, 8.8, 18, -15), (21, 9.4, 18, -18)):
        parts += melt([(x0, y, r), ((x0 + x1) / 2, y, r), (x1, y - 1, r * 0.96)], sheen=False)
    parts += melt(bent([(18, 24, 12.4), (-6, 15, 10.8), (-37, 8, 8.8)], 9), split=0.4)
    return Pose([Group(parts, tag="fist")], box=(12, 12, 116, 115))


def pose_cross_thumb():
    """Hand with index finger and thumb crossed / finger heart (1faf0): index and thumb cross snugly at the top-left
    so their overlapping tips form a clear finger-heart V with a crisp contact shadow across the crossing; middle/ring/pinky
    are neatly staggered stubs on the palm."""
    body = blob([(-31, -4), (-33, 14), (-30, 32), (-20, 44), (-2, 50), (16, 48), (30, 38), (35, 20), (34, 0), (26, -10),
                 (8, -13), (-14, -12)], name="palm")
    # index behind (no sheen so it never paints through the crossing thumb); its hidden root runs down along the thumb, so the
    # thumb's shadow, which is clipped to it, tapers out instead of ending in a cut
    back = Group([chain(smooth([(-18.5, 18, 6.6), (-8, 4, 9.2), (-13, -14, 8.8), (-22, -31, 8.4)], 4), cast=False, sheen=False)],
                 tag="idx", shadow=False, share="fh", bounce_k=1.18)
    palm_parts = [body]
    stubs = []
    for x, top, r, ln in ((28.0, -4.0, 7.5, 15), (15.5, -10.0, 8.4, 19), (1.0, -12.0, 8.5, 20)):
        st = chain([(x, top + 1, r), (x + 0.8, top + ln, r * 0.96)], cast=True, sheen=False)
        stubs.append(st)
        palm_parts.append(st)
    palm_g = Group(palm_parts, stub_seams(list(reversed(stubs))), tag="palm", shadow=False, share="fh")
    # thumb rises smoothly from the thenar side (shadow_on=('idx',) only so its root melts cleanly into palm, 15.5 A.2)
    thumb_g = Group([chain(smooth([(-18.5, 28, 10.2), (-22, 10, 10.0), (-15, -10, 9.2), (-5, -28, 8.3)], 4), cast=True, sheen=False)],
                    tag="thumb", shadow=True, shadow_k=1.22, share="fh", shadow_on=("idx",))
    return Pose([back, palm_g, thumb_g])


# --- single finger raised from a closed hand ---
def point_hand(up="index", view="palm", wrist=False, flush_pinky=False, crease=True):
    """One finger raised from a closed hand (palm view: thumb folded across the curled fingers; back view: smooth back
    of the hand, knuckle row along the top, thumb tucked along the side). The raised finger's root is hidden under the
    hand and the thumb's root melts into it, so nothing looks stuck on."""
    body = blob([(-31, -4), (-33, 14), (-30, 32), (-20, 44), (-2, 50), (16, 48), (30, 38), (35, 20), (34, 0), (26, -10),
                 (8, -13), (-14, -12)], name="palm")
    if view == "back" or wrist:
        # thumb edge flows into the wrist, and the wrist runs down into the cuff
        body = blob([(-31, -4), (-33, 12), (-39.4, 24), (-36.5, 35), (-28, 46), (-23, 57), (-22.5, 72), (22.5, 72), (22.5, 57), (26, 45),
                     (33, 32), (35, 18), (34, 0), (26, -10), (8, -13), (-14, -12)], name="palm")
    X = {"index": -17.0, "middle": -0.5, "ring": 15.5, "pinky": 29.8}
    tops = {"index": -11.0, "middle": -13.0, "ring": -11.0, "pinky": -5.0}
    if flush_pinky:
        X["pinky"], tops["pinky"] = 26.8, -8.0
    parts = [body]
    raised = ext(chain([(X[up], 4, 9.2), (X[up], -58 + 9.0, 8.9)], cast=True, sheen=True))
    parts.insert(0, raised)
    seams = []
    curled = [k for k in ("pinky", "ring", "middle", "index") if k != up]
    if view == "palm":
        # folded fingers seen from the palm side: knuckle-topped stubs drawn right-to-left so each casts a crisp
        # 315-deg shadow onto its right neighbour, plus exact draw-order-aligned separation grooves between every digit
        stubs = {}
        for k in curled:
            r = 7.6 if k == "pinky" else 8.6
            stubs[k] = chain([(X[k], tops[k] + 1, r), (X[k] + 1.0, tops[k] + 22 - (5 if k == "pinky" else 0), r * 0.96)], cast=True, sheen=False)
            parts.append(stubs[k])
        # Exact inter-finger separation grooves placed directly along each visible digit boundary (no offset!)
        if up == "index":
            # index|middle, middle|ring, ring|pinky
            seams += [
                [(-8.6, -10.5), (-7.8, 10.5)],
                [(7.8, -10.5), (8.6, 12.5)],
                [(23.6, -4.5), (24.4, 15.5)],
            ]
        elif up == "middle":
            # index|middle, middle|ring, ring|pinky
            seams += [
                [(-8.6, -9.5), (-7.8, 10.5)],
                [(7.5, -10.5), (8.2, 11.5)],
                [(23.6, -4.5), (24.4, 15.5)],
            ]
        # thumb folded across the curled fingers, root melting into the thenar side of the palm (sheen=False per 15.5 B.8)
        tip_x = X["middle"] + 6 if up != "middle" else X["ring"] - 2
        parts += melt([(-15.5, 31, 10.4), (-9, 27, 10.2), (tip_x - 6, 21.5, 9.8), (tip_x, 20, 9.2)], split=0.34, sheen=False)
        # Clean lower thumb-fold crease aligned flush along the thumb's lower shadow contour
        if crease:
            seams.append([(-12.5, 38.2), (1.0, 31.8), (tip_x + 2.5, 26.8)])
    else:
        # back of the hand: knuckles of the curled fingers rise just above the top edge, thumb tucked along the left side
        humps = {}
        for k in curled:
            r = 7.4 if k == "pinky" else 8.4
            humps[k] = ext(chain([(X[k], tops[k] + 2.5, r), (X[k], tops[k] + 12, r)], cast=True, sheen=False))
            humps[k].over_ok = True   # drawn knuckle-first: its round start is the knuckle itself, not a root
            parts.insert(0, humps[k])
        # short grooves from the valleys between the knuckles down the back of the hand: the folded fingers read as four
        # fingers, not as a bumpy mitten
        order = [humps.get(k) or chain([(X[k], tops[k] + 2.5, 9.2), (X[k], tops[k] + 12, 9.2)]) for k in ("index", "middle", "ring", "pinky")]
        seams += stub_seams(order, t0=0.1, t1=1.9)
        # thumb tucked BEHIND the side of the hand (ext, drawn under the back of the hand): only its outer curve shows past
        # the hand's edge, so it never sits on the hand as a lump with a contact-shadow outline (spec 15.5 B.9)
        parts.insert(0, ext(chain(smooth([(-18, 36, 9.6), (-28.5, 26, 10.2), (-32.5, 14, 9.8), (-31, 1, 9.2)], 4), cast=True, sheen=False)))
    return parts, seams


def pose_point_up(crease=True):
    parts, seams = point_hand("index", "palm", crease=crease)
    return Pose([Group(parts, seams, seam_op=0.58)])


def pose_middle(crease=True):
    parts, seams = point_hand("middle", "palm", crease=crease)
    return Pose([Group(parts, seams, seam_op=0.58)])


def pose_backhand_up(mirror=False, rot=0.0, flush_pinky=False):
    parts, seams = point_hand("index", "back", flush_pinky=flush_pinky)
    return Pose([Group(parts, seams)], mirror=mirror, rot=rot, over=cuff(-29, 54, 29, 78, tag="cuff"), extra_bbox=[(-29, 78), (29, 78)])


def pose_point_viewer():
    """Index pointing at the viewer (1faf5, spec 15.3): a closed fist seen knuckles-first, three folded fingers at the right and the
    thumb folded below them.  The index comes forward and a little to the left: a short shaft that widens into a round pad, the
    nearest and largest shape, which breaks the outline of the fist.  The arm runs back to the upper right, out of a cuff."""
    fist = blob([(-24, -26), (-31, -10), (-30, 8), (-25, 22), (-10, 30), (14, 31), (33, 23), (40, 8), (39, -10), (31, -22), (24, -34), (23, -46),
                 (23, -60), (-10, -60), (-10, -46), (-12, -36), (-18, -31)], name="palm")
    folded = [chain([(x, y0, r), (x, y1, r * 0.98)], cast=True, sheen=False) for x, y0, y1, r in ((32.0, -13, 6, 8.6), (17.0, -19, 8, 9.4), (1.0, -22, 9, 9.8))]
    thumb = melt(smooth([(-19, 18, 10.2), (-6, 23.5, 10.4), (8, 23, 9.8), (20, 18.5, 9.0)], 5), split=0.3, sheen=False)
    return Pose([
        Group([fist] + folded, stub_seams(list(reversed(folded))), tag="fist", shadow=False, share="viewer"),
        Group(thumb, tag="thumb", share="viewer", shadow_k=0.95, shadow_on=("fist",)),
        Group([chain(smooth([(-14, -21, 10.8), (-23, -6, 12.0), (-30, 5, 12.8)]), cast=True, sheen=False)], tag="shaft", share="index", bounce_k=0.25, shadow_k=1.8),
        Group([ell(-31.4, 7.4, 14.3, 14.0)], tag="pad", share="index", bounce_k=0.25, shadow_k=1.1),
    ], over=cuff(-18, -72, 31, -50, tag="cuff", side="bottom"), extra_bbox=[(-18, -72), (31, -72)], rot=20, box=(12, 12, 116, 116))


def pose_thumbs_up():
    return Pose(thumb_up_groups())


def pose_thumbs_down():
    """Thumbs down (1f44e): mirror+180 of thumbs-up with reversed roll draw order so the upper rolls (pinky -> ring ->
    middle) are drawn AFTER the rolls beneath them and cast crisp 315-deg downward contact shadows onto each lower finger
    instead of having their shadows painted over."""
    gs = thumb_up_groups()
    # gs = [heel, pinky, ring, middle, index, thumb]; rotated 180 deg puts pinky at TOP and index at BOTTOM.
    # Draw bottom-to-top (index -> middle -> ring -> pinky) so each upper roll casts its downward shadow onto the one below.
    gs = [gs[0]] + list(reversed(gs[1:5])) + [gs[5]]
    return Pose(gs, mirror=True, rot=180)


def pose_thumb_sign_right():
    p = pose_thumb_sign_left()
    p.mirror = True
    return p


def pose_thumb_sign_left():
    """Leftwards thumb sign (1faf9): an upright fist seen from the palm side (wrist at the bottom), the four
    curled fingers side by side along the top with grooves between them, and the thumb held straight out to the left
    from the thenar side of the palm, its root hidden under the palm (ext).  Not the thumbs-up fist turned on its side
    (that put the thumb pad across the top like a lid)."""
    palm = blob([(-34, -6), (-36, 14), (-32, 33), (-16, 46), (8, 47), (27, 38), (36, 18), (36, -4), (24, -15), (-20, -15)], name="palm")
    stubs = [chain([(x, y0, r), (x + 0.6, y1, r * 0.97)], cast=True, sheen=False)
             for x, y0, y1, r in ((-26.0, -20, 14, 9.0), (-8.6, -24, 16, 9.4), (9.4, -21, 15, 9.2), (27.0, -13, 10, 8.2))]
    thumb = ext(chain(smooth([(-18, 32, 11.8), (-36, 25, 10.6), (-56, 21, 9.4)], 4), cast=True, sheen=True))
    return Pose([Group([thumb, palm] + stubs, stub_seams(stubs, t0=0.3, t1=0.85))])


def pose_raised_fist():
    return Pose(front_fist_groups())


def pose_oncoming_fist():
    return Pose(oncoming_groups(), box=(10, 18, 118, 110))


def pose_fist_left():
    """1f91b: side fist pointing left (knuckles left), thumb folded on top, wrist running right into the cuff."""
    def sleeve(d, pl, tones):
        return cuff(-72, -2, -48, 52, tag="cuff", ramp="blue", side="right")(d, pl, tones)
    return Pose(side_fist_groups("fold", wrist=True), mirror=True, rot=8, over=sleeve, extra_bbox=[(-72, -2), (-72, 52)], box=(12, 16, 116, 112))


def pose_fist_right():
    p = pose_fist_left()
    p.mirror, p.rot = False, -8
    return p


# ------------------------------------------------------------------ two-hand compositions & props
def placed(parts_seams, pl, slot=0, tag="h"):
    parts, seams = parts_seams
    return Group([xf_part(p, pl) for p in parts], xf_seams(seams, pl), slot, tag)


def side_hand_up(thumb=True, cut=0.0):
    parts, seams = side_hand(thumb=None, cut=cut)
    if thumb:
        parts.append(chain([(-8, 36, 10.2), (-12, 12, 9.6), (-10, -10, 8.8)], cast=True))
    return parts, seams


def mitten():
    """Flat hand with the fingers held together, fingers up and thumb on the left, as one simple silhouette."""
    fingers = [finger(x, -2.0, ln, r=7.7, cast=True) for x, ln in ((21.6, 38), (7.2, 48), (-7.2, 50), (-21.6, 43))]
    thumb = ext(chain(smooth([(-14, 28, 10.2), (-31, 19, 9.4), (-37, 2, 8.2)]), cast=True))
    palm = blob([(-29, -3), (-29.6, 12), (-27, 29), (-18, 39), (0, 43), (18, 39), (27, 29), (29.6, 12), (29, -3), (14, -10), (-14, -10)],
                name="palm")
    seams = [[(x, y), (x, -3.0)] for x, y in ((-14.4, -34), (0.0, -37), (14.4, -28))]
    return fingers + [thumb, palm], seams


def pose_clap():
    """Clapping hands (1f44f): two flat hands joined at the heels and open at the fingertips, both thumbs on the same side as in a real
    clap.  The near hand shows its back and hides the far thumb; three clap marks fly off above."""
    def turned(x, y, deg, sc=0.92, wrist=40):
        a = math.radians(deg)   # (x, y) is the heel of the hand
        return Place(x + math.sin(a) * wrist * sc, y - math.cos(a) * wrist * sc, deg, True, sc)
    far = placed(mitten(), turned(2, 42, -46), 0, "hb")
    near = placed(mitten(), turned(20, 42, -20), 0, "hf")
    near.skin.update(seam_op=0.4, shadow_k=1.9)
    far.skin.update(seam_op=0.4)
    rays = [[(-17, -52), (-22, -66)], [(7, -53), (10, -68)], [(28, -43), (38, -54)]]
    return Pose([far, near], over=motion_lines(rays, 4.8, color="#F25782"), extra_bbox=[p for r in rays for p in r])


def pose_raising_hands():
    """Raising hands (1f64c): two celebratory open hands with 3 warm golden celebration rays above."""
    P, S = open_hand(spread=4, splay_thumb=-6)
    L = placed((P, S), Place(-37, 26, -10, True, 0.72), 0, "hl")
    R = placed((P, S), Place(37, 26, 10, False, 0.72), 0, "hr")
    rays = [[(-24, -42), (-33, -58)], [(0, -48), (0, -66)], [(24, -42), (33, -58)]]
    return Pose([L, R], over=motion_lines(rays, 5.2, color="#FF9F1C"), extra_bbox=[p for r in rays for p in r])


def pose_open_hands(soft_web=0.0, apart=41.0):
    P, S = open_hand(spread=7, splay_thumb=-4, soft_web=soft_web)
    L = placed((P, S), Place(-apart, 14, -24, True, 0.78), 0)
    R = placed((P, S), Place(apart, 14, 24, False, 0.78), 0)
    return Pose([L, R], box=(8, 12, 120, 116))


def pose_palms_up():
    """Palms up together (1f932): two cupped palms seen from a little above, touching along the pinky edges, fingers reaching
    away with their tips turned up, thumbs outward."""
    def half(sx):
        P = lambda pts: [(sx * x, y) for x, y in pts]
        fingers = [finger(sx * x, -2.0, ln, sx * a, r=5.6, tip_r=4.8, cast=True)
                   for x, ln, a in ((7.0, 25, -2), (17.0, 33, 1), (27.5, 35, 5), (37.5, 29, 11))]
        thumb = ext(chain([(sx * x, y, r) for x, y, r in smooth([(29, 25, 9.6), (47, 15, 8.4), (52, -4, 6.8)])], cast=True))
        palm = blob(P([(1.2, -6), (14, -10), (30, -10), (43, -2), (45, 12), (40, 27), (33, 38), (31, 45), (13, 46), (5, 37), (1.2, 24)]),
                    tension=0.9, name="palm")
        return Group(fingers + [thumb, palm], tag="hl" if sx < 0 else "hr")

    def over(d, pl, tones):
        out = []
        for sx in (-1, 1):
            out += cuff_at(sx * 22.5, 47, -sx * 12, 13.5, 8.5, tag="cuffl" if sx < 0 else "cuffr")(d, pl, tones)
        return out
    return Pose([half(-1), half(1)], over=over, extra_bbox=[(-40, 56), (40, 56)], box=(8, 12, 120, 116))


def pose_pray():
    """Folded hands / Prayer hands (1f64f): classic unmistakable palm-to-palm prayer silhouette — two hands pressed
    cleanly together along the vertical centre seam, graceful tapered fingertips at the top apex, clear front-facing
    thumbs along the inner ridge, smooth palms angling apart seamlessly into two matching angled blue cuffs."""
    def half(sx):
        P = lambda pts: [(sx * x, y) for x, y in pts]
        PC = lambda pts: [(sx * x, y, r) for x, y, r in pts]
        # Subtle layered back finger peeking along the upper outer edge (silky taper, zero stair-step bump)
        back_f = ext(chain(PC([(15.5, 2, 6.2), (13.6, -18, 5.9), (9.8, -36, 5.2)]), cast=False, sheen=False))
        # Tall main index/middle fingers pressed cleanly along the centre seam up to the prayer apex
        front_f = ext(chain(PC([(6.6, 4, 7.6), (5.6, -22, 7.2), (4.6, -48, 6.2)]), cast=True, sheen=False))
        # Smooth palm curving cleanly from the centre seam deep into the angled cuff (zero gap at wrist!)
        palm = blob(P([
            (0.2, -14), (0.2, 26), (9.5, 36), (29.5, 53), (42.5, 43), (29.0, 22), (24.5, 4), (17.5, -10), (7.5, -15),
        ]), name="palm")
        # Front-facing thumb curving gently up the inner ridge from the heel of the palm
        thumb = melt(PC([(20.5, 35, 8.6), (13.8, 20, 8.0), (9.6, 4, 7.2), (7.8, -11, 6.2)]),
                     cast=True, sheen=False, split=0.36)
        # Soft subtle groove separating the front finger from the peeking back finger ridge
        seams = [P([(11.0, -33), (15.2, -4)])]
        return Group([back_f, front_f, palm] + thumb, seams, 0, "hl" if sx < 0 else "hr", seam_op=0.30, shadow_k=0.58)

    def cuffs_over(d, pl, tones):
        out = []
        for sx, tag in ((-1, "cuffl"), (1, "cuffr")):
            # Angled rounded sleeve cuff cleanly wrapping the outgoing wrist with zero gap (no floating shadow, spec 12.8)
            cx, cy = sx * 36.2, 52.0
            ang = sx * -37.0
            a = math.radians(ang)
            ca, sa = math.cos(a), math.sin(a)
            def cp(u, v):
                return pl(cx + u * ca - v * sa, cy + u * sa + v * ca)
            hw, hh, r = 13.0, 7.8, 4.2
            rpts = []
            for rx, ry, a0 in ((hw - r, -hh + r, -90), (hw - r, hh - r, 0), (-hw + r, hh - r, 90), (-hw + r, -hh + r, 180)):
                for i in range(6):
                    th = math.radians(a0 + 90 * i / 5)
                    rpts.append(cp(rx + r * math.cos(th), ry + r * math.sin(th)))
            dd = poly_d(rpts, close=True)
            xs, ys = [p[0] for p in rpts], [p[1] for p in rpts]
            out += solid(d, tag, dd, (min(xs), min(ys), max(xs), max(ys)), "blue", shadow=False)
            out.append(hem_seam(d, cp, (-hw, -hh, hw, hh), "top", tag, "blue"))
        return out

    return Pose([half(-1), half(1)], over=cuffs_over,
                extra_bbox=[(-51, 53), (51, 53), (-33, 66), (33, 66)], box=(10, 10, 118, 118))


def pose_heart_hands():
    """Heart hands (1faf6, spec 15.5 A.2, D.14, D.15): two hands round an open heart window.  The fingers rise from the knuckles, bend
    once and come down to the middle, stacked outward so the tips stair-step.  Each thumb is one strong, almost straight digit
    that runs from the heel to the bottom point, broad at the root: a thin curved one reads as a hook."""
    def half(sx):
        pts = lambda l: [(sx * x, y, r) for x, y, r in l]
        fingers = (
            [(52.6, 4, 7.4), (51.4, -34, 7.0), (33, -54, 6.6), (15, -48, 5.8)],   # ring
            [(46, 4, 7.8), (43, -29, 7.4), (28, -47, 7.0), (11, -38, 6.2)],   # middle
            [(39, 6, 8.2), (36, -23, 7.8), (23, -38, 7.4), (6.9, -26, 6.8)],   # index
        )
        parts = [ext(chain(bent(pts(f), 12, 8), cast=True, sheen=False)) for f in fingers]
        parts.append(ext(chain(bent(pts([(44, 0, 12.0), (28, 21, 9.6), (7.2, 42, 7.4)]), 12), cast=True)))
        for p in parts:
            p.arch = p.over_ok = True
        palm = blob([(sx * x, y) for x, y in ((32, 2), (36, -8), (48, -9), (56, -4), (59.6, 8), (60, 22), (56.4, 35), (48, 41.4), (39, 43), (31, 41.4), (25, 36.5), (25, 28), (31, 13))], name="palm")
        return Group(parts + [palm], [], 0, "hl" if sx < 0 else "hr", share="heart", shadow_k=0.26)
    return Pose([half(-1), half(1)], box=(8, 10, 120, 118))


def pose_handshake():
    """Handshake (1f91d): two forearms rise from the lower corners and meet in one clasp. The near (right) hand shows its back and
    wraps four fingers over the far (left) hand; the far hand's thumb closes over the near hand's web, and its fingertips
    come out below. Each hand holds the other, so it still reads when the two skin tones differ."""
    far = blob([(-74, 14), (-56, 0), (-38, -13), (-21, -21), (-5, -20), (6, -10), (7, 8), (0, 22), (-13, 31), (-28, 33), (-44, 37), (-58, 46)], name="palm")
    tips = [chain([(x, y, r), (x + 5, y + 9, r * 0.95)], cast=True) for x, y, r in ((36, 25, 5.8), (26, 24.5, 6.4), (15.5, 22, 6.6))]
    near = blob([(74, 14), (58, 0), (40, -13), (24, -21), (8, -23), (-7, -19), (-12, -10), (-5, 1), (4, 11), (14, 21), (28, 29), (44, 36), (58, 46)], name="palm")
    dv, nv = (-0.80, 0.60), (0.60, 0.80)
    parts = []
    for s_, ln in zip((-1.5, -0.5, 0.5, 1.5), (27, 31, 29, 22)):
        rx, ry = 2 + nv[0] * s_ * 13.4, -1 + nv[1] * s_ * 13.4
        c = ext(chain(smooth([(rx, ry, 7.5), (rx + dv[0] * ln * 0.6, ry + dv[1] * ln * 0.6, 7.4), (rx + dv[0] * ln, ry + dv[1] * ln + 2.5, 6.7)]), cast=True))
        c.over_ok = True   # the thumb and the near hand cover the roots
        parts.insert(0, c)
    thumb = melt(smooth([(-35, -4, 10.4), (-20, -17, 10.0), (-1, -21.5, 9.2), (17, -14, 8.2)]), split=0.4)
    groups = [Group([far], [], 0, "hb", share="far"), Group(tips, [], 0, "hbt", shadow=False, share="far"),
              Group(parts + [near], [], 1, "ha"), Group(thumb, [], 0, "hbth", share="far", shadow_on=("ha",))]
    return Pose(groups, over=compose(cuff_at(-69, 32, -36, 10, 21, "blue", tag="cuffa", side="right"), cuff_at(69, 32, 36, 10, 21, "purple", tag="cuffb", side="left")),
                extra_bbox=[(-88, 20), (88, 20), (-64, 54), (64, 54)], box=(8, 14, 120, 114))


def capsule_world(pl, a, b, r):
    A, B = pl(*a), pl(*b)
    d = tcap_d(A, pl.r(r), B, pl.r(r))
    R = pl.r(r)
    return d, (min(A[0], B[0]) - R, min(A[1], B[1]) - R, max(A[0], B[0]) + R, max(A[1], B[1]) + R)


def butt_capsule(pl, a, b, r):
    """Stick with a round butt at a and a clean cut across it at b."""
    t = math.atan2(b[1] - a[1], b[0] - a[0])
    arc = [(a[0] + r * math.cos(t + math.pi * (0.5 + k / 24)), a[1] + r * math.sin(t + math.pi * (0.5 + k / 24))) for k in range(25)]
    n = (-math.sin(t) * r, math.cos(t) * r)
    return poly_d([pl(*q) for q in arc + [(b[0] - n[0], b[1] - n[1]), (b[0] + n[0], b[1] + n[1])]], close=True)


def pen_under(a, b, r=4.6, ramp="purple", tip_len=11.0, crown=True):
    """Pen from a (top) to b (writing tip); plum tip cone."""
    def fn(d, pl, tones):
        ux, uy = b[0] - a[0], b[1] - a[1]
        L = math.hypot(ux, uy)
        ux, uy = ux / L, uy / L
        bodyend = (b[0] - ux * tip_len, b[1] - uy * tip_len)
        n = (-uy, ux)
        bb = capsule_world(pl, a, bodyend, r)[1]
        dd = butt_capsule(pl, a, bodyend, r)
        o = solid(d, "pen", dd, bb, ramp, shadow=False, crown=crown)
        w, rings = r + 1, []
        for q in ((a[0] + ux * 3, a[1] + uy * 3), (bodyend[0] - ux * 2.5, bodyend[1] - uy * 2.5)):
            rings.append(f'<path d="{poly_d([pl(q[0] + n[0] * w, q[1] + n[1] * w), pl(q[0] - n[0] * w, q[1] - n[1] * w)])}" />')
        o.append(f'<g clip-path="{d.ref("clip-pen")}" fill="none" stroke="{RAMP_SHADOW[ramp]}" stroke-opacity="0.7" stroke-width="{f(pl.r(2.0))}">{"".join(rings)}</g>')
        p1 = pl(bodyend[0] + n[0] * r, bodyend[1] + n[1] * r)
        p2 = pl(bodyend[0] - n[0] * r, bodyend[1] - n[1] * r)
        p3 = pl(*b)
        cone = poly_d([p1, p3, p2], close=True)
        cb = (min(p[0] for p in (p1, p2, p3)), min(p[1] for p in (p1, p2, p3)), max(p[0] for p in (p1, p2, p3)), max(p[1] for p in (p1, p2, p3)))
        o += solid(d, "pentip", cone, cb, "slate", crown=False, bounce=False, shadow=False)
        return o
    return fn


def pose_writing():
    """Writing hand (270d), built in pen-aligned coordinates (t along the pen from top to nib, o across it, + = above):
    the back of the hand sits below/right of the pen, the index lies along the top of the pen, the thumb pinches from
    below just behind the index tip, two curled fingers peek out under the thumb, and the nib touches a plum squiggle."""
    A, B = (44, -46), (-38, 40)
    L = math.hypot(B[0] - A[0], B[1] - A[1])
    u = ((B[0] - A[0]) / L, (B[1] - A[1]) / L)          # toward the nib
    nv = (-u[1], u[0])                                  # "above" the pen (upper-left side)

    def P(t, o=0.0, r=None):
        q = (A[0] + u[0] * L * t + nv[0] * o, A[1] + u[1] * L * t + nv[1] * o)
        return q if r is None else (q[0], q[1], r)
    C = (0.34, -17.0)
    body = blob([P(C[0] + 0.22 * math.cos(a) * 1.0, C[1] + 22 * math.sin(a)) for a in [k * math.pi / 6 for k in range(12)]], name="palm")
    parts = [body]
    # two curled fingers tucked under the hand, below the thumb
    parts.append(chain([P(0.40, -33, 8.6), P(0.50, -31, 8.4)], cast=True, sheen=False))
    parts.append(chain([P(0.46, -24, 8.8), P(0.57, -21, 8.6)], cast=True, sheen=False))
    # thumb pinching from below, tip resting on the pen just behind the index tip
    parts += melt([P(0.36, -21, 11.0), P(0.48, -16, 10.0), P(0.60, -11.5, 9.0), P(0.665, -10, 8.4)], split=0.34)
    # index along the top of the pen, tip near the nib
    index = melt([P(0.28, 3, 10.0), P(0.45, 7.5, 9.2), P(0.62, 8.0, 8.6), P(0.735, 6.2, 8.0)], split=0.3)
    for p in index:
        p.over_ok = True   # its root is the hand's upper edge along the pen, not a knob on the palm
    parts += index
    pen = pen_under(A, B, 4.6)
    squig = [(-62, 50), (-54, 45), (-47, 51), (-38.5, 42)]

    def over(d, pl, tones):
        W = [pl(*q) for q in squig]
        # violet ink (the pen's own colour) so the mark reads on light and dark UI alike (plum vanished on #1E1F22)
        return [f'<path d="{cr_d(W, closed=False)}" fill="none" stroke="#9E5CFF" stroke-width="{f(pl.r(3.2))}" stroke-linecap="round" />']
    return Pose([Group(parts, [])], under=pen, over=over, extra_bbox=squig + [A])


def pose_nail_polish(matte=False):
    angs = [-6, -2, 3, 9]
    xs = FX
    tp = [(-15, 35, 10.8), (-34, 26, 10.2), (-47, 10, 9.0)]
    parts = [thumb_palm(tp, root_edge(xs[0], FBY[0], angs[0], -1), root_edge(xs[3], FBY[3], angs[3], 1), top=2.0)]
    tips = (46, 54, 49, 40)
    for i in (3, 2, 1, 0):
        parts.append(finger(xs[i], FBY[i], tips[i], angs[i], deep=9, cast=True))
    raised = parts[:0:-1]
    seams = [c for a, b in zip(raised, raised[1:]) for c in web_crease(a, b)]
    parts.insert(1, ext(chain(smooth(tp), cast=True, sheen=True)))

    def over(d, pl, tones):
        ramp = [(0, "#FF6EA6"), (60, "#F0529A"), (100, "#DE3885")] if matte else RAMPS["pink"]
        g = d.rad("nail-pink", 'cx="38%" cy="25%" r="85%"', ramp)
        o = []
        for i in range(4):
            tx, ty = finger_tip(xs[i], FBY[i], tips[i], angs[i], 8.2)
            # nest each nail cleanly inside the fingertip silhouette (no floating cap sticking past tip)
            c = pl(tx, ty + 1.4)
            o.append(f'<ellipse cx="{f(c[0])}" cy="{f(c[1])}" rx="{f(pl.r(5.1))}" ry="{f(pl.r(6.2))}" transform="rotate({f(angs[i] + pl.rot)} {f(c[0])} {f(c[1])})" fill="{g}" />')
        # Sleek angled polish applicator brush touching the middle nail
        mx, my = finger_tip(xs[1], FBY[1], tips[1], angs[1], 8.2)
        b_tip = (mx - 4.6, my - 3.4) if matte else (mx - 1.0, my + 0.5)
        b_mid = (mx - 14.0, my - 13.5)
        b_top = (mx - 28.0, my - 28.5)
        neck = (mx - 8.6, my - 7.6) if matte else (mx - 5.5, my - 4.5)
        dd_s, bb_s = capsule_world(pl, b_mid, neck, 2.3)
        o += solid(d, "brush-stem", dd_s, bb_s, "slate", crown=False, bounce=False, shadow=False)
        o += solid(d, "brush-cap", butt_capsule(pl, b_top, b_mid, 5.2), capsule_world(pl, b_top, b_mid, 5.2)[1], "purple", shadow=False)
        rings = "".join(f'<path d="{poly_d([pl(mx - q + 4, my - q - 4), pl(mx - q - 4, my - q + 4)])}" />' for q in (16.0, 19.5))
        o.append(f'<g clip-path="{d.ref("clip-brush-cap")}" fill="none" stroke="{RAMP_SHADOW["purple"]}" stroke-opacity="0.6" stroke-width="1.2">{rings}</g>')
        dd_b, bb_b = capsule_world(pl, neck, b_tip, 2.8 if matte else 3.6)
        o += solid(d, "brush-tip", dd_b, bb_b, "pink", crown=False, bounce=False, shadow=False)
        return o
    return Pose([Group(parts, seams)], rot=10, over=over, mirror=False, extra_bbox=[(-42, -78), (-34, -76)])


def selfie_phone(d, pl, tones):
    """Upright phone whose screen shows the person taking the picture, in the same skin tone as the hand."""
    def rounded(x0, y0, x1, y1, r):
        p = rrect_pts(pl, x0, y0, x1, y1, r, n=16)
        return poly_d(p, close=True), (min(q[0] for q in p), min(q[1] for q in p), max(q[0] for q in p), max(q[1] for q in p))

    def oval(x, y, rx, ry, fill):
        c = pl(x, y)
        return ell_el(c, pl.r(rx), pl.r(ry), pl.ang(0), fill)
    world = lambda pts: [pl(*p) for p in pts]
    S = SKIN[tones[0]]
    body, bb = rounded(-27, -61, 27, 25, 9.5)
    o = solid(d, "phone", body, bb, "slate", shadow=False)
    screen, sb = rounded(-22, -55.5, 22, 19.5, 6)
    g = d.lin("screen", f'gradientUnits="userSpaceOnUse" x1="{f(sb[0])}" y1="{f(sb[1])}" x2="{f(sb[2])}" y2="{f(sb[3])}"', [(0, "#C4FFFF"), (100, "#6FD3FF")])
    clip = d.clip("clip-screen", f'<path d="{screen}" />')
    shirt = cr_d(world([(-25, 26), (-24, 10), (-15.5, 0.5), (-5, -3), (5, -3), (15.5, 0.5), (24, 10), (25, 26)]))
    hair = cr_d(world([(-13.4, -19), (-13.6, -29), (-8, -36.5), (1, -38.4), (10, -35.4), (14.2, -27), (13.4, -18), (9.4, -26), (0, -28.6), (-8.6, -26)]))
    a, b, c = world([(-4.2, -13), (0, -8.6), (4.2, -13)])
    o.append(f'<path d="{screen}" fill="{g}" /><g clip-path="{clip}"><path d="{shirt}" fill="{RAMPS["blue"][2][1]}" />'
             + oval(0, -3.5, 5, 6.5, S["fall"]) + oval(0, -20.5, 12.4, 14.6, S["core"]) + f'<path d="{hair}" fill="{HAIR["dark"][1][1]}" />'
             + oval(-4.8, -19.6, 1.8, 2.4, INK) + oval(4.8, -19.6, 1.8, 2.4, INK)
             + f'<path d="M {pt(a)} Q {pt(b)} {pt(c)}" fill="none" stroke="{INK}" stroke-width="{f(pl.r(1.8))}" stroke-linecap="round" /></g>')
    # the camera pill of the set's own phone (1f4f1)
    o.append(f'<path d="{rounded(-6.5, -52, 6.5, -47.2, 2.4)[0]}" fill="#2E1E3D" />')
    return o


def pose_selfie():
    """Selfie (1f933, spec 15.5 E.18): the arm comes in from the lower right and the palm passes behind the phone. The thumb lies along
    the near edge, four short fingertips curl round the far edge, and the screen shows the person holding it."""
    palm = blob([(-20, 28), (-6, 36), (8, 43), (20, 54), (32, 67), (51, 53), (46, 39), (41, 24), (34, 8), (26, 2), (10, 0), (-10, 4)], name="palm")
    thumb = chain(smooth([(34, 29, 10.2), (34.5, 15, 9.8), (31, 1, 9.0), (25.5, -10, 8.0)]), sheen=False)
    tips = [chain([(-29.5, y, r), (-21.5, y + 0.8, r * 0.94)], cast=True, sheen=False) for y, r in ((-10, 6.8), (2.8, 7.1), (15.6, 6.8), (27, 6.0))]
    return Pose([Group([palm], tag="palm", shadow=False, share="selfie"), Group([thumb], tag="thumb", shadow=False, share="selfie"),
                 Group(tips, tag="tips", shadow=False, share="selfie")],
                rot=-8, before=(1, selfie_phone), over=cuff_at(44, 63, -39, 17, 9), extra_bbox=[(-27, -61), (27, -61), (56, 60), (48, 75)], box=(10, 9, 118, 119))
