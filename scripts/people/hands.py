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


def open_hand(spread=0.0, tips=(50, 58, 52, 42), fingers=(1, 1, 1, 1), thumb=True, together=0.0,
              splay_thumb=0.0, palm_wide=35.0, thumb_len=1.0, back=False, wrist=False, angs=None, xoff=(0, 0, 0, 0), fold=True,
              soft_web=0.0):
    """Palm-facing hand, fingers up, thumb on viewer-left.  fingers: 1 extended / 0 omitted."""
    parts = []
    xs = [x * (1 - together) + (-17.2 * 1.5 + 17.2 * i) * together + xoff[i] for i, x in enumerate(FX)]
    if angs is None:
        angs = [spread * (i - 1.5) / 1.5 for i in range(4)]
    for i in (3, 2, 1, 0):  # right-to-left: left fingers cast their soft shadow onto their right neighbour
        if fingers[i]:
            parts.append(finger(xs[i], FBY[i], tips[i], angs[i], deep=9 - 5 * together, cast=True))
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
    return parts, []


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


# ------------------------------------------------------------------ poses: open hands


def flat_hand(back=False, cup=0.0):
    """Open hand with the four fingers held together (palm or back view), thumb relaxed alongside; local fingers-up frame."""
    tips = (47, 54, 50, 41)
    angs = [-1.5 - cup * 0.2, 0, 1.5 + cup * 0.2, 3 + cup * 0.4]
    parts, seams = open_hand(tips=tips, angs=angs, together=1.0, splay_thumb=-8, palm_wide=33.0, wrist=True)
    return parts, seams


def _cuffed(parts, seams, rot, mirror=False, back=False):
    return Pose([Group(parts, seams)], rot=rot, mirror=mirror, over=cuff(-29, 56, 29, 80, tag="cuff"),
                extra_bbox=[(-29, 80), (29, 80)], box=(12, 14, 116, 114))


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


# ------------------------------------------------------------------ poses: partial / pointing / closed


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
        turn = math.atan2((b[0] - a[0]) * (c[1] - b[1]) - (b[1] - a[1]) * (c[0] - b[0]), (b[0] - a[0]) * (c[0] - b[0]) + (b[1] - a[1]) * (c[1] - b[1]))
        if abs(turn) < 0.05:
            out.append(b)
            continue
        p, q = ([b[j] + (e[j] - b[j]) * min(0.45, k / l) for j in (0, 1, 2)] for e, l in ((a, la), (c, lc)))
        out += [tuple((1 - t) ** 2 * p[j] + 2 * t * (1 - t) * b[j] + t * t * q[j] for j in (0, 1, 2)) for t in (i / n for i in range(n + 1))]
    return out + [pts[-1]]


# --- single finger raised from a closed hand ---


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
    palm_g = Group(palm_parts, tag="palm", shadow=False, share="fh")
    # thumb rises smoothly from the thenar side (shadow_on=('idx',) only so its root melts cleanly into palm, 15.5 A.2)
    thumb_g = Group([chain(smooth([(-18.5, 28, 10.2), (-22, 10, 10.0), (-15, -10, 9.2), (-5, -28, 8.3)], 4), cast=True, sheen=False)],
                    tag="thumb", shadow=True, shadow_k=1.22, share="fh", shadow_on=("idx",))
    return Pose([back, palm_g, thumb_g])


def pose_point_viewer():
    """Index pointing at the viewer (1faf5, spec 15.3): a closed fist seen knuckles-first, three folded fingers at the right and the
    thumb folded below them.  The index comes forward and a little to the left: a short shaft that widens into a round pad, the
    nearest and largest shape, which breaks the outline of the fist.  The arm runs back to the upper right, out of a cuff."""
    fist = blob([(-24, -26), (-31, -10), (-30, 8), (-25, 22), (-10, 30), (14, 31), (33, 23), (40, 8), (39, -10), (31, -22), (24, -34), (23, -46),
                 (23, -60), (-10, -60), (-10, -46), (-12, -36), (-18, -31)], name="palm")
    folded = [chain([(x, y0, r), (x, y1, r * 0.98)], cast=True, sheen=False) for x, y0, y1, r in ((32.0, -13, 6, 8.6), (17.0, -19, 8, 9.4), (1.0, -22, 9, 9.8))]
    for c in folded:
        c.halo = True
    thumb = melt(smooth([(-19, 18, 10.2), (-6, 23.5, 10.4), (8, 23, 9.8), (20, 18.5, 9.0)], 5), split=0.3, sheen=False)
    return Pose([
        Group([fist] + folded, tag="fist", shadow=False, share="viewer"),
        Group(thumb, tag="thumb", share="viewer", shadow_k=0.95, shadow_on=("fist",)),
        Group([chain(smooth([(-14, -21, 10.8), (-23, -6, 12.0), (-30, 5, 12.8)]), cast=True, sheen=False)], tag="shaft", share="index", bounce_k=0.25, shadow_k=1.8),
        Group([ell(-31.4, 7.4, 14.3, 14.0)], tag="pad", share="index", bounce_k=0.25, shadow_k=1.1),
    ], over=cuff(-18, -72, 31, -50, tag="cuff", side="bottom"), extra_bbox=[(-18, -72), (31, -72)], rot=20, box=(12, 12, 116, 116))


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
        back_f.halo = front_f.halo = True
        return Group([back_f, front_f, palm] + thumb, [], 0, "hl" if sx < 0 else "hr", shadow_k=0.58)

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


def nail_polish(tips):
    """Pink nails on the fingertips (x, y, lean), index first, and a polish brush that touches the middle one."""
    def over(d, pl, tones):
        ramp = [(0, "#FF6EA6"), (60, "#F0529A"), (100, "#DE3885")]
        g = d.rad("nail-pink", 'cx="38%" cy="25%" r="85%"', ramp)
        o = []
        for tx, ty, ang in tips:
            # nest each nail cleanly inside the fingertip silhouette (no floating cap sticking past tip)
            c = pl(tx, ty + 1.4)
            o.append(f'<ellipse cx="{f(c[0])}" cy="{f(c[1])}" rx="{f(pl.r(5.1))}" ry="{f(pl.r(6.2))}" transform="rotate({f(ang + pl.rot)} {f(c[0])} {f(c[1])})" fill="{g}" />')
        # Sleek angled polish applicator brush touching the middle nail
        mx, my = tips[1][:2]
        b_tip = (mx - 4.6, my - 3.4)
        b_mid = (mx - 14.0, my - 13.5)
        b_top = (mx - 28.0, my - 28.5)
        neck = (mx - 8.6, my - 7.6)
        dd_s, bb_s = capsule_world(pl, b_mid, neck, 2.3)
        o += solid(d, "brush-stem", dd_s, bb_s, "slate", crown=False, bounce=False, shadow=False)
        o += solid(d, "brush-cap", butt_capsule(pl, b_top, b_mid, 5.2), capsule_world(pl, b_top, b_mid, 5.2)[1], "purple", shadow=False)
        rings = "".join(f'<path d="{poly_d([pl(mx - q + 4, my - q - 4), pl(mx - q - 4, my - q + 4)])}" />' for q in (16.0, 19.5))
        o.append(f'<g clip-path="{d.ref("clip-brush-cap")}" fill="none" stroke="{RAMP_SHADOW["purple"]}" stroke-opacity="0.6" stroke-width="1.2">{rings}</g>')
        dd_b, bb_b = capsule_world(pl, neck, b_tip, 2.8)
        o += solid(d, "brush-tip", dd_b, bb_b, "pink", crown=False, bounce=False, shadow=False)
        return o
    return over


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
