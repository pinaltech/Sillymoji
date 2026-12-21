"""Resumable fetch + trace of subdivision flag geometry from Wikimedia Commons (design research, run from the venv).

  SILLYMOJI_CONTACT="you@example.org" .venv/bin/python scripts/flags/fetch_commons.py [--limit N] [--trace]
  .venv/bin/python scripts/flags/fetch_commons.py --trace-only [--force] [CODE ...]   # trace local commons_src/ without network

* Looks up each region's flag image on Wikidata (ISO 3166-2 code -> P41), downloads the SVG from upload.wikimedia.org into
  scripts/flags/commons_src/ (transient, not shipped) and, with --trace / --trace-only, runs trace_flag.py over every file and writes
  scripts/flags/subdiv_traced.json which gen_subdiv.py redraws in the Sillymoji cloth kit.
* Follows the Wikimedia robot policy: an honest User-Agent that includes a contact (required here), a single stream, ~5 s between
  requests and a long back-off on HTTP 429.  Already-downloaded files are skipped, so it can be stopped and resumed at will.
"""
from concurrent.futures import ThreadPoolExecutor, as_completed
import csv, hashlib, io, json, os, subprocess, sys, time, urllib.parse, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
SRC = os.path.join(HERE, "commons_src")
sys.path.insert(0, HERE)


def ua():
    c = os.environ.get("SILLYMOJI_CONTACT")
    if not c:
        sys.exit("set SILLYMOJI_CONTACT to an email/URL - Wikimedia asks bots to identify themselves")
    return f"SillymojiFlagTracer/1.0 (one-off design research, single stream)"


def get(url, headers=None, binary=False):
    req = urllib.request.Request(url, headers={"User-Agent": ua(), **(headers or {})})
    with urllib.request.urlopen(req, timeout=90) as r:
        data = r.read()
    return data if binary else data.decode()


def manifest():
    q = "SELECT ?code ?img WHERE { ?i wdt:P300 ?code . ?i wdt:P41 ?img . }"
    txt = get("https://query.wikidata.org/sparql?query=" + urllib.parse.quote(q), {"Accept": "text/csv"})
    wd = {}
    for row in csv.DictReader(io.StringIO(txt)):
        wd.setdefault(row["code"], []).append(row["img"])
    import gen_subdiv as G
    out = {}
    for code, *_ in G.REG:
        iso = code[:2].upper() + "-" + code[2:].upper()
        lst = wd.get(iso)
        if lst:
            good = [u for u in lst if not any(b in urllib.parse.unquote(u).lower() for b in ("histor", "former", "proposed", "(variant"))]
            out[code] = (good or lst)[0]
    return out


def upload_url(filepath_url):
    fn = urllib.parse.unquote(filepath_url.split("FilePath/")[1]).replace(" ", "_")
    h = hashlib.md5(fn.encode()).hexdigest()
    return f"https://upload.wikimedia.org/wikipedia/commons/{h[0]}/{h[:2]}/{urllib.parse.quote(fn)}"


def trace_all(force=False, only=()):
    py = os.path.join(ROOT, ".venv", "bin", "python")
    out_path = os.path.join(HERE, "subdiv_traced.json")
    res = {} if (force and not only) or not os.path.exists(out_path) else json.load(open(out_path))
    files = sorted(f for f in os.listdir(SRC) if f.endswith(".svg"))
    if only:
        todo = [f for f in files if f[:-4] in only]
    else:
        todo = [f for f in files if force or f[:-4] not in res]

    def trace_one(fname):
        code = fname[:-4]
        try:
            r = subprocess.run(
                [py, os.path.join(HERE, "trace_flag.py"), code, os.path.join(SRC, fname)],
                capture_output=True,
                text=True,
                timeout=60,
            )
            if r.returncode == 0:
                return code, json.loads(r.stdout)["layers"], None
            return code, None, (r.stderr or f"exit {r.returncode}").strip().splitlines()[-1]
        except Exception as exc:
            return code, None, str(exc)

    failed = []
    workers = min(8, os.cpu_count() or 4)
    with ThreadPoolExecutor(max_workers=workers) as pool:
        futs = [pool.submit(trace_one, fname) for fname in todo]
        for fut in as_completed(futs):
            code, layers, err = fut.result()
            if layers is not None:
                res[code] = layers
            else:
                failed.append((code, err))

    ordered = {k: res[k] for k in sorted(res)}
    json.dump(ordered, open(out_path, "w"), separators=(",", ":"))
    print(f"traced {len(ordered)} flags ({len(todo) - len(failed)} new, {len(failed)} failed) -> {out_path}")
    if failed:
        print("failed sample:", failed[:10])


def main():
    os.makedirs(SRC, exist_ok=True)
    args = sys.argv[1:]
    if "--trace-only" in args:
        trace_all(force="--force" in args, only=tuple(a for a in args if not a.startswith("--")))
        return
    limit = int(args[args.index("--limit") + 1]) if "--limit" in args else 10 ** 9
    man = manifest()
    done = 0
    for code, u in man.items():
        out = os.path.join(SRC, code + ".svg")
        if os.path.exists(out) or done >= limit:
            continue
        for attempt in range(3):
            try:
                data = get(upload_url(u), binary=True)
                if b"<svg" in data[:2000]:
                    open(out, "wb").write(data)
                    done += 1
                break
            except urllib.error.HTTPError as e:
                if e.code == 429:
                    time.sleep(90)
                else:
                    break
            except Exception:
                break
        time.sleep(5)
    print("downloaded", done, "files;", len(os.listdir(SRC)), "in", SRC)
    if "--trace" in args:
        trace_all(force="--force" in args)


if __name__ == "__main__":
    main()
