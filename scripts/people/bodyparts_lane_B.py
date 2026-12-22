"""Lane B body parts (flexed biceps, limbs, ears, nose, organs, eyes, mouth ...)."""
import math
from kit_lane_B import *
from hands import Group, Pose, build_pose, motion_lines, compose, chain, blob, ell, FW, ext, smooth


def soft_lines(polys, color, op, width, blur=0.9, closed=False):
    def fn(d, pl, tones):
        S = [pl_ for pl_ in polys]
        out = []
        paths = []
        for ln in polys:
            W = [pl(*p) for p in ln]
            paths.append(poly_d(W) if len(W) == 2 else cr_d(W, closed=False))
        body = "".join(f'<path d="{p}" />' for p in paths)
        return [f'<g fill="none" stroke="{color}" stroke-opacity="{op}" stroke-width="{f(pl.r(width))}" stroke-linecap="round" stroke-linejoin="round" filter="{d.filt(blur)}">{body}</g>']
    return fn


def lines_tone(polys, key, op, width, blur=0.9, slot=0):
    def fn(d, pl, tones):
        return soft_lines(polys, SKIN[tones[slot]][key], op, width, blur)(d, pl, tones)
    return fn


# ------------------------------------------------------------------ skin limbs
def arm_parts():
    parts = [chain([(46, 30, 17), (18, 30, 19), (-12, 26, 18)], cast=True, sheen=True),
             chain([(-22, 24, 15.5), (-24, -14, 14), (-20, -32, 13.5)], cast=True, sheen=True),
             ell(-20, 28, 17, 16, 0, cast=True),
             ell(12, 6, 22, 17, -10, cast=True),
             ell(-19, -43, 18.5, 16.5, 0, cast=True)]
    seams = [[(-28, -52), (-28, -52)]]
    return parts


def biceps_parts():
    """Flexed arm (facing left) as ONE continuous contour: shoulder at right, upper arm with a peaked bicep on top, a soft
    notch at the inner elbow, forearm rising smoothly into the wrist (spec 15.3: unified silhouette, no stacked ellipses)."""
    return [blob([(-33, -34), (-36, -4), (-38, 22), (-34, 42), (-20, 53), (2, 55), (26, 55), (46, 52), (58, 42), (59, 24),
                  (50, 8), (34, -6), (16, -16), (0, -14), (-6, -4), (-8, 6), (-8, -10), (-9, -34)], name="palm")]


def pose_biceps():
    import hands as _H
    gs = [Group(biceps_parts(), [], tag="arm", shadow=False, share="fist")]  # arm + fist heel/pad: one gradient, no wrist seam
    # fist on top of the forearm: side-on fist with softened wrist join (no hard horizontal dark contact shadow shelf)
    pl = Place(-19, -62, -6, False, 0.66)
    for g in _H.side_fist_groups("fold"):
        skin_kw = dict(g.skin)
        sh = g.shadow
        if g.tag == "heel":
            sh = False
        elif g.tag == "thumb":
            skin_kw["shadow_k"] = 0.28
        elif g.tag == "pinky":
            skin_kw["shadow_k"] = 0.45
        on = tuple("f" + t for t in g.shadow_on) if g.shadow_on else None
        gs.append(Group([xf_part(p, pl) for p in g.parts], [], 0, "f" + g.tag, shadow=sh, share=g.share, shadow_on=on, **skin_kw))
    over = compose(lines_tone([[(0, -6), (14, -11), (28, -6)]], "crown", 0.55, 3.4, 1.2),
                   lines_tone([[(-8, 12), (-3, 22)]], "rim", 0.4, 3.0, 1.0))
    return Pose(gs, over=over)


def pose_mech_arm():
    """Mechanical arm (1f9be): unified flexed-arm + mechanical fist silhouette matching 1f4aa (no floating bicep disc,
    no golf-ball fist, no dark scratch seams), with sleek metallic panel bands and a glowing cyan elbow joint."""
    import hands as _H
    gs = [Group(biceps_parts(), [], tag="arm", shadow=False, share="fist")]
    pl = Place(-19, -62, -6, False, 0.66)
    for g in _H.side_fist_groups("fold"):
        skin_kw = dict(g.skin)
        sh = False if g.tag == "heel" else g.shadow
        if g.tag == "thumb":
            skin_kw["shadow_k"] = 0.28
        elif g.tag == "pinky":
            skin_kw["shadow_k"] = 0.45
        on = tuple("f" + t for t in g.shadow_on) if g.shadow_on else None
        gs.append(Group([xf_part(p, pl) for p in g.parts], [], 0, "f" + g.tag, shadow=sh, share=g.share, shadow_on=on, **skin_kw))

    def over(d, pl_, tones):
        out = []
        # Subtle recessed metallic panel lines (soft slate + specular highlight)
        for seg in ([(-34, -14), (-11, -14)], [(12, -8), (12, 46)], [(34, 4), (34, 46)]):
            W = [pl_(*p) for p in seg]
            out.append(f'<path d="{poly_d(W)}" fill="none" stroke="#5C678F" stroke-opacity="0.34" stroke-width="{f(pl_.r(2.0))}" stroke-linecap="round" />')
            W2 = [(p[0] + 1.1, p[1] + 1.1) for p in W]
            out.append(f'<path d="{poly_d(W2)}" fill="none" stroke="#FFFFFF" stroke-opacity="0.48" stroke-width="{f(pl_.r(1.2))}" stroke-linecap="round" />')
        # Glowing cyan elbow joint
        c = pl_(-20, 32)
        ring = d.rad("elbow-ring", 'cx="40%" cy="35%" r="70%"', RAMPS["slate"])
        g = d.rad("led", 'cx="40%" cy="35%" r="55%"', [(0, "#FFFFFF", 1), (35, "#C4FFFF", 1), (70, "#29D4E8", 0.95), (100, "#178CE0", 0.85)])
        out.append(f'<circle cx="{f(c[0])}" cy="{f(c[1])}" r="{f(pl_.r(9.5))}" fill="{ring}" />')
        out.append(f'<circle cx="{f(c[0])}" cy="{f(c[1])}" r="{f(pl_.r(6.2))}" fill="{g}" />')
        return out
    return Pose(gs, over=over)


def leg_parts(cast=False):
    """Bent leg (knee to the upper left, foot pointing left) in one shared gradient: a smooth thigh-knee-calf-ankle chain
    running into a real foot with a heel, an arched instep and a rounded toe end."""
    limb = chain(smooth([(36, -40, 18.0), (18, -20, 15.6), (6, -4, 13.6), (9, 14, 12.6), (12, 30, 9.8), (11, 44, 8.8)], 5), cast=cast, sheen=False)
    foot = blob([(3, 36), (-4, 43), (-15, 47.5), (-29, 50), (-38, 53), (-41, 58.5), (-36, 63), (-20, 63.5), (-8, 62), (4, 63.5),
                 (15, 63), (21, 57), (20.5, 48), (17, 38)])
    return [limb, foot]


def pose_leg():
    return Pose([Group(leg_parts(), [])])


def pose_mech_leg():
    def over(d, pl_, tones):
        out = []
        for seg in ([(-1, 16), (18, 13)], [(4, 34), (19.5, 32)], [(16, -34), (33, -18)]):
            W = [pl_(*p) for p in seg]
            out.append(f'<path d="{poly_d(W)}" fill="none" stroke="#5C678F" stroke-opacity="0.34" stroke-width="{f(pl_.r(2.0))}" stroke-linecap="round" />')
            W2 = [(p[0] + 1.0, p[1] + 1.0) for p in W]
            out.append(f'<path d="{poly_d(W2)}" fill="none" stroke="#FFFFFF" stroke-opacity="0.48" stroke-width="{f(pl_.r(1.2))}" stroke-linecap="round" />')
        c = pl_(9, -5)
        ring = d.rad("knee-ring", 'cx="40%" cy="35%" r="70%"', RAMPS["slate"])
        g = d.rad("knee-led", 'cx="40%" cy="35%" r="55%"', [(0, "#FFFFFF", 1), (35, "#C4FFFF", 1), (70, "#29D4E8", 0.95), (100, "#178CE0", 0.85)])
        out.append(f'<circle cx="{f(c[0])}" cy="{f(c[1])}" r="{f(pl_.r(8.5))}" fill="{ring}" />')
        out.append(f'<circle cx="{f(c[0])}" cy="{f(c[1])}" r="{f(pl_.r(5.2))}" fill="{g}" />')
        return out
    return Pose([Group(leg_parts(cast=False), [], 0, "m")], over=over)


def pose_foot():
    """Bare right foot seen from above, toes up: smooth sole-to-ball contour with five well-proportioned graduated toes
    growing cleanly from under the forefoot edge (every toe root >= 2px inside sole, no bunion bump or pinky-root pinch)."""
    sole = blob([(3, 56), (-9, 50), (-14, 34), (-16, 18), (-20, 2), (-22.0, -10), (-18, -19), (-5, -21), (8, -19), (20, -13),
                 (27.0, -3), (25.2, 11), (20.2, 27), (16, 42), (12, 52)], name="palm")
    parts = [sole]
    for x0, y0, x1, y1, r in (
        (-13.8, -10, -15.0, -34, 8.8),   # big toe
        (-1.0,  -13, -1.0,  -34, 6.0),   # 2nd toe
        (9.5,   -11, 10.0,  -30, 5.6),   # 3rd toe
        (17.6,  -7,  18.5,  -24, 5.1),   # 4th toe
        (22.2,  -1,  24.0,  -15, 4.6),   # pinky toe (root neatly inside sole, smooth transition into outer edge)
    ):
        parts.insert(0, ext(chain([(x0, y0, r * 0.94), (x1, y1, r)], cast=True, sheen=False)))
    return Pose([Group(parts, [])], rot=8)


def ear_outline():
    """Right ear seen from the side: rounded helix on top/back, narrowing to a soft lobe, a gentle tragus notch in front."""
    return [(2, -52), (20, -50), (33, -38), (38, -18), (36, 4), (29, 22), (20, 34), (15, 46), (6, 54), (-5, 53), (-12, 44),
            (-11, 30), (-6, 20), (-11, 10), (-14, -6), (-16, -26), (-12, -44)]


CONCHA = [(-2, -34), (12, -36), (22, -26), (25, -8), (21, 10), (12, 22), (2, 26), (-3, 16), (2, 6), (-4, -4), (-6, -18)]


def ear_over(d, pl, tones):
    """Inner ear: a recessed concha (soft darker bowl, lit from the upper left) inside a lighter helix rim; one soft
    antihelix ridge.  Drawn as filled shapes, not floating blurred strokes."""
    S = SKIN[tones[0]]
    W = [pl(*p) for p in CONCHA]
    cd = cr_d(W, True, 0.9)
    xs, ys = [p[0] for p in W], [p[1] for p in W]
    g = d.lin("concha", f'gradientUnits="userSpaceOnUse" x1="{f(min(xs))}" y1="{f(min(ys))}" x2="{f(max(xs))}" y2="{f(max(ys))}"',
              [(0, S["edge"], 0.62), (55, S["fall"], 0.5), (100, S["mid"], 0.18)])
    cl = d.clip("clip-concha", f'<path d="{cd}" />')
    ridge = cr_d([pl(4, -24), pl(15, -18), pl(17, -2), pl(10, 12)], False)
    canal = pl(4, 10)
    return [f'<path d="{cd}" fill="{g}" filter="{d.filt(0.6)}" />',
            f'<g clip-path="{cl}"><path d="{ridge}" fill="none" stroke="{S["crown"]}" stroke-opacity="0.55" stroke-width="{f(pl.r(5.5))}" stroke-linecap="round" filter="{d.filt(1.2)}" />'
            f'<ellipse cx="{f(canal[0])}" cy="{f(canal[1])}" rx="{f(pl.r(5))}" ry="{f(pl.r(7))}" fill="{S["edge"]}" fill-opacity="0.5" filter="{d.filt(1.4)}" /></g>']


def pose_ear(aid=False):
    parts = [blob(ear_outline(), cast=True)]
    over = ear_over
    under = None
    if aid:
        under = hearing_aid_under()
    return Pose([Group(parts, [])], over=over if not aid else compose(over, hearing_aid_over()), under=under,
                extra_bbox=[(50, -30), (50, 30)] if aid else None)


def hearing_aid_under():
    def fn(d, pl, tones):
        a, b = (36, -34), (40, 14)
        dd, bb = capsule_pair(pl, smooth([(33, -30, 7.0), (43, -12, 8.6), (42, 8, 8.2), (36, 24, 6.4)]))
        return solid(d, "aid", dd, bb, "teal", crown=True, shadow=False)
    return fn


def capsule_pair(pl, pts):
    """Union path of tapered capsules through (x,y,r) local points -> single path d + bbox."""
    W = [(pl(x, y), pl.r(r)) for x, y, r in pts]
    d = " ".join(tcap_d(c0, r0, c1, r1) for (c0, r0), (c1, r1) in zip(W, W[1:]))
    xs = [c[0] - r for c, r in W] + [c[0] + r for c, r in W]
    ys = [c[1] - r for c, r in W] + [c[1] + r for c, r in W]
    return d, (min(xs), min(ys), max(xs), max(ys))


def hearing_aid_over():
    def fn(d, pl, tones):
        pts = [pl(34, -30), pl(18, -34), pl(8, -18), pl(4, -2)]
        mold = pl(6, 2)
        g = d.rad("aid-lit", 'cx="35%" cy="30%" r="80%"', RAMPS["teal"])
        return [f'<path d="{cr_d(pts, closed=False)}" fill="none" stroke="#178CE0" stroke-opacity="0.85" stroke-width="{f(pl.r(2.6))}" stroke-linecap="round" />',
                f'<circle cx="{f(mold[0])}" cy="{f(mold[1])}" r="{f(pl.r(5.4))}" fill="{g}" />']
    return fn


def pose_nose():
    """Front-view nose as ONE soft wedge: a narrow bridge widening into a rounded tip and two flared wings, with the
    nostrils as soft shadows underneath (no separate shaft, ball tip or side balls)."""
    body = blob([(0, -52), (7, -48), (10, -32), (13, -14), (18, 2), (27, 12), (33, 24), (30, 35), (20, 40), (10, 38), (0, 41),
                 (-10, 38), (-20, 40), (-30, 35), (-33, 24), (-27, 12), (-18, 2), (-13, -14), (-10, -32), (-7, -48)], cast=True)

    def over(d, pl, tones):
        S = SKIN[tones[0]]
        o = []
        cl = d.clip("clip-nose", f'<path d="{cr_d([pl(*p) for p in body.pts], True)}" />')
        side = cr_d([pl(7, -40), pl(10, -20), pl(14, -2)], False)
        o.append(f'<path d="{side}" fill="none" stroke="{S["rim"]}" stroke-opacity="0.35" stroke-width="{f(pl.r(6))}" stroke-linecap="round" filter="{d.filt(2.0)}" />')
        for sg in (-1, 1):
            wing = cr_d([pl(sg * 15, 8), pl(sg * 21, 16), pl(sg * 22, 28)], False)
            o.append(f'<path d="{wing}" fill="none" stroke="{S["rim"]}" stroke-opacity="0.42" stroke-width="{f(pl.r(3.4))}" stroke-linecap="round" filter="{d.filt(1.3)}" />')
            c = pl(sg * 12, 34)
            o.append(f'<ellipse cx="{f(c[0])}" cy="{f(c[1])}" rx="{f(pl.r(6.4))}" ry="{f(pl.r(3.2))}" transform="rotate({f(sg * 14)} {f(c[0])} {f(c[1])})" fill="{INK}" fill-opacity="0.6" filter="{d.filt(1.1)}" />')
        h = pl(-4, 14)
        o.append(f'<ellipse cx="{f(h[0])}" cy="{f(h[1])}" rx="{f(pl.r(8))}" ry="{f(pl.r(6))}" fill="{S["crown"]}" fill-opacity="0.45" filter="{d.filt(1.6)}" />')
        return [f'<g clip-path="{cl}">' + "".join(o) + "</g>"]
    return Pose([Group([body], [])], over=over, box=(18, 10, 110, 118))


# ------------------------------------------------------------------ solid organs & objects (world 128 coords)
PINK_BRAIN = [(0, "#FFD9E8"), (35, "#FF8FB5"), (75, "#E8527F"), (100, "#A8325F")]
LUNG = [(0, "#FFD0C4"), (35, "#FF8A92"), (75, "#E04A70"), (100, "#A8294F")]
IVORY = [(0, "#FFFEF5"), (30, "#FFF3D6"), (62, "#F3DDB8"), (88, "#D9B98F"), (100, "#B98F70")]
TONGUE = [(0, "#FF8DA8"), (50, "#FF5480"), (100, "#D1285C")]
LIPS = [(0, "#FF9AA8"), (35, "#FF4D6A"), (75, "#D41F5C"), (100, "#8E1048")]


def bbox_pts(pts):
    xs, ys = [p[0] for p in pts], [p[1] for p in pts]
    return (min(xs), min(ys), max(xs), max(ys))


def clipped_lines(d, tag, shape_d, lines, color, op, width, blur=0.9):
    cl = d.clip(f"clip-{tag}", f'<path d="{shape_d}" />')
    body = "".join(f'<path d="{cr_d(l, closed=False)}" />' for l in lines)
    return f'<g clip-path="{cl}"><g fill="none" stroke="{color}" stroke-opacity="{op}" stroke-width="{width}" stroke-linecap="round" stroke-linejoin="round" filter="{d.filt(blur)}">{body}</g></g>'


def doc_brain(d):
    out = [(22, 66), (14, 52), (18, 38), (30, 30), (36, 20), (50, 14), (62, 16), (72, 10), (88, 14), (100, 24), (112, 34), (114, 50), (108, 62), (110, 74), (100, 82), (86, 84), (78, 94), (64, 96), (54, 88), (42, 90), (30, 86), (22, 76)]
    body = cr_d(out, True)
    bb = bbox_pts(out)
    els = solid(d, "brain", body, bb, None, stops=PINK_BRAIN, bounce_c="#FF6EA6", shadow_c="#9C1E63", shadow=False)
    stem = capsule_pair(Place(0, 0), [(70, 86, 8), (74, 108, 6.4)])
    cb = solid(d, "stem", stem[0], stem[1], None, stops=PINK_BRAIN, bounce_c="#FF6EA6", shadow_c="#9C1E63", crown=False, shadow=False)
    folds = [[(30, 52), (38, 42), (52, 44), (60, 36)], [(24, 66), (40, 62), (54, 54), (70, 56)], [(52, 24), (60, 32), (74, 28), (86, 36)],
             [(66, 18), (68, 42), (64, 62), (72, 74)], [(88, 46), (98, 40), (108, 46)], [(80, 62), (92, 58), (104, 64)],
             [(36, 76), (50, 72), (60, 78)], [(88, 24), (96, 32)]]
    ln = clipped_lines(d, "brain-fold", body, folds, "#A8325F", 0.5, 2.6, 0.5)
    lip = clipped_lines(d, "brain-lip", body, [[(x + 1.2, y + 1.2) for x, y in l] for l in folds], "#FFE0EC", 0.5, 1.2, 0.3)
    return cb + els + [ln, lip]


def doc_heart(d):
    body_pts = [(64, 114), (44, 98), (28, 74), (26, 50), (38, 38), (56, 40), (66, 34), (84, 36), (98, 52), (98, 76), (86, 98)]
    body = cr_d(body_pts, True)
    # vessels (behind the body): aorta (red), vena (blue), pulmonary (pink) — no floating exterior shadows (spec 12.8)
    ao = capsule_pair(Place(0, 0), [(64, 42, 9.5), (62, 26, 8.6), (76, 16, 8.2)])
    ve = capsule_pair(Place(0, 0), [(42, 46, 8.0), (36, 30, 7.4), (30, 18, 7.0)])
    pu = capsule_pair(Place(0, 0), [(84, 44, 7.0), (92, 32, 6.6), (102, 26, 6.2)])
    o = solid(d, "ao", ao[0], ao[1], "red", crown=False, shadow=False)
    o += solid(d, "ve", ve[0], ve[1], "blue", crown=False, shadow=False)
    o += solid(d, "pu", pu[0], pu[1], "pink", crown=False, shadow=False)
    o += solid(d, "body", body, bbox_pts(body_pts), "red", shadow=False)
    folds = [[(54, 46), (60, 70), (72, 96)], [(78, 44), (86, 64), (82, 86)], [(40, 58), (46, 76), (58, 96)]]
    o.append(clipped_lines(d, "heart-art", body, folds, "#FF78A8", 0.55, 3.4, 0.7))
    o.append(clipped_lines(d, "heart-art2", body, [[(x - 1.2, y - 1.2) for x, y in l] for l in folds[:1]], "#9C1143", 0.4, 1.6, 0.4))
    return o


def doc_lungs(d):
    def lobe(sx):
        pts = [(64 + sx * 6, 36), (64 + sx * 24, 34), (64 + sx * 42, 46), (64 + sx * 52, 70), (64 + sx * 50, 92), (64 + sx * 40, 104), (64 + sx * 20, 104), (64 + sx * 8, 92), (64 + sx * 6, 66)]
        return cr_d(pts, True), bbox_pts(pts)
    tr = capsule_pair(Place(0, 0), [(64, 12, 6.2), (64, 45, 6.2)])
    br = capsule_pair(Place(0, 0), [(64, 44, 5.2), (50, 56, 4.8), (42, 68, 4.2)])
    br2 = capsule_pair(Place(0, 0), [(64, 44, 5.2), (78, 56, 4.8), (86, 68, 4.2)])
    # Unified Y-shaped airway (trachea + both bronchi in one union path so there is zero overlapping cap seam at y=45)
    airway_d = f"{br[0]} {br2[0]} {tr[0]}"
    airway_bb = (37.8, 5.8, 90.2, 72.2)
    airway_stops = [(0, "#FFE0D6"), (38, "#FFAAA5"), (78, "#E36B78"), (100, "#B83B5E")]
    o = []
    lobe_paths = []
    for sx in (-1, 1):
        dd, bb = lobe(sx)
        lobe_paths.append(dd)
        o += solid(d, f"lung{sx}", dd, bb, None, stops=LUNG, bounce_c="#FF6EA6", shadow_c="#9C1143", shadow=False)
    # Clip airway contact shadow strictly onto the lung lobes (spec 12.8: internal shadows only)
    lmask = d.mask("lungs-mask", "".join(f'<path d="{lp}" fill="#FFFFFF" />' for lp in lobe_paths))
    o.append(f'<g mask="{lmask}"><path d="{airway_d}" transform="translate(1.0 1.8)" fill="#9C1143" fill-opacity="0.26" filter="{d.filt(1.4)}" /></g>')
    o += solid(d, "airway", airway_d, airway_bb, None, stops=airway_stops, bounce_c="#FF8DA8", shadow_c="#B83B5E", crown=False, bounce=False, shadow=False)
    # Subtle soft cartilage rings clipped inside the trachea for crisp light-mode definition
    tr_clip = d.clip("clip-tr-rings", f'<path d="{tr[0]}" />')
    rings = "".join(f'<path d="M 59 {y} Q 64 {y + 1.6} 69 {y}" />' for y in (18, 25, 32, 39))
    o.append(f'<g clip-path="{tr_clip}" fill="none" stroke="#B83B5E" stroke-opacity="0.28" stroke-width="1.5" stroke-linecap="round">{rings}</g>')
    return o


def doc_tooth(d):
    pts = [(28, 30), (40, 16), (54, 18), (64, 26), (74, 18), (88, 16), (100, 30), (102, 52), (94, 70), (90, 96), (84, 112), (74, 112), (68, 88), (64, 80), (60, 88), (54, 112), (44, 112), (38, 96), (34, 70), (26, 52)]
    dd = cr_d(pts, True)
    o = solid(d, "tooth", dd, bbox_pts(pts), "white", bounce_c="#9CA8FF", shadow_c="#7E88B5", rk=0.55, shadow=False)
    o.append(clipped_lines(d, "tooth-fold", dd, [[(40, 40), (46, 60)]], "#FFFFFF", 0.8, 3, 0.8))
    return o


def doc_bone(d):
    ux, uy = math.cos(math.radians(-45)), math.sin(math.radians(-45))
    nx, ny = -uy, ux
    A, B = (30, 98), (98, 30)
    shaft = capsule_pair(Place(0, 0), [(A[0] + 8, A[1] - 8, 9), (B[0] - 8, B[1] + 8, 9)])
    knobs = []
    for E, s in ((A, -1), (B, 1)):
        for sgn in (-1, 1):
            c = (E[0] - s * ux * 2 + sgn * nx * 9, E[1] - s * uy * 2 + sgn * ny * 9)
            knobs.append((c[0], c[1], 12.5))
    kd = " ".join(f'M {f(x - r)} {f(y)} A {f(r)} {f(r)} 0 1 0 {f(x + r)} {f(y)} A {f(r)} {f(r)} 0 1 0 {f(x - r)} {f(y)} Z' for x, y, r in knobs)
    dd = shaft[0] + " " + kd
    bb = (min(k[0] - k[2] for k in knobs), min(k[1] - k[2] for k in knobs), max(k[0] + k[2] for k in knobs), max(k[1] + k[2] for k in knobs))
    return solid(d, "bone", dd, bb, None, stops=IVORY, bounce_c="#FF8C6B", shadow_c="#A64E29", rk=0.5, shadow=False)


def eye_ball(d, cx, cy, rx, ry, look, tag):
    """Sclera + glossy Shader-2 lens with inset periwinkle hem (spec 12.7/12.8: no outer stroke, no floating shadow)."""
    wh = d.rad(f"sclera-{tag}", f'gradientUnits="userSpaceOnUse" cx="{f(cx + 2)}" cy="{f(cy + 2)}" r="{f(ry * 1.18)}" fx="{f(cx - rx * 0.4)}" fy="{f(cy - ry * 0.5)}"', RAMPS["white"])
    sclip = d.clip(f"clip-sclera-{tag}", f'<ellipse cx="{f(cx)}" cy="{f(cy)}" rx="{f(rx)}" ry="{f(ry)}" />')
    ix, iy, ir = cx + look[0], cy + look[1], rx * 0.62
    base = d.lin("lens", 'x1="46%" y1="0%" x2="54%" y2="100%"', [(0, "#26111F"), (52, "#36182B"), (82, "#582344"), (100, "#873865")])
    berry = d.rad(f"berry-{tag}", 'cx="50%" cy="56%" r="50%"', [(0, "#BD5B8D", 0.54), (58, "#8F3A68", 0.22), (100, "#36182B", 0)])
    clip = d.clip(f"clip-lens-{tag}", f'<circle cx="{f(ix)}" cy="{f(iy)}" r="{f(ir)}" />')
    cat = d.lin("catch", 'x1="20%" y1="0%" x2="80%" y2="100%"', [(0, "#FFFFFF", 0.96), (100, "#FFF4EA", 0.86)])
    return [f'<ellipse cx="{f(cx)}" cy="{f(cy)}" rx="{f(rx)}" ry="{f(ry)}" fill="{wh}" />',
            f'<g clip-path="{sclip}"><ellipse cx="{f(cx)}" cy="{f(cy)}" rx="{f(rx)}" ry="{f(ry)}" fill="none" stroke="#A7B2DB" stroke-opacity="0.34" stroke-width="2.4" /></g>',
            f'<circle cx="{f(ix)}" cy="{f(iy)}" r="{f(ir)}" fill="{base}" />',
            f'<g clip-path="{clip}"><ellipse cx="{f(ix)}" cy="{f(iy + ir * 0.5)}" rx="{f(ir * 0.8)}" ry="{f(ir * 0.55)}" fill="{berry}" /></g>',
            f'<ellipse cx="{f(ix - ir * 0.36)}" cy="{f(iy - ir * 0.4)}" rx="{f(ir * 0.3)}" ry="{f(ir * 0.38)}" transform="rotate(-22 {f(ix - ir * 0.36)} {f(iy - ir * 0.4)})" fill="{cat}" />',
            f'<circle cx="{f(ix + ir * 0.4)}" cy="{f(iy + ir * 0.42)}" r="{f(ir * 0.16)}" fill="#FFFDF8" fill-opacity="0.9" />']


def doc_eyes(d):
    return eye_ball(d, 38, 62, 21, 30, (-6, 4), "l") + eye_ball(d, 90, 62, 21, 30, (-6, 4), "r")


def doc_eye(d):
    almond = "M 10 64 C 28 30 100 30 118 64 C 100 98 28 98 10 64 Z"
    wh = d.rad("sclera", 'gradientUnits="userSpaceOnUse" cx="66" cy="68" r="56" fx="40" fy="44"', RAMPS["white"])
    clip = d.clip("clip-almond", f'<path d="{almond}" />')
    iris = d.rad("iris", 'gradientUnits="userSpaceOnUse" cx="64" cy="62" r="30" fx="54" fy="50"', [(0, "#8CE6FF"), (45, "#2EA6FF"), (80, "#2B62F0"), (100, "#2D32A6")])
    pup = d.lin("pupil", 'x1="46%" y1="0%" x2="54%" y2="100%"', [(0, "#26111F"), (60, "#36182B"), (100, "#582344")])
    cat = d.lin("catch", 'x1="20%" y1="0%" x2="80%" y2="100%"', [(0, "#FFFFFF", 0.96), (100, "#FFF4EA", 0.86)])
    lid = d.lin("lid", 'x1="50%" y1="0%" x2="50%" y2="100%"', [(0, "#7A2E4E", 0.34), (100, "#7A2E4E", 0)])
    return [f'<path d="{almond}" fill="{wh}" />',
            f'<g clip-path="{clip}"><ellipse cx="64" cy="62" rx="60" ry="14" fill="{lid}" />'
            f'<circle cx="64" cy="64" r="28" fill="{iris}" /><circle cx="64" cy="64" r="12.5" fill="{pup}" />'
            f'<ellipse cx="53" cy="52" rx="6.4" ry="7.6" transform="rotate(-22 53 52)" fill="{cat}" /><circle cx="73" cy="76" r="3.4" fill="#FFFDF8" fill-opacity="0.9" />'
            f'<ellipse cx="20" cy="66" rx="9" ry="6" fill="#FF8DA8" fill-opacity="0.45" filter="{d.filt(1.6)}" />'
            f'<path d="{almond}" fill="none" stroke="#A7B2DB" stroke-opacity="0.34" stroke-width="2.4" stroke-linejoin="round" /></g>']


def doc_tongue(d):
    pts = [(34, 14), (30, 46), (36, 82), (50, 106), (64, 112), (78, 106), (92, 82), (98, 46), (94, 14), (64, 8)]
    dd = cr_d(pts, True)
    o = solid(d, "tongue", dd, bbox_pts(pts), None, stops=TONGUE, bounce_c="#FF8DA8", shadow_c="#D1285C", shadow=False)
    o.append(clipped_lines(d, "tongue-groove", dd, [[(64, 22), (64, 60), (63, 86)]], "#D1285C", 0.62, 3.4, 0.7))
    o.append(clipped_lines(d, "tongue-lip", dd, [[(66, 24), (66, 60), (65, 84)]], "#FFD0DC", 0.55, 1.4, 0.5))
    return o


def mouth_shapes(oy=0.0, sc=1.0):
    def Y(y):
        return 64 + (y - 64) * sc + oy

    def X(x):
        return 64 + (x - 64) * sc
    P = lambda *a: " ".join(f"{f(X(a[i]))} {f(Y(a[i + 1]))}" for i in range(0, len(a), 2))
    up = f"M {P(12, 64)} C {P(28, 38, 48, 34, 64, 46)} C {P(80, 34, 100, 38, 116, 64)} C {P(96, 67, 78, 67, 64, 67)} C {P(50, 67, 32, 67, 12, 64)} Z"
    lo = f"M {P(12, 64)} C {P(36, 66, 50, 68, 64, 68)} C {P(78, 68, 92, 66, 116, 64)} C {P(104, 96, 84, 106, 64, 106)} C {P(44, 106, 24, 96, 12, 64)} Z"
    return up, lo, (X(12), Y(36), X(116), Y(106))


def doc_mouth(d):
    up, lo, bb = mouth_shapes()
    lo_clip = d.clip("clip-mouth-lo", f'<path d="{lo}" />')
    o = solid(d, "lower", lo, bb, None, stops=LIPS, bounce_c="#FF8DA8", shadow_c="#8E1048", shadow=False)
    o.append(f'<g clip-path="{lo_clip}"><path d="{up}" transform="translate(0 2.0)" fill="#8E1048" fill-opacity="0.28" filter="{d.filt(1.4)}" /></g>')
    o += solid(d, "upper", up, bb, None, stops=LIPS, bounce_c="#FF8DA8", shadow_c="#8E1048", bounce=False, shadow=False)
    o.append(f'<path d="M 14 64.4 C 34 67 50 68 64 68 C 78 68 94 67 114 64.4" fill="none" stroke="#6E1038" stroke-opacity="0.7" stroke-width="2.4" stroke-linecap="round" />')
    o.append(f'<ellipse cx="50" cy="86" rx="12" ry="4.2" transform="rotate(-6 50 86)" fill="#FFE0EC" fill-opacity="0.36" filter="{d.filt(1.1)}" />')
    return o


def doc_bitelip(d):
    """The lower lip is pulled in under the upper front teeth: it dips and narrows below the bite and swells on both sides of it."""
    bb = (12, 30, 116, 104)
    up = "M 12 58 C 28 34 48 29 63 41 C 79 29 100 34 116 57 C 102 61 92 62 80 61 C 66 59.5 48 60 38 62 C 28 63 19 61 12 58 Z"
    lo = ("M 12 58 C 22 59.5 34 60.5 43 60 C 46 69 52 74 62 75.2 C 72 76 82 73.5 87 60 C 96 60 106 59 116 57 "
          "C 111 78 100 92 86 95.5 C 78 97.5 72 93.5 64 93.5 C 56 93.5 50 98.5 41 96 C 27 92 17 78 12 58 Z")
    cav = "M 38 58 C 50 56 80 56 92 58 C 92 70 86 82 65 82 C 44 82 38 70 38 58 Z"
    tooth = lambda x0, x1, y: f"M {x0} 54 L {x1} 54 L {x1 - 0.6} {y - 5} Q {x1 - 1} {y} {x1 - 5} {y} L {x0 + 5} {y} Q {x0 + 1} {y} {x0 + 0.6} {y - 5} Z"
    front = [tooth(49.5, 65.2, 76.5), tooth(64.8, 80.5, 76.2)]
    side = [tooth(36, 51, 69), tooth(79, 94, 68.5)]
    tg = d.lin("teeth", 'gradientUnits="userSpaceOnUse" x1="64" y1="56" x2="64" y2="80"', [(0, "#CED6EE"), (30, "#F2F4FB"), (70, "#FFFFFF"), (100, "#E3E8F6")])
    lo_clip = d.clip("clip-bitelip-lo", f'<path d="{lo}" />')
    o = [f'<path d="{cav}" fill="#451732" />', "".join(f'<path d="{t}" fill="{tg}" />' for t in side)]
    o += solid(d, "lower", lo, bb, None, stops=LIPS, bounce_c="#FF8DA8", shadow_c="#8E1048", shadow=False)
    # the bite: a dent under the two teeth and creases where the lip folds up beside them
    o.append(f'<g clip-path="{lo_clip}"><path d="M 44 62 C 48 80 56 86 65 86 C 75 86 83 80 86 62" fill="none" stroke="#7A0C3A" stroke-opacity="0.6" stroke-width="6" stroke-linecap="round" filter="{d.filt(1.8)}" />'
             f'<ellipse cx="65" cy="88.5" rx="9" ry="1.8" fill="#7A0C3A" fill-opacity="0.26" filter="{d.filt(1.6)}" /></g>')
    o += [f'<path d="{t}" fill="{tg}" />' for t in front]
    o.append('<path d="M 65 58 L 65 71" fill="none" stroke="#A7B2DB" stroke-width="1.3" stroke-linecap="round" />')
    o.append(f'<path d="{up}" transform="translate(0 2)" fill="#5C0E34" fill-opacity="0.34" filter="{d.filt(1.1)}" clip-path="{d.clip("clip-bitelip-in", f"""<path d="{cav}" />""")}" />')
    o += solid(d, "upper", up, bb, None, stops=LIPS, bounce_c="#FF8DA8", shadow_c="#8E1048", bounce=False, shadow=False)
    # the lips stay closed on both sides of the teeth
    o.append('<path d="M 15 59 C 22 61.4 30 62.4 38 61.6 M 113 58 C 106 60.2 99 61.4 91 61.6" fill="none" stroke="#6E1038" stroke-opacity="0.7" stroke-width="1.8" stroke-linecap="round" />')
    o.append(f'<ellipse cx="33" cy="75" rx="9" ry="3.8" transform="rotate(32 33 75)" fill="#FFE0EC" fill-opacity="0.5" filter="{d.filt(1.1)}" />')
    o.append(f'<ellipse cx="97" cy="75" rx="7" ry="3" transform="rotate(-36 97 75)" fill="#FFE0EC" fill-opacity="0.36" filter="{d.filt(1.1)}" />')
    return o
