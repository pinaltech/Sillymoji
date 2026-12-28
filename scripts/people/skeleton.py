"""Jointed hand: one set of bones for every pose, posed with angles instead of coordinates.

Joints are points in space, turned by a camera and projected straight on to the page, so foreshortening, draw order and
the palm outline follow from the pose.  Only the skeleton is spatial: drawing and shading stay in hands.py.

Hand frame (right hand, palm to the viewer): x runs from thumb to pinky, y down to the wrist, z out of the palm towards the viewer.
"""
import math

import hands as H
from kit_lane_B import blob, chain

FINGERS = ("index", "middle", "ring", "pinky")
KNUCKLE = {"index": (-25.8, 0, 0), "middle": (-8.6, -3, 1.5), "ring": (8.6, -1, 0), "pinky": (25, 5, -2.5)}
BONES = {"index": (22, 14, 9), "middle": (25, 16, 9.5), "ring": (22.5, 14.5, 9), "pinky": (17, 10.5, 8)}
WIDTH = {"index": (8.8, 8.7, 8.5, 8.2), "middle": (8.8, 8.7, 8.5, 8.2), "ring": (8.7, 8.6, 8.4, 8), "pinky": (8.2, 8, 7.8, 7.4)}
THUMB_ROOT = (-14, 36, 5)
THUMB_BONES = (20, 17, 11)
THUMB_WIDTH = (11.6, 10.8, 9.8, 8.8)
# (centre, radius) of the balls the palm is stretched over; an edge-on palm is therefore thin without being told so
PALM = (((-8, 9, 0), 9), ((8, 10, 0), 9)) + tuple(
    ((19.4 * math.cos(math.radians(a)), 22 + 19.5 * math.sin(math.radians(a)), 1), 12.6) for a in range(0, 181, 12))
WRIST = (((-11, 60, 0), 11), ((11, 60, 0), 11))

# degrees; bending towards the palm is positive
LIMITS = {"knuckle": (-25, 95), "middle": (0, 115), "tip": (-5, 80), "splay": (-22, 22)}
THUMB_LIMITS = {"out": (-60, 85), "lift": (-15, 80), "bend": (-10, 65), "tip": (-25, 85)}


class JointError(ValueError):
    pass


def _check(name, limits, **angles):
    for k, v in angles.items():
        lo, hi = limits[k]
        if not lo <= v <= hi:
            raise JointError(f"{name}: {k} joint at {v} degrees, a hand allows {lo} to {hi}")


def _add(p, d, k):
    return tuple(a + b * k for a, b in zip(p, d))


def _cross(a, b):
    return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])


def _unit(v):
    n = math.sqrt(sum(c * c for c in v))
    return tuple(c / n for c in v)


def _turn(v, axis, deg):
    c, s = math.cos(math.radians(deg)), math.sin(math.radians(deg))
    k, d = _cross(axis, v), sum(a * b for a, b in zip(axis, v))
    return tuple(v[i] * c + k[i] * s + axis[i] * d * (1 - c) for i in range(3))


def finger_joints(name, knuckle=0.0, middle=0.0, tip=None, splay=0.0):
    """Knuckle, two joints and the centre of the fingertip.  Without a value the last joint follows the middle one, as it does
    in a relaxed hand."""
    tip = min(0.6 * middle, 70) if tip is None else tip
    _check(name, LIMITS, knuckle=knuckle, middle=middle, tip=tip, splay=splay)
    pts, bend = [KNUCKLE[name]], 0
    s = math.radians(splay)
    for length, a in zip(BONES[name], (knuckle, middle, tip)):
        bend += a
        b = math.radians(bend)
        pts.append(_add(pts[-1], (math.sin(s) * math.cos(b), -math.cos(s) * math.cos(b), math.sin(b)), length))
    return pts


def thumb_joints(out=45.0, lift=10.0, bend=0.0, tip=0.0):
    """out: from straight up (0) away from the hand (90) or across the palm (negative); lift: out of the palm's plane."""
    _check("thumb", THUMB_LIMITS, out=out, lift=lift, bend=bend, tip=tip)
    o, l = math.radians(out), math.radians(lift)
    d = (-math.sin(o) * math.cos(l), -math.cos(o) * math.cos(l), math.sin(l))
    # the thumb closes across the palm, towards the fingertips
    axis = _unit(_cross(d, (0.75, -0.55, 0.36)))
    pts = [THUMB_ROOT]
    for length, a in zip(THUMB_BONES, (0, bend, tip)):
        d = _turn(d, axis, a)
        pts.append(_add(pts[-1], d, length))
    return pts


class Camera:
    """yaw turns the thumb side towards the viewer, pitch tips the fingertips towards the viewer.  Turning on the page is the
    pose's own rot."""

    def __init__(self, yaw=0.0, pitch=0.0):
        self.y, self.p = math.radians(yaw), math.radians(pitch)

    def __call__(self, q):
        x, y, z = q
        x, z = x * math.cos(self.y) + z * math.sin(self.y), -x * math.sin(self.y) + z * math.cos(self.y)
        return (x, y * math.cos(self.p) + z * math.sin(self.p), -y * math.sin(self.p) + z * math.cos(self.p))


def _hull(points):
    pts = sorted(set(points))

    def half(seq):
        out = []
        for p in seq:
            while len(out) > 1 and (out[-1][0] - out[-2][0]) * (p[1] - out[-2][1]) - (out[-1][1] - out[-2][1]) * (p[0] - out[-2][0]) <= 0:
                out.pop()
            out.append(p)
        return out[:-1]
    return half(pts) + half(pts[::-1])


def stretched(balls, step=4.0):
    """Outline of a skin stretched over circles (x, y, r), evenly sampled for a blob()."""
    hull = _hull([(round(x + r * math.cos(k * math.pi / 24), 4), round(y + r * math.sin(k * math.pi / 24), 4)) for x, y, r in balls for k in range(48)])
    out, left = [], 0.0
    for a, b in zip(hull, hull[1:] + hull[:1]):
        L = math.dist(a, b)
        while left < L:
            out.append((a[0] + (b[0] - a[0]) * left / L, a[1] + (b[1] - a[1]) * left / L))
            left += step
        left -= L
    # a hull has arcs and straight runs; two passes of smoothing hide where one turns into the other
    for _ in range(2):
        out = [tuple((p[i] + 2 * q[i] + r[i]) / 4 for i in (0, 1)) for p, q, r in zip(out[-1:] + out[:-1], out, out[1:] + out[:1])]
    return out


def _nearest(c, poly):
    """Closest point to c on the outline, and the distance to it (negative inside)."""
    best = None
    for a, b in zip(poly, poly[1:] + poly[:1]):
        dx, dy = b[0] - a[0], b[1] - a[1]
        t = max(0.0, min(1.0, ((c[0] - a[0]) * dx + (c[1] - a[1]) * dy) / ((dx * dx + dy * dy) or 1)))
        q = (a[0] + dx * t, a[1] + dy * t)
        d = math.dist(c, q)
        if best is None or d < best[1]:
            best = (q, d)
    return best[0], -best[1] if H._inside(c, poly) else best[1]


def fillet(pts, side, bodies, r, n=8):
    """Skin that rounds the corner between other outlines (the palm) and one edge of a digit (side 1 or -1): a ball of radius r rolls out along
    the edge until it touches both, and the corner behind it is filled.  None where the two run into each other smoothly."""
    # the search has to start inside the palm, and a turned hand can have the root near its edge
    (x, y, w), (x1, y1, _) = pts[:2]
    k = 18 / math.dist((x, y), (x1, y1))
    pts = [(x - (x1 - x) * k * t, y - (y1 - y) * k * t, w) for t in (1, 2 / 3, 1 / 3)] + pts
    edge = []
    for i, (x, y, w) in enumerate(pts):
        (ax, ay, _), (bx, by, _) = pts[max(0, i - 1)], pts[min(len(pts) - 1, i + 1)]
        L = math.dist((ax, ay), (bx, by)) or 1
        edge.append((x, y, w, -(by - ay) / L * side, (bx - ax) / L * side))

    def ball(t):
        i = min(int(t), len(edge) - 2)
        x, y, w, nx, ny = (a + (b - a) * (t - i) for a, b in zip(edge[i], edge[i + 1]))
        return (x + nx * (w + r), y + ny * (w + r)), (x + nx * w, y + ny * w), (x, y)
    touch = lambda c: min((_nearest(c, b) for b in bodies), key=lambda n: n[1])
    out = lambda t: touch(ball(t)[0])[1] - r
    steps = [k / 4 for k in range(4 * (len(edge) - 1) + 1)]
    lo = hi = None
    for a, b in zip(steps, steps[1:]):
        if out(a) < 0 <= out(b):
            lo, hi = a, b
            break
    if lo is None:
        return None
    for _ in range(12):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if out(m) < 0 else (lo, m)
    c, q, mid = ball(hi)
    p = touch(c)[0]
    a0, a1 = math.atan2(q[1] - c[1], q[0] - c[0]), math.atan2(p[1] - c[1], p[0] - c[0])
    turn = (a1 - a0 + math.pi) % (2 * math.pi) - math.pi
    if abs(turn) * r < 0.5:
        return None
    arc = [(c[0] + r * math.cos(a0 + turn * k / n), c[1] + r * math.sin(a0 + turn * k / n)) for k in range(n + 1)]
    inner = (p[0] + (p[0] - c[0]) / r * 4, p[1] + (p[1] - c[1]) / r * 4)
    skin = blob(arc + [inner, pts[3][:2], mid], tension=0)
    skin.joined = True
    return skin


class Hand:
    """pose: {"index": dict(knuckle=.., middle=.., tip=.., splay=..), ..., "thumb": dict(out=.., lift=.., bend=.., tip=..)}.
    A finger that is left out is straight."""

    def __init__(self, camera=None, wrist=False, web=10, **pose):
        self.cam, self.wrist, self.web = camera or Camera(), wrist, web   # web: radius of the skin between thumb and palm
        unknown = set(pose) - set(FINGERS) - {"thumb"}
        if unknown:
            raise JointError(f"no such digit: {', '.join(sorted(unknown))}")
        self.joints = {f: finger_joints(f, **pose.get(f, {})) for f in FINGERS}
        self.joints["thumb"] = thumb_joints(**pose.get("thumb", {}))
        self.widths = {**WIDTH, "thumb": THUMB_WIDTH}
        self.flat = {k: [self.cam(p) for p in v] for k, v in self.joints.items()}

    def tip(self, digit):
        return self.flat[digit][-1]

    def gap(self, a, b):
        """Distance on the page between two fingertips; negative when they overlap."""
        return math.dist(self.tip(a)[:2], self.tip(b)[:2]) - self.widths[a][-1] - self.widths[b][-1]

    def digit(self, name):
        pts = [(p[0], p[1], r) for p, r in zip(self.flat[name], self.widths[name])]
        # a bone that points at the viewer has no length on the page, and bent() needs one
        keep = pts[:1]
        for p in pts[1:]:
            if math.dist(p[:2], keep[-1][:2]) > 2.5:
                keep.append(p)
        if len(keep) == 1:
            keep.append((keep[0][0], keep[0][1] + 0.5, pts[-1][2]))
        if self.raised(name) and name != "thumb":
            # the root reaches down into the palm, or its round end shows at the side of the hand
            x, y, _ = self.cam(self.root(name))
            if math.dist((x, y), keep[0][:2]) > 2.5:
                keep.insert(0, (x, y, self.widths[name][0] - 1))
        return H.bent(keep, 8.0, 5)

    def raised(self, name):
        """Not folded: the first bone leaves the palm along its plane rather than out of it."""
        a, b = self.joints[name][:2]
        return abs(a[2] - b[2]) < 0.9 * math.dist(a, b)

    def root(self, name):
        """Where a finger ends inside the palm.  A finger that leans out runs straight on; leaning in or bent, that would bring
        it out at the side or the back of the hand."""
        (x, y, z), (x1, y1, z1) = self.joints[name][:2]
        L = math.dist((x, y, z), (x1, y1, z1))
        d = ((x - x1) / L, (y - y1) / L) if abs(z1 - z) < 0.5 * L else (0, 1)
        if d[0] * x > 0:
            d = (0, 1)
        return (x + d[0] * 13, y + d[1] * 13, z)

    def fillets(self, palm):
        out = []
        for n in FINGERS + ("thumb",):
            pts = self.digit(n)
            if not self.raised(n) and (n != "thumb" or math.dist(pts[0][:2], pts[-1][:2]) < 25):
                continue
            for side in (1, -1):
                # between two fingers the skin is a small web, towards the thumb a wide one, on the outside a long soft bend
                (x, y, _), (x1, y1, _) = pts[0], pts[-1]
                other = self.flat[{"index": "middle", "pinky": "ring"}.get(n, "index")][0]
                edge_on = n != "thumb" and abs(math.sin(self.cam.y)) > 0.85
                if edge_on:   # the fingers lie behind each other: one side is the back of the hand, the other faces the thumb
                    other = self.flat["thumb"][3]
                inner = (-(y1 - y) * (other[0] - x) + (x1 - x) * (other[1] - y)) * side > 0
                r = (self.web if inner else 60) if n == "thumb" else 3.5 if inner or (n in ("middle", "ring") and not edge_on) else 60
                bodies = [palm]
                if n == "thumb" and inner and math.dist(self.joints["index"][0], self.joints["index"][3]) > 0.95 * sum(BONES["index"]):
                    bodies.append(H._outline(blob(stretched(self.digit("index")[:9])), 2))
                for k in (r, r / 2, r / 4, r / 8):   # a tight corner has no room for the large ball
                    f = fillet(pts, side, bodies, k)
                    if f:
                        out.append(f)
                        break
        return out

    def depth(self, name):
        """How far the digit past its first joint lies in front of the palm."""
        palm = self.cam((0, 25, 0))[2]
        return sum(p[2] for p in self.flat[name][1:]) / 3 - palm

    def doubled(self, name):
        """The digit turns back over itself on the page: it has no one lit side, so shade along it shows up as smudges."""
        p = [q[:2] for q in self.flat[name]]
        bones = [(b[0] - a[0], b[1] - a[1]) for a, b in zip(p, p[1:]) if math.dist(a, b) > 4]
        return any(a[0] * b[0] + a[1] * b[1] < 0 for a, b in zip(bones, bones[1:]))

    def palm(self):
        balls = PALM + (WRIST if self.wrist else ())
        for n in ("index", "pinky"):
            # the side of the palm takes in the root of the outer finger, or reaches past the tip of a folded one
            (x, y, z), r = KNUCKLE[n], WIDTH[n][0]
            if self.raised(n):
                balls += ((self.root(n), r + 0.15),)
                if abs(self.joints[n][1][2] - z) < 0.5 * BONES[n][0]:
                    balls += (((x, y + 6, z), r + 0.1),)
            else:
                balls += (((x, y + 11, z), r - 0.2), ((x, y + 20, z), r - 0.8))
        return blob(stretched([(*self.cam(c)[:2], r) for c, r in balls]), name="palm")

    def parts(self, front=(), behind=(), order=None):
        """Skin parts from back to front.  A digit in front of the palm melts into it, one behind it comes out from under its
        edge.  front/behind/order overrule the depth where digits lie in the palm's own plane."""
        # level digits: the left one last, so that it shades its neighbour away from the light
        side = 1 if self.cam((1, 0, 0))[0] > 0 else -1
        order = order or sorted(self.flat, key=lambda n: (round(self.depth(n) / 4), -side * self.flat[n][0][0]))
        before = lambda n: n in front or (n not in behind and self.depth(n) > 11)
        # the palm is there twice: below the digits for the outline, above their roots with a soft edge
        palm, over = self.palm(), self.palm()
        palm.name, over.soft = "", True
        out = [H.ext(p) for p in [palm] + self.fillets(H._outline(palm, 3))]
        for n in order:
            if not before(n):
                # level with the palm the thumb has nothing below it to shade
                c = H.ext(chain(self.digit(n), cast=n != "thumb"))
                c.over_ok = c.arch = c.joined = True
                # a knuckle that only peeps over the edge of the palm needs no shade of its own
                c.halo = n != "thumb" and math.dist(self.flat[n][0][:2], self.flat[n][3][:2]) > 20
                out.append(c)
        out.append(over)
        for n in order:
            if before(n):
                ps = H.melt(self.digit(n), split=0.3)
                for q in ps:
                    q.over_ok = q.arch = q.joined = True
                    q.tube = not self.doubled(n)
                ps[0].halo = True
                out += ps
        return out


# ------------------------------------------------------------------ poses
FOLDED = dict(knuckle=88, middle=100)
FIST = {f: FOLDED for f in FINGERS}
ACROSS = dict(out=-54, lift=52, bend=8, tip=14)   # thumb laid over the folded fingers


def _pose(hand, front=(), behind=(), order=None, skin=None, **kw):
    cuff = kw.pop("cuff", None)
    pose = H.Pose([H.Group(hand.parts(front, behind, order), tag="hand", **(skin or {}))], **kw)
    pose.cuff = cuff   # centre of the cuff before the pose is turned
    return pose


def _cuffed(hand, half=28, along=66, **kw):
    x, y, _ = hand.cam((0, along, 0))
    return dict(cuff=(x, y), over=H.cuff_at(x, y, 0, half, 11), extra_bbox=[(x - half + 3, y + 8.4), (x + half - 3, y + 8.4)], **kw)


def _raised(**fingers):
    """Front view with only the named fingers raised."""
    return {f: fingers.get(f, FOLDED) for f in FINGERS} | {"thumb": fingers.get("thumb", ACROSS)}


def pose_victory():
    return _pose(Hand(**_raised(index=dict(splay=-10), middle=dict(splay=9))))


def pose_crossed():
    hand = Hand(**_raised(index=dict(knuckle=8, splay=22), middle=dict(splay=-21)))
    return _pose(hand, behind=("index", "middle"), order=["pinky", "ring", "middle", "index", "thumb"])


def pose_point_up():
    return _pose(Hand(**_raised(index={})))


def pose_middle():
    return _pose(Hand(**_raised(middle={})))


def pose_horns():
    return _pose(Hand(**_raised(index=dict(splay=-6), pinky=dict(splay=9))))


def pose_lovesign():
    return _pose(Hand(**_raised(index=dict(splay=-6), pinky=dict(splay=10), thumb=dict(out=62, lift=0, bend=-5))))


def pose_callme():
    return _pose(Hand(**_raised(pinky=dict(splay=22), thumb=dict(out=50, lift=0, bend=-5))), rot=15, box=(8, 12, 120, 116))


def pose_raised_fist():
    return _pose(Hand(**FIST, thumb=ACROSS))


def pose_side_fist(mirror=False):
    """Fist bump to the left: the raised fist laid on its side, knuckles in front, wrist in the cuff."""
    hand = Hand(wrist=True, **FIST, thumb=ACROSS)
    return _pose(hand, mirror=not mirror, rot=82 if mirror else -82, box=(12, 16, 116, 112), **_cuffed(hand))


def pose_thumbs_up():
    return _pose(Hand(**FIST, thumb=dict(out=80, lift=0, bend=-8, tip=-12)), rot=90)


def pose_thumbs_down():
    return _pose(Hand(**FIST, thumb=dict(out=80, lift=0, bend=-8, tip=-12)), rot=90, mirror=True)


SPLAYED = dict(index=dict(splay=-12), middle=dict(splay=-3), ring=dict(splay=6), pinky=dict(splay=16), thumb=dict(out=55, lift=5))
RELAXED = dict(index=dict(splay=-6), middle=dict(splay=-1), ring=dict(splay=4), pinky=dict(splay=10), thumb=dict(out=48, lift=5))
CLOSED = dict(index=dict(splay=-2), middle={}, ring=dict(splay=2), pinky=dict(splay=4), thumb=dict(out=42, lift=5))


def pose_splayed():
    return _pose(Hand(**SPLAYED))


def pose_raised():
    return _pose(Hand(**CLOSED))


def pose_back():
    return _pose(Hand(Camera(180), **RELAXED))


def pose_vulcan():
    return _pose(Hand(index=dict(splay=-10), middle=dict(splay=-10), ring=dict(splay=14), pinky=dict(splay=14), thumb=dict(out=52, lift=5)))


def pose_wave():
    lines = [H.arc_pts(0, 6, 66, 205, 227, 5), H.arc_pts(0, 6, 78, 208, 230, 5)]
    return _pose(Hand(**RELAXED), rot=16, under=H.motion_lines(lines, 4.4), extra_bbox=[p for ln in lines for p in ln])


def pose_backhand(mirror=False, rot=0.0, **raised):
    """Back of the hand; the index alone is raised unless other fingers are named."""
    hand = Hand(Camera(180), wrist=True, **{**_raised(**(raised or dict(index={}))), "thumb": dict(out=30, lift=58, bend=5, tip=5)})
    return _pose(hand, mirror=not mirror, rot=rot, **_cuffed(hand))


def pose_palm_index(mirror=False, rot=0.0):
    """Palm side of a cuffed hand with the index raised."""
    hand = Hand(wrist=True, **_raised(index={}))
    return _pose(hand, mirror=mirror, rot=rot, **_cuffed(hand))


def pose_sideways(mirror=False, rot=90.0, back=False, thumb=None):
    hand = Hand(Camera(180 if back else 0), wrist=True, **{**CLOSED, "thumb": thumb or dict(out=40, lift=8, tip=10)})
    return _pose(hand, mirror=mirror, rot=rot, box=(12, 14, 116, 114), **_cuffed(hand))


def pose_ok(rot=0.0):
    """Seen from the pinky side of the palm, so the ring of thumb and index opens beside the hand."""
    return _pose(Hand(Camera(-55), index=dict(knuckle=45.9, middle=48.9, tip=22), middle=dict(knuckle=6, middle=8, splay=-6),
                      ring=dict(knuckle=-3, middle=5, splay=5), pinky=dict(knuckle=-12, middle=5, splay=15), thumb=dict(out=38.2, lift=50.5, bend=4.9, tip=24.2)), rot=rot)


def pose_pinching():
    """Seen from the pinky side of the palm: index and thumb reach out beside the hand, the other three are folded on it."""
    fold = dict(knuckle=88, middle=98, tip=50)
    return _pose(Hand(Camera(-48, 5), index=dict(knuckle=65.3, middle=13.6, tip=12.4), middle=fold, ring=fold, pinky=fold,
                      thumb=dict(out=58.3, lift=37.8, bend=7.1, tip=11.9)), rot=-14, box=(10, 12, 118, 116))


def pose_pinched():
    """Seen from the thumb side and a little from behind: the fingertips gather on the tip of the thumb, and each finger steps out
    behind the one before."""
    fingers = {f: dict(knuckle=k, middle=26 + 3 * i, tip=6 + i, splay=s) for i, (f, k, s) in enumerate(zip(FINGERS, (69.1, 77.8, 67.2, 56.7), (6, 2, -4, -12)))}
    hand = Hand(Camera(112), wrist=True, web=4, thumb=dict(out=16, lift=58.1, bend=7.1, tip=11.9), **fingers)
    return _pose(hand, mirror=True, rot=38, box=(12, 10, 116, 118), **_cuffed(hand, half=21))


def pose_oncoming_fist():
    return _pose(Hand(Camera(0, 45), **FIST, thumb=dict(out=-60, lift=42, bend=0, tip=12)), box=(10, 16, 118, 112))


def pose_thumb_sign(mirror=False):
    return _pose(Hand(**FIST, thumb=dict(out=80, lift=0, bend=-5, tip=-5)), mirror=mirror)


def _pair(hand, at, rot, tag="h", sc=1.0):
    """The hand and its mirror image: at is the place of the left one, rot turns it."""
    return [H.placed((hand.parts(), []), H.Place(s * at[0], at[1], s * rot, s < 0, sc), 0, tag + ("l" if s < 0 else "r")) for s in (-1, 1)]


def pose_open_hands():
    return H.Pose(_pair(Hand(**{**RELAXED, "thumb": dict(out=42, lift=5)}), (43, 14), 16, sc=0.82), box=(6, 12, 122, 116))


def pose_raising_hands():
    rays = [[(-24, -42), (-33, -58)], [(0, -48), (0, -66)], [(24, -42), (33, -58)]]
    return H.Pose(_pair(Hand(**RELAXED), (41, 26), 10, sc=0.72), over=H.motion_lines(rays, 5.2, color="#FF9F1C"), extra_bbox=[p for r in rays for p in r])


def pose_clap():
    """Two flat hands joined at the heels and open at the fingertips, both thumbs on the same side as in a real clap."""
    # fingers pressed together: through a gap the shadow on the far hand shows as a dark sliver
    parts = Hand(index=dict(splay=2), ring=dict(splay=-2.5), pinky=dict(splay=-4), thumb=dict(out=42, lift=5)).parts()

    def turned(x, y, deg, tag):
        a = math.radians(deg)   # (x, y) is the heel of the hand
        return H.placed((parts, []), H.Place(x + math.sin(a) * 38, y - math.cos(a) * 38, deg, True, 0.84), 0, tag)
    far, near = turned(2, 42, -50, "hb"), turned(20, 42, -16, "hf")
    near.skin.update(shadow_k=1.2)
    rays = [[(-17, -52), (-22, -66)], [(7, -55), (10, -70)], [(30, -47), (40, -58)]]
    return H.Pose([far, near], over=H.motion_lines(rays, 4.8), extra_bbox=[p for r in rays for p in r])


def pose_nail_polish():
    hand = Hand(**RELAXED)
    tips = [(*hand.tip(f)[:2], RELAXED[f]["splay"]) for f in FINGERS]
    x, y = tips[1][:2]
    return _pose(hand, rot=10, over=H.nail_polish(tips), extra_bbox=[(x - 33, y - 30), (x - 25, y - 32)])


def pose_heart_hands():
    fingers = {f: dict(knuckle=1.3 + 1.5 * i, middle=91.2 - 6 * i, tip=16.2 - 3 * i) for i, f in enumerate(FINGERS)}
    hand, rot = Hand(Camera(105), thumb=dict(out=46.4, lift=80, bend=-9.9, tip=-24.9), **fingers), 25.9
    reach = H.Place(0, 0, rot)(*hand.tip("index")[:2])[0] + WIDTH["index"][-1]
    return H.Pose([H.placed((hand.parts(), []), H.Place(s * reach, 0, -rot * s, s > 0), 0, "hl" if s < 0 else "hr") for s in (-1, 1)], box=(6, 10, 122, 118))
