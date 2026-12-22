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


def _taper_leg(x, top, bot, lw, tilt=0):
    """Tapered organic leg polygon narrowing slightly toward ankle/paw."""
    w0 = lw * 0.54
    w1 = lw * 0.40
    return rpoly([
        (x - w0, top),
        (x + w0, top),
        (x + tilt + w1, bot),
        (x + tilt - w1, bot),
    ], max(2.2, w1 * 0.72))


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


def belly_patch(g, ramp, body, xs, lw):
    """Underbelly between the near legs, so each leg stays joined to the flank by its own coat colour."""
    bcx, bcy, brx, bry = body
    x0, x1 = min(xs) + lw * 0.45, max(xs) - lw * 0.95
    P(g, ell((x0 + x1) / 2, bcy + bry * 0.98, (x1 - x0) / 2, bry * 0.5), ramp, sh=False, clip=barrel_d(*body), flat=True)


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
    P(g, unified, fur, hem=hm, sh=True, bbox=coat, gloss=True, crown=0.68)
    if hoof:
        hoof_at(xs[0], ybot)
        hoof_at(xs[3], ybot)

    if belly:
        belly_patch(g, belly, body, xs, lw)

    if snout:
        sx, sy, srx, sry, ramp = snout
        s_ramp = ramp or fur
        P(g, ell(hx + sx, hy + sy, srx, sry), s_ramp, sh=True, hem=(s_ramp in ("pearl", "white_fur")), bbox=(hx + sx - srx, hy + sy - sry, hx + sx + srx, hy + sy + sry), crown=0.52)
        if nose_c:
            I(g, ell(hx + sx - srx * 0.78, hy + sy - sry * 0.12, 2.7, 2.2), "#26111F")
    if ear:
        ear(g, hx, hy, hr)
    if eye:
        eye_s(g, hx - hr * 0.1, hy - hr * 0.18, 3.2)
    if rim:
        rim_all(g, op=0.48, k=(2.2, 2.6), color="#C0CAFF")
    return dict(hx=hx, hy=hy, hr=hr, bcx=bcx, bcy=bcy, brx=brx, bry=bry, ybot=ybot, top=top, xs=xs, body_d=barrel_d(bcx, bcy, brx, bry),
                coat_d=silhouette_d(body, (hx, hy), hr, xs, ybot - lift, lw))


def ear_p(w=12, h=16, rot=0, fur="brown", inner="rose", dx=0.1, dy=-0.9):
    return lambda g, hx, hy, hr: ear_pt(g, hx + hr * dx, hy + hr * dy, w, h, rot, fur, inner)


def ear_f(fur="brown", w=14, h=24):
    def f_(g, hx, hy, hr):
        P(g, Shape().fill(ell(hx + hr * 0.45, hy + hr * 0.3, w / 2, h / 2)).tf(R(-12, hx + hr * 0.45, hy)), fur, sh=True, bbox=(hx, hy - h / 2, hx + hr + w, hy + h), gloss=True)
    return f_


def ear_leaf(g, x, y, fur, inner, ln=9.5, rot=22, hem=False):
    """Leaf ear lying back from its root at (x, y)."""
    m = R(rot, x, y)
    d = f"M {f(x - 1.5)} {f(y - 2.6)} C {f(x + ln * 0.5)} {f(y - 7.5)} {f(x + ln * 1.2)} {f(y - 5)} {f(x + ln * 1.5)} {f(y)} C {f(x + ln * 1.2)} {f(y + 5.4)} {f(x + ln * 0.4)} {f(y + 5.6)} {f(x - 1.5)} {f(y + 2.6)} Z"
    P(g, Shape().fill(d).tf(m), fur, sh=True, hem=hem, bbox=(x - 2, y - 8, x + ln * 1.6, y + 10))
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


@sym("1f412", "monkey: a brown monkey in left-facing side view with unified seamless neck/torso, recessed far limbs, rounded paws, pale face, round ear and long curling tail")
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


@sym("1f415", "dog: a tan dog in left-facing side view with unified neck/torso, distinct brown floppy ear in front of a red collar with gold tag, rounded paws and curved upright tail")
def _(g):
    # Draw unified body without ear first so collar wraps cleanly around neck, then layer distinct brown floppy ear IN FRONT!
    q = quad(g, "fur_tan", "cream", head=(28, 46), snout=(-12, 7, 10, 8, "cream"), ear=None, tail=tail_up("fur_tan", 8), paws=True)
    L(g, "M 52 30 C 53 45 48 58 32 68", 7, "red", sh=False, clip=q["coat_d"], bbox=(32, 34, 54, 70))
    P(g, circ(39.5, 68, 4.4), "gold", sh=True, bbox=(35, 63.6, 44, 72.4), gloss=True)
    I(g, Shape().disc(38, 66.6, 1.1), "#FFFFFF", op=0.85)
    # Distinct dark-brown floppy dog ear layered cleanly in front of neck/collar!
    ear_f("brown", 12, 25)(g, 28, 46, 16)


@sym("1f415-200d-1f9ba", "service dog: a tan dog in side view wearing a contoured orange vest with chest/belly straps, harness handle and white cross, floppy brown ear and rounded paws")
def _(g):
    q = quad(g, "fur_tan", "cream", head=(28, 46), snout=(-12, 7, 10, 8, "cream"), ear=None, tail=tail_up("fur_tan", 8), paws=True)
    bcl = q["body_d"]
    # Top harness handle loop
    L(g, "M 56 44 Q 68 30 82 44", 3.6, "fur_dark", sh=False, flat=True)
    # Straps go first and are clipped to the torso so they run under the vest and around the chest and belly
    L(g, "M 54 56 Q 44 60 36 69", 5.2, "fur_dark", sh=False, flat=True, clip=q["coat_d"])
    L(g, "M 72 70 Q 74 78 72 88", 5.2, "fur_dark", sh=False, flat=True, clip=bcl)
    # Contoured orange service vest clipped strictly to the torso (sh=False so zero shadow leaks outside!)
    P(g, "M 50 36 Q 45 56 51 75 Q 72 80 94 75 Q 100 56 95 36 Z", "orange", sh=False, clip=bcl, bbox=(48, 38, 96, 80), gloss=True)
    # Crisp white rescue cross on the orange vest
    I(g, Shape().fill(rr(70, 50, 6, 16, 1)).fill(rr(65, 55, 16, 6, 1)), "#FFFFFF")
    # Distinct brown floppy ear layered cleanly in front
    ear_f("brown", 12, 25)(g, 28, 46, 16)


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


@sym("1f408", "cat: an orange tabby in left-facing side view, its head in three-quarter view with wide triangular ears rooted in the skull, two glossy eyes, a short cream muzzle, a pink nose, whiskers, angled hind legs and a tall curved tail")
def _(g):
    q = cat_quad(g, "orange", "cream")
    for x in (66, 78, 90):
        I(g, f"M {x} 45 q 3 9 -1 16", "#B8481F", w=3.4, op=0.6, clip=q["body_d"])
    cat_head(g, "orange", "pink", "cream")
    I(g, "M 26.6 35 L 27 38.6 M 32 33.4 L 31.6 38.6 M 37.4 33.4 L 36 37.8", "#B8481F", w=2.4, op=0.7)
    cat_eyes(g)
    cat_face(g, INKC, "#5C2820")


@sym("1f408-200d-2b1b", "black cat: a dark violet-charcoal cat in left-facing side view, its head in three-quarter view with wide triangular ears rooted in the skull, glowing yellow-green slit eyes, a pink nose, pale whiskers, angled hind legs and a dark-mode rim light")
def _(g):
    cat_quad(g, "fur_dark")
    cat_head(g, "fur_dark", "rose", "rock", 0.45)
    for x, k in ((33.5, 1), (19, 0.76)):
        I(g, ell(x, 45.5, 4.5 * k, 5), "#E6FF6B")
        I(g, ell(x - 0.7 * k, 45.5, 1.5 * k, 4.1), "#26111F")
        I(g, Shape().disc(x - 1.9 * k, 43.6, 0.95), "#FFFFFF")
    cat_face(g, "#C4D0FF", "#C4D0FF")
    rim_all(g, op=0.48, k=(2.2, 2.6), color="#C0CAFF")


@sym("1f405", "tiger: an orange tiger in left-facing side view, its head in three-quarter view with round ears, two glossy eyes and a short white muzzle, bold stripes on the head, back and legs, a white belly, angled hind legs and a striped tail")
def _(g):
    def t_tail(g, x, y):
        tp = ((x, y), (x + 14, y - 4), (x + 19, y + 18), (x + 10, y + 34))
        L(g, f"M {x} {y} C {x + 14} {y - 4} {x + 19} {y + 18} {x + 10} {y + 34}", 7.6, "orange", sh=True)
        for t in (0.30, 0.55, 0.78):
            px, py = bez(*tp, t)
            I(g, ell(px, py, 4.2, 2.4), "#26111F", op=0.88)
        px, py = bez(*tp, 1)
        I(g, Shape().disc(px, py, 3.8), "#26111F")
    q = quad(g, "orange", None, body=(72, 62, 34, 22), head=(37, 48), hr=14, snout=None, eye=False, tail=t_tail, paws=True)
    stripes(g, (60, 70, 80, 90), 40, 66, clip=q["body_d"])
    belly_patch(g, "white_fur", (72, 62, 34, 22), q["xs"], 11)
    for i, x in enumerate(q["xs"]):
        if i in (1, 2):
            continue
        leg_d = hind_d(x, 62, q["ybot"], 11) if i == 3 else rr(x - 5.4, 80, 10.8, 30, 1)
        I(g, f"M {f(x - 12)} 88 Q {f(x)} 91 {f(x + 14)} 87 M {f(x - 12)} 97 Q {f(x)} 99 {f(x + 14)} 96", "#26111F", w=2.8, op=0.85, clip=leg_d)
    cat_head(g, "orange", "cream", "white_fur", cy=46, round_ears=True)
    I(g, "M 26.4 34.4 L 26.9 37.8 M 32 32.6 L 31.6 38 M 37.6 32.6 L 36 37.2 M 52.6 41.2 L 47.4 42", "#26111F", w=2.8, op=0.88)
    cat_eyes(g, cy=46)
    cat_face(g, INKC, "#5C2820", cy=46)


@sym("1f406", "leopard: a golden leopard in left-facing side view, its head in three-quarter view with round ears, two glossy eyes and a short cream muzzle, rosettes on the back, spots on the head, legs and tail, a cream belly and angled hind legs")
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
    cat_head(g, "gold", "sand", "cream", cy=46, round_ears=True)
    spots(g, ((26.4, 35.4), (32, 33.6), (37.4, 36.2), (43.6, 42.6), (50, 41.8)), "#3B1A2E", 1.8)
    cat_eyes(g, cy=46)
    cat_face(g, INKC, "#5C2820", cy=46)


@sym("1f40e", "horse: a brown horse in left-facing side view with a unified arched neck, fuller tufted dark mane, subtle front forehead blaze, tapered equine legs and dark-mode-safe hooves")
def _(g):
    # Fuller tufted dark mane hugging upper crest of the arched neck behind head
    mane_d = "M 32 22 C 44 18 56 28 60 44 L 54 46 L 60 54 C 52 54 46 48 40 36 Z"
    P(g, mane_d, "fur_dark", sh=True, bbox=(32, 18, 62, 56), gloss=False)
    quad(g, "brown", None, body=(74, 62, 34, 22), leg=38, lw=8.8, hoof="fur_dark", head=(26, 36), hr=14, neck=24, snout=(-12, 10, 11, 8, "wood"),
         ear=lambda g, hx, hy, hr: (ear_pt(g, hx + hr * 0.08, hy - hr * 0.82, 9.5, 16, -6, "brown", "rose"), ear_pt(g, hx + hr * 0.55, hy - hr * 0.72, 10, 17, 12, "brown", "rose")),
         tail=lambda g, x, y: L(g, f"M {x} {y} C {x + 18} {y + 4} {x + 20} {y + 30} {x + 10} {y + 46}", 10, "fur_dark", sh=True),
         legx=(48, 59, 89, 100), rim=True)
    # Subtle narrow white equine blaze angled cleanly along the front nose bridge (ZERO white bandage under eye!)
    I(g, "M 17 29 Q 12 36 10 42", "#FAF6EE", w=3.2, op=0.88)


@sym("1f98c", "deer: a tan deer in side view with unified seamless neck, upward-branching antlers, white spots, visible cream-rimmed tail and slender legs")
def _(g):
    # Gracefully UPWARD-branching antlers (ZERO downward-hooked tine!)
    L(g, "M 34 25 L 40 12 L 46 8 M 38 17 L 30 11 M 36 24 L 50 18 L 57 10 M 46 20 L 49 12", 3.2, "wood", sh=True, flat=False)
    q = quad(g, "fur_tan", "cream", body=(72, 66, 32, 20), leg=36, lw=7.8, hoof="fur_dark", head=(30, 36), hr=12, neck=22, snout=(-9, 6, 9, 6, "sand"),
             ear=lambda g, hx, hy, hr: ear_pt(g, hx + hr * 0.6, hy - hr * 0.5, 9, 16, 46, "fur_tan", "rose"),
             tail=lambda g, x, y: P(g, ell(x + 2, y + 2, 6.5, 8.5), "white_fur", hem=True, sh=False, bbox=(x - 5, y - 7, x + 9, y + 11)),
             legx=(50, 60, 84, 94))
    spots(g, ((58, 54), (70, 50), (82, 54), (64, 63), (78, 61), (90, 61)), "#FFF9F0", 2.6, q["body_d"], 0.92)


def horn_pair(g, hx, hy, hr, ramp=RAMP_GOLD_HORN):
    L(g, f"M {hx + hr * 0.05} {hy - hr * 0.78} Q {hx - hr * 0.85} {hy - hr * 1.45} {hx - hr * 0.55} {hy - hr * 1.85}", 6.0, ramp, sh=True, flat=False)
    L(g, f"M {hx + hr * 0.45} {hy - hr * 0.78} Q {hx - hr * 0.15} {hy - hr * 1.55} {hx + hr * 0.15} {hy - hr * 1.92}", 5.2, ramp, sh=False, flat=False)


@sym("1f402", "ox: a brown ox in side view with a natural unified shoulder hump, amber curved horns, warm rosy-tan muzzle, scaled ear, recessed far legs and tufted tail")
def _(g):
    # Natural muscular ox shoulder hump unified directly into torso (ZERO giant pasted-on potato!)
    hump = Shape().fill("M 34 46 C 40 34 47 31 56 31.5 C 66 32 72 39.5 86 39.5 L 86 62 L 40 62 Z")
    quad(g, "brown", "wood", body=(72, 62, 35, 25), leg=30, lw=12.5, hoof="fur_dark", head=(29, 52), hr=17.5,
         snout=(-12, 8, 12, 9, RAMP_OX_MUZZLE), extra_body=hump,
         ear=lambda g, hx, hy, hr: (horn_pair(g, hx, hy, hr, RAMP_GOLD_HORN), ear_leaf(g, hx + hr * 0.62, hy - hr * 0.42, "brown", RAMP_OX_MUZZLE)),
         tail=tail_tuft("brown", "fur_dark"), rim=True)


@sym("1f403", "water buffalo: a dark violet-brown buffalo in side view with unified heavy shoulders, smoothly rooted sweeping crescent horns, recessed far legs and dark-mode rim light")
def _(g):
    def wb_horns(g, hx, hy, hr):
        # Smoothly rooted crescent horns with warm amber tips readable on #FFFFFF
        P(g, ribbon_d(bez_pts((hx - 3, hy - 14), (hx - 14, hy - 26), (hx - 6, hy - 38), (hx + 6, hy - 34)), 8.2, 3.2), RAMP_GOLD_HORN, sh=False, bbox=(8, 14, 54, 48), gloss=True)
        P(g, ribbon_d(bez_pts((hx + 8, hy - 14), (hx + 22, hy - 24), (hx + 28, hy - 34), (hx + 16, hy - 38)), 9.0, 3.4), RAMP_GOLD_HORN, sh=True, bbox=(16, 14, 62, 48), gloss=True)
        ear_leaf(g, hx + hr * 0.62, hy - hr * 0.4, "fur_dark", "rock")
    quad(g, "fur_dark", "rock", body=(72, 62, 35, 24), leg=30, lw=12.5, hoof="fur_dark", head=(30, 56), hr=17, snout=(-11, 8, 12, 9, "rock"), ear=wb_horns, tail=tail_tuft("fur_dark", "fur_dark"), rim=True)


@sym("1f404", "cow: a light-mode-safe white cow in side view with brown coat patches, visible ears and horns, pink muzzle, integrated soft udder and visible white tail shaft")
def _(g):
    def cow_ears(g, hx, hy, hr):
        L(g, f"M {hx - 5} {hy - 14} Q {hx - 7} {hy - 22} {hx - 12} {hy - 23}", 4.4, RAMP_GOLD_HORN, sh=False)
        L(g, f"M {hx + 4} {hy - 12} Q {hx + 2} {hy - 22} {hx - 2} {hy - 24}", 5, RAMP_GOLD_HORN, sh=True)
        ear_leaf(g, hx + hr * 0.55, hy - hr * 0.45, "brown", "rose")
    q = quad(g, "white_fur", None, body=(72, 62, 35, 24), leg=30, lw=11.5, hoof="fur_dark", head=(30, 54), hr=17, snout=(-11, 8, 12, 9, "rose"),
             ear=cow_ears, tail=tail_tuft("white_fur", "brown"), hem=True)
    udder = Shape().fill("M 69 86 Q 79 86.6 87.4 84 C 88 90 84 92.5 78.5 92.5 C 73 92.5 69 91 69 86 Z").fill(rr(73, 89, 3.6, 6.4, 1.8)).fill(rr(80.4, 89, 3.6, 6.4, 1.8))
    P(g, udder.tf(T(0, -4)), "rose", sh=False, bbox=(69, 80, 88, 92), gloss=False)
    # Flat brown coat patches clipped cleanly inside the unified torso silhouette!
    cl = q["body_d"]
    P(g, ell(70, 57, 12, 9.5), "brown", sh=False, clip=cl, flat=True)
    P(g, ell(92, 68, 12, 9.5), "brown", sh=False, clip=cl, flat=True)
    P(g, ell(86, 41, 11, 7.5), "brown", sh=False, clip=cl, flat=True)


@sym("1f416", "pig: a pink pig in left-facing side view with unified seamless neck, flat tilted snout disc with two matching nostrils, cloven trotters and crisp curly spiral tail")
def _(g):
    # Crisp open spiral-loop curly pig tail
    def pig_tail(g, x, y):
        L(g, f"M {x} {y + 6} C {x + 12} {y + 2} {x + 16} {y - 8} {x + 9} {y - 10} C {x + 3} {y - 10} {x + 4} {y} {x + 12} {y + 4}", 4.2, "pink", sh=True)
    quad(g, "pink", "rose", body=(72, 66, 36, 26), leg=24, lw=11.5, hoof="rose", head=(32, 56), hr=18, snout=None, nose_c=None,
         ear=lambda g, hx, hy, hr: ear_pt(g, hx + 4, hy - hr * 0.85, 16, 16, 26, "pink", "rose"),
         tail=pig_tail, legx=(50, 61, 84, 96))
    # Flat tilted pink oval snout disc with TWO matching dark-maroon vertical oval nostrils (ZERO black dog nose!)
    P(g, Shape().fill(ell(16, 61, 8.5, 10.5)).tf(R(8, 16, 61)), "rose", sh=True, bbox=(7, 50, 26, 72), gloss=True)
    I(g, ell(13.2, 61, 1.9, 3.6), "#8A1242")
    I(g, ell(18.6, 61, 1.9, 3.6), "#8A1242")


def sheep_eye(g, x, y, r=4.1):
    I(g, Shape().disc(x, y, r), "#FFFDF8")
    I(g, Shape().disc(x - 0.6, y + 0.1, r * 0.6), "#26111F")
    I(g, Shape().disc(x - 1.4, y - 1.1, r * 0.28), "#FFFFFF")


@sym("1f40f", "ram: a cream-wool ram in side view with crisp white_fur fleece, big curled golden-sand horns, expressive dark face and depth-recessed hooved legs")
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
    P(g, ribbon_d([(29, 42), (26, 31), (32, 21), (43, 19), (50, 24)], 9, 7), RAMP_GOLD_HORN, sh=False, bbox=(22, 14, 64, 56))
    P(g, Shape().fill(ell(30, 52, 13.5, 14.5)).fill(ell(20.5, 58, 8.5, 6.4)), "fur_dark", sh=True, bbox=(12, 37, 44, 67), gloss=True)
    # near horn: one tapering spiral from the crown, back and round under the ear, tip in the middle
    curl = ((36, 41), (38, 30), (47, 23), (58, 25), (64.5, 35), (62.5, 47), (52, 52.5), (45, 47), (46.5, 39.5), (52, 38.5))
    P(g, ribbon_d(curl, 10.5, 3.6), RAMP_GOLD_HORN, sh=True, bbox=(32, 18, 68, 58), gloss=False)
    I(g, "M 35 34 L 41.5 36 M 40 25.5 L 44.5 30.5 M 49.5 19.5 L 50.5 26 M 60 22.5 L 56.5 28.5 M 66.5 32.5 L 60.5 34.5 M 66.5 44.5 L 60.5 42.5 M 58.5 53 L 56 48", "#8A4E12", w=1.7, op=0.45)
    sheep_eye(g, 25, 49, 4.1)
    rim_all(g, op=0.42, k=(2.2, 2.6), color="#C0CAFF")


@sym("1f411", "ewe: a fluffy white_fur sheep in side view with a protruding purple muzzle, clearly positioned ear, crisp wool tuft and depth-recessed hooved legs")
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
    # Unified dark sheep head + protruding snout/muzzle on lower-left
    head_sh = Shape().fill(ell(31, 53, 13.5, 14.5)).fill(ell(21, 59, 8.5, 6.2))
    P(g, head_sh, "fur_dark", sh=True, bbox=(12, 38, 45, 68), gloss=True)
    # Ear drooping clearly beside/below the wool tuft
    P(g, Shape().fill(ell(43, 50, 8.5, 4.5)).tf(R(18, 43, 50)), "fur_dark", sh=False, bbox=(34, 44, 52, 56))
    # Crisp white_fur forehead wool tuft (no white notch on #FFFFFF!)
    P(g, Shape().disc(33, 39, 6.2).disc(40, 41, 5.2), "white_fur", hem=True, sh=True, bbox=(26, 32, 46, 47), gloss=True, crown=0.55)
    sheep_eye(g, 25, 51, 4.1)
    rim_all(g, op=0.42, k=(2.2, 2.6), color="#C0CAFF")


@sym("1f410", "goat: a warm-ivory white_fur goat in side view with unified neck, two curved horns, drooping leaf ear, neat beard, recessed far legs and cloven hooves")
def _(g):
    def g_ears(g, hx, hy, hr):
        # Two curved golden-sand horns (back horn + front horn!)
        L(g, f"M {hx - 2} {hy - 10} Q {hx + 6} {hy - 22} {hx + 16} {hy - 20}", 4.6, RAMP_GOLD_HORN, sh=False, flat=False)
        L(g, f"M {hx + 3} {hy - 10} Q {hx + 13} {hy - 22} {hx + 23} {hy - 18}", 5.0, RAMP_GOLD_HORN, sh=True, flat=False)
        # Clean drooping leaf-shaped goat ear with warm pink inner
        P(g, Shape().fill(ell(hx + hr * 0.72, hy + 1, 7.5, 4.5)).tf(R(24, hx + hr * 0.72, hy + 1)), "white_fur", hem=True, sh=True, bbox=(hx, hy - 6, hx + hr + 14, hy + 10))
        P(g, Shape().fill(ell(hx + hr * 0.72, hy + 1.5, 4.6, 2.4)).tf(R(24, hx + hr * 0.72, hy + 1.5)), "rose", sh=False, flat=True)
    # Goat beard tucked cleanly under chin in white_fur + hem
    P(g, rpoly([(22, 54), (31, 54), (24, 73)], 2.4), "white_fur", hem=True, sh=False, bbox=(20, 53, 32, 74))
    quad(g, "white_fur", None, body=(72, 62, 32, 20), leg=34, lw=8.5, hoof="fur_dark", head=(30, 46), hr=13, snout=(-9, 6, 9, 7, "white_fur"),
         ear=g_ears, tail=lambda g, x, y: L(g, f"M {x} {y} L {x + 7} {y - 12}", 6, "white_fur", sh=False, hem=True), hem=True)


@sym("1f42a", "camel: a warm sand-coloured one-humped camel in side view with a seamlessly unified hump, S-curved neck, padded feet and recessed far legs")
def _(g):
    # Tall camel hump seamlessly unified into torso + S-curved neck via extra_body (ZERO razor horizontal cut!)
    hump = Shape().fill("M 48 62 C 60 54 58 27 76 27 C 94 27 88 48.6 98 50 L 98 66 Z").fill("M 20 40 C 26 60 37 67 43.5 72 C 47.5 76 49 83 49.9 90 L 55 84 L 56 49 L 34 36 Z")
    quad(g, RAMP_CAMEL_SAND, "cream", body=(76, 66, 32, 20), leg=36, lw=8.2, hoof="wood", head=(26, 34), hr=11, neck=24, snout=(-9, 6, 9, 7, "sand"),
         far=_far_ramp("sand"), extra_body=hump,
         ear=lambda g, hx, hy, hr: ear_rd(g, hx + hr * 0.7, hy - hr * 0.7, 3.6, RAMP_CAMEL_SAND, None),
         tail=lambda g, x, y: L(g, f"M {x} {y + 6} Q {x + 8} {y + 12} {x + 4} {y + 24}", 4, RAMP_CAMEL_SAND, sh=False),
         legx=(54, 64, 88, 98))


@sym("1f42b", "two-hump camel: a warm brown-sand camel in side view with two seamlessly unified humps, curved neck, padded feet and recessed far legs")
def _(g):
    # Both Bactrian humps + curved neck seamlessly unified into torso (ZERO flat horizontal cut-seams!)
    humps = (
        Shape()
        .fill("M 44 62 C 50 54 50 32 62 32 C 71 32 70 46 75.5 46 C 81 46 80 32 89 32 C 100 32 92 50.6 101 53 L 100 70 L 50 70 Z")
        .fill("M 20 42 C 26 62 36 69 42.5 74 C 47 78 49 85 49.9 92 L 55 86 L 56 51 L 34 38 Z")
    )
    quad(g, "wood", "sand", body=(76, 68, 33, 20), leg=34, lw=8.2, hoof="brown", head=(26, 36), hr=11, neck=24, snout=(-9, 6, 9, 7, "sand"),
         extra_body=humps,
         ear=lambda g, hx, hy, hr: ear_rd(g, hx + hr * 0.7, hy - hr * 0.7, 3.6, "wood", None),
         tail=lambda g, x, y: L(g, f"M {x} {y + 6} Q {x + 8} {y + 12} {x + 4} {y + 24}", 4, "wood", sh=False),
         legx=(54, 64, 88, 98))


@sym("1f999", "llama: a warm oatmeal-cream woolly llama in side view with unified scalloped fleece, long neck, tall banana ears, clean muzzle and recessed far legs")
def _(g):
    # Unified scalloped fluffy llama fleece body + long neck + head in warm oatmeal-cream (reads crisply on #FFFFFF, ZERO stray red dot!)
    fleece = Shape().disc(56, 66, 13).disc(70, 60, 15).disc(87, 62, 14).disc(98, 70, 12).disc(64, 78, 13).disc(82, 78, 13)
    quad(g, RAMP_LLAMA_WOOL, None, body=(78, 70, 29, 19), leg=30, lw=8.0, hoof="wood", head=(30, 28), hr=11, neck=28,
         snout=(-8, 6, 8, 6.5, RAMP_LLAMA_WOOL), far=_far_ramp("cream"), extra_body=fleece,
         ear=lambda g, hx, hy, hr: (ear_pt(g, hx + 2, hy - hr * 0.8, 8, 20, -6, RAMP_LLAMA_WOOL, "rose"), ear_pt(g, hx + 9, hy - hr * 0.7, 8, 20, 12, RAMP_LLAMA_WOOL, "rose")),
         tail=lambda g, x, y: P(g, circ(x + 2, y + 2, 6.2), RAMP_LLAMA_WOOL, sh=False), legx=(58, 68, 88, 98))
    # Subtle soft warm peach cheek blush (NO stray crimson dot on nose bridge!)
    blush(g, 33, 33, 3.5, 2.2, "#FF9494", 0.38)


@sym("1f992", "giraffe: a yellow giraffe in side view with unified long spotted neck, golden-cream muzzle, short tail tuft well above ground and recessed far legs")
def _(g):
    def g_ear(g, hx, hy, hr):
        ear_pt(g, hx + 8.5, hy - hr * 0.35, 8, 12, 62, "yellow", "rose")
        for dx, dy in ((-2, -14), (6, -13)):
            L(g, f"M {hx + dx} {hy - 8} V {hy + dy}", 3, "brown", sh=False)
            P(g, circ(hx + dx, hy + dy, 2.8), "brown", sh=False, flat=True)
    # mane first: the neck covers its inner half, so it sits on the back edge of the neck
    L(g, "M 41 19 C 49 28 56 38 65 48", 7.5, "brown", sh=False, flat=True)
    # Shortened tail ending cleanly around y=96 (well ABOVE y=112 hoof baseline!)
    q = quad(g, "yellow", "cream", body=(78, 72, 29, 19), leg=34, lw=8.0, hoof="brown", head=(32, 24), hr=10, neck=36,
             snout=(-8, 4, 8, 6, "sand"), ear=g_ear, tail=tail_tuft("yellow", "brown", length=24), legx=(58, 68, 89, 99))
    # Spots along unified neck & torso
    for x, y, r_ in ((44, 33, 4), (45.5, 44, 4.4), (55, 45.5, 3.8), (54, 57, 5)):
        I(g, ell(x, y, r_, r_ * 0.86), "#A8582E", op=0.88, clip=q["coat_d"])
    bcl = q["body_d"]
    for x, y in ((68, 64), (82, 66), (95, 70), (62, 76), (76, 78), (90, 78)):
        I(g, ell(x, y, 5.4, 4.4), "#A8582E", op=0.88, clip=bcl)


@sym("1f98f", "rhinoceros: a grey rhino in side view with unified heavy shoulder/neck, bold shaded ivory-slate double horns, vertical armor folds and recessed far legs")
def _(g):
    q = quad(g, "fur_gray", RAMP_RHINO_BELLY, body=(76, 62, 37, 26), leg=26, lw=15.5, hoof="rock", head=(30, 61), hr=17, snout=(-12, 8, 14, 10, "fur_gray"), eye=False, nose_c=None,
             ear=lambda g, hx, hy, hr: ear_pt(g, hx + hr * 0.5, hy - hr * 0.8, 10, 14, 10, "fur_gray", "rose"),
             tail=lambda g, x, y: L(g, f"M {x} {y + 6} Q {x + 8} {y + 14} {x + 4} {y + 26}", 4, "fur_gray", sh=False),
             legx=(50, 64, 88, 102))
    # Bold warm-ivory-to-slate primary horn + small secondary horn tucked clearly left of the eye!
    P(g, "M 7.5 68 C 7 57 8.5 46 12.5 37 C 13 35.8 14.4 35.8 15 37 C 19 46 23 56 25 66 C 22 72 11 73.5 7.5 68 Z", RAMP_RHINO_HORN, sh=True, bbox=(8, 38, 24, 71), gloss=True, crown=0.6)
    P(g, "M 19.6 62 C 20.6 57 22.4 53 24.6 49.8 C 25.2 49 26.2 49 26.6 50 C 28 54 29 58 29.4 62 C 28 65.6 22 66 19.6 62 Z", RAMP_RHINO_HORN, sh=False, bbox=(20, 52, 30, 66), gloss=False)
    I(g, ell(10.5, 74, 2.6, 2.0), "#26111F")
    eye_s(g, 33, 56, 3.2)
    # Subtle curved vertical shoulder & hip armor skin folds following barrel curvature (ZERO belly frown-line!)
    I(g, "M 58 40 Q 53 60 58 80 M 92 44 Q 97 62 92 80", "#4A3B61", w=2.2, op=0.4, clip=q["body_d"])


@sym("1f99b", "hippopotamus: a purple-grey hippo in side view with unified seamless neck/shoulder, crisp snout smile, darker recessed far legs and clear shaded toes")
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


@sym("1f401", "mouse: a full-scale soft grey mouse in left-facing side view with unified tapered snout, solidly attached pink nose, two big round pink-inner ears, pink paws and curved tail")
def _(g):
    _rodent(g, "fur_gray", "pink", "pink", is_rat=False)


@sym("1f400", "rat: a full-scale sleek grey-brown rat in left-facing side view with elongated unified snout, solidly attached pink nose, set-back ears, high-curving pink tail and four-paw depth")
def _(g):
    _rodent(g, "rock", "rose", "pink", is_rat=True)


@sym("1f407", "rabbit: a pearl-white rabbit in left-facing side view with a single unified white_fur silhouette (no internal stroke seams), tall pink-inner ears, plump body and crisp light-mode rim")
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
    # Soft internal contact shadow separating head/chest subtly without hard stroke seam
    soft(g, ell(54, 78, 14, 6), "#8A98C8", 0.25, 2.2)
    I(g, Shape().disc(23, 64, 2.8), "#E53650")
    eye_s(g, 38, 56, 3.4)


@sym("1f43f", "chipmunk: a larger centered brown chipmunk in left-facing side view with crisp back stripes, soft rounded bushy tail, rounded paws and warm cream cheek")
def _(g):
    # Softly rounded bushy upright tail (no sharp leaf tips!) scaled up & centered cleanly inside 12..116
    tail_sh = (
        Shape()
        .fill("M 88 94 C 118 96 122 46 98 28 C 88 24 84 36 90 48 C 94 60 88 74 84 86 Z")
        .fill(circ(95, 34, 11))
    )
    P(g, tail_sh, "wood", sh=True, bbox=(82, 22, 118, 98), gloss=True, crown=0.65)
    # Recessed far paws
    P(g, ell(48, 102, 8, 5), _far_ramp("wood"), sh=False)
    P(g, ell(76, 102, 9, 5), _far_ramp("wood"), sh=False)
    # Scaled-up unified head + plump striped body
    body_d = ell(66, 78, 31, 24)
    P(g, Shape().fill(body_d).fill(circ(38, 63, 18.5)), "wood", sh=True, bbox=(19, 44, 98, 104), gloss=True, crown=0.68)
    for dy, x1, c, w in ((-14, 79, "#54222D", 3.6), (-7.5, 83, "#FFF3C9", 3.6), (-1, 86, "#54222D", 3.6)):
        I(g, f"M 49 {76 + dy} Q 66 {66 + dy} {x1} {74 + dy}", c, w=w, clip=body_d, op=0.92)
    P(g, ell(27, 71, 10, 8.5), "sand", sh=False, bbox=(17, 62, 37, 80), gloss=False)
    P(g, circ(47, 48, 7.5), "wood", sh=True, bbox=(39, 40, 55, 56))
    P(g, circ(47, 48, 4.2), "sand", sh=False, flat=True)
    eye_s(g, 34, 59, 3.4)
    I(g, Shape().disc(19, 68, 2.8), "#26111F")
    # Rounded paws nudged naturally forward under chest & haunch
    P(g, ell(42, 104, 9.5, 5.5), "wood", sh=True, bbox=(32, 98, 52, 110))
    P(g, ell(82, 104, 11, 5.5), "wood", sh=True, bbox=(71, 98, 93, 110))


@sym("1f9ab", "beaver: a full-scale arched brown beaver with unified head/body, twin split buck teeth in warm ivory, short paws and a charcoal-brown cross-hatched paddle tail")
def _(g):
    # Charcoal-brown flat paddle tail strictly inside x<=118 with diagonal cross-hatch scale pattern!
    tail_d = ell(101, 94, 17.5, 9.5)
    P(g, tail_d, "fur_dark", sh=True, bbox=(83, 84, 118, 104), gloss=True, crown=0.55)
    for x in range(86, 116, 7):
        I(g, f"M {x - 4} 84 L {x + 8} 104 M {x + 8} 84 L {x - 4} 104", "#26111F", w=1.5, op=0.58, clip=tail_d)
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
    rim_all(g, op=0.42, k=(2.2, 2.6), color="#D6C2D0")


@sym("1f994", "hedgehog: a spiky dark brown hedgehog in left-facing side view with a smoothly rounded rear rump inside the safe zone, tan face, pink-brown snout and little feet")
def _(g):
    # Rounded rear rump curvature on the quill dome (ZERO ruler-flat horizontal cut or sharp corner at (114,98)!)
    pts = []
    for i in range(27):
        a = math.radians(-160 + i * 7.6)
        for r_, da in ((44, 0), (34, 3.8)):
            ang = a + math.radians(da)
            pts.append((72 + r_ * 1.08 * math.cos(ang), 74 + r_ * math.sin(ang)))
    # Smoothly rounded bottom-rear contour from rightmost quill around under rump to face
    pts = pts[1:] + [(94, 95), (56, 98), (38, 96)]
    P(g, Shape().fill(rpoly(pts, 2.2)).fill(ell(72, 78, 39, 24.5)), "brown", sh=True, bbox=(22, 32, 120, 103), gloss=True, crown=0.7)
    P(g, "M 34 98 C 14 96 8 82 14 78 C 26 74 40 64 54 66 C 64 76 66 96 62 100 Z", "sand", bbox=(8, 64, 66, 100), gloss=True)
    I(g, Shape().disc(10, 82, 3.4), "#26111F")
    eye_s(g, 32, 80, 3.2)
    P(g, circ(46, 68, 6), "sand", sh=True)
    for x in (44, 72):
        P(g, ell(x, 102, 8, 5), "sand", sh=False, flat=True)


@sym("1f987", "bat: a centered dark violet bat seen from the front with wide scalloped wings strictly inside the safe zone, crisp eyes, smile with fangs and dark-mode rim light")
def _(g):
    # Narrowed wingspan strictly inside x=10..118 (zero bleed crowding at x=122!)
    for s in (-1, 1):
        wd = (
            f"M {64 + s * 11} 52 C {64 + s * 36} 26 {64 + s * 55} 30 {64 + s * 54} 44 "
            f"C {64 + s * 51} 54 {64 + s * 52} 60 {64 + s * 49} 70 "
            f"C {64 + s * 42} 62 {64 + s * 36} 70 {64 + s * 33} 80 "
            f"C {64 + s * 27} 70 {64 + s * 20} 74 {64 + s * 13} 84 Z"
        )
        P(g, Shape().fill(wd), "fur_dark", sh=True, bbox=(10, 26, 118, 84), gloss=True)
    P(g, ell(64, 76, 14.5, 22), "fur_dark", bbox=(49, 54, 79, 98), gloss=True)
    for s in (-1, 1):
        ear_pt(g, 64 + s * 10, 52, 12, 20, s * 10, "fur_dark", "rose")
    P(g, circ(64, 62, 14), "fur_dark", sh=False, bbox=(50, 48, 78, 76), gloss=True)
    # Sharp glowing yellow eyes, pink nose & cute smile arc anchoring both crisp white fangs!
    I(g, Shape().disc(58, 60, 3.2) + Shape().disc(70, 60, 3.2), "#FFE03D")
    I(g, Shape().disc(58, 60, 1.3) + Shape().disc(70, 60, 1.3), "#26111F")
    I(g, Shape().disc(64, 65.5, 2.3), "#FF6BA6")
    I(g, "M 58 69.5 Q 64 72 70 69.5", "#1E1129", w=2.0)
    I(g, rpoly([(59, 69.5), (62, 69.5), (60.5, 74.5)], 0.5) + " " + rpoly([(66, 69.5), (69, 69.5), (67.5, 74.5)], 0.5), "#FFFFFF")
    rim_all(g, op=0.52, k=(2.4, 2.8), color="#C6CEFF")


@sym("1f9a5", "sloth: a brown-grey sloth hanging from an organically curved leafy wooden branch by long upward-reaching arms with connected taupe claws gripping over the branch")
def _(g):
    # Organically curved tapered wooden branch strictly inside x=10..118 + small green leaf sprig!
    branch_d = "M 10 24 Q 64 16 118 24 C 120 27 119 31 116 32 Q 64 25 12 32 C 9 31 8 27 10 24 Z"
    P(g, branch_d, "wood", sh=True, bbox=(10, 16, 118, 33), gloss=False, crown=0.55)
    # Tiny cute green leaf budding from right end of branch
    P(g, "M 106 23 Q 112 10 119 12 Q 116 22 106 23 Z", "leaf", sh=False, bbox=(105, 10, 120, 24))
    # Continuous long shaggy limbs curving UPWARD from the sloth torso to wrap cleanly OVER the branch!
    for s in (-1, 1):
        # Back/hind limb reaching up behind branch
        L(g, f"M {64 + s * 16} 88 C {64 + s * 40} 82 {64 + s * 46} 46 {64 + s * 41} 24", 10.5, _far_ramp("fur_tan"), sh=False, flat=False)
        # Front arm curving UPWARD from shoulder to grip branch cleanly (ZERO drooping dog-ear arms!)
        L(g, f"M {64 + s * 18} 60 C {64 + s * 34} 54 {64 + s * 34} 36 {64 + s * 26} 23", 11.5, "fur_tan", sh=True, flat=False)
    # Hanging shaggy sloth torso
    P(g, "M 42 54 C 36 74 42 104 64 108 C 86 104 92 74 86 54 C 78 44 50 44 42 54 Z", "fur_tan", sh=True, bbox=(36, 44, 92, 108), gloss=True, crown=0.68)
    # Connected curved medium-taupe claws gripping PHYSICALLY OVER the top of the branch (readable on BOTH #FFFFFF and #1E1F22!)
    for cx_ in (23, 38, 90, 105):
        for dx in (-4.2, 0, 4.2):
            x = cx_ + dx
            bow = -0.8 if cx_ < 64 else 0.8
            P(g, ribbon_d([(x, 21), (x + bow, 28), (x - bow, 36)], 3.2, 1.6), RAMP_SLOTH_CLAW, sh=False, flat=True)
    # Cute pale cream sloth face with brown eye patches & smile
    P(g, ell(64, 62, 23, 20), "cream", sh=True, bbox=(41, 42, 87, 82), crown=0.52)
    for s in (-1, 1):
        P(g, Shape().fill(ell(64 + s * 11.5, 58, 6.2, 9.5)).tf(R(s * 20, 64 + s * 11.5, 58)), "brown", sh=False, flat=True)
    eyes(g, 58, 10.5, 3.8)
    I(g, ell(64, 66, 4.2, 3.0), "#26111F")
    I(g, "M 56 73 Q 64 78 72 73", INKC, w=2.4)


@sym("1f9a6", "otter: a sleek larger-scale arched brown river otter in left-facing side view with unified sinuous body, smoothly tapering muscular tail, tapered webbed paws and fine whiskers")
def _(g):
    # Recessed darker far-side legs & webbed paws
    P(g, rr(48, 80, 11, 22, 5), _far_ramp("brown"), sh=False)
    P(g, ell(47, 102, 8.5, 4.2), _far_ramp("brown"), sh=False)
    P(g, rr(72, 82, 12, 20, 5), _far_ramp("brown"), sh=False)
    P(g, ell(71, 102, 9.5, 4.2), _far_ramp("brown"), sh=False)
    # Near-side tapered shoulder & haunch legs drawn smoothly behind body contour (zero pasted top caps!)
    P(g, _taper_leg(40, 74, 104, 12.5, -2), "brown", sh=True, bbox=(30, 74, 50, 106))
    P(g, ell(37, 105, 9.5, 4.8), "brown", sh=True, bbox=(27, 100, 47, 110))
    P(g, _taper_leg(82, 74, 104, 13.5, -1), "brown", sh=True, bbox=(72, 74, 92, 106))
    P(g, ell(79, 105, 10.5, 4.8), "brown", sh=True, bbox=(68, 100, 90, 110))
    # Sleek arched larger-scale river otter unified silhouette (head + sinuous neck + arched back + long tapering muscular tail clear of feet!)
    otter_d = (
        "M 16 56 C 16 40 34 34 46 42 C 58 42 78 46 92 64 "
        "C 100 76 108 86 118 92 C 110 99 96 98 86 92 "
        "C 66 96 42 94 30 82 C 20 74 16 66 16 56 Z"
    )
    P(g, otter_d, "brown", sh=True, bbox=(16, 34, 118, 100), gloss=True, crown=0.68)
    # Warm cream cheek, throat & chest clipped smoothly inside otter_d
    P(g, "M 16 60 C 26 62 38 66 56 76 C 68 82 78 88 86 92 L 72 100 H 18 Z", "cream", sh=False, clip=otter_d, bbox=(16, 60, 86, 100), gloss=False)
    # Cute rounded otter ear, glossy nose, eye & crisp light whiskers
    P(g, circ(40, 40, 5.8), "brown", sh=True, bbox=(34, 34, 46, 46))
    P(g, circ(40, 40, 3.0), "wood", sh=False, flat=True)
    eye_s(g, 28, 50, 3.4)
    I(g, ell(17, 58, 3.6, 2.8), "#26111F")
    whiskers_side(g, 23, 61, 11, 3.2, col="#54222D", op=0.62)


@sym("1f9a8", "skunk: a black-violet skunk in side view with a continuous white stripe running cleanly under the ear along the back into a smoothly merged bushy tail, framed by a dark upper rim")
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


@sym("1f998", "kangaroo: a brown kangaroo in side view standing upright with a smooth continuous pear-shaped back spine, integrated tapered forearm with paw, subtle far ear and long tapered tail")
def _(g):
    # Longer smoothly tapered balancing kangaroo tail
    P(g, "M 68 90 C 92 94 110 101 119 109 C 120 113 117 116 111 116 L 88 113 C 74 110 64 105 58 96 Z", "wood", sh=True, bbox=(58, 90, 120, 116))
    # Subtle far ear peeking behind front ear
    ear_pt(g, 50, 22, 8.5, 18, -4, _far_ramp("wood"), None)
    # Smooth continuous pear/teardrop spine curve flowing organically from neck into rounded back & hindquarters (ZERO flat tabletop corner!)
    torso_d = (
        "M 44 38 C 52 38 64 46 74 58 C 86 72 90 92 84 106 "
        "C 76 114 58 114 48 106 C 36 92 36 62 44 38 Z"
    )
    P(g, torso_d, "wood", sh=True, bbox=(36, 38, 90, 114), gloss=True, crown=0.7)
    P(g, ell(58, 80, 14, 17), "sand", sh=False, bbox=(44, 63, 72, 97), gloss=False)
    # Strong bent hind leg & long kangaroo foot
    P(g, "M 64 88 C 76 88 86 98 85 110 C 85 114 81 117 75 117 L 38 117 C 34 117 32 115 33 112 C 34 109 38 108 43 108 L 62 108 C 60 102 58 94 64 88 Z", "wood", sh=True, bbox=(32, 88, 86, 117))
    # Unified head & elongated kangaroo muzzle
    P(g, Shape().fill(ell(48, 32, 13.5, 12.5)) + Shape().fill(ell(31, 38, 11.5, 7.5)).tf(R(18, 31, 38)), "wood", sh=True, bbox=(19, 19, 62, 46), gloss=True)
    ear_pt(g, 56, 24, 9.5, 20, 14, "wood", "rose")
    # Tapered integrated forearm + small tucked kangaroo paw emerging cleanly from upper chest
    arm_d = "M 48 56 C 40 60 32 66 30 74 C 31 78 36 78 39 74 C 42 70 46 66 52 64 Z"
    P(g, arm_d, "wood", sh=True, bbox=(30, 56, 52, 78), gloss=False)
    eye_s(g, 44, 30, 2.8)
    I(g, Shape().disc(21.5, 38, 2.5), "#26111F")


@sym("1f9a1", "badger: a sleek low-slung grizzled grey-slate badger in left-facing side view with unified neck/body, dark clawed short legs and cleanly clipped black-and-white badger face stripes")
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
    # Dark charcoal underside belly clipped inside badger_d
    P(g, "M 12 78 C 36 86 78 86 106 82 L 106 98 H 12 Z", "fur_dark", sh=False, clip=badger_d, gloss=False)
    # Organic curved dark badger head mask strictly clipped inside badger_d (ZERO straight vertical cut at x=49!)
    P(g, "M 12 50 H 42 C 51 58 50 74 43 88 H 12 Z", "fur_dark", sh=False, clip=badger_d, gloss=False)
    # White crown & cheek stripes framed cleanly by dark brow/ear contours (never notching #FFFFFF!)
    I(g, "M 15 65 Q 27 56 44 58", "#FAF9FF", w=5.0, op=0.95, clip=badger_d)
    I(g, "M 18 77 Q 30 74 44 74", "#FAF9FF", w=4.4, op=0.92, clip=badger_d)
    # Dark eye band & sparkling eye cleanly framed between the white stripes
    I(g, "M 14 70 Q 28 65 45 66", "#1E1129", w=5.6, clip=badger_d)
    eye_s(g, 28, 66, 3.0)
    I(g, ell(14, 71, 3.0, 2.4), "#1E1129")
    # Small dark round badger ear with pale tip layered cleanly ABOVE stripes!
    ear_rd(g, 42, 53, 5.8, "fur_dark", "white_fur")
    rim_all(g, op=0.45, k=(2.2, 2.6), color="#C0CAFF")
