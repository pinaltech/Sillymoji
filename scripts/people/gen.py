"""Unified People & Body generator (group 02, 2,430 glyphs).

usage: python3 scripts/people/gen.py                   # all (lane A + lane B)
       python3 scripts/people/gen.py --lane A|B ...    # single lane (extra args forwarded)
       python3 scripts/people/gen.py 1f44d 1f469       # selected stems (auto-routed by lane)
"""
import os
import subprocess
import sys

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
        else:
            sys.exit(f"unknown lane: {argv[1]} (expected A or B)")
        return

    if not argv:
        run("gen_lane_A.py")
        run("gen_lane_B.py")
        return

    lane_a = load_stems("lane_A.txt")
    lane_b = load_stems("lane_B.txt")
    stems_a = [s for s in argv if s in lane_a]
    stems_b = [s for s in argv if s in lane_b]
    unknown = [s for s in argv if s not in lane_a and s not in lane_b]
    if unknown:
        sys.exit(f"unknown people stem(s): {' '.join(unknown)}")
    if stems_a:
        run("gen_lane_A.py", stems_a)
    if stems_b:
        run("gen_lane_B.py", ["--only", *stems_b])


if __name__ == "__main__":
    main(sys.argv[1:])
