"""Sillymoji Extended set generator (Spec 27.2 / 27.3) -> extended/<group>/ and extended-preview/<group>/

usage: python3 scripts/extended/gen.py [STEM ...]              regenerate extended/
       python3 scripts/extended/gen.py --preview [STEM ...]    regenerate extended-preview/
       python3 scripts/extended/gen.py [--preview] --refit     re-measure 4px bleed guard and write fit.json
"""
import importlib
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, "..", "lib"))

WAVES = [
    "waves.wave1_games",
    "waves.wave2_board_astro",
    "waves.wave3_retro_xiangqi",
    "waves.wave4_tarot_arcade",
    "waves.wave5_pictographs",
    "waves.wave6_dominoes_chess",
    "waves.wave7_badges_scripts",
    "waves.wave8_braille_signwriting",
    "waves.wave9_block_fill",
    "waves.wave10_block_fill2",
    "waves.wave11_legacy_drawn",
    "waves.wave12_leibniz",
    "waves.wave13_tiles_phaistos",
    "waves.wave14_hands",
    "waves.wave15_flowers",
    "waves.wave16_objects",
    "waves.wave17_cats",
    "waves.wave18_currency_scripts",
]
for _w in WAVES:
    importlib.import_module(_w)

import reg  # noqa: E402
from objlib import write_to, ROOT  # noqa: E402
from refit import refit_stems  # noqa: E402

FITP = os.path.join(HERE, "fit.json")


def stems(preview):
    wl = "worklist-preview.txt" if preview else "worklist.txt"
    return [l.split("\t")[0] for l in open(os.path.join(HERE, wl)) if l.strip()]


def outdir(stem, preview):
    return reg.group_dir(os.path.join(ROOT, "src", "extended-preview" if preview else "extended"), stem)


def write(stem, preview, fit=None):
    os.makedirs(outdir(stem, preview), exist_ok=True)
    write_to(reg.make(stem, fit), outdir(stem, preview))
    return os.path.join(outdir(stem, preview), stem + ".svg")


def main(argv):
    preview = "--preview" in argv
    argv = [a for a in argv if a != "--preview"]
    if argv and argv[0] == "--refit":
        ss = [s for s in stems(preview) if s in reg.REG]
        refit_stems(ss, lambda s, fit: write(s, preview, fit), FITP, preserve_existing=True)
        return
    fits = json.load(open(FITP)) if os.path.exists(FITP) else {}
    reg.FIT.clear()
    reg.FIT.update(fits)
    allowed = set(stems(preview))
    n = 0
    for s in (argv or stems(preview)):
        if s in reg.REG and s in allowed:
            write(s, preview)
            n += 1
    print(f"wrote {n} svgs")


if __name__ == "__main__":
    main(sys.argv[1:])
