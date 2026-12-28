"""Sillymoji Extended set, wave 14 (Spec 27.2): the People & Body hands, posed with the RGI hand library
(scripts/people/hands.py) so both sets share one anatomy and one skin shader (Spec 15.5)."""
import os
import sys

# appended, not inserted: scripts/people has its own gen.py
sys.path.append(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "people"))
import hands as H  # noqa: E402
import reg  # noqa: E402
from kit_lane_B import MASK_OUT, SkinShape, palette, poly_d, rrect_pts, solid  # noqa: E402

# the ramp stops well short of black, so a finger that points away from the light still shows on #1E1F22
GLOVE = palette([(0, "#A78BC9"), (30, "#6B4F8A"), (58, "#553C74"), (84, "#47305F"), (100, "#3A2650")],
                "#9A5CB8", "#1E1129", "#1E1129", "#1B0E26", "#C3A9E6", "#CDB6EA")
GLOVE["rim"] = "#33204A"  # the tube shade stays dark enough to keep the fingers apart

UP = {"r": (False, 90), "l": (True, -90), "u": (False, 0), "d": (True, 180)}


def glove_rim(pose, k=(1.3, 1.5), op=0.5):
    """objlib.dark_rim() for hand shapes: a narrow band inside the edge away from the key light. Poured before the cuff, so it
    stays off the gold."""
    def fn(d, pl, tones):
        shapes = [SkinShape(g.parts, pl) for g in pose.groups]
        band = d.mask("rim", "".join(s.all_els("#FFFFFF") for s in shapes)
                      + f'<g transform="translate({-k[0]} {-k[1]})" filter="{d.filt(0.7)}">'
                      + "".join(s.all_els(MASK_OUT) for s in shapes) + "</g>")
        return [f'<g mask="{band}" opacity="{op}"><rect x="0" y="0" width="128" height="128" fill="#B3BCFF" /></g>']
    return fn


def hand(stem, look, pose_fn, tone=""):
    def fn(g):
        pose = pose_fn()
        if tone is GLOVE:
            pose.over = H.compose(glove_rim(pose), pose.over)
        svg = H.build_pose(stem, g.title, pose, (tone, tone), g.desc).render()
        g.svg = lambda: svg
    reg.sym(stem, look)(fn)


def sleeve(x0, y0, x1, y1, ramp, side="top"):
    """A cloth cuff: the gold ramp is only its colour, so it takes no metal hotspot."""
    def fn(d, pl, tones):
        pts = rrect_pts(pl, x0, y0, x1, y1, 7.0)
        xs, ys = [p[0] for p in pts], [p[1] for p in pts]
        o = solid(d, "cuff", poly_d(pts, close=True), (min(xs), min(ys), max(xs), max(ys)), ramp, shadow=False, shine=False)
        return o + [H.hem_seam(d, pl, (x0, y0, x1, y1), side, "cuff", ramp)]
    return fn


def cuffed(parts, seams, mirror, rot, ramp, **kw):
    return H.Pose([H.Group(parts, seams, **kw)], mirror=mirror, rot=rot, over=sleeve(-29, 54, 29, 78, ramp), extra_bbox=[(-29, 78), (29, 78)])


def turned(pose, mirror=None, rot=None):
    pose.mirror = pose.mirror if mirror is None else mirror
    pose.rot = pose.rot if rot is None else rot
    return pose


def palm_index(mirror, rot, ramp="blue"):
    parts, seams = H.point_hand("index", "palm", wrist=True, crease=False)
    palm = next(p for p in parts if p.name == "palm")
    palm.pts[:3] = [(-31.5, -4), (-36.5, 10), (-39.4, 23)]  # no thumb is tucked along this edge, so it has to be one curve itself
    return cuffed(parts, seams, mirror, rot, ramp, seam_op=0.58)


def back_index(point):
    mirror, rot = UP[point]
    parts, seams = H.point_hand("index", "back", flush_pinky=True)
    return cuffed(parts, seams, mirror, rot, "gold", seam_op=0.6)


def side_index(mirror, rot, ramp):
    """The side-on fist of 1f91b/1f91c with its top finger roll straightened out into the pointing index: the other three
    curled fingers step down the palm side and the short flat thumb lies along the index."""
    heel, *rolls, front = H.side_fist_groups("fold", wrist=True)
    rolls = [r for r in rolls if r.tag != "index"]
    index = H.Group([H.chain([(-12, -1.5, 9.6), (73, -1.5, 8.6)], cast=True, sheen=True)], tag="index", share="fist", shadow_k=0.72)
    front.shadow_on = front.shadow_on + ("index",)
    # the thumb lies lower than on a fist; its root reaches back to the wrist and the pad stays inside it, so neither a corner nor
    # the thumb's shadow shows on the edge
    front.parts[0].pts[7:11] = [(-44, 3.3), (-35, -0.4), (-26.5, -4.9), (-16, -11.4)]
    front.parts[1:] = H.melt(H.smooth([(-36, 11.5, 8), (-22, 3.7, 9.2), (-10, -5.5, 9.4), (2, -9, 8.6), (13, -9, 7.6)], 5), split=0.55, sheen=False)
    return H.Pose([heel, *rolls, index, front], mirror=mirror, rot=rot, over=sleeve(-72, -2, -48, 52, ramp, "right"),
                  extra_bbox=[(-72, -2), (-72, 52)])


def back_thumb(mirror, rot):
    """Thumb sign seen from behind: the fingers curl away from the viewer, so only their knuckles break the far edge of a
    smooth hand and no fingertip rolls show.  The thumb is part of the hand's own outline."""
    body = H.blob([(-14, 56), (-28, 47), (-34, 29), (-33, 8), (-28, -12), (-23, -30), (-18, -43), (-11, -47), (-4, -42), (-2.5, -29), (-3.3, -20),
                   (-2.2, -15.4), (1.7, -12), (7, -10.8), (14, -9.8), (28, -5), (31, 10), (29, 28), (25, 43), (17, 52), (3, 56)], name="palm")
    knuckles = []
    for y, x, r in ((-2, 30, 8.8), (14.5, 33.5, 9.2), (31, 31, 8.8), (44.5, 25, 7.8)):
        k = H.as_body(H.ext(H.chain([(x, y, r), (x - 14, y, r)], sheen=False)))  # a cast shadow or tube shade here nicks the knuckle valleys
        k.over_ok = True
        knuckles.append(k)
    seams = H.stub_seams(knuckles, t0=0.1, t1=1.15)
    # the index runs deeper than the others so its flat top edge carries on into the thumb web without a bump
    knuckles[0].pts[-1] = (8, -2, 8.8)
    return H.Pose([H.Group(knuckles[::-1] + [body], seams)], mirror=mirror, rot=rot)


def writing_left():
    pose = turned(H.pose_writing(), mirror=True)
    # mirrored, the pen top faces the key light and the crown bloom would bleach it
    pose.under = H.pen_under((44, -46), (-38, 40), crown=False)
    return pose


def back_victory():
    X, top, r = (-17.0, -0.5, 15.5, 26.8), (0, -13, -10, -6.5), (0, 8.4, 8.4, 7.4)
    parts, _ = H.point_hand("index", "back", flush_pinky=True)
    # keep the hand and its tucked thumb, swap the pointing finger and knuckles for a V
    body = [p for p in parts if p.name == "palm" or (p.kind == "chain" and len(p.pts) > 2)]
    middle, *knuckles = [H.ext(H.chain([(X[i], top[i] + 2.5, r[i]), (X[i], top[i] + 12, r[i])], cast=True, sheen=False)) for i in (1, 2, 3)]
    for k in knuckles:
        k.over_ok = True
    raised = [H.finger(-16, 2, 58, -11, cast=True), H.finger(1, 0, 62, 8, cast=True)]
    return cuffed(raised + knuckles[::-1] + body, H.stub_seams([middle] + knuckles, t0=0.1, t1=1.9), True, 0, "blue")


hand("1f58e", "a yellow left hand writing with a violet pen that leaves a violet squiggle at the lower right", writing_left)
hand("1f58f", "a yellow OK gesture turned on its side, thumb and index finger bent into a ring with their tips just apart, and three fingers fanned to the upper left", lambda: turned(H.pose_ok_loop(), rot=-40))
hand("1f591", "an open yellow hand with the fingers splayed wide and the thumb on the right", lambda: turned(H.pose_splayed(), mirror=True))
hand("1f592", "a yellow thumbs-up seen from the back of the hand, with four knuckles along the left edge", lambda: back_thumb(True, 0))
hand("1f593", "a yellow thumbs-down seen from the back of the hand, with four knuckles along the left edge", lambda: back_thumb(False, 180))
hand("1f594", "the back of a yellow hand in a blue cuff with the index and middle fingers raised in a V", back_victory)

for _s, _m, _r, _w in (("261c", True, -90, "left"), ("261e", False, 90, "right"), ("261f", False, 180, "down"), ("1f597", True, 180, "down")):
    hand(_s, f"the palm side of a yellow {'left ' if _s == '1f597' else ''}hand in a blue cuff, thumb folded over the curled fingers and the index finger pointing {_w}",
         lambda m=_m, r=_r: palm_index(m, r))

_DIR = {"l": "left", "r": "right", "u": "up", "d": "down"}
_SIDE = {"l": (True, 0), "r": (False, 0), "u": (False, -90), "d": (True, -90)}
for _s, _p, _dark in (("1f598", "l", 0), ("1f599", "r", 0), ("1f59e", "u", 0), ("1f59f", "d", 0),
                      ("1f59a", "l", 1), ("1f59b", "r", 1), ("1f5a0", "u", 1), ("1f5a1", "d", 1)):
    hand(_s, f"a {'plum-gloved hand in a gold cuff' if _dark else 'yellow hand in a blue cuff'} seen from the thumb side, the index finger pointing {_DIR[_p]}",
         lambda p=_p, dark=_dark: side_index(*_SIDE[p], "gold" if dark else "blue"), GLOVE if _dark else "")
for _s, _p in (("261a", "l"), ("261b", "r")):
    hand(_s, f"the palm side of a plum-gloved hand in a gold cuff, thumb folded over the curled fingers and the index finger pointing {_DIR[_p]}",
         lambda m=_p == "l", r=-90 if _p == "l" else 90: palm_index(m, r, "gold"), GLOVE)
for _s, _p in (("1f59c", "l"), ("1f59d", "r"), ("1f5a2", "u"), ("1f5a3", "d")):
    hand(_s, f"the back of a plum-gloved hand in a gold cuff with the index finger pointing {_DIR[_p]}", lambda p=_p: back_index(p), GLOVE)
