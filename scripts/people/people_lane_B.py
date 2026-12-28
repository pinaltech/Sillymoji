"""Lane B person-gesture / person-activity / person-sport poses (built on rig_lane_B + core)."""
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from rig_lane_B import *
import rig_lane_B as R
from kit_lane_B import mix, rot_pt
from hands import _outline as outline, smooth
from skeleton import stretched

HIP = (64, 78)
NECK = (64, 50)
HEAD = (64, 29)


def front_torso(hip, neck, r=(14.5, 13.5, 12.6), w=10.4):
    """Torso seen from the front: the shoulders are its widest part and lie right under the neck, level with the arm roots
    (SHOULDER); it narrows to the waist and ends in the round hem."""
    ux, uy = neck[0] - hip[0], neck[1] - hip[1]
    L = math.hypot(ux, uy)
    ux, uy = ux / L, uy / L
    at = lambda x, up: (hip[0] + ux * up - uy * x, hip[1] + uy * up + ux * x)
    top = L - R.SHOULDER
    balls = [(*at(s * w, top - 0.4), 6.2) for s in (-1, 1)] + [(*at(0, L + 1), 8.4), (*at(0, L * 0.45), r[1] - 1.4), (*hip, r[2])]
    return as_body(blob(stretched(balls, 3.0), cast=True))


def torso_chain(hip, neck, r=(14.5, 13.5, 12.6)):
    mid = ((hip[0] + neck[0]) / 2, (hip[1] + neck[1]) / 2)
    return as_body(chain([(neck[0], neck[1] + 3.5, r[0]), (mid[0], mid[1], r[1]), (hip[0], hip[1], r[2])], cast=True, sheen=False))


def neck_part(neck, head, r=5.0):
    c = chain([(neck[0], neck[1] + 4, r + 1.8), (head[0], head[1] + 10, r)], cast=False, sheen=False)
    c.tube = False   # a connector under the chin, not a limb
    return c


def pelvis_front(hip=HIP, half=5.0, r=7.8):
    # spec 15.7: no wider than the shirt hem above it, or the hips bulge out as a separate ball under the shirt
    c = chain([(hip[0] - half, hip[1] + 3, r), (hip[0] + half, hip[1] + 3, r)], cast=True, sheen=False)
    c.tube = False   # hip block under the hem, not a limb
    return c


def stand_legs(F, hip=HIP, spread=2.0, bend=(0, 0), hem=12.6):
    """hem: radius of the shirt hem, the last value of r in stand_body()."""
    la, lp = leg_chain((hip[0] - 5.6, hip[1] + 3), -spread + bend[0], -spread * 0.2 + bend[1], r=(7.4, 6.8, 6.0))
    ra, rp = leg_chain((hip[0] + 5.6, hip[1] + 3), spread - bend[0], spread * 0.2 - bend[1], r=(7.4, 6.8, 6.0))
    for leg, o in ((la, -1), (ra, 1)):   # spec 15.7: trim the outer edge to the hem, the inner edge and the slit stay
        over = [max(0, o * (x - hip[0]) + r - hem) / 2 for x, _, r in leg.pts]
        leg.pts = [(x - o * e, y, r - e) for (x, y, r), e in zip(leg.pts, over)]
    F.seg("pants", pelvis_front(hip, r=hem - 5), la, ra)
    F.seg("shoe", shoe(lp[2], 0), shoe(rp[2], 0))


def stand_body(F, hip=HIP, neck=NECK, head=HEAD, r=(14.5, 13.5, 12.6)):
    F.seg("skin", neck_part(neck, head))
    F.seg("shirt", front_torso(hip, neck, r))


def on_parts(tag, parts, *marks):
    """Marks painted only where the given parts are, so none can leave the garment or prop it belongs to."""
    def fn(doc, pl):
        msk = doc.mask(f"on-{tag}", SkinShape(parts, pl).all_els("#FFFFFF"))
        return [f'<g mask="{msk}">' + "".join(x for m in marks for x in m(doc, pl)) + "</g>"]
    return fn


def fold_marks(folds, color, op=0.45):
    """Cloth folds: each (foot, bend, tip, half-width) is a wedge, widest at the edge it starts from and running out to a point."""
    def fn(doc, pl):
        d = ""
        for a, b, c, w in folds:
            d += (f"M {pt(pl(a[0] - w, a[1]))} Q {pt(pl(b[0] - w * 0.5, b[1]))} {pt(pl(*c))} "
                  f"Q {pt(pl(b[0] + w * 0.5, b[1]))} {pt(pl(a[0] + w, a[1]))} Z ")
        return [f'<path d="{d.strip()}" fill="{color}" fill-opacity="{op}" />']
    return fn


def shoulders(neck, w=10.4, dy=R.SHOULDER):
    return (neck[0] - w, neck[1] + dy), (neck[0] + w, neck[1] + dy)


def pose_stand(F, arms=((-6, -3), (6, 3)), mouth="smile", brows=None, tilt=0.0, eyes="open", head_dx=0.0):
    stand_legs(F)
    stand_body(F)
    F.place_head(HEAD[0] + head_dx, HEAD[1], tilt=tilt, look=0.0, mouth=mouth, brows=brows, eyes=eyes)
    sl, sr = shoulders(NECK)
    for sh, (a1, a2) in zip((sl, sr), arms):
        ar, p = arm_chain(sh, a1, a2)
        F.seg("shirt", ar)
        F.seg("skin", hand_part(p[2]))


# Gestures are busts (spec 15.4): the figure is cropped at the waist, so the face and hands that carry the meaning are large.
BUST_NECK, BUST_BASE = 67.0, 118.0


def bust_torso(hw=30.0, top=BUST_NECK, bottom=BUST_BASE, cx=64.0, drop=19.0, r=8.0, apex=None):
    """Shoulders to waist with a flat, round-cornered base (same contour as core.Actor.torso_d), sampled densely for blob().
    apex: x of the neck, where the shoulders peak; off-centre heads need it, or one shoulder falls away beside the neck."""
    pts = []
    ax = cx if apex is None else apex
    wl, wr = ax - (cx - hw), (cx + hw) - ax

    def bez(*p, n=9):
        for k in range(n):
            t = k / n
            u = 1 - t
            pts.append(tuple(u ** 3 * a + 3 * u * u * t * b + 3 * u * t * t * c + t ** 3 * d for a, b, c, d in zip(*p)))
    k = r * 0.45
    bez((cx - hw, top + drop), (cx - hw, top + drop * 0.6), (ax - wl * 0.7, top), (ax, top))
    bez((ax, top), (ax + wr * 0.7, top), (cx + hw, top + drop * 0.6), (cx + hw, top + drop))
    bez((cx + hw, top + drop), (cx + hw, top + drop + 6), (cx + hw, bottom - r - 6), (cx + hw, bottom - r), n=4)
    bez((cx + hw, bottom - r), (cx + hw, bottom - k), (cx + hw - k, bottom), (cx + hw - r, bottom), n=5)
    bez((cx + hw - r, bottom), (cx + hw - r - 12, bottom), (cx - hw + r + 12, bottom), (cx - hw + r, bottom), n=8)
    bez((cx - hw + r, bottom), (cx - hw + k, bottom), (cx - hw, bottom - k), (cx - hw, bottom - r), n=5)
    bez((cx - hw, bottom - r), (cx - hw, bottom - r - 6), (cx - hw, top + drop + 6), (cx - hw, top + drop), n=4)
    return blob(pts)


def neck_column(F, cx, y0, s):
    """The neck behind the shirt.  Where a shoulder falls away below the neckline, the straight side of the neck runs on
    down to the shirt."""
    w = R.C.NECK_W
    F.prop(lambda doc, pl: [neck_path(F, doc, pl, cx, y0, s, f"M {-w} -7 L {-w} 9 L {w} 9 L {w} -7 Z")])


def neck_path(F, doc, pl, cx, y0, s, d):
    X, Y = pl(cx, y0)
    k = s * pl.sc
    fill = doc.linear("bust-neck", X, Y - 1.5 * k, X, Y + 6 * k, R.C.neck_stops(R.TONE_CP[F.tone] if F.tone else "yellow"))
    return f'<path d="{R.C.map_path(d, lambda x, y: (X + x * k, Y + y * k), k, k)}" fill="{fill}" />'


def bust_neck(F, cx, y0, s, ring=True):
    """The neck and crew neckline of core.Actor for a bust built from segments; y0 = top of the shoulders."""
    def fn(doc, pl):
        X, Y = pl(cx, y0)
        k = s * pl.sc
        out = [neck_path(F, doc, pl, cx, y0, s, R.C.neck_d(0))]
        if ring:
            body = doc.mask("bust-collar", SkinShape([p for kind, m, ps in F.items if kind == "seg" and m == "shirt" for p in ps], pl).all_els("#FFFFFF"))
            out.insert(0, f'<g mask="{body}"><ellipse cx="{f(X)}" cy="{f(Y + 1.5 * k)}" rx="{f(8.6 * k)}" ry="{f(5.4 * k)}" fill="{F.mats["shirt"]["shadow"]}" fill-opacity="0.34" /></g>')
        return out
    F.prop(fn)


def bust(F, cy=42.0, hw=30.0, s=1.2, cx=64.0, neck=0.0, **head):
    """Back hair, torso and neck (neck: how much further below the head the shoulders sit); returns the callable that adds the head, so a pose can put arms behind or in front of it."""
    hw *= {"man": 1.0, "woman": 0.9, "person": 0.95}[F.gender]
    add_head = F.place_bust_head(cx, cy, s=s, **head)
    top = cy + 25 + neck
    neck_column(F, cx, top, s)
    F.seg("shirt", bust_torso(hw, top=top, apex=cx))
    bust_neck(F, cx, top, s)
    return add_head


def bust_hand(x, y, rot, mirror=False, sc=0.27, spread=2.0, back=False, thumb=True):
    """A real hand (hands.open_hand) at bust scale. (x, y) is the wrist and the fingers point along rot (0 = up)."""
    import hands as H
    parts, _ = H.open_hand(spread=spread, thumb=thumb) if spread > 3 else H.open_hand(tips=(46, 53, 49, 40), angs=[-1, 0, 1, 2], together=1.0,
                                                                                     splay_thumb=-6, palm_wide=32.0, xoff=(2.4, 0.8, -0.8, -2.4), thumb=thumb)
    off = Place(0, 0, rot, mirror, sc)(2, 50)
    pl = Place(x - off[0], y - off[1], rot, mirror, sc)
    out = [xf_part(p, pl) for p in H.Group(parts).parts]
    for p in out:
        p.hand = True
    return out


def sleeve(F, *pts, r=(9.4, 8.6, 7.2)):
    """Shoulder, elbow, wrist: the arm of a bust, its shoulder melted into the torso (spec 15.7)."""
    n = 16   # at bust scale a bent elbow shows facets with fewer steps
    c = chain(smooth([(x, y, q) for (x, y), q in zip(pts, r)], n), cast=True)
    n = round(n * 0.7)
    root = chain(c.pts[:n + 1], cast=False, sheen=False)
    root.melted_root = True
    F.seg("shirt", chain(c.pts[n:], cast=True), root)


def pose_frown(F):
    """1f64d: the head hangs forward to one side, eyes on the ground."""
    bust(F, cy=46, neck=-4, mouth="frown", brows="worried", tilt=-9)()


def pose_pout(F):
    bust(F, mouth="scowl", brows="furious")()


def pose_no(F):
    """1f645: the forearms cross in a big X in front of the chest, open hands up beside the face."""
    head = bust(F, cy=40, mouth="flat")
    head()
    # both upper arms first: each shoulder is behind the other arm's forearm
    arms = [(k, smooth([(64 - k * 20.5, 78.5, 9.6), (64 - k * 31, 106, 9.0), (64 + k * 31, 72, 7.4)], 16)) for k in (1, -1)]
    for k, p in arms:
        upper = chain(p[:14], cast=False, sheen=False)
        upper.melted_root = True
        F.seg("shirt", upper)
    for k, p in arms:
        F.seg("skin", *bust_hand(64 + k * 33, 69, k * 34, k < 0, 0.27))
        fore = chain(p[13:], cast=True)
        fore.lit_side = -k   # one forearm points at the light, where the lit side would flip
        F.seg("shirt", fore)


def pose_ok(F):
    """1f646: the arms make a big O and the fingertips meet above the hair."""
    head = bust(F, cy=54, s=1.05, hw=27, mouth="smile")
    for k in (-1, 1):
        x = lambda v: 64 + k * (v - 64)
        F.seg("skin", *bust_hand(x(88), 17.5, -k * 74, k > 0, 0.25, thumb=False))
        c = chain(smooth([(x(81.5), 89.5, 8.8), (x(101), 76, 8.6), (x(109), 52, 8.0), (x(103), 30, 7.2), (x(89), 18, 6.4)], 16), cast=True)
        root = chain(c.pts[:17], cast=False, sheen=False)
        root.melted_root = True
        arm = chain(c.pts[16:], cast=True)
        arm.lit_side = -1   # the right forearm ends pointing at the light, where the lit side would flip
        F.seg("shirt", arm, root)
    head()


def pose_tip(F):
    """1f481: one hand held out flat, palm up, beside the shoulder."""
    bust(F, cx=56, mouth="smile", tilt=5)()
    fingers = chain(smooth([(100, 75, 7.4), (111, 74, 6.2), (121, 69, 4.6)]), cast=True, sheen=False)
    thumb = chain([(100, 72, 5.0), (105, 62, 3.6)], cast=True, sheen=False)
    F.seg("skin", thumb, chain([(96, 83, 4.6), (100.5, 76, 6.0)], cast=True, sheen=False), fingers)
    sleeve(F, (74.6, 81), (90, 107), (96.6, 82.4), r=(9.6, 8.8, 6.8))


def pose_raise(F):
    """1f64b: one arm straight up, open hand above the head."""
    head = bust(F, cx=54, cy=50, s=1.12, mouth="grin")
    F.seg("skin", *bust_hand(97, 38, 8, False, 0.31, spread=7))
    sleeve(F, (71, 88), (91, 77), (96, 41), r=(9.6, 9.2, 7.4))
    head()


def pose_deaf(F):
    """1f9cf: the index finger points at the ear, the other fingers curled."""
    bust(F, cx=58, mouth="smile", tilt=-4)()
    fist = [chain([(92, 47, 4.0), (82.5, 43.5, 3.6)], cast=True), blob([(89, 42), (97, 41), (103, 47), (103, 57), (98, 63), (91, 61), (87, 52)], cast=True)]
    fist += [chain([(97, y, 3.5), (90, y + 0.6, 3.3)], cast=True) for y in (60.5, 56, 51.5)]
    F.seg("skin", *fist)
    sleeve(F, (76.6, 81), (103, 100), (99, 65), r=(9.6, 9.0, 7.0))


def pose_bow(F):
    """1f647: bowing to the floor toward the viewer: the crown of the head fills most of the head, the face is foreshortened below it,
    and both forearms and flat hands lie on one line at the bottom, fingertips turned in.  The back rounds off behind the head."""
    F.seg("shirt", blob([(20, 104), (19, 88), (27, 72), (42, 61), (64, 57), (86, 61), (101, 72), (109, 88), (108, 104), (64, 105)], tension=0.9))
    F.place_head(64, 72, s=1.22, mouth="none", eyes="hidden", extra=bowed_head, layer="front")
    for k in (-1, 1):
        x = lambda v: 64 + k * v
        F.seg("skin", *bust_hand(x(28), 108, -k * 94, k < 0, 0.26, thumb=False))
        sleeve(F, (x(36), 85), (x(47), 99), (x(29), 107), r=(9.8, 9.2, 7.8))


def crown_hair(y):
    """The hair of a head bent forward, down to a low hairline at unit-head y."""
    d = (f"M -18.3 {y} C -21 -15 -13 -29.4 0 -29.4 C 13 -29.4 21 -15 18.3 {y} C 16.4 {y + 2} 13 {y + 2.9} 9 {y + 2.3} "
         f"C 4 {y + 1.4} -1 {y + 1.8} -5 {y + 3.2} C -10 {y + 4.6} -15.6 {y + 3.4} -18.3 {y} Z")
    return lambda a, pl: f'<path d="{a.h(d)}" fill="{a.hair_fill(34)}" />'


def bowed_head(a, pl):
    """Hair and features of a deeply bowed head: the closed eyes and the mouth sit close together near the chin."""
    lids = " ".join(f"M {k * 6.3 - 2.9} 8.8 Q {k * 6.3} 11.8 {k * 6.3 + 2.9} 8.8" for k in (-1, 1))
    return (crown_hair(1.6)(a, pl) + f'<g fill="none" stroke="{C.PLUM}" stroke-linecap="round"><path d="{a.h(lids)}" stroke-width="{f(1.9 * a.s)}" />'
            f'<path d="{a.h("M -3 15.2 L 3 15.2")}" stroke-width="{f(2 * a.s)}" /></g>')


def pose_facepalm(F):
    """1f926: the palm covers one side of the face and the fingertips run up over the hair, which outlines them.  The other eye is
    closed.  A bare wrist joins the hand to the sleeve."""
    bust(F, cx=56, mouth="frown", tilt=5, eyes="down")()
    k = F.mats["skin"]
    deep = mix(k["shadow2"], "#3B1A2E", 0.35)   # skin on skin: the usual warm shadow does not part the hand from the face
    if F.tone in ("fe", "ff"):
        deep = mix(deep, "#2D1324", 0.75)
    F.mat("palm", dict(k, cast=(deep, deep), cast_k={"fe": 1.5, "ff": 2.4}.get(F.tone, 1.0)))
    hand = bust_hand(82, 57, -26, False, 0.38, spread=5, thumb=False) + [as_body(chain([(76.7, 46.2, 7.8), (90.5, 74, 6.4)], sheen=False))]

    def edge(doc, pl):
        x, y = pl(56, 42)
        face = doc.mask("palm-face", f'<ellipse cx="{f(x)}" cy="{f(y)}" rx="{f(pl.r(20.4))}" ry="{f(pl.r(25.2))}" transform="rotate({-5 if pl.mirror else 5} {f(x)} {f(y + pl.r(21.6))})" fill="#FFFFFF" />')
        return [f'<g mask="{face}"><g filter="{doc.filt(1.2)}" opacity="{0.6 if F.tone == "ff" else 0.42}" transform="translate(-1.5 0.9)">{SkinShape(hand, pl).all_els(deep)}</g></g>']
    if F.tone in ("fe", "ff"):   # the shadow falls to the right, so the left edge of the hand needs its own on dark skin
        F.prop(edge)
    F.seg("palm", *hand)
    x = {"man": 0, "woman": -3.4, "person": -1.2}[F.gender]   # narrower shoulders: no sliver of background between arm and chest
    sleeve(F, (75 + x, 81.5), (105.6 + x * 0.7, 96), (90, 72), r=(10.4, 9.4, 7.8))


def pose_shrug(F):
    """1f937: raised shoulders, both palms turned up at the sides."""
    bust(F, cy=43, hw=27, s=1.12, mouth="smirk", tilt=6, brows="raised")()
    for k in (-1, 1):
        x = lambda v: 64 + k * (v - 64)
        F.seg("skin", *bust_hand(x(101.5), 77, k * 48, k > 0, 0.27))
        sleeve(F, (x(80), 82), (x(93), 105), (x(101), 80), r=(9.2, 8.4, 6.8))


GESTURES = {
    "1f64d": pose_frown, "1f64e": pose_pout, "1f645": pose_no, "1f646": pose_ok, "1f481": pose_tip,
    "1f64b": pose_raise, "1f9cf": pose_deaf, "1f647": pose_bow, "1f926": pose_facepalm, "1f937": pose_shrug,
}


# ------------------------------------------------------------------ side-profile helpers
def side_torso(F, hip, lean, head_gap=20.0, tilt=None, mouth="smile", eyes="open", look=-1.0, brows=None, nlen=28.0):
    t = math.radians(lean)
    neck = (hip[0] + nlen * math.sin(t), hip[1] - nlen * math.cos(t))
    head = (neck[0] + head_gap * math.sin(t) * 0.5 - 1.5, neck[1] - head_gap * math.cos(t))
    return neck, head


def white_cane(a, b, tag="cane", grip=0.16):
    """Long white mobility cane: a padded grip, a plain white shaft and one red section above a white tip."""
    def fn(doc, pl):
        A, B = pl(*a), pl(*b)
        R = pl.r(2.6)
        d = tcap_d(A, R, B, R)
        bb = (min(A[0], B[0]) - R - 1, min(A[1], B[1]) - R - 1, max(A[0], B[0]) + R + 1, max(A[1], B[1]) + R + 1)
        cane_stops = [(0, "#FFFFFF"), (45, "#EEF1FB"), (100, "#C5CCE6")]
        out = solid(doc, tag, d, bb, None, stops=cane_stops, bounce_c="#8A98CC", shadow_c="#5C678F", shadow=False, bounce=False, crown=False)
        # Subtle inset lower-edge periwinkle shading so the white shaft pops on #FFFFFF
        cl = doc.clip(f"clip-{tag}-hem", f'<path d="{d}" />')
        out.append(f'<g clip-path="{cl}"><path d="{d}" fill="none" stroke="#6E7CB2" stroke-opacity="0.45" stroke-width="{f(pl.r(1.5))}" /></g>')
        u = (B[0] - A[0], B[1] - A[1])
        L = math.hypot(*u) or 1.0
        u = (u[0] / L, u[1] / L)
        # padded grip in a mid lavender that holds on both themes
        g1 = (A[0] + u[0] * L * grip, A[1] + u[1] * L * grip)
        out.append(f'<path d="M {pt(A)} L {pt(g1)}" stroke="#8273A6" stroke-width="{f(pl.r(5.4))}" />'
                   f'<circle cx="{f(A[0])}" cy="{f(A[1])}" r="{f(pl.r(2.7))}" fill="#8273A6" />')
        # red section near the lower end, clean cut at both edges
        p1 = (B[0] - u[0] * L * 0.32, B[1] - u[1] * L * 0.32)
        p2 = (B[0] - u[0] * L * 0.13, B[1] - u[1] * L * 0.13)
        out.append(f'<path d="M {pt(p1)} L {pt(p2)}" stroke="#E8502A" stroke-width="{f(pl.r(5.2))}" stroke-linecap="butt" />')
        return out
    return fn


def pose_walk(F, stride=1.0, run=False, cane=False, wide=False):
    hip = (66, 80)
    lean = -16.0 if run else -5.0
    t = math.radians(lean)
    neck = (hip[0] + 28 * math.sin(t), hip[1] - 28 * math.cos(t))
    head = (neck[0] - (4 if run else 2.5), neck[1] - 20.5)
    if not run:
        farm, fp = arm_chain((neck[0] + 2, neck[1] + R.SHOULDER), -28, -42)
        fleg, flp = leg_chain((hip[0] + 2, hip[1] + 2), 22 * stride, 38 * stride)
        nleg, nlp = leg_chain((hip[0] - 2, hip[1] + 2), -30 * stride, -8 * stride)
        narm, np_ = arm_chain((neck[0] + 0.6, neck[1] + R.SHOULDER), 42, 22)
        if cane:
            farm, fp = arm_chain((neck[0] + 2, neck[1] + R.SHOULDER), -30, -62)
    else:
        farm, fp = arm_chain((neck[0] + 2, neck[1] + R.SHOULDER), -55, -128)
        fleg, flp = leg_chain((hip[0] + 2, hip[1] + 2), 30, 108)
        nleg, nlp = leg_chain((hip[0] - 2, hip[1] + 2), -70, -6)
        narm, np_ = arm_chain((neck[0] + 3, neck[1] + R.SHOULDER), 42, 125)
    if cane:
        # drawn before the arm, through the middle of the mitten that grows past the wrist, so the hand closes round the grip
        (ex, ey, _), (wx, wy, _) = farm.pts[-2], farm.pts[-1]
        L = math.hypot(wx - ex, wy - ey)
        hx, hy = wx + (wx - ex) / L * 5.2, wy + (wy - ey) / L * 5.2
        tip = (hx - 32, 119)   # well ahead of the front foot, feeling the way
        k = 3.0 / math.hypot(tip[0] - hx, tip[1] - hy)
        F.prop(white_cane((hx - (tip[0] - hx) * k, hy - (tip[1] - hy) * k), tip, grip=0.2), [tip])
    F.seg("shirt", farm)
    F.seg("skin", hand_part(fp[2]))
    F.seg("pants", fleg)
    F.seg("shoe", shoe(flp[2], -1, drop=2.2))
    F.seg("pants", ell(hip[0], hip[1] + 3, 11.6, 9, 0, cast=True), nleg)
    F.seg("shoe", shoe(nlp[2], -1))
    F.seg("skin", neck_part(neck, head))
    F.seg("shirt", torso_chain(hip, neck, (14, 13.2, 12.6)))
    F.seg("shirt", narm)
    F.seg("skin", hand_part(np_[2]))
    F.place_head(head[0], head[1], tilt=lean * 0.4, look=-1.0)


def soled_shoe(F, tag, foot, side, color, w=2.4, lap=1.3):
    """A shoe with a sole strip along its tangent.  side: 1 if the sole is on the left of the heel-to-toe line on screen
    before mirroring.  The upper ends `lap` under the strip, so no dark hairline shows along the sole (spec 12.10)."""
    (x0, y0, r0), (x1, y1, r1) = foot.pts
    dx, dy = x1 - x0, y1 - y0
    L = math.hypot(dx, dy)
    mid, half = math.atan2(dy, dx), math.acos((r0 - r1) / L)
    a = mid - side * half
    n, t = (math.cos(a), math.sin(a)), (dx / L, dy / L)
    line = [(x0 + n[0] * r0 - t[0] * 8, y0 + n[1] * r0 - t[1] * 8), (x1 + n[0] * r1 + t[0] * 8, y1 + n[1] * r1 + t[1] * 8)]
    shape = R.shoe_shape(foot.pts, side)
    top = n[0] * x0 + n[1] * y0 + r0 - w + lap
    ring = []
    for x, y in outline(shape):   # points past the cut move back onto it
        over = max(0.0, n[0] * x + n[1] * y - top)
        ring.append((x - n[0] * over, y - n[1] * over))
    F.seg("shoe", blob(ring, cast=True, tension=0))   # a spline would bulge past the sole at the cut corners
    reach = [(x + dx * (q - 2.4), y + dy * (q - 2.4)) for x, y, q in foot.pts for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1))]
    F.prop(on_parts(tag, [shape], prop_line("sole", line, w * 2, color)), reach)


def pose_run(F, **kw):
    """Side-on sprint facing left: the torso leans into it, arms counter-swing, one leg reaches ahead and the other kicks up
    behind, both feet off the ground."""
    hip = (68, 76)
    lean = -22.0
    t = math.radians(lean)
    neck = (hip[0] + 28 * math.sin(t), hip[1] - 28 * math.cos(t))
    head = (neck[0] - 5, neck[1] - 19.5)
    farm, fp = arm_chain((neck[0] + 1, neck[1] + R.SHOULDER), -74, -150)
    narm, np_ = arm_chain((neck[0] + 4, neck[1] + R.SHOULDER), 74, 14)
    fleg, flp = leg_chain((hip[0] + 2, hip[1] + 2), 34, 104, r=(8.0, 6.8, 5.4), th=20, sh=20)
    nleg, nlp = leg_chain((hip[0] - 2, hip[1] + 2), -46, -14, r=(8.0, 6.8, 5.4), th=21, sh=21)
    pants = F.mats["pants"]
    deep = custom_pal([(o, mix(c, "#2E1E3D", 0.24)) for o, c in pants["stops"]], pants["bounce"], pants["shadow"])
    F.mat("farpants", deep)
    F.seg("shirt", farm)
    F.seg("skin", hand_part(fp[2]))
    F.seg("farpants", fleg)
    ax, ay = flp[2]
    soled_shoe(F, "sole-far", chain([(ax + 2.0, ay - 1.6, 4.8), (ax + 3.4, ay + 8.4, 3.8)]), 1, "#C5CCE6")   # the toe hangs down, the sole faces back
    F.seg("pants", ell(hip[0], hip[1] + 3, 11.6, 9, 0, cast=True), nleg)
    soled_shoe(F, "sole-near", shoe(nlp[2], -1, drop=1.2), 1, "#C5CCE6")
    F.seg("skin", neck_part(neck, head))
    F.seg("shirt", torso_chain(hip, neck, (14, 13.2, 12.2)))
    F.seg("shirt", narm)
    F.seg("skin", hand_part(np_[2]))
    F.place_head(head[0], head[1], tilt=-8, look=-1.0)


def pose_stand_plain(F):
    pose_stand(F)


def pose_kneel(F):
    hip = (66, 80)
    neck = (hip[0] - 2, hip[1] - 28)
    head = (neck[0] - 2, neck[1] - 20.5)
    kn, kp = leg_chain((hip[0] - 3, hip[1] + 2), -84, 8)
    bk, bp = leg_chain((hip[0] + 1, hip[1] + 2), -10, 86)
    F.seg("pants", bk)
    back = chain([(bp[2][0] + 2.4, bp[2][1] - 3.6, 5.0), (bp[2][0] + 5.4, bp[2][1] + 5.4, 4.0)], cast=True, sheen=False)
    back.sole = 1   # toes tucked under, the sole faces back
    F.seg("shoe", back)
    F.seg("pants", ell(hip[0], hip[1] + 3, 11.6, 9, 0, cast=True), kn)
    F.seg("shoe", shoe(kp[2], -1))
    F.seg("skin", neck_part(neck, head))
    F.seg("shirt", torso_chain(hip, neck, (14, 13.2, 12.6)))
    ar, p = arm_chain((neck[0] + 2, neck[1] + R.SHOULDER), -4, -48, reach=(hip[0] - 18.1, hip[1] - 0.6))
    F.seg("shirt", ar)
    F.seg("skin", hand_part(p[2]))
    F.place_head(head[0], head[1], look=-1.0, tilt=-3)


# ---- wheelchair
def wheelchair(F, hip, motor=False):
    """Manual chair on one ground line: a big spoked wheel, and a caster on an upright fork under the front of the seat."""
    hx, hy = hip
    wx, wy, big, w = hx + 6, hy + 14, 21.0, 4.6
    seat_y, ground = hy + 11, wy + big + w / 2
    cx, cr = hx - 17.4, 5.8
    frame = "#82759E"

    def under(doc, pl):
        out = []
        # seat bar, back post, footrest hanger with its flat plate, caster fork
        for pts, wd in (([(hx - 18, seat_y), (hx + 12, seat_y)], 4.2), ([(hx + 12.8, seat_y), (hx + 16, hy - 28)], 4.2),
                        ([(hx - 17.4, seat_y), (hx - 24.5, ground - 6.6)], 3.4), ([(cx, seat_y), (cx, ground - cr)], 3.8)):
            out += prop_line("fr", pts, wd, frame)(doc, pl)
        out += prop_line("plate", [(hx - 22, ground - 6.4), (hx - 34.6, ground - 6.4)], 3.4, frame)(doc, pl)
        out += prop_line("grip", [(hx + 15.43, hy - 21), (hx + 16, hy - 28)], 4.5, "#4A3B61", cap="butt")(doc, pl)
        out += prop_circle("grip-end", (hx + 16, hy - 28), 2.25, None, stops=[(0, "#4A3B61"), (100, "#4A3B61")], bounce=False)(doc, pl)
        out += prop_circle("cast", (cx, ground - cr), cr, None, stops=[(0, "#A79BC9"), (45, "#82759E"), (100, "#6A5C88")], bounce=False)(doc, pl)
        out += prop_circle("cast-hub", (cx, ground - cr), 2.1, "silver", shadow=False)(doc, pl)
        return out

    def wheels(doc, pl):
        out = []
        c = (wx, wy)
        for k in range(10):
            a = math.radians(36 * k + 18)
            u = (math.sin(a), math.cos(a))
            out += prop_line("spoke", [(wx + u[0] * 3, wy + u[1] * 3), (wx + u[0] * (big - 5.6), wy + u[1] * (big - 5.6))], 0.9, "#A7B2DB", cap="butt")(doc, pl)
        out += prop_ring("tyre", c, big, w, "#4A3B61")(doc, pl)
        out += prop_ring("rim", c, big - 5.2, 1.8, "#B8C8F5", shadow=False)(doc, pl)
        out += prop_circle("hub", c, 4.4, "silver", shadow=False)(doc, pl)
        return out
    return under, wheels


def power_chair(F, hip, neck):
    """Seat and back on a solid battery base with a drive wheel, a front caster, a footplate and a joystick on the armrest."""
    hx, hy = hip
    seat = hy + 11

    def under(doc, pl):
        out = []
        out += prop_line("back", [(hx + 15, hy - 24), (hx + 14, seat - 2)], 8.0, "#4A3B61")(doc, pl)
        out += prop_line("seat", [(hx - 16, seat), (hx + 12, seat)], 6.4, "#4A3B61")(doc, pl)
        out += prop_line("fr", [(hx - 14, seat + 4), (hx - 22, seat + 20.4), (hx - 32, seat + 19.6)], 4.0, "#82759E")(doc, pl)
        out += prop_line("fork", [(hx - 9, seat + 14), (hx - 14.4, seat + 16.4), (hx - 14.4, seat + 28)], 4.2, "#82759E")(doc, pl)
        base = [pl(*p) for p in ((hx - 12, seat + 3), (hx + 18, seat + 3), (hx + 22, seat + 9), (hx + 20, seat + 19), (hx - 12, seat + 19))]
        xs, ys = [p[0] for p in base], [p[1] for p in base]
        d = cr_d(base, True, 0.35)
        out += solid(doc, "base", d, (min(xs), min(ys), max(xs), max(ys)), "purple", shadow=False)
        clip = doc.clip("clip-base-lid", f'<path d="{d}" />')
        lid = prop_line("lid", [(hx - 20, seat + 8.4), (hx + 30, seat + 8.4)], 1.3, RAMP_SHADOW["purple"], 0.6)(doc, pl)
        out.append(f'<g clip-path="{clip}">' + "".join(lid) + "</g>")
        return out

    def wheels(doc, pl):
        out = []
        for tag, c, r in (("drive", (hx + 11, seat + 23), 12.0), ("caster", (hx - 14.4, seat + 28.4), 6.6)):
            out += prop_circle(f"{tag}-tyre", c, r, "slate", shadow=False)(doc, pl)
            if tag == "drive":
                out += prop_ring("drive-wall", c, r * 0.72, 1.3, "#82759E", 0.8)(doc, pl)
            out += prop_circle(f"{tag}-hub", c, r * 0.42, "silver", shadow=False)(doc, pl)
        return out

    def cushion(doc, pl):
        # in front of the hips: the shirt hem ends behind it instead of bulging out over the battery
        return prop_line("cushion", [(hx - 14, seat - 0.4), (hx + 11.4, seat - 0.4)], 8.0, "#4A3B61")(doc, pl)

    def armrest(doc, pl):
        out = prop_line("stick", [(hx - 12.4, hy + 4), (hx - 15, hy - 4)], 2.8, "#82759E")(doc, pl)
        out += prop_line("arm", [(hx + 14, hy + 5), (hx - 12, hy + 5)], 5.0, "#4A3B61")(doc, pl)
        return out

    def knob(doc, pl):
        return prop_circle("knob", (hx - 15.4, hy - 6.5), 3.8, "red", shadow=False)(doc, pl)
    return under, multi(cushion, wheels), armrest, knob


def pose_power_chair(F):
    hip = (70, 72)
    neck = (hip[0] + 1, hip[1] - 27)
    head = (neck[0] - 2, neck[1] - 20.5)
    under, wheels, armrest, knob = power_chair(F, hip, neck)
    F.prop(under, [(hip[0] - 35, hip[1] + 45), (hip[0] + 24, hip[1] - 28)])
    th, tp = leg_chain((hip[0] - 4, hip[1] + 4), -88, 6)
    F.seg("pants", ell(hip[0], hip[1] + 3, 11.6, 9, 0, cast=True), th)
    F.seg("shoe", shoe(tp[2], -1, ln=9, drop=1.6))
    F.seg("skin", neck_part(neck, head))
    F.seg("shirt", torso_chain(hip, neck, (14, 13.2, 12.6)))
    F.prop(wheels, [(hip[0] + 11, hip[1] + 46), (hip[0] + 23, hip[1] + 34), (hip[0] - 24, hip[1] + 39)])
    F.prop(armrest, [])
    ar, p = arm_chain((neck[0] + 2, neck[1] + R.SHOULDER), 14, -76, reach=(hip[0] - 12.6, hip[1] - 4))
    F.prop(knob, [])
    F.seg("shirt", ar)
    F.seg("skin", hand_part(p[2]))
    F.place_head(head[0], head[1], look=-1.0)


def pose_wheelchair(F, motor=False):
    if motor:
        return pose_power_chair(F)
    hip = (70, 72)
    neck = (hip[0] + 1, hip[1] - 27)
    head = (neck[0] - 2, neck[1] - 20.5)
    under, wheels = wheelchair(F, hip, motor)
    F.prop(under, [(hip[0] - 35.5, hip[1] + 32), (hip[0] + 16, hip[1] - 28)])
    th, tp = leg_chain((hip[0] - 4, hip[1] + 4), -88, 4)
    F.seg("pants", ell(hip[0], hip[1] + 3, 11.6, 9, 0, cast=True), th)
    F.seg("shoe", shoe(tp[2], -1, ln=9, drop=1.6))
    F.seg("skin", neck_part(neck, head))
    F.seg("shirt", torso_chain(hip, neck, (14, 13.2, 12.6)))
    F.prop(wheels, [(hip[0] + 6, hip[1] + 14 + 24), (hip[0] + 6 + 24, hip[1] + 14)])
    ar, p = arm_chain((neck[0] + 2, neck[1] + R.SHOULDER), 48, -48, reach=(hip[0] + 2, hip[1] - 4.4))   # elbow back, the hand on the top of the rim: a push
    F.seg("shirt", ar)
    F.seg("skin", hand_part(p[2]))
    F.place_head(head[0], head[1], look=-1.0)


# ---- dancing
def dress_prop(top, hem_y, w_top=13.0, w_hem=24.0, sway=0.0, ramp="red", tag="dress", marks=()):
    cx = top[0]

    def fn(doc, pl):
        pts = [(cx - w_top, top[1]), (cx + w_top, top[1]), (cx + w_hem * 0.9 + sway, hem_y - 8), (cx + w_hem + sway, hem_y),
               (cx + w_hem * 0.4 + sway, hem_y + 3), (cx - w_hem * 0.3 + sway, hem_y + 1.5), (cx - w_hem + sway, hem_y + 2.5), (cx - w_hem * 0.92 + sway, hem_y - 8)]
        W = [pl(*p) for p in pts]
        d = cr_d(W, True, 0.8)
        xs, ys = [p[0] for p in W], [p[1] for p in W]
        out = solid(doc, tag, d, (min(xs), min(ys), max(xs), max(ys)), ramp, shadow=False)
        if marks:
            clip = doc.clip(f"clip-{tag}-marks", f'<path d="{d}" />')
            out.append(f'<g clip-path="{clip}">' + "".join(x for m in marks for x in m(doc, pl)) + "</g>")
        return out
    return fn


def pose_dance_woman(F):
    hip = (64, 76)
    neck = (62, 49)
    head = (61, 28)
    la, lp = leg_chain((hip[0] - 5, hip[1] + 8), -10, -2)
    ra, rp = leg_chain((hip[0] + 5, hip[1] + 8), 38, 62)
    F.seg("skin", la, ra)
    F.seg("shoe", shoe(rp[2], 1), shoe(lp[2], 0))
    # Both bare upper arms drawn behind the sleeveless bodice so neither shoulder cap overlaps the pink strap (§15.7)
    F.seg("skin",
          chain([(neck[0] + 8, neck[1] + 2, 5.2), (82, 35, 4.8), (91, 13.6, 5.0)], cast=True, sheen=True),
          chain([(neck[0] - 8, neck[1] + 2, 5.2), (42, 66, 4.9)], cast=True, sheen=True))
    F.seg("skin", neck_part(neck, head))
    F.seg("shirt", front_torso((hip[0], hip[1] - 6), neck, (12.5, 11.5, 11.0), w=7.6))
    x, y = hip
    folds = fold_marks([((x - 8, y + 27), (x - 5, y + 14), (x - 4, y + 3), 1.9), ((x + 4, y + 27), (x + 3, y + 12), (x + 1.5, y - 3), 2.2),
                        ((x + 16, y + 27), (x + 11, y + 13), (x + 6.5, y), 2.0)], RAMP_SHADOW["red"])
    waist = prop_line("waist", [(x - 16, y - 9.2), (x, y - 11.4), (x + 16, y - 9.2)], 5.4, RAMP_SHADOW["red"], 0.55, smooth=True)
    F.prop(dress_prop((hip[0], hip[1] - 10), hip[1] + 22, 11.5, 22, 3, "red", marks=(folds, waist)), [(hip[0] - 24, hip[1] + 24), (hip[0] + 24, hip[1] + 24)])
    # Forearm & hand resting cleanly on the hip in front of the skirt
    F.seg("skin", chain([(42, 66, 4.9), (54, 76, 4.6)], cast=True, sheen=True))
    F.place_head(head[0], head[1], tilt=8, look=0.0, mouth="smile")


def pose_dance_man(F):
    hip = (64, 78)
    neck = (62, 50)
    head = (60, 29)
    la, lp = leg_chain((hip[0] - 6, hip[1] + 3), -22, 2)
    ra, rp = leg_chain((hip[0] + 3.2, hip[1] + 3), 33.0, 14, r=(7.4, 7.0, 6.0), th=20.4, side=False)   # rooted under the hem, or the hip bulges out beside it
    F.seg("pants", pelvis_front((hip[0] - 1, hip[1]), half=4.0), la, ra)
    F.seg("shoe", shoe(lp[2], -1), shoe(rp[2], 1))
    F.seg("skin", neck_part(neck, head))
    F.seg("shirt", front_torso((hip[0] - 1, hip[1]), neck, (14, 13.2, 12.6)))
    F.place_head(head[0], head[1], tilt=-6, mouth="grin")
    ar1 = chain([(neck[0] + 11, neck[1] + R.SHOULDER, 5.8), (82, 36, 5.3), (91, 19.6, 4.9)], cast=True, sheen=True)
    ar2 = chain([(neck[0] - 11, neck[1] + R.SHOULDER, 5.8), (33, 66, 5.3), (45.5, 76, 4.9)], cast=True, sheen=True)
    F.seg("shirt", ar1, ar2)
    F.seg("skin", hand_part((92, 17.8), 5.0), hand_part((46.5, 76), 4.8))


def fedora(a, pl):
    d = a.doc
    box = lambda x0, y0, x1, y1: (*a.hp(x0, y0), *a.hp(x1, y1))
    brim = "M -28 -10.4 C -28 -15 -13 -17 0 -17 C 13 -17 28 -15 28 -10.4 C 28 -7 14 -5.6 0 -5.6 C -14 -5.6 -28 -7 -28 -10.4 Z"
    crown = "M -18 -12 C -19 -26 -11 -34 -3 -33 C -1 -31 1 -31 3 -33 C 11 -34 19 -26 18 -12 C 8 -14.6 -8 -14.6 -18 -12 Z"
    band = "M -18.4 -17 C -8 -19.6 8 -19.6 18.4 -17 L 18.1 -12.2 C 8 -14.8 -8 -14.8 -18.1 -12.2 Z"
    o = solid(d, "fedbrim", a.h(brim), box(-28, -17, 28, -5), "slate", shadow=False)
    o += solid(d, "fedcrown", a.h(crown), box(-19, -34, 19, -12), "slate", shadow=False)
    o += solid(d, "fedband", a.h(band), box(-19, -20, 19, -12), "red", shadow=False, bounce=False, crown=False)
    return "".join(o)


def pose_levitate(F):
    """1f574: a figure in a suit hovering at a slight tilt, arms close, feet hanging with the toes down, well clear of a small flat
    shadow.  The suit is lighter than the hat and the shadow is a mid lavender, so both hold on dark."""
    F.mat("shirt", custom_pal([(0, "#8F83B4"), (35, "#5E4F82"), (75, "#43345F"), (100, "#2E1E3D")], "#9A74C4", "#2E1E3D"))
    F.mat("pants", custom_pal([(0, "#7D709E"), (35, "#4F416C"), (75, "#392A50"), (100, "#2A1A38")], "#7A4E94", "#2E1E3D"))
    F.mat("sock", ramp_pal("white"))

    def ground(doc, pl):
        x, y = pl(66, 121)
        return [f'<ellipse cx="{f(x)}" cy="{f(y)}" rx="{f(pl.r(19))}" ry="{f(pl.r(3))}" fill="#9184BE" fill-opacity="0.75" />']
    F.prop(ground, [(49.4, 121), (82.6, 121), (66, 121.6)])
    lean = 6
    T = lambda x, y: rot_pt((x, y), lean, (64, 64))
    limb_ = lambda *pts, **kw: chain([(*T(x, y), r) for x, y, r in pts], cast=True, **kw)
    F.seg("sock", limb_((69.6, 98, 4.4), (70, 105, 4.2)), limb_((58.3, 97, 4.4), (57.6, 104, 4.2)))
    for (x, y), k in (((70.2, 104.8), 1), ((57.4, 103.8), -1)):
        F.seg("shoe", as_body(limb_(*smooth([(x, y, 4.7), (x + k * 2.8, y + 3.8, 4.2), (x + k * 7.6, y + 6.8, 4.1)]))))
    F.seg("pants", as_body(limb_((59.6, 72, 8.2), (68.4, 72, 8.2))), limb_((69, 74, 7.2), (69.6, 86, 6.6), (69.6, 94, 5.8)),
          limb_((59, 74, 7.2), (58.5, 85.5, 6.6), (58.3, 93, 5.8)))
    hip, neck, head = T(64, 70), T(64, 42), T(64, 21)
    F.seg("skin", neck_part(neck, head))
    jacket = front_torso(hip, neck)
    F.seg("shirt", jacket)
    P = lambda pts: [T(*p) for p in pts]
    F.prop(prop_solid("shirtv", P([(58, 43), (70, 43), (64, 66)]), "white", bounce=False, crown=False), [])
    for k in (-1, 1):
        lapel = P([(64 + k * x, y) for x, y in ((5.2, 42.6), (6.6, 43), (6.6, 51.5), (9.4, 55.6), (7.0, 56.6), (8.0, 59.4), (0, 70.5), (0, 66))])
        F.prop(prop_solid(f"lapel{k}", lapel, None, stops=[(0, "#A79BC9"), (100, "#7D6FA3")], bounce=False), [])
    F.prop(on_parts("jacket", [jacket], prop_line("front", P([(64, 71), (64.6, 76), (67, 82)]), 1.1, "#1E1129", 0.7, smooth=True)), [])
    F.prop(prop_circle("button", T(62, 72.5), 1.3, "gold"), [])
    F.prop(prop_solid("tie", P([(62.2, 46.5), (65.8, 46.5), (67, 61), (64, 65.4), (61, 61)]), "red", bounce=False), [])
    F.place_head(*head, tilt=lean * 0.6, mouth="flat", hat=fedora, top=8)
    for k, a1, a2 in ((-1, -15, -20), (1, 18, 24)):
        arm, p = arm_chain(T(64 + k * 10.4, 42 + R.SHOULDER), a1 - lean, a2 - lean)
        F.seg("shirt", arm)
        F.seg("skin", hand_part(p[2]))


LEVEL_ONE = {
    "1f9cd": pose_stand_plain, "1f9ce": pose_kneel, "1f6b6": pose_walk, "1f3c3": pose_run,
    "1f483": pose_dance_woman, "1f57a": pose_dance_man, "1f574": pose_levitate,
}


# ------------------------------------------------------------------ misc props
def bunny_ears(a, pl):
    out = []
    # Unique gradient/clip tag per actor (a.u) so both figures get their own radial gradient box & light-mode-safe ramp
    for sg in (-1, 1):
        base = a.hp(sg * 6.5, -24)
        tip = a.hp(sg * 11.5, -57)
        r = 6.6 * a.s
        d = tcap_d(base, r, tip, r * 0.92)
        bb = (min(base[0], tip[0]) - r, min(base[1], tip[1]) - r, max(base[0], tip[0]) + r, max(base[1], tip[1]) + r)
        out += solid(a.doc, f"ear-{a.u}-{sg}", d, bb, None, stops=[(0, "#FAF9FF"), (32, "#D8E0F6"), (72, "#A6B4DE"), (100, "#7C8DC4")], bounce_c="#9CA8FF", shadow_c="#6E7CB2", shadow=False)
        b2, t2 = a.hp(sg * 6.5, -27), a.hp(sg * 11.2, -52)
        r2 = 3.4 * a.s
        d2 = tcap_d(b2, r2, t2, r2 * 0.85)
        out += solid(a.doc, f"earin-{a.u}-{sg}", d2, (min(b2[0], t2[0]) - r2, min(b2[1], t2[1]) - r2, max(b2[0], t2[0]) + r2, max(b2[1], t2[1]) + r2),
                     "pink", shadow=False, bounce=False, crown=False)
    # clipped just inside the hair, so the band runs out at its edge without thickening the antialiased outline
    hair = C.HAIR_PATHS["cap_short"] if a.style == "short" else Figure._fullbody_back_hair(a.style, 0)
    cap = a.doc.clip(f"clip-hairband-{a.u}", f'<path d="{a.h(C.map_path(hair, lambda x, y: (x * 0.98, y * 0.98)))}" />')
    band = a.h("M -22 -7.6 C -17 -16.2 -8 -20 0 -20 C 8 -20 17 -16.2 22 -7.6")
    out.append(f'<g clip-path="{cap}"><path d="{band}" fill="none" stroke="#DE3885" stroke-width="{f(4.6 * a.s)}" /></g>')
    return "".join(out)


def limb(*pts, r=(5.4, 5.0, 4.6)):
    return chain([(x, y, q) for (x, y), q in zip(pts, r)], cast=True, sheen=True)


def pose_bunny(F):
    """People with bunny ears (1f46f and the 1f430 pairs): two slim full-body dancers in mirrored poses: weight on the inner leg,
    the outer leg kicked out, the outer arm thrown up and the inner hands joined between them."""
    F.mat("pants2", ramp_pal("brown" if F.gender == "man" else "slate"))
    joined = []
    for i, cx in enumerate((43, 85)):
        o = -1 if i == 0 else 1          # outer side
        sk, sf, pf = ("skin", "shirt", "pants") if i == 0 else ("skin2", "shirt2", "pants2")
        X = lambda v: cx + o * v
        hip, neck, head = (X(3), 80), (X(-0.5), 53), (X(-1.5), 32)
        F.seg(pf, limb((X(0.6), 84), (X(-3), 100), (X(1), 115), r=(7.0, 6.4, 5.4)))
        F.seg("shoe", shoe((X(1), 115), o, ln=5))
        F.seg(pf, chain([(X(0.6), 83, 7.2), (X(7), 83, 7.6)], cast=True, sheen=False), limb((X(7), 84), (X(18), 93), (X(23), 107), r=(7.4, 6.4, 5.2)))
        F.seg("shoe", chain([(X(23.5), 109, 4.9), (X(31), 105.5, 4.2)], cast=True, sheen=False))
        F.seg(sk, neck_part(neck, head))
        F.seg(sf, front_torso(hip, neck, (12.6, 11.4, 11.0), w=8.6))
        F.seg(sf, limb((X(8.1), 54.5), (X(22), 57), (X(24.5), 40)))
        F.seg(sk, hand_part((X(24.7), 38.5), 4.5))
        F.place_head(head[0], head[1], s=0.8, mouth="grin", hat=bunny_ears, top=36, hair=("dark" if i == 0 else "chestnut"),
                     style=(F.style if F.gender != "person" else ("bob" if i == 0 else "short")), tilt=o * 9, second=(i == 1))
        joined.append((sf, sk, limb((X(-9.1), 54.5), (X(-15), 70), (64 + o * 2.6, 66)), (64 + o * 1.6, 65)))
    for sf, sk, arm, h in joined:
        F.seg(sf, arm)
        F.seg(sk, hand_part(h, 4.3))


def pose_hold_hands(F, genders=("person", "person")):
    """Holding hands (1f46b 1f46c 1f46d and the 1f91d pairs): two slim full-body standing figures side by side, the same
    rig as 1f46f, each with their own gender styling, clothes and skin tone.  The inner arms hang down and the hands
    clasp between the hips (one hand over the other, never fingers stacked across the other hand); the outer arms hang
    relaxed at the sides."""
    for i, (cx, g) in enumerate(zip((42, 86), genders)):
        sg = -1 if i == 0 else 1          # outer side
        sk, sf, pf = ("skin", "shirt", "pants") if i == 0 else ("skin2", "shirt2", "pants2")
        dflt = R.GENDER_DEF[g]
        shirt = dflt["shirt"] if i == 0 or genders[0] != genders[1] else {"man": "green", "woman": "purple", "person": "orange"}[g]
        F.mat(sf, ramp_pal(shirt))
        F.mat(pf, ramp_pal(dflt["pants"] if i == 0 or genders[0] != genders[1] else "slate"))
        hip, neck, head = (cx, 80), (cx, 52), (cx + (-1.0 if i == 0 else 1.0), 31)
        la, lp = leg_chain((hip[0] - 5.5, hip[1] + 3), -2, -1, r=(7.2, 6.4, 5.6))
        ra, rp = leg_chain((hip[0] + 5.5, hip[1] + 3), 2, 1, r=(7.2, 6.4, 5.6))
        for leg, o in ((la, -1), (ra, 1)):   # the roots and the seat stay under the hem (spec 15.7), the feet where they were
            (kx, ky, kr), foot = leg.pts[1:]
            leg.pts = [(hip[0] + o * 4.4, hip[1] + 3, 6.6), (kx - o * 0.35, ky, kr - 0.35), foot]
        F.seg(pf, chain([(hip[0] - 4.4, hip[1] + 3, 6.6), (hip[0] + 4.4, hip[1] + 3, 6.6)], cast=True, sheen=False), la, ra)
        F.seg("shoe", shoe(lp[2], 0), shoe(rp[2], 0))
        F.seg(sk, neck_part(neck, head))
        F.seg(sf, front_torso(hip, neck, (12.6, 11.6, 11.0) if g != "woman" else (12.0, 11.0, 11.2), w=9.2))
        sh_out = (neck[0] + sg * 9.2, neck[1] + R.SHOULDER)
        ao = chain([(sh_out[0], sh_out[1], 5.4), (cx + sg * 13.6, 67, 4.9), (cx + sg * 14.6, 81, 4.6)], cast=True, sheen=True)
        F.seg(sf, ao)
        F.seg(sk, hand_part((cx + sg * 14.8, 84), 4.4))
        style = dflt["style"] if g != "person" else ("bob" if i == 0 else "short")
        hair = dflt["hair"] if i == 0 or genders[0] != genders[1] else {"man": "chestnut", "woman": "dark", "person": "chestnut"}[g]
        F.place_head(head[0], head[1], s=0.8, mouth="smile", hair=hair, style=style, tilt=(-4 if i == 0 else 4), second=(i == 1),
                     beard=False)
    # inner arms: each in its own sleeve and skin; the right person's hand wraps over the left person's hand
    F.seg("shirt", chain([(51.2, 53.5, 5.4), (57, 68, 4.9), (61.5, 81, 4.6)], cast=True, sheen=True))
    F.seg("skin", hand_part((62.5, 84), 4.5))
    F.seg("shirt2", chain([(76.8, 53.5, 5.4), (71, 68, 4.9), (66.5, 81, 4.6)], cast=True, sheen=True))
    F.seg("skin2", hand_part((65.5, 85), 4.5))


def tutu(hip):
    """Flat tutu seen edge-on, with pleats fanning from the waist to its lower edge."""
    x, y = hip
    pts = [(x - 25, y + 3), (x - 12, y - 4), (x + 12, y - 4), (x + 26, y + 4), (x + 14, y + 11), (x, y + 7), (x - 14, y + 11)]
    pleats = fold_marks([((x + e, y + 13), (x + e * 0.6, y + 3), (x + e * 0.3, y - 2.5), 1.3) for e in (-25, -15.5, -6, 6, 15.5, 25)], RAMP_SHADOW["pink"], 0.42)

    def fn(doc, pl):
        clip = doc.clip("clip-tutu-pleats", f'<path d="{cr_d([pl(*p) for p in pts], True, 0.9)}" />')
        return prop_solid("tutu", pts, "pink", smooth=True, tension=0.9)(doc, pl) + [f'<g clip-path="{clip}">' + "".join(pleats(doc, pl)) + "</g>"]
    return fn


def pointe(ankle, toe, r):
    """Ballet shoe on a stretched foot: it carries the line of the leg on, with no heel or instep."""
    c = chain([(*ankle, 4.2), (*toe, r)], cast=True, sheen=False)
    c.pointe = True
    return c


def pose_ballet(F):
    F.mat("shirt", ramp_pal("pink"))
    F.mat("pants", ramp_pal("pink"))
    F.mat("shoe", ramp_pal("pink"))
    hip = (64, 74)
    neck = (hip[0] - 6, hip[1] - 26)
    head = (neck[0] - 3, neck[1] - 20)
    sl, sp = leg_chain((hip[0] - 1, hip[1] + 4), 0, 0, r=(8.0, 6.6, 4.2), th=21, sh=21)
    fl, fp = leg_chain((hip[0] + 4, hip[1] + 1), 111, 118, r=(7.2, 6.6, 4.2), th=21, sh=20)
    F.seg("pants", fl)
    F.seg("shoe", pointe(fp[2], (fp[2][0] + 7, fp[2][1] - 4), 2.6))
    F.seg("pants", sl)
    F.seg("shoe", pointe(sp[2], (sp[2][0], sp[2][1] + 8), 3.0))
    F.seg("skin", neck_part(neck, head))
    F.seg("shirt", torso_chain((hip[0], hip[1] - 6), neck, (11.5, 10.8, 10.2)))
    F.prop(tutu(hip), [(hip[0] - 25, hip[1] + 11), (hip[0] + 26, hip[1] + 11)])
    a1, p1 = arm_chain((neck[0] - 2, neck[1] + R.SHOULDER), -78, -96)
    a2, p2 = arm_chain((neck[0] + 4, neck[1] + R.SHOULDER), 128, 164)   # raised: level, its hand ran into the lifted foot
    F.seg("shirt", a2)
    F.seg("skin", hand_part(p2[2], 4.0))
    F.seg("shirt", a1)
    F.seg("skin", hand_part(p1[2], 4.0))
    F.place_head(head[0], head[1], look=-1.0, tilt=-6, style="bun", hair="dark", top=11)


TOWEL = [(0, "#FFFFFF"), (42, "#EEF1FB"), (78, "#C5CCE6"), (100, "#A7B2DB")]
TOWEL_BLUE = [(0, "#C9EEFF"), (42, "#6CC4FF"), (78, "#3A93EE"), (100, "#2B62C8")]
TOWEL_ROSE = [(0, "#FFF1F6"), (42, "#FFC4DC"), (78, "#F08DB8"), (100, "#CF6399")]


def towel_wrap(a, pl):
    """Towel wound round the head, twisted into a knot over the brow."""
    d = a.h("M -19.5 -3 C -22 -14 -19 -26 -9 -31 C -3 -34 7 -34 12 -30 C 21 -25 22 -13 19.5 -3 C 12 -9.5 -12 -9.5 -19.5 -3 Z")
    c = a.hp(0, -18)
    R = 21 * a.s
    rose = a.gender == "woman"
    st = dict(stops=TOWEL_ROSE if rose else TOWEL, bounce_c="#E87DFF" if rose else "#9CA8FF", shadow_c="#6E7CB2", shadow=False)
    o = solid(a.doc, "wrap", d, (c[0] - R, c[1] - R, c[0] + R, c[1] + R), None, **st)
    fold = lambda q: f'<path d="{a.h(q)}" fill="none" stroke="{"#C65A92" if rose else "#8E9DCE"}" stroke-opacity="0.6" stroke-width="{f(1.7 * a.s)}" stroke-linecap="round" />'
    clip = a.doc.clip("clip-wrap-folds", f'<path d="{d}" />')
    o += [f'<g clip-path="{clip}">'] + [fold(q) for q in (
        "M -22 -6.2 L -17.5 -11 C -10 -19 -5 -24 1 -26", "M -22 -14 C -19 -18 -16 -20.6 -13 -23 C -8 -27 -4 -28.5 0 -29",
        "M 21.5 -4.8 L 17.5 -11 C 13 -18 9 -22 5 -25", "M 22 -11.5 C 20 -15.5 17.8 -18.4 15.5 -21 C 12 -25 9 -27 6 -28")] + ["</g>"]
    k = a.h("M -4.5 -27 C -5 -33.5 1 -37.5 6 -35.5 C 11.5 -33.5 11 -26.5 6.5 -23.5 C 2 -21 -4 -22 -4.5 -27 Z")
    kc = a.hp(3, -29)
    o += solid(a.doc, "wrapknot", k, (kc[0] - 8 * a.s, kc[1] - 8 * a.s, kc[0] + 8 * a.s, kc[1] + 8 * a.s), None, **st)
    return "".join(o)



def steam_cloud(tag, circles, op=1):
    """Low bank of steam: one soft pearl body with a periwinkle lower edge, so it holds on white and on dark."""
    def fn(doc, pl):
        cs = [(pl(x, y), pl.r(r)) for x, y, r in circles]
        y0, y1 = min(c[1] - r for c, r in cs), max(c[1] + r for c, r in cs)
        g = doc.lin(f"steam-{tag}", f'gradientUnits="userSpaceOnUse" x1="0" y1="{f(y0)}" x2="0" y2="{f(y1)}"', [(0, "#FFFFFF"), (45, "#EDF0FC"), (100, "#B4C0EA")])
        return [f'<g opacity="{op}" fill="{g}">' + "".join(f'<circle cx="{f(c[0])}" cy="{f(c[1])}" r="{f(r)}" />' for c, r in cs) + "</g>"]
    return fn


def folded_towel(a, pl):
    """Small folded towel lying flat on the hair."""
    d = a.h("M -14 -22.4 C -14.4 -27 -12.4 -29.6 -8 -30 C -3 -30.6 3 -30.6 8.4 -29.8 C 12.6 -29.2 14.4 -26.6 14 -22 C 13.8 -19.4 11.4 -18.6 8 -19.4 C 3 -20.4 -3 -20.4 -8 -19.6 C -11.6 -19 -13.8 -20 -14 -22.4 Z")
    (x0, y0), (x1, y1) = a.hp(-14, -31), a.hp(14, -18)
    o = solid(a.doc, "ftowel", d, (x0, y0, x1, y1), None, stops=TOWEL, bounce_c="#9CA8FF", shadow_c="#6E7CB2", shadow=False)
    clip = a.doc.clip("clip-ftowel-folds", f'<path d="{d}" />')
    o.append(f'<g clip-path="{clip}"><path d="{a.h("M -16 -24.6 C -6 -26.2 6 -26.2 16 -24.4")}" fill="none" stroke="#8E9DCE" stroke-opacity="0.65" stroke-width="{f(1.5 * a.s)}" /></g>')
    return "".join(o)


def pose_steam(F):
    """1f9d6: waist-up in a sauna: bare shoulders, a towel wound round the body and one on the head (a turban, or a folded towel on the
    man's short hair), eyes closed, and steam rolling in front and curling up at the sides."""
    for i, ln in enumerate(([(17, 74), (23, 62), (14, 50), (20, 36), (15, 26)], [(111, 74), (105, 62), (114, 50), (108, 36), (113, 26)])):
        F.prop(prop_line(f"st{i}", ln, 5.0, "#A9B6F5", 0.85, smooth=True), ln)
    man = F.gender == "man"
    head = F.place_bust_head(64, 46, s=1.14, mouth="smile", eyes="closed", hat=folded_towel if man else towel_wrap, hide_hair=not man, top=3 if man else 11)
    F.seg("skin", bust_torso(29 if man else 28, top=69, bottom=111), ell(64, 70, 8, 6))
    chest = F.items[-1][2]

    def chin_shade(doc, pl):
        x, y = pl(64, 70.5)
        msk = doc.mask("chest-skin", SkinShape(chest, pl).all_els("#FFFFFF"))
        col = R.C.neck_stops(R.TONE_CP[F.tone] if F.tone else "yellow")[0][1]
        return [f'<g mask="{msk}"><ellipse cx="{f(x)}" cy="{f(y)}" rx="{f(pl.r(10))}" ry="{f(pl.r(3.4))}" fill="{col}" fill-opacity="0.7" filter="{doc.filt(1.6)}" /></g>']
    F.prop(chin_shade)
    ramp, bounce, shade, crease = {"woman": (TOWEL_ROSE, "#E87DFF", "#6E7CB2", "#C65A92"), "man": (TOWEL_BLUE, "#858FFF", "#1D4BB8", "#2B62C8"),
                                   "person": (TOWEL, "#9CA8FF", "#6E7CB2", "#8E9DCE")}[F.gender]
    F.mat("towel", custom_pal(ramp, bounce, shade))
    w = 1 if man else 0
    wrap = blob([(35 - w, 90), (50, 93), (64, 93.5), (78, 93), (93 + w, 90), (94 + w, 101), (91, 110), (64, 112), (37, 110), (34 - w, 101)], cast=True, tension=0.8)
    F.seg("towel", wrap)
    fold = [(30, 93.2), (37, 95), (50, 97.6), (64, 98), (78, 97.6), (91, 95), (98, 93.2)]
    F.prop(on_parts("towel", [wrap], prop_line("tfold", fold, 1.8, crease, 0.6, smooth=True)), [])
    head()
    bank = [(18, 108, 9), (30, 104, 10), (43, 110, 9), (57, 112, 7.5), (71, 111, 8), (84, 107, 10), (98, 104, 10), (110, 109, 8.5), (24, 113, 7.5), (104, 113, 7.5), (64, 114, 6), (92, 113, 7), (36, 114, 6.5), (50, 114.5, 6), (78, 114, 6.5)]
    F.prop(steam_cloud("bank", bank), [(10, 118), (118, 118)])


def pose_climb(F):
    """1f9d7: seen side-on. A narrow rock wall with three big facets stands at the left; the climber reaches high with one arm, one
    knee drawn up, hands and feet each on a coloured hold."""
    holds = [((37, 14), 6.6, "red"), ((41, 58), 6.6, "green"), ((44, 97), 7.0, "gold"), ((46, 125), 7.0, "orange")]
    rock = [(-2, 134), (-5, 112), (1, 88), (-2, 62), (6, 38), (5, 12), (14, -6), (28, -9), (36, 0), (38, 20), (36, 40), (42, 60), (41, 80), (46, 100), (47, 120), (44, 134), (22, 137)]
    facets = (([(5, 12), (24, 24), (38, 20), (36, 0), (28, -9), (14, -6)], "#DCE0F5", 0.75), ([(6, 38), (5, 12), (24, 24), (21, 66), (-2, 62)], "#B7C0E2", 0.8),
              ([(24, 24), (38, 20), (36, 40), (42, 60), (21, 66)], "#7C88BA", 0.7), ([(-2, 62), (21, 66), (25, 108), (-5, 112), (1, 88)], "#CBD2EC", 0.7),
              ([(21, 66), (42, 60), (41, 80), (46, 100), (25, 108)], "#6A76AA", 0.75), ([(-5, 112), (25, 108), (22, 140), (-4, 140)], "#A9B3DA", 0.7),
              ([(25, 108), (46, 100), (50, 140), (22, 140)], "#5D689C", 0.75))

    def wall(doc, pl):
        W = [pl(*p) for p in rock]
        d = cr_d(W, True, 0.55)
        xs, ys = [p[0] for p in W], [p[1] for p in W]
        out = solid(doc, "wall", d, (min(xs), min(ys), max(xs), max(ys)), None, stops=[(0, "#B0B9DE"), (45, "#8D98C8"), (100, "#535E92")], bounce_c="#9CA8FF", shadow_c="#3F4972", shadow=False)
        o = []
        for pts, col, op in facets:
            cx, cy = sum(p[0] for p in pts) / len(pts), sum(p[1] for p in pts) / len(pts)
            grown = [(cx + (x - cx) * 1.0 + (-9 if x < 7 else 9 if x > 35 else 0), y - (9 if y < 1 else 0)) for x, y in pts]
            o.append(f'<path d="{poly_d([pl(*p) for p in grown], close=True)}" fill="{col}" fill-opacity="{op}" />')
        for c, r, _ in holds:
            x, y = pl(c[0] + 1, c[1] + 2.6)
            o.append(f'<ellipse cx="{f(x)}" cy="{f(y)}" rx="{f(pl.r(r))}" ry="{f(pl.r(r * 0.85))}" fill="#2D3260" fill-opacity="0.4" filter="{doc.filt(1.2)}" />')
        out.append(f'<g clip-path="{doc.ref("clip-wall")}">' + "".join(o) + "</g>")
        for i, (c, r, ramp) in enumerate(holds):
            out += prop_circle(f"hold{i}", c, r, ramp, shine=False)(doc, pl)
        return out
    F.prop(wall, [(-2, -6), (-2, 134), (44, 134)])
    hip, neck, head = (86, 86), (78, 53), (76, 30)
    F.seg("shirt", limb((76, 57), (61, 40), (48, 21), r=(7.4, 6.6, 5.6)))
    F.seg("skin", hand_part((47, 20), 5.6))
    F.seg("pants", limb((84, 92), (66, 103), (62, 119), r=(9.6, 8.4, 7.0)))
    soled_shoe(F, "sole-far", chain([(61, 120, 6.2), (51, 120.4, 5.0)]), 1, "#FF8C24", w=2.6)
    knee = limb((82, 91), (59, 78), (59, 91), r=(10.4, 9.0, 7.4))
    F.seg("pants", ell(hip[0], hip[1] + 3, 13.6, 11, 0, cast=True), knee)
    soled_shoe(F, "sole-near", chain([(59, 92.6, 6.8), (47.6, 93, 5.4)]), 1, "#FF8C24", w=2.8)
    F.seg("skin", neck_part(neck, head, r=6.2))
    F.seg("shirt", torso_chain(hip, neck, (15.0, 15.0, 14.6)))
    F.place_head(head[0], head[1], look=-1.0, tilt=10, mouth="smile", s=0.95)
    F.seg("shirt", limb((80, 57), (70, 76), (52, 63), r=(8.0, 7.2, 6.2)))
    F.seg("skin", hand_part((50, 61.4), 6.0))


def pose_massage(F):
    """1f486: the client's bust, head tipped forward with eyes closed; two hands reach down from above and lie flat on the hair, a
    band of hair left free between them and the forehead.  The masseur's thumbs are behind the head.  The white cuff ends the
    sleeve, so the purple cannot read as a mitt on the client's own raised arm (spec 15.6)."""
    cx = 64
    bust(F, cy=58, hw=34, s=1.14, mouth="smile", eyes="closed", extra=crown_hair(-8.4))()
    F.mat("cuff", ramp_pal("white"))
    hair = R.C.HAIR[F.hair]["core"]   # the usual warm shadow of a hand glows orange on dark hair (spec 12.8)
    F.mat("palm", dict(F.mats["skin"], cast=(hair, mix(hair, "#1E1129", 0.5))))
    (x0, y0), (x1, y1) = (41, 7), (35, 18)
    n = math.hypot(x1 - x0, y1 - y0)
    ux, uy, h = (x1 - x0) / n, (y1 - y0) / n, 8.9
    for k in (-1, 1):
        X = lambda x: cx + k * x
        F.seg("palm", *bust_hand(X(32), 27, -k * 116, k < 0, 0.3, thumb=False))
        F.seg("shirt2", chain([(X(x0), y0, 9.2), (X(x1), y1, 8.2)], cast=True))
        # a band across the arm, wider than the round sleeve end it hides
        F.seg("cuff", blob([(X(x1 + ux * (4.5 + a) - uy * b), y1 + uy * (4.5 + a) + ux * b) for a, b in (
            (-3, h), (0, h), (3, h), (4, h - 1.6), (4, 0), (4, 1.6 - h), (3, -h), (0, -h), (-3, -h), (-4, 1.6 - h), (-4, 0), (-4, h - 1.6))], cast=True, tension=0.5))


def scissors(cx, cy, ang=-145, s=1.3):
    def fn(doc, pl):
        out = []
        a = math.radians(ang)
        ux, uy = math.cos(a), math.sin(a)
        nx, ny = -uy, ux
        steel = [(0, "#C9D2EC"), (32, "#A0ADD4"), (72, "#6B79A8"), (100, "#434E78")]
        for sg in (-1, 1):
            # Angled crossing blades meeting at pivot (cx, cy)
            ang_b = a + sg * math.radians(13)
            bux, buy = math.cos(ang_b), math.sin(ang_b)
            tip = (cx + bux * 18.5 * s, cy + buy * 18.5 * s)
            base = (cx - bux * 6.5 * s, cy - buy * 6.5 * s)
            A, B = pl(*base), pl(*tip)
            R = pl.r(2.8 * s)
            d = tcap_d(A, R, B, R * 0.35)
            out += solid(doc, f"blade{sg}", d, (min(A[0], B[0]) - R, min(A[1], B[1]) - R, max(A[0], B[0]) + R, max(A[1], B[1]) + R),
                         None, shine=True, stops=steel, bounce_c="#A7B2DB", shadow_c="#4B5680", shadow=False, bounce=False)
            # Finger handle loops behind pivot
            hc = pl(cx - ux * 10.5 * s - nx * sg * 4.8 * s, cy - uy * 10.5 * s - ny * sg * 4.8 * s)
            out.append(f'<circle cx="{f(hc[0])}" cy="{f(hc[1])}" r="{f(pl.r(3.7 * s))}" fill="none" stroke="#E8502A" stroke-width="{f(pl.r(2.4 * s))}" />')
        # Pivot rivet
        pv = pl(cx, cy)
        out.append(f'<circle cx="{f(pv[0])}" cy="{f(pv[1])}" r="{f(pl.r(1.5 * s))}" fill="#4B5680" />')
        return out
    return fn


def pose_haircut(F):
    cx = 64
    neck_column(F, cx, 68, 0.95)
    cape_pal = custom_pal([(0, "#FAF9FF"), (35, "#DCE2F6"), (75, "#B0BCE2"), (100, "#8695C9")], "#9CA8FF", "#6E7CB2")
    F.mat("cape", cape_pal)
    F.seg("cape", blob([(cx - 22, 82), (cx - 12, 70), (cx, 68), (cx + 12, 70), (cx + 22, 82), (cx + 31, 108), (cx + 22, 114), (cx, 116), (cx - 22, 114), (cx - 31, 108)], cast=True, tension=0.8))
    cape = F.items[-1][2]
    band = lambda doc, pl: [f'<path d="M {pt(pl(cx - 9, 66))} L {pt(pl(cx + 9, 66))} L {pt(pl(cx + 9, 69.2))} C {pt(pl(cx + 9, 78))} {pt(pl(cx - 9, 78))} {pt(pl(cx - 9, 69.2))} Z" fill="#8E9DCE" fill-opacity="0.6" />']
    folds = fold_marks([((cx - 20, 118), (cx - 17, 100), (cx - 10, 84), 2.4), ((cx - 7, 119), (cx - 6, 106), (cx - 4, 95), 2.0),
                        ((cx + 9, 119), (cx + 8, 102), (cx + 4.5, 86), 2.4), ((cx + 22, 118), (cx + 18, 104), (cx + 13, 92), 2.0)], "#8E9DCE", 0.38)
    F.prop(on_parts("cape", cape, folds, band), [])
    bust_neck(F, cx, 68, 0.95, ring=False)
    F.place_head(cx, 44, s=0.95, mouth="smile", eyes="open", tilt=-2)
    # the open blades straddle the edge of the hair above the ear, clear of the face
    F.prop(scissors(104.5, 44, ang=-146, s=1.5), [(84, 20), (122, 60), (119, 66)])


LEVEL_TWO = {"1f9d7": pose_climb, "1f9d6": pose_steam, "1f486": pose_massage, "1f487": pose_haircut, "1f46f": pose_bunny, "1f9d1-200d-1fa70": pose_ballet}
WAIST_UP = {*GESTURES.values(), pose_massage, pose_haircut, pose_steam}
