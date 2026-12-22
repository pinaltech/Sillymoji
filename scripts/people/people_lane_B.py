"""Lane B person-gesture / person-activity / person-sport poses (built on rig_lane_B + core)."""
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from rig_lane_B import *
import rig_lane_B as R
from hands import smooth

HIP = (64, 78)
NECK = (64, 50)
HEAD = (64, 29)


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


def stand_legs(F, hip=HIP, spread=2.0, bend=(0, 0)):
    la, lp = leg_chain((hip[0] - 5.6, hip[1] + 3), -spread + bend[0], -spread * 0.2 + bend[1], r=(7.4, 6.8, 6.0))
    ra, rp = leg_chain((hip[0] + 5.6, hip[1] + 3), spread - bend[0], spread * 0.2 - bend[1], r=(7.4, 6.8, 6.0))
    F.seg("pants", pelvis_front(hip), la, ra)
    F.seg("shoe", shoe(lp[2], 0), shoe(rp[2], 0))


def stand_body(F, hip=HIP, neck=NECK, head=HEAD, r=(14.5, 13.5, 12.6)):
    F.seg("skin", neck_part(neck, head))
    F.seg("shirt", torso_chain(hip, neck, r))


def shoulders(neck, w=11.0, dy=5.5):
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


def pose_frown(F):
    pose_stand(F, mouth="frown", brows="worried", arms=((-4, -2), (4, 2)), tilt=-4)


def pose_pout(F):
    pose_stand(F, mouth="pout", brows="angry", arms=((-14, -4), (14, 4)))


def pose_no(F):
    """1f645: forearms crossed in a big X in front of the chest (elbows low and wide, hands up at the opposite
    shoulders) so the refusal reads at 24px."""
    stand_legs(F)
    stand_body(F)
    F.place_head(HEAD[0], HEAD[1], mouth="flat")
    sl, sr = shoulders(NECK, 11, 6)
    a1 = chain([(sl[0], sl[1], 5.8), (40, 74, 5.4), (82, 47, 5.0)], cast=True, sheen=True)
    a2 = chain([(sr[0], sr[1], 5.8), (88, 74, 5.4), (46, 47, 5.0)], cast=True, sheen=True)
    F.seg("shirt", a1)
    F.seg("skin", hand_part((83.5, 46), 5.2))
    F.seg("shirt", a2)
    F.seg("skin", hand_part((44.5, 46), 5.2))


def pose_ok(F):
    """1f646: arms arch wide and clearly OVER the top of the head so the hands meet cleanly above the hair crown."""
    stand_legs(F)
    stand_body(F)
    F.place_head(HEAD[0], HEAD[1] + 5.0, mouth="smile")
    sl, sr = shoulders(NECK, 11, 5.5)
    # wrists stop short of the centre so the two hands (which grow out of the sleeves, spec 15.7) meet visibly overhead
    a1 = chain([(sl[0], sl[1], 5.6)] + smooth([(34.5, 45, 5.2), (34, 31, 5.0), (39.5, 18.5, 4.8), (53.5, 10.5, 4.6)]), cast=True, sheen=True)
    a2 = chain([(sr[0], sr[1], 5.6)] + smooth([(93.5, 45, 5.2), (94, 31, 5.0), (88.5, 18.5, 4.8), (74.5, 10.5, 4.6)]), cast=True, sheen=True)
    F.seg("shirt", a1, a2)
    F.seg("skin", hand_part((53.5, 10.5), 4.3), hand_part((74.5, 10.5), 4.3))


def pose_tip(F):
    stand_legs(F)
    stand_body(F)
    F.place_head(HEAD[0], HEAD[1], mouth="smile", tilt=4)
    sl, sr = shoulders(NECK)
    a1 = chain([(sl[0], sl[1], 5.8), (42, 68, 5.3), (53, 77, 4.9)], cast=True, sheen=True)
    F.seg("shirt", a1)
    F.seg("skin", hand_part((53, 77)))
    # Tipping hand drawn BEFORE melted sleeve so hand emerges seamlessly from under the cuff & shoulder melts into torso (§15.7)
    F.seg("skin", chain([(102, 50.5, 4.5), (114, 46, 4.8)], cast=True, sheen=False))
    a2 = chain([(sr[0], sr[1], 5.8), (92, 64, 5.3), (103, 50, 4.9)], cast=True, sheen=True)
    F.seg("shirt", *melt_limb(a2))


def pose_raise(F):
    stand_legs(F)
    stand_body(F)
    F.place_head(HEAD[0], HEAD[1], mouth="smile")
    sl, sr = shoulders(NECK)
    a1, p1 = arm_chain(sl, -6, -2)
    F.seg("shirt", a1)
    F.seg("skin", hand_part(p1[2]))
    a2 = chain([(sr[0], sr[1], 5.8), (84, 36, 5.3), (82, 12, 4.9)], cast=True, sheen=True)
    F.seg("shirt", a2)
    F.seg("skin", hand_part((82, 10), 5.4))


def pose_deaf(F):
    stand_legs(F)
    stand_body(F)
    F.place_head(HEAD[0], HEAD[1], mouth="smile", tilt=-3)
    sl, sr = shoulders(NECK)
    a1, p1 = arm_chain(sl, -6, -2)
    F.seg("shirt", a1)
    F.seg("skin", hand_part(p1[2]))
    a2 = chain([(sr[0], sr[1], 5.8), (94, 63, 5.3), (89, 43, 4.9)], cast=True, sheen=True)
    F.seg("shirt", a2)
    F.seg("skin",
          chain([(87.5, 40, 3.2), (82.0, 32.0, 2.8)], cast=False, sheen=False),
          hand_part((89, 42.5), 5.1))


def pose_bow(F):
    hip = (70, 80)
    neck = (50, 60)
    head = (36, 63)
    la, lp = leg_chain((hip[0] + 1, hip[1] + 3), 2, 0)
    F.seg("pants", ell(hip[0], hip[1] + 2, 11, 9, 0, cast=True), la)
    F.seg("shoe", shoe(lp[2], -1))
    F.seg("skin", chain([(neck[0] - 2, neck[1] + 4, 6.6), (head[0] + 8, head[1] + 4, 5.2)], sheen=False))
    F.seg("shirt", as_body(chain([(neck[0] + 1, neck[1] + 3, 14.5), (60, 70, 13.5), (hip[0], hip[1], 12.6)], cast=True, sheen=False)))
    F.place_head(head[0] + 5, head[1] + 3, tilt=-48, look=-1.0, mouth="smile", eyes="closed")   # back of the head on the shoulders
    ar, p = arm_chain((54, 66), -22, -6)
    F.seg("shirt", ar)
    F.seg("skin", hand_part(p[2]))


def pose_facepalm(F):
    stand_legs(F)
    stand_body(F)
    F.place_head(HEAD[0], HEAD[1], mouth="frown", tilt=7, eyes="hidden")
    sl, sr = shoulders(NECK)
    a1, p1 = arm_chain(sl, -6, -2)
    F.seg("shirt", a1)
    F.seg("skin", hand_part(p1[2]))
    # the hand grows out of the sleeve (drawn first so the cuff covers the wrist, spec 15.7): a palm on the brow and four
    # fingers held together running up-left over the forehead, thumb along the temple; slightly higher so the frown and
    # chin read cleanly, with a crisp contact shadow separating hand from face.
    w, d = (73.5, 31.0), (-0.78, -0.62)
    n = (-d[1], d[0])
    P = lambda t, o=0.0: (w[0] + d[0] * t + n[0] * o, w[1] + d[1] * t + n[1] * o)
    fingers = [chain([(*P(8.5, o), 2.7), (*P(8.5 + L, o * 1.08), 2.5)], cast=True, sheen=False)
               for o, L in ((-4.1, 8.2), (-1.4, 9.6), (1.4, 9.2), (4.1, 6.8))]
    palm = blob([P(-1, 4.2), P(5, 6.0), P(10.0, 5.8), P(12.0, 0), P(10.0, -5.8), P(5, -6.0), P(-1, -4.2)], cast=True)
    thumb = chain([(*P(3.5, -4.8), 3.1), (*P(7.5, -8.8), 2.8), (*P(11.2, -10.4), 2.5)], cast=True, sheen=False)
    F.seg("skin", *fingers, palm, thumb)
    a2 = chain([(sr[0], sr[1], 5.8), (91, 52, 5.2), (w[0], w[1], 4.8)], cast=True, sheen=True)
    F.seg("shirt", *melt_limb(a2))


def pose_shrug(F):
    stand_legs(F)
    stand_body(F)
    F.place_head(HEAD[0], HEAD[1] + 1.5, mouth="smirk", tilt=7, eyes="open", brows="raised")
    sl, sr = shoulders(NECK, 11.5, 5.5)
    # Upturned open palms drawn BEFORE melted sleeves so cuffs cover wrists and shoulders melt cleanly into torso (§15.7)
    F.seg("skin",
          chain([(25, 52, 4.4), (17.5, 47.5, 4.8)], cast=True, sheen=False),
          chain([(103, 52, 4.4), (110.5, 47.5, 4.8)], cast=True, sheen=False))
    a1 = chain([(sl[0], sl[1], 5.8), (36, 67, 5.3), (25, 52, 4.9)], cast=True, sheen=True)
    a2 = chain([(sr[0], sr[1], 5.8), (92, 67, 5.3), (103, 52, 4.9)], cast=True, sheen=True)
    F.seg("shirt", *melt_limb(a1), *melt_limb(a2))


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


def white_cane(a, b, tag="cane"):
    def fn(doc, pl):
        A, B = pl(*a), pl(*b)
        R = pl.r(2.1)
        d = tcap_d(A, R, B, R)
        bb = (min(A[0], B[0]) - R - 1, min(A[1], B[1]) - R - 1, max(A[0], B[0]) + R + 1, max(A[1], B[1]) + R + 1)
        cane_stops = [(0, "#FAF9FF"), (34, "#D7DFF4"), (74, "#9CA9D6"), (100, "#7583BA")]
        out = solid(doc, tag, d, bb, None, stops=cane_stops, bounce_c="#8A98CC", shadow_c="#5C678F", shadow=False, bounce=False, crown=False)
        # Subtle inset lower-edge periwinkle shading so the white shaft pops on #FFFFFF
        cl = doc.clip(f"clip-{tag}-hem", f'<path d="{d}" />')
        out.append(f'<g clip-path="{cl}"><path d="{d}" fill="none" stroke="#6E7CB2" stroke-opacity="0.45" stroke-width="{f(pl.r(1.5))}" /></g>')
        u = (B[0] - A[0], B[1] - A[1])
        L = math.hypot(*u) or 1.0
        u = (u[0] / L, u[1] / L)
        # Dark ergonomic grip at the top
        g1 = (A[0] + u[0] * L * 0.16, A[1] + u[1] * L * 0.16)
        out.append(f'<path d="M {pt(A)} L {pt(g1)}" stroke="#4A3B61" stroke-width="{f(pl.r(4.6))}" stroke-linecap="round" />')
        # Coral-red reflective band near the lower end
        p1 = (B[0] - u[0] * L * 0.36, B[1] - u[1] * L * 0.36)
        p2 = (B[0] - u[0] * L * 0.18, B[1] - u[1] * L * 0.18)
        out.append(f'<path d="M {pt(p1)} L {pt(p2)}" stroke="#E8502A" stroke-width="{f(pl.r(4.1))}" stroke-linecap="butt" />')
        # Rounded slate roller tip
        out.append(f'<circle cx="{f(B[0])}" cy="{f(B[1])}" r="{f(pl.r(2.6))}" fill="#4A3B61" />')
        return out
    return fn


def pose_walk(F, stride=1.0, run=False, cane=False, wide=False):
    hip = (66, 80)
    lean = -16.0 if run else -5.0
    t = math.radians(lean)
    neck = (hip[0] + 28 * math.sin(t), hip[1] - 28 * math.cos(t))
    head = (neck[0] - (4 if run else 2.5), neck[1] - 20.5)
    if not run:
        farm, fp = arm_chain((neck[0] + 2, neck[1] + 7), -28, -42)
        fleg, flp = leg_chain((hip[0] + 2, hip[1] + 2), 22 * stride, 38 * stride)
        nleg, nlp = leg_chain((hip[0] - 2, hip[1] + 2), -30 * stride, -8 * stride)
        narm, np_ = arm_chain((neck[0] + 3, neck[1] + 7), 26, 46)
        if cane:
            farm, fp = arm_chain((neck[0] + 2, neck[1] + 7), -34, -58)
    else:
        farm, fp = arm_chain((neck[0] + 2, neck[1] + 7), -55, -128)
        fleg, flp = leg_chain((hip[0] + 2, hip[1] + 2), 30, 108)
        nleg, nlp = leg_chain((hip[0] - 2, hip[1] + 2), -70, -6)
        narm, np_ = arm_chain((neck[0] + 3, neck[1] + 7), 42, 125)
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
    if cane:
        F.prop(white_cane((fp[2][0] - 1, fp[2][1] - 2), (fp[2][0] - 15, 118)), [(fp[2][0] - 15, 118)])


def pose_run(F, **kw):
    pose_walk(F, run=True)


def pose_stand_plain(F):
    pose_stand(F)


def pose_kneel(F):
    hip = (66, 80)
    neck = (hip[0] - 2, hip[1] - 28)
    head = (neck[0] - 2, neck[1] - 20.5)
    kn, kp = leg_chain((hip[0] - 3, hip[1] + 2), -84, 8)
    bk, bp = leg_chain((hip[0] + 1, hip[1] + 2), -10, 86)
    F.seg("pants", bk)
    F.seg("shoe", shoe(bp[2], 1, ln=8.0, drop=0.8))
    F.seg("pants", ell(hip[0], hip[1] + 3, 11.6, 9, 0, cast=True), kn)
    F.seg("shoe", shoe(kp[2], -1))
    F.seg("skin", neck_part(neck, head))
    F.seg("shirt", torso_chain(hip, neck, (14, 13.2, 12.6)))
    ar, p = arm_chain((neck[0] + 2, neck[1] + 7), -18, -62)
    F.seg("shirt", ar)
    F.seg("skin", hand_part(p[2]))
    F.place_head(head[0], head[1], look=-1.0, tilt=-3)


# ---- wheelchair
def wheelchair(F, hip, motor=False):
    wx, wy = hip[0] + 6, hip[1] + 14
    big, small = 21.0, 6.0
    seat_y = hip[1] + 11
    frame = "#82759E"
    parts = []

    def under(doc, pl):
        out = []
        # frame: seat bar, back bar, footrest, caster fork
        for pts, w in (([(hip[0] - 18, seat_y), (hip[0] + 12, seat_y)], 4.2), ([(hip[0] + 14, seat_y), (hip[0] + 18, hip[1] - 28)], 4.2),
                       ([(hip[0] - 18, seat_y), (hip[0] - 24, seat_y + 22)], 3.6), ([(hip[0] - 24, seat_y + 22), (hip[0] - 34, seat_y + 25)], 3.6)):
            out += prop_line("fr", pts, w, frame)(doc, pl)
        return out

    def wheels(doc, pl):
        out = []
        c = (wx, wy)
        out += prop_ring("tyre", c, big, 4.6, "#4A3B61")(doc, pl)
        out += prop_ring("rim", c, big - 5.2, 1.8, "#9E5CFF" if False else "#B8C8F5", shadow=False)(doc, pl)
        out += prop_circle("hub", c, 4.4, "silver", shadow=False)(doc, pl)
        out += prop_circle("cast", (hip[0] - 34, seat_y + 30), 4.6, "slate")(doc, pl)
        return out
    return under, wheels


def pose_wheelchair(F, motor=False):
    hip = (70, 72)
    neck = (hip[0] + 1, hip[1] - 27)
    head = (neck[0] - 2, neck[1] - 20.5)
    under, wheels = wheelchair(F, hip, motor)
    F.prop(under, [(hip[0] - 34, hip[1] + 40), (hip[0] + 20, hip[1] - 30)])
    th, tp = leg_chain((hip[0] - 4, hip[1] + 4), -88, 6)
    F.seg("pants", ell(hip[0], hip[1] + 3, 11.6, 9, 0, cast=True), th)
    F.seg("shoe", shoe(tp[2], -1, ln=9, drop=1.6))
    F.seg("skin", neck_part(neck, head))
    F.seg("shirt", torso_chain(hip, neck, (14, 13.2, 12.6)))
    F.prop(wheels, [(hip[0] + 6, hip[1] + 14 + 24), (hip[0] + 6 + 24, hip[1] + 14)])
    if motor:
        F.prop(prop_capsule("batt", (hip[0] - 6, hip[1] + 20), (hip[0] + 8, hip[1] + 20), 6.5, "slate"), [])
        F.prop(prop_capsule("joy", (hip[0] - 18, hip[1] + 2), (hip[0] - 26, hip[1] - 4), 2.6, "slate"), [])
    ar, p = arm_chain((neck[0] + 2, neck[1] + 7), -8, -66) if motor else arm_chain((neck[0] + 2, neck[1] + 7), 14, 66)
    F.seg("shirt", ar)
    F.seg("skin", hand_part(p[2]))
    F.place_head(head[0], head[1], look=-1.0)


# ---- dancing
def dress_prop(top, hem_y, w_top=13.0, w_hem=24.0, sway=0.0, ramp="red", tag="dress"):
    cx = top[0]

    def fn(doc, pl):
        pts = [(cx - w_top, top[1]), (cx + w_top, top[1]), (cx + w_hem * 0.9 + sway, hem_y - 8), (cx + w_hem + sway, hem_y),
               (cx + w_hem * 0.4 + sway, hem_y + 3), (cx - w_hem * 0.3 + sway, hem_y + 1.5), (cx - w_hem + sway, hem_y + 2.5), (cx - w_hem * 0.92 + sway, hem_y - 8)]
        W = [pl(*p) for p in pts]
        d = cr_d(W, True, 0.8)
        xs, ys = [p[0] for p in W], [p[1] for p in W]
        return solid(doc, tag, d, (min(xs), min(ys), max(xs), max(ys)), ramp, shadow=False)
    return fn


def pose_dance_woman(F):
    hip = (64, 76)
    neck = (62, 49)
    head = (61, 28)
    la, lp = leg_chain((hip[0] - 5, hip[1] + 8), -10, -2)
    ra, rp = leg_chain((hip[0] + 5, hip[1] + 8), 38, 62)
    F.seg("shoe", shoe(rp[2], 1), shoe(lp[2], 0))
    F.seg("skin", la, ra)
    # Both bare upper arms drawn behind the sleeveless bodice so neither shoulder cap overlaps the pink strap (§15.7)
    F.seg("skin",
          chain([(neck[0] + 8, neck[1] + 6, 5.2), (84, 36, 4.9), (92, 14, 4.6)], cast=True, sheen=True),
          chain([(neck[0] - 8, neck[1] + 6, 5.2), (42, 66, 4.9)], cast=True, sheen=True))
    F.seg("skin", hand_part((92, 12.5), 4.8))
    F.seg("skin", neck_part(neck, head))
    F.seg("shirt", torso_chain((hip[0], hip[1] - 6), neck, (12.5, 11.5, 11.0)))
    F.prop(dress_prop((hip[0], hip[1] - 10), hip[1] + 22, 11.5, 22, 3, "red"), [(hip[0] - 24, hip[1] + 24), (hip[0] + 24, hip[1] + 24)])
    # Forearm & hand resting cleanly on the hip in front of the skirt
    F.seg("skin", chain([(42, 66, 4.9), (54, 76, 4.6)], cast=True, sheen=True))
    F.place_head(head[0], head[1], tilt=8, look=0.0, mouth="smile")


def pose_dance_man(F):
    hip = (64, 78)
    neck = (62, 50)
    head = (60, 29)
    la, lp = leg_chain((hip[0] - 6, hip[1] + 3), -22, 2)
    ra, rp = leg_chain((hip[0] + 6, hip[1] + 3), 26, 14)
    F.seg("pants", pelvis_front(hip), la, ra)
    F.seg("shoe", shoe(lp[2], -1), shoe(rp[2], 1))
    F.seg("skin", neck_part(neck, head))
    F.seg("shirt", torso_chain((hip[0] - 1, hip[1]), neck, (14, 13.2, 12.6)))
    F.place_head(head[0], head[1], tilt=-6, mouth="grin")
    ar1 = chain([(neck[0] + 11, neck[1] + 6, 5.8), (84, 34, 5.3), (96, 14, 4.9)], cast=True, sheen=True)
    ar2 = chain([(neck[0] - 11, neck[1] + 6, 5.8), (40, 70, 5.3), (53, 80, 4.9)], cast=True, sheen=True)
    F.seg("shirt", ar1, ar2)
    F.seg("skin", hand_part((97, 12), 5.0), hand_part((54, 80), 4.8))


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
    F.mat("shirt", ramp_pal("slate"))
    F.mat("pants", ramp_pal("slate"))
    sh_fn = lambda doc, pl: [f'<ellipse cx="{f(pl(64, 118)[0])}" cy="{f(pl(64, 118)[1])}" rx="{f(pl.r(20))}" ry="{f(pl.r(3.4))}" fill="#7A2E3A" fill-opacity="0.22" filter="{doc.filt(2.2)}" />']
    F.prop(sh_fn, [(64, 118)])
    hip = (64, 70)
    neck = (64, 42)
    head = (64, 21)
    # Straight, naturally hanging legs with two distinct shoes hovering clearly above the levitation shadow
    la, lp = leg_chain((hip[0] - 6.0, hip[1] + 3), -2, 0, r=(7.4, 6.7, 5.9), th=17.5, sh=16.5)
    ra, rp = leg_chain((hip[0] + 6.0, hip[1] + 3), 2, 0, r=(7.4, 6.7, 5.9), th=17.5, sh=16.5)
    F.seg("pants", pelvis_front(hip), la, ra)
    F.seg("shoe", shoe(lp[2], -1, ln=6.5, r=4.6, drop=2.8), shoe(rp[2], 1, ln=6.5, r=4.6, drop=2.8))
    F.seg("skin", neck_part(neck, head))
    F.seg("shirt", torso_chain(hip, neck))
    F.prop(prop_solid("shirtv", [(60, 44), (68, 44), (64, 64)], "white", smooth=False, shadow=False, bounce=False, crown=False), [])
    F.prop(prop_solid("tie", [(62.6, 48), (65.4, 48), (66.4, 62), (64, 66), (61.6, 62)], "red", shadow=False, bounce=False, crown=False), [])
    F.place_head(head[0], head[1], mouth="flat", hat=fedora, top=8)
    ar1, p1 = arm_chain((neck[0] - 11, neck[1] + 6), -32, -18)
    ar2, p2 = arm_chain((neck[0] + 11, neck[1] + 6), 32, 18)
    F.seg("shirt", ar1, ar2)
    F.seg("skin", hand_part(p1[2]), hand_part(p2[2]))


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
    return "".join(out)


def bust_blob(cx, top, bottom, hw):
    return blob([(cx - hw, bottom), (cx - hw, top + 18), (cx - hw * 0.72, top + 5), (cx, top), (cx + hw * 0.72, top + 5), (cx + hw, top + 18), (cx + hw, bottom)], cast=True, tension=0.9)


def pose_bunny(F):
    """People with bunny ears (1f46f and the 1f430 pairs): two slim full-body figures (the standard standing figure, not
    busts) side by side, heads tilted toward each other, inner hands clasped between them and outer hands on the hip."""
    F.mat("pants2", ramp_pal("brown" if F.gender == "man" else "slate"))
    for i, cx in enumerate((42, 86)):
        sg = -1 if i == 0 else 1          # outer side
        sk, sf, pf = ("skin", "shirt", "pants") if i == 0 else ("skin2", "shirt2", "pants2")
        hip, neck, head = (cx, 80), (cx, 52), (cx + (-1.5 if i == 0 else 1.5), 31)
        la, lp = leg_chain((hip[0] - 5.5, hip[1] + 3), -3, -1, r=(7.2, 6.4, 5.6))
        ra, rp = leg_chain((hip[0] + 5.5, hip[1] + 3), 3, 1, r=(7.2, 6.4, 5.6))
        F.seg(pf, chain([(hip[0] - 5.5, hip[1] + 3, 8.0), (hip[0] + 5.5, hip[1] + 3, 8.0)], cast=True, sheen=False), la, ra)
        F.seg("shoe", shoe(lp[2], 0), shoe(rp[2], 0))
        F.seg(sk, neck_part(neck, head))
        F.seg(sf, torso_chain(hip, neck, (12.6, 11.6, 11.0)))
        sh_out = (neck[0] + sg * 10, neck[1] + 5.5)
        sh_in = (neck[0] - sg * 10, neck[1] + 5.5)
        # outer arm: hand on the hip (elbow out)
        ao = chain([(sh_out[0], sh_out[1], 5.4), (cx + sg * 19, 70, 4.9), (cx + sg * 11, 80, 4.6)], cast=True, sheen=True)
        F.seg(sf, ao)
        F.seg(sk, hand_part((cx + sg * 10.5, 80.5), 4.4))
        F.place_head(head[0], head[1], s=0.8, mouth="smile", hat=bunny_ears, top=36,
                     hair=("dark" if i == 0 else "chestnut"),
                     style=(F.style if F.gender != "person" else ("bob" if i == 0 else "short")), tilt=(-6 if i == 0 else 6), second=(i == 1))
    # inner arms meet between them: each person's own sleeve and own skin tone, hands clasped
    F.seg("shirt", chain([(52, 57.5, 5.4), (58, 72, 4.9), (62.5, 82, 4.6)], cast=True, sheen=True))
    F.seg("skin", hand_part((63, 83), 4.4))
    F.seg("shirt2", chain([(76, 57.5, 5.4), (70, 72, 4.9), (65.5, 82, 4.6)], cast=True, sheen=True))
    F.seg("skin2", hand_part((65.5, 82), 4.4))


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
        F.seg(pf, chain([(hip[0] - 5.5, hip[1] + 3, 8.0), (hip[0] + 5.5, hip[1] + 3, 8.0)], cast=True, sheen=False), la, ra)
        F.seg("shoe", shoe(lp[2], 0), shoe(rp[2], 0))
        F.seg(sk, neck_part(neck, head))
        F.seg(sf, torso_chain(hip, neck, (12.6, 11.6, 11.0) if g != "woman" else (12.0, 11.0, 11.2)))
        sh_out = (neck[0] + sg * 10, neck[1] + 5.5)
        ao = chain([(sh_out[0], sh_out[1], 5.4), (cx + sg * 14.5, 68, 4.9), (cx + sg * 15.5, 82, 4.6)], cast=True, sheen=True)
        F.seg(sf, ao)
        F.seg(sk, hand_part((cx + sg * 15.8, 85), 4.4))
        style = dflt["style"] if g != "person" else ("bob" if i == 0 else "short")
        hair = dflt["hair"] if i == 0 or genders[0] != genders[1] else {"man": "chestnut", "woman": "dark", "person": "chestnut"}[g]
        F.place_head(head[0], head[1], s=0.8, mouth="smile", hair=hair, style=style, tilt=(-4 if i == 0 else 4), second=(i == 1),
                     beard=False)
    # inner arms: each in its own sleeve and skin; the right person's hand wraps over the left person's hand
    F.seg("shirt", chain([(52, 57.5, 5.4), (58, 70, 4.9), (61.5, 81, 4.6)], cast=True, sheen=True))
    F.seg("skin", hand_part((62.5, 84), 4.5))
    F.seg("shirt2", chain([(76, 57.5, 5.4), (70, 70, 4.9), (66.5, 81, 4.6)], cast=True, sheen=True))
    F.seg("skin2", hand_part((65.5, 85), 4.5))


def pose_ballet(F):
    F.mat("shirt", ramp_pal("pink"))
    F.mat("pants", ramp_pal("pink"))
    F.mat("shoe", ramp_pal("pink"))
    hip = (64, 74)
    neck = (hip[0] - 6, hip[1] - 26)
    head = (neck[0] - 3, neck[1] - 20)
    sl, sp = leg_chain((hip[0] - 1, hip[1] + 4), 0, 0, th=21, sh=21)
    fl, fp = leg_chain((hip[0] + 4, hip[1] + 2), 112, 118, th=21, sh=20)
    F.seg("pants", fl)
    F.seg("shoe", chain([(fp[2][0], fp[2][1], 3.6), (fp[2][0] + 7, fp[2][1] - 4, 2.6)], cast=True, sheen=False))
    F.seg("pants", sl)
    F.seg("shoe", chain([(sp[2][0] - 0.5, sp[2][1] + 1, 3.8), (sp[2][0] - 0.5, sp[2][1] + 8, 3.0)], cast=True, sheen=False))
    F.seg("skin", neck_part(neck, head))
    F.seg("shirt", torso_chain((hip[0], hip[1] - 2), neck, (11.5, 10.8, 10.2)))
    F.prop(prop_solid("tutu", [(hip[0] - 25, hip[1] + 3), (hip[0] - 12, hip[1] - 4), (hip[0] + 12, hip[1] - 4), (hip[0] + 26, hip[1] + 4),
                               (hip[0] + 14, hip[1] + 11), (hip[0], hip[1] + 7), (hip[0] - 14, hip[1] + 11)], "pink", smooth=True, tension=0.9), [(hip[0] - 25, hip[1] + 11), (hip[0] + 26, hip[1] + 11)])
    a1, p1 = arm_chain((neck[0] - 2, neck[1] + 8), -78, -96)
    a2, p2 = arm_chain((neck[0] + 4, neck[1] + 8), 128, 164)   # raised: level, its hand ran into the lifted foot
    F.seg("shirt", a2)
    F.seg("skin", hand_part(p2[2], 4.0))
    F.seg("shirt", a1)
    F.seg("skin", hand_part(p1[2], 4.0))
    F.place_head(head[0], head[1], look=-1.0, tilt=-6, style="bun", hair="dark", top=11)


def pose_steam(F):
    cx = 64
    F.prop(prop_capsule("bench", (20, 98), (108, 98), 5.0, "brown"), [(20, 98), (108, 98)])
    # Bare legs and bare skin feet resting below the wooden sauna bench (no dark shoes!)
    F.seg("skin",
          chain([(cx - 13, 98, 6.6), (cx - 14, 113, 5.6)], cast=True),
          chain([(cx + 13, 98, 6.6), (cx + 14, 113, 5.6)], cast=True),
          chain([(cx - 14, 116, 4.6), (cx - 21, 117, 3.7)], cast=False, sheen=False),
          chain([(cx + 14, 116, 4.6), (cx + 21, 117, 3.7)], cast=False, sheen=False))
    # Bare neck + unified bare shoulders & upper arms (drawn in one skin run behind towel so zero pasted-on shoulder caps, §15.7)
    F.seg("skin",
          chain([(cx, 60, 6.4), (cx, 67, 6.8)], sheen=False),
          chain([(cx - 17, 70, 5.6), (cx - 27, 84, 5.1), (cx - 22, 96, 4.6)], cast=False, sheen=False),
          chain([(cx + 17, 70, 5.6), (cx + 27, 84, 5.1), (cx + 22, 96, 4.6)], cast=False, sheen=False),
          bust_blob(cx, 64, 98, 21))
    # Sauna towel wrapped directly across the chest (woman/person) or waist (man), with crisp periwinkle-white shading
    towel_pal = custom_pal([(0, "#FAF9FF"), (35, "#E4E9F8"), (75, "#BAC5E6"), (100, "#8E9DCE")], "#9CA8FF", "#6E7CB2")
    F.mat("towel", towel_pal)
    ty = 82 if F.gender == "man" else 74
    towel_blob = blob([(cx - 21, ty + 1), (cx, ty - 1), (cx + 21, ty + 1), (cx + 23, 94), (cx + 18, 102),
                       (cx, 103), (cx - 18, 102), (cx - 23, 94)], cast=True, tension=0.65)
    F.seg("towel", towel_blob)
    # Soft towel fold edge line across top of wrap so it reads as wrapped terry cloth on light & dark UI
    F.prop(prop_line("tfold", [(cx - 19, ty + 2.5), (cx, ty + 1.0), (cx + 19, ty + 2.5)], 2.2, "#8E9DCE", 0.55, smooth=True, shadow=False), [])
    # Hands resting gently on the wooden bench at the sides of the towel
    F.seg("skin",
          chain([(cx - 26, 86, 4.8), (cx - 22, 96, 4.5)], cast=False, sheen=False),
          chain([(cx + 26, 86, 4.8), (cx + 22, 96, 4.5)], cast=False, sheen=False))
    F.place_head(cx, 47, s=0.8, mouth="smile", eyes="closed", tilt=2)   # head sits on the shoulders (was floating on a long neck)
    steam = [[(24, 66), (29, 54), (22, 42), (28, 30)], [(104, 66), (99, 54), (106, 42), (100, 30)], [(14, 90), (18, 80), (12, 70)]]
    for i, ln in enumerate(steam):
        F.prop(prop_line(f"st{i}", ln, 4.0, "#9CA8FF", 0.7, smooth=True, shadow=False), ln)


def pose_climb(F):
    def wall(doc, pl):
        out = []
        # Sculpted organic rock cliff face (no flat vertical/horizontal slab cuts)
        pts = [
            (13, 18), (20, 10), (32, 10), (41, 18),
            (44, 34), (40, 50), (45, 66), (41, 84), (44, 102), (38, 114),
            (26, 118), (14, 114), (9, 98), (11, 78), (9, 56), (11, 36),
        ]
        pw = [pl(*p) for p in pts]
        d = cr_d(pw, True, 0.72)
        xs, ys = [p[0] for p in pw], [p[1] for p in pw]
        out += solid(doc, "wall", d, (min(xs), min(ys), max(xs), max(ys)), None,
                     stops=[(0, "#F2BE8A"), (35, "#BA7342"), (75, "#854434"), (100, "#54222D")],
                     bounce_c="#B85E6B", shadow_c="#54222D", shadow=False)
        # Subtle rocky facet highlight lines clipped inside the crag
        wcl = doc.clip("clip-wall-rock", f'<path d="{d}" />')
        facets = "".join(
            f'<path d="{cr_d([pl(*p) for p in ln], False)}" fill="none" stroke="{col}" stroke-opacity="{op}" stroke-width="{f(pl.r(2.0))}" stroke-linecap="round" />'
            for ln, col, op in (
                # diagonal cracks, off-centre (level arcs between two holds read as brows / a mouth)
                ([(12, 40), (22, 52), (26, 60)], "#54222D", 0.28),
                ([(40, 72), (32, 80), (30, 94)], "#54222D", 0.28),
                ([(18, 22), (24, 18), (33, 20)], "#FFE3C7", 0.32),
            )
        )
        out.append(f'<g clip-path="{wcl}">{facets}</g>')
        for i, (c, r, ramp) in enumerate([((32, 26), 5.2, "red"), ((34, 48), 4.8, "teal"), ((20, 67), 5.0, "orange"), ((33, 87), 5.4, "green"), ((22, 105), 4.8, "purple")]):
            out += prop_circle(f"hold{i}", c, r, ramp, shadow=False)(doc, pl)
        return out
    F.prop(wall, [(9, 10), (45, 118)])
    # Rope runs cleanly along the cliff gap left of the climber's head down to the waist harness
    rope = [(50, 8), (52, 34), (57, 62), (68, 84)]
    F.prop(prop_line("rope", rope, 2.6, "#E8502A", smooth=True, shadow=False), rope)
    hip = (74, 86)
    neck = (hip[0] - 1, hip[1] - 28)
    head = (neck[0] - 3, neck[1] - 20)
    fl, flp = leg_chain((hip[0] - 3, hip[1] + 3), -66, 40)
    bl, blp = leg_chain((hip[0] + 2, hip[1] + 3), 8, -10)
    F.seg("pants", bl)
    F.seg("shoe", shoe(blp[2], -1))
    # Far arm reaches clearly UP-LEFT onto the red rock hold (sleeve & hand well clear of face & gripping the hold)
    a2 = chain([(neck[0] - 1, neck[1] + 5, 5.8), (54, 45, 5.2), (39, 30, 4.8)], cast=True, sheen=True)
    F.seg("shirt", a2)
    F.seg("skin", hand_part((38, 29), 4.8))
    F.seg("pants", ell(hip[0], hip[1] + 3, 11.6, 9, 0, cast=True), fl)
    F.seg("shoe", shoe(flp[2], -1))
    F.seg("skin", neck_part(neck, head))
    F.seg("shirt", torso_chain(hip, neck, (14, 13.2, 12.6)))
    a1, p1 = arm_chain((neck[0] - 1, neck[1] + 7), -92, -122)
    F.seg("shirt", a1)
    F.seg("skin", hand_part(p1[2]))
    F.place_head(head[0], head[1], look=-1.0, tilt=-6, mouth="smile")


def pose_massage(F):
    """1f486: the client's bust with eyes closed; the masseur's two hands cup the temples smoothly from above-side,
    emerging from compact cuffs (shirt2) positioned cleanly beside the head (not giant antennas, spec 15.6)."""
    cx = 64
    F.seg("skin", chain([(cx, 62, 6.6), (cx, 72, 7.0)], sheen=False))
    F.seg("shirt", bust_blob(cx, 72, 115, 29))
    F.place_head(cx, 48, s=0.96, mouth="smile", eyes="closed", tilt=0)
    F.mat("cuff", ramp_pal("white"))
    for sg in (-1, 1):
        X = lambda x: cx + sg * x
        # four fingertips pressed into the hair above the temple and a thumb by the ear: a working hand reaching in from
        # outside.  The white cuff ends the sleeve, so the purple cannot read as a mitt on the client's own raised arm.
        palm = blob([(X(29.5), 24.5), (X(33.5), 30), (X(31), 38), (X(25), 40), (X(20.5), 35), (X(21.5), 28)], cast=True)
        fingers = [chain([(X(24), 27.5 + 3.3 * i, 2.7), (X(tx), ty, 2.4)], cast=True, sheen=False)
                   for i, (tx, ty) in enumerate(((11.0, 29.0), (9.5, 34.5), (11.5, 39.8), (15.0, 44.0)))]
        thumb = chain([(X(28), 36, 3.1), (X(24.5), 45, 2.9), (X(21), 50, 2.6)], cast=True, sheen=False)
        F.seg("skin", chain([(X(37), 21, 4.8), (X(28), 31, 5.2)], cast=True, sheen=False), *fingers, thumb, palm)
        F.seg("shirt2", chain([(X(50), 6, 7.6), (X(39), 18.5, 6.8)], cast=True, sheen=True))
        F.seg("cuff", as_body(chain([(X(40.8), 21.6, 2.7), (X(34.4), 16.0, 2.7)], cast=True, sheen=False)))


def scissors(cx, cy, ang=-145, s=1.3):
    def fn(doc, pl):
        out = []
        a = math.radians(ang)
        ux, uy = math.cos(a), math.sin(a)
        nx, ny = -uy, ux
        steel = [(0, "#FFFFFF"), (32, "#C6D0EA"), (72, "#7C8AB6"), (100, "#4B5680")]
        for sg in (-1, 1):
            # Angled crossing blades meeting at pivot (cx, cy)
            ang_b = a + sg * math.radians(13)
            bux, buy = math.cos(ang_b), math.sin(ang_b)
            tip = (cx + bux * 18.5 * s, cy + buy * 18.5 * s)
            base = (cx - bux * 6.5 * s, cy - buy * 6.5 * s)
            A, B = pl(*base), pl(*tip)
            R = pl.r(2.4 * s)
            d = tcap_d(A, R, B, R * 0.35)
            out += solid(doc, f"blade{sg}", d, (min(A[0], B[0]) - R, min(A[1], B[1]) - R, max(A[0], B[0]) + R, max(A[1], B[1]) + R),
                         None, stops=steel, bounce_c="#A7B2DB", shadow_c="#4B5680", shadow=False, bounce=False)
            # Finger handle loops behind pivot
            hc = pl(cx - ux * 10.5 * s - nx * sg * 4.8 * s, cy - uy * 10.5 * s - ny * sg * 4.8 * s)
            out.append(f'<circle cx="{f(hc[0])}" cy="{f(hc[1])}" r="{f(pl.r(3.7 * s))}" fill="none" stroke="#E8502A" stroke-width="{f(pl.r(2.4 * s))}" />')
        # Pivot rivet
        pv = pl(cx, cy)
        out.append(f'<circle cx="{f(pv[0])}" cy="{f(pv[1])}" r="{f(pl.r(1.5 * s))}" fill="#4B5680" />')
        return out
    return fn


def comb_prop(x, y, ang=-14, s=1.0):
    """Clean salon comb angled gently next to the left side of the hair."""
    def fn(doc, pl):
        out = []
        a = math.radians(ang)
        ux, uy = math.sin(a), math.cos(a)      # along spine (downward)
        tx, ty = math.cos(a), -math.sin(a)     # teeth pointing right toward hair
        p0 = (x - ux * 14 * s, y - uy * 14 * s)
        p1 = (x + ux * 14 * s, y + uy * 14 * s)
        # Teeth first
        for i in range(6):
            k = -11.0 + i * 4.4
            b = (x + ux * k * s, y + uy * k * s)
            t = (b[0] + tx * 8.5 * s, b[1] + ty * 8.5 * s)
            B, T = pl(*b), pl(*t)
            out.append(f'<path d="M {pt(B)} L {pt(T)}" stroke="#6A32D9" stroke-width="{f(pl.r(2.1 * s))}" stroke-linecap="round" />')
        # Spine
        A, B = pl(*p0), pl(*p1)
        R = pl.r(2.6 * s)
        d = tcap_d(A, R, B, R)
        out += solid(doc, "comb", d, (min(A[0], B[0]) - R, min(A[1], B[1]) - R, max(A[0], B[0]) + R, max(A[1], B[1]) + R),
                     "purple", shadow=False, bounce=False)
        return out
    return fn


def pose_haircut(F):
    cx = 64
    F.seg("skin", chain([(cx, 60, 6.4), (cx, 70, 6.8)], sheen=False))
    cape_pal = custom_pal([(0, "#FAF9FF"), (35, "#DCE2F6"), (75, "#B0BCE2"), (100, "#8695C9")], "#9CA8FF", "#6E7CB2")
    F.mat("cape", cape_pal)
    F.seg("cape", blob([(cx - 22, 82), (cx - 12, 70), (cx, 68), (cx + 12, 70), (cx + 22, 82), (cx + 31, 108), (cx + 22, 114), (cx, 116), (cx - 22, 114), (cx - 31, 108)], cast=True, tension=0.8))
    F.place_head(cx, 44, s=0.95, mouth="smile", eyes="open", tilt=-2)
    # Clean silver barber scissors snipping the side of the hair (clear of forehead!) + purple salon comb on left
    F.prop(comb_prop(27, 43, ang=-12, s=1.05), [(20, 26), (36, 60)])
    F.prop(scissors(99, 43, ang=-136, s=1.12), [(78, 24), (114, 58)])


LEVEL_TWO = {"1f9d7": pose_climb, "1f9d6": pose_steam, "1f486": pose_massage, "1f487": pose_haircut, "1f46f": pose_bunny, "1f9d1-200d-1fa70": pose_ballet}
