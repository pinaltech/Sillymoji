"""Lane B sport poses (left-facing authoring; mirrored by the rig for flips)."""
import math, os
import re as _re
from people_lane_B import *
from kit_lane_B import MASK_OUT


MARK_INSET = 0.4   # marks stop just short of the edge: a second antialiased layer on the outline would thicken it


def inset_mask(doc, tag):
    """Mask of a solid() already drawn with this tag, shrunk by MARK_INSET. The cut-out stroke is its own element because
    the font build (prep_colr.build_clip) classes each mask leaf by its fill."""
    d = _re.search(r' d="([^"]+)"', doc.defs[f"clip-{tag}"]).group(1)
    return doc.mask(f"on-{tag}", f'<path d="{d}" fill="#FFFFFF" /><path d="{d}" fill="none" stroke="{MASK_OUT}" stroke-width="{f(2 * MARK_INSET)}" />')


def _mark_lines(mask, pl, lines):
    return [f'<g mask="{mask}" fill="none" stroke-linecap="round" stroke-linejoin="round">'
            + "".join(f'<path d="{cr_d([pl(*p) for p in pts], False)}" stroke="{col}" stroke-opacity="{op}" stroke-width="{f(pl.r(w))}" />'
                      for pts, w, col, op in lines) + "</g>"]


def marks(tag, lines):
    """Surface detail on a solid() already drawn with this tag. lines = (points, width, colour, opacity)."""
    return lambda doc, pl: _mark_lines(inset_mask(doc, tag), pl, lines)


def part_marks(tag, part, lines):
    """marks() for one body segment (chain or blob)."""
    def fn(doc, pl):
        if part.kind == "chain":
            els = SkinShape([chain([(x, y, r - MARK_INSET) for x, y, r in part.pts])], pl).all_els("#FFFFFF")
        else:
            sh = SkinShape([part], pl)
            els = sh.all_els("#FFFFFF") + sh.all_els("none", f' stroke="{MASK_OUT}" stroke-width="{f(2 * MARK_INSET)}"')
        return _mark_lines(doc.mask(f"on-{tag}", els), pl, lines)
    return fn


def soled(F, tag, shoe_part, col="#9F92BA"):
    """A shoe() with a pale rubber sole. The upper ends 0.5px above the ground and the sole fills the shoe's own outline, so no dark
    hairline shows under it (spec 12.10)."""
    (x0, y0, r0), (x1, y1, r1) = shoe_part.pts
    e = 0.6 * (x1 - x0)
    k = (y1 + r1 - y0 - r0) / (x1 - x0)
    upper = R.shoe_shape([(x, y - 0.25, r - 0.25) for x, y, r in shoe_part.pts])
    upper.shoe["sole"] = 0
    line = [(x0 - e, y0 + r0 - 0.8 - k * e), (x1 + e, y1 + r1 - 0.8 + k * e)]

    def fn(doc, pl):
        return _mark_lines(doc.mask(f"on-{tag}", SkinShape([R.shoe_shape(shoe_part.pts)], pl).all_els("#FFFFFF")), pl, [(line, 2.6, col, 1)])
    F.seg("shoe", upper)
    # the figure is fitted by the full shoe, not the shortened upper (a point counts as a 2.4px disc)
    F.prop(fn, [q for x, y, r in shoe_part.pts for q in ((x, y + r - 2.4), (x - r + 2.4, y), (x + r - 2.4, y))])


def patch_of_sea(y, tag="water", x0=0, x1=128, up=8.0, down=14.5):
    """A patch of open sea seen from a little above: a flat lens with pointed ends.  Returns (back, front): the whole patch goes behind
    the swimmer, and its part below the waterline y once more in front, in the same colours, so the body is cut by the water and the
    patch never reads as a tub or a bowl."""
    W = x1 - x0
    side = lambda k, amp, n, ph: (x0 + W * k / 20, y + amp * (1 - abs(k / 10 - 1) ** 2.2) + n * math.sin(k * 1.35 + ph) * (1 - abs(k / 10 - 1) ** 6))
    ring = [(x0, y)] + [side(k, -up, 0.9, 0.4) for k in range(1, 20)] + [(x1, y)] + [side(k, down, 0.4, 2.0) for k in range(19, 0, -1)]
    wave = lambda dy, n, ph, lo=0, hi=16: [(x0 - 6 + (W + 12) * k / 16, y + dy + n * math.sin(k * 1.5 + ph)) for k in range(lo, hi + 1)]

    def paint(doc, pl):
        P = [pl(*p) for p in ring]
        d = cr_d(P, True, 0.9)
        xs, ys = [p[0] for p in P], [p[1] for p in P]
        g = doc.lin(f"{tag}-sea", f'gradientUnits="userSpaceOnUse" x1="0" y1="{f(min(ys))}" x2="0" y2="{f(max(ys))}"', [(0, "#7BE6F7"), (45, "#35C3EC"), (100, "#2377D8")])
        clip = doc.clip(f"clip-{tag}-sea", f'<path d="{d}" />')
        deep = f"{cr_d([pl(*p) for p in wave(down * 0.55, 1.4, 1.0)], False)} L {pt(pl(x1 + 6, y + down + 9))} L {pt(pl(x0 - 6, y + down + 9))} Z"
        line = lambda pts, op, w: f'<path d="{cr_d([pl(*p) for p in pts], False)}" fill="none" stroke="#FFFFFF" stroke-opacity="{op}" stroke-width="{f(pl.r(w))}" stroke-linecap="round" />'
        body = (f'<path d="{d}" fill="{g}" />', f'<path d="{deep}" fill="#2D32A6" fill-opacity="0.22" />' + line(wave(down * 0.55, 1.4, 1.0, 3, 9), 0.5, 1.5))
        return clip, body, line

    def back(doc, pl):
        clip, (sea, deep), line = paint(doc, pl)
        return [sea, f'<g clip-path="{clip}">{deep}{line(wave(-up * 0.5, 0.9, 0.2, 11, 14), 0.6, 1.4)}</g>']

    def front(doc, pl):
        clip, (sea, deep), line = paint(doc, pl)
        low = f"{cr_d([pl(*p) for p in wave(0, 1.5, 0.0)], False)} L {pt(pl(x1 + 6, y + down + 9))} L {pt(pl(x0 - 6, y + down + 9))} Z"
        cut = doc.clip(f"clip-{tag}-front", f'<path d="{low}" />')
        return [f'<g clip-path="{cut}">{sea}<g clip-path="{clip}">{deep}</g></g>', f'<g clip-path="{clip}">{line(wave(0.6, 1.5, 0.0, 2, 14), 0.9, 2.0)}</g>']
    return back, front


def splash(tag, x, y, drops):
    """Spray thrown up from the waterline: drops of different sizes that lean away from (x, y), the biggest rooted in the water."""
    def fn(doc, pl):
        out = []
        for i, (dx, dy, r) in enumerate(drops):
            a = math.atan2(dy, dx)
            tip, c = (x + dx, y + dy), (x + dx * 0.55, y + dy * 0.55)
            A, B = pl(*c), pl(*tip)
            d = tcap_d(A, pl.r(r), B, pl.r(r * 0.45))
            out += solid(doc, f"{tag}{i}", d, (min(A[0], B[0]) - r, min(A[1], B[1]) - r, max(A[0], B[0]) + r, max(A[1], B[1]) + r), None,
                         stops=[(0, "#C4FFFF"), (50, "#7FDDF8"), (100, "#2EA6E8")], shadow=False, bounce=False)
        return out
    return fn


def beanie(ramp="red", pom=True, goggles=False, cuff=False, ear_guards=False):
    def fn(a, pl):
        d = "M -18.2 -1 C -19.6 -17 -11 -30.5 0 -30.5 C 11 -30.5 19.6 -17 18.2 -1 C 12 -7 -12 -7 -18.2 -1 Z"
        P = a.h(d)
        c = a.hp(0, -15)
        R = 20 * a.s
        o = solid(a.doc, "beanie", P, (c[0] - R, c[1] - R, c[0] + R, c[1] + R), ramp, shadow=False)
        dark = RAMPS[ramp][3][1]
        if cuff:
            ribs = " ".join(f"M {x} {f(-15.4 + 0.012 * x * x)} L {f(x * 1.04)} {f(-3 + 0.012 * x * x)}" for x in (-12, -6, 0, 6, 12))
            o.append(f'<g mask="{inset_mask(a.doc, "beanie")}" fill="none" stroke="{dark}" stroke-linecap="round">'
                     f'<path d="{a.h("M -20 -11 Q 0 -20.4 20 -11")}" stroke-opacity="0.55" stroke-width="{f(1.5 * a.s)}" />'
                     f'<path d="{a.h(ribs)}" stroke-opacity="0.3" stroke-width="{f(1.3 * a.s)}" /></g>')
        if ear_guards:
            for sg in (-1, 1):
                o.append(a.ell(sg * 17.2, 2.0, 3.4, 4.3, RAMPS[ramp][2][1], head=True))
                o.append(a.ell(sg * 16.4, 1.0, 3.0, 4.5, RAMPS[ramp][2][1], head=True))
                o.append(f'<g opacity="0.5">{a.ell(sg * 16.9, 1.8, 1.6, 2.5, dark, head=True)}</g>')
        if pom:
            pc = a.hp(0, -31.5)
            r = 4.2 * a.s
            pom_stops = [(0, "#FAF9FF"), (38, "#D8E0F6"), (78, "#A2B0DC"), (100, "#7584BA")]
            o += solid(a.doc, "pom", f"M {f(pc[0]-r)} {f(pc[1])} A {f(r)} {f(r)} 0 1 0 {f(pc[0]+r)} {f(pc[1])} A {f(r)} {f(r)} 0 1 0 {f(pc[0]-r)} {f(pc[1])} Z",
                       (pc[0] - r, pc[1] - r, pc[0] + r, pc[1] + r), None, stops=pom_stops, bounce_c="#9CA8FF", shadow_c="#6E7CB2", shadow=False, bounce=False)
        if goggles:
            # Clean glossy two-lens cyan goggles with slim plum strap/frame (never a muddy dark smear over the face)
            strap = a.h("M -21 -1.6 Q 0 -4.4 21 -1.6")
            # the hat outline, carried on below its corners so the strap also covers the hem and the forehead between the lenses
            hat = a.doc.clip("clip-strap", f'<path d="{a.h(d[:d.index("C 12 -7")] + "L 18 2 L -18 2 Z")}" />')
            o.append(f'<g clip-path="{hat}"><path d="{strap}" fill="none" stroke="#3B1A2E" stroke-width="{f(2.2 * a.s)}" /></g>')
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
    fn.covers_ears = ear_guards
    return fn


def helmet(ramp="red", visor=False):
    def fn(a, pl):
        d = "M -18.6 0 C -20 -16 -12 -29.4 0 -29.4 C 12 -29.4 20 -16 18.6 0 C 14 -4.5 -14 -4.5 -18.6 0 Z"
        c = a.hp(0, -15)
        R = 21 * a.s
        o = solid(a.doc, "helmet", a.h(d), (c[0] - R, c[1] - R, c[0] + R, c[1] + R), ramp, shadow=False)
        o.append(f'<g mask="{inset_mask(a.doc, "helmet")}" fill="none" stroke="{RAMPS[ramp][3][1]}" stroke-linecap="round">'
                 f'<path d="{a.h("M -2 -29 C -9 -22 -11.6 -14 -11 -3 M -2 -29 C 5 -23 8.6 -14 8.4 -3")}" stroke-opacity="0.5" stroke-width="{f(1.4 * a.s)}" />'
                 f'<path d="{a.h("M -19 -1.4 C -14 -6.4 14 -6.4 19 -1.4")}" stroke-opacity="0.5" stroke-width="{f(3 * a.s)}" /></g>')
        return "".join(o)
    fn.covers_hair = True
    return fn


def ball_prop(tag, c, r, ramp, lines="#3B1A2E", kind="basket"):
    def fn(doc, pl):
        C_ = pl(*c)
        R = pl.r(r)
        d = f"M {f(C_[0]-R)} {f(C_[1])} A {f(R)} {f(R)} 0 1 0 {f(C_[0]+R)} {f(C_[1])} A {f(R)} {f(R)} 0 1 0 {f(C_[0]-R)} {f(C_[1])} Z"
        o = solid(doc, tag, d, (C_[0] - R, C_[1] - R, C_[0] + R, C_[1] + R), ramp, shadow=False, shine=False)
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


def side_body(F, hip, lean, legs, arms, head_look=-1.0, tilt=None, nlen=28.0, mouth="smile", hat=None, far_arm_first=True, shoe_dir=-1, hair_hide=False, stripe=None, grip=None):
    """Generic left-facing figure.  legs=((a1,a2),(a1,a2)) far,near ; arms=((a1,a2),(a1,a2)) far,near."""
    t = math.radians(lean)
    neck = (hip[0] + nlen * math.sin(t), hip[1] - nlen * math.cos(t))
    head = (neck[0] - 1.5 + 0.3 * lean * -0.1, neck[1] - 20.5)
    fl, flp = leg_chain((hip[0] + 2, hip[1] + 2), *legs[0])
    nl, nlp = leg_chain((hip[0] - 2, hip[1] + 2), *legs[1])
    sh = (neck[0] + 1, neck[1] + R.SHOULDER)
    fa, fap = arm_chain(sh, *arms[0])
    na, nap = arm_chain((sh[0] + 1, sh[1]), *arms[1], reach=grip)
    F.seg("shirt", fa)
    F.seg("skin", hand_part(fap[2]))
    F.seg("pants", fl)
    far, near = shoe(flp[2], shoe_dir, drop=2.2), shoe(nlp[2], shoe_dir)
    soled(F, "sole1", far)
    F.seg("pants", ell(hip[0], hip[1] + 3, 11.6, 9, 0, cast=True), nl)
    if stripe:
        F.prop(part_marks("stripe", nl, [(nlp, 2.0, stripe, 0.9)]))
    soled(F, "sole2", near)
    F.seg("skin", neck_part(neck, head))
    F.seg("shirt", torso_chain(hip, neck, (14, 13.2, 12.6)))
    F.seg("shirt", na)
    F.seg("skin", hand_part(nap[2]))
    F.place_head(head[0], head[1], tilt=(lean * 0.4 if tilt is None else tilt), look=head_look, mouth=mouth, hat=hat, hide_hair=hair_hide)
    return dict(neck=neck, head=head, hands=(fap[2], nap[2]), feet=(flp[2], nlp[2]), knees=(flp[1], nlp[1]))


def pole(a, b, w=1.9, tag="pole"):
    steel = [(0, "#DCE2F6"), (32, "#98A6CE"), (72, "#62709E"), (100, "#3F4972")]
    return prop_capsule(tag, a, b, w / 2, None, shine=True, stops=steel, bounce_c="#8A98CC", shadow_c="#3F4972", bounce=False, crown=False)


def ribbon(tag, pts, r, ramp, **kw):
    """A thin flat board along a centre line with rounded ends (skis, snowboards, surfboards)."""
    # even spacing keeps the spline from overshooting where a long straight meets the short bends at the tips
    dense = [pts[0]]
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        n = max(1, round(math.hypot(x1 - x0, y1 - y0) / 7))
        dense += [(x0 + (x1 - x0) * t / n, y0 + (y1 - y0) * t / n) for t in range(1, n + 1)]
    pts = dense
    pts = smooth([(x, y, r * (0.75, 0.9, 1)[min(k, len(pts) - 1 - k, 2)]) for k, (x, y) in enumerate(pts)], 10)
    up, dn, ang = [], [], []
    for k, (x, y, q) in enumerate(pts):
        (x0, y0, _), (x1, y1, _) = pts[max(0, k - 1)], pts[min(len(pts) - 1, k + 1)]
        a = math.atan2(y1 - y0, x1 - x0)
        ang.append(a)
        up.append((x + math.sin(a) * q, y - math.cos(a) * q))
        dn.append((x - math.sin(a) * q, y + math.cos(a) * q))

    def cap(k, a):
        x, y, q = pts[k]
        return [(x + math.cos(a + math.radians(t)) * q, y + math.sin(a + math.radians(t)) * q) for t in range(-75, 76, 15)]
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
        return o
    F.prop(fn, [(9, 123), (118, 123)])


def strap(tag, boot):
    """Buckle strap over the instep of a boot, square to its length."""
    (x0, y0, r0), (x1, y1, r1) = boot.pts
    mx, my, a = (x0 + x1) / 2, (y0 + y1) / 2, math.atan2(y1 - y0, x1 - x0)
    dx, dy = -math.sin(a) * 6, math.cos(a) * 6
    return part_marks(tag, R.shoe_shape(boot.pts), [([(mx - dx, my - dy), (mx + dx, my + dy)], 2.0, "#A99CC4", 0.9)])


def pose_ski(F):
    """26f7: a tuck down a slope that falls to the left. Each boot stands on its own ski and both skis run along the snow."""
    F.mat("shirt", ramp_pal("orange"))
    F.mat("pants", ramp_pal("slate"))
    F.mat("glove", ramp_pal("teal"))
    snow_slope(F, 114, 91, spray=[(108, 88, 5.5), (115, 84, 3.6), (112, 93, 5), (101, 91, 4)])
    line = lambda x, dy: (x, 104.5 - 0.213 * (x - 60) + dy)
    F.prop(ribbon("ski-far", [(line(12, 0)[0] - 1, line(12, -7)[1]), line(18, -2.4), line(28, -1.6), line(98, -1.6)], 2.3, "blue", bounce=False), [])

    def boot(x, dy):
        (ax, ay), (bx, by) = line(x + 3, dy - 6.6), line(x - 6, dy - 6.0)
        return chain([(ax, ay, 4.9), (bx, by, 4.2)], cast=True, sheen=False), (ax, ay - 3)
    hip, neck, head = (80, 74), (60, 55), (52, 36)
    band = lambda x, dy: ([line(x, dy - 4), line(x + 1.2, dy + 4)], 2.6, "#E9EBF6", 0.9)
    F.prop(marks("ski-far", [band(27, -1.6), band(90, -1.6)]))
    b, a = boot(50, -1.6)
    F.seg("shirt", limb((58, 57), (46, 71), (34, 71)))
    F.seg("glove", hand_part((32.5, 70.5), 5.0))
    F.seg("pants", limb((78, 77), (57, 82), a, r=(7.6, 6.8, 5.8)))
    F.seg("shoe", b)
    F.prop(strap("strap1", b))
    F.prop(ribbon("ski-near", [(line(17, 0)[0] - 1, line(17, -1)[1]), line(23, 3.2), line(33, 4.2), line(104, 4.2)], 2.5, "blue", bounce=False), [])
    F.prop(marks("ski-near", [band(33, 4.2), band(95, 4.2)]))
    b, a = boot(67, 4.2)
    F.seg("pants", ell(hip[0], hip[1] + 2, 11, 9, 0, cast=True), limb((79, 78), (61, 88), a, r=(8.0, 7.0, 6.0)))
    F.seg("shoe", b)
    F.prop(strap("strap2", b))
    F.prop(pole((28.6, 62.6), (25.6, 121), tag="pole1"), [])   # planted in the snow beside the near ski
    # closed fists across the poles (plain chains: the limb pass would tuck a hand_part under the sleeve, behind the pole)
    fist = lambda *pts: F.seg("glove", chain([(*p, r) for p, r in zip(pts, (4.4, 5.5))], cast=True, sheen=False))
    fist((33.4, 71), (28, 69.6))
    F.seg("skin", neck_part(neck, head))
    F.seg("shirt", torso_chain(hip, neck, (13.4, 13, 12.2)))
    F.prop(pole((56, 72.6), (115, 84), tag="pole2"), [])   # tucked under the arm, trailing
    F.seg("shirt", *melt_limb(limb((63, 56.6), (79, 68), (67, 75.6))))
    fist((64.6, 76), (59.6, 74.6))
    F.place_head(head[0], head[1], tilt=-8, look=-1.0, mouth="smile", hat=beanie("red", goggles=True, cuff=True), hide_hair=True, top=2.5)


def ride(F, deg, board, hip=(70, 78), bare=False, decor=()):
    """Side-on board stance: both feet planted across the board, knees bent over them, arms out for balance. Authored on a level board
    and turned by deg about the board's middle, so rider and board always tilt together."""
    c, s_ = math.cos(math.radians(deg)), math.sin(math.radians(deg))
    R = lambda x, y: (64 + (x - 64) * c - (y - 108) * s_, 108 + (x - 64) * s_ + (y - 108) * c)
    F.prop(ribbon("board", [R(*p) for p in board[0]], board[1], board[2], bounce=False), [R(*board[0][0]), R(*board[0][-1])])
    F.prop(marks("board", [([R(*p) for p in pts], w, col, op) for pts, w, col, op in decor]))
    neck, head = (61, 53), (57, 33.5)
    F.seg("shirt", limb(R(70, 55), R(87, 58), R(101, 49)))
    F.seg("skin" if bare else "glove", hand_part(R(102, 48), 5.0))
    for hx, k, a in ((74, (94, 85), (87, 97)), (64, (45, 84), (45, 97))):
        leg = limb(R(hx, 81), R(*k), R(*a), r=(8.0, 7.0, 5.8))
        foot = chain([(*R(a[0] + 2.5, 101), 4.6 if not bare else 3.9), (*R(a[0] - 6, 101.8), 4.2 if not bare else 3.4)], cast=True, sheen=False)
        if bare:
            F.seg("skin", limb(R(*k), R(*a), r=(5.6, 4.6)), shoe_shape(foot.pts, knee=R(*k), bare=True))
            m = R((hx * 0.1 + k[0] * 0.9), 81 * 0.1 + k[1] * 0.9)
            F.seg("pants", limb(R(hx, 81), m, r=(8.2, 7.6)))
        else:
            F.seg("pants", leg)
            F.seg("shoe", foot)
            F.prop(strap(f"strap{hx}", foot))
    F.seg("pants", as_body(chain([(*R(65, 80), 8.6), (*R(74, 80), 8.6)], cast=False, sheen=False)))
    F.seg("skin", neck_part(R(*neck), R(*head)))
    F.seg("shirt", front_torso(R(*hip), R(*neck), (13.6, 12.8, 12.0), w=9.6))
    F.seg("shirt", limb(R(52, 55), R(37, 61), R(22, 54)))
    F.seg("skin" if bare else "glove", hand_part(R(21, 53.5), 5.0))
    return R(*head)


def pose_snowboard(F):
    """1f3c2: carving down a slope that falls to the left."""
    F.mat("shirt", ramp_pal("orange"))
    F.mat("pants", ramp_pal("slate"))
    F.mat("glove", ramp_pal("teal"))
    snow_slope(F, 119, 82, spray=[(108, 80, 7), (116, 73, 4.4), (102, 86, 6), (112, 88, 6), (119, 82, 3.4)])
    x, y = ride(F, -18.9, ([(11, 101), (16, 105), (23, 107.4), (32, 108), (96, 108), (105, 107.4), (112, 105), (117, 101)], 3.3, "purple"),
                decor=[([(x, 102), (x + 1.5, 114)], 2.8, "#E6BAFF", 0.85) for x in (28, 64, 100)])
    F.place_head(x, y, tilt=-14, look=-0.8, mouth="grin", hat=beanie("teal", goggles=True, cuff=True), hide_hair=True)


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
    fn.covers_hair = fn.covers_brows = True
    return fn


def pose_golf(F):
    F.mat("shirt", ramp_pal("green"))
    F.mat("pants", ramp_pal("white"))
    F.prop(lambda doc, pl: solid(doc, "turf", cr_d([pl(6, 116), pl(40, 111), pl(88, 112), pl(122, 116), pl(100, 121), pl(30, 121)], True, 0.7),
                                 (pl(6, 111)[0], pl(6, 111)[1], pl(122, 121)[0], pl(122, 121)[1]), "green", shadow=False, bounce=False), [(6, 111), (122, 121)])
    F.prop(marks("turf", [([(x + 7, 108), (x - 7, 124)], 9, "#0D696B", 0.28) for x in (22, 42, 62, 82, 102)]))
    F.prop(pole((49, 86), (27, 113), 2.4), [])
    F.prop(prop_capsule("clubhead", (22, 113), (35, 113), 3.2, "slate", bounce=False), [(22, 113)])
    # Light-mode-safe golf ball with cool periwinkle shading so it stays crisp on #FFFFFF
    def gball(doc, pl):
        c, r = pl(14, 112.4), pl.r(3.7)
        d = f"M {f(c[0] - r)} {f(c[1])} A {f(r)} {f(r)} 0 1 0 {f(c[0] + r)} {f(c[1])} A {f(r)} {f(r)} 0 1 0 {f(c[0] - r)} {f(c[1])} Z"
        return solid(doc, "gball", d, (c[0] - r, c[1] - r, c[0] + r, c[1] + r), None,
                     stops=[(0, "#FFFFFF"), (42, "#D8E0F6"), (82, "#9AA8D6"), (100, "#707FB5")], bounce_c="#9CA8FF", shadow_c="#6E7CB2", shadow=False, bounce=False) + [
                         f'<circle cx="{f(c[0] + r * x)}" cy="{f(c[1] + r * y)}" r="{f(r * 0.13)}" fill="#7C8BC2" fill-opacity="0.7" />'
                         for x, y in ((-0.32, -0.52), (0.22, -0.52), (-0.58, -0.04), (-0.04, -0.04), (0.5, -0.04), (-0.32, 0.44), (0.22, 0.44))]
    F.prop(gball, [(10, 116)])
    side_body(F, (74, 76), -26, ((-3, 8), (-14, 8)), ((-10, -26), (-14, -30)), hat=golf_cap(), tilt=-12, grip=(53.7, 85.4))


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
               [([(90.7, 34.4), (95.2, 31.4), (102.5, 30.4), (111, 38)], 4.6, 0.95), ([(108, 60), (105, 78), (94, 94)], 2.2, 0.5), ([(114, 62), (113, 82), (104, 100)], 2.2, 0.4)]), [(84, 27), (120, 122)])
    x, y = ride(F, 5, ([(8, 100), (12.5, 103.3), (17.5, 105.4), (23, 106.7), (30, 107.4), (98, 107.4), (106, 106.4), (113, 104)], 3.9, "orange"), bare=True,
                decor=[([(6, 101.5), (11.5, 104.8), (17, 106.9), (23, 108.1), (30, 108.8), (40, 108.8), (60, 108.8), (88, 108.8), (98, 108.8), (106.5, 107.8), (116, 105)], 1.3, "#B82E42", 0.55)]
                + [([(x, 100), (x + 2, 114)], 2.4, "#FFF3C4", 0.9) for x in (27, 32.5)])
    F.place_head(x, y, tilt=-4, look=-0.8, mouth="grin")
    F.prop(sea("front", [(9, 114), (24, 109), (40, 113.5), (58, 110), (76, 115), (96, 112), (117, 116), (113, 122), (64, 124), (16, 122)],
               [([(13, 114.4), (25, 111), (40, 115.4), (57, 112), (75, 116.8), (95, 114)], 2.6, 0.9)]), [(9, 124), (118, 124)])


def pose_row(F):
    F.mat("shirt", ramp_pal("red"))
    F.mat("pants", ramp_pal("slate"))
    hull = [(8, 90), (30, 94), (98, 94), (118, 86), (108, 104), (84, 112), (36, 112), (16, 104)]
    edge = lambda dy: [(x, y + dy) for x, y in [(4, 88), *hull[1:3], (122, 84)]]

    def boat(doc, pl):
        # the planks end 1.2px below the top of the pale gunwale, so no dark hairline shows above it (spec 12.10)
        low = [(8.8, 91.2), (30, 95.2), (98, 95.2), (117.2, 87.4), *hull[4:]]
        out = solid(doc, "hull", cr_d([pl(*p) for p in low], True, 0.55), (*pl(8, 86), *pl(118, 112)), "brown", shadow=False)
        out += marks("hull", [(edge(7.4), 1.3, "#54222D", 0.5), (edge(12.4), 1.3, "#54222D", 0.5)])(doc, pl)
        whole = doc.mask("on-boat", f'<path d="{cr_d([pl(*p) for p in hull], True, 0.55)}" fill="#FFFFFF" />')
        return out + _mark_lines(whole, pl, [(edge(1.4), 3.6, "#DEA26B", 1)])
    sea_y = 101
    back, front = patch_of_sea(sea_y, "wat")
    F.prop(back, [(2.4, sea_y), (125.6, sea_y), (64, sea_y + 11)])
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
    na, nap = arm_chain((neck[0] + 1, neck[1] + R.SHOULDER), -52, -112)
    F.seg("shirt", *melt_limb(na))
    F.place_head(head[0], head[1], look=-1.0, tilt=4, mouth="grin")
    F.prop(boat, [(8, 86), (118, 104)])  # its near side hides the seat and the feet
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
        out = prop_capsule("oarshaft", handle_end, shaft_end, 1.9, "gold", bounce=False, crown=False, shine=False)(doc, pl)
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
        out += marks("oarblade", [([shaft_end, (bx + ux * 5, by + uy * 5)], 1.5, "#B82E42", 0.6)])(doc, pl)
        return out
    F.prop(oar_prop, [handle_end, (bx + ux * 9.5, by + uy * 9.5)])
    # a closed fist across the shaft (a plain chain: the limb pass would tuck a hand_part under the sleeve, behind the oar)
    F.seg("skin", chain([(hx - nx * 3.0, hy - ny * 3.0, 4.8), (hx + nx * 3.4, hy + ny * 3.4, 5.0)], cast=True, sheen=False))
    F.prop(front, [])


def pose_swim(F):
    """1f3ca: front crawl. The head, the back and the raised arm break the surface; the rest is under a flat, wide band of water."""
    F.mat("shirt", ramp_pal("blue"))
    back, front = patch_of_sea(90, "wat")
    F.prop(back, [(2.4, 90), (125.6, 90), (64, 101)])
    F.seg("shirt", as_body(chain([(56, 84, 12.4), (74, 86, 12.0), (92, 92, 9.4)], cast=True, sheen=False)))
    # neck, shoulders and both arms are one run: the raised arm grows out of the shoulder, and the water hides where it starts
    raised = chain(smooth([(60.6, 94, 9.4), (66.4, 75, 7.8), (75.4, 57, 6.6), (80, 45, 6.2), (75.6, 35.6, 6.0), (64, 28, 5.5), (52, 22.4, 5.0)], 8), cast=False)
    F.seg("skin", raised, as_body(chain([(46, 72, 7.4), (54, 81, 9.0), (61, 90, 10.6)], sheen=False)), chain([(40, 80, 6.0), (54, 83, 7.0)], sheen=False), chain([(48, 86, 6.2), (30, 88, 5.6), (13, 84, 5.0)], cast=True))
    F.seg("skin", hand_part((13, 84), 4.8))
    F.prop(splash("kick", 108, 92, ((-6, -14, 2.6), (3, -20, 3.2), (11, -11, 2.4))), [(111, 72), (119, 82)])
    F.place_head(41, 60, tilt=-10, look=-0.8, mouth="smile", hat=beanie("red", pom=False, goggles=True), s=0.92)
    F.seg("skin", hand_part((52, 22.4), 5.2))
    F.prop(front, [])


def pose_dribble(F):
    F.mat("shirt", ramp_pal("orange"))
    F.mat("pants", ramp_pal("slate"))
    F.prop(ball_prop("bball", (30, 100), 10, "orange"), [(20, 110), (40, 110)])
    # Far balance arm angled visibly behind the back (not hidden behind torso leaving a disembodied hand at the hip)
    side_body(F, (70, 76), -16, ((26, 46), (-40, 8)), ((78, 44), (-26, -42)), tilt=-6, mouth="grin", stripe="#82759E")


def pose_weights(F):
    F.mat("shirt", ramp_pal("red"))
    F.mat("pants", ramp_pal("slate"))
    hip = (64, 84)
    la, lp = leg_chain((hip[0] - 6.5, hip[1] + 3), -34, 10, side=False)
    ra, rp = leg_chain((hip[0] + 6.5, hip[1] + 3), 34, -10, side=False)
    F.seg("pants", pelvis_front(hip), la, ra)
    F.seg("shoe", shoe(lp[2], 0), shoe(rp[2], 0))
    neck = (64, 57)
    F.seg("skin", neck_part(neck, (64, 37)))
    F.seg("shirt", front_torso(hip, neck, (15.5, 14, 12.6), w=11.4))
    F.place_head(64, 37, mouth="grit", brows="angry")
    sl, sr = shoulders(neck, 11.4)
    a1 = chain([(sl[0], sl[1], 5.8), (34, 46, 5.3), (30, 18, 4.9)], cast=True, sheen=True)
    a2 = chain([(sr[0], sr[1], 5.8), (94, 46, 5.3), (98, 18, 4.9)], cast=True, sheen=True)
    sleeves = [melt_limb(a1), melt_limb(a2)]
    for tip, _ in sleeves:
        tip.cuff = True
    F.seg("shirt", *sleeves[0], *sleeves[1])

    def bar(doc, pl):
        # Barbell cleanly above the head with steel-silver shading that reads crisply on #FFFFFF
        A, B = pl(6, 11), pl(122, 11)
        R = pl.r(2.9)
        bd = tcap_d(A, R, B, R)
        bar_stops = [(0, "#E9EBF6"), (38, "#B4C0DE"), (78, "#7B8AB4"), (100, "#505C84")]
        o = solid(doc, "bar", bd, (A[0] - R, A[1] - R, B[0] + R, B[1] + R), None, shine=True, stops=bar_stops, bounce_c="#9CA8FF", shadow_c="#505C84", shadow=False, bounce=False)
        for i, x in enumerate((14, 114)):
            a, b = pl(x - 4.5, -2), pl(x + 4.5, 24)
            d = poly_d([a, (b[0], a[1]), b, (a[0], b[1])], close=True)
            o += solid(doc, f"plate{i}", d, (a[0], a[1], b[0], b[1]), "slate", shadow=False)
            o += marks(f"plate{i}", [([(x - 1.5, -4), (x - 1.5, 26)], 1.1, "#1E1129", 0.8), ([(x + 1.5, -4), (x + 1.5, 26)], 1.1, "#1E1129", 0.8)])(doc, pl)
            cx = x + (6 if i == 0 else -6)
            o += marks("bar", [([(cx, 6), (cx, 16)], 2.4, "#505C84", 0.9)])(doc, pl)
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
            ray = lambda deg, r0, r1: "M {} L {}".format(*(pt(pl(c[0] + r * math.cos(math.radians(deg)), c[1] + r * math.sin(math.radians(deg)))) for r in (r0, r1)))
            o.append(f'<path d="{" ".join(ray(22.5 + 45 * k, 0, wheel_r - 5) for k in range(8))}" fill="none" stroke="#9AA8D6" stroke-width="{f(pl.r(0.9))}" />')
            if fat:
                o.append(f'<path d="{" ".join(ray(15 * k, wheel_r + 0.6, wheel_r + w / 2 - 0.4) for k in range(24))}" fill="none" stroke="#82759E" stroke-width="{f(pl.r(1.7))}" />')
        return o
    F.prop(wheels, [(fx - wheel_r - 3, ry + wheel_r + 3), (rx_ + wheel_r + 3, ry - wheel_r)])
    col = "#E8502A"
    frame = [[(rx_, ry), bb], [(rx_, ry), seat], [bb, seat], [bb, head_top], [seat, head_top], [head_top, (fx, ry)], [seat, (seat[0] + 2, seat[1] - 6)], [head_top, (head_top[0] - 3, head_top[1] - 8)], [(head_top[0] - 3, head_top[1] - 8), (head_top[0] - 9, head_top[1] - 6)]]
    for i, ln in enumerate(frame):
        F.prop(prop_line(f"fr{i}", ln, 3.6 if fat else 3.0, col), [])
    for i, x in enumerate((fx, rx_)):
        F.prop(prop_circle(f"hub{i}", (x, ry), 2.7, "silver", bounce=False), [])


def mountain_backdrop(doc, pl):
    """Two rounded peaks behind the mountain bike (one green, one blue with a snow cap): the cue that separates 1f6b5 from 1f6b4."""
    o = []
    for tag, pts, ramp in (("mtn2", [(52, 104), (74, 42), (86, 34), (98, 42), (122, 104)], "teal"),
                           ("mtn1", [(6, 104), (30, 34), (42, 24), (54, 34), (80, 104)], "green")):
        W = [pl(*p) for p in pts]
        d = cr_d(W, True, 0.55)
        xs, ys = [p[0] for p in W], [p[1] for p in W]
        o += solid(doc, tag, d, (min(xs), min(ys), max(xs), max(ys)), ramp, shadow=False, opacity=0.9)
        cx, top = pts[2]
        ridge = [pl(*p) for p in ((cx + 1, top + 2), (cx + 6, top + 18), (cx + (10 if tag == "mtn1" else 2), top + 32), (cx + 10, top + 50), (cx + 6, top + 84))]
        far = pts[-1]
        o.append(f'<g mask="{inset_mask(doc, tag)}"><path d="{poly_d(ridge)} L {pt(pl(far[0] + 8, 110))} L {pt(pl(far[0] + 8, top))} Z" '
                 f'fill="{RAMP_SHADOW[ramp]}" fill-opacity="0.2" /></g>')
        if tag == "mtn1":
            continue   # the rider's head covers this summit: its cap showed only as a white chip beside the ear
        cap = [pl(cx - 11, top + 13), pl(cx - 4, top + 1), pl(cx, top), pl(cx + 4, top + 1), pl(cx + 11, top + 13), pl(cx + 4, top + 10), pl(cx - 3, top + 14)]
        o.append(f'<path d="{cr_d(cap, True, 0.6)}" fill="#FAF9FF" fill-opacity="0.92" />')
    return o


def bike_helmet(ramp):
    """Low vented shell fitted to the skull, its tail sweeping back, held by a chin strap."""
    def fn(a, pl):
        shell = a.h("M -19 -8 C -19 -20 -10 -27 2 -27 C 13 -27 21 -20 22.6 -11 C 23.4 -7 19 -5 15 -7.6 C 4 -12.6 -8 -11.6 -19 -8 Z")
        c = a.hp(0, -16)
        r = 23 * a.s
        o = [f'<path d="{a.h("M 15.6 -9 Q 17.4 -3 16 2.6")}" fill="none" stroke="#3B1A2E" stroke-width="{f(1.3 * a.s)}" stroke-linecap="round" />']
        o += solid(a.doc, "bhelm", shell, (c[0] - r, c[1] - 13 * a.s, c[0] + r, c[1] + 11 * a.s), ramp, shadow=False)
        vents = "M -9 -17 C -6 -21 -2 -23 3 -23.4 M -2 -15 C 2 -19 7 -20.4 12 -20 M 8 -13 C 11 -15 14 -15.6 17 -15"
        o.append(f'<path d="{a.h(vents)}" fill="none" stroke="#5A1030" stroke-opacity="0.55" stroke-width="{f(2.6 * a.s)}" stroke-linecap="round" />')
        return "".join(o)
    fn.covers_hair = True
    return fn


def pose_bike(F, mtb=False):
    F.mat("shirt", ramp_pal("pink" if mtb else "blue"))   # green sank into the green hill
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
    F.seg("pants", ell(hip[0] - 1.5, hip[1] + 2, 10, 8.6, 0, cast=True), nl)
    F.seg("shoe", shoe(nlp[2], -1, ln=7))
    F.seg("skin", neck_part(neck, head))
    F.seg("shirt", torso_chain(hip, neck, (13, 12.4, 11.8)))
    na, nap = arm_chain((neck[0] + 2, neck[1] + R.SHOULDER), -46, -72, reach=(hip[0] - 47.6, hip[1] + 0.4))
    F.seg("shirt", na)
    hx, hy = nap[2]

    def bars(doc, pl):
        out = prop_line("stem", [(42, 68), (hx + 4, hy + 3.4), (hx - 7, hy + 3)], 3.6, "#4A3B61")(doc, pl)
        out += prop_line("grip", [(hx - 2, hy + 3.2), (hx - 9, hy + 2.9)], 5.2, "#2E1E3D")(doc, pl)
        return out
    F.prop(bars, [(hx - 10, hy)])
    F.seg("skin", hand_part(nap[2], 4.4))
    F.place_head(head[0], head[1], tilt=-22, look=-1.0, mouth="smile", hat=bike_helmet("red" if not mtb else "orange"),
                 hide_hair=F.gender != "woman")


def hanging_hair(c, F):
    """Long hair of an upside-down head at c: it falls straight down past the crown."""
    def fn(doc, pl):
        x, y = c
        P = [pl(*p) for p in ((x - 9, y - 6), (x - 11, y + 6), (x - 9, y + 15), (x - 3, y + 23), (x + 4.6, y + 27), (x + 11.6, y + 25.6), (x + 16.4, y + 17),
                              (x + 17.4, y + 5), (x + 14, y - 5), (x + 2, y - 9))]
        xs, ys = [p[0] for p in P], [p[1] for p in P]
        k = C.HAIR[F.hair]
        g = doc.lin("hang-hair", f'gradientUnits="userSpaceOnUse" x1="{f(min(xs))}" y1="{f(max(ys))}" x2="{f(max(xs))}" y2="{f(min(ys))}"', [(0, k["mid"]), (100, mix(k["mid"], k["shadow"], 0.7))])
        return [f'<path d="{cr_d(P, True)}" fill="{g}" />']
    return fn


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
    for (x, y), (x2, y2) in (((29, 30.5), (18, 29)), ((99, 30.5), (110, 29))):
        F.seg("shoe", chain([(*R((x, y)), 4.8), (*R((x2, y2)), 4.0)], cast=True, sheen=False))
    F.seg("skin", chain(Rc([(64, 92, 5.6), (64, 98, 5.2)]), sheen=False))
    F.seg("shirt", front_torso(R(hip), R((64, 88.6)), (12.8, 12.2, 11.6), w=9.6))
    hc = R(head)
    # the rig tilts a head about its chin point (18 head units below centre): offset so the tilted head lands on hc
    t, k = math.radians(160), 18 * 0.66
    loose = F.gender == "woman"
    if loose:   # long hair hangs from the crown to the ground; the hair round the face takes its gradient, so all is one shape
        F.prop(hanging_hair(hc, F), [(hc[0] + 9, 121)])

    def hairline(a, pl):
        fill = a.doc.ref("hang-hair")
        a.add("back", a.path(F._fullbody_back_hair("long", 0), fill, head=True))
        return a.path(C.HAIR_PATHS["cap_part"], fill, head=True)
    F.place_head(hc[0] - k * math.sin(t), hc[1] - k + k * math.cos(t), tilt=160, mouth="smile", s=0.66, hide_hair=loose, extra=hairline if loose else None)
    # arms straight down past the head to the ground, hands planted wide
    for sx in (-1, 1):
        a = Rc([(64 + sx * 9.8, 87.6, 5.6), (64 + sx * 20, 103, 5.1), (64 + sx * 27, 119, 4.7)])
        F.seg("shirt", chain(a, cast=True, sheen=True))
        F.seg("skin", hand_part(R((64 + sx * 27.5, 120)), 4.7))


def pose_wrestle(F, second_gender=None):
    """1f93c: two wrestlers in singlets lean into each other until their foreheads meet, each with one hand behind the other's shoulder
    and one on the arm, feet wide and braced far back, so the pair forms an arch."""
    F.mat("shirt", ramp_pal("blue"))
    F.mat("shirt2", ramp_pal("red"))
    grips = []
    for side in (0, 1):
        sg = 1 if side == 0 else -1
        X = (lambda x: x) if side == 0 else (lambda x: 128 - x)
        sf, sk = ("shirt", "skin") if side == 0 else ("shirt2", "skin2")
        P = lambda *pts, X=X: [(X(x), y, r) for x, y, r in pts]
        hip, neck, head = (X(28), 82), (X(42.5), 58), (X(47.2), 40.5)
        for tag, knee, foot in (("back", (17, 97), (7, 112)), ("front", (39.5, 95.5), (33, 112.6))):
            F.seg(sk, chain(P((29, 85, 7.4), (*knee, 6.4), (*foot, 5.4)), cast=True))
            F.seg("shoe", shoe((X(foot[0]), foot[1]), sg, ln=8))
            F.seg(sf, chain(P((29, 85, 8.6), (29 + (knee[0] - 29) * 0.55, 85 + (knee[1] - 85) * 0.55, 7.8)), cast=True, sheen=False))
        F.seg(sk, neck_part(neck, head))
        F.seg(sf, as_body(ell(hip[0], hip[1] + 1.6, 10.6, 9.0, 0, cast=False)), torso_chain(hip, neck, (12.4, 12.4, 11.4), hem=False))
        F.place_head(head[0], head[1], tilt=sg * 13, look=sg * 0.7, mouth="grit", brows="angry", hair=("dark" if side == 0 else "chestnut"), no_ear=sg,
                     style=(F.style if F.gender != "person" else ("short" if side == 0 else "bob")), s=0.72, second=(side == 1))
        grips.append((sk, P))
    # the left wrestler's arm goes over the right one's shoulder, the right one's grips it from below
    for sk, P in grips[::-1]:
        low = sk == "skin2"
        hx, hy = (77, 75) if low else (79, 62.4)
        F.seg(sk, chain(P((42, 61, 6.0), (57, 78, 5.3) if low else (59, 70.6, 5.3), (hx, hy, 4.8)), cast=True))
        F.seg(sk, *[chain(P((hx + 1, hy + k * 3.5, 2.5), (hx + 6.6, hy + k * 3.5 - 0.8, 2.3)), cast=True) for k in (-1, 0, 1)])


def pose_waterpolo(F):
    """1f93d: chest out of the water, one hand on the surface and the other holding up a big blue and white ball by its fingertips."""
    neck, head = (56, 66), (55, 45)
    back, front = patch_of_sea(93, "wat")
    F.prop(back, [(2.4, 93), (125.6, 93), (64, 104)])
    F.prop(splash("wake", 88, 92, ((-5, -11, 2.4), (4, -16, 3.0), (12, -8, 2.2))), [(94, 74), (102, 82)])
    F.prop(polo_ball((94, 21), 14.5), [(94, 9), (106, 21)])
    # body, arm and hand are one run in front of the ball: the fingers come out of the palm and the palm out of the wrist
    F.seg("skin", neck_part(neck, head, r=6.0),
          *[chain(smooth([(92.6 + a, 36, 3.4), (92.6 + b, y1, 3.0), (92.6 + c, y2, 2.6)]), cast=True, sheen=False)
            for a, b, c, y1, y2 in ((-2.6, -9, -13, 32, 27.2), (-2.4, -5.0, -6.6, 28.6, 22.8), (0.6, 1.2, 1.4, 27.6, 21.2), (3.4, 7.2, 9.4, 29.4, 24.2))],
          chain(smooth([(44, 72, 7.0), (28, 78, 6.2), (15, 89, 5.6)], 8), cast=False, sheen=False),
          chain(smooth([(67, 72, 7.2), (84, 65, 6.6), (91, 44, 5.6), (92.4, 36.4, 6.6)], 8), cast=False, sheen=False),
          as_body(chain([(56, 72, 14.6), (56, 82, 14.4), (56, 88, 11.6)], cast=False, sheen=False)))
    F.place_head(*head, tilt=6, mouth="grin", look=-0.4, hat=beanie("blue", pom=False, ear_guards=True), s=0.92, hide_hair=F.gender == "man")
    F.prop(front, [])


def polo_ball(c, r):
    """White ball with two broad blue bands that curve with its surface; blue enough to hold on white."""
    def fn(doc, pl):
        x, y = pl(*c)
        q = pl.r(r)
        d = f"M {f(x - q)} {f(y)} A {f(q)} {f(q)} 0 1 0 {f(x + q)} {f(y)} A {f(q)} {f(q)} 0 1 0 {f(x - q)} {f(y)} Z"
        o = solid(doc, "wball", d, (x - q, y - q, x + q, y + q), "white", shadow=False, shine=False, bounce=False)
        at = lambda u, v: f"{f(x + q * u)} {f(y + q * v)}"
        band = f"M {at(-1.1, -0.42)} Q {at(-0.1, -0.86)} {at(0.95, -0.8)} M {at(-1.1, 0.24)} Q {at(0.1, 0.0)} {at(1.1, -0.2)} M {at(-0.9, 0.86)} Q {at(0.2, 0.74)} {at(1.1, 0.42)}"
        o.append(f'<g clip-path="{doc.ref("clip-wball")}"><path d="{band}" fill="none" stroke="#2B62F0" stroke-width="{f(q * 0.33)}" />'
                 f'<path d="{d}" fill="none" stroke="#7E88B5" stroke-opacity="0.55" stroke-width="{f(q * 0.12)}" /></g>')
        return o
    return fn


def pose_handball(F):
    """1f93e: a jump throw. Both feet are off the ground, the front knee is drawn up and the other leg trails; the throwing arm is cocked
    behind the head with a red ball."""
    F.mat("shirt", ramp_pal("green"))
    F.mat("pants", ramp_pal("slate"))
    hip, neck = (64, 74), (57, 47)
    head = (53, 27.5)
    far = chain([(66, 77, 8.0), (79, 93, 7.0), (93, 105, 5.8)], cast=True)
    near = chain([(61, 77, 8.2), (41, 75, 7.2), (49, 91, 6.0)], cast=True)
    F.seg("shirt", chain([(56, 49, 5.8), (40, 51, 5.3), (25, 44, 4.9)], cast=True))
    F.seg("skin", hand_part((25, 44), 4.7))
    F.seg("pants", far)
    soled(F, "sole1", shoe_at((93.5, 105), (101.5, 113)))
    F.seg("pants", ell(hip[0], hip[1] + 3, 11.6, 9, 0, cast=True), near)
    F.prop(part_marks("stripe", near, [([(41, 75), (49, 91)], 2.0, "#82759E", 0.9)]))
    soled(F, "sole2", shoe_at((48.6, 91), (39.6, 98.4)))
    F.seg("skin", neck_part(neck, head))
    F.seg("shirt", torso_chain(hip, neck))
    F.prop(ball_prop("hball", (99, 27), 11.4, "red", kind="hand"), [(90, 18), (108, 18), (108, 36)])
    F.seg("shirt", chain([(61, 49, 5.9), (81, 55, 5.5), (91, 43, 5.0)], cast=True))
    F.seg("skin", hand_part((91, 43), 4.8))
    F.place_head(head[0], head[1], tilt=-8, look=-1.0, mouth="grin")


def shoe_at(ankle, toe, r=5.2):
    """A shoe pointing from the ankle to the toe, for a foot in the air."""
    c = chain([(ankle[0] + 0.4, ankle[1] + 2.0, r), (*toe, r - 1.1)], cast=True, sheen=False)
    c.tube = False
    return c


def pose_juggle(F):
    """1f939: three big plain balls in an arc over the raised hands."""
    F.mat("shirt", ramp_pal("purple"))
    F.mat("pants", ramp_pal("slate"))
    hip, neck, head = (64, 88), (64, 63), (64, 44)
    la, lp = leg_chain((hip[0] - 5.6, hip[1] + 3), -3, -1, r=(7.2, 6.6, 6.0), th=15, sh=13)
    ra, rp = leg_chain((hip[0] + 5.6, hip[1] + 3), 3, 1, r=(7.2, 6.6, 6.0), th=15, sh=13)
    F.seg("pants", pelvis_front(hip, r=7.2), la, ra)
    F.seg("shoe", shoe(lp[2], -1, ln=5), shoe(rp[2], 1, ln=5))
    stand_body(F, hip=hip, neck=neck, head=head, r=(14.0, 13.0, 12.2))
    F.place_head(head[0], head[1], mouth="grin", tilt=2, look=0.0, s=0.76)
    sl, sr = shoulders(neck)
    F.seg("shirt", chain([(sl[0], sl[1], 5.6), (36, 78, 5.1), (27, 64, 4.8)], cast=True), chain([(sr[0], sr[1], 5.6), (92, 78, 5.1), (101, 64, 4.8)], cast=True))
    F.seg("skin", hand_part((26, 62.4), 4.9), hand_part((102, 62.4), 4.9))
    for i, (c, ramp) in enumerate((((21, 36), "red"), ((64, 6), "gold"), ((107, 36), "blue"))):
        F.prop(prop_circle(f"jb{i}", c, 11.4, ramp, shine=False), [(c[0] - 9, c[1] - 9), (c[0] + 9, c[1] + 9)])


def pose_fence(F):
    white_suit = custom_pal([(0, "#FAF9FF"), (35, "#DCE2F6"), (75, "#B0BCE2"), (100, "#8594C8")], "#9CA8FF", "#6E7CB2")
    F.mat("shirt", white_suit)
    F.mat("pants", white_suit)
    hip = (76, 74)
    # lunge: front leg bent, back leg straight
    fl, flp = leg_chain((hip[0] - 3, hip[1] + 3), -70, 4)
    bl, blp = leg_chain((hip[0] + 3, hip[1] + 3), 48, 50)
    F.seg("pants", bl)
    cuff = lambda k, a: [(k[0] + (a[0] - k[0]) * 0.3 + sx * 9, k[1] + (a[1] - k[1]) * 0.3 - sx * 9 * (a[0] - k[0]) / (a[1] - k[1])) for sx in (-1, 0, 1)]
    F.prop(part_marks("cuff1", bl, [(cuff(blp[1], blp[2]), 1.4, "#7C8BC2", 0.7)]))
    back = shoe(blp[2], 0)   # the rear foot stands square to the lunge, toes to the viewer
    soled(F, "sole1", back)
    neck = (hip[0] - 3, hip[1] - 28)
    head = (neck[0] - 2, neck[1] - 20.5)
    F.seg("skin", neck_part(neck, head))
    ba, bap = arm_chain((neck[0] + 4, neck[1] + R.SHOULDER), 118, 158)
    F.seg("shirt", ba)
    F.seg("skin", hand_part(bap[2], 4.4))
    F.seg("pants", ell(hip[0], hip[1] + 3, 11.6, 9, 0, cast=True), fl)
    F.prop(part_marks("cuff2", fl, [(cuff(flp[1], flp[2]), 1.4, "#7C8BC2", 0.7)]))
    front = shoe(flp[2], -1)
    soled(F, "sole2", front)
    torso = torso_chain(hip, neck)
    F.seg("shirt", torso)
    F.prop(part_marks("zip", torso, [([(neck[0] + 3, neck[1] - 4), (neck[0] + 5, neck[1] + 14), (hip[0] + 4, hip[1] + 16)], 1.3, "#7C8BC2", 0.6)]))
    ar, ap = arm_chain((neck[0] - 2, neck[1] + R.SHOULDER), -76, -96)
    foil_stops = [(0, "#C5CCE6"), (30, "#8D9AC6"), (100, "#67759F")]
    F.mat("glove", custom_pal([(0, "#FFFFFF"), (40, "#EDF0FA"), (80, "#C5CCE6"), (100, "#A7B2DB")], "#9CA8FF", "#6E7CB2"))
    hx, hy = ap[2][0] - 9.5, ap[2][1] - 0.8   # the front of the gloved fist
    blade = [(hx, hy - 1.8), (-9, hy + 0.2), (-14.4, hy + 1.7), (-14.4, hy + 2.3), (-9, hy + 3.2), (hx, hy + 1.8)]
    F.seg("shirt", ar)
    F.seg("glove", hand_part(ap[2], 4.8))
    F.prop(prop_solid("sword", blade, None, shine=True, stops=foil_stops, bounce=False, crown=False), [(-13, hy + 1.6)])
    # bell guard in front of the fist: a shallow cup seen from the side, its hollow toward the hand
    guard = [(hx + 1.6, hy - 7.6), (hx - 1.4, hy - 6.6), (hx - 4.2, hy - 3.6), (hx - 5.2, hy), (hx - 4.2, hy + 3.6), (hx - 1.4, hy + 6.6), (hx + 1.6, hy + 7.6),
             (hx + 1.0, hy + 3.6), (hx + 0.7, hy), (hx + 1.0, hy - 3.6)]
    F.prop(prop_solid("guard", guard, None, smooth=True, tension=0.8, shine=True, stops=[(0, "#E9EBF6"), (30, "#9CAAD0"), (70, "#6674A3"), (100, "#424D78")], bounce=False), [])

    def mask(a, pl):
        a.hide_ears = True   # they showed as orange chips beside the rim
        shell = ("M -20.4 -5 C -20.4 -20 -12 -27.5 0 -27.5 C 12 -27.5 20.4 -20 20.4 -5 C 20.4 9 12 21 0 22 C -12 21 -20.4 9 -20.4 -5 Z")
        bib = "M -13 15 C -6 21 6 21 13 15 L 15 27 C 6 33 -6 33 -15 27 Z"
        o = solid(a.doc, "bib", a.h(bib), (*a.hp(-15, 15), *a.hp(15, 32)), None, stops=[(0, "#FAF9FF"), (45, "#DCE2F6"), (100, "#8594C8")],
                  bounce_c="#9CA8FF", shadow_c="#6E7CB2", shadow=False)
        o += solid(a.doc, "fmask", a.h(shell), (*a.hp(-19, -27), *a.hp(19, 22)), None,
                   stops=[(0, "#B6C0E4"), (45, "#7380B2"), (100, "#3F4972")], bounce_c="#8A98CC", shadow_c="#3F4972", shadow=False)
        cl = a.doc.clip(f"clip-mesh-{a.u}", f'<path d="{a.h(shell)}" />')
        mesh = " ".join(f"M {x} -28 L {x} 23" for x in (-13.5, -7, -0.5, 6, 12.5)) + " " + " ".join(f"M -20 {y} L 20 {y}" for y in (-19, -12.5, -6, 0.5, 7, 13.5))
        o.append(f'<g clip-path="{cl}"><path d="{a.h(mesh)}" fill="none" stroke="#2E3560" stroke-opacity="0.55" stroke-width="{f(1.0 * a.s)}" /></g>')
        o.append(f'<path d="{a.h(shell)}" fill="none" stroke="#DCE2F6" stroke-width="{f(2.2 * a.s)}" />')
        return "".join(o)
    mask.covers_hair = True
    mask.covers_eyes = True
    F.place_head(head[0], head[1], tilt=-4, look=-1.0, hat=mask, hide_hair=True)


def horse_parts(F):
    F.mat("horse", ramp_pal("brown"))
    F.mat("mane", ramp_pal("slate"))
    F.mat("hoof", ramp_pal("slate"))
    tail = as_body(chain(smooth([(100, 66, 5.0), (112, 63, 6.4), (119, 72, 5.4), (120, 86, 2.4)]), cast=True, sheen=False))
    F.seg("mane", tail)

    def leg(*pts, r=(8.4, 5.0, 3.4)):
        return chain([(x, y, q) for (x, y), q in zip(pts, r)], cast=True, sheen=False)

    def hoof(x, y, ang):
        return ell(x, y, 5.0, 3.4, ang)
    # far pair first, then body and neck, then the near pair
    F.seg("horse", leg((92, 78), (103, 92), (116, 93)), leg((50, 80), (42, 95), (49, 105)))
    F.seg("hoof", hoof(117.5, 93.5, 20), hoof(51.5, 107, 40))
    body = blob([(42, 70), (50, 62), (62, 63), (78, 62), (94, 60), (105, 67), (105, 79), (96, 87), (80, 85), (64, 87), (50, 86), (41, 80)],
                cast=True, tension=0.9)
    neck = blob([(56, 66), (48, 56), (40, 44), (32, 36), (24, 33), (20, 40), (28, 48), (33, 62), (38, 76), (50, 80)], cast=True, tension=0.85)
    head = blob([(27, 31), (33, 34), (33, 43), (26, 49), (18, 58), (11, 60), (8, 55), (12, 47), (18, 36)], cast=True, tension=0.8)
    ears = [chain([(29, 34, 3.6), (30, 25.5, 2.0)], cast=True, sheen=False), chain([(24, 34, 3.2), (22.5, 26.5, 1.8)], cast=False, sheen=False)]
    F.seg("horse", body, neck, *ears, head)
    mane = as_body(chain(smooth([(29, 31, 3.4), (39, 36, 4.4), (47, 47, 4.4), (54, 58, 3.4)]), cast=False, sheen=False))
    F.seg("mane", mane)
    F.seg("horse", leg((97, 76), (100, 95), (114, 106), r=(9.6, 5.4, 3.6)), leg((48, 77), (32, 90), (17, 90), r=(8.6, 5.0, 3.4)))
    F.seg("hoof", hoof(116, 107.5, 35), hoof(14.5, 90.5, 0))

    def details(doc, pl):
        out = []
        pad = [pl(*p) for p in ((62, 61), (86, 60), (84, 75), (65, 76))]
        out += solid(doc, "spad", cr_d(pad, True, 0.4), (min(p[0] for p in pad), min(p[1] for p in pad), max(p[0] for p in pad), max(p[1] for p in pad)),
                     None, stops=[(0, "#FAF9FF"), (40, "#DCE2F6"), (100, "#9CA9D6")], bounce_c="#9CA8FF", shadow_c="#6E7CB2", shadow=False, bounce=False)
        out += marks("spad", [([*((x, y - 0.4) for x, y in ((63, 60), (65.6, 76), (84, 75), (86, 60)))], 2.6, "#C9164B", 0.75)])(doc, pl)
        out += part_marks("girth", body, [([(68, 74), (67.4, 90)], 3.4, "#3B1A2E", 0.85)])(doc, pl)
        out += part_marks("tail", tail, [([(103, 64), (112, 63), (118.6, 72), (119.6, 84)], 1.2, "#82759E", 0.8)])(doc, pl)
        out += part_marks("mane", mane, [([(31, 31), (39.6, 36), (47.6, 47), (53, 56)], 1.2, "#82759E", 0.8)])(doc, pl)
        out += prop_line("br1", [(11, 51), (17, 57)], 1.6, "#3B1A2E")(doc, pl)
        out += prop_line("br2", [(14, 53), (27, 36)], 1.6, "#3B1A2E")(doc, pl)
        ec = pl(23.5, 40)
        out.append(f'<ellipse cx="{f(ec[0])}" cy="{f(ec[1])}" rx="{f(pl.r(2.2))}" ry="{f(pl.r(2.6))}" fill="#26111F" />')
        out.append(f'<circle cx="{f(ec[0] - pl.r(0.7))}" cy="{f(ec[1] - pl.r(0.8))}" r="{f(pl.r(0.8))}" fill="#FFFFFF" fill-opacity="0.9" />')
        nc = pl(11.4, 55)
        out.append(f'<ellipse cx="{f(nc[0])}" cy="{f(nc[1])}" rx="{f(pl.r(1.4))}" ry="{f(pl.r(1.1))}" fill="#3B1A2E" fill-opacity="0.75" />')
        return out
    F.prop(details, [(6, 22), (123, 112)])


def pose_horse(F):
    F.mat("shirt", dict(ramp_pal("red"), cast=("#401A54", "#34164A")))  # plum: a red shadow stained the white breeches pink
    F.mat("pants", custom_pal([(0, "#FAF9FF"), (35, "#DCE2F6"), (75, "#B0BCE2"), (100, "#8695C9")], "#9CA8FF", "#6E7CB2"))
    horse_parts(F)
    hip, neck, head = (84, 49), (66, 39), (57, 25)
    reins = (47, 52)
    F.prop(prop_line("reins", [(13, 56), (30, 58), reins], 1.6, "#3B1A2E", smooth=True), [])
    F.seg("pants", ell(hip[0] - 2, hip[1] + 1, 8, 7.6, 0, cast=True), chain([(82, 51, 7.4), (68, 61, 5.8), (76, 71, 4.6)], cast=True, sheen=True))
    boot = chain([(76.5, 72, 4.6), (69, 74.5, 3.8)], cast=True, sheen=False)
    F.seg("shoe", boot)
    F.prop(prop_line("stirrup", [(72, 69.2), (72.9, 77.6)], 1.5, "#B4C0DE"), [])
    F.prop(prop_line("tread", [(69.6, 79), (76.4, 77.2)], 1.8, "#B4C0DE"), [])
    F.seg("skin", neck_part(neck, head))
    F.seg("shirt", torso_chain(hip, neck, (10.6, 10.2, 9.6)))
    F.seg("skin", hand_part(reins, 4.2))
    F.seg("shirt", chain([(67, 40.5, 5.8), (62.4, 54, 4.8), (50, 52.5, 4.2)], cast=True, sheen=True))
    F.place_head(head[0], head[1], tilt=-16, look=-1.0, hat=helmet("red"), hide_hair=True, s=0.72)


SPORTS = {
    "1f93a": pose_fence, "1f3c7": pose_horse, "26f7": pose_ski, "1f3c2": pose_snowboard, "1f3cc": pose_golf, "1f3c4": pose_surf,
    "1f6a3": pose_row, "1f3ca": pose_swim, "26f9": pose_dribble, "1f3cb": pose_weights, "1f6b4": pose_bike,
    "1f6b5": lambda F: pose_bike(F, mtb=True), "1f938": pose_cartwheel, "1f93c": pose_wrestle, "1f93d": pose_waterpolo,
    "1f93e": pose_handball, "1f939": pose_juggle,
}


# ------------------------------------------------------------------ driver entry used by gen_lane_B
from kit_lane_B import CP_TONE as _CP_TONE

ASSIST = {"1f9af": ("cane", None), "1f9bc": ("wheel", True), "1f9bd": ("wheel", False)}


def _title(name, stem):
    from gen_lane_B import pretty, cp_label
    return f"{pretty(name)} ({cp_label(stem)}) — Sillymoji v0.1.0"


# what each figure wears, holds or rides, for the <desc> (spec 12.4)
WHAT = {
    "1f486": "with closed eyes, two hands in white cuffs lying flat on the hair from above",
    "1f926": "with one palm over half the face and the fingertips on the hair",
    "1f647": "bowing to the floor, the crown of the head forward and both flat hands meeting in front",
    "1f487": "under a salon cape with a neckband and soft folds, open scissors snipping the side of the hair",
    "1f9bd": "in a manual wheelchair with a spoked wheel, a push handle, a footplate and a front caster under the seat",
    "1f9bc": "in a power wheelchair with a seat cushion, a joystick, a battery base, a ringed drive wheel and a front caster",
    "1f3c3": "sprinting in shoes with pale soles",
    "1fa70": "balancing on one pointe in a pleated tutu",
    "1f57a": "dancing with one arm up and one hand on the hip",
    "1f9af": "feeling the way ahead with a long white cane that has a red section near the tip",
    "1f483": "dancing in a pink top and a pleated red skirt",
    "1f574": "floating at a slight tilt in a violet-grey suit with lapels, a red tie and a banded fedora, white socks and dark shoes, toes hanging above a small lavender shadow",
    "1f46f": "dancing beside a partner, both in bunny ears on pink headbands",
    "1f430": "dancing beside a partner, both in bunny ears on pink headbands",
    "1f9d6": "wrapped in a towel behind a bank of steam",
    "1f9d7": "on a narrow faceted rock wall, one arm stretched up and one knee drawn up, hands and feet on coloured holds",
    "1f93a": "in a mesh mask, a white seamed jacket and a white glove, lunging with a foil that has a bell guard",
    "1f3c7": "in a seamed red helmet, riding a galloping horse with a saddle cloth, girth and stirrup",
    "26f7": "in a ribbed hat and goggles, on banded blue skis with two poles, going down snow",
    "1f3c2": "in a ribbed hat and goggles, strapped to a banded violet snowboard, going down snow",
    "1f3cc": "in a cap, putting a dimpled ball on striped turf",
    "1f3c4": "barefoot on an orange surfboard with a stringer line and pale nose bands, in front of a curling wave",
    "1f6a3": "rowing a planked wooden boat with an orange oar",
    "26f9": "in striped trousers, bouncing a basketball",
    "1f3ca": "in a red cap and goggles, swimming front crawl with one arm raised, in a flat patch of open water",
    "1f93c": "in a singlet, leaning forehead to forehead against a second wrestler, both gripping shoulder and arm",
    "1faef": "in a singlet, leaning forehead to forehead against a second wrestler, both gripping shoulder and arm",
    "1f3cb": "with clenched teeth, lifting a barbell with stacked plates",
    "1f6b4": "in a red helmet, on a bicycle with spoked wheels",
    "1f6b5": "in an orange helmet, on a bicycle with spoked wheels and treaded tyres, in front of two mountain peaks",
    "1f93d": "chest-deep in a flat patch of water, in a blue cap with ear guards, holding up a blue and white ball on the fingertips",
    "1f93e": "in striped trousers, jumping with one knee drawn up and a red ball cocked behind the head",
    "1f939": "juggling three big balls in red, gold and blue",
}


# only this gender is drawn differently from the entry above
WHAT_GENDERED = {
    ("1f9d6", "man"): "wrapped in a blue towel, with a small folded one on the head, behind a bank of steam",
    ("1f938", "woman"): "turning a cartwheel, both hands on the ground, the legs spread in the air and long hair hanging down",
}


# faces that are not "glossy plum eyes with small highlights, thin smile"
GRIN = "glossy plum eyes with small highlights, open smile with teeth"
FACE = {
    **dict.fromkeys(("1f46b", "1f46c", "1f46d", "1f91d"), "glossy plum eyes with small highlights, a different smile on each"),
    "1f64d": "glossy plum eyes with small highlights, worried brows, frown", "1f64e": "glossy plum eyes with small highlights, heavy angry brows, deep frown",
    "1f645": "glossy plum eyes with small highlights, flat mouth", "1f647": "closed eyes, flat mouth, both low on the bowed head", "1f926": "one closed eye, frown",
    "1f574": "glossy plum eyes with small highlights, flat mouth", "1f486": "closed eyes, thin smile",
    "1f93a": "covered by the mask", "26f7": "eyes behind goggles, thin smile", "1f3ca": "eyes behind goggles, thin smile",
    "1f3c2": "eyes behind goggles, open smile with teeth", "1f3cb": "glossy plum eyes with small highlights, angry brows, clenched teeth",
    **dict.fromkeys(("1f64b", "1f3c4", "1f6a3", "26f9", "1f93d", "1f93e", "1f939"), GRIN),
    **dict.fromkeys(("1f93c", "1faef"), "glossy plum eyes with small highlights, angry brows, clenched teeth"),
}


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
        fn_pair = lambda F, pg=pair_g: pose_pair(F, pg)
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
    what = WHAT_GENDERED.get((base, gender)) or next((WHAT[k] for k in toks if k in WHAT), None)
    face = next((FACE[k] for k in toks if k in FACE), "glossy plum eyes with small highlights, thin smile")
    desc = (f"Lineless Sillymoji {name.lower()} emoji: {'a waist-up figure' if fn in WAIST_UP else 'a compact full-body figure'}{f' {what},' if what else ''} with a vertical-oval Tier-4 head ({face}), "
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
