#!/usr/bin/env python3
"""Before/after review of emoji changes against a git base. Images go to .svg-loop/review/ (gitignored).

usage: python3 scripts/tools/review.py [--base REF] [--dir DIR] COMMAND [args]

  audit NAME [STEM ...]    current art only, numbered sheets of 80 plus small sizes on both themes (default: every untoned stem)
  sheet NAME [STEM ...]    base left, current right, plus 48/24/16px on both themes (default: every changed untoned stem)
  tones NAME STEM ...      People: yellow, 1f3fb, 1f3fd and 1f3ff side by side on both themes
  changed                  stems that differ from the base
  escape [STEM ...]        stems that paint outside their base silhouette (default: every changed stem). No output is clean
  lint                     lint only the changed SVGs, in parallel
  regen [STEM ...]         regenerate stems with all their skin tones, in parallel (default: the whole directory); takes the
                           untoned form of designs that exist only in tones (1f468-200d-1f430-200d-1f468)

DIR is a group directory such as src/regular/05-food-drink. REF defaults to the merge base with main, so in a worktree
the base is the state the branch started from. Needs rsvg-convert and ImageMagick.
"""
import argparse
import os
import re
import shutil
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
OUT = os.path.join(ROOT, ".svg-loop", "review")
TONE = re.compile(r"1f3f[b-f]")
THEMES = (("light", "#FFFFFF"), ("dark", "#1E1F22"))
JOBS = max(2, (os.cpu_count() or 4) // 4)  # several agents share the machine


def git(*args, check=True):
    return subprocess.run(["git", *args], cwd=ROOT, capture_output=True, check=check).stdout


def toneless(stem):
    # the bare swatches 1f3fb-1f3ff are designs of their own
    return "-".join(t for t in stem.split("-") if not TONE.fullmatch(t)) or stem


def is_base(stem):
    return toneless(stem) == stem


def pool(fn, items):
    with ThreadPoolExecutor(JOBS) as ex:
        return list(ex.map(fn, items))


def chunks(items, n):
    return [items[i:i + n] for i in range(0, len(items), n)]


class Group:
    def __init__(self, directory, base):
        self.dir, self.base = directory.rstrip("/"), base
        self.paths = {}
        for sub in (self.dir, self.dir + "/sequences"):
            full = os.path.join(ROOT, sub)
            if os.path.isdir(full):
                self.paths.update({n[:-4]: f"{sub}/{n}" for n in sorted(os.listdir(full)) if n.endswith(".svg")})
        if not self.paths:
            sys.exit(f"no SVGs in {self.dir}")

    def pick(self, stems, default, toned_only=False):
        unknown = [s for s in stems if s not in self.paths and not (toned_only and s in {toneless(p) for p in self.paths})]
        if unknown:
            sys.exit(f"not in {self.dir}: {' '.join(unknown)}")
        return stems or default

    def changed(self):
        names = git("diff", "--name-only", self.base, "--", self.dir).decode().split()
        names += git("ls-files", "--others", "--exclude-standard", "--", self.dir).decode().split()
        stems = {os.path.basename(n)[:-4] for n in names if n.endswith(".svg")}
        return [s for s in self.paths if s in stems]

    def render(self, stem, size, tmp, old=False):
        """PNG path, or None if the stem did not exist at the base."""
        png = os.path.join(tmp, f"{stem}.{'old' if old else 'new'}.{size}.png")
        if old:
            svg = git("show", f"{self.base}:{self.paths[stem]}", check=False)
        else:
            with open(os.path.join(ROOT, self.paths[stem]), "rb") as fh:
                svg = fh.read()
        if not svg:
            return None
        subprocess.run(["rsvg-convert", "-w", str(size), "-h", str(size), "-o", png], input=svg, check=True)
        return png


def montage(cells, cols, size, bg, name, labels=False):
    args = []
    for label, png in cells:
        args += (["-label", label] if labels else []) + [png or "null:"]
    path = os.path.join(OUT, name + ".png")
    subprocess.run(["montage", *args, "-tile", f"{cols}x", "-geometry", f"{size}x{size}+3+3", "-background", bg, path], check=True)
    print(os.path.relpath(path, ROOT))


def small(g, stems, name, tmp):
    for n, part in enumerate(chunks(stems, 80)):
        cells = [(s, p) for s, row in zip(part, pool(lambda s: [g.render(s, z, tmp) for z in (48, 24, 16)], part)) for p in row]
        for theme, bg in THEMES:
            montage(cells, 30, 48, bg, f"{name}-small-{theme}-{n}")


def audit(g, name, stems, tmp):
    for n, part in enumerate(chunks(stems, 80)):
        montage(list(zip(part, pool(lambda s: g.render(s, 170, tmp), part))), 10, 170, "#FFFFFF", f"{name}-{n}", labels=True)
    small(g, stems, name, tmp)


def sheet(g, name, stems, tmp, size):
    cols = max(1, 1900 // (2 * size + 12)) * 2
    for n, part in enumerate(chunks(stems, cols // 2 * max(1, 1800 // (size + 24)))):
        pairs = pool(lambda s: (g.render(s, size, tmp, old=True), g.render(s, size, tmp)), part)
        cells = [c for s, (a, b) in zip(part, pairs) for c in ((s, a), ("new", b))]
        montage(cells, cols, size, "#FFFFFF", f"{name}-{n}", labels=True)
    small(g, stems, name, tmp)


def tones(g, name, stems, tmp):
    cells = []
    for s in stems:
        family = [x for x in g.paths if toneless(x) == s]
        for want in ("", "1f3fb", "1f3fd", "1f3ff"):
            # mixed-tone pairs are skipped: every tone token has to be the wanted one
            hit = next((x for x in family if set(TONE.findall(x)) == ({want} if want else set())), None)
            cells.append((hit or "-", hit and g.render(hit, 220, tmp)))
    for theme, bg in THEMES:
        montage(cells, 8, 220, bg, f"{name}-tones-{theme}")


def escape(g, stems, tmp):
    def one(s):
        old, new = g.render(s, 512, tmp, old=True), g.render(s, 512, tmp)
        if not old:
            return None
        out = subprocess.run(["magick", "(", new, "-alpha", "extract", ")", "(", old, "-alpha", "extract", ")", "-compose", "MinusSrc", "-composite",
                              "-threshold", "12%", "-format", "%[fx:round(mean*w*h)] %@", "info:"], capture_output=True, text=True).stdout.split()
        os.unlink(old)
        os.unlink(new)
        if not out or int(float(out[0])) <= 6:
            return None
        w, h, x, y = (int(v) / 4 for v in re.split(r"[x+]", out[1]))
        return f"{s} escaped_px={out[0]} box x={x} y={y} w={w} h={h}"
    for line in filter(None, pool(one, stems)):
        print(line)


def lint(g, tmp):
    stems = g.changed()

    def one(job):
        k, part = job
        d = os.path.join(tmp, f"lint{k}")
        os.mkdir(d)
        for s in part:
            shutil.copy(os.path.join(ROOT, g.paths[s]), d)
        return subprocess.run(["bun", "run", "scripts/tools/lint-svg.ts", d], cwd=ROOT, capture_output=True, text=True)
    runs = pool(one, enumerate(chunks(stems, 60)))
    for r in runs:
        lines = (r.stdout + r.stderr).splitlines()
        if r.returncode or any("WARN" in ln for ln in lines):
            print("\n".join(lines))
    bad = sum(bool(r.returncode) for r in runs)
    print(f"{len(stems)} changed SVGs linted, {bad} failed runs")
    return bad


def generator(directory, stem):
    """Command that writes one stem. The symbols generator needs pyclipper, which only .venv has."""
    _, kind, group = directory.split("/")
    py = sys.executable
    if kind == "preview":
        return (py, "scripts/preview/gen.py")
    if kind == "extended-preview":
        return (py, "scripts/extended/gen.py", "--preview")
    if kind == "web-only":
        return (py, "scripts/flags/gen.py", "--lane", "web")
    if kind == "extended":
        return (py, "scripts/flags/gen.py", "--lane", "subdiv") if stem.startswith("1f3f4-e00") else (py, "scripts/extended/gen.py")
    if group.startswith("09"):
        return (os.path.join(".venv", "bin", "python"), "scripts/symbols/gen.py")
    domain = {"01": "smileys", "02": "people", "10": "flags"}.get(group[:2], "world")
    return (py, f"scripts/{domain}/gen.py")


def regen(g, stems):
    want = {toneless(s) for s in stems}
    by = {}
    for s in g.paths:
        if toneless(s) in want:
            by.setdefault(generator(g.dir, s), []).append(s)
    failed = 0
    for cmd, todo in by.items():
        runs = pool(lambda part: subprocess.run([*cmd, *part], cwd=ROOT, capture_output=True, text=True), chunks(todo, max(1, min(40, -(-len(todo) // JOBS)))))
        for r in runs:
            if r.returncode:
                failed += 1
                print((r.stdout + r.stderr)[-1500:])
        print(f"{' '.join(cmd[1:])}: {len(todo)} stems")
    return failed


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--base")
    ap.add_argument("--dir", required=True)
    ap.add_argument("--size", type=int, default=300, help="sheet: pixels per glyph")
    ap.add_argument("command", choices=("audit", "sheet", "tones", "changed", "escape", "lint", "regen"))
    ap.add_argument("args", nargs="*")
    a = ap.parse_args()
    g = Group(a.dir, a.base or git("merge-base", "main", "HEAD").decode().strip())
    os.makedirs(OUT, exist_ok=True)
    tmp = tempfile.mkdtemp()
    try:
        if a.command in ("audit", "sheet", "tones"):
            if not a.args:
                sys.exit(f"{a.command} needs a NAME")
            name, stems = a.args[0], a.args[1:]
            for f in os.listdir(OUT):
                if re.fullmatch(re.escape(name) + r"-(small-|tones-)?(light-|dark-)?(\d+|light|dark)\.png", f):
                    os.unlink(os.path.join(OUT, f))
            if a.command == "audit":
                audit(g, name, g.pick(stems, [s for s in g.paths if is_base(s)]), tmp)
            elif a.command == "sheet":
                stems = g.pick(stems, [s for s in g.changed() if is_base(s)])
                if not stems:
                    sys.exit("nothing changed")
                sheet(g, name, stems, tmp, a.size)
            else:
                tones(g, name, g.pick(stems, []), tmp)
        elif a.command == "changed":
            print("\n".join(g.changed()))
        elif a.command == "escape":
            escape(g, g.pick(a.args, g.changed()), tmp)
        elif a.command == "lint":
            return lint(g, tmp)
        else:
            return regen(g, g.pick(a.args, list(g.paths), toned_only=True))
    finally:
        shutil.rmtree(tmp)


if __name__ == "__main__":
    sys.exit(main())
