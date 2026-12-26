"""Cached, parallel font compiler (Spec 29).

Reads a JSON job list on stdin: [{"format": "glyf_colr_1" | "sbix" | "cbdt", "out": path, "files": [svg, ...], "uvs": [dir, ...], "pack": bool}, ...]
and drives nanoemoji as a library: the ninja front end starts 2-3 Python processes per glyph, computes a parts file `write_font` never
uses, and shares nothing between fonts. Per-glyph results live in .build/cache keyed on SVG content + toolchain, so only edited glyphs
are recompiled, and a font whose inputs are unchanged is skipped.
"""
import hashlib, json, multiprocessing as mp, os, pickle, shutil, subprocess, sys, tempfile, threading, time, zlib
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor
from importlib.metadata import version
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from glyphs import CACHE, STRIKES, cached, font_config, init_worker, run_task

KEEP_DAYS = 14
FONT_MEMORY = 6 << 30  # the extended font peaks near 5 GiB while nanoemoji writes it
RELEASE = json.loads((HERE.parents[1] / "package.json").read_text())["version"]


def font_version():
    """OpenType only has major.minor with three decimals, so 0.1.0 becomes 0.100 and 0.1.2 becomes 0.102."""
    major, minor, patch = map(int, RELEASE.split("."))
    if minor > 9 or patch > 99:
        raise SystemExit(f"package.json version {RELEASE} does not fit the font revision (minor <= 9, patch <= 99)")
    return {"version_major": major, "version_minor": minor * 100 + patch}


def digest(*parts):
    h = hashlib.sha256()
    for p in parts:
        b = p if isinstance(p, bytes) else str(p).encode()
        h.update(b"%d:" % len(b))
        h.update(b)
    return h.hexdigest()


def toolchain(*packages):
    return [f"{p}={version(p)}" for p in packages]


def sources(*names):
    return [(HERE / n).read_bytes() for n in names]


COLR_TOOLS = digest(*sources("glyphs.py", "fast_picosvg.py", "prep_colr.py", "blur.py"), *toolchain("nanoemoji", "picosvg", "skia-pathops", "fonttools", "lxml", "numpy"))
# bump the tag when compile_png changes its output; hashing the file would throw away minutes of zopfli work on every edit
PNG_TOOLS = digest("png2", *toolchain("nanoemoji", "resvg-cli", "pngquant-cli", "zopfli"))
FONT_TOOLS = digest(*sources("build.py", "glyphs.py", "fast_colr.py", "fast_picosvg.py", "uvs.py", "emoji-variation-sequences.txt"),
                    *toolchain("nanoemoji", "picosvg", "fonttools", "ufo2ft", "ufoLib2"))


def prune():
    limit = time.time() - KEEP_DAYS * 86400
    for path in CACHE.glob("*/*"):
        if path.stat().st_mtime < limit:
            path.unlink()


class Compiled:
    """Stands in for the picosvg document that nanoemoji expects on an InputGlyph."""

    def __init__(self, box, layers):
        self.box, self.layers = box, layers

    def view_box(self):
        return self.box


def assemble(job, keys):
    from absl import logging
    from nanoemoji import codepoints, features, write_font
    from nanoemoji.glyph import glyph_name
    from nanoemoji.png import PNG
    import fast_colr, fast_picosvg
    logging.set_verbosity(logging.ERROR)
    fast_picosvg.install()
    fmt, out = job["format"], Path(job["out"])
    # nanoemoji reads the code points from these names and orders bitmap glyphs by strike
    names = [f"{stem}.svg" for stem in keys] if fmt == "glyf_colr_1" else [f"{stem}.{size}.png" for size in set(STRIKES[fmt]) for stem in keys]
    outlines, inputs = {}, []
    for name in names:
        stem, *size = name.split(".")[:-1]
        data = cached(keys[stem][int(size[0]) if size else 0]).read_bytes()
        svg = png = None
        if size:
            png = PNG(data)
        else:
            box, layers, paths = pickle.loads(zlib.decompress(data))
            svg = Compiled(box, layers)
            for src, outline in paths.items():
                if outlines.setdefault(src, outline)[0] != outline[0]:
                    raise ValueError(f"{name}: viewBox differs from the other glyphs")
        cps = codepoints.from_filename(name)
        inputs.append(write_font.InputGlyph(name, name, cps, glyph_name(cps), svg, png))
    if fmt == "glyf_colr_1":
        if job.get("pack"):
            fast_colr.pack(inputs, outlines)
        fast_colr.install(outlines, job.get("pack", False))
    with tempfile.TemporaryDirectory() as tmp:
        fea = Path(tmp, "features.fea")
        fea.write_text(features.generate_fea(sorted({g.codepoints for g in inputs if len(g.codepoints) > 1})))
        _, font = write_font._generate_color_font(font_config(fmt, output_file=out.name, fea_file=str(fea), **font_version()), inputs)
        built = Path(tmp, "font.ttf")
        font.save(built)
        if job.get("uvs"):
            bound = Path(tmp, "uvs.ttf")
            subprocess.run([sys.executable, HERE / "uvs.py", built, bound, *job["uvs"]], check=True)
            built = bound
        out.parent.mkdir(parents=True, exist_ok=True)
        shutil.move(built, out)


def main():
    start = time.time()
    jobs = json.load(sys.stdin)
    tasks, todo, shas = {}, [], {}
    for job in jobs:
        sizes = STRIKES.get(job["format"], (0,))
        keys = {}
        # a later file wins when two sets share a stem
        by_stem = {"emoji_u" + Path(f).stem.replace("-", "_"): f for f in job["files"]}
        for stem, f in sorted(by_stem.items(), key=lambda kv: kv[0] + ".svg"):
            if f not in shas:
                shas[f] = hashlib.sha256(Path(f).read_bytes()).hexdigest()
            keys[stem] = {s: digest(PNG_TOOLS if s else COLR_TOOLS, shas[f], s) for s in sizes}
        # uvs.py binds by the stems present in its directories
        uvs = sorted(p.name for d in job.get("uvs", []) for p in Path(d).rglob("*.svg"))
        stamp = CACHE / "fonts" / Path(job["out"]).name
        key = digest(FONT_TOOLS, RELEASE, job["format"], job.get("pack", False), json.dumps(keys), json.dumps(uvs), os.environ.get("SOURCE_DATE_EPOCH", ""))
        out = Path(job["out"])
        if out.exists() and stamp.exists() and stamp.read_text() == f"{key} {digest(out.read_bytes())}":
            print(f"font: {out} (unchanged)")
            continue
        todo.append((job, keys, stamp, key))
        for stem, ks in keys.items():
            for size, k in ks.items():
                if cached(k).exists():
                    os.utime(cached(k))
                else:
                    tasks[k] = (by_stem[stem], shas[by_stem[stem]], k, size)
    if not todo:
        return
    CACHE.joinpath("fonts").mkdir(parents=True, exist_ok=True)
    print(f"{len(tasks)} glyph renditions to compile, {len({k for _, ks, _, _ in todo for v in ks.values() for k in v.values()}) - len(tasks)} cached", flush=True)
    workers = min(os.cpu_count() or 1, max(1, len(tasks)))
    slots = threading.Semaphore(max(1, os.sysconf("SC_PHYS_PAGES") * os.sysconf("SC_PAGE_SIZE") // FONT_MEMORY))
    with ProcessPoolExecutor(workers, mp_context=mp.get_context("fork"), initializer=init_worker) as glyphs:
        done = {k: glyphs.submit(run_task, t) for k, t in tasks.items()}

        def finish(item):
            job, keys, stamp, key = item
            errors = [e for ks in keys.values() for k in ks.values() if k in done and (e := done[k].exception())]
            if errors:
                raise SystemExit("\n".join(map(str, errors)))
            # one process per font returns its memory before the next one starts; spawn, because forking with threads running can deadlock
            with slots, ProcessPoolExecutor(1, mp_context=mp.get_context("spawn")) as font:
                font.submit(assemble, job, keys).result()
            out = Path(job["out"])
            stamp.write_text(f"{key} {digest(out.read_bytes())}")
            print(f"font: {out} ({out.stat().st_size / 1e6:.1f} MB, {time.time() - start:.0f}s)", flush=True)

        with ThreadPoolExecutor(len(todo)) as waiters:
            results = [waiters.submit(finish, item) for item in todo]
    failed = [str(e) for r in results if (e := r.exception())]
    if failed:
        sys.exit("\n".join(dict.fromkeys(failed)))
    prune()


if __name__ == "__main__":
    main()
