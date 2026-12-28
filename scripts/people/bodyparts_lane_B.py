"""Lane B body parts (flexed biceps, limbs, ears, nose, organs, eyes, mouth ...)."""
import math
from kit_lane_B import *
from kit_lane_B import _tok
import skeleton as SK
from rig_lane_B import shoe_shape as R_shoe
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
    """Flexed arm as one contour: a thick forearm tapering up into the wrist, an open rounded inner elbow and a peaked
    bicep running to the shoulder."""
    return [blob([(-33, -30), (-37, -4), (-40, 18), (-38, 38), (-27, 52), (-8, 56), (22, 54), (46, 52), (58, 44), (60, 28),
                  (53, 12), (38, 2), (22, 2), (11, 10), (4, 20), (-4, 20), (-7, 10), (-6, -8), (-6, -30)], tension=0.95, name="palm")]


def fist_parts():
    """Bold fist on the wrist, facing the shoulder: a rounded mass, three knuckle rolls and the thumb across the top."""
    mass = blob([(-35, -20), (-40, -34), (-35, -49), (-20, -56), (-3, -52), (2, -36), (-2, -21), (-18, -16)], name="palm")
    rolls = [chain([(-14, y, r), (x1, y, r)], cast=True, sheen=False) for y, x1, r in ((-25, 0, 7.0), (-36.5, 4, 7.4), (-48, 0, 7.0))]
    thumb = chain([(-30, -36, 8.6), (-20, -52, 7.8), (-10, -56, 6.8)], cast=True, sheen=False)
    thumb.over_ok = True
    return [mass] + rolls + [thumb]


def pose_biceps():
    """The forearm ends in the wrist of a raised fist, palm towards the shoulder: arm and hand are one skin."""
    arm = blob([(-32, -46), (-37.4, -36), (-37.9, -28), (-36.8, -20), (-36.6, -13), (-37.4, -4), (-40, 18), (-37, 38), (-27, 51), (-8, 55.4), (22, 54), (46, 52), (58, 44), (60, 28),
                (53, 12), (38, 2), (22, 2), (11, 10), (4.6, 19), (-1.4, 19), (-3.6, 10), (-4.4, -4), (-4.7, -13), (-4.6, -20), (-2.6, -28), (-3, -36), (-8, -46)], tension=0.95)
    hand = SK.Hand(SK.Camera(0), wrist=True, **SK.FIST, thumb=SK.ACROSS)
    fist = [xf_part(p, Place(-19.2, -61, 2, False, 0.7)) for p in hand.parts()]
    return Pose([Group([ext(arm)] + fist, tag="arm")])


def panel_seams(d, pl, tag, part, lines, width=2.2):
    """Seams that run from edge to edge of one metal shell (a blob part), clipped to that shell."""
    shell = cr_d([pl(*p) for p in part.pts], True, part.tension)
    return clipped_lines(d, tag, shell, [[pl(*p) for p in ln] for ln in lines], "#5C678F", 0.55, f(pl.r(width)), 0.3)


def pose_mech_arm():
    """Mechanical arm (1f9be): separate shoulder shell, ball elbow, forearm, wrist collar and simple mechanical fist."""
    upper = blob([(-10, 30), (2, 20), (13, 8), (30, 2), (46, 8), (58, 24), (60, 40), (52, 50), (30, 54), (4, 54), (-10, 48)], tension=0.9, name="palm")
    fore = blob([(-37, -8), (-32, -15), (-10, -15), (-5, -8), (-7, 8), (-8, 24), (-32, 26), (-39, 8)], tension=0.8, name="palm")
    gs = [Group([upper], [], tag="upper", shadow=False),
          Group([fore], [], tag="fore", shadow=False),
          Group(fist_parts(), [], tag="hand", shadow=True, shadow_k=0.6)]

    def over(d, pl, tones):
        out = []
        for i, (a, b, r) in enumerate((((-28, -17), (-15, -17), 5.0),)):
            dd, bb = capsule_pair(pl, [(a[0], a[1], r), (b[0], b[1], r)])
            out += solid(d, f"collar{i}", dd, bb, "slate", shadow=False)
        out.append(panel_seams(d, pl, "upper-seam", upper, [[(14, 0), (25, 20), (28, 38), (25, 60)]]))
        out.append(panel_seams(d, pl, "fore-seam", fore, [[(-42, 4), (-21, 7), (0, 4)]]))
        c = pl(-17, 37)
        ring = d.rad("elbow-ring", 'cx="40%" cy="35%" r="70%"', RAMPS["slate"])
        g = d.rad("led", 'cx="40%" cy="35%" r="55%"', [(0, "#FFFFFF", 1), (35, "#C4FFFF", 1), (70, "#29D4E8", 0.95), (100, "#178CE0", 0.85)])
        out.append(f'<circle cx="{f(c[0])}" cy="{f(c[1])}" r="{f(pl.r(12.5))}" fill="{ring}" />')
        out.append(f'<circle cx="{f(c[0])}" cy="{f(c[1])}" r="{f(pl.r(7))}" fill="{g}" />')
        return out
    return Pose(gs, over=over)


def pose_leg():
    """Bent leg with the knee forward: thigh, a calf that is fullest below the knee, a slim ankle and a foot with a heel and a flat
    sole.  The parts share one skin, and every inner corner is rounded."""
    thigh = smooth([(-1, -9, 14.8), (17, -28, 17), (36, -45, 17)])
    shin = smooth([(9, 50, 8.6), (9.6, 38, 9.4), (9.4, 22, 13), (5.4, 6, 14.6), (-1, -9, 14.8)])
    foot = R_shoe([(12, 56.6, 9.6), (-29, 59.4, 6.8)], side=1, bare=True)
    foot.cast = False
    hull = lambda pts: SK.H._outline(blob(SK.stretched(pts)), 2)
    joins = [SK.fillet(thigh, side, [hull(shin[7:22]), hull(shin[19:])], r) for side, r in ((1, 16), (-1, 16))]
    joins += [SK.fillet(shin, side, [SK.H._outline(foot, 1)], r) for side, r in ((1, 14), (-1, 14))]
    tubes = [as_body(chain(p, sheen=False)) for p in (thigh, shin)]
    for t in tubes:
        t.over_ok = t.joined = True
    return Pose([Group([foot] + tubes + [j for j in joins if j], [])])


def pose_mech_leg():
    """Prosthetic leg (1f9bf): thigh socket, knee joint, straight shin pylon, ankle joint and foot plate."""
    socket = blob([(17, -49), (33, -53), (45, -45), (43, -33), (24, -10), (12, -7), (-2, -15), (0, -23)], tension=0.85, name="palm")
    shin = blob([(-8, 0), (20, 0), (19, 20), (17, 48), (-3, 48), (-5, 22)], tension=0.45, name="palm")
    foot = blob([(-4, 43), (16, 43), (24, 49), (28, 58), (24, 65), (14, 66), (3, 64), (-10, 61), (-22, 65.5), (-35, 66), (-42, 62),
                 (-40, 57), (-31, 54), (-18, 51)], tension=0.85, name="palm")

    def over(d, pl, tones):
        out = []
        for i, part in enumerate((socket, shin, foot)):
            dd = SkinShape([part], pl).all_els("#FFFFFF", "")
            cl = d.clip(f"clip-edge{i}", dd)
            edge = SkinShape([part], pl).all_els("none", f' stroke="#56649C" stroke-opacity="0.5" stroke-width="{f(pl.r(2.8))}"')
            out.append(f'<g clip-path="{cl}"><g filter="{d.filt(1.1)}">{edge}</g></g>')
        ring = d.rad("knee-ring", 'cx="40%" cy="35%" r="70%"', RAMPS["slate"])
        g = d.rad("knee-led", 'cx="40%" cy="35%" r="55%"', [(0, "#FFFFFF", 1), (35, "#C4FFFF", 1), (70, "#29D4E8", 0.95), (100, "#178CE0", 0.85)])
        for (x, y), r in (((6, -5), 13.5), ((7, 48), 9.5)):
            c = pl(x, y)
            out.append(f'<circle cx="{f(c[0])}" cy="{f(c[1])}" r="{f(pl.r(r))}" fill="{ring}" />')
        c = pl(6, -5)
        out.append(f'<circle cx="{f(c[0])}" cy="{f(c[1])}" r="{f(pl.r(5.6))}" fill="{g}" />')
        out.append(panel_seams(d, pl, "socket-rim", socket, [[(14, -54), (30, -37), (50, -30)]]))
        out.append(panel_seams(d, pl, "shin-rings", shin, [[(-12, 13), (6, 16), (24, 13)], [(-12, 32), (7, 35), (24, 32)]]))
        out.append(panel_seams(d, pl, "toe-seam", foot, [[(-26, 48), (-23, 58), (-26, 70)]]))
        return out
    return Pose([Group([socket], [], 0, "s"), Group([shin], [], 0, "n"), Group([foot], [], 0, "f")], over=over)


def pose_foot():
    """Bare right foot seen from above, toes up: one smooth sole, five toes that grow out of its front edge."""
    sole = blob([(3, 56), (-9, 50), (-14, 34), (-16, 18), (-20, 2), (-22.0, -10), (-18, -19), (-5, -20), (8, -17), (19, -11),
                 (26.0, -2), (25.2, 11), (20.2, 27), (16, 42), (12, 52)])
    toes = [[(x0, y0, r * 0.94), (x1, y1, r)] for x0, y0, x1, y1, r in (
        (22.0, 3, 24.4, -14, 4.9), (16.4, -2, 18.2, -24, 5.4), (8.6, -6, 9.6, -31, 5.9), (-1.6, -8, -1.4, -35, 6.4), (-13.0, -6, -14.4, -35.5, 9.0))]
    edge = SK.H._outline(sole, 3)
    webs = [SK.fillet(t, side, [edge], 60 if k == 4 and side < 0 else 24 if k == 0 and side > 0 else 2) for k, t in enumerate(toes) for side in (1, -1)]
    parts = [ext(p) for p in [sole] + [w for w in webs if w]]
    for t in toes:
        c = ext(chain(t, cast=True, sheen=False))
        c.over_ok = c.joined = True
        parts.append(c)
    over = blob(sole.pts, name="palm")
    over.soft = True
    return Pose([Group(parts + [over], [])], rot=8)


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
        c = pl(46.3, -7)
        door = poly_d([pl(27, 13), pl(52, 20)])
        return solid(d, "aid", dd, bb, "teal", crown=True, shadow=False) + [
            f'<g clip-path="{d.ref("clip-aid")}"><path d="{door}" fill="none" stroke="#1D4BB8" stroke-opacity="0.6" stroke-width="{f(pl.r(1.8))}" /></g>',
            f'<ellipse cx="{f(c[0])}" cy="{f(c[1])}" rx="{f(pl.r(1.7))}" ry="{f(pl.r(4.2))}" fill="#1D4BB8" fill-opacity="0.6" />']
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
        # the wire comes round the rim of the ear from the aid behind it, so it is cut by the ear's own edge
        pts = [pl(44, -24), pl(34, -30), pl(18, -34), pl(8, -18), pl(4, -2)]
        ear = d.clip("clip-ear", f'<path d="{cr_d([pl(*p) for p in ear_outline()], True)}" />')
        mold = pl(6, 2)
        g = d.rad("aid-lit", 'cx="35%" cy="30%" r="80%"', RAMPS["teal"])
        return [f'<g clip-path="{ear}"><path d="{cr_d(pts, closed=False)}" fill="none" stroke="#178CE0" stroke-opacity="0.85" stroke-width="{f(pl.r(2.6))}" stroke-linecap="round" /></g>',
                f'<circle cx="{f(mold[0])}" cy="{f(mold[1])}" r="{f(pl.r(5.4))}" fill="{g}" />']
    return fn


def pose_nose():
    """Front-view nose as ONE soft wedge: a narrow bridge widening into a smooth rounded tip and two wings, with the nostrils set
    into the underside."""
    body = blob([(0, -52), (7, -48), (10, -32), (13, -14), (18, 2), (27, 12), (33, 23), (31, 34), (21, 41), (0, 44),
                 (-21, 41), (-31, 34), (-33, 23), (-27, 12), (-18, 2), (-13, -14), (-10, -32), (-7, -48)], cast=True)

    def over(d, pl, tones):
        S = SKIN[tones[0]]
        o = []
        cl = d.clip("clip-nose", f'<path d="{cr_d([pl(*p) for p in body.pts], True)}" />')
        side = cr_d([pl(7, -40), pl(10, -20), pl(14, -2)], False)
        o.append(f'<path d="{side}" fill="none" stroke="{S["rim"]}" stroke-opacity="0.35" stroke-width="{f(pl.r(6))}" stroke-linecap="round" filter="{d.filt(2.0)}" />')
        for sg in (-1, 1):
            wing = cr_d([pl(sg * 17, 13), pl(sg * 23, 20), pl(sg * 23, 29)], False)
            o.append(f'<path d="{wing}" fill="none" stroke="{S["rim"]}" stroke-opacity="0.45" stroke-width="{f(pl.r(3.2))}" stroke-linecap="round" filter="{d.filt(0.9)}" />')
            c = pl(sg * 13, 33.5)
            o.append(f'<ellipse cx="{f(c[0])}" cy="{f(c[1])}" rx="{f(pl.r(7))}" ry="{f(pl.r(3.8))}" transform="rotate({f(sg * 18)} {f(c[0])} {f(c[1])})" fill="{S["shadow2"]}" filter="{d.filt(0.35)}" />')
        return [f'<g clip-path="{cl}">' + "".join(o) + "</g>"]
    return Pose([Group([body], [])], over=over, box=(18, 10, 110, 118))


# ------------------------------------------------------------------ solid organs & objects (world 128 coords)
PINK_BRAIN = [(0, "#FFD9E8"), (35, "#FF8FB5"), (75, "#E8527F"), (100, "#A8325F")]
LUNG = [(0, "#FFD0C4"), (35, "#FF8A92"), (75, "#E04A70"), (100, "#A8294F")]
IVORY = [(0, "#FFFEF5"), (30, "#FFF3D6"), (62, "#F3DDB8"), (88, "#D9B98F"), (100, "#B98F70")]
TONGUE = _tok.tongue(50)
LIPS = [(0, "#FF9AA8"), (35, "#FF4D6A"), (75, "#D41F5C"), (100, "#8E1048")]


def bbox_pts(pts):
    xs, ys = [p[0] for p in pts], [p[1] for p in pts]
    return (min(xs), min(ys), max(xs), max(ys))


def clipped_lines(d, tag, shape_d, lines, color, op, width, blur=0.9):
    cl = d.clip(f"clip-{tag}", f'<path d="{shape_d}" />')
    body = "".join(f'<path d="{cr_d(l, closed=False)}" />' for l in lines)
    return f'<g clip-path="{cl}"><g fill="none" stroke="{color}" stroke-opacity="{op}" stroke-width="{width}" stroke-linecap="round" stroke-linejoin="round" filter="{d.filt(blur)}">{body}</g></g>'


def doc_brain(d):
    """Side view, front to the left: scalloped cerebrum with broad separate gyri, cerebellum at the back and a short stem."""
    out = [(14, 58), (15, 42), (26, 32), (34, 20), (50, 18), (62, 12), (78, 15), (90, 16), (101, 28), (113, 38), (114, 55), (118, 66), (108, 76),
           (96, 80), (80, 80), (68, 86), (52, 88), (40, 80), (26, 80), (16, 72)]
    body = cr_d(out, True)
    bb = bbox_pts(out)
    stem = capsule_pair(Place(0, 0), [(70, 82, 9), (76, 108, 6)])
    o = solid(d, "stem", stem[0], stem[1], None, stops=PINK_BRAIN, bounce_c="#FF6EA6", shadow_c="#9C1E63", crown=False, shadow=False)
    cere = [(74, 84), (86, 74), (104, 74), (112, 84), (104, 97), (88, 100), (76, 94)]
    cd = cr_d(cere, True)
    o += solid(d, "cere", cd, bbox_pts(cere), None, stops=[(0, "#FF9CC0"), (60, "#E8527F"), (100, "#A8325F")], bounce_c="#FF6EA6", shadow_c="#9C1E63", crown=False, shadow=False)
    o.append(clipped_lines(d, "cere-fold", cd, [[(68, 89), (78, 84.6), (92, 81), (112, 84)], [(70, 96.5), (79, 92), (92, 89), (108, 93)]], "#8E2252", 0.6, 2.4, 0.3))
    o += solid(d, "brain", body, bb, None, stops=[(0, "#E8628E"), (60, "#C93D70"), (100, "#97285A")], bounce_c="#FF6EA6", shadow_c="#9C1E63", shadow=False)
    gyri = ["M 23 58 C 22 44 30 40 40 43", "M 39 31 C 46 24 56 24 60 33 C 62 40 56 46 50 46", "M 72 23 C 84 22 92 26 92 36",
            "M 24 70 C 34 71 36 60 46 59 C 56 58 58 66 66 65", "M 70 36 C 64 46 70 54 80 50 C 90 46 96 50 94 60",
            "M 105 44 C 108 52 104 58 108 66", "M 50 77 C 58 79 62 77 68 75", "M 79 66 C 80 72 88 72 98 70"]
    light = d.lin("gyri", 'gradientUnits="userSpaceOnUse" x1="28" y1="16" x2="104" y2="88"', [(0, "#FFC4DA"), (45, "#FF8FB5"), (100, "#E8628E")])
    cl = d.clip("clip-gyri", f'<path d="{body}" />')
    paths = "".join(f'<path d="{g}" />' for g in gyri)
    o.append(f'<g clip-path="{cl}"><g fill="none" stroke="{light}" stroke-width="11.5" stroke-linecap="round" stroke-linejoin="round">{paths}</g></g>')
    return o


def doc_heart(d):
    body_pts = [(62, 114), (44, 100), (28, 76), (26, 52), (38, 39), (55, 40), (66, 35), (84, 36), (99, 52), (99, 76), (84, 100), (72, 113)]
    body = cr_d(body_pts, True)

    def vessel(pts):
        return capsule_pair(Place(0, 0), [(p[0], p[1], p[2]) for p in smooth(pts, 7)])
    ao = vessel([(64, 50, 12.5), (59, 31, 10.0), (64, 18, 9.0), (76, 14, 8.6), (87, 21, 8.0)])
    ve = vessel([(48, 54, 12.0), (39, 39, 8.8), (34, 27, 7.8), (33, 16, 7.4)])
    pu = vessel([(76, 54, 12.0), (88, 39, 8.6), (97, 31, 7.4), (106, 29, 6.8)])
    o = solid(d, "ve", ve[0], ve[1], "blue", crown=False, shadow=False)
    o += solid(d, "ao", ao[0], ao[1], "red", crown=False, shadow=False)
    o += solid(d, "pu", pu[0], pu[1], "pink", crown=False, shadow=False)
    o += solid(d, "body", body, bbox_pts(body_pts), "red", shadow=False)
    # cut vessel ends: the openings sit inside the round caps
    for x, y, rx, ry, a, c in ((33, 14.5, 4.8, 2.6, 0, "#2D32A6"), (88.3, 22, 2.6, 4.8, 32, "#9C1143"), (107.4, 28.8, 2.3, 4.2, -10, "#9C1E63")):
        o.append(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" transform="rotate({a} {x} {y})" fill="{c}" fill-opacity="0.65" />')
    # coronary arteries: one trunk down the groove from the top edge, every branch leaves the trunk or the edge
    trunk = [(52, 36), (56, 56), (62, 76), (72, 98)]
    twigs = [[(55.5, 54), (46, 66), (42, 80)], [(61, 73), (55, 84), (55, 94)], [(58, 62), (72, 70), (79, 84)], [(88, 34), (89, 52), (84, 66)]]
    o.append(clipped_lines(d, "heart-art2", body, [[(x - 1.2, y - 1.2) for x, y in trunk]], "#9C1143", 0.4, 1.6, 0.4))
    o.append(clipped_lines(d, "heart-art", body, [trunk], "#FF78A8", 0.6, 3.2, 0.5))
    o.append(clipped_lines(d, "heart-twigs", body, twigs, "#FF78A8", 0.55, 2.0, 0.4))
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
    # lobe fissures: two on the lung at the viewer's left, one on the other
    fissures = ([[(8, 66), (28, 80), (44, 108)], [(28, 80), (42, 81), (60, 78)]], [[(120, 64), (102, 79), (86, 108)]])
    for i, ln in enumerate(fissures):
        o.append(clipped_lines(d, f"fissure{i}", lobe_paths[i], ln, "#A8294F", 0.32, 2.0, 0.4))
    # Clip airway contact shadow strictly onto the lung lobes (spec 12.8: internal shadows only)
    lmask = d.mask("lungs-mask", "".join(f'<path d="{lp}" fill="#FFFFFF" />' for lp in lobe_paths))
    o.append(f'<g mask="{lmask}"><path d="{airway_d}" transform="translate(1.0 1.8)" fill="#9C1143" fill-opacity="0.26" filter="{d.filt(1.4)}" /></g>')
    o += solid(d, "airway", airway_d, airway_bb, None, stops=airway_stops, bounce_c="#FF8DA8", shadow_c="#B83B5E", crown=False, bounce=False, shadow=False)
    # Subtle soft cartilage rings clipped inside the trachea for crisp light-mode definition
    tr_clip = d.clip("clip-tr-rings", f'<path d="{tr[0]}" />')
    rings = "".join(f'<path d="M 56 {y - 0.5} Q 64 {y + 2} 72 {y - 0.5}" />' for y in (18, 25, 32, 39))
    o.append(f'<g clip-path="{tr_clip}" fill="none" stroke="#B83B5E" stroke-opacity="0.28" stroke-width="1.5" stroke-linecap="round">{rings}</g>')
    return o


def doc_tooth(d):
    pts = [(28, 30), (40, 16), (54, 18), (64, 26), (74, 18), (88, 16), (100, 30), (102, 52), (94, 70), (90, 96), (84, 112), (74, 112), (68, 88), (64, 80), (60, 88), (54, 112), (44, 112), (38, 96), (34, 70), (26, 52)]
    dd = cr_d(pts, True)
    o = solid(d, "tooth", dd, bbox_pts(pts), "white", bounce_c="#9CA8FF", shadow_c="#7E88B5", rk=0.78, shadow=False)
    hem = d.clip("clip-tooth-hem", f'<path d="{dd}" />')
    # the enamel ends in a curved neck and the roots below it are a shade darker
    o.append(f'<g clip-path="{hem}"><path d="M 20 63 C 40 75 88 75 108 63 L 108 118 L 20 118 Z" fill="#98A4D6" fill-opacity="0.18" /></g>')
    o.append(f'<g clip-path="{hem}"><path d="{dd}" fill="none" stroke="#A7B2DB" stroke-opacity="0.22" stroke-width="2.4" />'
             f'<path d="{dd}" transform="translate(-3 -3)" fill="none" stroke="#98A4D6" stroke-opacity="0.6" stroke-width="5" filter="{d.filt(1.6)}" /></g>')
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
    o = solid(d, "bone", dd, bb, None, stops=IVORY, bounce_c="#FF8C6B", shadow_c="#A64E29", rk=0.5, shadow=False)
    # shade along the lower right of the shaft, and a cleft that runs in from the dip between the two knuckles of each end
    sh = [(A[0] + 13 + nx * 8.6, A[1] - 13 + ny * 8.6), (B[0] - 13 + nx * 8.6, B[1] + 13 + ny * 8.6)]
    o.append(clipped_lines(d, "bone-shade", shaft[0], [sh], "#B98F70", 0.5, 4.0, 1.2))
    clefts = [[(E[0] + s * ux * t, E[1] + s * uy * t) for t in (14, 2, -3)] for E, s in ((A, -1), (B, 1))]
    o.append(clipped_lines(d, "bone-cleft", dd, clefts, "#7A4A34", 0.4, 2.0, 0.6))
    return o


def eye_ball(d, cx, cy, rx, ry, look, tag):
    """Sclera + glossy Shader-2 lens with inset periwinkle hem (spec 12.7/12.8: no outer stroke, no floating shadow)."""
    wh = d.rad(f"sclera-{tag}", f'gradientUnits="userSpaceOnUse" cx="{f(cx + 2)}" cy="{f(cy + 2)}" r="{f(ry * 1.18)}" fx="{f(cx - rx * 0.4)}" fy="{f(cy - ry * 0.5)}"', RAMPS["white"])
    sclip = d.clip(f"clip-sclera-{tag}", f'<ellipse cx="{f(cx)}" cy="{f(cy)}" rx="{f(rx)}" ry="{f(ry)}" />')
    ix, iy, ir = cx + look[0], cy + look[1], rx * 0.62
    base = d.lin("lens", 'x1="46%" y1="0%" x2="54%" y2="100%"', _tok.lens())
    berry = d.rad(f"berry-{tag}", 'cx="50%" cy="56%" r="50%"', _tok.glow(0.54, 58, 0.22))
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
    wh = d.rad("sclera", 'gradientUnits="userSpaceOnUse" cx="66" cy="70" r="58" fx="44" fy="56"', RAMPS["white"])
    clip = d.clip("clip-almond", f'<path d="{almond}" />')
    iris = d.rad("iris", 'gradientUnits="userSpaceOnUse" cx="64" cy="62" r="30" fx="54" fy="50"', [(0, "#8CE6FF"), (45, "#2EA6FF"), (80, "#2B62F0"), (100, "#2D32A6")])
    pup = d.lin("pupil", 'x1="46%" y1="0%" x2="54%" y2="100%"', [(0, _tok.LENS[0]), (60, _tok.LENS[1]), (100, _tok.LENS[2])])
    cat = d.lin("catch", 'x1="20%" y1="0%" x2="80%" y2="100%"', [(0, "#FFFFFF", 0.96), (100, "#FFF4EA", 0.86)])
    return [f'<path d="{almond}" fill="{wh}" />',
            f'<g clip-path="{clip}"><circle cx="64" cy="64" r="28" fill="{iris}" /><circle cx="64" cy="64" r="12.5" fill="{pup}" />'
            f'<path d="M 6 66 C 28 30 100 30 122 66" fill="none" stroke="#4A2E6E" stroke-opacity="0.34" stroke-width="10" filter="{d.filt(2.6)}" />'
            f'<ellipse cx="53" cy="52" rx="6.4" ry="7.6" transform="rotate(-22 53 52)" fill="{cat}" /><circle cx="73" cy="76" r="3.4" fill="#FFFDF8" fill-opacity="0.9" />'
            f'<path d="{almond}" fill="none" stroke="#A7B2DB" stroke-opacity="0.7" stroke-width="3.2" stroke-linejoin="round" /></g>']


def doc_tongue(d):
    """A tongue hanging out of an open mouth."""
    upper = "M 12 42 C 24 18 48 12 64 24 C 80 12 104 18 116 42 C 90 37 38 37 12 42 Z"
    cav = "M 12 42 C 38 35 90 35 116 42 C 108 72 88 84 64 84 C 40 84 20 72 12 42 Z"
    lower = "M 12 42 C 20 72 40 84 64 84 C 88 84 108 72 116 42 C 114 82 92 101 64 101 C 36 101 14 82 12 42 Z"
    tongue = "M 37 54 C 46 46 82 46 91 54 C 95 70 95 88 89 100 C 83 112 74 117 64 117 C 54 117 45 112 39 100 C 33 88 33 70 37 54 Z"
    bb = (12, 17, 116, 101)
    cavg = d.lin("cavity", 'gradientUnits="userSpaceOnUse" x1="64" y1="38" x2="64" y2="84"', [(0, _tok.CAVITY[0][1]), (100, _tok.CAVITY[1][1])])
    teeth = d.lin("teeth", 'gradientUnits="userSpaceOnUse" x1="64" y1="36" x2="64" y2="52"', [(0, "#CED6EE"), (45, "#FFFFFF"), (100, "#E3E8F6")])
    cav_clip = d.clip("clip-cavity", f'<path d="{cav}" />')
    o = [f'<path d="{cav}" fill="{cavg}" />', f'<g clip-path="{cav_clip}"><path d="{cav}" fill="none" stroke="{_tok.CAVITY[1][1]}" stroke-width="1.6" /><rect x="28" y="30" width="72" height="21" rx="9" fill="{teeth}" /></g>']
    o += solid(d, "lower", lower, bb, None, stops=LIPS, bounce_c="#FF8DA8", shadow_c="#8E1048", shadow=False)
    mouth = d.mask("mouth", f'<path d="{cav}" fill="#FFFFFF" /><path d="{lower}" fill="#FFFFFF" />')
    o.append(f'<g mask="{mouth}"><path d="{tongue}" transform="translate(1.6 3)" fill="#5C0E34" fill-opacity="0.42" filter="{d.filt(1.8)}" /></g>')
    o += solid(d, "tongue", tongue, (33, 47, 95, 117), None, stops=TONGUE, bounce_c="#FF8DA8", shadow_c="#D1285C", shadow=False)
    tc = d.clip("clip-tongue-back", f'<path d="{tongue}" />')
    o.append(f'<g clip-path="{tc}"><rect x="28" y="40" width="72" height="14" fill="#5C0E34" fill-opacity="0.5" filter="{d.filt(3.0)}" /></g>')
    o.append(clipped_lines(d, "tongue-groove", tongue, [[(64, 54), (64, 74), (64, 94)]], "#D1285C", 0.55, 4.0, 1.1))
    o += solid(d, "upper", upper, bb, None, stops=LIPS, bounce_c="#FF8DA8", shadow_c="#8E1048", bounce=False, shadow=False)
    return o


def mouth_shapes(oy=0.0, sc=1.0):
    def Y(y):
        return 64 + (y - 64) * sc + oy

    def X(x):
        return 64 + (x - 64) * sc
    P = lambda *a: " ".join(f"{f(X(a[i]))} {f(Y(a[i + 1]))}" for i in range(0, len(a), 2))
    up = f"M {P(12, 64)} C {P(28, 38, 48, 34, 64, 46)} C {P(80, 34, 100, 38, 116, 64)} C {P(96, 67, 78, 67, 64, 67)} C {P(50, 67, 32, 67, 12, 64)} Z"
    lo = f"M {P(12, 64)} C {P(36, 65, 50, 65.5, 64, 65.5)} C {P(78, 65.5, 92, 65, 116, 64)} C {P(104, 96, 84, 106, 64, 106)} C {P(44, 106, 24, 96, 12, 64)} Z"
    return up, lo, (X(12), Y(36), X(116), Y(106))


def doc_mouth(d):
    up, lo, bb = mouth_shapes()
    lo_clip = d.clip("clip-mouth-lo", f'<path d="{lo}" />')
    o = solid(d, "lower", lo, bb, None, stops=LIPS, bounce_c="#FF8DA8", shadow_c="#8E1048", shadow=False)
    o.append(f'<g clip-path="{lo_clip}"><path d="{up}" transform="translate(0 2.0)" fill="#8E1048" fill-opacity="0.28" filter="{d.filt(1.4)}" /></g>')
    o += solid(d, "upper", up, bb, None, stops=LIPS, bounce_c="#FF8DA8", shadow_c="#8E1048", bounce=False, shadow=False)
    o.append(f'<path d="M 12.8 64.1 C 38 67.2 90 67.2 115.2 64.1 C 90 71.8 38 71.8 12.8 64.1 Z" fill="#6E1038" fill-opacity="0.8" />')
    return o


def doc_bitelip(d):
    """The lower lip is pulled in under the upper front teeth: it dips and narrows below the bite and swells on both sides of it."""
    bb = (12, 30, 116, 104)
    up = "M 12 58 C 28 34 48 29 63 41 C 79 29 100 34 116 57 C 102 61 92 62 80 61 C 66 59.5 48 60 38 62 C 28 63 19 61 12 58 Z"
    lo = ("M 12 58 C 22 59.5 34 60.5 43 60 C 46 69 52 74 62 75.2 C 72 76 82 73.5 87 60 C 96 60 106 59 116 57 "
          "C 108 82 90 96 64 96 C 38 96 20 82 12 58 Z")
    cav = "M 38 58 C 50 56 80 56 92 58 C 92 70 86 82 65 82 C 44 82 38 70 38 58 Z"
    bite = "M 43 57 L 43 60 C 46 69 52 74 62 75.2 C 72 76 82 73.5 87 60 L 87 57 Z"   # what shows between the lips
    tooth = lambda x0, x1, y: f"M {x0} 54 L {x1} 54 L {x1 - 0.6} {y - 5} Q {x1 - 1} {y} {x1 - 5} {y} L {x0 + 5} {y} Q {x0 + 1} {y} {x0 + 0.6} {y - 5} Z"
    front = [tooth(49.5, 65.2, 76.5), tooth(64.8, 80.5, 76.2)]
    side = [tooth(36, 51, 69), tooth(79, 94, 68.5)]
    tg = d.lin("teeth", 'gradientUnits="userSpaceOnUse" x1="64" y1="56" x2="64" y2="80"', [(0, "#CED6EE"), (30, "#F2F4FB"), (70, "#FFFFFF"), (100, "#E3E8F6")])
    lo_clip = d.clip("clip-bitelip-lo", f'<path d="{lo}" />')
    o = [f'<path d="{cav}" fill="{_tok.CAVITY[1][1]}" />', "".join(f'<path d="{t}" fill="{tg}" />' for t in side)]
    o += solid(d, "lower", lo, bb, None, stops=LIPS, bounce_c="#FF8DA8", shadow_c="#8E1048", shadow=False)
    # the bite: a dent under the two teeth and creases where the lip folds up beside them
    o.append(f'<g clip-path="{lo_clip}"><path d="M 44 62 C 48 80 56 86 65 86 C 75 86 83 80 86 62" fill="none" stroke="#7A0C3A" stroke-opacity="0.6" stroke-width="6" stroke-linecap="round" filter="{d.filt(1.8)}" />'
             f'<ellipse cx="65" cy="88.5" rx="9" ry="1.8" fill="#7A0C3A" fill-opacity="0.26" filter="{d.filt(1.6)}" /></g>')
    o += [f'<path d="{t}" fill="{tg}" />' for t in front]
    o.append('<path d="M 65 58 L 65 71" fill="none" stroke="#A7B2DB" stroke-width="1.3" stroke-linecap="round" />')
    o.append(f'<path d="{up}" transform="translate(0 2)" fill="#5C0E34" fill-opacity="0.34" filter="{d.filt(1.1)}" clip-path="{d.clip("clip-bitelip-in", f"""<path d="{bite}" />""")}" />')
    o += solid(d, "upper", up, bb, None, stops=LIPS, bounce_c="#FF8DA8", shadow_c="#8E1048", bounce=False, shadow=False)
    # the lips stay closed on both sides of the teeth
    o.append('<path d="M 15 59 C 22 61.4 30 62.4 38 61.8 L 43 61.2 M 113 58 C 106 60.2 99 61.4 91 61.4 L 87.4 61.2" fill="none" stroke="#6E1038" stroke-opacity="0.7" stroke-width="1.8" stroke-linecap="round" />')
    return o
