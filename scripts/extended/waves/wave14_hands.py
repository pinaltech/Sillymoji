"""Sillymoji Extended set, wave 14 (Spec 27.2): the People & Body hands, posed with the RGI hand library
(scripts/people/hands.py) so both sets share one anatomy and one skin shader (Spec 15.5)."""
import os
import sys

# appended, not inserted: scripts/people has its own gen.py
sys.path.append(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "people"))
import hands as H  # noqa: E402
import reg  # noqa: E402
from kit_lane_B import palette  # noqa: E402

GLOVE = palette([(0, "#A78BC9"), (30, "#6B4F8A"), (58, "#4A3266"), (84, "#33204A"), (100, "#241335")],
                "#9A5CB8", "#1E1129", "#1E1129", "#1B0E26", "#C3A9E6", "#CDB6EA")
GLOVE["dark"] = True

UP = {"r": (False, 90), "l": (True, -90), "u": (False, 0), "d": (True, 180)}


def hand(stem, look, pose_fn, tone=""):
    def fn(g):
        svg = H.build_pose(stem, g.title, pose_fn(), (tone, tone), g.desc).render()
        g.svg = lambda: svg
    reg.sym(stem, look)(fn)


def cuffed(parts, seams, mirror, rot, ramp, **kw):
    return H.Pose([H.Group(parts, seams, **kw)], mirror=mirror, rot=rot, over=H.cuff(-29, 54, 29, 78, ramp), extra_bbox=[(-29, 78), (29, 78)])


def turned(pose, mirror=None, rot=None):
    pose.mirror = pose.mirror if mirror is None else mirror
    pose.rot = pose.rot if rot is None else rot
    return pose


def palm_index(mirror, rot):
    parts, seams = H.point_hand("index", "palm", wrist=True)
    return cuffed(parts, seams, mirror, rot, "blue", seam_op=0.58)


def back_index(point):
    mirror, rot = UP[point]
    parts, seams = H.point_hand("index", "back")
    return cuffed(parts, seams, mirror, rot, "gold", seam_op=0.8)


def side_index(point, ramp):
    """Hand seen from the thumb side: the index runs along the back of the hand, the thumb lies on the near side and only
    the curled middle finger shows past it on the palm side."""
    mirror, rot = UP[point]
    palm = H.blob([(-23, -4), (-25, 12), (-24, 30), (-22.5, 46), (-22, 58), (-22, 72), (22, 72), (22, 58), (22, 46), (25, 30), (25, 12), (20, -2), (8, -9), (-10, -10)], name="palm")
    index = H.ext(H.chain([(-12, 6, 9.4), (-12, -49, 8.9)], cast=True))
    curl = H.as_body(H.chain(H.smooth([(7, -7, 9.2), (16, -3, 10.4), (19, 7, 10.6), (13, 16, 9.4)], 4), cast=True))  # too bent for a tube highlight
    thumb = H.melt(H.smooth([(-6, 40, 11), (-5, 24, 10.6), (0, 8, 9.8), (1, -6, 9.0)], 4), split=0.4)
    return cuffed([index, palm, curl] + thumb, [], mirror, rot, ramp)


def back_thumb(mirror, rot):
    """Thumb sign seen from behind: the fingers curl away from the viewer, so only their knuckles break the far edge of a
    smooth hand and no fingertip rolls show.  The thumb is part of the hand's own outline."""
    body = H.blob([(-14, 56), (-28, 47), (-34, 29), (-33, 8), (-28, -12), (-23, -30), (-18, -43), (-11, -47), (-4, -42), (-2.5, -29), (-3, -17),
                   (5, -11), (17, -10.8), (28, -5), (31, 10), (29, 28), (25, 43), (17, 52), (3, 56)], name="palm")
    knuckles = []
    for y, x, r in ((-2, 30, 8.8), (14.5, 33.5, 9.2), (31, 31, 8.8), (44.5, 25, 7.8)):
        k = H.as_body(H.ext(H.chain([(x, y, r), (x - 14, y, r)], sheen=False)))  # a cast shadow or tube shade here nicks the knuckle valleys
        k.over_ok = True
        knuckles.append(k)
    return H.Pose([H.Group(knuckles[::-1] + [body], H.stub_seams(knuckles, t0=0.1, t1=1.15))], mirror=mirror, rot=rot)


def writing_left():
    pose = turned(H.pose_writing(), mirror=True)
    # mirrored, the pen top faces the key light and the crown bloom would bleach it
    pose.under = H.pen_under((44, -46), (-38, 40), crown=False)
    return pose


def back_victory():
    X, top, r = (-17.0, 0.5, 19.0, 29.8), (0, 0, -10, -3), (0, 0, 8.6, 7.4)
    parts, _ = H.point_hand("index", "back")
    # keep the hand and its tucked thumb, swap the pointing finger and knuckles for a V
    body = [p for p in parts if p.name == "palm" or (p.kind == "chain" and len(p.pts) > 2)]
    knuckles = []
    for i in (2, 3):
        k = H.ext(H.chain([(X[i], top[i], r[i]), (X[i], top[i] + 10, r[i])], cast=True, sheen=False))
        k.over_ok = True
        knuckles.append(k)
    raised = [H.finger(-16, 2, 58, -11, cast=True), H.finger(1, 0, 62, 8, cast=True)]
    return cuffed(raised + knuckles[::-1] + body, H.stub_seams(knuckles, t0=0.1, t1=1.9), True, 0, "blue")


hand("1f58e", "a yellow left hand writing with a violet pen that leaves a violet squiggle at the lower right", writing_left)
hand("1f58f", "a yellow OK gesture turned upside down, thumb and index finger curled into a ring and three fingers pointing down", lambda: turned(H.pose_ok(), rot=177))
hand("1f591", "an open yellow hand with the fingers splayed wide and the thumb on the right", lambda: turned(H.pose_splayed(), mirror=True))
hand("1f592", "a yellow thumbs-up seen from the back of the hand, with four knuckles along the left edge", lambda: back_thumb(True, 0))
hand("1f593", "a yellow thumbs-down seen from the back of the hand, with four knuckles along the left edge", lambda: back_thumb(False, 180))
hand("1f594", "the back of a yellow hand in a blue cuff with the index and middle fingers raised in a V", back_victory)

for _s, _m, _r, _w in (("261c", True, -90, "left"), ("261e", False, 90, "right"), ("261f", False, 180, "down"), ("1f597", True, 180, "down")):
    hand(_s, f"the palm side of a yellow {'left ' if _s == '1f597' else ''}hand in a blue cuff, thumb folded over the curled fingers and the index finger pointing {_w}",
         lambda m=_m, r=_r: palm_index(m, r))

_DIR = {"l": "left", "r": "right", "u": "up", "d": "down"}
for _s, _p, _dark in (("1f598", "l", 0), ("1f599", "r", 0), ("1f59e", "u", 0), ("1f59f", "d", 0),
                      ("1f59a", "l", 1), ("1f59b", "r", 1), ("1f5a0", "u", 1), ("1f5a1", "d", 1)):
    hand(_s, f"a {'plum-gloved hand in a gold cuff' if _dark else 'yellow hand in a blue cuff'} seen from the thumb side, the index finger pointing {_DIR[_p]}",
         lambda p=_p, c="gold" if _dark else "blue": side_index(p, c), GLOVE if _dark else "")
for _s, _p in (("1f59c", "l"), ("1f59d", "r"), ("1f5a2", "u"), ("1f5a3", "d")):
    hand(_s, f"the back of a plum-gloved hand in a gold cuff with the index finger pointing {_DIR[_p]}", lambda p=_p: back_index(p), GLOVE)
