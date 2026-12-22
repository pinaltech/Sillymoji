"""Unified Smileys & Emotion generator (group 01, 172 glyphs).

usage: python3 scripts/smileys/gen.py                    # all (anchors + lane A + lane B + 1f923)
       python3 scripts/smileys/gen.py --lane anchors|A|B|1f923   # single lane (extra args forwarded)
       python3 scripts/smileys/gen.py 1f600 1f62d 1f923  # selected stems (auto-routed by lane)
"""
import os
import subprocess
import sys

from gen_anchors import REG as ANCHORS

HERE = os.path.dirname(os.path.abspath(__file__))


def load_stems(name):
    with open(os.path.join(HERE, name)) as fh:
        return {line.split("\t")[0] for line in fh if line.strip()}


def run(script, args=()):
    subprocess.run([sys.executable, os.path.join(HERE, script), *args], check=True)


def main(argv):
    if len(argv) >= 2 and argv[0] == "--lane":
        lane, rest = argv[1].upper(), argv[2:]
        if lane == "A":
            run("gen_lane_A.py", rest)
        elif lane == "B":
            run("gen_lane_B.py", rest)
        elif lane == "ANCHORS":
            run("gen_anchors.py", rest)
        elif lane == "1F923":
            run("gen_1f923.py")
        else:
            sys.exit(f"unknown lane: {argv[1]} (expected anchors, A, B, or 1f923)")
        return

    if not argv:
        run("gen_anchors.py")
        run("gen_lane_A.py")
        run("gen_lane_B.py")
        run("gen_1f923.py")
        return

    lane_a = load_stems("lane_A.txt")
    lane_b = load_stems("lane_B.txt")
    stems_a = [s for s in argv if s in lane_a]
    stems_b = [s for s in argv if s in lane_b]
    stems_anchor = [s for s in argv if s in ANCHORS]
    want_1f923 = "1f923" in argv
    unknown = [s for s in argv if s not in lane_a and s not in lane_b and s not in ANCHORS and s != "1f923"]
    if unknown:
        sys.exit(f"unknown smiley stem(s): {' '.join(unknown)}")
    if stems_anchor:
        run("gen_anchors.py", stems_anchor)
    if stems_a:
        run("gen_lane_A.py", stems_a)
    if stems_b:
        run("gen_lane_B.py", stems_b)
    if want_1f923:
        run("gen_1f923.py")


if __name__ == "__main__":
    main(sys.argv[1:])
