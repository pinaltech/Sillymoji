"""Sillymoji Emoji 19.0 (UTC #189, L2/26-237) generator -> preview/

usage: python3 scripts/preview/gen.py [STEM ...]
       python3 scripts/preview/gen.py --refit
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, "..", "lib"))
sys.path.insert(0, os.path.join(HERE, "..", "people"))

import glyphs  # noqa: E402,F401
import reg  # noqa: E402
from objlib import write_to, ROOT  # noqa: E402
from refit import refit_stems  # noqa: E402
import hands as _H  # noqa: E402,F401
import bodyparts_lane_B as B  # noqa: E402
from kit_lane_B import Doc, layer  # noqa: E402

OUT = os.path.join(ROOT, "src", "preview")
FITP = os.path.join(HERE, "fit.json")
EYES = "1f440-200d-27a1"
STEMS = [l.split("\t")[0] for l in open(os.path.join(HERE, "worklist.txt")) if l.strip()]


def outdir(stem):
    return reg.group_dir(OUT, stem)


def eyes_right():
    name = reg.WORK[EYES]["name"]
    title = f"{name.title()} ({reg.cp_label(EYES)}) — Sillymoji v0.1.0"
    d = Doc(
        EYES,
        title,
        "Lineless Sillymoji eyes looking right emoji (RGI directional ZWJ sequence 1F440 200D 27A1): a pair of white eyeballs "
        "with a periwinkle hem and glossy dark plum lenses turned to the right, lit from the upper left at 315 degrees with unmirrored "
        "catchlights and a warm amber glow at the bottom of each lens, no outlines.",
    )
    d.add(layer("layer-body-part", *(B.eye_ball(d, 38, 62, 21, 30, (6, 4), "l") + B.eye_ball(d, 90, 62, 21, 30, (6, 4), "r"))))
    return d


def write(stem, fit=None):
    os.makedirs(outdir(stem), exist_ok=True)
    if stem == EYES:
        eyes_right().write(outdir(stem))
    else:
        write_to(reg.make(stem, fit), outdir(stem))
    return os.path.join(outdir(stem), stem + ".svg")


def main(argv):
    if argv and argv[0] == "--refit":
        refit_stems([s for s in STEMS if s != EYES], write, FITP, preserve_existing=False)
        return
    fits = json.load(open(FITP)) if os.path.exists(FITP) else {}
    reg.FIT.clear()
    reg.FIT.update(fits)
    stems = argv or STEMS
    n = 0
    for s in stems:
        if s in STEMS:
            write(s)
            n += 1
    print(f"wrote {n} svgs")


if __name__ == "__main__":
    main(sys.argv[1:])
