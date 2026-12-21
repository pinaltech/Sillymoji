"""Sillymoji World generator (groups 03-08: components, animals, food, travel, activities, objects).

usage: python3 scripts/world/gen.py [STEM ...]          # all (or selected stems)
       python3 scripts/world/gen.py --refit [STEM ...]  # re-measure 4px bleed guard and update fit.json
"""
import importlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, "..", "lib"))

import reg
from objlib import write_to, ROOT
from refit import refit_stems

MODULES = [
    "travel.time", "travel.sky", "travel.build", "travel.places", "travel.ground", "travel.water_air",
    "objects.clothing", "objects.media", "objects.light", "objects.desk", "objects.tools", "objects.home",
    "activities.sport", "activities.event", "activities.game",
    "components",
    "animals.face", "animals.quad", "animals.bird", "animals.sea", "animals.bug", "animals.plant", "animals.fix",
    "fixes",
    "food.fruit", "food.veg", "food.bake", "food.meal", "food.asian", "food.sweet", "food.drink", "food.ware",
]
for _m in MODULES:
    importlib.import_module(_m)


def outdir(stem):
    return reg.group_dir(os.path.join(ROOT, "src", "regular"), stem)


def write(stem, fit=None):
    write_to(reg.make(stem, fit), outdir(stem))
    return os.path.join(outdir(stem), stem + ".svg")


def main(argv):
    if argv and argv[0] == "--refit":
        only = argv[1:] or None
        stems = [s for s in reg.REG if not only or s in only]
        refit_stems(stems, write, os.path.join(HERE, "fit.json"), preserve_existing=bool(only))
        return
    stems = argv or list(reg.WORK)
    n = 0
    for s in stems:
        if s in reg.REG:
            write(s)
            n += 1
    miss = [s for s in reg.WORK if s not in reg.REG]
    if miss and not argv:
        print(f"MISSING {len(miss)}", " ".join(miss))
    print(f"wrote {n} svgs")


if __name__ == "__main__":
    main(sys.argv[1:])
