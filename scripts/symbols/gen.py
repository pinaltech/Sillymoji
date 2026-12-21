"""Sillymoji Symbols generator (group 09, 224 glyphs).

usage: python3 scripts/symbols/gen.py [STEM ...]
Writes src/09-symbols/<stem>.svg and prints 'wrote N svgs'.
"""
import importlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import reg
from symlib import write

MODULES = [
    "groups.signs",
    "groups.arrows",
    "groups.av",
    "groups.misc",
    "groups.text",
    "groups.geo",
    "groups.fix",
]
for _m in MODULES:
    importlib.import_module(_m)


def main(argv):
    stems = argv or list(reg.WORK)
    missing = [s for s in reg.WORK if s not in reg.REG]
    n = 0
    for s in stems:
        if s not in reg.REG:
            continue
        write(reg.make(s))
        n += 1
    if missing and not argv:
        print("MISSING:", " ".join(missing))
    print(f"wrote {n} svgs")


if __name__ == "__main__":
    main(sys.argv[1:])
