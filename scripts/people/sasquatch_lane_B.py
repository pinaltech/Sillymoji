"""Hairy creature (1fac8): a sasquatch on the hand/limb engine. An ape-like body under shaggy fur, never a person in a costume."""
import math

from hands import Group, Pose, blob, chain, ell, ext, smooth
from kit_lane_B import INK, cr_d, f, palette

FUR = palette([(0, "#C98A5A"), (30, "#96583A"), (58, "#6E3B30"), (82, "#4E2629"), (100, "#371A22")],
              "#A85A50", "#2B1220", "#1E0E1C", "#4E2629", "#D9A075", "#E0A878")
HIDE = palette([(0, "#F0C79C"), (32, "#CC9168"), (60, "#A76B50"), (84, "#7E4A42"), (100, "#5F3436")],
               "#C77A6A", "#371A22", "#2B1220", "#7E4A42", "#F0C79C", "#F6D6B0")
TONES = (FUR, HIDE)


def shag(pts, amp=3.0, step=6.0):
    """Turns a closed contour into matted fur: uneven locks that leave the edge and hang downward, long ones low on the body."""
    n = len(pts)
    dense = []
    for i in range(n):
        p0, p1, p2, p3 = pts[i - 1], pts[i], pts[(i + 1) % n], pts[(i + 2) % n]
        for k in range(12):
            t = k / 12
            dense.append(tuple(0.5 * (2 * p1[j] + (p2[j] - p0[j]) * t + (2 * p0[j] - 5 * p1[j] + 4 * p2[j] - p3[j]) * t * t
                                      + (3 * p1[j] - p0[j] - 3 * p2[j] + p3[j]) * t ** 3) for j in (0, 1)))
    area = sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(dense, dense[1:] + dense[:1]))
    total = sum(math.dist(a, b) for a, b in zip(dense, dense[1:] + dense[:1]))
    m = max(8, round(total / step))
    marks, acc, j = [], 0.0, 0
    for a, b in zip(dense, dense[1:] + dense[:1]):
        L = math.dist(a, b)
        while j < m and acc + L >= total * j / m:
            t = (total * j / m - acc) / (L or 1)
            nx, ny = (b[1] - a[1]) / (L or 1), -(b[0] - a[0]) / (L or 1)
            s = 1 if area > 0 else -1
            marks.append((a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t, nx * s, ny * s))
            j += 1
        acc += L
    jit = (0.9, 1.25, 0.7, 1.05, 1.4, 0.8, 1.15)
    out = []
    for i, (x, y, nx, ny) in enumerate(marks):
        k = amp * jit[i % 7] * (0.75 + 0.35 * max(0.0, ny))
        out.append((x - nx * amp * 0.25, y - ny * amp * 0.25))
        x2, y2, _, _ = marks[(i + 1) % len(marks)]
        # the tip leans down the body: past the middle on the way down, before it on the way up
        lean = 0.5 + 0.32 * (1 if y2 > y else -1) * min(1.0, abs(y2 - y) / step)
        out.append((x + (x2 - x) * lean + nx * k, y + (y2 - y) * lean + ny * k + amp * 0.35))
    return out


def fur(pts, amp=3.0, step=6.0, **kw):
    return blob(shag(pts, amp, step), tension=0.62, **kw)


def pose_sasquatch():
    legs = [fur([(64 + s * x, y) for x, y in ((3, 88), (24, 86), (26, 102), (23, 115), (9, 115), (5, 102))], 2.4, 6.0, cast=True) for s in (-1, 1)]
    feet = []
    for s in (-1, 1):
        feet.append(blob([(64 + s * x, y) for x, y in ((5, 114), (14, 110), (25, 112), (30, 118), (24, 122.5), (11, 122.5), (4, 119))], cast=True))
        feet += [ell(64 + s * x, 119.8, r, r, cast=True) for x, r in ((9, 3.7), (15.5, 3.4), (21.3, 3.2), (26.6, 2.9))]
    torso = fur([(64, 34), (46, 37), (34, 46), (31, 62), (32, 80), (38, 95), (52, 101), (64, 102), (76, 101), (90, 95), (96, 80), (97, 62), (94, 46), (82, 37)], 3.0, 7.0)

    def arm(s):
        X = lambda pts: [(64 + s * x, y) for x, y in pts]
        hand = [ext(chain([(*X([(x0, 91)])[0], 3.7), (*X([(x1, 104 - q)])[0], 3.4)], cast=True)) for x0, x1, q in ((37, 35.5, 2), (42.5, 42, 0), (48, 48, 2.5))]
        hand += [ext(chain(smooth([(*X([(34, 88)])[0], 3.7), (*X([(29.5, 94)])[0], 3.4), (*X([(31, 100)])[0], 3.0)]), cast=True)),
                 blob(X([(33, 84), (50, 84), (52, 93), (47, 98), (37, 98), (32, 92)]), name="palm")]
        limb = fur(X([(24, 42), (36, 41), (47, 51), (52, 66), (54, 82), (51, 91), (36, 92), (34, 82), (35, 70), (28, 58)]), 2.8, 6.2)
        return Group(hand, slot=1, tag="hand", shadow_on=("body", "legs")), Group([limb], tag="arm", share="body", shadow_on=("body", "hand"), shadow_k=0.95)
    lh, la = arm(-1)
    rh, ra = arm(1)
    # low conical skull set straight into the shoulders: no neck, no hairstyle
    head = fur([(64, 7), (52, 12), (44, 24), (41, 40), (45, 54), (55, 62), (64, 64), (73, 62), (83, 54), (87, 40), (84, 24), (76, 12)], 2.6, 6.4)
    face = blob([(64, 28.5), (57, 25), (49.5, 28), (48.5, 36), (52, 42), (51, 50), (56, 57), (64, 59), (72, 57), (77, 50), (76, 42), (79.5, 36), (78.5, 28), (71, 25)])
    muzzle = blob([(64, 40.5), (56, 43), (52.5, 49), (55, 55.5), (64, 58), (73, 55.5), (75.5, 49), (72, 43)])
    return Pose([Group(legs, tag="legs", shadow=False), Group(feet, slot=1, tag="feet", shadow_on=("legs",)), Group([torso], tag="body", share="body"),
                 lh, la, rh, ra, Group([head], tag="head", shadow_on=("body", "arm"), shadow_k=1.2),
                 Group([face], slot=1, tag="face", shadow_k=0.6), Group([muzzle], slot=1, tag="muzzle", shadow_on=("face",), shadow_k=0.7, bounce_k=0.4)],
                over=details, box=(9, 9, 119, 120))


def details(d, pl, tones):
    P = lambda pts: [pl(*p) for p in pts]
    w = lambda v: f(pl.r(v))
    eye = d.lin("eye-simple", 'x1="50%" y1="0%" x2="50%" y2="100%"', [(0, "#2D1324"), (100, "#451F38")])
    o, locks = [], []
    for x, y, k in ((55, 74, 1), (68, 71, -1), (62, 84, 1), (77, 82, -1), (46, 86, 1), (70, 94, -1), (54, 95, 1), (19, 60, 1), (22, 74, -1), (107, 58, -1), (110, 73, 1)):
        locks.append(f'<path d="{cr_d(P([(x - 3.6, y - 3), (x + k * 0.8, y + 2.6), (x + 3.6, y - 2)]), False)}" />')
    o.append(f'<g fill="none" stroke="#371A22" stroke-opacity="0.5" stroke-width="{w(1.7)}" stroke-linecap="round" stroke-linejoin="round">{"".join(locks)}</g>')
    lit = [f'<path d="{cr_d(P(q), False)}" />' for q in (((53, 17), (57, 13), (62, 11.5)), ((49, 25), (50.5, 20.5), (53, 17.5)), ((21, 55), (24, 50), (29, 47)))]
    o.append(f'<g fill="none" stroke="#E0A878" stroke-opacity="0.55" stroke-width="{w(2.2)}" stroke-linecap="round" filter="{d.filt(0.8)}">{"".join(lit)}</g>')
    # heavy brow ridge, small deep-set eyes, broad flat nose
    ridge = cr_d(P([(49.5, 30.5), (56, 28), (64, 31.5), (72, 28), (78.5, 30.5), (77, 34.5), (71, 33), (64, 36), (57, 33), (51, 34.5)]), True, 0.9)
    o.append(f'<path d="{ridge}" transform="translate(0 1.6)" fill="#371A22" fill-opacity="0.35" filter="{d.filt(1.0)}" /><path d="{ridge}" fill="#6E3B30" />')
    for s in (-1, 1):
        c = pl(64 + s * 7.2, 37.6)
        o.append(f'<ellipse cx="{f(c[0])}" cy="{f(c[1])}" rx="{w(2.5)}" ry="{w(2.9)}" fill="{eye}" />')
    nose = cr_d(P([(64, 41), (59.5, 43), (57.5, 46.6), (60.5, 48.4), (64, 47.6), (67.5, 48.4), (70.5, 46.6), (68.5, 43)]), True)
    o.append(f'<path d="{nose}" fill="#5F3436" />')
    o += [f'<ellipse cx="{f(pl(64 + s * 3.2, 0)[0])}" cy="{f(pl(0, 46.4)[1])}" rx="{w(1.3)}" ry="{w(1.0)}" fill="#2D1324" />' for s in (-1, 1)]
    o.append(f'<path d="{cr_d(P([(57.5, 52), (61, 53.8), (67, 53.8), (70.5, 52)]), False)}" fill="none" stroke="{INK}" stroke-width="{w(2.2)}" stroke-linecap="round" />')
    return o
