"""Unified Flags generator (group 10, extended subdivision flags and web-only flags).

usage: python3 scripts/flags/gen.py                      # all RGI flags (core + lane A + lane B + fix)
       python3 scripts/flags/gen.py --lane core|A|B|fix|subdiv|web [args...]
       python3 scripts/flags/gen.py 1f1ef-1f1f5 ...      # selected RGI stems (auto-routed by lane)
"""
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
FIX_STEMS = {
    "1f1f2-1f1fd": "mexico",
    "1f1f9-1f1f2": "turkmenistan",
    "1f3f4-e0067-e0062-e0077-e006c-e0073-e007f": "wales",
}


def load_stems(name):
    with open(os.path.join(HERE, name)) as fh:
        return {line.split("\t")[0] for line in fh if line.strip()}


def run(script, args=(), env=None):
    merged = {**os.environ, **(env or {})}
    subprocess.run([sys.executable, os.path.join(HERE, script), *args], env=merged, check=True)


def main(argv):
    if len(argv) >= 2 and argv[0] == "--lane":
        lane, rest = argv[1].lower(), argv[2:]
        if lane == "a":
            run("gen_lane_A.py", rest)
        elif lane == "b":
            run("gen_lane_B.py", env={"ONLY": ",".join(rest)} if rest else None)
        elif lane == "core":
            run("gen_core.py", rest)
        elif lane == "fix":
            run("gen_fix.py", rest)
        elif lane == "subdiv":
            run("gen_subdiv.py", rest)
        elif lane == "web":
            run("gen_web_only.py", rest)
        else:
            sys.exit(f"unknown lane: {argv[1]} (expected core, A, B, fix, subdiv, or web)")
        return

    if not argv:
        run("gen_core.py")
        run("gen_lane_A.py")
        run("gen_lane_B.py")
        run("gen_fix.py")
        return

    lane_a = load_stems("lane_A.txt")
    lane_b = load_stems("lane_B.txt")
    stems_a = [s for s in argv if s in lane_a]
    stems_b = [s for s in argv if s in lane_b]
    lane_c = load_stems("lane_core.txt")
    stems_c = [s for s in argv if s in lane_c]
    fixes = [FIX_STEMS[s] for s in argv if s in FIX_STEMS]
    unknown = [s for s in argv if s not in lane_a and s not in lane_b and s not in lane_c and s not in FIX_STEMS]
    if unknown:
        sys.exit(f"unknown flag stem(s): {' '.join(unknown)}")
    if stems_c:
        run("gen_core.py", stems_c)
    if stems_a:
        run("gen_lane_A.py", stems_a)
    if stems_b:
        run("gen_lane_B.py", env={"ONLY": ",".join(stems_b)})
    if fixes:
        run("gen_fix.py", fixes)


if __name__ == "__main__":
    main(sys.argv[1:])
