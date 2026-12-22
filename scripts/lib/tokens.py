"""Hero-face values from tokens/palette.json, shared by the smiley and people generators."""
import json
import os

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
with open(os.path.join(ROOT, "tokens", "palette.json")) as _fh:
    _P = json.load(_fh)


def _stops(rows):
    return [tuple(r) for r in rows]


FACE = {k: _stops(v) for k, v in _P["face"].items() if isinstance(v, list)}
BLUSH = _P["face"]["blush"]
BLUSH_MID = _P["face"]["blushMid"]
BLUSH_END = _P["face"]["blushEnd"]
SHADOW_BROW = _P["ink"]["contactShadowWarm"]
SHADOW_MOUTH = _P["ink"]["contactShadowLower"]
SHADOW_EYE = _P["ink"]["contactShadowEye"]

LENS = _P["eye"]["lens"]
GLOW = _P["eye"]["glow"]
RIM = _P["eye"]["rim"]
HALO_SOFT = _P["eye"]["haloSoft"]
HALO_PEAK = _P["eye"]["haloPeak"]

CAVITY = _stops(_P["mouth"]["cavity"])
TEETH = _stops(_P["mouth"]["teeth"])
TONGUE = _P["mouth"]["tongue"]
TONGUE_EDGE = _P["mouth"]["tongueEdge"]
THROAT = _P["mouth"]["throat"]
LIP_SEAM = _P["mouth"]["lipSeam"]

SPHERE = 'gradientUnits="userSpaceOnUse" cx="52" cy="42" r="84" fx="44" fy="28"'
# Bounding-box units let both glows reach zero at the ellipse edge; user-space ones were cut off mid-fade.
GLOW_BOX = 'cx="50%" cy="50%" r="50%"'
BOUNCE_ELL = 'cx="66" cy="116" rx="46" ry="20"'
CROWN_ELL = 'cx="46" cy="27" rx="30" ry="17" transform="rotate(-24 46 27)"'


def lens(mid=52, low=82):
    return list(zip((0, mid, low, 100), LENS))


def glow(peak=0.46, mid=60, mid_op=0.18):
    return [(0, GLOW[0], peak), (mid, GLOW[1], mid_op), (100, LENS[1], 0)]


def eye_rim():
    return [(0, LENS[0], 0), (76, LENS[0], 0), (100, RIM, 0.36)]


def halo(mid=52, op=0.28, peak=0.62):
    return [(0, HALO_SOFT, 0), (mid, HALO_SOFT, op), (100, HALO_PEAK, peak)]


def tongue(mid=55):
    return list(zip((0, mid, 100), TONGUE))


def blush(peak, mid=54, mid_op=0.22):
    return [(0, BLUSH, peak), (mid, BLUSH_MID, mid_op), (100, BLUSH_END, 0)]
