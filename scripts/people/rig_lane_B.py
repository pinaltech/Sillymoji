"""Lane B full-body figure rig built on scripts/people/core.py (read-only) and kit_lane_B.

A Figure is an ordered stack of body segments (tapered capsule chains, blobs, ellipses), props
and one Tier-4 head.  Everything is authored in a local frame facing LEFT (spec 02 side-profile
rule); `flip=True` mirrors the geometry about the fitted centre while lighting stays at 315 deg
(all gradients are userSpaceOnUse world gradients, never mirrored).
"""
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import core as C
from kit_lane_B import (Part, chain, blob, ell, as_body, tubular, SkinShape, render_skin, Place, fit_place, palette, RAMPS, RAMP_BOUNCE,
                        RAMP_SHADOW, SKIN as KSKIN, mix, f, pt, poly_d, cr_d, solid, tcap_d, layer, CP_TONE, TONE_CP,
                        xf_part, METAL)
from hands import bent, _inside, _outline
import light as L_


class PDoc(C.Doc):
    """core.Doc plus the kit_lane_B drawing API (rad/lin/filt)."""

    def _kit_grad(self, kind, name, attrs, stops):
        out = []
        for st in stops:
            if len(st) == 3:
                out.append(f'      <stop offset="{f(st[0])}%" stop-color="{st[1]}" stop-opacity="{f(st[2])}" />')
            else:
                out.append(f'      <stop offset="{f(st[0])}%" stop-color="{st[1]}" />')
        return self.add_def(name, f'    <{kind}Gradient id="{self.id(name)}" {attrs}>\n' + "\n".join(out) + f'\n    </{kind}Gradient>')

    def rad(self, name, attrs, stops):
        return self._kit_grad("radial", name, attrs, stops)

    def lin(self, name, attrs, stops):
        return self._kit_grad("linear", name, attrs, stops)

    def filt(self, sd):
        return self.blur(sd)


# ------------------------------------------------------------------ materials
def lit_cols(c):
    return dict(light=c[0], core=c[1], shade=c[-2], deep=c[-1])


def ramp_pal(name):
    st = RAMPS[name]
    c = [s[1] for s in st]
    if len(c) == 4:
        stops = [(0, c[0]), (35, c[1]), (58, mix(c[1], c[2], 0.5)), (80, c[2]), (92, mix(c[2], c[3], 0.5)), (100, c[3])]
    else:
        stops = [(0, c[0]), (30, c[1]), (52, c[2]), (80, c[3]), (92, mix(c[3], c[4], 0.5)), (100, c[4])]
    tint = "#F2D6FF" if name == "slate" else "#FFFCE0"
    return dict(palette(stops, RAMP_BOUNCE[name], RAMP_SHADOW[name], mix(RAMP_SHADOW[name], "#2E1E3D", 0.4),
                        RAMP_SHADOW[name], mix(c[0], tint, 0.4), mix(c[0], tint, 0.5)), lit=lit_cols(c))


def custom_pal(stops, bounce, shadow):
    return dict(palette(stops, bounce, shadow, mix(shadow, "#2E1E3D", 0.4), shadow, mix(stops[0][1], "#FFFFFF", 0.4), mix(stops[0][1], "#FFFCE0", 0.5)),
                lit=lit_cols([c for _, c in stops]))


def skin_pal(tone):
    s = KSKIN[tone]
    return dict(s, lit=dict(light=mix(s["core"], s["hl"], 0.7), core=mix(s["core"], s["hl"], 0.12), shade=mix(s["core"], s["fall"], 0.62), deep=mix(s["fall"], s["edge"], 0.55)))


GENDER_DEF = {
    "man": dict(hair="dark", style="short", shirt="blue", pants="slate"),
    "woman": dict(hair="chestnut", style="long", shirt="pink", pants="purple"),
    "person": dict(hair="dark", style="bob", shirt="teal", pants="brown"),
}

UA, FA, TH, SH = 15.5, 14.5, 19.0, 18.0


def fk(p0, *links):
    pts = [tuple(p0)]
    x, y = p0
    for a, L in links:
        x += math.sin(math.radians(a)) * L
        y += math.cos(math.radians(a)) * L
        pts.append((x, y))
    return pts


class JointError(ValueError):
    pass


def check_bend(what, a1, a2, way, side, slack=10):
    """Side-on figures face left: a forearm folds forward from the elbow (way -1), a shin back from the knee (way 1).  An arm lifted
    past the shoulder is turned out, and a limb seen from the front may fold either way (side=False)."""
    turn = (a2 - a1 + 180) % 360 - 180
    if side and turn * way < -slack and not (what == "elbow" and abs(a1) > 90):
        raise JointError(f"{what} bends {abs(turn):.0f} degrees the wrong way ({a1:.0f}, {a2:.0f})")


SHOULDER = 1.5   # shoulder joint below the neck point: any lower and the arms grow out of the ribs


def arm_chain(sh, a1, a2, r=(5.8, 5.3, 4.9), ua=UA, fa=FA, side=True, reach=None):
    """reach: where the wrist has to be (a grip, a handlebar); the elbow is then worked out, bending the way a1 and a2 do."""
    check_bend("elbow", a1, a2, -1, side)
    p = fk(sh, (a1, ua), (a2, fa))
    if reach:
        p = [p[0], joint(p[0], p[1], reach, max(ua + fa, 1.02 * math.dist(p[0], reach)), ua + fa), reach]
    return chain([(p[0][0], p[0][1], r[0]), (p[1][0], p[1][1], r[1]), (p[2][0], p[2][1], r[2])], cast=True, sheen=True), p


def leg_chain(hip, a1, a2, r=(8.0, 7.0, 6.0), th=TH, sh=SH, side=True):
    check_bend("knee", a1, a2, 1, side)
    p = fk(hip, (a1, th), (a2, sh))
    return chain([(p[0][0], p[0][1], r[0]), (p[1][0], p[1][1], r[1]), (p[2][0], p[2][1], r[2])], cast=True, sheen=True), p


def shoe(ankle, dx=-1.0, ln=10.5, r=5.0, drop=3.2):
    """Shoe from the ankle toward direction dx (-1 left, +1 right, 0 front).  Not a tube (no tubular shading)."""
    x, y = ankle
    if dx == 0:
        c = chain([(x - 3.6, y + 3.4, 4.8), (x + 3.6, y + 3.4, 4.8)], cast=True, sheen=False)
    else:
        c = chain([(x - dx * 0.3, y + 2.6, r + 0.4), (x + dx * ln, y + drop, r - 0.6)], cast=True, sheen=False)
    c.tube = False
    return c


def shoe_shape(pts, side=0, knee=None, bare=False):
    """Outline of a shoe over its two circles, heel first: flat sole, low rounded toe, instep that rises to the ankle.  The sole is on
    the left of the heel-to-toe line on screen for side 1, on the right for -1, or on the side away from the knee.  bare: a foot, whose instep starts at the shin; the collar of a shoe is wider than the trouser leg over it."""
    (x0, y0, r0), (x1, y1, r1) = pts
    if x0 != x1 and abs(y0 - y1) < 0.01 and r0 == r1:   # seen from the front
        c, w = (x0 + x1) / 2, abs(x1 - x0) / 2 + r0 - 1.8
        ring = [(-0.72, 1), (0, 1), (0.72, 1), (0.98, 0.72), (1, 0.2), (0.84, -0.55), (0.45, -0.98), (0, -1.06), (-0.45, -0.98), (-0.84, -0.55), (-1, 0.2), (-0.98, 0.72)]
        foot = as_body(blob([(c + w * x, y0 + r0 * y) for x, y in ring], cast=True))
        foot.shoe = dict(heel=(c, y0 - 3.4), n=(0, 1), base=y0 + r0, sole=1.7, cap=(c, y0 + 0.62 * r0, 0.74 * w, 0.86 * r0, 0))
        return foot
    dx, dy = x1 - x0, y1 - y0
    L = math.hypot(dx, dy)
    if not side:
        kx, ky = knee if knee else (x0, y0 - 1)
        side = 1 if dx * (ky - y0) - dy * (kx - x0) > 0 else -1
    a = math.atan2(dy, dx) - side * math.acos(max(-1.0, min(1.0, (r0 - r1) / L)))
    n = (math.cos(a), math.sin(a))
    t = (-n[1] * side, n[0] * side)
    at = lambda x, y: (x0 + n[0] * (r0 - y) + t[0] * x, y0 + n[1] * (r0 - y) + t[1] * x)
    T = math.sqrt(max(0.0, L * L - (r0 - r1) ** 2))
    toe, cuff, back = (T + 0.5 * r1, 1.5 * r1), (min(0.72 * r0, 0.5 * T), 2.06 * r0) if bare else (min(1.12 * r0, 0.6 * T), 1.96 * r0), (-(0.82 if bare else 0.9) * r0, 1.75 * r0)
    arch = (max(T - 0.45 * r1, cuff[0] + 0.35 * (toe[0] - cuff[0])), 1.86 * r1)
    span = arch[0] - cuff[0]
    curves = [((-0.45 * r0, 0), (0, 0), (T * 0.6, 0), (T + 0.15 * r1, 0)),
              ((T + 0.15 * r1, 0), (T + 0.85 * r1, 0), (T + 1.3 * r1, 0.95 * r1), toe),
              (toe, (toe[0] - 0.3 * r1, 1.72 * r1), (arch[0] + 0.3 * r1, 1.76 * r1), arch),
              (arch, (arch[0] - 0.3 * span, 2.0 * r1), (cuff[0] + 0.4 * span, 1.95 * r0), cuff),
              (cuff, (0.3 * r0, 2.18 * r0), (-0.45 * r0, 2.16 * r0), back),
              (back, (-(1.06 if bare else 1.08) * r0, 1.44 * r0), (-(1.08 if bare else 1.1) * r0, 0.95 * r0), (-1.0 * r0, 0.5 * r0)),
              ((-1.0 * r0, 0.5 * r0), (-0.94 * r0, 0.14 * r0), (-0.8 * r0, 0), (-0.45 * r0, 0))]
    n_ = 7 if bare else 10
    ring = [at(*(sum(w * p[i] for w, p in zip(((1 - u) ** 3, 3 * u * (1 - u) ** 2, 3 * u * u * (1 - u), u ** 3), c)) for i in (0, 1)))
            for c in curves for u in (k / n_ for k in range(n_))]
    foot = as_body(blob(ring, cast=True, tension=0))
    foot.joined = True
    cx, cy = at(T + 0.42 * r1, 0.5 * r1)
    foot.shoe = dict(heel=(x0, y0), n=n, base=n[0] * x0 + n[1] * y0 + r0, sole=1.7, cap=(cx, cy, 1.05 * r1, 1.0 * r1, math.degrees(math.atan2(t[1], t[0]))))
    return foot


def hand_part(p, r=4.7):
    """Placeholder hand at p.  Figure.build's limb pass (spec 15.7) re-shapes it into a mitten that grows out from under
    the sleeve of the arm ending there; a hand with no arm ending near it stays a small round hand."""
    e = ell(p[0], p[1], r, r, 0, cast=True)
    e.hand = True
    return e


def mitten(wrist, prev, r, to=None):
    """Hand continuing the forearm direction: a short capsule, slimmer at the wrist and fuller at the knuckles, whose
    root sits inside the sleeve end (the sleeve is drawn over it) so the hand comes out of the cuff instead of sitting
    on the end of the arm like a ball."""
    dx, dy = wrist[0] - prev[0], wrist[1] - prev[1]
    L = math.hypot(dx, dy) or 1.0
    ux, uy = dx / L, dy / L
    a = (wrist[0] + ux * r * 0.15, wrist[1] + uy * r * 0.15)
    b = (wrist[0] + ux * r * 1.55, wrist[1] + uy * r * 1.55)
    m = chain([(a[0], a[1], r * 0.86), (b[0], b[1], r * 1.06)], cast=True, sheen=False)
    m.hand = True
    if not to:
        return [m]
    side = 1 if -uy * to[0] + ux * to[1] > 0 else -1   # the thumb is on the side that points at `to`
    nx, ny = -uy * side, ux * side
    at = lambda s, q, w: (wrist[0] + (ux * s + nx * q) * r, wrist[1] + (uy * s + ny * q) * r, w * r)
    thumb = chain([at(0.45, 0.4, 0.4), at(1.1, 0.8, 0.41), at(1.7, 0.86, 0.35)], cast=True, sheen=False)
    thumb.hand = thumb.thumb = True
    return [m, thumb]


def melt_limb(c, split=0.24):
    """Split a limb chain so its root dissolves into the body it grows from (spec 15.7): the outer part casts the
    contact shadow and carries the sheen; the root (the shoulder itself; more of the arm would hide where it starts) is drawn after it with no
    shadow and no sheen, in the same garment gradient as the torso, so no round shoulder cap or shadow arc shows."""
    p = c.pts
    (x0, y0, r0), (x1, y1, r1) = p[0], p[1]
    q = (x0 + (x1 - x0) * split, y0 + (y1 - y0) * split, r0 + (r1 - r0) * split)
    tip = chain([q] + list(p[1:]), cast=c.cast, sheen=c.sheen)
    tip.arm = True
    root = chain([p[0], q], cast=False, sheen=False)
    root.melted_root = True
    return [tip, root]


MAX_ARM, MAX_LEG = 1.32 * (UA + FA), 1.12 * (TH + SH)
LIMB_MATS = ("shirt", "shirt2", "pants", "pants2", "farpants", "skin", "skin2")


def joint(a, b, c, longest, total=None):
    """Elbow or knee between shoulder and wrist or hip and ankle: a and c stay where the pose put them, for a hand often holds
    something, and b only says which way the limb bends.  Both bones keep the proportion of the rig."""
    total = min(total or math.dist(a, b) + math.dist(b, c), longest)
    d = math.dist(a, c)
    u = UA / (UA + FA) * total
    v = total - u
    if d >= total - 0.05 or d <= abs(u - v) + 0.05:
        return b if d < total else tuple(p + (q - p) * u / total for p, q in zip(a, c))
    x = (u * u - v * v + d * d) / (2 * d)
    h = math.sqrt(max(0.0, u * u - x * x))
    e = ((c[0] - a[0]) / d, (c[1] - a[1]) / d)
    side = 1 if e[0] * (b[1] - a[1]) - e[1] * (b[0] - a[0]) > 0 else -1
    return (a[0] + e[0] * x - e[1] * h * side, a[1] + e[1] * x + e[0] * h * side)


def shape_limbs(mat, parts):
    """Every arm and leg of three points gets the bones of the rig and a joint that bends in a curve instead of a corner."""
    longest = MAX_LEG if mat.startswith(("pants", "farpants")) else MAX_ARM
    for i, c in enumerate(parts):
        if c.kind != "chain" or len(c.pts) != 3 or getattr(c, "tube", True) is False or getattr(c, "melted_root", False):
            continue
        root = next((q for q in parts[i + 1:i + 2] if getattr(q, "melted_root", False)), None)   # already split by melt_limb()
        a, b, w = (root or c).pts[0], c.pts[1], c.pts[2]
        e = (*joint(a[:2], b[:2], w[:2], longest), b[2])
        if root:
            k = math.dist(root.pts[1][:2], a[:2]) / math.dist(b[:2], a[:2])
            root.pts[1] = tuple(p + (q - p) * k for p, q in zip(a, e))
            c.pts[0] = root.pts[1]
        c.pts = bent([c.pts[0], e, w], 0.85 * b[2], 8)
        c.joined = True


def shape_shoes(items):
    """Every two-circle shoe becomes a shoe_shape(), its sole away from the knee of the leg that ends in it."""
    legs = []
    for kind, mat, parts in items:
        if kind != "seg":
            continue
        if mat in LIMB_MATS:
            legs += [c for c in parts if c.kind == "chain" and len(c.pts) > 2 and getattr(c, "tube", True)]
        if mat != "shoe":
            continue
        for i, c in enumerate(parts):
            if c.kind == "chain" and len(c.pts) == 2 and not getattr(c, "pointe", False):
                leg = min(legs, key=lambda q: math.dist(q.pts[-1][:2], c.pts[0][:2]), default=None)
                parts[i] = shoe_shape(c.pts, getattr(c, "sole", 0), leg.pts[-2][:2] if leg else None)


def _meets(hand, part, reach=2.5):
    """Whether a hand's contact shadow lands on a garment part (local coords)."""
    if part.kind not in ("chain", "ell"):
        return False
    P = part.pts if part.kind == "chain" else [(part.pts[0], part.pts[1], max(part.pts[2:4]))]
    for x, y, r in (hand.pts if hand.kind == "chain" else [hand.pts[:3]]):
        for (ax, ay, ar), (bx, by, br) in zip(P, P[1:] or P):
            L2 = (bx - ax) ** 2 + (by - ay) ** 2
            t = max(0.0, min(1.0, ((x - ax) * (bx - ax) + (y - ay) * (by - ay)) / L2)) if L2 else 0.0
            if math.hypot(x - ax - (bx - ax) * t, y - ay - (by - ay) * t) < r + ar + (br - ar) * t + reach:
                return True
    return False


def sweep(pts, flat_end=False):
    """Closed outline of a limb along (x, y, r).  flat_end cuts it across like a cuff, with round corners."""
    left, right = [], []
    pts = [p for p, q in zip(pts, list(pts[1:]) + [None]) if q is None or math.dist(p[:2], q[:2]) > 1e-6]
    for i, (x, y, r) in enumerate(pts):
        (ax, ay, _), (bx, by, _) = pts[max(0, i - 1)], pts[min(len(pts) - 1, i + 1)]
        a0 = math.atan2(y - ay, x - ax) if i else math.atan2(by - y, bx - x)
        turn = (math.atan2(by - y, bx - x) - a0 + math.pi) % math.tau - math.pi if 0 < i < len(pts) - 1 else 0.0
        ang = a0 + turn / 2
        k = math.ceil(abs(turn) / 0.12)
        for edge, sg in ((left, 1), (right, -1)):   # the outside of a bend is an arc, or it shows facets
            for q in ([a0 + turn * j / k for j in range(k + 1)] if k > 1 and turn * sg > 0 else [ang]):
                edge.append((x + sg * r * math.sin(q), y - sg * r * math.cos(q)))
    ang = math.atan2(pts[-1][1] - pts[-2][1], pts[-1][0] - pts[-2][0])
    arc = lambda x, y, r, a: [(x + r * math.cos(a + math.pi * k / 18), y + r * math.sin(a + math.pi * k / 18)) for k in range(1, 18)]
    (x, y, r), (x1, y1, _) = pts[0], pts[1]
    start = arc(x, y, r, math.atan2(y1 - y, x1 - x) + math.pi / 2)
    x, y, r = pts[-1]
    if not flat_end:
        return left + arc(x, y, r, ang - math.pi / 2) + right[::-1] + start
    ux, uy = math.cos(ang), math.sin(ang)
    side = [(1 - 0.26 * (1 - math.cos(a)), 0.13 * r + 0.28 * r * math.sin(a)) for a in (math.radians(v) for v in range(0, 91, 15))]
    edge = [(-w, h) for w, h in side] + [(0.74 * k / 4, r * (0.41 + 0.08 * (1 - (k / 4) ** 2))) for k in range(-3, 4)] + side[::-1]
    return left + [(x + ux * h - uy * r * w, y + uy * h + ux * r * w) for w, h in edge] + right[::-1] + start


def outline_of(p):
    """Outline of any part, in its own coordinates."""
    if p.kind == "chain":
        if len(p.pts) == 1 or all(math.dist(p.pts[0][:2], q[:2]) < 1e-6 for q in p.pts):
            x, y, r = p.pts[0]
            return [(x + r * math.cos(math.radians(t)), y + r * math.sin(math.radians(t))) for t in range(0, 360, 10)]
        if getattr(p, "trouser", False):   # the hem ends above the ankle, or it hides most of the shoe
            (ax, ay, ar), (bx, by, br) = p.pts[-2:]
            k = min(0.8, 2.0 / math.dist((ax, ay), (bx, by)))
            return sweep([*p.pts[:-1], (bx + (ax - bx) * k, by + (ay - by) * k, 0.9 * br)], True)
        return sweep(p.pts, getattr(p, "cuff", False))
    if p.kind == "ell":
        x, y, rx, ry, rr = p.pts
        c, s = math.cos(math.radians(rr)), math.sin(math.radians(rr))
        return [(x + rx * math.cos(t) * c - ry * math.sin(t) * s, y + rx * math.cos(t) * s + ry * math.sin(t) * c) for t in (math.radians(k) for k in range(0, 360, 10))]
    return list(p.pts) if getattr(p, "joined", False) else _outline(p, 5)


SOLE = "#A79BC9"


def render_lit(doc, parts, pl, S, tag, box, cast, drawn):
    """A run of parts in one material, each a closed outline lit from the upper left: one diagonal gradient over `box`, a narrow light edge,
    a deeper one away from the light.  cast = (mask of what lies below, shape that throws the contact shadow); drawn = outlines of this material so far."""
    c = S["lit"]
    x0, y0, x1, y1 = box
    fill = doc.lin(f"lit-{tag}", f'gradientUnits="userSpaceOnUse" x1="{f(x0)}" y1="{f(y0)}" x2="{f(x1)}" y2="{f(y1)}"',
                   [(0, mix(c["core"], c["light"], 0.3)), (38, c["core"]), (100, c["shade"])])
    o = []
    if cast:
        mask, shape = cast
        dark, dark2 = S.get("cast") or (S["shadow"], S["shadow2"])
        k = 0.8 * S.get("cast_k", 1.0) * min(getattr(p, "cast_k", 1.0) for p in parts)
        o.append(f'<g mask="{mask}"><g filter="{doc.filt(1.6)}" opacity="{f(0.38 * k)}" transform="translate(1.4 2.4)">{shape.all_els(dark)}</g>'
                 f'<g filter="{doc.filt(0.9)}" opacity="{f(0.34 * k)}" transform="translate(0.7 1.2)">{shape.all_els(dark2)}</g></g>')
    path = lambda poly: poly_d([pl(*p) for p in poly], close=True)
    below, own, whole = [], [], [outline_of(p) for p in parts]
    for i, p in enumerate(parts):
        root, foot = getattr(p, "melted_root", False), S.get("shoe") and getattr(p, "shoe", None)
        poly = outline_of(p)
        if foot and foot["sole"]:
            # the sole is the whole shoe and the upper ends above it, so no dark hairline shows along the ground (spec 12.10)
            o.append(f'<path d="{path(poly)}" fill="{SOLE}" />')
            nx, ny = foot["n"]
            top = foot["base"] - foot["sole"]
            poly = [(x - nx * max(0.0, nx * x + ny * y - top), y - ny * max(0.0, nx * x + ny * y - top)) for x, y in poly]
        d = path(poly)
        if p.cast and own and not root and not getattr(p, "free", False):
            under = doc.mask(f"below-{tag}-{i}", "".join(f'<path d="{q}" fill="#FFFFFF" />' for q in own))
            o.append(f'<g mask="{under}"><path d="{d}" transform="translate(1 2)" fill="{S["shadow"]}" fill-opacity="0.42" filter="{doc.filt(1.3)}" /></g>')
        o.append(f'<path d="{d}" fill="{fill}" />')
        if not root or getattr(p, "one", False):
            r = pl.r(min(1.0, 0.24 * min(q[2] for q in p.pts)) if p.kind == "chain" else 1.0)
            # where a part grows out of one below it there is no edge; an arm across the body keeps its own
            hidden = [] if getattr(p, "arm", False) and not getattr(p, "free", False) else drawn + below
            if getattr(p, "one", False):   # these parts are one form, whichever of them is on top
                hidden = drawn + whole[:i] + whole[i + 1:]
            boxes = [(min(q[0] for q in b), min(q[1] for q in b), max(q[0] for q in b), max(q[1] for q in b), b) for b in hidden]
            world = [pl(*q) for q in poly]
            back = {w: q for w, q in zip(world, poly)}

            def skip(w):
                x, y = back[w]
                # the inside of a bent elbow or knee, where the outline crosses itself
                if p.kind == "chain" and any(math.dist((x, y), q[:2]) < 0.9 * q[2] for q in p.pts):
                    return True
                # nor where the shoulder covers the start of the arm: the edge would end in a cut there
                if getattr(p, "arm", False) and math.dist((x, y), p.pts[0][:2]) < 1.5 * p.pts[0][2]:
                    return True
                if any(math.dist((x, y), q) < 3 for q in getattr(p, "under", ())):
                    return True
                return any(a <= x <= e and b <= y <= g and _inside((x, y), b_) for a, b, e, g, b_ in boxes)
            inner = L_.edges(world, c["light"], c["deep"], doc.filt, r, 0.6, 0.45, skip)
            hem, line = getattr(p, "hem", None), None
            if hem:
                line = hem
            elif getattr(p, "cuff", False):
                (ax, ay, _), (bx, by, br) = p.pts[-2], p.pts[-1]
                n = math.dist((ax, ay), (bx, by))
                ux, uy = (bx - ax) / n, (by - ay) / n
                at = lambda q, v: (bx + ux * v * br - uy * q * br, by + uy * v * br + ux * q * br)
                line = [at(-1.1, -0.24), at(0, -0.1), at(1.1, -0.24)]
            if line:
                inner += (f'<path d="{cr_d([pl(*q) for q in line], False)}" fill="none" stroke="{c["deep"]}" stroke-opacity="0.5" '
                          f'stroke-width="{f(max(0.8, pl.r(0.8)))}" />')
            if foot:
                cx, cy, rx, ry, rot = foot["cap"]
                X, Y = pl(cx, cy)
                inner += (f'<ellipse cx="{f(X)}" cy="{f(Y)}" rx="{f(pl.r(rx))}" ry="{f(pl.r(ry))}" transform="rotate({f(pl.ang(rot))} {f(X)} {f(Y)})" '
                          f'fill="{mix(c["core"], c["light"], 0.42)}" />')
            if inner:
                o.append(f'<g clip-path="{doc.clip(f"clip-{tag}-{i}", f'<path d="{d}" />')}">{inner}</g>')
        below.append(poly)
        own.append(d)
    drawn += below
    return o


SHARED_BOX_SKIP = ("skin", "skin2", "shoe", "glove")


class Figure:
    def __init__(self, tone="", gender="person", flip=False, shirt=None, pants=None, hair=None, style=None,
                 beard=False, shoe_ramp="slate", head_s=0.8, tone2=None):
        d = GENDER_DEF[gender]
        self.tone, self.gender, self.flip = tone, gender, flip
        self.tone2 = tone if tone2 is None else tone2
        self.mats = {"skin": skin_pal(tone), "shirt": ramp_pal(shirt or d["shirt"]), "pants": ramp_pal(pants or d["pants"]),
                     "shoe": dict(ramp_pal(shoe_ramp), shoe=True), "skin2": skin_pal(self.tone2)}
        self.hair, self.style = hair or d["hair"], style or d["style"]
        self.beard = beard
        self.items = []
        self.head = None
        self.head_s = head_s
        self.extra = []

    def mat(self, name, pal):
        self.mats[name] = pal

    def seg(self, mat, *parts):
        self.items.append(("seg", mat, list(parts)))

    def prop(self, fn, pts=()):
        self.items.append(("fn", fn, list(pts)))

    def place_head(self, cx, cy, tilt=0.0, look=0.0, mouth="smile", eyes="open", brows=None, s=None, hat=None, hide_hair=False,
                   extra=None, hair=None, style=None, beard=None, shirt=None, top=0.0, second=False, layer=None, no_ear=0,
                   face=None, part=1):
        self.items.append(("head", dict(cx=cx, cy=cy, tilt=tilt, look=look, mouth=mouth, eyes=eyes, brows=brows,
                                         s=s or self.head_s, hat=hat, hide_hair=hide_hair, extra=extra, hair=hair, style=style,
                                         beard=beard, top=top, second=second, layer=layer, no_ear=no_ear, face=face, part=part), []))

    # ------------------------------------------------------------ fitting
    def place_bust_head(self, cx, cy, s=1.2, **kw):
        """Head of a bust: returns a callable that adds everything but the back hair, which goes in now, behind the torso."""
        self.place_head(cx, cy, s=s, layer="back", **kw)
        return lambda: self.place_head(cx, cy, s=s, layer="front", **kw)

    def _all_parts(self):
        ps = []
        for kind, a, pts in self.items:
            if kind == "seg":
                ps += pts if isinstance(pts, list) else []
                ps += []
            if kind == "fn":
                ps += [ell(x, y, 2.4, 2.4) for x, y in pts]
            if kind == "head":
                h = a
                s = h["s"]
                ky = 1.0
                ps.append(ell(h["cx"], h["cy"] - 3.0 * s, 17.5 * s, 24.5 * s + 1.5, 0))
                if self.style in ("long",) and not h["hide_hair"]:
                    ps.append(ell(h["cx"], h["cy"] + 4 * s, 21.0 * s, 24 * s, 0))
        return ps

    def parts_flat(self):
        out = []
        for kind, a, pts in self.items:
            if kind == "seg":
                out += pts
        return out

    def _tuck_shoes(self):
        """A trouser leg hangs over its shoe: the shoe goes just before the leg that ends in it, and the leg gets a straight hem.  A shoe on
        top of the leg shows its collar as a ledge."""
        for it in [i for i in self.items if i[0] == "seg" and i[1] == "shoe"]:
            for foot in [p for p in it[2] if getattr(p, "shoe", None)]:
                legs = [(math.dist(c.pts[-1][:2], foot.shoe["heel"]), j, c) for j, jt in enumerate(self.items) if jt[0] == "seg" and jt[1] in ("pants", "pants2", "farpants")
                        for c in jt[2] if c.kind == "chain" and len(c.pts) > 2 and getattr(c, "tube", True)]
                near = min(legs, key=lambda q: q[0], default=None)
                if near and near[0] < 7:
                    near[2].trouser = True
                    it[2].remove(foot)
                    self.items.insert(near[1], ("seg", "shoe", [foot]))
        self.items = [i for i in self.items if not (i[0] == "seg" and not i[2])]

    def _attach_limbs(self):
        """Limb attachment pass (spec 15.7).  Every placeholder hand is matched to the arm chain that ends at it (the
        nearest chain end drawn earlier); the hand becomes a mitten along the forearm, moved to just BEFORE that arm so
        the sleeve covers its root, and the arm's shoulder end is melted into the torso."""
        self._tuck_shoes()
        moves, melts = [], []
        head = next(((h["cx"], h["cy"]) for kind, h, _ in self.items if kind == "head"), None)
        for k, it in enumerate(self.items):
            if it[0] != "seg":
                continue
            for h in [p for p in it[2] if getattr(p, "hand", False) and p.kind == "ell"]:
                hx, hy, hr = h.pts[0], h.pts[1], h.pts[2]
                best = None
                for j in range(k - 1, -1, -1):
                    jt = self.items[j]
                    if jt[0] != "seg":
                        continue
                    for c in jt[2]:
                        if c.kind != "chain" or getattr(c, "hand", False) or len(c.pts) < 2:
                            continue
                        ex, ey, er = c.pts[-1]
                        dd = math.hypot(ex - hx, ey - hy)
                        if dd <= hr + 3.5 and (best is None or dd < best[0] - 0.5):
                            best = (dd, jt, c)
                    if best is not None:
                        break
                if best is None:
                    continue
                _, jt, c = best
                ex, ey, er = c.pts[-1]
                px, py, _ = c.pts[-2]
                it[2].remove(h)
                r = max(hr, er * 0.98)
                # a hanging hand has its thumb in front; any other turns it to the face
                to = (-1, 0) if ey - py > abs(ex - px) or not head else (head[0] - ex, head[1] - ey)
                moves.append((jt, ("seg", it[1], mitten((ex, ey), (px, py), r, to))))
                c.cuff = jt[1].startswith("shirt")
                melts.append((jt, c))
        for jt, c in melts:
            if c in jt[2] and len(c.pts) >= 3:
                i = jt[2].index(c)
                ml = melt_limb(c)
                c._split = ml[0]
                ml[0].cuff = c.cuff
                jt[2][i:i + 1] = ml
        for (jt, hand_item), (_, c) in zip(moves, melts):
            # the hand goes directly under ITS arm: split the arm's seg so a second arm in the same seg still covers
            # nothing but its own hand (two hands meeting overhead stay visible)
            first = getattr(c, "_split", c)
            j, cut = next((j, i) for j, it in enumerate(self.items) if it[0] == "seg"
                          for i, p in enumerate(it[2]) if p is first)
            it = self.items[j]
            self.items[j:j + 1] = [("seg", it[1], it[2][:cut]), hand_item, ("seg", it[1], it[2][cut:])]
        self.items = [it for it in self.items if not (it[0] == "seg" and not it[2])]
        # an arm that leaves the body at the shoulder is one form with it; only an arm across the body lies on top and casts a shadow
        for mat in ("shirt", "shirt2"):
            parts = [p for it in self.items if it[0] == "seg" and it[1] == mat for p in it[2]]
            bodies = [outline_of(p) for p in parts if getattr(p, "hem", None)]
            for p in parts:
                if getattr(p, "arm", False) and bodies:
                    (ax, ay, _), (bx, by, _) = p.pts[0], p.pts[-1]
                    off = lambda q: abs((bx - ax) * (q[1] - ay) - (by - ay) * (q[0] - ax)) / (math.dist((ax, ay), (bx, by)) or 1)
                    elbow = max(p.pts, key=off)
                    p.free = not any(_inside(q[:2], b) for b in bodies for q in (elbow if off(elbow) > 1 else p.pts[len(p.pts) // 2], p.pts[-1]))

    def build(self, doc, box=(11, 10, 116, 117), maxsc=1.0, center=(63.5, 63.5), sc=None):
        for kind, a, pts in self.items:
            if kind == "seg" and a in LIMB_MATS:
                shape_limbs(a, pts)
        shape_shoes(self.items)
        self._attach_limbs()
        ps = self.parts_flat()
        for kind, a, pts in self.items:
            if kind == "fn":
                ps += [ell(x, y, 2.4, 2.4) for x, y in pts]
            if kind == "head":
                s = a["s"]
                ps.append(ell(a["cx"], a["cy"] - 3.0 * s - a["top"] * s / 2, 17.5 * s, 24.5 * s + 1.5 + a["top"] * s / 2, 0))
                if self.style == "long" and not a["hide_hair"]:
                    ps.append(ell(a["cx"], a["cy"] + 4 * s, 21.0 * s, 24 * s, 0))
        pl = fit_place(ps, 0.0, self.flip, box, maxsc, center, sc)
        self.pl = pl
        # one garment = one gradient box (spec 15.7): a sleeve drawn in its own run shades exactly like the torso it grows
        # from, so its melted shoulder root is invisible.  Skin, shoes and gloves keep per-run boxes (small round volumes).
        matbox = {}
        for kind, a, pts in self.items:
            if kind == "seg" and a not in SHARED_BOX_SKIP:
                b = SkinShape(pts, pl).bbox
                o = matbox.get(a, b)
                matbox[a] = (min(o[0], b[0]), min(o[1], b[1]), max(o[2], b[2]), max(o[3], b[3]))
        out = []
        under_els = []
        cool, drawn = [], {}
        run_mat, run_parts = None, []
        n = [0]

        def flush():
            nonlocal run_mat, run_parts
            if run_parts:
                n[0] += 1
                sh = SkinShape(run_parts, pl)
                casters = [p for p in run_parts if not getattr(p, "melted_root", False) and not getattr(p, "free", False)]
                ssh = SkinShape(casters, pl) if casters else None
                # Spec 12.8: no floating whole-glyph drop shadow; cast shadows ONLY onto layers already drawn beneath
                smask = doc.mask(f"under-{n[0]}", "".join(under_els)) if under_els else None
                pal = self.mats[run_mat]
                if run_mat in ("skin", "skin2"):
                    # spec 12.8: the orange shade of a hand glows on plum or violet trousers, so it takes theirs
                    hands = [p for p in run_parts if getattr(p, "hand", False)]
                    cloth = next((c for c, q in cool if any(_meets(h, q) for h in hands)), None)
                    if cloth:
                        pal = dict(pal, cast=(cloth["shadow"], cloth["shadow2"]))
                elif run_mat in ("pants", "pants2") and self.mats[run_mat]["shadow"][1:3] < self.mats[run_mat]["shadow"][5:7]:
                    cool.extend((self.mats[run_mat], p) for p in run_parts)
                out.extend(render_lit(doc, run_parts, pl, pal, f"r{n[0]}", matbox.get(run_mat) or sh.bbox, smask and ssh and (smask, ssh), drawn.setdefault(run_mat, [])))
                under_els.extend(f'<path d="{poly_d([pl(*q) for q in outline_of(p)], close=True)}" fill="#FFFFFF" />' for p in run_parts)
            run_mat, run_parts = None, []

        for kind, a, pts in self.items:
            if kind == "seg":
                if a != run_mat:
                    flush()
                    run_mat = a
                run_parts += pts
            else:
                flush()
                if kind == "fn":
                    out.extend(a(doc, pl))
                elif kind == "head":
                    out.append(self._head_xml(doc, pl, a))
                    if a.get("layer") == "back":
                        continue
                    hcx, hcy = pl(a["cx"], a["cy"])
                    hs = a["s"] * pl.sc
                    htilt = -a["tilt"] if pl.mirror else a["tilt"]
                    t = f' transform="rotate({f(htilt)} {f(hcx)} {f(hcy)})"' if abs(htilt) > 0.01 else ""
                    under_els.append(f'<ellipse cx="{f(hcx)}" cy="{f(hcy)}" rx="{f(17.5 * hs)}" ry="{f(21.5 * hs)}"{t} fill="#FFFFFF" />')
        flush()
        return out

    # ------------------------------------------------------------ head
    @staticmethod
    def _fullbody_back_hair(style, look):
        """Back-hair silhouette in unit-head coords that frames top/sides/back cleanly WITHOUT dropping under the chin (y=21)."""
        if abs(look) >= 0.35:
            # Side-profile: face looks toward sign(look); hair frames crown & sweeps behind the back of the head (bk = -sign(look))
            bk = 1.0 if look < 0 else -1.0
            if style == "long":
                return (f"M {f(-bk * 17.8)} -2 C {f(-bk * 18.6)} -19.5 {f(-bk * 10.5)} -27.8 0 -27.8 "
                        f"C {f(bk * 12.2)} -27.8 {f(bk * 21.4)} -20.2 {f(bk * 21.8)} -3 "
                        f"C {f(bk * 22.4)} 9 {f(bk * 23.0)} 20 {f(bk * 18.6)} 25.5 "
                        f"C {f(bk * 14.5)} 28.5 {f(bk * 9.5)} 25.0 {f(bk * 7.8)} 17.5 "
                        f"C {f(bk * 5.0)} 11.5 {f(-bk * 6.0)} 10.0 {f(-bk * 14.5)} 6.0 "
                        f"C {f(-bk * 16.8)} 4.0 {f(-bk * 17.6)} 1.0 {f(-bk * 17.8)} -2 Z")
            # bob side-profile: neat rounded nape behind the back of the head, clear of the chin
            return (f"M {f(-bk * 17.8)} -2 C {f(-bk * 18.4)} -19.5 {f(-bk * 10.5)} -27.6 0 -27.6 "
                    f"C {f(bk * 12.0)} -27.6 {f(bk * 20.6)} -20.0 {f(bk * 20.6)} -3 "
                    f"C {f(bk * 20.6)} 7.5 {f(bk * 19.2)} 14.8 {f(bk * 14.8)} 17.8 "
                    f"C {f(bk * 10.5)} 19.8 {f(bk * 5.5)} 16.5 {f(bk * 2.0)} 12.5 "
                    f"C {f(-bk * 4.5)} 10.5 {f(-bk * 12.0)} 9.0 {f(-bk * 16.0)} 4.0 "
                    f"C {f(-bk * 17.4)} 2.0 {f(-bk * 17.8)} 0 {f(-bk * 17.8)} -2 Z")
        # Front-facing: symmetric top & side framing with a high concave arch behind the jaw (center y=11 << chin y=21)
        if style == "long":
            return ("M -20.8 -4 C -20.4 -20.6 -11.6 -27.8 0 -27.8 C 11.6 -27.8 20.4 -20.6 20.8 -4 "
                    "C 21.6 9 22.8 19.5 19.8 25.5 C 17.6 28.5 13.8 27.5 12.4 22.5 "
                    "C 10.6 16.0 6.5 11.5 0 11.5 C -6.5 11.5 -10.6 16.0 -12.4 22.5 "
                    "C -13.8 27.5 -17.6 28.5 -19.8 25.5 C -22.8 19.5 -21.6 9 -20.8 -4 Z")
        # Front-facing bob: frames ears & upper cheeks, arches cleanly up behind the jaw (ZERO ring under chin!)
        return ("M -19.8 -3.5 C -19.4 -20.4 -11.4 -27.6 0 -27.6 C 11.4 -27.6 19.4 -20.4 19.8 -3.5 "
                "C 20.2 5.5 20.4 12.8 18.0 16.8 C 15.8 19.6 12.2 18.8 10.6 15.2 "
                "C 8.2 11.5 4.8 10.5 0 10.5 C -4.8 10.5 -8.2 11.5 -10.6 15.2 "
                "C -12.2 18.8 -15.8 19.6 -18.0 16.8 C -20.4 12.8 -20.2 5.5 -19.8 -3.5 Z")

    @staticmethod
    def _hair_under_hat(style, look):
        """Hair that comes out from under a cap or helmet, unit-head coords: it starts inside the hat, leaves flush with the
        hat's edge and hangs behind the ear.  A full hairstyle behind a hat shows as a loose crescent beside the dome."""
        s = -1.0 if look > 0 else 1.0
        d = {"long": "M 8 -8 L 18.2 -3 C 19.8 4 21.4 13 20.6 20 C 20 26.4 15.6 28 12.4 25 C 9.6 22 9 16 6 12 Z",
             "bob": "M 8 -8 L 18.2 -3 C 19.4 3 20.2 10 18.8 14.6 C 17.2 18.8 12.6 18.6 9.6 15.4 L 4 8 Z",
             "short": "M 8 -8 L 18.0 -3 C 18.4 2 18 7 16.2 11 C 15 13.4 12.6 13 11 11 L 4 4 Z"}[style]
        return C.map_path(d, lambda x, y: (s * x, y))

    def _head_xml(self, doc, pl, h):
        cx, cy = pl(h["cx"], h["cy"])
        s = h["s"] * pl.sc
        tilt = -h["tilt"] if pl.mirror else h["tilt"]
        look = -h["look"] if pl.mirror else h["look"]
        tn = self.tone2 if h.get("second") else self.tone
        skin = "yellow" if tn == "" else TONE_CP[tn]
        d = self.gender
        style = "none" if h["hide_hair"] else (h["style"] or self.style)
        a = C.Actor(doc, cx=cx, cy=cy, s=s, kind="adult", skin=skin, hair=h["hair"] or self.hair, style=style,
                    beard=self.beard if h["beard"] is None else h["beard"],
                    shirt="blue", collar="none", gender=d, eyes=False, smile=False, tilt=tilt, face=h["face"], part=h["part"])
        under_hat = getattr(h["hat"], "covers_hair", False) and style in ("short", "bob", "long")
        a.hide_hair = h["hide_hair"] or under_hat
        a.hide_ears = getattr(h["hat"], "covers_ears", False)
        # goggle lenses are smaller than the eyes behind them: drawn eyes would show below the frame
        eyes = "hidden" if getattr(h["hat"], "covers_eyes", False) else h["eyes"]
        a.brows = not getattr(h["hat"], "covers_brows", False)
        a.add("face", face_xml(a, look, h["mouth"], eyes, h["brows"]))
        if h.get("extra"):
            a.add("front", h["extra"](a, pl))
        if h["hat"]:
            a.add("hat", h["hat"](a, pl))
        a.build()
        a.parts["torso"] = []
        a.parts["neck"] = []
        if h["no_ear"]:   # -1 / 1: the ear on this side is pressed against another head
            del a.parts["ears"][0 if h["no_ear"] * (-1 if pl.mirror else 1) < 0 else 1]
        # Replace chin-wrapping core back_bob/back_long with clean chin-free full-body back-hair
        if under_hat:
            a.parts["back"] = [a.path(self._hair_under_hat(style, look), a.hair_fill(reach=32), head=True)]
        elif not h["hide_hair"] and style in ("bob", "long"):
            hf = a.hair_fill(reach=36 if style == "long" else 32)
            a.parts["back"] = [a.path(C.HAIR_PATHS[f"back_{style}"] if h.get("layer") else self._fullbody_back_hair(style, look), hf, head=True)]
        if h.get("layer"):
            for k in a.parts:
                if (k == "back") != (h["layer"] == "back"):
                    a.parts[k] = []
        return a.render()


def open_mouth_xml(a, sh, kind):
    """Open mouths at figure scale: 'grin' is a wide smile with an upper tooth band and a tongue, 'open' a smaller round one with
    only the tongue, 'grit' two clenched rows of teeth."""
    d = a.doc
    hw, y, _, _ = a.g["smile"]
    if kind == "grit":
        w, t, b = hw * 1.12, y - 1.6, y + 5.0
        c = (f"M {sh - w} {t + 2.2} C {sh - w} {t + 0.4} {sh - w + 1} {t} {sh - w + 2.4} {t} L {sh + w - 2.4} {t} C {sh + w - 1} {t} {sh + w} {t + 0.4} {sh + w} {t + 2.2} "
             f"L {sh + w} {b - 2.2} C {sh + w} {b - 0.4} {sh + w - 1} {b} {sh + w - 2.4} {b} L {sh - w + 2.4} {b} C {sh - w + 1} {b} {sh - w} {b - 0.4} {sh - w} {b - 2.2} Z")
        mid = (t + b) / 2
        bars = f"M {sh - w} {mid} L {sh + w} {mid} " + " ".join(f"M {sh + x} {t} L {sh + x} {b}" for x in (-2.9, 0, 2.9))
        clip = d.clip(f"clip-mouth-{a.u}", f'<path d="{a.h(c)}" />')
        return (f'<path d="{a.h(c)}" fill="#FFFFFF" /><g clip-path="{clip}"><path d="{a.h(bars)}" fill="none" stroke="#A7B2DB" stroke-width="{f(0.7 * a.s)}" /></g>'
                f'<path d="{a.h(c)}" fill="none" stroke="{C.PLUM}" stroke-width="{f(1.5 * a.s)}" />')
    w, t, dep = (hw * 1.26, y - 2.2, 9.6) if kind == "grin" else (hw * 0.72, y - 1.2, 7.6)
    top = f"C {sh - w * 0.4} {t + 0.9} {sh + w * 0.4} {t + 0.9}"
    c = (f"M {sh - w + 0.9} {t} {top} {sh + w - 0.9} {t} C {sh + w + 0.3} {t - 0.1} {sh + w + 0.5} {t + 0.7} {sh + w + 0.3} {t + 1.6} "
         f"C {sh + w - 0.4} {t + dep * 0.72} {sh + w * 0.52} {t + dep} {sh} {t + dep} C {sh - w * 0.52} {t + dep} {sh - w + 0.4} {t + dep * 0.72} {sh - w - 0.3} {t + 1.6} "
         f"C {sh - w - 0.5} {t + 0.7} {sh - w - 0.3} {t - 0.1} {sh - w + 0.9} {t} Z")
    clip = d.clip(f"clip-mouth-{a.u}", f'<path d="{a.h(c)}" />')
    tg = d.linear("mouth-tongue", 0.5, 0, 0.5, 1, [(0, "#FFA595"), (100, "#EE6058")], user=False)
    teeth = f"M {sh - w - 1} {t - 1} L {sh + w + 1} {t - 1} L {sh + w + 1} {t + 2.5} C {sh + w * 0.4} {t + 3.7} {sh - w * 0.4} {t + 3.7} {sh - w - 1} {t + 2.5} Z"
    return (f'<path d="{a.h(c)}" fill="{C.INK["plumTop"]}" /><g clip-path="{clip}">' + a.ell(sh, t + dep + 0.3, w * 0.6, dep * 0.42, tg, head=True)
            + (f'<path d="{a.h(teeth)}" fill="#FFFFFF" />' if kind == "grin" else "")
            # the lip line goes over teeth and tongue, so both sit inside the mouth (rubric R10, spec 14.2)
            + f'<path d="{a.h(c)}" fill="none" stroke="{C.PLUM}" stroke-width="{f(2.3 * a.s)}" stroke-linejoin="round" /></g>')


def face_xml(a, look=0.0, mouth="smile", eyes="open", brows=None):
    d = a.doc
    ex, ey, rx, ry = a.g["eye"]
    hw, y, dep, w = a.g["smile"]
    sh = look * 5.0
    ink = a.ink
    out = []
    if eyes == "hidden":
        pass
    elif eyes == "closed":
        sw = 1.9 * a.s
        out.append("".join(f'<path d="{a.h(f"M {sg * ex + sh - 2.8} {ey + 0.8} Q {sg * ex + sh} {ey - 2.6} {sg * ex + sh + 2.8} {ey + 0.8}")}" fill="none" stroke="{ink}" stroke-width="{f(sw)}" stroke-linecap="round" />' for sg in (-1, 1)))
    elif eyes == "down":
        sw = 1.9 * a.s
        out.append("".join(f'<path d="{a.h(f"M {sg * ex + sh - 2.8} {ey - 0.6} Q {sg * ex + sh} {ey + 2.8} {sg * ex + sh + 2.8} {ey - 0.6}")}" fill="none" stroke="{ink}" stroke-width="{f(sw)}" stroke-linecap="round" />' for sg in (-1, 1)))
    else:
        out.append(a.eye(-ex + sh) + a.eye(ex + sh) + (a.neutral_brows(sh) if a.brows and not brows else ""))
    if brows:
        sw = f((2.5 if brows == "furious" else 1.7) * a.s)
        for sg in (-1, 1):
            bx = sg * ex + sh
            if brows == "worried":
                d_ = f"M {bx + sg * 3.6} {ey - 5.0} L {bx - sg * 3.0} {ey - 7.8}"
            elif brows == "angry":
                d_ = f"M {bx - sg * 3.0} {ey - 5.0} L {bx + sg * 3.6} {ey - 7.6}"
            elif brows == "furious":
                d_ = f"M {bx - sg * 3.4} {ey - 4.4} L {bx + sg * 3.0} {ey - 8.6}"
            elif brows == "raised":
                d_ = f"M {bx - 3.2} {ey - 7.6} Q {bx} {ey - 9.4} {bx + 3.2} {ey - 7.6}"
            else:
                d_ = f"M {bx - 3.2} {ey - 6.4} L {bx + 3.2} {ey - 6.4}"
            out.append(f'<path d="{a.h(d_)}" fill="none" stroke="{ink}" stroke-width="{sw}" stroke-linecap="round" />')
    sw = f(w * a.s)
    m = mouth
    if m == "none":
        return "".join(out)
    if m == "smile":
        dd = a.smile_d(sh)
    elif m == "frown":
        dd = f"M {-hw * 0.85 + sh} {y + 3.4} Q {sh} {y - dep * 0.8 + 1.2} {hw * 0.85 + sh} {y + 3.4}"
    elif m == "flat":
        dd = f"M {-hw * 0.8 + sh} {y + 1.6} L {hw * 0.8 + sh} {y + 1.6}"
    elif m == "smirk":
        dd = f"M {-hw * 0.8 + sh} {y + 1.6} Q {sh + hw * 0.1} {y + dep} {hw * 1.0 + sh} {y - 0.8}"
    elif m == "scowl":
        dd = f"M {-hw * 0.95 + sh} {y + 4.2} Q {sh} {y - 3.4} {hw * 0.95 + sh} {y + 4.2}"
    elif m == "pout":
        dd = f"M {-hw * 0.55 + sh} {y + 3.0} Q {sh} {y - 0.8} {hw * 0.55 + sh} {y + 3.0}"
    elif m in ("open", "grin", "grit"):
        out.append(open_mouth_xml(a, sh, m))
        return "".join(out)
    else:
        dd = f"M {-hw + sh} {y} Q {sh} {y + dep} {hw + sh} {y}"
    out.append(f'<path d="{a.h(dd)}" fill="none" stroke="{ink}" stroke-width="{sw}" stroke-linecap="round" />')
    return "".join(out)


# ------------------------------------------------------------------ prop helpers (world drawing from local points)
def prop_solid(tag, pts_local, ramp, close=True, smooth=False, tension=1.0, shadow=False, **kw):
    def fn(doc, pl):
        W = [pl(*p) for p in pts_local]
        d = cr_d(W, True, tension) if smooth else poly_d(W, close=True)
        xs, ys = [p[0] for p in W], [p[1] for p in W]
        return solid(doc, tag, d, (min(xs), min(ys), max(xs), max(ys)), ramp, shadow=shadow, **kw)
    return fn


def prop_capsule(tag, a, b, r, ramp, shadow=False, **kw):
    def fn(doc, pl):
        A, B = pl(*a), pl(*b)
        R = pl.r(r)
        d = tcap_d(A, R, B, R)
        return solid(doc, tag, d, (min(A[0], B[0]) - R, min(A[1], B[1]) - R, max(A[0], B[0]) + R, max(A[1], B[1]) + R), ramp, shadow=shadow, **kw)
    return fn


def prop_circle(tag, c, r, ramp, shadow=False, **kw):
    def fn(doc, pl):
        C_ = pl(*c)
        R = pl.r(r)
        d = f"M {f(C_[0] - R)} {f(C_[1])} A {f(R)} {f(R)} 0 1 0 {f(C_[0] + R)} {f(C_[1])} A {f(R)} {f(R)} 0 1 0 {f(C_[0] - R)} {f(C_[1])} Z"
        return solid(doc, tag, d, (C_[0] - R, C_[1] - R, C_[0] + R, C_[1] + R), ramp, shadow=shadow, **kw)
    return fn


def prop_ring(tag, c, r, w, ramp_color="#3B1A2E", op=1.0, shadow=False):
    """Tyre/hoop: stroked circle."""
    def fn(doc, pl):
        C_ = pl(*c)
        R = pl.r(r)
        out = []
        if shadow:
            out.append(f'<circle cx="{f(C_[0])}" cy="{f(C_[1])}" r="{f(R)}" transform="translate(1.0 1.8)" fill="none" stroke="#5A658A" stroke-opacity="0.3" stroke-width="{f(pl.r(w))}" filter="{doc.filt(1.4)}" />')
        out.append(f'<circle cx="{f(C_[0])}" cy="{f(C_[1])}" r="{f(R)}" fill="none" stroke="{ramp_color}" stroke-opacity="{op}" stroke-width="{f(pl.r(w))}" />')
        return out
    return fn


def prop_line(tag, pts, width, color, op=1.0, smooth=False, shadow=False, cap="round"):
    def fn(doc, pl):
        W = [pl(*p) for p in pts]
        d = poly_d(W) if not smooth else cr_d(W, closed=False)
        out = []
        if shadow:
            out.append(f'<path d="{d}" transform="translate(0.9 1.6)" fill="none" stroke="#5A658A" stroke-opacity="0.26" stroke-width="{f(pl.r(width))}" stroke-linecap="{cap}" stroke-linejoin="round" filter="{doc.filt(1.3)}" />')
        out.append(f'<path d="{d}" fill="none" stroke="{color}" stroke-opacity="{op}" stroke-width="{f(pl.r(width))}" stroke-linecap="{cap}" stroke-linejoin="round" />')
        return out
    return fn


def multi(*fns):
    def fn(doc, pl):
        out = []
        for g in fns:
            out += g(doc, pl)
        return out
    return fn
