"""Full-body mammals, left-facing (39)."""
from animals.kit import *
from reg import sym

# Custom ramps for quadrupeds (depth-recessed far legs, warm horns, crisp white/cream coats)
RAMP_GOLD_HORN = dict(highlight="#FFF0A6", core="#F0B240", falloff="#C47B1A", deep="#7A440C", bounce="#FFD678")
RAMP_RHINO_HORN = dict(highlight="#FAF4E8", core="#D6CCB8", falloff="#9E9484", deep="#5E564B", bounce="#E6DEC8")
RAMP_CAMEL_SAND = dict(highlight="#FFEEC4", core="#E6B86E", falloff="#BF8440", deep="#7D4920", bounce="#F5CC8A")
RAMP_LLAMA_WOOL = dict(highlight="#FFF4E2", core="#ECD5B2", falloff="#CCA87C", deep="#8F6A46", bounce="#F5E0C2")
RAMP_BEAVER_TOOTH = dict(highlight="#FFFBF0", core="#F0E2C4", falloff="#C9B288", deep="#87704E", bounce="#F7ECD4")
RAMP_SLOTH_CLAW = dict(highlight="#DFD4C4", core="#AD9D88", falloff="#7A6B5A", deep="#4A3F36", bounce="#C4B6A4")
RAMP_BADGER_COAT = dict(highlight="#C8D0E4", core="#8B95B2", falloff="#5D6682", deep="#33384D", bounce="#A4AECB")
RAMP_RHINO_BELLY = dict(highlight="#DDE3F6", core="#CBD3EC", falloff="#AAB5D8", deep="#6B76A0", bounce="#B8C4F0")
RAMP_HIPPO_BELLY = dict(highlight="#D3CBEA", core="#BCB2DA", falloff="#9A8FC0", deep="#5A4E82", bounce="#C0A8DC")
RAMP_OX_MUZZLE = dict(highlight="#FFD8C8", core="#E29E8A", falloff="#B86B5B", deep="#753B36", bounce="#F2B8A6")

# Auto-derived darkened far-leg ramp table for clean 3D depth separation on all quadrupeds
_FAR_MAP = {
    "brown": dict(highlight="#B07452", core="#7D432C", falloff="#54281D", deep="#331512", bounce="#94593C"),
    "wood": dict(highlight="#C49062", core="#945B38", falloff="#693A24", deep="#402016", bounce="#AB744C"),
    "fur_tan": dict(highlight="#D4A468", core="#A86E3B", falloff="#7D4826", deep="#4D2618", bounce="#BF8852"),
    "orange": dict(highlight="#EB9452", core="#CC5B28", falloff="#96331F", deep="#5C1816", bounce="#DE763E"),
    "gold": dict(highlight="#E6B84C", core="#C48520", falloff="#945614", deep="#5C310C", bounce="#D69E36"),
    "yellow": dict(highlight="#EBC648", core="#CC961E", falloff="#996412", deep="#613B0A", bounce="#DEA832"),
    "pink": dict(highlight="#EB8CB8", core="#C9528B", falloff="#962C63", deep="#5E153E", bounce="#DE6DA2"),
    "fur_gray": dict(highlight="#B2BBD6", core="#848FB2", falloff="#5C658A", deep="#333452", bounce="#98A2C4"),
    "rock": dict(highlight="#9EA6C4", core="#707899", falloff="#4B5070", deep="#282942", bounce="#848CAE"),
    "fur_dark": dict(highlight="#6A5A85", core="#42325C", falloff="#271B3D", deep="#140B21", bounce="#584673"),
    "white_fur": dict(highlight="#D6DCF0", core="#B3BEDE", falloff="#8694BF", deep="#54628F", bounce="#9CA8D4"),
    "pearl": dict(highlight="#D6DCF0", core="#B3BEDE", falloff="#8694BF", deep="#54628F", bounce="#9CA8D4"),
    "cream": dict(highlight="#DFC8A2", core="#BDA074", falloff="#91734C", deep="#5C442B", bounce="#CEB48B"),
    "sand": dict(highlight="#D4B07A", core="#AD814C", falloff="#82572E", deep="#4F3019", bounce="#C29A64"),
}


def _far_ramp(fur):
    if isinstance(fur, str) and fur in _FAR_MAP:
        return _FAR_MAP[fur]
    return "rock"


def coat_rim(g, skip=0):
    """Dark-coat rim light narrow enough for 9px legs; skip leaves out the first parts drawn (gold horns stay warm)."""
    parts, g.sh = g.sh, g.sh[skip:]
    rim_all(g, op=0.52, k=(1.4, 1.7), color="#C0CAFF")
    g.sh = parts


def front_leg(x, top, bot, lw, paw=False):
    leg = Shape().fill(rpoly([(x - lw * 0.62, top), (x + lw * 0.62, top), (x + lw * 0.41, bot), (x - lw * 0.41, bot)], lw * 0.28))
    return leg.fill(ell(x - lw * 0.16, bot - lw * 0.1, lw * 0.6, lw * 0.36)) if paw else leg


def barrel_d(cx, cy, rx, ry):
    """Torso with a level back: straight from withers to rump, square at both ends, the belly tucked up a little toward the hind legs.
    An ellipse arches the back and drops the rump, which made every animal look hunched."""
    x0, x1, t, b = cx - rx, cx + rx, cy - ry * 0.9, cy + ry * 0.86
    p = lambda *v: " ".join(f(q) for q in v)
    return (f"M {p(x0, cy)} C {p(x0, cy - ry * 0.55, x0 + rx * 0.14, t, x0 + rx * 0.5, t)} L {p(x1 - rx * 0.62, t)} C {p(x1 - rx * 0.2, t, x1, cy - ry * 0.62, x1, cy + ry * 0.02)} "
            f"C {p(x1, cy + ry * 0.5, x1 - rx * 0.16, b - ry * 0.12, x1 - rx * 0.5, b - ry * 0.1)} L {p(x0 + rx * 0.6, b)} C {p(x0 + rx * 0.18, b, x0, cy + ry * 0.5, x0, cy)} Z")


def hind_d(x, hip, bot, lw):
    """Standing hind leg: full thigh, knee in front, hock behind, then a straight vertical shank under the rump; x is the foot."""
    b, t = lw * 0.41, min(lw, 12)
    y = lambda k: hip + (bot - hip) * k
    # the points above the hip lie inside the torso: they keep the rump contour vertical, without them it bulges at the join
    return smooth_d([(x - b - t * 0.98, hip - 8), (x - b - t * 0.98, hip), (x - b - t * 0.78, y(0.34)), (x - b - t * 0.22, y(0.56)), (x - b + t * 0.04, y(0.7)), (x - b, y(0.96)), (x - b * 0.6, bot),
                     (x + b * 0.6, bot), (x + b, y(0.96)), (x + b + t * 0.02, y(0.8)), (x + b + t * 0.16, y(0.62)), (x + b + t * 0.12, y(0.44)), (x + b + t * 0.18, hip), (x + b, hip - 8)], closed=True)


def hind_leg(x, hip, bot, lw, paw=False):
    leg = Shape().fill(hind_d(x, hip, bot, lw))
    return leg.fill(ell(x - lw * 0.16, bot - lw * 0.1, lw * 0.6, lw * 0.36)) if paw else leg


def silhouette_d(body, head, hr, xs, bot, lw):
    """Head, neck, torso and both near legs as one closed outline, so no joint shows a notch, a bump or a broken hem."""
    bcx, bcy, brx, bry = body
    hx, hy = head
    x0, x1, t, b = bcx - brx, bcx + brx, bcy - bry * 0.9, bcy + bry * 0.86
    p = lambda *v: " ".join(f(q) for q in v)
    # crest: tangent line from the skull to the withers, eased into the level back
    wx = bcx - brx * 0.42
    dist = math.hypot(wx - hx, t - hy)
    a0 = math.degrees(math.atan2(t - hy, wx - hx) - math.acos(min(1, hr / dist))) if dist > hr * 1.05 else -70
    a0 = max(-100, min(-30, a0))
    n0 = arc_pt(hx, hy, hr, a0)
    m = (n0[0] + (wx - n0[0]) * 0.55, n0[1] + (t - n0[1]) * 0.55)
    # throat: leaves the skull under the jaw and turns down into the chest
    n1 = arc_pt(hx, hy, hr, 80)
    lx, ly = xs[0] - lw * 0.5, bcy + bry + 4
    q = (bcx - brx * 0.2, bcy + bry * 0.42)
    k = (x0 - n1[0]) / (q[0] - n1[0])
    if k > 0.05 and n1[1] + (q[1] - n1[1]) * k < bcy - 2:
        cy = n1[1] + (q[1] - n1[1]) * k
        throat = f"C {p(lx, ly - (ly - bcy) * 0.5, x0, bcy + (ly - bcy) * 0.35, x0, bcy)} C {p(x0, bcy - (bcy - cy) * 0.55, n1[0] + (x0 - n1[0]) * 0.6, n1[1] + (cy - n1[1]) * 0.6, *n1)}"
    else:
        throat = f"C {p(lx, ly - (ly - n1[1]) * 0.45, n1[0] + (lx - n1[0]) * 0.75, n1[1] + 1, *n1)}"
    hb, ht = lw * 0.41, min(lw, 12)
    x = xs[3]
    y = lambda v: bcy + (bot - bcy) * v
    back = smooth_d([(x1, bcy), (x + hb + ht * 0.12, y(0.44)), (x + hb + ht * 0.16, y(0.62)), (x + hb + ht * 0.02, y(0.8)), (x + hb, y(0.96)), (x + hb * 0.6, bot)], move=False)
    front = smooth_d([(x - hb * 0.6, bot), (x - hb, y(0.96)), (x - hb + ht * 0.04, y(0.7)), (x - hb - ht * 0.22, y(0.56)), (x - hb - ht * 0.7, bcy + bry * 0.76)], move=False)
    r = lw * 0.24
    return (f"{arc(hx, hy, hr, 80, 360 + a0)} L {p(*m)} Q {p(wx, t, bcx - brx * 0.06, t)} L {p(x1 - brx * 0.62, t)} C {p(x1 - brx * 0.2, t, x1, bcy - bry * 0.62, x1, bcy)} "
            f"{back} L {p(x - hb * 0.6, bot)} {front} L {p(xs[0] + lw * 0.55, b)} L {p(xs[0] + lw * 0.41, bot - r)} Q {p(xs[0] + lw * 0.41, bot, xs[0] + lw * 0.41 - r, bot)} "
            f"L {p(xs[0] - lw * 0.41 + r, bot)} Q {p(xs[0] - lw * 0.41, bot, xs[0] - lw * 0.41, bot - r)} L {p(lx, ly)} {throat} Z")


def belly_d(body, xs, lw, inset=0):
    """Underbelly between the near legs, so each leg stays joined to the flank by its own coat colour. Its lower edge is the belly line of
    silhouette_d(); with an inset it is the hole to cut in the coat, which ends inside the patch so no dark hairline shows below it (12.10)."""
    bcx, bcy, brx, bry = body
    x0, x1 = min(xs) + lw * 0.45, max(xs) - lw * 0.95
    cx, cy, rx, ry = (x0 + x1) / 2, bcy + bry * 0.98, (x1 - x0) / 2 - inset, bry * 0.5 - inset
    ax, ay = xs[0] + lw * 0.55, bcy + bry * 0.86
    bx, by = xs[3] - lw * 0.41 - min(lw, 12) * 0.7, bcy + bry * 0.76
    k = (by - ay) / (bx - ax)
    # where the belly line cuts the ellipse
    c = ay + k * (cx - ax) - cy
    qa, qb, qc = 1 / rx ** 2 + (k / ry) ** 2, 2 * k * c / ry ** 2, (c / ry) ** 2 - 1
    r_ = math.sqrt(qb * qb - 4 * qa * qc)
    ends = [(u, c + k * u) for u in ((-qb - r_) / (2 * qa), (-qb + r_) / (2 * qa))]
    a0, a1 = (math.degrees(math.atan2(v / ry, u / rx)) % 360 for u, v in ends)
    drop = f" L {f(cx + ends[1][0])} {f(cy + ends[1][1] + 3)} L {f(cx + ends[0][0])} {f(cy + ends[0][1] + 3)}" if inset else ""
    return arc(cx, cy, rx, a0, a1, ry=ry) + drop + " Z"


def quad(g, fur, belly=None, body=(72, 62, 34, 22), leg=34, lw=11, hoof=None, head=None, hr=16, neck=None,
         snout=None, ear=None, tail=None, eye=True, nose_c="plum", far=None, legx=None, sh_ground=True, hem=None,
         paws=False, extra_body=None, rim=False, hoof_col=None):
    bcx, bcy, brx, bry = body
    ybot = min(bcy + bry - 6 + leg, 112)
    top = bcy + bry - 14
    xs = legx or (bcx - brx * 0.66, bcx - brx * 0.32, bcx + brx * 0.46, bcx + brx * 0.8)
    hx, hy = head or (bcx - brx - 4, bcy - bry - 6)
    hm = (fur in ("pearl", "white_fur")) if hem is None else hem
    far_fur = far or _far_ramp(fur)

    if tail:
        tail(g, bcx + brx - 4, bcy - 6)

    xs = list(xs)
    xs[3] = bcx + brx - lw * 0.41 - min(lw, 12) * 0.2
    coat = (min(hx - hr, bcx - brx), min(hy - hr, bcy - bry) - 18, bcx + brx, ybot)

    def hoof_at(x, bot):
        d = rr(x - lw * 0.45, bot - 6.5, lw * 0.9, 6.5, 2.6)
        P(g, d, hoof, sh=False, flat=True)
        g.sh.append(Shape().fill(d))  # part of the silhouette, otherwise the rim light draws the leg end over the hoof

    far_bot = ybot - 3.5
    lift = 2 if hoof else 0  # the leg stops inside the hoof so no coat shows under it
    for leg_, x in ((front_leg(xs[1], bcy, far_bot - lift, lw * 0.94, paws), xs[1]), (hind_leg(xs[2], bcy, far_bot - lift, lw * 0.94, paws), xs[2])):
        P(g, leg_, far_fur, sh=False, hem=hm, bbox=coat, crown=0)
        if hoof:
            hoof_at(x, far_bot)

    unified = Shape().fill(silhouette_d(body, (hx, hy), hr, xs, ybot - lift, lw))
    if paws:
        for x in (xs[0], xs[3]):
            unified.fill(ell(x - lw * 0.16, ybot - lift - lw * 0.1, lw * 0.6, lw * 0.36))
    if extra_body is not None:
        unified = unified + extra_body
    P(g, unified, fur, hem=hm, sh=True, bbox=coat, gloss=True, crown=0.68, clip=outside(belly_d(body, xs, lw, 1.5)) if belly else None)
    if hoof:
        hoof_at(xs[0], ybot)
        hoof_at(xs[3], ybot)

    if belly:
        x0, x1 = min(xs) + lw * 0.45, max(xs) - lw * 0.95
        P(g, belly_d(body, xs, lw), belly, sh=False, flat=True, bbox=(x0, bcy + bry * 0.48, x1, bcy + bry * 1.48))

    if snout:
        sx, sy, srx, sry, ramp = snout
        s_ramp = ramp or fur
        P(g, ell(hx + sx, hy + sy, srx, sry), s_ramp, sh=True, hem=(s_ramp in ("pearl", "white_fur")), bbox=(hx + sx - srx, hy + sy - sry, hx + sx + srx, hy + sy + sry), crown=0.52,
          shadow=PAPER_SHADE if hm and s_ramp != fur else "auto")
        if nose_c:
            I(g, ell(hx + sx - srx * 0.78, hy + sy - sry * 0.12, 2.7, 2.2), "#26111F")
    if ear:
        ear(g, hx, hy, hr)
    if eye:
        eye_s(g, hx - hr * 0.1, hy - hr * 0.18, 3.2)
    if rim:
        coat_rim(g)
    return dict(hx=hx, hy=hy, hr=hr, bcx=bcx, bcy=bcy, brx=brx, bry=bry, ybot=ybot, top=top, xs=xs, body_d=barrel_d(bcx, bcy, brx, bry),
                coat_d=silhouette_d(body, (hx, hy), hr, xs, ybot - lift, lw))


def ear_p(w=12, h=16, rot=0, fur="brown", inner="rose", dx=0.1, dy=-0.9):
    return lambda g, hx, hy, hr: ear_pt(g, hx + hr * dx, hy + hr * dy, w, h, rot, fur, inner)


def ear_f(fur="brown", w=14, h=24):
    def f_(g, hx, hy, hr):
        P(g, Shape().fill(ell(hx + hr * 0.45, hy + hr * 0.3, w / 2, h / 2)).tf(R(-12, hx + hr * 0.45, hy)), fur, sh=True, bbox=(hx, hy - h / 2, hx + hr + w, hy + h), gloss=True)
    return f_


def ear_leaf(g, x, y, fur, inner, ln=9.5, rot=22, hem=False, shadow="auto"):
    """Leaf ear lying back from its root at (x, y)."""
    m = R(rot, x, y)
    d = f"M {f(x - 1.5)} {f(y - 2.6)} C {f(x + ln * 0.5)} {f(y - 7.5)} {f(x + ln * 1.2)} {f(y - 5)} {f(x + ln * 1.5)} {f(y)} C {f(x + ln * 1.2)} {f(y + 5.4)} {f(x + ln * 0.4)} {f(y + 5.6)} {f(x - 1.5)} {f(y + 2.6)} Z"
    P(g, Shape().fill(d).tf(m), fur, sh=True, hem=hem, bbox=(x - 2, y - 8, x + ln * 1.6, y + 10), shadow=shadow)
    P(g, Shape().fill(ell(x + ln * 0.68, y, ln * 0.5, 2.5)).tf(m), inner, sh=False, flat=True)


def tail_up(fur, w=7, d="M 0 0 C 14 -6 20 -22 14 -34"):
    def t(g, x, y):
        L(g, f"M {x} {y} C {x + 14} {y - 6} {x + 22} {y - 22} {x + 14} {y - 34}", w, fur, sh=True)
    return t


def tail_dn(fur, w=7):
    return lambda g, x, y: L(g, f"M {x} {y} C {x + 12} {y + 4} {x + 16} {y + 22} {x + 10} {y + 34}", w, fur, sh=True)


def tail_tuft(fur, tuft="plum", length=34):
    def t(g, x, y):
        L(g, f"M {x} {y} C {x + 10} {y + 8} {x + 11} {y + length * 0.65} {x + 6} {y + length}", 5.2, fur, sh=True, hem=(fur in ("pearl", "white_fur")))
        P(g, ell(x + 6, y + length + 4, 5, 8.5), tuft, sh=False, bbox=(x, y + length - 5, x + 12, y + length + 13), gloss=False)
    return t


def spots(g, pts, c="#26111F", r=4, clip=None, op=0.85):
    for x, y in pts:
        I(g, ell(x, y, r, r * 0.85), c, op=op, clip=clip)


def stripes(g, xs, y0, y1, c="#26111F", w=4, clip=None):
    for x in xs:
        I(g, f"M {x} {y0} Q {x + 4} {(y0 + y1) / 2} {x - 2} {y1}", c, w=w, clip=clip)


def flank_stripes(g, xs, y0, y1, hw, clip, col="#26111F", op=1.0):
    """Stripes that start past the back outline and taper to a rounded tail on the flank."""
    for x in xs:
        d = (f"M {f(x - hw)} {y0} L {f(x + hw)} {y0} C {f(x + hw + 2)} {f(y0 + (y1 - y0) * 0.45)} {f(x + 2)} {f(y1 - 5)} {f(x - 2)} {y1} "
             f"C {f(x - 4.5)} {f(y1 + 0.5)} {f(x - 3)} {f(y1 - 7)} {f(x - hw * 0.5)} {f(y0 + (y1 - y0) * 0.55)} Z")
        I(g, d, col, clip=clip, op=op)

def tufts(g, marks, col, op=0.55, w=2.2, clip=None):
    """Short fur strokes (x, y, length, angle), round at the root and pointed at the tip; 0 deg points right, 90 deg down."""
    d = []
    for x, y, ln, a in marks:
        ux, uy = math.cos(math.radians(a)), math.sin(math.radians(a))
        q = lambda t, k: f"{f(x + ux * ln * t - uy * w * k)} {f(y + uy * ln * t + ux * w * k)}"
        d.append(f"M {q(0, 0.4)} Q {q(0.5, 0.75)} {q(1, 0.25)} Q {q(0.45, -0.25)} {q(0, -0.4)} Q {q(-0.14, 0)} {q(0, 0.4)} Z")
    I(g, " ".join(d), col, op=op, clip=clip)


def fur_edge_d(a, b, base, lens, ang=90):
    """Patch of coat from the root line a-b whose far edge breaks into pointed locks."""
    dx, dy = math.cos(math.radians(ang)), math.sin(math.radians(ang))
    n = len(lens)
    at = lambda t, k: (a[0] + (b[0] - a[0]) * t + dx * k, a[1] + (b[1] - a[1]) * t + dy * k)
    p = lambda q: f"{f(q[0])} {f(q[1])}"
    d = [f"M {p(a)} L {p(at(0, base))}"]
    for i, ln in enumerate(lens):
        d.append(f"Q {p(at((i + 0.05) / n, base + ln * 0.6))} {p(at((i + 0.6) / n, base + ln))} Q {p(at((i + 0.8) / n, base + ln * 0.45))} {p(at((i + 1) / n, base))}")
    return " ".join(d) + f" L {p(b)} Z"


def wool_scallops(g, rows, col, op=0.6, w=2.0):
    """Rows of joined puffs through the given points; each puff bulges up like the lobes of the fleece outline."""
    d = []
    for pts in rows:
        d.append(f"M {pts[0][0]} {pts[0][1]}")
        for (ax, ay), (bx, by) in zip(pts, pts[1:]):
            ox, oy = (by - ay) * 0.62, -(bx - ax) * 0.62
            d.append(f"C {f(ax + ox)} {f(ay + oy)} {f(bx + ox)} {f(by + oy)} {bx} {by}")
    I(g, " ".join(d), col, w=w, op=op)


def paw_toes(g, q, lw, col=INKC, op=0.6):
    for x in (q["xs"][0], q["xs"][3]):
        I(g, f"M {f(x - lw * 0.42)} {f(q['ybot'] - 2)} v 2.4 M {f(x - lw * 0.06)} {f(q['ybot'] - 2)} v 2.8", col, w=1.5, op=op,
          clip=ell(x - lw * 0.16, q["ybot"] - lw * 0.1, lw * 0.6, lw * 0.36))


def cloven(g, q, lw, col, op=0.7):
    """Split in the front of every hoof."""
    for i, x in enumerate(q["xs"]):
        y = q["ybot"] - (3.5 if i in (1, 2) else 0)
        I(g, f"M {f(x - 0.8)} {f(y - 4.4)} L {f(x - 1.2)} {f(y - 0.9)}", col, w=1.5, op=op, clip=rr(x - lw * 0.45, y - 6.5, lw * 0.9, 6.5, 2.6))


def horn_rings(g, pts, w0, w1, ts, col="#8A4E12", op=0.45):
    """Growth rings across a horn built as ribbon_d(bez_pts(*pts), w0, w1)."""
    d = []
    for t in ts:
        (ax, ay), (x, y), (bx, by) = bez(*pts, t - 0.02), bez(*pts, t), bez(*pts, t + 0.02)
        n, h = math.hypot(bx - ax, by - ay), (w0 + (w1 - w0) * t) * 0.6
        ux, uy = (bx - ax) / n, (by - ay) / n
        d.append(f"M {f(x - uy * h)} {f(y + ux * h)} Q {f(x + ux * 1.4)} {f(y + uy * 1.4)} {f(x + uy * h)} {f(y - ux * h)}")
    I(g, " ".join(d), col, w=1.6, op=op, clip=ribbon_d(bez_pts(*pts), w0, w1))


@sym("1f412", "monkey: a brown monkey in left-facing side view with unified seamless neck/torso, recessed far limbs, rounded paws, pale face, round ear and long curling tail, with finger lines on the near hands")
def _(g):
    L(g, "M 92 66 C 116 66 118 32 104 26 C 95 24 94 36 102 38", 6.5, "brown", sh=True)
    q = quad(g, "brown", "sand", body=(68, 66, 28, 20), leg=30, lw=8.8, head=(32, 42), hr=15.5, snout=None, eye=False,
             ear=lambda g, hx, hy, hr: ear_rd(g, hx + hr * 0.72, hy - 2, 7.5, "brown", "skin"),
             legx=(48, 58, 78, 88), paws=True)
    # Warm tan monkey hands/feet integrated on near-side limbs
    for i, x in enumerate(q["xs"]):
        yb = q["ybot"] - (3.5 if i in (1, 2) else 0)
        P(g, ell(x - 1.4, yb - 0.9, 5.7, 3.6), "sand" if i not in (1, 2) else "wood", sh=False, flat=True)
    P(g, ell(26, 46, 12.5, 11.5), "sand", sh=False, bbox=(13, 34, 39, 58), crown=0.5)
    P(g, ell(19, 49, 8.5, 7), "sand", sh=False, bbox=(10, 42, 28, 56), crown=0.5)
    I(g, Shape().disc(15, 47, 1.8), INKC)
    I(g, "M 15 53 Q 21 56 26 52", INKC, w=2.0)
    eye_s(g, 25, 40, 3.2)
    for x in (q["xs"][0], q["xs"][3]):
        I(g, f"M {f(x - 4)} 108.8 v 2.4 M {f(x - 0.8)} 108.8 v 2.8", "#8A4A22", w=1.5, op=0.75, clip=ell(x - 1.4, q["ybot"] - 0.9, 5.7, 3.6))


@sym("1f415", "dog: a tan dog in left-facing side view with unified neck/torso, distinct brown floppy ear in front of a red collar with gold tag, rounded paws and curved upright tail, with a mouth line and toe lines")
def _(g):
    # Draw unified body without ear first so collar wraps cleanly around neck, then layer distinct brown floppy ear IN FRONT!
    q = quad(g, "fur_tan", "cream", head=(28, 46), snout=(-12, 7, 10, 8, "cream"), ear=None, tail=tail_up("fur_tan", 8), paws=True)
    L(g, "M 52 30 C 53 45 48 58 32 68", 7, "red", sh=False, clip=q["coat_d"], bbox=(32, 34, 54, 70))
    P(g, circ(39.5, 68, 4.4), "gold", sh=True, bbox=(35, 63.6, 44, 72.4), gloss=True)
    I(g, Shape().disc(38, 66.6, 1.1), "#FFFFFF", op=0.85)
    # Distinct dark-brown floppy dog ear layered cleanly in front of neck/collar!
    ear_f("brown", 12, 25)(g, 28, 46, 16)
    paw_toes(g, q, 11, "#5C2820")
    I(g, "M 10.5 57.4 Q 16 60.4 22.4 56.6", "#5C2820", w=1.9, op=0.75)


@sym("1f415-200d-1f9ba", "service dog: a tan dog in side view wearing a contoured orange vest with chest/belly straps, harness handle and white cross, floppy brown ear and rounded paws, with yellow edge bands on the vest, a mouth line and toe lines")
def _(g):
    q = quad(g, "fur_tan", "cream", head=(28, 46), snout=(-12, 7, 10, 8, "cream"), ear=None, tail=tail_up("fur_tan", 8), paws=True)
    bcl = q["body_d"]
    # Top harness handle loop
    L(g, "M 56 44 Q 68 30 82 44", 3.6, "fur_dark", sh=False, flat=True)
    # Straps go first and are clipped to the torso so they run under the vest and around the chest and belly
    L(g, "M 54 56 Q 44 60 36 69", 5.2, "fur_dark", sh=False, flat=True, clip=q["coat_d"])
    L(g, "M 72 70 Q 74 78 72 88", 5.2, "fur_dark", sh=False, flat=True, clip=bcl)
    # Contoured orange service vest clipped strictly to the torso (sh=False so zero shadow leaks outside!)
    vest_d = "M 50 36 Q 45 56 51 75 Q 72 80 94 75 Q 100 56 95 36 Z"
    P(g, vest_d, "orange", sh=False, clip=bcl, bbox=(48, 38, 96, 80), gloss=True)
    # Crisp white rescue cross on the orange vest
    I(g, Shape().fill(rr(70, 50, 6, 16, 1)).fill(rr(65, 55, 16, 6, 1)), "#FFFFFF")
    # Distinct brown floppy ear layered cleanly in front
    ear_f("brown", 12, 25)(g, 28, 46, 16)
    paw_toes(g, q, 11, "#5C2820")
    I(g, "M 10.5 57.4 Q 16 60.4 22.4 56.6", "#5C2820", w=1.9, op=0.75)
    I(g, "M 44 46 H 102 M 46 70.2 Q 72 76.8 100 70", "#FFE08A", w=2.2, op=0.9, clip=vest_d)


CAT = dict(body=(74, 67, 31, 19), leg=28, lw=9.5, head=(38, 50), hr=13, snout=None, eye=False, paws=True,
           tail=lambda g, x, y, fur: L(g, f"M {x} {y + 4} C {x + 18} {y + 8} {x + 18} {y - 20} {x + 12} {y - 38}", 7.4, fur, sh=True))


def cat_quad(g, fur, belly=None):
    kw = dict(CAT)
    tail = kw.pop("tail")
    return quad(g, fur, belly, tail=lambda g, x, y: tail(g, x, y, fur), **kw)


def cat_head(g, fur, inner, cheek, cheek_op=1.0, cx=35, cy=47, round_ears=False):
    """Cat head in three-quarter view facing left. The near ear is part of the skull; the narrower far ear sits behind it."""
    skull = Shape().fill(ell(cx, cy, 19.5, 16.5)).fill(ell(cx - 12.5, cy + 6.5, 9.5, 7.8))
    if round_ears:
        far_ear, far_in = ell(cx - 10, cy - 14, 5.6, 6.6), ell(cx - 10.4, cy - 14, 3, 3.9)
        near_ear, near_in = circ(cx + 12, cy - 13.5, 7.2), circ(cx + 12, cy - 13.5, 4.2)
    else:
        far_ear = rpoly([(cx - 17.5, cy - 2), (cx - 13.5, cy - 30), (cx - 1, cy - 10)], [2, 2.8, 2])
        far_in = rpoly([(cx - 14.5, cy - 11), (cx - 12.6, cy - 24), (cx - 6.4, cy - 14)], 1.4)
        near_ear = rpoly([(cx - 1, cy - 11), (cx + 14.5, cy - 32), (cx + 19.4, cy + 1), (cx + 8, cy)], [2, 3.2, 2, 2])
        near_in = rpoly([(cx + 4.5, cy - 15), (cx + 13.2, cy - 26), (cx + 16, cy - 9)], 1.8)
    bb = (cx - 22, cy - 32, cx + 20, cy + 17)
    P(g, far_ear, fur, sh=True, bbox=bb, crown=0)
    P(g, far_in, inner, sh=False, flat=True)
    P(g, skull.fill(near_ear), fur, sh=True, bbox=bb, gloss=False, crown=0.6)
    P(g, near_in, inner, sh=False, flat=True)
    P(g, Shape().fill(ell(cx - 5.4, cy + 8.2, 6.6, 5.2)).fill(ell(cx - 14.6, cy + 8.2, 5.2, 4.8)), cheek, sh=False, flat=True, op=cheek_op)


def cat_face(g, ink, whisker, nose_c="pink", cx=35, cy=47):
    x = cx - 11
    P(g, rpoly([(x - 3.2, cy + 2.6), (x + 3, cy + 2.6), (x - 0.3, cy + 6.6)], 1.2), nose_c, sh=False, flat=True)
    I(g, f"M {x - 0.3} {cy + 6} V {cy + 8} M {x - 4.2} {cy + 8.6} Q {x - 2.4} {cy + 11.4} {x - 0.3} {cy + 8} Q {x + 2} {cy + 11.8} {x + 4.8} {cy + 8.4}", ink, w=1.8)
    for k in (-1, 0, 1):
        y = cy + 7.6 + k * 3
        I(g, f"M {cx + 1.5} {y} L {cx + 15} {y + k * 3.2 - 0.6}", whisker, w=1.8, op=0.78)
        I(g, f"M {cx - 19.5} {y} L {cx - 25} {y + k * 1.8 - 0.3}", whisker, w=1.6, op=0.78)


def cat_eyes(g, cx=35, cy=47):
    """Both eyes sit left of the skull centre; the far one is narrower because the face turns away from it."""
    for x, r, k in ((cx - 1.5, 4.4, 0.92), (cx - 16, 4.2, 0.72)):
        P(g, ell(x, cy - 1.5, r * k, r * 1.1), "eye", sh=False, bbox=(x - r, cy - 1.5 - r * 1.1, x + r, cy - 1.5 + r * 1.1), crown=0)
        I(g, ell(x - r * k * 0.34, cy - 1.5 - r * 0.42, r * k * 0.38, r * 0.44), "#FFFFFF", op=0.96)


def tail_rings(g, tp, hw, bands, tip, col, op):
    """Bands cut to the exact width of a tail stroked along the cubic tp, so they need no clip, plus a dark tip."""
    def side(t, s):
        (ax, ay), (bx, by) = bez(*tp, t - 0.01), bez(*tp, t + 0.01)
        n = math.hypot(bx - ax, by - ay)
        px, py = bez(*tp, t)
        return px - s * hw * (by - ay) / n, py + s * hw * (bx - ax) / n

    for t0, t1 in bands:
        (ax, ay), (bx, by), (cx, cy), (dx, dy) = side(t0, -1), side(t1, -1), side(t1, 1), side(t0, 1)
        # the long sides bow with the tail: a straight chord leaves coat on the outer bend and sticks out on the inner one
        (ox, oy), (ix, iy) = side((t0 + t1) / 2, -1), side((t0 + t1) / 2, 1)
        (mx, my), (nx, ny) = bez(*tp, t1 + 0.05), bez(*tp, t0 + 0.05)
        I(g, f"M {f(ax)} {f(ay)} Q {f(2 * ox - (ax + bx) / 2)} {f(2 * oy - (ay + by) / 2)} {f(bx)} {f(by)} Q {f(mx)} {f(my)} {f(cx)} {f(cy)} "
             f"Q {f(2 * ix - (cx + dx) / 2)} {f(2 * iy - (cy + dy) / 2)} {f(dx)} {f(dy)} Q {f(nx)} {f(ny)} {f(ax)} {f(ay)} Z", col, op=op)
    mix = lambda a, b: (a[0] + (b[0] - a[0]) * tip, a[1] + (b[1] - a[1]) * tip)
    end = [mix(mix(tp[1], tp[2]), mix(tp[2], tp[3])), mix(tp[2], tp[3]), tp[3]]
    p = lambda *q: " ".join(f"{f(a)} {f(b)}" for a, b in q)
    I(g, f"M {p(bez(*tp, tip))} C {p(*end)}", col, w=2 * hw, op=op)


@sym("1f408", "cat: an orange tabby in left-facing side view, its head in three-quarter view with wide triangular ears rooted in the skull, two glossy eyes, a short cream muzzle, a pink nose, whiskers, angled hind legs with thigh stripes, toe lines on the near paws and a tall curved tail with two rings and a dark tip")
def _(g):
    q = cat_quad(g, "orange", "cream")
    flank_stripes(g, (67, 79, 91), 40, 63, 3.2, q["coat_d"], "#B8481F", 0.75)
    x, y = q["bcx"] + q["brx"] - 4, q["bcy"] - 6
    tail_rings(g, ((x, y + 4), (x + 18, y + 8), (x + 18, y - 20), (x + 12, y - 38)), 3.7, ((0.44, 0.52), (0.62, 0.7)), 0.86, "#B8481F", 0.75)
    I(g, "M 108 78 Q 101 81.4 95.6 79.6 M 108 87 Q 102 90 97.6 88.4", "#B8481F", w=3, op=0.7, clip=q["coat_d"])
    for x in (q["xs"][0], q["xs"][3]):
        I(g, f"M {f(x - 4)} 106 V 108.4 M {f(x - 0.6)} 106 V 108.8", INKC, w=1.5, op=0.6)
    cat_head(g, "orange", "pink", "cream")
    I(g, "M 26.6 35 L 27 38.6 M 32 33.4 L 31.6 38.6 M 37.4 33.4 L 36 37.8 M 52.4 44 L 47.6 44.8", "#B8481F", w=2.4, op=0.7)
    cat_eyes(g)
    cat_face(g, INKC, "#5C2820")


@sym("1f408-200d-2b1b", "black cat: a dark violet-charcoal cat in left-facing side view, its head in three-quarter view with wide triangular ears rooted in the skull, glowing yellow-green slit eyes, a pink nose, pale whiskers, angled hind legs, toe lines and a dark-mode rim light")
def _(g):
    q = cat_quad(g, "fur_dark")
    paw_toes(g, q, 9.5, "#C4D0FF", 0.7)
    cat_head(g, "fur_dark", "rose", "rock", 0.45)
    for x, k in ((33.5, 1), (19, 0.76)):
        I(g, ell(x, 45.5, 4.5 * k, 5), "#E6FF6B")
        I(g, ell(x - 0.7 * k, 45.5, 1.5 * k, 4.1), "#26111F")
        I(g, Shape().disc(x - 1.9 * k, 43.6, 0.95), "#FFFFFF")
    cat_face(g, "#C4D0FF", "#C4D0FF")
    coat_rim(g)


@sym("1f405", "tiger: an orange tiger in left-facing side view, its head in three-quarter view with round ears, two glossy eyes and a short white muzzle, bold stripes on the head, back and legs, a white belly, angled hind legs, toe lines and a striped tail")
def _(g):
    def t_tail(g, x, y):
        tp = ((x, y), (x + 14, y - 4), (x + 19, y + 18), (x + 10, y + 34))
        L(g, f"M {x} {y} C {x + 14} {y - 4} {x + 19} {y + 18} {x + 10} {y + 34}", 7.6, "orange", sh=True)
        tail_rings(g, tp, 3.8, ((0.29, 0.38), (0.5, 0.59), (0.71, 0.8)), 0.96, "#26111F", 1.0)
    q = quad(g, "orange", "white_fur", body=(72, 62, 34, 22), head=(37, 48), hr=14, snout=None, eye=False, tail=t_tail, paws=True)
    flank_stripes(g, (61, 71.5, 82, 92.5), 34, 66, 3.4, q["coat_d"])
    for i, x in enumerate(q["xs"]):
        if i in (1, 2):
            continue
        I(g, f"M {f(x - 12)} 88 Q {f(x)} 91 {f(x + 14)} 87 M {f(x - 12)} 97 Q {f(x)} 99 {f(x + 14)} 96", "#26111F", w=2.8, clip=q["coat_d"])
    paw_toes(g, q, 11)
    cat_head(g, "orange", "cream", "white_fur", cy=46, round_ears=True)
    I(g, "M 26.4 34.4 L 26.9 37.8 M 32 32.6 L 31.6 38 M 37.6 32.6 L 36 37.2 M 52.6 41.2 L 47.4 42", "#26111F", w=2.8)
    cat_eyes(g, cy=46)
    cat_face(g, INKC, "#5C2820", cy=46)


@sym("1f406", "leopard: a golden leopard in left-facing side view, its head in three-quarter view with round ears, two glossy eyes and a short cream muzzle, rosettes on the back, spots on the head, legs and tail, a cream belly, toe lines and angled hind legs")
def _(g):
    q = quad(g, "gold", "cream", body=(72, 62, 34, 21), head=(37, 48), hr=14, snout=None, eye=False,
             tail=lambda g, x, y: L(g, f"M {x} {y} C {x + 14} {y - 4} {x + 19} {y + 18} {x + 10} {y + 34}", 7.6, "gold", sh=True), paws=True)
    bcl = q["body_d"]
    rosettes = (
        (60.5, 50.5, 3.6, 2.9, 15), (71, 47, 4.2, 3.2, 80), (82, 50, 4.0, 3.1, 140), (93, 52, 3.4, 2.8, 40),
        (60, 62, 4.0, 3.1, 200), (74, 61, 4.2, 3.2, 25), (88, 62, 3.8, 2.9, 110),
    )
    for x, y, rx, ry, rot in rosettes:
        I(g, ell(x, y, rx, ry), "#C8742E", op=0.88, clip=bcl)
        I(g, Shape().stroke(arc(x, y, rx + 0.9, rot, rot + 115, ry=ry + 0.8), 2.2), "#3B1A2E", op=0.9, clip=bcl)
        I(g, Shape().stroke(arc(x, y, rx + 0.9, rot + 165, rot + 285, ry=ry + 0.8), 2.2), "#3B1A2E", op=0.9, clip=bcl)
    for i, x in enumerate(q["xs"]):
        if i not in (1, 2):
            spots(g, ((x + 3, 82), (x + 2.5, 91), (x, 99)) if i == 3 else ((x, 86), (x, 96)), "#3B1A2E", 2.1)
    tx, ty = q["bcx"] + q["brx"] - 4, q["bcy"] - 6
    tp = ((tx, ty), (tx + 14, ty - 4), (tx + 19, ty + 18), (tx + 10, ty + 34))
    for t in (0.30, 0.56, 0.80, 0.95):
        px, py = bez(*tp, t)
        I(g, Shape().disc(px, py, 2.5 if t > 0.9 else 2.0), "#3B1A2E", op=0.9)
    paw_toes(g, q, 11)
    cat_head(g, "gold", "sand", "cream", cy=46, round_ears=True)
    spots(g, ((26.4, 35.4), (32, 33.6), (37.4, 36.2), (43.6, 42.6), (50, 41.8)), "#3B1A2E", 1.8)
    cat_eyes(g, cy=46)
    cat_face(g, INKC, "#5C2820", cy=46)


@sym("1f40e", "horse: a brown horse in left-facing side view with a unified arched neck, fuller tufted dark mane, tapered equine legs and dark-mode-safe hooves, with mane and tail strands and muscle lines")
def _(g):
    # Fuller tufted dark mane hugging upper crest of the arched neck behind head
    mane_d = "M 32 22 C 44 18 56 28 60 44 L 54 46 L 60 54 C 52 54 46 48 40 36 Z"
    P(g, mane_d, "fur_dark", sh=True, bbox=(32, 18, 62, 56), gloss=False)
    I(g, "M 43 23 Q 51.4 29 56.4 43 M 40 25 Q 48.6 33 52.6 46", "#A492C6", w=1.8, op=0.6, clip=mane_d)

    def horse_tail(g, x, y):
        L(g, f"M {x} {y} C {x + 18} {y + 4} {x + 20} {y + 30} {x + 10} {y + 46}", 10, "fur_dark", sh=True)
        I(g, f"M {x} {y - 1.8} C {x + 20.4} {y + 3} {x + 21} {y + 24} {x + 14} {y + 39} M {x} {y + 2} C {x + 14.6} {y + 6} {x + 16.4} {y + 28} {x + 10.4} {y + 42}", "#A492C6", w=1.8, op=0.6)
    q = quad(g, "brown", None, body=(74, 62, 34, 22), leg=38, lw=8.8, hoof="fur_dark", head=(26, 36), hr=14, neck=24, snout=(-12, 10, 11, 8, "wood"),
         ear=lambda g, hx, hy, hr: (ear_pt(g, hx + hr * 0.08, hy - hr * 0.82, 9.5, 16, -6, "brown", "rose"), ear_pt(g, hx + hr * 0.55, hy - hr * 0.72, 10, 17, 12, "brown", "rose")),
         tail=horse_tail,
         legx=(48, 59, 89, 100))
    I(g, "M 7.4 49.4 Q 13 52.4 19.4 49.6", "#5A2418", w=1.9, op=0.7)
    I(g, "M 88.6 66 Q 85.4 73 87.6 78 M 53 64 Q 56.8 70 55.8 77", "#5A2418", w=2, op=0.4, clip=q["coat_d"])



@sym("1f98c", "deer: a tan deer in side view with unified seamless neck, upward-branching antlers, white spots, visible white tail and slender legs, with a mouth line and cloven hooves")
def _(g):
    # Gracefully UPWARD-branching antlers (ZERO downward-hooked tine!)
    L(g, "M 31 28 C 28 20 29 13 34 9 M 29.5 18 L 21 13 M 36 27 C 46 25 53 18 55 10 M 49 21 L 60 20", 5.6, "wood", sh=True, flat=False)
    q = quad(g, "fur_tan", "cream", body=(72, 66, 32, 20), leg=36, lw=7.8, hoof="fur_dark", head=(30, 36), hr=12, neck=22, snout=(-9, 6, 9, 6, "sand"),
             ear=lambda g, hx, hy, hr: ear_pt(g, hx + hr * 0.6, hy - hr * 0.5, 9, 16, 46, "fur_tan", "rose"),
             tail=lambda g, x, y: P(g, ell(x + 2, y + 2, 6.5, 8.5), "white_fur", hem=True, sh=False, bbox=(x - 5, y - 7, x + 9, y + 11)),
             legx=(50, 60, 84, 94))
    cloven(g, q, 7.8, "#1E1129")
    I(g, "M 15.8 44.4 Q 20.8 46.8 26.4 44", "#7D4920", w=1.8, op=0.75)
    spots(g, ((58, 54), (70, 50), (82, 54), (64, 63), (78, 61), (90, 61)), "#FFF9F0", 2.6, q["body_d"], 0.92)


@sym("1f402", "ox: a brown ox in side view with a natural unified shoulder hump, amber curved horns, warm rosy-tan muzzle, scaled ear, recessed far legs and tufted tail, with horn rings, a shaggy forelock and cloven hooves")
def _(g):
    # Natural muscular ox shoulder hump unified directly into torso (ZERO giant pasted-on potato!)
    hump = Shape().fill("M 34 46 C 40 34 47 31 56 31.5 C 66 32 72 39.5 86 39.5 L 86 62 L 40 62 Z")
    for pts, w0 in ((((24, 44), (8, 38), (7, 24), (18, 17)), 11), (((36, 42), (48, 38), (50, 24), (40, 17)), 12)):
        P(g, ribbon_d(bez_pts(*pts), w0, 4.4), RAMP_GOLD_HORN, sh=True, bbox=(6, 14, 54, 48), gloss=False)
        horn_rings(g, pts, w0, 4.4, (0.34, 0.47, 0.6, 0.73))
    q = quad(g, "brown", "wood", body=(72, 62, 35, 25), leg=30, lw=12.5, hoof="fur_dark", head=(29, 52), hr=17.5,
         snout=(-12, 8, 12, 9, RAMP_OX_MUZZLE), extra_body=hump,
         ear=lambda g, hx, hy, hr: ear_leaf(g, hx + hr * 0.62, hy - hr * 0.42, "brown", RAMP_OX_MUZZLE),
         tail=tail_tuft("brown", "fur_dark"))
    cloven(g, q, 12.5, "#1E1129")
    I(g, "M 9.6 65 Q 16 68.4 24 64.6", "#7A302A", w=2, op=0.75)
    I(g, fur_edge_d((17, 30), (39, 29), 6.5, (4, 6.5, 8, 5), 96), "#6E3420", op=0.75, clip=ell(29, 52, 16.9, 16.9))


@sym("1f403", "water buffalo: a dark violet-brown buffalo in side view with unified heavy shoulders, smoothly rooted sweeping crescent horns, recessed far legs and dark-mode rim light, with ringed horns, a shaggy forelock and cloven hooves")
def _(g):
    hx, hy = 30, 56
    for pts, w0 in ((((hx - 2, hy - 8), (hx - 16, hy - 24), (hx - 8, hy - 40), (hx + 6, hy - 35)), 10),
                    (((hx + 8, hy - 8), (hx + 24, hy - 20), (hx + 30, hy - 34), (hx + 17, hy - 39)), 11)):
        P(g, ribbon_d(bez_pts(*pts), w0, 3.4), RAMP_GOLD_HORN, sh=True, bbox=(8, 14, 62, 50), gloss=True)
        horn_rings(g, pts, w0, 3.4, (0.34, 0.47, 0.6, 0.73))
    q = quad(g, "fur_dark", "rock", body=(72, 62, 35, 24), leg=30, lw=12.5, hoof="fur_dark", head=(30, 56), hr=17, snout=(-11, 8, 12, 9, "rock"),
         ear=lambda g, hx, hy, hr: ear_leaf(g, hx + hr * 0.62, hy - hr * 0.4, "fur_dark", "rock"), tail=tail_tuft("fur_dark", "fur_dark"))
    coat_rim(g, skip=2)
    cloven(g, q, 12.5, "#C4B4E4", 0.55)
    I(g, "M 11.6 69 Q 18 72.4 26 68.6", "#2B1840", w=2, op=0.75)
    I(g, fur_edge_d((22, 35), (40, 33), 6.5, (5, 8, 5), 96), "#8B79AE", op=0.6, clip=ell(30, 56, 16.4, 16.4))


@sym("1f404", "cow: a light-mode-safe white cow in side view with brown coat patches, visible ears and horns, pink muzzle, integrated soft udder and visible white tail shaft, with a mouth line and cloven hooves")
def _(g):
    def cow_ears(g, hx, hy, hr):
        ear_leaf(g, hx + hr * 0.55, hy - hr * 0.45, "brown", "rose", shadow=PAPER_SHADE)
    for pts in (((25, 44), (14, 40), (12, 31), (18, 25)), ((37, 44), (49, 41), (52, 31), (45, 25))):
        P(g, ribbon_d(bez_pts(*pts), 8.6, 3.6), RAMP_GOLD_HORN, sh=True, bbox=(10, 22, 54, 48), gloss=False)
    q = quad(g, "white_fur", None, body=(72, 62, 35, 24), leg=30, lw=11.5, hoof="fur_dark", head=(30, 54), hr=17, snout=(-11, 8, 12, 9, "rose"),
             ear=cow_ears, tail=tail_tuft("white_fur", "brown"), hem=True)
    udder = Shape().fill("M 69 84.4 L 87.4 83 C 88 90 84 92.5 78.5 92.5 C 73 92.5 69 91 69 84.4 Z").fill(rr(73, 89, 3.6, 6.4, 1.8)).fill(rr(80.4, 89, 3.6, 6.4, 1.8))
    P(g, udder.tf(T(0, -4)), "rose", sh=False, bbox=(69, 80, 88, 92), gloss=False)
    # Flat brown coat patches clipped cleanly inside the unified torso silhouette!
    cl = q["body_d"]
    P(g, ell(70, 57, 12, 9.5), "brown", sh=False, clip=cl, flat=True)
    P(g, ell(92, 68, 12, 9.5), "brown", sh=False, clip=cl, flat=True)
    P(g, ell(86, 41, 11, 7.5), "brown", sh=False, clip=cl, flat=True)
    cloven(g, q, 11.5, "#1E1129")
    I(g, "M 11.6 67 Q 18 70.4 26 66.6", "#A81E5C", w=2, op=0.7)


@sym("1f416", "pig: a pink pig in left-facing side view with unified seamless neck, flat tilted snout disc with two matching nostrils, cloven trotters and crisp curly spiral tail, with a mouth line and soft skin folds at the neck, shoulder and thigh")
def _(g):
    # Crisp open spiral-loop curly pig tail
    def pig_tail(g, x, y):
        L(g, f"M {x} {y + 6} C {x + 12} {y + 2} {x + 16} {y - 8} {x + 9} {y - 10} C {x + 3} {y - 10} {x + 4} {y} {x + 12} {y + 4}", 4.2, "pink", sh=True)
    q = quad(g, "pink", "rose", body=(72, 66, 36, 26), leg=24, lw=11.5, hoof="rose", head=(32, 56), hr=18, snout=None, nose_c=None,
         ear=lambda g, hx, hy, hr: ear_pt(g, hx + 4, hy - hr * 0.85, 16, 16, 26, "pink", "rose"),
         tail=pig_tail, legx=(50, 61, 84, 96))
    # Flat tilted pink oval snout disc with TWO matching dark-maroon vertical oval nostrils (ZERO black dog nose!)
    P(g, Shape().fill(ell(16, 61, 8.5, 10.5)).tf(R(8, 16, 61)), "rose", sh=True, bbox=(7, 50, 26, 72), gloss=True)
    I(g, ell(13.2, 61, 1.9, 3.6), "#8A1242")
    I(g, ell(18.6, 61, 1.9, 3.6), "#8A1242")
    cloven(g, q, 11.5, "#A81E5C")
    I(g, "M 24.6 68.8 Q 29.4 71.2 34 67.4", "#A81E5C", w=2, op=0.7)
    I(g, "M 93.4 68 Q 89.4 77 92.6 87 M 50.6 67 Q 54 73.6 52.4 81", "#B8246A", w=2, op=0.45, clip=q["coat_d"])
    I(g, "M 45 45 Q 49.6 52 49 60", "#B8246A", w=2, op=0.45)


def sheep_eye(g, x, y, r=4.1):
    I(g, Shape().disc(x, y, r), "#FFFDF8")
    I(g, Shape().disc(x - 0.6, y + 0.1, r * 0.6), "#26111F")
    I(g, Shape().disc(x - 1.4, y - 1.1, r * 0.28), "#FFFFFF")


@sym("1f40f", "ram: a cream-wool ram in side view with crisp white_fur fleece with rows of wool puffs, big curled golden-sand horns, expressive dark face and depth-recessed legs with cloven hooves")
def _(g):
    # Far-side recessed dark legs + hooves
    for x, leg_ in ((61, front_leg(61, 70, 104.5, 9)), (85, hind_leg(85, 66, 104.5, 9))):
        P(g, leg_, _far_ramp("fur_dark"), sh=False)
        P(g, rr(x - 4.0, 101.5, 8.0, 5.5, 2.2), "plum", sh=False, flat=True)
    # Near-side dark legs + hooves
    for x, leg_ in ((51, front_leg(51, 70, 108, 9.5)), (96, hind_leg(96, 66, 108, 9.5))):
        P(g, leg_, "fur_dark", sh=True)
        P(g, rr(x - 4.2, 104.5, 8.4, 5.8, 2.2), "plum", sh=False, flat=True)
        g.sh.append(Shape().fill(rr(x - 4.2, 104.5, 8.4, 5.8, 2.2)))
    P(g, circ(106, 60, 7), "white_fur", hem=True, sh=False)
    P(g, Shape().disc(56, 56, 17).disc(72, 46, 18).disc(90, 52, 17).disc(98, 68, 14).disc(78, 74, 17).disc(58, 74, 14),
      "white_fur", hem=True, sh=True, bbox=(38, 28, 112, 90), gloss=True, crown=0.6)
    wool_scallops(g, (((72, 47), (81, 45), (93, 50)), ((51, 65), (60, 61), (73, 63), (83, 59), (96, 62), (105, 68)), ((51, 79), (63, 76), (73, 79), (87, 75), (96, 78))), "#8291C6", 0.5)
    P(g, ribbon_d([(29, 42), (26, 31), (32, 21), (43, 19), (49, 22.5)], 9, 7), RAMP_GOLD_HORN, sh=False, bbox=(22, 14, 64, 56))
    P(g, Shape().fill(ell(30, 52, 13.5, 14.5)).fill(ell(20.5, 58, 8.5, 6.4)), "fur_dark", sh=True, bbox=(12, 37, 44, 67), gloss=True)
    # near horn: one tapering spiral from the crown, back and round under the ear, tip in the middle
    curl = ((36, 41), (38, 30), (47, 23), (58, 25), (64.5, 35), (62.5, 47), (52, 52.5), (45, 47), (46.5, 39.5), (52, 38.5))
    coat_rim(g)  # before the horn: gold takes no cool rim
    P(g, ribbon_d(curl, 10.5, 3.6), RAMP_GOLD_HORN, sh=True, bbox=(32, 18, 68, 58), gloss=False, shadow=PAPER_SHADE)
    I(g, "M 31 32.8 L 44 36.8 M 37.4 22.6 L 46.3 32.5 M 49 16.4 L 51 28.8 M 62 19 L 55.4 30.4 M 70 31.3 L 58.4 35.2 M 70 45.7 L 58.4 41.8 M 60 56 L 55 46", "#8A4E12", w=1.7, op=0.45, clip=ribbon_d(curl, 10.5, 3.6))
    sheep_eye(g, 25, 49, 4.1)
    cloven(g, dict(xs=(51, 61, 85, 96), ybot=110.4), 9.3, "#C4B4E4", 0.55)


@sym("1f411", "ewe: a fluffy white_fur sheep with rows of wool puffs in side view with a protruding purple muzzle, clearly positioned ear, crisp wool tuft and depth-recessed legs with cloven hooves")
def _(g):
    # Far-side & near-side legs with hooves
    for x, leg_ in ((61, front_leg(61, 70, 104.5, 9)), (85, hind_leg(85, 66, 104.5, 9))):
        P(g, leg_, _far_ramp("fur_dark"), sh=False)
        P(g, rr(x - 3.8, 101.5, 7.6, 5.5, 2.2), "plum", sh=False, flat=True)
    for x, leg_ in ((51, front_leg(51, 70, 108, 9.5)), (96, hind_leg(96, 66, 108, 9.5))):
        P(g, leg_, "fur_dark", sh=True)
        P(g, rr(x - 4.0, 104.5, 8.0, 5.8, 2.2), "plum", sh=False, flat=True)
        g.sh.append(Shape().fill(rr(x - 4.0, 104.5, 8.0, 5.8, 2.2)))
    P(g, Shape().disc(56, 56, 17).disc(72, 46, 18).disc(90, 52, 17).disc(98, 68, 14).disc(78, 74, 17).disc(58, 74, 14),
      "white_fur", hem=True, sh=True, bbox=(38, 28, 112, 90), gloss=True, crown=0.6)
    wool_scallops(g, (((57, 50), (67, 45), (80, 45), (89, 50)), ((51, 65), (60, 61), (73, 63), (83, 59), (96, 62), (105, 68)), ((51, 79), (63, 76), (73, 79), (87, 75), (96, 78))), "#8291C6", 0.5)
    # Unified dark sheep head + protruding snout/muzzle on lower-left
    head_sh = Shape().fill(ell(31, 53, 13.5, 14.5)).fill(ell(21, 59, 8.5, 6.2))
    P(g, head_sh, "fur_dark", sh=True, bbox=(12, 38, 45, 68), gloss=True)
    # Ear drooping clearly beside/below the wool tuft
    P(g, Shape().fill(ell(43, 50, 8.5, 4.5)).tf(R(18, 43, 50)), "fur_dark", sh=False, bbox=(34, 44, 52, 56))
    # Crisp white_fur forehead wool tuft (no white notch on #FFFFFF!)
    P(g, Shape().disc(33, 39, 6.2).disc(40, 41, 5.2), "white_fur", hem=True, sh=True, bbox=(26, 32, 46, 47), gloss=True, crown=0.55)
    sheep_eye(g, 25, 51, 4.1)
    coat_rim(g)
    cloven(g, dict(xs=(51, 61, 85, 96), ybot=110.4), 9.3, "#C4B4E4", 0.55)


@sym("1f410", "goat: a warm-ivory white_fur goat in side view with unified neck, two curved horns, drooping leaf ear, neat beard, recessed far legs and cloven hooves, with horn rings")
def _(g):
    def g_ears(g, hx, hy, hr):
        # Clean drooping leaf-shaped goat ear with warm pink inner
        P(g, Shape().fill(ell(hx + hr * 0.72, hy + 1, 7.5, 4.5)).tf(R(24, hx + hr * 0.72, hy + 1)), "white_fur", hem=True, sh=True, bbox=(hx, hy - 6, hx + hr + 14, hy + 10))
        P(g, Shape().fill(ell(hx + hr * 0.72, hy + 1.5, 4.6, 2.4)).tf(R(24, hx + hr * 0.72, hy + 1.5)), "rose", sh=False, flat=True)
    for pts in (((27, 40), (23, 28), (27, 19), (38, 16)), ((35, 40), (42, 28), (50, 26), (58, 30))):
        P(g, ribbon_d(bez_pts(*pts), 8, 3.4), RAMP_GOLD_HORN, sh=True, bbox=(22, 14, 62, 44), gloss=False)
        horn_rings(g, pts, 8, 3.4, (0.34, 0.47, 0.6, 0.73))
    P(g, "M 22 54 C 19 62 21 72 27 73 C 33 72 36 63 36 56 Z", "white_fur", hem=True, sh=True, bbox=(17, 54, 37, 78))
    I(g, "M 26 56 Q 25.4 62 26.8 66.4 M 31 56 Q 31 61.4 29.6 65", "#94A4D6", w=1.8, op=0.7)
    P(g, "M 96 56 C 99 47 105 40 111 41 C 113 44 111 46 115 47 C 116 52 112 53 114 56 C 111 61 106 64 100 68 Z", "white_fur", hem=True, sh=True, bbox=(94, 40, 118, 68))
    q = quad(g, "white_fur", None, body=(72, 62, 32, 20), leg=34, lw=8.5, hoof="fur_dark", head=(30, 46), hr=13, snout=(-9, 6, 9, 7, "white_fur"),
         ear=g_ears, hem=True)
    cloven(g, q, 8.5, "#1E1129")
    I(g, "M 15 55.4 Q 20 58 26 55", "#6B79B0", w=1.8, op=0.8)


@sym("1f42a", "camel: a warm sand-coloured one-humped camel in side view with a seamlessly unified hump, S-curved neck, padded feet and recessed far legs, with a shaggy dark cap on the hump and split toes")
def _(g):
    # Tall camel hump seamlessly unified into torso + S-curved neck via extra_body (ZERO razor horizontal cut!)
    hump = Shape().fill("M 48 62 C 60 54 58 27 76 27 C 94 27 88 48.6 98 50 L 98 66 Z").fill("M 20 40 C 26 60 37 67 43.5 72 C 47.5 76 49 83 49.9 90 L 55 84 L 56 49 L 34 36 Z")
    ear_pt(g, 32, 28, 10, 14, 34, RAMP_CAMEL_SAND, "skin")
    q = quad(g, RAMP_CAMEL_SAND, "cream", body=(76, 66, 32, 20), leg=36, lw=8.2, hoof="wood", head=(26, 34), hr=11, neck=24, snout=(-9, 6, 9, 7, "sand"),
         far=_far_ramp("sand"), extra_body=hump,
         ear=None,
         tail=lambda g, x, y: L(g, f"M {x} {y + 6} Q {x + 8} {y + 12} {x + 4} {y + 24}", 4, RAMP_CAMEL_SAND, sh=False),
         legx=(54, 64, 88, 98))
    cloven(g, q, 8.2, "#6B3322")
    I(g, "M 11.6 43 Q 17 45.6 23 42.6", "#7D4920", w=1.8, op=0.75)
    I(g, fur_edge_d((55, 24), (97, 24), 12, (7, 9, 11, 9, 10, 7), 90), "#A5662C", op=0.5,
      clip="M 48.4 62 C 60.3 54 58.3 27.35 76 27.35 C 93.7 27.35 87.7 48.7 97.6 50.2 L 97.6 66 Z")


@sym("1f42b", "two-hump camel: a warm brown-sand camel in side view with two seamlessly unified humps, curved neck, padded feet and recessed far legs, with shaggy dark caps on both humps and split toes")
def _(g):
    # Both Bactrian humps + curved neck seamlessly unified into torso (ZERO flat horizontal cut-seams!)
    humps = (
        Shape()
        .fill("M 44 62 C 50 54 50 32 62 32 C 71 32 70 46 75.5 46 C 81 46 80 32 89 32 C 100 32 92 50.6 101 53 L 100 70 L 50 70 Z")
        .fill("M 20 42 C 26 62 36 69 42.5 74 C 47 78 49 85 49.9 92 L 55 86 L 56 51 L 34 38 Z")
    )
    ear_pt(g, 32, 30, 10, 14, 34, "wood", "skin")
    q = quad(g, "wood", "sand", body=(76, 68, 33, 20), leg=34, lw=8.2, hoof="brown", head=(26, 36), hr=11, neck=24, snout=(-9, 6, 9, 7, "sand"),
         extra_body=humps,
         ear=None,
         tail=lambda g, x, y: L(g, f"M {x} {y + 6} Q {x + 8} {y + 12} {x + 4} {y + 24}", 4, "wood", sh=False),
         legx=(54, 64, 88, 98))
    cloven(g, q, 8.2, "#4A1E16")
    I(g, "M 11.6 45 Q 17 47.6 23 44.6", "#7D4920", w=1.8, op=0.75)
    for x0, x1 in ((49, 75), (76, 101)):
        I(g, fur_edge_d((x0, 28), (x1, 28), 12, (7, 10, 8, 9), 90), "#7A3B20", op=0.5,
          clip="M 44.4 62 C 50.3 54 50.3 32.35 62 32.35 C 70.7 32.35 69.7 46.35 75.5 46.35 C 81.3 46.35 80.3 32.35 89 32.35 C 99.7 32.35 91.8 50.8 100.6 53.2 L 99.6 70 L 50.4 70 Z")


@sym("1f999", "llama: a warm oatmeal-cream woolly llama in side view with unified scalloped fleece, long neck, tall banana ears, clean muzzle and recessed far legs, with rows of wool puffs and split toes")
def _(g):
    # Unified scalloped fluffy llama fleece body + long neck + head in warm oatmeal-cream (reads crisply on #FFFFFF, ZERO stray red dot!)
    fleece = Shape().disc(56, 66, 13).disc(70, 60, 15).disc(87, 62, 14).disc(98, 70, 12).disc(64, 78, 13).disc(82, 78, 13)
    q = quad(g, RAMP_LLAMA_WOOL, None, body=(78, 70, 29, 19), leg=30, lw=8.0, hoof="wood", head=(30, 28), hr=11, neck=28,
         snout=(-8, 6, 8, 6.5, RAMP_LLAMA_WOOL), far=_far_ramp("cream"), extra_body=fleece,
         ear=lambda g, hx, hy, hr: (ear_pt(g, hx + 2, hy - hr * 0.8, 8, 20, -6, RAMP_LLAMA_WOOL, "rose"), ear_pt(g, hx + 9, hy - hr * 0.7, 8, 20, 12, RAMP_LLAMA_WOOL, "rose")),
         tail=lambda g, x, y: P(g, circ(x + 2, y + 2, 6.2), RAMP_LLAMA_WOOL, sh=False), legx=(58, 68, 88, 98))
    # Subtle soft warm peach cheek blush (NO stray crimson dot on nose bridge!)
    blush(g, 33, 33, 3.5, 2.2, "#FF9494", 0.38)
    cloven(g, q, 8.0, "#6B3322")
    I(g, "M 17.6 36.4 Q 22 38.8 27 36.2", "#8F6A46", w=1.8, op=0.8)
    wool_scallops(g, (((56, 63), (66, 58), (79, 61), (88, 58), (100, 65)), ((50, 73), (59, 71), (72, 75), (82, 72), (94, 75)), ((60, 85), (69, 83), (81, 85))), "#A37A4E", 0.5)


@sym("1f992", "giraffe: a yellow giraffe in side view with unified long spotted neck, golden-cream muzzle, short tail tuft well above ground and recessed far legs, with a mouth line and cloven hooves")
def _(g):
    def g_ear(g, hx, hy, hr):
        ear_pt(g, hx + 8.5, hy - hr * 0.35, 8, 12, 62, "yellow", "rose")
        for dx, dy in ((-2, -14), (6, -13)):
            L(g, f"M {hx + dx} {hy - 8} V {hy + dy}", 3, "brown", sh=False)
            P(g, circ(hx + dx, hy + dy, 2.8), "brown", sh=False, flat=True)
    # mane first: the neck covers its inner half, so it sits on the back edge of the neck
    P(g, ribbon_d([(36, 15), (44, 23), (52, 37), (59, 50), (68, 56)], 10, 4), "brown", sh=False, flat=True)
    # Shortened tail ending cleanly around y=96 (well ABOVE y=112 hoof baseline!)
    q = quad(g, "yellow", "cream", body=(78, 72, 29, 19), leg=34, lw=8.0, hoof="brown", head=(32, 24), hr=10, neck=36,
             snout=(-8, 4, 8, 6, "sand"), ear=g_ear, tail=tail_tuft("yellow", "brown", length=24), legx=(58, 68, 89, 99))
    cloven(g, q, 8.0, "#4A1E16")
    I(g, "M 19.4 31 Q 23.6 33 28.4 30.6", "#7D4920", w=1.8, op=0.75)
    # Spots along unified neck & torso
    for x, y, r_ in ((44, 33, 4), (45.5, 44, 4.4), (55, 45.5, 3.8), (54, 57, 5)):
        I(g, ell(x, y, r_, r_ * 0.86), "#A8582E", op=0.88, clip=q["coat_d"])
    bcl = q["body_d"]
    for x, y in ((68, 64), (82, 66), (95, 70), (62, 76), (76, 78), (90, 78)):
        I(g, ell(x, y, 5.4, 4.4), "#A8582E", op=0.88, clip=bcl)


@sym("1f98f", "rhinoceros: a grey rhino in side view with unified heavy shoulder/neck, bold shaded ivory-slate double horns, short armor folds and recessed far legs, with three pale toenails per foot, ringed horns and leg creases")
def _(g):
    q = quad(g, "fur_gray", RAMP_RHINO_BELLY, body=(76, 62, 37, 26), leg=26, lw=15.5, hoof="rock", head=(30, 61), hr=17, snout=(-12, 8, 14, 10, "fur_gray"), eye=False, nose_c=None,
             ear=lambda g, hx, hy, hr: ear_pt(g, hx + hr * 0.5, hy - hr * 0.8, 10, 14, 10, "fur_gray", "rose"),
             tail=lambda g, x, y: L(g, f"M {x} {y + 6} Q {x + 8} {y + 14} {x + 4} {y + 26}", 4, "fur_gray", sh=False),
             legx=(50, 64, 88, 102))
    # Bold warm-ivory-to-slate primary horn + small secondary horn tucked clearly left of the eye!
    horn_d = "M 7.5 68 C 7 57 8.5 46 12.5 37 C 13 35.8 14.4 35.8 15 37 C 19 46 23 56 25 66 C 22 72 11 73.5 7.5 68 Z"
    P(g, horn_d, RAMP_RHINO_HORN, sh=True, bbox=(8, 38, 24, 71), gloss=True, crown=0.6)
    I(g, "M 5 58.6 Q 15 64 27 58.8 M 5 51.8 Q 15 56.8 26 52", "#5E564B", w=1.6, op=0.5, clip=horn_d)
    P(g, "M 19.6 62 C 20.6 57 22.4 53 24.6 49.8 C 25.2 49 26.2 49 26.6 50 C 28 54 29 58 29.4 62 C 28 65.6 22 66 19.6 62 Z", RAMP_RHINO_HORN, sh=False, bbox=(20, 52, 30, 66), gloss=False)
    I(g, ell(10.5, 74, 2.6, 2.0), "#26111F")
    eye_s(g, 33, 56, 3.2)
    for d in ("M 56 36 L 61 36 C 55 46 54 54 56 63 C 52 56 52 46 56 36 Z", "M 91 36 L 96 36 C 95 46 97 54 101 60 C 94 56 91 46 91 36 Z"):
        I(g, d, "#4A3B61", op=0.3, clip=q["coat_d"])
    for i, x in enumerate(q["xs"]):
        y = q["ybot"] - (3.5 if i in (1, 2) else 0)
        for dx in (-4.4, 0, 4.4):
            P(g, ell(x + dx, y - 2.3, 1.9, 2.2), RAMP_RHINO_HORN, sh=False, flat=True)
    I(g, "M 43 75 Q 47 78.4 54.6 77.2 M 42.6 81.6 Q 48 84.6 55 83 M 92 78 Q 98 81.4 106 79 M 92 85 Q 98 88 106 86", "#4A3B61", w=1.9, op=0.35, clip=q["coat_d"])


@sym("1f99b", "hippopotamus: a purple-grey hippo in side view with unified seamless neck/shoulder, crisp snout smile, darker recessed far legs and clear shaded toes, with neck folds, leg creases and bristle dots on the snout")
def _(g):
    q = quad(g, "rock", RAMP_HIPPO_BELLY, body=(80, 66, 35, 26), leg=20, lw=16.5, hoof=None, head=(35, 62), hr=20, snout=(-14, 8, 14, 12, "rock"),
             ear=lambda g, hx, hy, hr: ear_rd(g, hx + hr * 0.55, hy - hr * 0.8, 5.2, "rock", "rose"),
             tail=lambda g, x, y: L(g, f"M {x} {y + 8} Q {x + 6} {y + 14} {x + 2} {y + 22}", 5, "rock", sh=False),
             legx=(56, 70, 90, 104))
    # Crisp shaded hippo toe pads visible on #FFFFFF
    for i, x in enumerate(q["xs"]):
        yb = q["ybot"] - (3.5 if i in (1, 2) else 0)
        for dx in (-4.2, 0, 4.2):
            P(g, ell(x + dx, yb - 2.2, 2.6, 2.4), "fur_gray", sh=False, bbox=(x - 8, yb - 6, x + 8, yb + 2))
    # Shorter crisp mouth smile staying cleanly along the heavy snout (never slashing across neck!)
    I(g, "M 11 75 Q 25 80 39 74", "#3C3258", w=2.6)
    I(g, Shape().disc(17, 64, 2.4), "#26111F")
    I(g, "M 57 48 Q 62.6 58 59 70 M 64.6 50 Q 69 58 67 66", "#3C3258", w=2.2, op=0.4)
    I(g, "M 50 84.6 Q 55 87.4 61.6 86 M 94 82 Q 101 85.4 110 82 M 95 88.4 Q 101 91 109 88.6", "#3C3258", w=1.9, op=0.38, clip=q["coat_d"])
    for x, y in ((23, 66), (28, 69.4), (22, 71.4)):
        I(g, Shape().disc(x, y, 1.1), "#3C3258", op=0.6)


def _rodent(g, fur, ear_in, tail_c, is_rat=False):
    """Unified full-scale rodent filling y=30..112 with solidly attached pink nose tip & 4-paw depth."""
    if is_rat:
        # Longer thicker pink rat tail sweeping HIGH into y=30..82
        L(g, "M 94 78 C 118 76 118 32 94 34 C 82 35 80 46 88 50", 5.2, tail_c, sh=True, flat=False)
        # Sleeker elongated rat body + pointed snout unified seamlessly!
        body_d = (
            "M 14 78 C 14 70 28 60 44 54 C 58 46 82 48 96 64 "
            "C 104 74 102 90 90 96 C 72 102 44 100 28 92 C 18 88 14 84 14 78 Z"
        )
        ear_r, ear_x, ear_y = 10.5, 48, 50
        back_ear = (40, 48, 8.5)
    else:
        # Delicate curved mouse tail
        L(g, "M 94 84 C 118 84 118 46 102 44 C 94 44 92 54 99 56", 4.0, tail_c, sh=True, flat=False)
        # Plumper cute mouse body + tapered snout unified seamlessly!
        body_d = (
            "M 14 82 C 14 73 26 62 42 54 C 56 44 82 46 96 62 "
            "C 104 74 102 92 88 98 C 68 104 42 102 26 94 C 18 90 14 86 14 82 Z"
        )
        ear_r, ear_x, ear_y = 14.5, 49, 48
        back_ear = (38, 45, 11.5)

    # Subtle far-side back ear & recessed far paws
    P(g, circ(back_ear[0], back_ear[1], back_ear[2]), _far_ramp(fur), sh=False, bbox=(24, 30, 60, 62))
    P(g, ell(46, 100, 7.5, 4.2), "rose", sh=False)
    P(g, ell(76, 100, 8.5, 4.2), "rose", sh=False)
    # Unified seamless head + tapered snout + arched torso!
    P(g, body_d, fur, sh=True, bbox=(14, 44, 104, 104), gloss=True, crown=0.65)
    # Front ear with pink inner
    P(g, circ(ear_x, ear_y, ear_r), fur, sh=True, bbox=(ear_x - ear_r, ear_y - ear_r, ear_x + ear_r, ear_y + ear_r), gloss=True)
    P(g, circ(ear_x, ear_y, ear_r * 0.62), ear_in, sh=False, flat=True)
    # Solidly attached warm-pink nose RIGHT ON THE SNOUT TIP (readable on BOTH #FFFFFF and #1E1F22, ZERO floating gap!)
    nx, ny = (14, 78) if is_rat else (14, 82)
    P(g, circ(nx, ny, 4.2), "rose", sh=False, bbox=(nx - 5, ny - 5, nx + 5, ny + 5), gloss=True)
    eye_s(g, 30, 68 if is_rat else 70, 3.6)
    whiskers_side(g, 24, 78 if is_rat else 80, 14, 4.2, col="#3B1A2E", op=0.72)
    # Near cute pink rodent paws
    P(g, ell(38, 102, 8.5, 4.8), "pink", sh=True, bbox=(29, 97, 47, 107))
    P(g, ell(82, 102, 10.5, 5.0), "pink", sh=True, bbox=(71, 97, 93, 107))
    I(g, "M 33 101.4 L 32.4 103.8 M 36.6 101.8 L 36.2 104.8", "#9C1650", w=1.6, op=0.7, clip=ell(38, 102, 8.5, 4.8))
    I(g, "M 75.6 101.4 L 75 104 M 79.4 101.8 L 79 105", "#9C1650", w=1.6, op=0.7, clip=ell(82, 102, 10.5, 5))
    coat_c = "#33304F" if is_rat else "#5D6896"
    I(g, "M 74 93 C 67 84 72 72 85 71", coat_c, w=2.1, op=0.45)
    if is_rat:
        horn_rings(g, ((94, 78), (118, 76), (118, 32), (94, 34)), 5.2, 5.2, (0.3, 0.39, 0.48, 0.57, 0.66, 0.75, 0.84, 0.93), "#9C1650", 0.5)
        horn_rings(g, ((94, 34), (82, 35), (80, 46), (88, 50)), 5.2, 5.2, (0.08, 0.3, 0.52), "#9C1650", 0.5)


@sym("1f401", "mouse: a full-scale soft grey mouse in left-facing side view with unified tapered snout, solidly attached pink nose, two big round pink-inner ears, pink paws with toe lines, a haunch line and a curved tail")
def _(g):
    _rodent(g, "fur_gray", "pink", "pink", is_rat=False)


@sym("1f400", "rat: a full-scale sleek grey-brown rat in left-facing side view with elongated unified snout, solidly attached pink nose, set-back ears, high-curving ringed pink tail, a haunch line, toe lines and four-paw depth")
def _(g):
    _rodent(g, "rock", "rose", "pink", is_rat=True)


@sym("1f407", "rabbit: a pearl-white rabbit in left-facing side view with a single unified white_fur silhouette (no internal stroke seams), tall pink-inner ears, plump body and crisp light-mode rim, with a haunch line, toe lines and a small mouth")
def _(g):
    # Back ear slightly behind
    g.xf = R(12, 54, 44)
    P(g, ell(54, 28, 8, 24), "white_fur", hem=True, sh=False, bbox=(44, 4, 64, 52))
    P(g, ell(54, 28, 4, 18), "pink", sh=False, flat=True)
    g.xf = None
    # Single unified bunny silhouette (head + muzzle + plump torso + front leg/paw + hind foot + fluffy tail!) -> ZERO internal seams!
    bunny = (
        Shape()
        .fill(circ(108, 78, 11))
        .fill(ell(86, 103, 22, 8.5))
        .fill(rr(44, 82, 13, 26, 6.5))
        .fill(ell(46, 108, 10.5, 5.2))
        .fill(ell(77, 80, 34, 28))
        .fill(circ(46, 60, 20))
        .fill(ell(31, 66, 9.5, 7.5))
    )
    P(g, bunny, "white_fur", hem=True, sh=True, bbox=(20, 40, 120, 114), gloss=True, crown=0.56)
    # Front ear layered cleanly over crown
    g.xf = R(-6, 44, 44)
    P(g, ell(44, 28, 8.5, 24), "white_fur", hem=True, sh=True, bbox=(34, 4, 54, 52), gloss=False)
    P(g, ell(44, 28, 4.2, 18), "pink", sh=False, flat=True)
    g.xf = None
    I(g, ell(25.2, 64.2, 3.0, 2.5), "#F2639C")
    eye_s(g, 38, 56, 3.4)
    I(g, "M 64.4 97 C 58.6 86 65 72 80 71", "#8291C6", w=2.2, op=0.65)
    I(g, "M 40 107 V 110 M 44.4 107.4 V 110.8", "#6B79B0", w=1.6, op=0.75, clip=ell(46, 108, 10.5, 5.2))
    I(g, "M 68.4 102.8 V 105.4 M 72.4 103.6 V 107", "#6B79B0", w=1.6, op=0.75, clip=ell(86, 103, 22, 8.5))
    I(g, "M 26.4 69.4 Q 29.4 71.8 32.6 69.8", "#6B79B0", w=1.8, op=0.85)


@sym("1f43f", "chipmunk: a brown chipmunk in left-facing side view with dark and cream back stripes, a bushy striped tail curled up over its back and small tucked feet")
def _(g):
    tail_d = ("M 80 102 C 108 108 124 88 120 62 C 117 36 100 18 80 20 C 64 22 58 36 66 43 C 72 48 80 42 87 48 "
              "C 97 57 94 74 82 84 Z")
    P(g, tail_d, "wood", sh=True, bbox=(58, 18, 122, 106), gloss=False, crown=0.6)
    I(g, "M 90 98 C 112 92 112 66 106 50 C 100 34 84 28 70 36", "#54222D", w=5.0, op=0.9, clip=tail_d)
    P(g, ell(56, 106, 8, 5), _far_ramp("wood"), sh=False)
    ear_pt(g, 47, 49, 14, 18, 12, "wood", "sand")
    body_d = ("M 16 70 C 15 62 24 57 29 53 C 34 44 46 42 55 48 C 61 53 66 57 74 59 C 90 64 99 76 97 90 C 96 102 88 108 76 108 "
              "L 46 108 C 38 108 34 101 35 91 C 30 84 17 80 16 70 Z")
    P(g, body_d, "wood", sh=True, bbox=(16, 44, 99, 108), gloss=False, crown=0.68,
      clip=outside("M 5 71 C 20 79.6 33 75.6 43 81.4 C 52.2 88.8 52.4 100 46.6 114 H 5 Z"))
    P(g, "M 10 70 C 22 78 34 74 44 80 C 54 88 54 100 48 114 H 20 Z", "cream", sh=False, clip=body_d, bbox=(16, 68, 54, 108), gloss=False)
    for d, c in (("M 52 48 C 62 60 88 58 104 82", "#54222D"), ("M 52 58 C 62 70 84 70 100 92", "#FFF3C9"), ("M 52 68 C 60 80 80 80 96 102", "#54222D")):
        I(g, d, c, w=4.8, clip=body_d)
    I(g, "M 19 66 Q 32 56 50 55", "#54222D", w=3.2, op=0.85, clip=body_d)
    eye_s(g, 33, 63, 4.0)
    I(g, ell(19.5, 69.5, 3.0, 2.6), "#26111F")
    I(g, "M 21 76 Q 26 79 30 75", "#54222D", w=1.8)
    for x, w in ((44, 9.5), (80, 13)):
        P(g, ell(x, 107.5, w, 5.2), "sand", sh=True, bbox=(x - w, 102, x + w, 113))
    P(g, ribbon_d([(52, 82), (46, 90), (34, 90)], 11, 8), "wood", sh=True, bbox=(28, 76, 58, 96), gloss=False)


@sym("1f9ab", "beaver: a full-scale arched brown beaver with unified head/body, twin split buck teeth in warm ivory, short paws and a charcoal-brown cross-hatched paddle tail, with toe lines")
def _(g):
    # Charcoal-brown flat paddle tail strictly inside x<=118 with diagonal cross-hatch scale pattern!
    tail_d = ell(101, 94, 17.5, 9.5)
    P(g, tail_d, "fur_dark", sh=True, bbox=(83, 84, 118, 104), gloss=True, crown=0.55)
    I(g, " ".join(f"M {x - 4} 84 L {x + 8} 104 M {x + 8} 84 L {x - 4} 104" for x in range(86, 116, 7)), "#26111F", w=1.5, op=0.58, clip=tail_d)
    dark_rim(g, tail_d, op=0.52, k=(1.4, 1.7), color="#C0CAFF")
    # Recessed far paws & subtle far ear
    P(g, circ(40, 44, 6.2), _far_ramp("brown"), sh=False)
    P(g, ell(46, 104, 9, 5), _far_ramp("brown"), sh=False)
    P(g, ell(76, 104, 10, 5), _far_ramp("brown"), sh=False)
    # Full-scale arched-back unified beaver head + neck + plump body (fills y=34..108!)
    beaver_body = (
        Shape()
        .fill(ell(66, 74, 34, 29))
        .fill(ell(34, 62, 20, 18.5))
        .fill(rpoly([(36, 46), (62, 46), (62, 92), (34, 80)], 10))
    )
    P(g, beaver_body, "brown", sh=True, bbox=(14, 42, 100, 104), gloss=True, crown=0.68)
    # Front ear with warm inner depth
    P(g, circ(46, 46, 7.5), "brown", sh=True, bbox=(38, 38, 54, 54))
    P(g, circ(46, 46, 4.2), "wood", sh=False, flat=True)
    # Warm wood muzzle, recessed dark lip shadow & distinct TWIN BUCK TEETH with crisp center cleft!
    P(g, ell(22, 71, 11, 8.5), "wood", sh=False, bbox=(11, 62, 33, 80), gloss=False)
    I(g, "M 16 77 Q 22 79 28 77", "#3D1814", w=3.2)
    P(g, rr(18, 77, 4.4, 9.5, 1.4), RAMP_BEAVER_TOOTH, sh=False, bbox=(18, 77, 23, 87))
    P(g, rr(22.8, 77, 4.4, 9.5, 1.4), RAMP_BEAVER_TOOTH, sh=False, bbox=(22, 77, 28, 87))
    I(g, "M 22.6 77 V 86", "#5E432C", w=1.2, op=0.8)
    eye_s(g, 30, 58, 3.6)
    I(g, ell(14, 67, 3.4, 2.6), "#26111F")
    # Short stout near beaver paws
    P(g, ell(40, 105, 10.5, 5.8), "brown", sh=True, bbox=(29, 99, 51, 111))
    P(g, ell(80, 105, 12.0, 5.8), "brown", sh=True, bbox=(68, 99, 92, 111))
    I(g, "M 34 104 L 33.4 107 M 38.4 104.4 L 38 107.8", "#3D1814", w=1.7, op=0.65, clip=ell(40, 105, 10.5, 5.8))
    I(g, "M 73.4 104 L 72.8 107 M 78 104.4 L 77.6 107.8", "#3D1814", w=1.7, op=0.65, clip=ell(80, 105, 12, 5.8))


@sym("1f994", "hedgehog: a spiky dark brown hedgehog with rows of light and dark quills across its back, in left-facing side view with a smoothly rounded rear rump inside the safe zone, tan face, pink-brown snout and little feet")
def _(g):
    # Rounded rear rump curvature on the quill dome (ZERO ruler-flat horizontal cut or sharp corner at (114,98)!)
    pts = []
    for i in range(26):
        a = math.radians(-160 + i * 7.6)
        for r_, da in ((44, 0), (34, 3.8)):
            ang = a + math.radians(da)
            pts.append((72 + r_ * 1.08 * math.cos(ang), 74 + r_ * math.sin(ang)))
    # Smoothly rounded bottom-rear contour from rightmost quill around under rump to face
    pts = pts[1:] + [(94, 95), (56, 98), (38, 96)]
    P(g, Shape().fill(rpoly(pts, 2.2)).fill(ell(72, 78, 39, 24.5)), "brown", sh=True, bbox=(22, 32, 120, 103), gloss=True, crown=0.7)
    for r_, a0, step, n, col in ((31.6, -122, 14, 11, "#5A2A1E"), (24.6, -115, 17, 9, "#E0AC78"), (17.6, -106, 22, 7, "#5A2A1E"), (10.6, -92, 32, 5, "#E0AC78")):
        marks = [(72 + (r_ - 7) * 1.08 * math.cos(math.radians(a0 + i * step)), 74 + (r_ - 7) * math.sin(math.radians(a0 + i * step)), 8, a0 + i * step) for i in range(n)]
        tufts(g, marks, col, 0.7, 2.4)
    face_d = "M 36 98 C 18 97 8 88 10 81 C 13 74 26 72 34 66 C 40 58 50 56 58 61 C 68 68 68 84 62 93 C 57 99 47 99 36 98 Z"
    P(g, face_d, "sand", bbox=(8, 58, 68, 100), gloss=True)
    I(g, Shape().disc(12.5, 82, 3.4), "#26111F")
    eye_s(g, 32, 80, 3.4)
    P(g, circ(52, 63, 7.5), "sand", sh=True)
    P(g, circ(52, 63.5, 3.8), "skin", sh=False, flat=True)
    for x in (44, 72):
        P(g, ell(x, 102, 8, 5), "sand", sh=False, flat=True)
    I(g, "M 40 101.8 L 39.4 104.2 M 43.4 102.2 L 43 105", "#7A3E26", w=1.5, op=0.7, clip=ell(44, 102, 8, 5))
    I(g, "M 68 101.8 L 67.4 104.2 M 71.4 102.2 L 71 105", "#7A3E26", w=1.5, op=0.7, clip=ell(72, 102, 8, 5))
    I(g, "M 17 89.4 Q 23 92 28 88.6", "#7A3E26", w=1.9, op=0.75)


@sym("1f987", "bat: a centered dark violet bat seen from the front with wide scalloped wings ribbed by finger bones strictly inside the safe zone, crisp eyes, smile with fangs and dark-mode rim light")
def _(g):
    # Narrowed wingspan strictly inside x=10..118 (zero bleed crowding at x=122!)
    for s in (-1, 1):
        wd = (
            f"M {64 + s * 11} 51.1 C {64 + s * 36} 26 {64 + s * 55} 30 {64 + s * 54} 44 "
            f"C {64 + s * 51} 54 {64 + s * 52} 60 {64 + s * 49} 70 "
            f"C {64 + s * 42} 62 {64 + s * 36} 70 {64 + s * 33} 80 "
            f"C {64 + s * 27} 70 {64 + s * 20} 74 {64 + s * 13} 84 L {64 + s * 5} 60 L {64 + s * 5} 49.5 Z"
        )
        P(g, Shape().fill(wd), "fur_dark", sh=True, bbox=(10, 26, 118, 84), gloss=True)
        wx, wy = 64 + s * 41, 39
        bones = [taper_d((wx, wy), (wx + s * bx, wy + 10), (64 + s * (tx - 64), ty - 12), (64 + s * (tx - 64), ty), 2.8, 1.2)
                 for tx, ty, bx in ((112.4, 66.4, 4), (96.6, 76, 0), (77.6, 79.6, -3))]
        I(g, " ".join(bones), "#A492C6", op=0.6)
    P(g, ell(64, 76, 14.5, 22), "fur_dark", bbox=(49, 54, 79, 98), gloss=True)
    for s in (-1, 1):
        ear_pt(g, 64 + s * 10, 52, 12, 20, s * 10, "fur_dark", "rose")
    P(g, circ(64, 62, 14), "fur_dark", sh=False, bbox=(50, 48, 78, 76), gloss=True)
    g.sh.append(Shape().fill(circ(64, 62, 14)))  # part of the silhouette, otherwise the rim light crosses the forehead
    # Sharp glowing yellow eyes, pink nose & cute smile arc anchoring both crisp white fangs!
    I(g, Shape().disc(58, 60, 3.2) + Shape().disc(70, 60, 3.2), "#FFE03D")
    I(g, Shape().disc(58, 60, 1.3) + Shape().disc(70, 60, 1.3), "#26111F")
    I(g, Shape().disc(64, 65.5, 2.3), "#FF6BA6")
    I(g, "M 58 69.5 Q 64 72 70 69.5", "#1E1129", w=2.0)
    I(g, rpoly([(59, 69.5), (62, 69.5), (60.5, 74.5)], 0.5) + " " + rpoly([(66, 69.5), (69, 69.5), (67.5, 74.5)], 0.5), "#FFFFFF")
    coat_rim(g)


@sym("1f9a5", "sloth: a brown sloth hanging under a wooden branch by its two arms and two legs, claws hooked over the branch, with a shaggy fringe over a pale face and dark eye patches")
def _(g):
    far = _far_ramp("fur_tan")
    L(g, "M 40 66 C 30 54 24 40 24 26", 13, far, sh=False, flat=False)
    L(g, "M 84 70 C 82 54 80 40 80 26", 14, far, sh=False, flat=False)
    branch_d = "M 12 22 C 40 17 88 17 116 22 C 122 23 122 33 116 33 C 88 29 40 29 12 33 C 6 33 6 23 12 22 Z"
    P(g, branch_d, "wood", sh=True, bbox=(7, 17, 121, 34), gloss=False, crown=0.55)
    P(g, ell(72, 80, 36, 24), "fur_tan", sh=True, bbox=(36, 56, 108, 104), gloss=True, crown=0.68)
    L(g, "M 58 78 C 46 62 44 44 51 26", 14, "fur_tan", sh=True, flat=False)
    L(g, "M 94 80 C 112 66 112 42 101 26", 15, "fur_tan", sh=True, flat=False)
    for x in (23, 51, 79, 101):
        for dx in (-4.5, 4):
            P(g, ribbon_d([(x + dx, 26), (x + dx - 0.5, 15), (x + dx + 5, 12.5), (x + dx + 7.5, 18)], 6.0, 1.8), RAMP_SLOTH_CLAW, sh=True, bbox=(x - 8, 10, x + 14, 28))
    P(g, ell(40, 82, 25, 23), "fur_tan", sh=True, bbox=(15, 59, 65, 105), gloss=True, crown=0.6)
    P(g, ell(39, 85, 20, 17.5), "cream", sh=False, bbox=(19, 67, 59, 103), crown=0.52)
    I(g, fur_edge_d((20, 58), (58, 58), 10, (6, 9, 7, 10, 7), 90), "#D89C58", clip=ell(39, 85, 20, 17.5))
    for s in (-1, 1):
        P(g, Shape().fill(ell(39 + s * 10.5, 83, 5.6, 9)).tf(R(s * 42, 39 + s * 10.5, 83)), "brown", sh=False, flat=True)
    for s in (-1, 1):
        eye(g, 39 + s * 9, 82, 3.8)
    I(g, ell(39, 90, 4.4, 3.2), "#26111F")
    I(g, "M 33 95.5 Q 39 99.5 45 95.5", INKC, w=2.4)


@sym("1f9a6", "otter: a brown river otter floating on its back in water, with a broad flat head, cream muzzle and belly, small round ears, paws on its chest, webbed hind feet and a thick tail")
def _(g):
    P(g, ribbon_d([(86, 84), (104, 84), (114, 72), (114, 56)], 25, 13), "brown", sh=True, bbox=(80, 48, 122, 100), gloss=False)
    body_d = ("M 34 64 C 52 58 68 66 84 68 C 100 70 108 80 104 90 C 100 100 84 102 64 102 C 42 102 24 94 24 80 C 24 73.5 28 67.4 34 64 Z")
    P(g, body_d, "brown", sh=True, bbox=(24, 60, 108, 102), gloss=True, crown=0.65)
    P(g, "M 30 66 C 50 68 66 76 82 76 C 94 76 101 80 97.4 86 C 92 94.5 52 92 34 80 C 30.6 77.4 29 71.6 30 66 Z", "cream", sh=False, clip=body_d, bbox=(30, 66, 100, 94), gloss=False)
    for x, y, a in ((86, 66, -12), (101, 72, 22)):
        paw = Shape().fill(rr(x - 5.5, y - 8, 11, 18, 5.5)).disc(x - 4.6, y - 7, 3.4).disc(x, y - 9, 3.6).disc(x + 4.6, y - 7, 3.4).tf(R(a, x, y))
        P(g, paw, "wood", sh=True, bbox=(x - 12, y - 14, x + 12, y + 12), gloss=False)
    for x in (24, 56):
        P(g, circ(x, 33, 7), "brown", sh=True, bbox=(x - 7, 26, x + 7, 40))
        P(g, circ(x, 33.5, 3.4), "wood", sh=False, flat=True)
    P(g, ell(40, 50, 25, 21), "brown", sh=True, bbox=(15, 29, 65, 71), gloss=True, crown=0.68)
    P(g, Shape().fill(ell(33, 59, 11, 9)).fill(ell(47, 59, 11, 9)).fill(ell(40, 62, 10, 8)), "cream", sh=False, bbox=(22, 50, 58, 70), gloss=False)
    eye_s(g, 30, 46, 3.8)
    eye_s(g, 50, 46, 3.8)
    I(g, rpoly([(34.5, 52), (45.5, 52), (40, 58)], 2.4), "#26111F")
    I(g, "M 40 57 V 61 M 34 62 Q 37 65 40 61 Q 43 65 46 62", INKC, w=2.0)
    I(g, "M 27 58 L 13 55 M 27 62 L 14 65 M 53 58 L 67 55 M 53 62 L 66 65", "#54222D", w=1.6, op=0.7)
    for x, y in ((59, 76), (73, 80)):
        P(g, Shape().fill(ell(x, y, 7, 9.5)).tf(R(-28, x, y)), "wood", sh=True, bbox=(x - 10, y - 11, x + 10, y + 11), gloss=False)
    float_on(g, 92)


@sym("1f9a8", "skunk: a black-violet skunk in side view with a continuous white stripe running cleanly under the ear along the back into a smoothly merged bushy tail, framed by a dark upper rim, with pale claws")
def _(g):
    # Smoothly merged bushy curled skunk tail flowing seamlessly from the hindquarters (ZERO sharp hanging flap at (96,82)!)
    tail_d = "M 86 78 C 116 82 125 34 104 22.5 C 99 19.8 94.6 21.6 95.6 26 C 99 42 94 55 84 64 Z"
    P(g, tail_d, "fur_dark", sh=True, bbox=(82, 20, 122, 84), gloss=True)
    # Unified dark skunk body (draw ear AFTER stripe so the stripe NEVER slashes across the ear!)
    q = quad(g, "fur_dark", None, body=(66, 74, 30, 17), leg=22, lw=9.0, hoof=None, head=(32, 66), hr=14, snout=(-10, 6, 9, 7, "fur_dark"),
             nose_c=None, eye=False, ear=None, tail=None, legx=(47, 56, 76, 86), paws=True, rim=True)
    # Back stripe and tail stripe are one shape, with the dark back still visible above it
    stripe = Shape().stroke("M 27 56 C 42 55 50 62.5 66 63.6 C 78 64.4 88 66 95 69.5", 4.8).fill("M 93 67.6 C 104 57 108 43 103.4 31 C 102.6 28.6 105 27.4 106.6 29.4 C 117 42 112 62 96 71.8 Z")
    P(g, stripe, "pearl", sh=False, bbox=(24, 26, 118, 76), gloss=False)
    # Round skunk ear layered cleanly ABOVE the white stripe!
    ear_rd(g, 39, 53, 5.2, "fur_dark", "rose")
    I(g, Shape().disc(29.5, 64.5, 4.3), "#8C7AA8", op=0.8)
    eye_s(g, 29.5, 64.5, 3.3)
    I(g, ell(14.8, 71.3, 2.8, 2.3), "#FF6BA6")
    for x in (q["xs"][0], q["xs"][3]):
        I(g, f"M {f(x - 5)} {f(q['ybot'] - 1.2)} l -0.7 1.8 M {f(x - 1.8)} {f(q['ybot'] - 0.8)} l -0.5 1.8", "#D8C8F0", w=1.6, op=0.85,
          clip=ell(x - 1.44, q["ybot"] - 0.9, 5.4, 3.24))


@sym("1f998", "kangaroo: a brown kangaroo in side view standing upright with a smooth continuous pear-shaped back spine, integrated tapered forearm with paw, subtle far ear and long tapered tail, with a mouth line, a pouch line and finger and toe lines")
def _(g):
    # Longer smoothly tapered balancing kangaroo tail
    P(g, "M 68 90 C 92 94 108.6 100.4 117 107.2 C 121.6 110.9 119.4 116.6 111 116 L 88 113 C 74 110 64 105 58 96 Z", "wood", sh=True, bbox=(58, 90, 120, 116))
    # Subtle far ear peeking behind front ear
    ear_pt(g, 50, 22, 8.5, 18, -4, _far_ramp("wood"), None)
    body_d = ("M 44 40 C 52 40 62 47 72 57 C 85 71 90 92 84 106 C 76 114 58 114 48 106 C 38.6 98.5 35.4 62 44 40 Z")
    kanga = (Shape().fill(body_d)
             .fill("M 48 20 C 58 20 62 28 62 36 C 63 45 68 52 76 62 L 56 70 L 41 50 C 41 46 40 44 38 42 Z")
             .fill(ell(48, 32, 13.5, 12.5))
             + Shape().fill(ell(31, 38, 11.5, 7.5)).tf(R(18, 31, 38)))
    P(g, kanga, "wood", sh=True, bbox=(19, 19, 90, 114), gloss=True, crown=0.7)
    P(g, ell(58, 80, 14, 17), "sand", sh=False, bbox=(44, 63, 72, 97), gloss=False)
    I(g, "M 45 82 Q 57 91 71 81", "#9A5A2C", w=2.2, op=0.7, clip=ell(58, 80, 14, 17))
    P(g, "M 64 88 C 76 88 86 98 85 110 C 85 114 81 117 75 117 L 38 117 C 34 117 32 115 33 112 C 34 109 38 108 43 108 L 62 108 C 60 102 58 94 64 88 Z", "wood", sh=True, bbox=(32, 88, 86, 117))
    ear_pt(g, 56, 24, 9.5, 20, 14, "wood", "rose")
    P(g, ribbon_d([(53, 60), (46, 71), (34, 74)], 13, 8), "wood", sh=True, bbox=(28, 52, 60, 80), gloss=False)
    eye_s(g, 44, 30, 3.2)
    I(g, Shape().disc(21.5, 38, 2.5), "#26111F")
    I(g, "M 25 42 Q 29.4 44.6 35 42.4", "#5A2A16", w=1.8, op=0.7)
    I(g, "M 38 111.6 L 37 114.6 M 43 111.6 L 42.4 115", "#5A2A16", w=1.7, op=0.65)
    I(g, "M 36 72.6 L 32.8 73 M 36.6 75.4 L 33.6 75.8", "#5A2A16", w=1.5, op=0.65)


@sym("1f9a1", "badger: a sleek low-slung grizzled grey-slate badger with a darker saddle of guard hairs in left-facing side view with unified neck/body, dark clawed short legs and cleanly clipped black-and-white badger face stripes")
def _(g):
    # Authentic low-slung grizzled slate-grey badger proportions (NOT a bloated pale-blue pig/rhino!)
    # Recessed far-side dark short legs + neat warm-ivory claws
    for x in (58, 86):
        P(g, rr(x - 5.5, 82, 11, 20, 4.5), _far_ramp("fur_dark"), sh=False)
        P(g, ell(x - 2, 100.5, 7.5, 4), _far_ramp("fur_dark"), sh=False)
        for dx in (-6, -2.5, 1):
            I(g, f"M {x + dx} 101 l -0.8 2", "#E6CFA0", w=2.0)
    # Near-side short strong dark badger legs + neat claws
    for x in (48, 94):
        P(g, rr(x - 6.0, 82, 12, 23, 5.0), "fur_dark", sh=True)
        P(g, ell(x - 2, 104, 8.6, 4.6), "fur_dark", sh=True)
        for dx in (-7, -3, 1):
            I(g, f"M {x + dx} 104.6 l -0.9 2.2", "#F0DFB8", w=2.3)
    # Short badger tail
    P(g, ell(106, 78, 8, 6), RAMP_BADGER_COAT, sh=False, bbox=(98, 72, 114, 84))
    # Unified low-slung sleek badger head + neck + grizzled grey back silhouette!
    badger_d = (
        "M 12 72 C 12 62 24 54 38 52 C 54 48 84 48 102 62 "
        "C 110 70 108 86 96 92 C 76 96 48 96 30 88 C 18 84 12 78 12 72 Z"
    )
    P(g, badger_d, RAMP_BADGER_COAT, sh=True, bbox=(12, 48, 110, 96), gloss=True, crown=0.62)
    I(g, fur_edge_d((38, 41), (110, 46), 13, (8, 10, 9, 12, 8, 13, 10, 12, 8), 74), "#4A5270", op=0.45, clip=badger_d)
    # Dark charcoal underside belly clipped inside badger_d
    P(g, "M 12 78 C 36 86 78 86 106 82 L 106 98 H 12 Z", "fur_dark", sh=False, clip=badger_d, gloss=False)
    P(g, "M 12 50 H 40 C 46 62 56 66 66 66 C 56 72 48 78 46 92 H 12 Z", "fur_dark", sh=False, clip=badger_d, gloss=False)
    I(g, "M 15 65 C 24 55 40 54 54 57 C 62 59 70 60 76 59 C 68 64 58 63 50 62 C 38 60 26 61 17 68 Z", "#FAF9FF", clip=badger_d)
    I(g, "M 15.4 78 C 27 71.8 40 74 50 72 C 56 71 62 70 66 69 C 60 76 52 78 44 78 C 34 79 24 79.8 15.4 78 Z", "#FAF9FF", clip=badger_d)
    I(g, "M 14 70 Q 28 65 52 66", "#1E1129", w=5.6, clip=badger_d)
    eye_s(g, 28, 66, 3.0)
    I(g, ell(14, 71, 3.0, 2.4), "#1E1129")
    # Small dark round badger ear with pale tip layered cleanly ABOVE stripes!
    ear_rd(g, 42, 53, 5.8, "fur_dark", "white_fur")
    coat_rim(g)
