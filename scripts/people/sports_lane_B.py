"""Lane B sport poses (left-facing authoring; mirrored by the rig for flips)."""
import math, os
from people_lane_B import *


def water_prop(y, tag="water", x0=6, x1=122, depth=122, op=0.9):
    """Open water as ONE continuous body (no gaps): a wavy surface across the full width, softly rounded ends and a
    gently undulating underside.  Depth is shown inside the same silhouette: a clipped deeper wave layer, a white crest
    on the surface and two lighter ripple lines, so it reads as a stretch of sea rather than a tub or separate strips."""
    def wave(yy, amp, ph, xa, xb, n=8):
        return [(xa + (xb - xa) * i / (n - 1), yy + amp * math.sin(i * 1.6 + ph)) for i in range(n)]

    def fn(doc, pl):
        top = wave(y, 2.8, 0.0, x0 + 5, x1 - 5)
        # lens-shaped body: the ends sweep down and inward and the underside is a shallow convex arc, so the water
        # reads as a patch of open sea, never a straight-sided tank
        h = depth - y
        W_ = x1 - x0
        bot = [(x0 + W_ * t, depth - 2.0 - h * 0.55 * (2 * t - 1) ** 4 + 1.2 * math.sin(t * 9 + 0.8)) for t in
               [0.16 + 0.68 * i / 7 for i in range(8)]][::-1]
        ring = top + [(x1 + 1, y + 5), (x1 - 2, y + h * 0.42), (x1 - W_ * 0.07, y + h * 0.72)] + bot + \
            [(x0 + W_ * 0.07, y + h * 0.72), (x0 + 2, y + h * 0.42), (x0 - 1, y + 5)]
        W = [pl(*p) for p in ring]
        d = cr_d(W, True, 0.85)
        xs, ys = [p[0] for p in W], [p[1] for p in W]
        bb = (min(xs), min(ys), max(xs), max(ys))
        o = solid(doc, tag, d, bb, None, stops=[(0, "#C4FFFF"), (28, "#3CD3EE"), (62, "#1F9BE8"), (100, "#2D4FC0")],
                  bounce_c="#70B8FF", shadow_c="#1D4BB8", opacity=op, shadow=False)
        cl = doc.clip(f"clip-{tag}-body", f'<path d="{d}" />')
        inner = []
        # deeper swell: a second wave front inside the body (shares the silhouette, so there is no gap)
        if depth - y > 14:
            dy = y + (depth - y) * 0.45
            deep = wave(dy, 2.4, 1.4, x0 - 4, x1 + 4) + [(x1 + 6, depth + 6), (x0 - 6, depth + 6)]
            DW = [pl(*p) for p in deep]
            g = doc.lin(f"{tag}-deep", f'gradientUnits="userSpaceOnUse" x1="0" y1="{f(pl(0, dy)[1])}" x2="0" y2="{f(pl(0, depth)[1])}"',
                        [(0, "#2BA4EE", 0.55), (100, "#2D32A6", 0.6)])
            inner.append(f'<path d="{cr_d(DW[:-2], False)} L {pt(DW[-2])} L {pt(DW[-1])} Z" fill="{g}" />')
            crest2 = [pl(x, yy + 1.0) for x, yy in deep[1:-3]]
            inner.append(f'<path d="{cr_d(crest2, False)}" fill="none" stroke="#C4FFFF" stroke-opacity="0.5" stroke-width="{f(pl.r(1.4))}" stroke-linecap="round" />')
            for k, (xa, xb, yy) in enumerate(((x0 + 18, x0 + 40, y + (depth - y) * 0.3), (x1 - 46, x1 - 22, y + (depth - y) * 0.72))):
                R_ = [pl(xa, yy), pl((xa + xb) / 2, yy - 1.6), pl(xb, yy)]
                inner.append(f'<path d="{cr_d(R_, False)}" fill="none" stroke="#E0FBFF" stroke-opacity="0.55" stroke-width="{f(pl.r(1.5))}" stroke-linecap="round" />')
        if inner:
            o.append(f'<g clip-path="{cl}">' + "".join(inner) + "</g>")
        T = [pl(x, yy + 1.4) for x, yy in top[1:-1]]
        o.append(f'<path d="{cr_d(T, False)}" fill="none" stroke="#FFFFFF" stroke-opacity="0.85" stroke-width="{f(pl.r(1.8))}" stroke-linecap="round" />')
        return o
    return fn


def beanie(ramp="red", pom=True, goggles=False):
    def fn(a, pl):
        d = "M -18.2 -1 C -19.6 -17 -11 -30.5 0 -30.5 C 11 -30.5 19.6 -17 18.2 -1 C 12 -7 -12 -7 -18.2 -1 Z"
        P = a.h(d)
        c = a.hp(0, -15)
        R = 20 * a.s
        o = solid(a.doc, "beanie", P, (c[0] - R, c[1] - R, c[0] + R, c[1] + R), ramp, shadow=False)
        if pom:
            pc = a.hp(0, -31.5)
            r = 4.2 * a.s
            pom_stops = [(0, "#FAF9FF"), (38, "#D8E0F6"), (78, "#A2B0DC"), (100, "#7584BA")]
            o += solid(a.doc, "pom", f"M {f(pc[0]-r)} {f(pc[1])} A {f(r)} {f(r)} 0 1 0 {f(pc[0]+r)} {f(pc[1])} A {f(r)} {f(r)} 0 1 0 {f(pc[0]-r)} {f(pc[1])} Z",
                       (pc[0] - r, pc[1] - r, pc[0] + r, pc[1] + r), None, stops=pom_stops, bounce_c="#9CA8FF", shadow_c="#6E7CB2", shadow=False, bounce=False)
        if goggles:
            # Clean glossy two-lens cyan goggles with slim plum strap/frame (never a muddy dark smear over the face)
            strap = a.h("M -17.5 -2.0 Q 0 -4.2 17.5 -2.0")
            o.append(f'<path d="{strap}" fill="none" stroke="#3B1A2E" stroke-width="{f(2.2 * a.s)}" stroke-linecap="round" />')
            lg = a.doc.lin(f"gog-{a.u}", 'x1="20%" y1="0%" x2="80%" y2="100%"',
                           [(0, "#C4FFFF"), (42, "#3DBBFF"), (100, "#2B62F0")])
            for sg in (-1, 1):
                lc = a.hp(sg * 6.8, -1.2)
                rx, ry = 5.4 * a.s * a.kx, 4.1 * a.s * a.ky
                rot = f' transform="rotate({f(a.tilt)} {f(lc[0])} {f(lc[1])})"' if a.tilt else ""
                o.append(f'<ellipse cx="{f(lc[0])}" cy="{f(lc[1])}" rx="{f(rx + 1.1 * a.s)}" ry="{f(ry + 1.1 * a.s)}"{rot} fill="#3B1A2E" />')
                o.append(f'<ellipse cx="{f(lc[0])}" cy="{f(lc[1])}" rx="{f(rx)}" ry="{f(ry)}"{rot} fill="{lg}" />')
                gc = a.hp(sg * 6.8 - 1.6, -2.5)
                o.append(f'<ellipse cx="{f(gc[0])}" cy="{f(gc[1])}" rx="{f(rx * 0.42)}" ry="{f(ry * 0.28)}"{rot} fill="#FFFFFF" fill-opacity="0.82" />')
        return "".join(o)
    fn.covers_hair = True
    fn.covers_eyes = goggles
    return fn


def helmet(ramp="red", visor=False):
    def fn(a, pl):
        d = "M -18.6 0 C -20 -16 -12 -29.4 0 -29.4 C 12 -29.4 20 -16 18.6 0 C 14 -4.5 -14 -4.5 -18.6 0 Z"
        c = a.hp(0, -15)
        R = 21 * a.s
        o = solid(a.doc, "helmet", a.h(d), (c[0] - R, c[1] - R, c[0] + R, c[1] + R), ramp, shadow=False)
        o.append(f'<path d="{a.h("M -10 -22 C -4 -26 4 -26 9 -23")}" fill="none" stroke="#FFFFFF" stroke-opacity="0.55" stroke-width="{f(1.8*a.s)}" stroke-linecap="round" />')
        return "".join(o)
    fn.covers_hair = True
    return fn


def ball_prop(tag, c, r, ramp, lines="#3B1A2E", kind="basket"):
    def fn(doc, pl):
        C_ = pl(*c)
        R = pl.r(r)
        d = f"M {f(C_[0]-R)} {f(C_[1])} A {f(R)} {f(R)} 0 1 0 {f(C_[0]+R)} {f(C_[1])} A {f(R)} {f(R)} 0 1 0 {f(C_[0]-R)} {f(C_[1])} Z"
        o = solid(doc, tag, d, (C_[0] - R, C_[1] - R, C_[0] + R, C_[1] + R), ramp, shadow=False)
        cl = doc.clip(f"clip-{tag}", f'<path d="{d}" />')
        ln = [f'<path d="M {f(C_[0]-R)} {f(C_[1])} L {f(C_[0]+R)} {f(C_[1])}" />', f'<path d="M {f(C_[0])} {f(C_[1]-R)} L {f(C_[0])} {f(C_[1]+R)}" />',
              f'<path d="M {f(C_[0]-R*0.62)} {f(C_[1]-R*0.8)} Q {f(C_[0]-R*0.2)} {f(C_[1])} {f(C_[0]-R*0.62)} {f(C_[1]+R*0.8)}" />',
              f'<path d="M {f(C_[0]+R*0.62)} {f(C_[1]-R*0.8)} Q {f(C_[0]+R*0.2)} {f(C_[1])} {f(C_[0]+R*0.62)} {f(C_[1]+R*0.8)}" />']
        at = lambda x, y: f"{f(C_[0] + R * x)} {f(C_[1] + R * y)}"
        if kind == "polo":
            ln = [f'<path d="M {at(-1, y0)} Q {at(-0.1, y1)} {at(1, y0 - 0.45)}" />' for y0, y1 in ((-0.35, -0.75), (0.3, 0.05), (0.95, 0.8))]
        elif kind == "hand":
            # three panels meeting at an off-centre point, as on a stitched handball
            ln = [f'<path d="M {at(-0.12, -0.1)} Q {at(*q)} {at(*e)}" />' for q, e in
                  (((0.05, -0.6), (0.5, -1)), ((0.45, 0.2), (0.9, 0.7)), ((-0.5, 0.25), (-0.8, 0.8)))]
        o.append(f'<g clip-path="{cl}" fill="none" stroke="{lines}" stroke-opacity="0.8" stroke-width="{f(max(0.9, R*0.1))}" stroke-linecap="round">{"".join(ln)}</g>')
        return o
    return fn


def side_body(F, hip, lean, legs, arms, head_look=-1.0, tilt=None, nlen=28.0, mouth="smile", hat=None, far_arm_first=True, shoe_dir=-1, hair_hide=False):
    """Generic left-facing figure.  legs=((a1,a2),(a1,a2)) far,near ; arms=((a1,a2),(a1,a2)) far,near."""
    t = math.radians(lean)
    neck = (hip[0] + nlen * math.sin(t), hip[1] - nlen * math.cos(t))
    head = (neck[0] - 1.5 + 0.3 * lean * -0.1, neck[1] - 20.5)
    fl, flp = leg_chain((hip[0] + 2, hip[1] + 2), *legs[0])
    nl, nlp = leg_chain((hip[0] - 2, hip[1] + 2), *legs[1])
    sh = (neck[0] + 2, neck[1] + 7)
    fa, fap = arm_chain(sh, *arms[0])
    na, nap = arm_chain((sh[0] + 1, sh[1]), *arms[1])
    F.seg("shirt", fa)
    F.seg("skin", hand_part(fap[2]))
    F.seg("pants", fl)
    F.seg("shoe", shoe(flp[2], shoe_dir, drop=2.2))
    F.seg("pants", ell(hip[0], hip[1] + 3, 11.6, 9, 0, cast=True), nl)
    F.seg("shoe", shoe(nlp[2], shoe_dir))
    F.seg("skin", neck_part(neck, head))
    F.seg("shirt", torso_chain(hip, neck, (14, 13.2, 12.6)))
    F.seg("shirt", na)
    F.seg("skin", hand_part(nap[2]))
    F.place_head(head[0], head[1], tilt=(lean * 0.4 if tilt is None else tilt), look=head_look, mouth=mouth, hat=hat, hide_hair=hair_hide)
    return dict(neck=neck, head=head, hands=(fap[2], nap[2]), feet=(flp[2], nlp[2]), knees=(flp[1], nlp[1]))


def pole(a, b, w=1.9, tag="pole"):
    steel = [(0, "#DCE2F6"), (32, "#98A6CE"), (72, "#62709E"), (100, "#3F4972")]
    return prop_capsule(tag, a, b, w / 2, None, stops=steel, bounce_c="#8A98CC", shadow_c="#3F4972", bounce=False, crown=False)


def ribbon(tag, pts, r, ramp, **kw):
    """A thin flat board along a centre line with rounded ends (skis, snowboards, surfboards)."""
    # even spacing keeps the spline from overshooting where a long straight meets the short bends at the tips
    dense = [pts[0]]
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        n = max(1, round(math.hypot(x1 - x0, y1 - y0) / 7))
        dense += [(x0 + (x1 - x0) * t / n, y0 + (y1 - y0) * t / n) for t in range(1, n + 1)]
    pts = dense
    pts = smooth([(x, y, r * (0.7 if k in (0, len(pts) - 1) else 1)) for k, (x, y) in enumerate(pts)], 10)
    up, dn, ang = [], [], []
    for k, (x, y, q) in enumerate(pts):
        (x0, y0, _), (x1, y1, _) = pts[max(0, k - 1)], pts[min(len(pts) - 1, k + 1)]
        a = math.atan2(y1 - y0, x1 - x0)
        ang.append(a)
        up.append((x + math.sin(a) * q, y - math.cos(a) * q))
        dn.append((x - math.sin(a) * q, y + math.cos(a) * q))

    def cap(k, a):
        x, y, q = pts[k]
        return [(x + math.cos(a + math.radians(t)) * q, y + math.sin(a + math.radians(t)) * q) for t in (-60, -30, 0, 30, 60)]
    return prop_solid(tag, up + cap(-1, ang[-1]) + dn[::-1] + cap(0, ang[0] + math.pi), ramp, **kw)


def snow_slope(F, y0, y1, spray=()):
    """Snow-covered hillside falling from y1 at the right to y0 at the left, with powder thrown up behind the rider."""
    Y = lambda x: y1 + (y0 - y1) * (118 - x) / 108

    def fn(doc, pl):
        base = max(123, y0 + 7)
        pts = [(10, Y(10) + 2), (34, Y(34) - 1), (62, Y(62) + 1), (92, Y(92) - 1), (115, Y(115) + 1), (118, Y(118) + 7), (111, Y(111) + 17), (92, base - 6), (64, base - 0.5), (18, base), (9, (Y(10) + 2 + base) / 2)]
        W = [pl(*p) for p in pts]
        d = cr_d(W, True, 0.7)
        xs, ys = [p[0] for p in W], [p[1] for p in W]
        st = dict(stops=[(0, "#FFFFFF"), (40, "#F1F4FD"), (74, "#CBD4F0"), (100, "#9CABDD")], bounce_c="#9CA8FF", shadow_c="#6E7CB2", shadow=False)
        o = []
        if spray:
            o += solid(doc, "spray", " ".join(f"M {f(pl(x, y)[0] - pl.r(r))} {f(pl(x, y)[1])} a {f(pl.r(r))} {f(pl.r(r))} 0 1 0 {f(2 * pl.r(r))} 0 a {f(pl.r(r))} {f(pl.r(r))} 0 1 0 {f(-2 * pl.r(r))} 0 Z" for x, y, r in spray),
                       (pl(min(x - r for x, y, r in spray), 0)[0], pl(0, min(y - r for x, y, r in spray))[1], pl(max(x + r for x, y, r in spray), 0)[0], pl(0, max(y + r for x, y, r in spray))[1]), None, **st)
        o += solid(doc, "snow", d, (min(xs), min(ys), max(xs), max(ys)), None, **st)
        track = [pl(x, Y(x) + 7) for x in (30, 60, 100)]
        o.append(f'<path d="{cr_d(track, False)}" fill="none" stroke="#8E9DCE" stroke-opacity="0.5" stroke-width="{f(pl.r(2))}" stroke-linecap="round" />')
        return o
    F.prop(fn, [(9, 123), (118, 123)])


def pose_ski(F):
    """26f7: a tuck down a slope that falls to the left. Each boot stands on its own ski and both skis run along the snow."""
    F.mat("shirt", ramp_pal("orange"))
    F.mat("pants", ramp_pal("slate"))
    F.mat("glove", ramp_pal("teal"))
    snow_slope(F, 114, 91, spray=[(108, 88, 5.5), (115, 84, 3.6), (112, 93, 5), (101, 91, 4)])
    line = lambda x, dy: (x, 104.5 - 0.213 * (x - 60) + dy)
    F.prop(ribbon("ski-far", [(line(12, 0)[0] - 1, line(12, -7)[1]), line(18, -2.4), line(28, -1.6), line(98, -1.6)], 2.3, "blue", bounce=False), [])
    F.prop(pole((31, 71), (18, 113), tag="pole1"), [])

    def boot(x, dy):
        (ax, ay), (bx, by) = line(x + 3, dy - 6.6), line(x - 6, dy - 6.0)
        return chain([(ax, ay, 4.9), (bx, by, 4.2)], cast=True, sheen=False), (ax, ay - 3)
    hip, neck, head = (80, 74), (60, 55), (52, 36)
    b, a = boot(50, -1.6)
    F.seg("shirt", limb((58, 63), (45, 74), (34, 71)))
    F.seg("glove", hand_part((32.5, 70.5), 5.0))
    F.seg("pants", limb((78, 77), (57, 82), a, r=(7.6, 6.8, 5.8)))
    F.seg("shoe", b)
    F.prop(ribbon("ski-near", [(line(17, 0)[0] - 1, line(17, -1)[1]), line(23, 3.2), line(33, 4.2), line(104, 4.2)], 2.5, "blue", bounce=False), [])
    b, a = boot(67, 4.2)
    F.seg("pants", ell(hip[0], hip[1] + 2, 11, 9, 0, cast=True), limb((79, 78), (61, 88), a, r=(8.0, 7.0, 6.0)))
    F.seg("shoe", b)
    F.seg("skin", neck_part(neck, head))
    F.seg("shirt", torso_chain(hip, neck, (13.4, 13, 12.2)))
    F.prop(pole((84, 68), (113, 84), tag="pole2"), [])
    F.seg("shirt", limb((64, 62), (76, 76), (84, 69)))
    F.seg("glove", hand_part((85, 68), 5.0))
    F.place_head(head[0], head[1], tilt=-8, look=-1.0, mouth="smile", hat=beanie("red", goggles=True), hide_hair=True)


def ride(F, deg, board, hip=(70, 78), bare=False):
    """Side-on board stance: both feet planted across the board, knees bent over them, arms out for balance. Authored on a level board
    and turned by deg about the board's middle, so rider and board always tilt together."""
    c, s_ = math.cos(math.radians(deg)), math.sin(math.radians(deg))
    R = lambda x, y: (64 + (x - 64) * c - (y - 108) * s_, 108 + (x - 64) * s_ + (y - 108) * c)
    F.prop(ribbon("board", [R(*p) for p in board[0]], board[1], board[2], bounce=False), [R(*board[0][0]), R(*board[0][-1])])
    neck, head = (61, 53), (57, 33.5)
    F.seg("shirt", limb(R(68, 60), R(87, 59), R(101, 49)))
    F.seg("skin" if bare else "glove", hand_part(R(102, 48), 5.0))
    for hx, k, a in ((74, (94, 85), (87, 97)), (64, (45, 84), (45, 97))):
        leg = limb(R(hx, 81), R(*k), R(*a), r=(8.0, 7.0, 5.8))
        foot = chain([(*R(a[0] + 2.5, 101), 4.6 if not bare else 3.9), (*R(a[0] - 6, 101.8), 4.2 if not bare else 3.4)], cast=True, sheen=False)
        if bare:
            F.seg("skin", limb(R(*k), R(*a), r=(5.6, 4.6)), foot)
            m = R((hx * 0.1 + k[0] * 0.9), 81 * 0.1 + k[1] * 0.9)
            F.seg("pants", limb(R(hx, 81), m, r=(8.2, 7.6)))
        else:
            F.seg("pants", leg)
            F.seg("shoe", foot)
    F.seg("pants", as_body(chain([(*R(65, 80), 8.6), (*R(74, 80), 8.6)], cast=False, sheen=False)))
    F.seg("skin", neck_part(R(*neck), R(*head)))
    F.seg("shirt", torso_chain(R(*hip), R(*neck), (13.6, 12.8, 12.0)))
    F.seg("shirt", limb(R(54, 60), R(37, 62), R(22, 54)))
    F.seg("skin" if bare else "glove", hand_part(R(21, 53.5), 5.0))
    return R(*head)


def pose_snowboard(F):
    """1f3c2: carving down a slope that falls to the left."""
    F.mat("shirt", ramp_pal("orange"))
    F.mat("pants", ramp_pal("slate"))
    F.mat("glove", ramp_pal("teal"))
    snow_slope(F, 119, 82, spray=[(108, 80, 7), (116, 73, 4.4), (102, 86, 6), (112, 88, 6), (119, 82, 3.4)])
    x, y = ride(F, -18.9, ([(11, 101), (16, 105), (23, 107.4), (32, 108), (96, 108), (105, 107.4), (112, 105), (117, 101)], 3.3, "purple"))
    F.place_head(x, y, tilt=-14, look=-0.8, mouth="grin", hat=beanie("teal", goggles=True), hide_hair=True)


def golf_cap():
    """White golf cap for a left-facing head: a dome that fits the skull (its hem runs from the brow to behind the ear) and a
    green visor that grows out of the front of the hem and stays above the eyes."""
    def fn(a, pl):
        cap_stops = [(0, "#FAF9FF"), (32, "#DCE2F6"), (72, "#A8B5E0"), (100, "#7C8BC2")]
        box = lambda x0, y0, x1, y1: (*a.hp(x0, y0), *a.hp(x1, y1))
        dome = a.h("M -18.2 -5.6 C -19.4 -19 -11 -28 0.4 -28 C 12.4 -28 20 -17.4 19 0.4 C 12 -4.4 -6 -8.2 -18.2 -5.6 Z")
        visor = a.h("M 5 -6 C -2 -8.8 -11 -9.6 -18.4 -8.2 C -25.6 -7 -31.6 -4 -32 -1.6 C -32.2 0.2 -29.8 0.2 -27 -0.9 "
                    "C -18.6 -3.9 -6 -3.5 5 -6 Z")
        o = solid(a.doc, "gcap", dome, box(-19, -28, 20, 1), None, stops=cap_stops, bounce_c="#9CA8FF", shadow_c="#6E7CB2", shadow=False)
        o.append(f'<path d="{a.h("M 0.4 -27.6 C 4.6 -21 6 -13 5 -6")}" fill="none" stroke="#7C8BC2" stroke-opacity="0.45" '
                 f'stroke-width="{f(0.9 * a.s)}" stroke-linecap="round" />')
        o.append(a.ell(0.4, -28, 2.6, 1.6, RAMPS["green"][1][1], head=True))
        o += solid(a.doc, "gbrim", visor, box(-32, -9, 5, 0), "green", shadow=False, bounce=False)
        return "".join(o)
    fn.covers_hair = True
    return fn


def pose_golf(F):
    F.mat("shirt", ramp_pal("green"))
    F.mat("pants", ramp_pal("white"))
    F.prop(lambda doc, pl: solid(doc, "turf", cr_d([pl(6, 116), pl(40, 111), pl(88, 112), pl(122, 116), pl(100, 121), pl(30, 121)], True, 0.7),
                                 (pl(6, 111)[0], pl(6, 111)[1], pl(122, 121)[0], pl(122, 121)[1]), "green", shadow=False, bounce=False), [(6, 111), (122, 121)])
    F.prop(pole((49, 86), (27, 113), 2.4), [])
    F.prop(prop_capsule("clubhead", (22, 113), (35, 113), 3.2, "slate", bounce=False), [(22, 113)])
    # Light-mode-safe golf ball with cool periwinkle shading so it stays crisp on #FFFFFF
    def gball(doc, pl):
        c, r = pl(14, 112.4), pl.r(3.7)
        d = f"M {f(c[0] - r)} {f(c[1])} A {f(r)} {f(r)} 0 1 0 {f(c[0] + r)} {f(c[1])} A {f(r)} {f(r)} 0 1 0 {f(c[0] - r)} {f(c[1])} Z"
        return solid(doc, "gball", d, (c[0] - r, c[1] - r, c[0] + r, c[1] + r), None,
                     stops=[(0, "#FFFFFF"), (42, "#D8E0F6"), (82, "#9AA8D6"), (100, "#707FB5")], bounce_c="#9CA8FF", shadow_c="#6E7CB2", shadow=False, bounce=False)
    F.prop(gball, [(10, 116)])
    side_body(F, (74, 76), -26, ((10, -6), (-14, 8)), ((-10, -26), (-14, -30)), hat=golf_cap(), tilt=-12)


def pose_surf(F):
    """1f3c4: riding ahead of a curling wave, barefoot in board shorts, both feet flat on the board."""
    F.mat("shirt", ramp_pal("pink"))
    F.mat("pants", ramp_pal("slate"))
    water = dict(stops=[(0, "#C4FFFF"), (30, "#29D4E8"), (70, "#178CE0"), (100, "#1D4BB8")], bounce_c="#70B8FF", shadow_c="#1D4BB8", shadow=False)

    def sea(tag, pts, foam):
        def fn(doc, pl):
            W = [pl(*p) for p in pts]
            d = cr_d(W, True, 0.85)
            xs, ys = [p[0] for p in W], [p[1] for p in W]
            o = solid(doc, tag, d, (min(xs), min(ys), max(xs), max(ys)), None, **water)
            for ln, w, op in foam:
                o.append(f'<path d="{cr_d([pl(*p) for p in ln], False)}" fill="none" stroke="#FFFFFF" stroke-opacity="{op}" stroke-width="{f(pl.r(w))}" stroke-linecap="round" />')
            return o
        return fn
    F.prop(sea("curl", [(40, 116), (62, 104), (86, 88), (101, 66), (104, 46), (94, 37), (84, 41), (88, 30), (103, 27), (115, 38), (120, 60), (120, 92), (114, 116), (78, 122)],
               [([(86, 40), (89, 32.5), (101, 29.5), (111, 38)], 4.6, 0.95), ([(108, 60), (105, 78), (94, 94)], 2.2, 0.5), ([(114, 62), (113, 82), (104, 100)], 2.2, 0.4)]), [(84, 27), (120, 122)])
    x, y = ride(F, 5, ([(8, 100), (17, 105.6), (30, 107.4), (98, 107.4), (113, 104)], 3.9, "orange"), bare=True)
    F.place_head(x, y, tilt=-4, look=-0.8, mouth="grin")
    F.prop(sea("front", [(9, 114), (24, 109), (40, 113.5), (58, 110), (76, 115), (96, 112), (117, 116), (113, 122), (64, 124), (16, 122)],
               [([(13, 114.4), (25, 111), (40, 115.4), (57, 112), (75, 116.8), (95, 114)], 2.6, 0.9)]), [(9, 124), (118, 124)])


def pose_row(F):
    F.mat("shirt", ramp_pal("red"))
    F.mat("pants", ramp_pal("slate"))
    hull = [(8, 90), (30, 94), (98, 94), (118, 86), (108, 104), (84, 112), (36, 112), (16, 104)]
    F.prop(lambda doc, pl: solid(doc, "hull", cr_d([pl(*p) for p in hull], True, 0.55), (pl(8, 86)[0], pl(8, 86)[1], pl(118, 112)[0], pl(118, 112)[1]), "brown", shadow=False), [(8, 86), (118, 112)])
    hip = (74, 84)
    lean = 20.0
    t = math.radians(lean)
    neck = (hip[0] + 28 * math.sin(t), hip[1] - 28 * math.cos(t))
    head = (neck[0] - 3, neck[1] - 20.5)
    nl, nlp = leg_chain((hip[0] - 3, hip[1] + 2), -86, 62)
    F.seg("pants", ell(hip[0], hip[1] + 3, 11.6, 9, 0, cast=True), nl)
    F.seg("shoe", shoe(nlp[2], -1, ln=8))
    F.seg("skin", neck_part(neck, head))
    F.seg("shirt", torso_chain(hip, neck, (14, 13.2, 12.6)))
    na, nap = arm_chain((neck[0] + 1, neck[1] + 7), -52, -112)
    F.seg("shirt", *melt_limb(na))
    F.place_head(head[0], head[1], look=-1.0, tilt=4, mouth="grin")
    # Oar passes directly through the rower's hand nap[2] with a flared paddle blade dipping cleanly into the water (§15.6)
    hx, hy = nap[2]
    bx, by = 32.0, 102.0
    dx, dy = bx - hx, by - hy
    L = math.hypot(dx, dy)
    ux, uy = dx / L, dy / L
    nx, ny = -uy, ux
    handle_end = (hx - ux * 10.0, hy - uy * 10.0)
    shaft_end = (bx - ux * 10.0, by - uy * 10.0)
    def oar_prop(doc, pl):
        out = prop_capsule("oarshaft", handle_end, shaft_end, 1.9, "gold", bounce=False, crown=False)(doc, pl)
        # Flared wooden/orange oar blade straddling the waterline so it visibly dips into the water
        b_pts = [
            (shaft_end[0] + nx * 1.8, shaft_end[1] + ny * 1.8),
            (bx - ux * 2.5 + nx * 6.0, by - uy * 2.5 + ny * 6.0),
            (bx + ux * 6.5 + nx * 5.4, by + uy * 6.5 + ny * 5.4),
            (bx + ux * 9.5, by + uy * 9.5),
            (bx + ux * 6.5 - nx * 5.4, by + uy * 6.5 - ny * 5.4),
            (bx - ux * 2.5 - nx * 6.0, by - uy * 2.5 - ny * 6.0),
            (shaft_end[0] - nx * 1.8, shaft_end[1] - ny * 1.8),
        ]
        W = [pl(*p) for p in b_pts]
        xs, ys = [p[0] for p in W], [p[1] for p in W]
        out += solid(doc, "oarblade", cr_d(W, True, 0.55), (min(xs), min(ys), max(xs), max(ys)), "orange", shadow=False)
        return out
    F.prop(oar_prop, [handle_end, (bx + ux * 9.5, by + uy * 9.5)])
    # a closed fist across the shaft (a plain chain: the limb pass would tuck a hand_part under the sleeve, behind the oar)
    F.seg("skin", chain([(hx - nx * 3.0, hy - ny * 3.0, 4.8), (hx + nx * 3.4, hy + ny * 3.4, 5.0)], cast=True, sheen=False))
    F.prop(water_prop(100, "wat", 2, 126, 130, 0.88), [(2, 96), (126, 130)])


def pose_swim(F):
    F.mat("shirt", ramp_pal("blue"))
    F.mat("pants", ramp_pal("blue"))
    arm_f = chain([(50, 74, 5.6), (34, 78, 5.0), (14, 74, 4.6)], cast=True, sheen=True)
    arm_b = chain([(56, 68, 5.8), (66, 46, 5.2), (82, 42, 4.8)], cast=True, sheen=True)
    F.seg("skin", chain([(72, 80, 7.6), (96, 84, 6.4), (114, 80, 5.4)], cast=True, sheen=True))
    F.seg("shirt", as_body(chain([(48, 78, 11.5), (62, 79, 10.8), (74, 80, 10.0)], cast=True, sheen=False)))
    F.seg("pants", chain([(76, 81, 8.6), (88, 83, 8.0)], cast=True, sheen=False))
    F.seg("skin", chain([(40, 70, 5.6), (48, 74, 6.0)], sheen=False))
    F.place_head(37, 63, tilt=-10, look=-0.8, mouth="smile", hat=beanie("red", pom=False, goggles=True), s=0.75)
    F.seg("skin", arm_b, arm_f)
    F.seg("skin", hand_part((82, 42), 4.4), hand_part((14, 74), 4.4))
    F.prop(water_prop(81, "wat", 0, 128, 113, 0.86), [(0, 77), (128, 113)])


def pose_dribble(F):
    F.mat("shirt", ramp_pal("orange"))
    F.mat("pants", ramp_pal("slate"))
    F.prop(ball_prop("bball", (30, 100), 10, "orange"), [(20, 110), (40, 110)])
    # Far balance arm angled visibly behind the back (not hidden behind torso leaving a disembodied hand at the hip)
    side_body(F, (70, 76), -16, ((26, 46), (-40, 8)), ((42, 74), (-26, -42)), tilt=-6, mouth="grin")


def pose_weights(F):
    F.mat("shirt", ramp_pal("red"))
    F.mat("pants", ramp_pal("slate"))
    hip = (64, 84)
    la, lp = leg_chain((hip[0] - 6.5, hip[1] + 3), -34, 10)
    ra, rp = leg_chain((hip[0] + 6.5, hip[1] + 3), 34, -10)
    F.seg("pants", pelvis_front(hip), la, ra)
    F.seg("shoe", shoe(lp[2], 0), shoe(rp[2], 0))
    neck = (64, 57)
    F.seg("skin", neck_part(neck, (64, 37)))
    F.seg("shirt", torso_chain(hip, neck, (15.5, 14, 12.6)))
    F.place_head(64, 37, mouth="grit", brows="angry")
    sl, sr = shoulders(neck, 12)
    a1 = chain([(sl[0], sl[1], 5.8), (34, 46, 5.3), (30, 20, 4.9)], cast=True, sheen=True)
    a2 = chain([(sr[0], sr[1], 5.8), (94, 46, 5.3), (98, 20, 4.9)], cast=True, sheen=True)
    F.seg("shirt", *melt_limb(a1), *melt_limb(a2))

    def bar(doc, pl):
        # Barbell cleanly above the head with steel-silver shading that reads crisply on #FFFFFF
        A, B = pl(6, 11), pl(122, 11)
        R = pl.r(2.9)
        bd = tcap_d(A, R, B, R)
        bar_stops = [(0, "#E9EBF6"), (38, "#B4C0DE"), (78, "#7B8AB4"), (100, "#505C84")]
        o = solid(doc, "bar", bd, (A[0] - R, A[1] - R, B[0] + R, B[1] + R), None, stops=bar_stops, bounce_c="#9CA8FF", shadow_c="#505C84", shadow=False, bounce=False)
        for i, x in enumerate((14, 114)):
            a, b = pl(x - 4.5, -2), pl(x + 4.5, 24)
            d = poly_d([a, (b[0], a[1]), b, (a[0], b[1])], close=True)
            o += solid(doc, f"plate{i}", d, (a[0], a[1], b[0], b[1]), "slate", shadow=False)
        return o
    F.prop(bar, [(6, -2), (122, 24)])
    # closed fists over the bar, as in pose_row
    F.seg("skin", *(chain([(x - 2, 11.4, 5.4), (x + 2, 11.4, 5.4)], cast=True, sheen=False) for x in (30, 98)))


def bike(F, fat=False, wheel_r=20.0):
    ry = 96
    fx, rx_, bb, seat, head_top = 30, 98, (66, 96), (84, 66), (42, 68)
    w = 5.8 if fat else 3.6

    def wheels(doc, pl):
        o = []
        for c in ((fx, ry), (rx_, ry)):
            o += prop_ring("tyre", c, wheel_r, w, "#4A3B61")(doc, pl)
            o += prop_ring("spk", c, wheel_r - 5, 1.2, "#B8C8F5", shadow=False)(doc, pl)
        return o
    F.prop(wheels, [(fx - wheel_r - 3, ry + wheel_r + 3), (rx_ + wheel_r + 3, ry - wheel_r)])
    col = "#E8502A"
    frame = [[(rx_, ry), bb], [(rx_, ry), seat], [bb, seat], [bb, head_top], [seat, head_top], [head_top, (fx, ry)], [seat, (seat[0] + 2, seat[1] - 6)], [head_top, (head_top[0] - 3, head_top[1] - 8)], [(head_top[0] - 3, head_top[1] - 8), (head_top[0] - 9, head_top[1] - 6)]]
    for i, ln in enumerate(frame):
        F.prop(prop_line(f"fr{i}", ln, 3.6 if fat else 3.0, col), [])


def mountain_backdrop(doc, pl):
    """Two rounded peaks behind the mountain bike (green slopes, white snow caps): the cue that separates 1f6b5 from 1f6b4."""
    o = []
    for tag, pts, ramp in (("mtn2", [(52, 104), (74, 42), (86, 34), (98, 42), (122, 104)], "teal"),
                           ("mtn1", [(6, 104), (30, 34), (42, 24), (54, 34), (80, 104)], "green")):
        W = [pl(*p) for p in pts]
        d = cr_d(W, True, 0.55)
        xs, ys = [p[0] for p in W], [p[1] for p in W]
        o += solid(doc, tag, d, (min(xs), min(ys), max(xs), max(ys)), ramp, shadow=False, opacity=0.9)
        cx, top = pts[2]
        cap = [pl(cx - 11, top + 13), pl(cx - 4, top + 1), pl(cx, top), pl(cx + 4, top + 1), pl(cx + 11, top + 13), pl(cx + 4, top + 10), pl(cx - 3, top + 14)]
        o.append(f'<path d="{cr_d(cap, True, 0.6)}" fill="#FAF9FF" fill-opacity="0.92" />')
    return o


def pose_bike(F, mtb=False):
    F.mat("shirt", ramp_pal("green" if mtb else "blue"))
    F.mat("pants", ramp_pal("slate"))
    if mtb:
        F.prop(mountain_backdrop, [(6, 24), (122, 104)])
    bike(F, fat=mtb)
    hip = (82, 64)
    lean = -58.0
    t = math.radians(lean)
    neck = (hip[0] + 27 * math.sin(t), hip[1] - 27 * math.cos(t))
    head = (neck[0] - 5, neck[1] - 19)
    fl, flp = leg_chain((hip[0] + 2, hip[1] + 2), -50, 38)
    nl, nlp = leg_chain((hip[0] - 2, hip[1] + 2), -62, 0)
    F.seg("pants", fl)
    F.seg("shoe", shoe(flp[2], -1, ln=7))
    F.seg("pants", ell(hip[0], hip[1] + 3, 11, 8.6, 0, cast=True), nl)
    F.seg("shoe", shoe(nlp[2], -1, ln=7))
    F.seg("skin", neck_part(neck, head))
    F.seg("shirt", torso_chain(hip, neck, (13, 12.4, 11.8)))
    na, nap = arm_chain((neck[0] + 2, neck[1] + 7), -60, -82)
    F.seg("shirt", na)
    F.seg("skin", hand_part(nap[2], 4.4))
    F.place_head(head[0], head[1], tilt=-26, look=-1.0, mouth="smile", hat=helmet("red" if not mtb else "orange"))


def pose_cartwheel(F):
    """1f938: a real cartwheel, the body turned sideways mid-wheel: both hands planted on the ground at the left, the
    torso tilted over them and the legs scissored wide in the air (a star shape), no ground shadow (spec 12.8)."""
    F.mat("shirt", ramp_pal("pink"))
    F.mat("pants", ramp_pal("purple"))
    C0, A = (64, 66), math.radians(-20)      # whole figure turned 20 deg counter-clockwise about the hips

    def R(p):
        dx, dy = p[0] - C0[0], p[1] - C0[1]
        return (C0[0] + dx * math.cos(A) - dy * math.sin(A), C0[1] + dx * math.sin(A) + dy * math.cos(A))

    def Rc(pts):
        return [(*R((x, y)), r) for x, y, r in pts]
    hip, neck, head = (64, 66), (64, 92), (64, 104)
    # legs up and scissored wide
    l1 = Rc([(59, 63, 7.8), (44, 47, 6.9), (30, 32, 6.0)])
    l2 = Rc([(69, 63, 7.8), (84, 47, 6.9), (98, 32, 6.0)])
    F.seg("pants", chain(l1, cast=True, sheen=True), chain(l2, cast=True, sheen=True))
    for (x, y), (x2, y2) in (((30, 32), (24, 27)), ((98, 32), (104, 27))):
        F.seg("shoe", chain([(*R((x, y)), 4.6), (*R((x2, y2)), 3.8)], cast=True, sheen=False))
    F.seg("skin", chain(Rc([(64, 92, 5.6), (64, 98, 5.2)]), sheen=False))
    F.seg("shirt", as_body(chain(Rc([(64, 64, 11.6), (64, 78, 12.2), (64, 90, 12.8)]), cast=True, sheen=False)))
    hc = R(head)
    # the rig tilts a head about its chin point (18 head units below centre): offset so the tilted head lands on hc
    t, k = math.radians(160), 18 * 0.66
    F.place_head(hc[0] - k * math.sin(t), hc[1] - k + k * math.cos(t), tilt=160, mouth="smile", s=0.66)
    # arms straight down past the head to the ground, hands planted wide
    for sx in (-1, 1):
        a = Rc([(64 + sx * 11, 87, 5.6), (64 + sx * 20, 103, 5.1), (64 + sx * 27, 119, 4.7)])
        F.seg("shirt", chain(a, cast=True, sheen=True))
        F.seg("skin", hand_part(R((64 + sx * 27.5, 120)), 4.7))


def pose_wrestle(F, second_gender=None):
    F.mat("shirt", ramp_pal("blue"))
    F.mat("shirt2", ramp_pal("red"))
    F.mat("pants", ramp_pal("slate"))
    F.mat("pants2", ramp_pal("brown"))
    # Generous horizontal spacing so the two wrestlers' heads NEVER collide while arms grapple cleanly in the center
    for side in (0, 1):
        sg = 1 if side == 0 else -1
        mx = (lambda x: x) if side == 0 else (lambda x: 128 - x)
        hip = (mx(28), 83)
        lean = 17 * sg
        t = math.radians(lean)
        neck = (hip[0] + 27 * math.sin(t), hip[1] - 27 * math.cos(t))
        head = (neck[0] + sg * 2.2, neck[1] - 19.5)
        sf = "shirt" if side == 0 else "shirt2"
        pf = "pants" if side == 0 else "pants2"
        l1, lp1 = leg_chain((hip[0], hip[1] + 3), 36 * sg, -6 * sg)
        l2, lp2 = leg_chain((hip[0], hip[1] + 3), -20 * sg, 8 * sg)
        F.seg(pf, l2, l1, ell(hip[0], hip[1] + 3, 11, 8.6, 0, cast=True))
        F.seg("shoe", shoe(lp1[2], sg, ln=8), shoe(lp2[2], sg, ln=8))
        sk = "skin" if side == 0 else "skin2"
        F.seg(sk, neck_part(neck, head))
        F.seg(sf, torso_chain(hip, neck, (13.2, 12.6, 11.8)))
        ar, ap = arm_chain((neck[0], neck[1] + 7), 48 * sg, 112 * sg, ua=16.0, fa=15.5)
        F.seg(sf, ar)
        F.seg(sk, hand_part(ap[2], 4.5))
        F.place_head(head[0], head[1], tilt=sg * 6, look=sg, mouth="grin", brows="angry", hair=("dark" if side == 0 else "chestnut"),
                     style=(F.style if F.gender != "person" else ("short" if side == 0 else "bob")), s=0.72, second=(side == 1))


def pose_waterpolo(F):
    F.mat("shirt", ramp_pal("blue"))
    F.mat("pants", ramp_pal("blue"))
    hip = (62, 90)
    neck = (62, 60)
    # Unified bare skin run (neck + both bare arms + torso) BEFORE head so bare shoulders are 100% seamless (§15.7)
    F.seg("skin",
          neck_part(neck, (62, 40)),
          chain([(52, 62, 5.6), (36, 72, 5.1), (24, 78, 4.8)], cast=False, sheen=False),
          chain([(72, 62, 5.8), (86, 45, 5.3), (90, 29, 4.7)], cast=False, sheen=False), ell(90, 26, 6.8, 5.4),
          as_body(chain([(62, 62, 13), (62, 76, 13), (62, 90, 12.4)], cast=False, sheen=False)))
    F.place_head(62, 40, tilt=6, mouth="grin", look=-0.6, hat=beanie("blue", pom=False), s=0.76, hide_hair=F.gender == "man")
    F.prop(ball_prop("wball", (90, 17), 8.8, "gold", kind="polo"), [(90, 6)])
    F.prop(water_prop(80, "wat", 2, 126, 113, 0.86), [(2, 76), (126, 113)])


def pose_handball(F):
    F.mat("shirt", ramp_pal("green"))
    F.mat("pants", ramp_pal("slate"))
    hip = (62, 70)
    lean = -10.0
    t = math.radians(lean)
    neck = (hip[0] + 28 * math.sin(t), hip[1] - 28 * math.cos(t))
    head = (neck[0] - 2, neck[1] - 20.5)
    fl, flp = leg_chain((hip[0] + 2, hip[1] + 2), 14, 78)
    nl, nlp = leg_chain((hip[0] - 2, hip[1] + 2), -82, 8)
    sh = (neck[0] + 1, neck[1] + 7)
    fa, fap = arm_chain(sh, -122, -92)
    # Extended wind-up throwing arm keeping the handball well clear of the head/hair
    na, nap = arm_chain((sh[0] + 4, sh[1]), 104, 134, ua=17.0, fa=16.0)
    F.seg("shirt", fa)
    F.seg("skin", hand_part(fap[2]))
    F.seg("pants", fl)
    F.seg("shoe", shoe(flp[2], 1, ln=7))
    F.seg("pants", ell(hip[0], hip[1] + 3, 11.6, 9, 0, cast=True), nl)
    F.seg("shoe", shoe(nlp[2], -1))
    F.seg("skin", neck_part(neck, head))
    F.seg("shirt", torso_chain(hip, neck))
    bc = (nap[2][0] + 9, nap[2][1] - 9.5)
    F.prop(ball_prop("hball", bc, 8.4, "red", kind="hand"), [(bc[0] - 9, bc[1] - 9), (bc[0] + 9, bc[1] + 9)])
    F.seg("shirt", na)
    F.seg("skin", hand_part(nap[2]))
    F.place_head(head[0], head[1], tilt=-8, look=-1.0, mouth="grin")


def pose_juggle(F):
    F.mat("shirt", ramp_pal("purple"))
    F.mat("pants", ramp_pal("slate"))
    hip = (64, 86)
    neck = (64, 60)
    head = (64, 41)
    stand_legs(F, hip=hip)
    stand_body(F, hip=hip, neck=neck, head=head, r=(14.0, 13.0, 12.2))
    F.place_head(head[0], head[1], mouth="grin", tilt=2, look=0.0, s=0.74)
    sl, sr = shoulders(neck)
    a1 = chain([(sl[0], sl[1], 5.6), (34, 72, 5.1), (30, 54, 4.8)], cast=True, sheen=True)
    a2 = chain([(sr[0], sr[1], 5.6), (94, 72, 5.1), (98, 54, 4.8)], cast=True, sheen=True)
    F.seg("shirt", a1, a2)
    F.seg("skin", hand_part((30, 52), 4.9), hand_part((98, 52), 4.9))
    # High, wide juggling arc well clear of the hair crown (head top ~20.5 vs center gold ball bottom ~11.2)
    for i, (c, r, ramp) in enumerate((((24, 28), 7.2, "red"), ((64, 4), 7.2, "gold"), ((104, 28), 7.2, "blue"))):
        F.prop(prop_circle(f"jb{i}", c, r, ramp), [(c[0] - r - 1, c[1] - r - 1), (c[0] + r + 1, c[1] + r + 1)])


def pose_fence(F):
    white_suit = custom_pal([(0, "#FAF9FF"), (35, "#DCE2F6"), (75, "#B0BCE2"), (100, "#8594C8")], "#9CA8FF", "#6E7CB2")
    F.mat("shirt", white_suit)
    F.mat("pants", white_suit)
    hip = (76, 74)
    # lunge: front leg bent, back leg straight
    fl, flp = leg_chain((hip[0] - 3, hip[1] + 3), -70, 4)
    bl, blp = leg_chain((hip[0] + 3, hip[1] + 3), 52, 18)
    F.seg("pants", bl)
    F.seg("shoe", shoe(blp[2], 1, ln=8))
    neck = (hip[0] - 3, hip[1] - 28)
    head = (neck[0] - 2, neck[1] - 20.5)
    F.seg("skin", neck_part(neck, head))
    ba, bap = arm_chain((neck[0] + 4, neck[1] + 7), 118, 158)
    F.seg("shirt", ba)
    F.seg("skin", hand_part(bap[2], 4.4))
    F.seg("pants", ell(hip[0], hip[1] + 3, 11.6, 9, 0, cast=True), fl)
    F.seg("shoe", shoe(flp[2], -1))
    F.seg("shirt", torso_chain(hip, neck))
    ar, ap = arm_chain((neck[0] - 2, neck[1] + 7), -76, -96)
    foil_stops = [(0, "#E9EBF6"), (30, "#9CAAD0"), (70, "#6674A3"), (100, "#424D78")]
    F.prop(prop_capsule("sword", (ap[2][0] - 2, ap[2][1]), (-14, ap[2][1] + 2), 1.25, None, stops=foil_stops, bounce_c="#8A98CC", shadow_c="#424D78", bounce=False, crown=False), [(-14, ap[2][1] + 2)])
    F.seg("shirt", ar)
    F.seg("skin", hand_part(ap[2], 4.6))
    # Steel-silver bell guard (distinct from yellow hand, never blending into it)
    def bell_guard(doc, pl):
        c, r = pl(ap[2][0] - 5.4, ap[2][1] + 0.5), pl.r(4.4)
        d = f"M {f(c[0] - r)} {f(c[1])} A {f(r)} {f(r)} 0 1 0 {f(c[0] + r)} {f(c[1])} A {f(r)} {f(r)} 0 1 0 {f(c[0] - r)} {f(c[1])} Z"
        return solid(doc, "guard", d, (c[0] - r, c[1] - r, c[0] + r, c[1] + r), None,
                     stops=foil_stops, bounce_c="#8A98CC", shadow_c="#424D78", shadow=False, bounce=False)
    F.prop(bell_guard, [])

    def mask(a, pl):
        c = a.hp(0, -3)
        R = 19.5 * a.s
        d = f"M {f(c[0]-R)} {f(c[1])} A {f(R)} {f(R*1.28)} 0 1 1 {f(c[0]+R)} {f(c[1])} A {f(R)} {f(R*1.2)} 0 1 1 {f(c[0]-R)} {f(c[1])} Z"
        o = f'<path d="{d}" fill="#DCE3F6" fill-opacity="0.42" stroke="#7E8BB8" stroke-width="{f(2.0*a.s)}" />'
        for k in (-8, -3, 2, 7):
            y = a.hp(0, k)[1]
            o += f'<path d="M {f(c[0]-R*0.9)} {f(y)} L {f(c[0]+R*0.9)} {f(y)}" stroke="#7E8BB8" stroke-opacity="0.78" stroke-width="{f(1.0*a.s)}" />'
        return o
    F.place_head(head[0], head[1], tilt=-4, look=-1.0, hat=mask)


def horse_parts(F):
    F.mat("horse", ramp_pal("brown"))
    F.mat("mane", ramp_pal("slate"))
    F.mat("hoof", ramp_pal("slate"))
    # Flowing horse tail streaming behind hindquarters
    F.seg("mane", as_body(chain(smooth([(100, 62, 5.0), (112, 62.5, 5.8), (119, 75, 5.2), (117, 92, 2.4)]), cast=True, sheen=False)))
    # Far galloping legs (hind-right extended back, front-right extended forward) + dark hooves
    F.seg("horse",
          chain([(88, 76, 6.8), (102, 92, 4.8), (114, 102, 3.8)], cast=True, sheen=False),
          chain([(48, 76, 6.4), (34, 92, 4.6), (22, 106, 3.6)], cast=True, sheen=False))
    F.seg("hoof",
          ell(115, 103, 4.0, 3.2, 32),
          ell(20, 107, 4.0, 3.2, -32))
    # Sculpted muscular horse torso (chest, saddle dip, hindquarters)
    body = blob([
        (38, 66), (44, 58), (58, 60), (74, 60), (92, 58), (104, 66),
        (104, 78), (90, 84), (66, 84), (44, 80)
    ], cast=True, tension=0.75)
    # Graceful arched horse neck + sculpted left-facing horse head with tapering muzzle
    neck_head = [
        body,
        chain([(46, 64, 11.2), (38, 48, 9.2), (32, 36, 7.6)], cast=True, sheen=False),
        blob([(32, 29), (37, 36), (34, 44), (24, 49), (13, 51), (9, 46), (11, 41), (22, 35)], cast=True, tension=0.65),
        # Two pricked pointed horse ears
        chain([(31, 31, 3.4), (27, 21, 1.8)], cast=False, sheen=False),
        chain([(35, 32, 3.2), (34, 22, 1.7)], cast=False, sheen=False),
    ]
    F.seg("horse", *neck_head)
    # Flowing dark-plum mane along the neck crest
    F.seg("mane", as_body(chain([(34, 31, 3.6), (41, 40, 3.8), (47, 50, 3.6), (51, 58, 3.2)], cast=False, sheen=False)))
    # Near galloping legs (hind-left kicking up-back, front-left tucked/lunging forward) + dark hooves
    F.seg("horse",
          chain([(90, 74, 7.4), (105, 86, 5.0), (116, 82, 3.8)], cast=True, sheen=False),
          chain([(50, 74, 7.0), (38, 88, 4.8), (28, 84, 3.8)], cast=True, sheen=False))
    F.seg("hoof",
          ell(118, 82, 4.0, 3.2, -16),
          ell(26, 84, 4.0, 3.2, 20))
    # Horse eye, nostril, bridle & saddle pad
    def horse_details(doc, pl):
        out = []
        # Saddle blanket (white/gold) + dark saddle
        pad = [pl(*p) for p in [(56, 58), (82, 58), (80, 70), (58, 70)]]
        out += solid(doc, "spad", cr_d(pad, True, 0.35), (min(p[0] for p in pad), min(p[1] for p in pad), max(p[0] for p in pad), max(p[1] for p in pad)),
                     None, stops=[(0, "#FAF9FF"), (40, "#DCE2F6"), (100, "#9CA9D6")], bounce_c="#9CA8FF", shadow_c="#6E7CB2", shadow=False, bounce=False)
        sad = [pl(*p) for p in [(58, 56), (78, 56), (76, 65), (60, 65)]]
        out += solid(doc, "saddle", cr_d(sad, True, 0.45), (min(p[0] for p in sad), min(p[1] for p in sad), max(p[0] for p in sad), max(p[1] for p in sad)),
                     "slate", shadow=False, bounce=False)
        # Bridle straps + golden bit ring
        out += prop_line("br1", [(15, 42), (18, 50)], 1.7, "#3B1A2E", shadow=False)(doc, pl)
        out += prop_line("br2", [(16, 46), (31, 35)], 1.6, "#3B1A2E", shadow=False)(doc, pl)
        bit = pl(18, 48)
        out.append(f'<circle cx="{f(bit[0])}" cy="{f(bit[1])}" r="{f(pl.r(1.9))}" fill="#FFCF38" />')
        # Crisp warm-plum horse eye + tiny catchlight + soft nostril
        ec = pl(25.5, 38.5)
        out.append(f'<ellipse cx="{f(ec[0])}" cy="{f(ec[1])}" rx="{f(pl.r(2.1))}" ry="{f(pl.r(2.5))}" fill="#26111F" />')
        out.append(f'<circle cx="{f(ec[0] - pl.r(0.7))}" cy="{f(ec[1] - pl.r(0.8))}" r="{f(pl.r(0.75))}" fill="#FFFFFF" fill-opacity="0.9" />')
        nc = pl(12.2, 46.2)
        out.append(f'<ellipse cx="{f(nc[0])}" cy="{f(nc[1])}" rx="{f(pl.r(1.2))}" ry="{f(pl.r(1.0))}" fill="#3B1A2E" fill-opacity="0.75" />')
        return out
    F.prop(horse_details, [(9, 20), (122, 108)])


def pose_horse(F):
    F.mat("shirt", ramp_pal("red"))
    F.mat("pants", custom_pal([(0, "#FAF9FF"), (35, "#DCE2F6"), (75, "#B0BCE2"), (100, "#8695C9")], "#9CA8FF", "#6E7CB2"))
    horse_parts(F)
    hip = (72, 53)
    lean = -54.0
    t = math.radians(lean)
    neck = (hip[0] + 22 * math.sin(t), hip[1] - 22 * math.cos(t))
    head = (neck[0] - 5, neck[1] - 16)
    nl, nlp = leg_chain((hip[0] - 2, hip[1] + 2), -72, 62, th=15, sh=14)
    F.seg("pants", ell(hip[0], hip[1] + 3, 9.6, 7.6, 0, cast=True), nl)
    F.seg("shoe", shoe(nlp[2], -1, ln=7))
    F.seg("skin", neck_part(neck, head))
    F.seg("shirt", torso_chain(hip, neck, (11.5, 11.0, 10.4)))
    na, nap = arm_chain((neck[0] + 2, neck[1] + 6), -84, -92, ua=13, fa=12)
    # Reins connecting bit cleanly to jockey's hand
    F.prop(prop_line("reins", [(18, 48), (34, 48), nap[2]], 1.7, "#3B1A2E", smooth=True, shadow=False), [])
    F.seg("shirt", na)
    F.seg("skin", hand_part(nap[2], 4.0))
    F.place_head(head[0], head[1], tilt=-18, look=-1.0, hat=helmet("red"), hide_hair=True, s=0.68)


SPORTS = {
    "1f93a": pose_fence, "1f3c7": pose_horse, "26f7": pose_ski, "1f3c2": pose_snowboard, "1f3cc": pose_golf, "1f3c4": pose_surf,
    "1f6a3": pose_row, "1f3ca": pose_swim, "26f9": pose_dribble, "1f3cb": pose_weights, "1f6b4": pose_bike,
    "1f6b5": lambda F: pose_bike(F, mtb=True), "1f938": pose_cartwheel, "1f93c": pose_wrestle, "1f93d": pose_waterpolo,
    "1f93e": pose_handball, "1f939": pose_juggle,
}


# ------------------------------------------------------------------ driver entry used by gen_lane_B
import re as _re
from kit_lane_B import CP_TONE as _CP_TONE

ASSIST = {"1f9af": ("cane", None), "1f9bc": ("wheel", True), "1f9bd": ("wheel", False)}


def _title(name, stem):
    from gen_lane_B import pretty, cp_label
    return f"{pretty(name)} ({cp_label(stem)}) — Sillymoji v0.1.0"


def build_person(stem, name, sub):
    toks = stem.split("-")
    tones = [_CP_TONE[t] for t in toks if t in _CP_TONE]
    key = [t for t in toks if t not in _CP_TONE and t != "200d"]
    gender = "person"
    G3 = {"1f468": "man", "1f469": "woman", "1f9d1": "person"}
    if "1f91d" in key or key[0] in ("1f46b", "1f46c", "1f46d"):
        pair_g = {"1f46b": ("woman", "man"), "1f46c": ("man", "man"), "1f46d": ("woman", "woman")}.get(key[0]) \
            or (G3[key[0]], G3[key[-1]])
        key = ["1f91d-pair"]
        fn_pair = (lambda F, pg=pair_g: pose_hold_hands(F, pg))
    else:
        fn_pair = None
    if "1f430" in key or "1faef" in key:
        mid = "1f430" if "1f430" in key else "1faef"
        first = key[0]
        key = [mid if mid == "1f430" else "1f93c"]
        gender = {"1f468": "man", "1f469": "woman", "1f9d1": "person"}[first]
    flip = key[-1] == "27a1"
    if flip:
        key = key[:-1]
    if "2642" in key:
        gender = "man"
    if "2640" in key:
        gender = "woman"
    base = key[0]
    kw = {}
    fn = None
    if base in ("1f468", "1f469", "1f9d1") and len(key) > 1:
        gender = {"1f468": "man", "1f469": "woman", "1f9d1": "person"}[base]
        sub_k = key[1]
        if sub_k == "1f9af":
            fn = lambda F: pose_walk(F, cane=True)
        elif sub_k in ("1f9bc", "1f9bd"):
            fn = lambda F, m=(sub_k == "1f9bc"): pose_wheelchair(F, motor=m)
        elif sub_k == "1fa70":
            fn = pose_ballet
            kw = dict(style="bun")
    elif base == "1f483":
        gender = "woman"
        fn = pose_dance_woman
    elif base == "1f57a":
        gender = "man"
        fn = pose_dance_man
    else:
        for tbl in (GESTURES, LEVEL_ONE, LEVEL_TWO, SPORTS, {"1f430": pose_bunny}):
            if base in tbl:
                fn = tbl[base]
                break
    if fn_pair:
        fn = fn_pair
    if fn is None:
        return None
    tone = tones[0] if tones else ""
    desc = (f"Lineless Sillymoji {name.lower()} emoji: {'a waist-up figure' if fn in GESTURES.values() else 'a compact full-body figure'} with a vertical-oval Tier-4 head (minimal plum eyes, thin smile), "
            f"sculpted hair, matte-satin skin, clothing and props lit from the upper left at 315 degrees with warm contact shadows and a rosy bounce"
            f"{', facing right with geometry flipped and lighting unchanged' if flip else ''}.")
    for margin in (0, 2.5, 5, 8, 12):
        F = Figure(tone=tone, gender=gender, flip=flip, tone2=(tones[1] if len(tones) > 1 else None), **kw)
        F.mat("shirt2", ramp_pal("purple"))
        F.mat("pants2", ramp_pal("brown"))
        F.mat("horse", ramp_pal("brown"))
        fn(F)
        d = PDoc(stem, _title(name, stem), desc)
        els = F.build(d, box=(11 + margin, 10 + margin, 116 - margin, 117 - margin))
        d.add('  <g id="layer-figure">\n' + "\n".join(els) + "\n  </g>")
        if _bleed_clear(d):
            break
    return PWrap(d)


def _bleed_clear(d):
    # measured with the pinned resvg-js (bun.lock) through bbox.ts, the same renderer lint-svg.ts uses, so CI
    # needs no system rsvg-convert/ImageMagick and every machine picks the same margin
    import sys, tempfile
    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "lib"))
    from refit import measure_bboxes
    with tempfile.NamedTemporaryFile("w", suffix=".svg", delete=False) as fh:
        fh.write(d.svg())
        p = fh.name
    try:
        x0, y0, x1, y1 = next(iter(measure_bboxes([p]).values()))
    finally:
        os.unlink(p)
    return x1 < 0 or (x0 >= 4 and y0 >= 4 and x1 <= 123 and y1 <= 123)


class PWrap:
    """Adapter giving a core.Doc the kit Doc.write(outdir) interface."""
    def __init__(self, d):
        self.d = d

    def write(self, outdir=None):
        return C.write_svg(self.d, outdir)
