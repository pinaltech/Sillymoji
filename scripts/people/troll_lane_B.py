"""Troll (1f9cc): a stout full-body creature on the hand/limb engine, one material per slot."""
from hands import Group, Pose, chain, blob, ell, ext, melt, smooth
from kit_lane_B import palette, f, cr_d, INK, SkinShape, poly_d, rrect_pts, solid
from rig_lane_B import ramp_pal

SKIN_T = palette([(0, "#D3F77E"), (32, "#74D966"), (58, "#3DB96C"), (82, "#1C8F6E"), (100, "#0F6468")],
                 "#5CEAD4", "#0D5A5C", "#123F4A", "#0F6468", "#D3F77E", "#E9FFB4")
HAIR_T = palette([(0, "#80627C"), (36, "#583754"), (62, "#43283D"), (84, "#2B1627"), (100, "#1E0E1C")],
                 "#7A4E94", "#2B1627", "#1E0E1C", "#2B1627", "#B79AB3", "#C9A8C4")
TONES = (SKIN_T, ramp_pal("brown"), HAIR_T)


CLUB = [(101, 92, 3.8), (104, 72, 4.8), (109, 48, 8.2), (111, 38, 9.2)]


def pose_troll():
    club = Group([chain(smooth(CLUB), cast=True)], slot=1, tag="club", shadow=False)
    legs = [chain([(sx * 13 + 58, 98, 9.5), (sx * 14 + 58, 112, 8.2)]) for sx in (-1, 1)]
    feet, toes = [], []
    for sx in (-1, 1):
        feet.append(blob([(58 + sx * x, y) for x, y in ((6, 112), (14, 107), (24, 111), (28, 118), (22, 122), (10, 122), (5, 118))], cast=True))
        toes += [ell(58 + sx * x, 119.4, r, r, cast=True) for x, r in ((12.5, 3.2), (19, 3.4), (25.4, 3.7))]
    torso = blob([(58, 54), (40, 59), (31, 76), (31, 92), (42, 104), (58, 107), (74, 104), (85, 92), (85, 76), (76, 59)])
    body = Group(legs + feet + toes + [torso], tag="body", shadow=False, share="body")
    skirt = blob([(30, 85), (44, 88.5), (58, 89.5), (72, 88.5), (86, 85), (88, 97), (84, 108), (77, 103.5), (70, 111), (62, 105), (54, 111.5),
                  (46, 105), (38, 110), (31, 104), (28, 96)], tension=0.8)
    strap = chain([(41, 63, 4.4), (81, 88, 4.6)])
    belt = chain(smooth([(31, 85.5, 3.2), (58, 90, 3.4), (85, 85.5, 3.2)]), cast=True)
    strap.tube = belt.tube = False
    leather = Group([strap, skirt, belt], slot=1, tag="tunic", shadow_k=0.8)

    # long heavy arms: shoulder roots melt into the torso, only the tunic catches their shadow
    left = melt(smooth([(39, 67, 9.0), (25, 79, 8.4), (22, 95, 7.4)]), split=0.4)
    fingers = [chain([(x0, 99, 3.6), (x1, 111 - d, 3.3)], cast=True) for x0, x1, d in ((17.5, 15.5, 2), (23, 22.5, 0), (28.5, 29, 2))]
    lhand = fingers + [ell(23, 100, 8.4, 7.6), chain(smooth([(28, 97, 3.6), (33, 102, 3.4), (33, 107, 3.1)]), cast=True)]
    right = melt(smooth([(77, 67, 9.0), (90, 81, 8.4), (102, 77, 7.2)]), split=0.4)
    grip = [ell(101, 76, 7.6, 9.0)] + [chain([(100, y, 3.8), (109.5 - abs(y - 76) * 0.12, y - 1.2, 3.6)], cast=True) for y in (82.5, 76, 69.5)]
    arms = Group(left + lhand + right + grip, tag="arms", share="body", shadow_on=("tunic", "club"), shadow_k=0.9)

    def ear(sx):
        return blob([(58 + sx * x, y) for x, y in ((14, 33), (26, 27), (39, 25.5), (43.5, 28), (39, 37), (29, 45.5), (14, 49))], tension=0.9)
    head = blob([(58, 17), (45, 21), (37.5, 33), (36, 47), (42, 58.5), (58, 63), (74, 58.5), (80, 47), (78.5, 33), (71, 21)])
    ears = Group([ear(-1), ear(1)], tag="ears", share="head", shadow_on=("body", "arms"))
    face = Group([head], tag="head", share="head", shadow_on=("body", "tunic", "arms", "ears"))
    # rounded shaggy tufts, all different, falling into an uneven fringe
    hair = Group([blob([(36.5, 38), (31, 27), (38, 25.5), (35.5, 13.5), (46, 15), (50, 4.5), (58, 11), (68, 3.5), (71, 13.5), (82.5, 11.5),
                        (79, 24.5), (85.5, 27), (79.5, 38), (74, 28.5), (67, 32), (60, 26.5), (52, 31.5), (44, 28)], tension=0.85)],
                 slot=2, tag="hair", shadow_on=("head", "ears"), shadow_k=0.8)
    nose = Group([ell(58, 45.6, 8.2, 6.2)], tag="nose", shadow_k=0.8, bounce_k=0.3)
    return Pose([club, body, leather, arms, ears, face, hair, nose], over=troll_face, box=(9, 9, 119, 119))


def troll_face(d, pl, tones):
    o = []
    eye = d.lin("eye-simple", 'x1="50%" y1="0%" x2="50%" y2="100%"', [(0, "#2D1324"), (100, "#451F38")])
    tusk = d.lin("tusk", 'x1="40%" y1="0%" x2="60%" y2="100%"', [(0, "#FFFFFF"), (60, "#FFF3D6"), (100, "#D9B98F")])
    path = lambda pts, closed=True: cr_d([pl(*p) for p in pts], closed)
    for sx in (-1, 1):
        inner = [(58 + sx * x, y) for x, y in ((24, 34), (32, 30.5), (38.5, 29.5), (34.5, 36), (25, 42))]
        o.append(f'<path d="{path(inner)}" fill="#0F6468" fill-opacity="0.45" filter="{d.filt(0.6)}" />')
        c = pl(58 + sx * 9.6, 38.4)
        o.append(f'<ellipse cx="{f(c[0])}" cy="{f(c[1])}" rx="{f(pl.r(2.7))}" ry="{f(pl.r(3.3))}" fill="{eye}" />')
        brow = [(58 + sx * 5.2, 34.4), (58 + sx * 10, 32.2), (58 + sx * 15, 32.0)]
        o.append(f'<path d="{path(brow, False)}" fill="none" stroke="#2B1627" stroke-width="{f(pl.r(2.6))}" stroke-linecap="round" />')
    # wood grain runs down the club from its top edge and stops above the grip
    wood = d.mask("club-wood", SkinShape([chain(smooth(CLUB))], pl).all_els("#FFFFFF"))
    grain = "".join(f'<path d="{path(g, False)}" />' for g in ([(107, 26), (106.5, 42), (103.5, 58)], [(114, 26), (112.5, 36), (111, 45)]))
    o.append(f'<g mask="{wood}" fill="none" stroke="#54222D" stroke-opacity="0.45" stroke-width="{f(pl.r(1.5))}" stroke-linecap="round">{grain}</g>')
    hole = poly_d(rrect_pts(pl, 55.2, 88.8, 60.8, 92.6, 0.8), close=True)
    box = rrect_pts(pl, 52.5, 86.4, 63.5, 95, 2)
    xs, ys = [p[0] for p in box], [p[1] for p in box]
    o += solid(d, "buckle", poly_d(box, close=True), (min(xs), min(ys), max(xs), max(ys)), "gold", shadow=False)
    o.append(f'<path d="{hole}" fill="#854434" />')
    mouth = path([(44, 53), (51, 55.6), (58, 56.3), (65, 55.6), (72, 53)], False)
    o.append(f'<path d="{mouth}" fill="none" stroke="{INK}" stroke-width="{f(pl.r(2.6))}" stroke-linecap="round" />')
    for sx in (-1, 1):
        t = [(58 + sx * x, y) for x, y in ((14.4, 55.4), (14.0, 49.5), (12.2, 46.4), (9.8, 49.8), (8.8, 56.6), (11.6, 57.6))]
        o.append(f'<path d="{path(t)}" fill="{tusk}" />')
    return o
