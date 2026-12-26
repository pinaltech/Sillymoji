"""Resumable fetch + trace of subdivision flag geometry from Wikimedia Commons (design research, run from the venv).

  SILLYMOJI_CONTACT="you@example.org" .venv/bin/python scripts/flags/fetch_commons.py [--limit N] [--trace]
  .venv/bin/python scripts/flags/fetch_commons.py --trace-only [CODE ...]   # trace local commons_src/ without network
  .venv/bin/python scripts/flags/fetch_commons.py --trace-only --force CODE ...   # replace existing entries, repairs included

* Looks up each region's flag image on Wikidata (ISO 3166-2 code -> P41), downloads a standard-size thumbnail (originals are heavily rate limited) into
  scripts/flags/commons_src/ (transient, not shipped) and, with --trace / --trace-only, runs trace_flag.py (or trace_raster.py for bitmaps and
  SVGs picosvg cannot flatten) over every file and writes
  scripts/flags/subdiv_traced.json which gen_subdiv.py redraws in the Sillymoji cloth kit.  Many entries there were repaired after their
  first trace, so an entry that exists is kept unless --force names its code.
* Single stream with a pause between requests; on HTTP 429 it waits as long as Retry-After asks.  Already-downloaded files are skipped,
  so it can be stopped and resumed at will.
"""
from concurrent.futures import ThreadPoolExecutor, as_completed
import csv, io, json, os, subprocess, sys, time, urllib.error, urllib.parse, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
SRC = os.path.join(HERE, "commons_src")
sys.path.insert(0, HERE)
EXTS = (".svg", ".png", ".gif", ".jpg")
THUMB = 1280            # Commons only serves standard widths, and never scales a bitmap up
SMALL = (960, 500, 330, 250)
PAUSE = 2
MAGIC = {".png": b"\x89PNG", ".gif": b"GIF8", ".jpg": b"\xff\xd8"}

# picosvg "succeeds" on these but loses or misplaces parts, so they are traced from pixels
RASTER = {"cz53", "pl26", "pl28", "py11", "bop", "nlnb", "phili", "esnc", "aeuq"}

# Commons files for regions whose Wikidata item links no flag image
COMMONS_FILES = {
    "ecp": "Bandera Provincia Pichincha.svg",
    "ee44": "Ida-Virumaa lipp.svg",
    "ee49": "Jõgevamaa lipp.svg",
    "ee51": "Flag of et-Järva maakond.svg",
    "ee57": "Läänemaa lipp.svg",
    "ee59": "Lääne-Virumaa lipp.svg",
    "ee65": "Põlvamaa lipp.svg",
    "ee67": "Pärnumaa lipp.svg",
    "ee70": "Raplamaa lipp.svg",
    "ee78": "Tartumaa lipp.svg",
    "ee82": "Valgamaa lipp.svg",
    "ee86": "Võrumaa lipp.svg",
    "esme": "Flag of Melilla.svg",
    "frcor": "Flag of Corsica.svg",
    "gbken": "Flag of Kent.svg",
    "gbnir": "Flag of Northern Ireland (1953–1972).svg",
    "gr69": "Flag of the Greek Orthodox Church.svg",
    "grm": "Flag of Cretan State.svg",
    "iqkr": "Flag of Kurdistan.svg",
    "ke03": "Flag of Bungoma County.gif",
    "ke06": "Flag of Embu County, Kenya.png",
    "ke07": "Flag of Garissa County.gif",
    "ke09": "Flag of Isiolo County.gif",
    "ke11": "Flag of Kakamega County.gif",
    "ke12": "Flag of Kericho County.gif",
    "ke15": "Flag of Kirinyaga County.gif",
    "ke16": "Flag of Kisii County.gif",
    "ke21": "Lamu County Flag.png",
    "ke23": "Flag of Makueni County.gif",
    "ke27": "Flag of Migori County, Kenya.png",
    "ke29": "Flag of Murang'a County.gif",
    "ke34": "Flag of Nyamira County.png",
    "ke36": "Flag of Nyeri County.gif",
    "ke40": "Flag of Tana River County.gif",
    "ke42": "Flag of Trans Nzoia County.gif",
    "ke43": "Flag of Turkana County.svg",
    "ke44": "Flag of Uasin Gishu County.gif",
    "ke45": "Vihiga County Flag.svg",
    "ke46": "Wajir County Flag.svg",
    "mdsn": "Flag of Transnistria (state).svg",
    "mxagu": "Flag of Aguascalientes.svg",
    "mxbcn": "Flag of Baja California.svg",
    "mxcam": "Flag of Campeche.svg",
    "mxchp": "Flag of Chiapas.svg",
    "mxcoa": "Flag of Coahuila.svg",
    "mxhid": "Flag of Hidalgo.svg",
    "mxmex": "Flag of the State of Mexico.svg",
    "mxmic": "Flag of Michoacan.svg",
    "mxmor": "Flag of Morelos.svg",
    "mxnay": "Flag of Nayarit.svg",
    "mxnle": "Flag of Nuevo Leon.svg",
    "mxpue": "Flag of Puebla.svg",
    "mxsin": "Flag of Sinaloa.svg",
    "mxslp": "Flag of San Luis Potosi.svg",
    "mxson": "Flag of Sonora.svg",
    "mxtam": "Flag of Tamaulipas.svg",
    "mxzac": "Flag of Zacatecas.svg",
    "ngad": "Adamawa State Flag.svg",
    "ngak": "Flag of Akwa Ibom State.svg",
    "ngba": "Flag of Bauchi State, Nigeria.png",
    "ngbe": "Flag of Benue.png",
    "ngcr": "Cross River State Flag.svg",
    "ngde": "Flag of Delta State.svg",
    "nged": "Flag of Edo State.svg",
    "ngek": "Ekiti State Flag.gif",
    "ngen": "Enugu State Flag.svg",
    "ngfc": "Flag of Abuja, Nigeria.svg",
    "ngke": "Flag of Kebbi.svg",
    "ngko": "Kogi State Flag.svg",
    "ngkw": "Kwara State Flag.jpg",
    "ngna": "Flag of Nasarawa State.png",
    "ngog": "Ogun State Flag.jpg",
    "ngon": "Flag of Ondo State.png",
    "ngoy": "Oyo State Flag.svg",
    "ngpl": "Plateau State Flag.svg",
    "ngso": "Sokoto State Flag.svg",
    "phapa": "PH-APA Flag.png",
    "phbtn": "Vlag Fil Batanes.gif",
    "phcap": "Vlag Fil Capiz.gif",
    "phsle": "Flag of Southern Leyte.png",
    "pkgb": "Flag of Gilgit Baltistan (2011-Present).png",
    "ses": "Värmlands län vapenflagga.svg",
    "tttob": "Flag of Tobago.png",
    "twhsz": "Flag of Hsinchu City.svg",
    "twlie": "Flag of Lienchiang County.svg",
    "uysl": "Flag of Salto Department.svg",
    "vea": "Flag of Caracas.svg",
    "zagp": "Flag of the Gauteng Province.png",
    "zakzn": "Flag of the KwaZulu-Natal Province.png",
    "zalp": "Flag of the Limpopo Province.png",
    "phmgn": "Maguindanao Del Norte Flag.png",
    "phmgs": "Maguindanao Del Sur Flag.png",
    "gd10": "Flag of Carriacou and Petite Martinique.png",
}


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
    # the query service allows as little as one request a minute, so a resumed run reuses the last answer
    cache = os.path.join(SRC, "manifest.csv")
    if os.path.exists(cache):
        txt = open(cache).read()
    else:
        txt = get("https://query.wikidata.org/sparql?query=" + urllib.parse.quote(q), {"Accept": "text/csv"})
        open(cache, "w").write(txt)
    wd = {}
    for row in csv.DictReader(io.StringIO(txt)):
        wd.setdefault(row["code"], []).append(row["img"])
    import gen_subdiv as G
    out = {}
    for code, *_ in G.REG:
        iso = code[:2].upper() + "-" + code[2:].upper()
        lst = wd.get(iso)
        if lst:
            good = [u for u in lst if not any(b in urllib.parse.unquote(u).lower() for b in ("histor", "former", "proposed", "(variant", "before"))]
            good = good or lst
            out[code] = next((u for u in good if u.lower().endswith(".svg")), good[0])
        if code in COMMONS_FILES:
            out[code] = "Special:FilePath/" + COMMONS_FILES[code]
    return out


def local(code):
    """Path of the downloaded reference image for `code`, whatever its format."""
    return next((p for p in (os.path.join(SRC, code + e) for e in EXTS) if os.path.exists(p)), None)


def file_title(filepath_url):
    return urllib.parse.unquote(filepath_url.split("FilePath/")[1]).replace("_", " ")


def image_urls(titles):
    """Commons title -> download URL: a standard-size thumbnail, or the original when it is a tiny bitmap."""
    out = {}
    for i in range(0, len(titles), 50):
        q = urllib.parse.urlencode({"action": "query", "prop": "imageinfo", "iiprop": "url|size|mime", "iiurlwidth": THUMB, "redirects": 1,
                                    "format": "json", "formatversion": 2, "titles": "|".join("File:" + t for t in titles[i:i + 50])})
        res = json.loads(patient_get("https://commons.wikimedia.org/w/api.php?" + q))["query"]
        moved = {m["from"]: m["to"] for k in ("normalized", "redirects") for m in res.get(k, [])}
        info = {p["title"]: p["imageinfo"][0] for p in res["pages"] if p.get("imageinfo")}
        for t in titles[i:i + 50]:
            full = "File:" + t
            while full in moved:
                full = moved[full]
            if full not in info:
                continue
            ii = info[full]
            url = ii["url"].split("?")[0]
            if ii["mime"] == "image/svg+xml" and ii["width"] > 4 * ii["height"]:
                out[t] = ii["thumburl"].split("?")[0].replace(f"/{THUMB}px-", "/3840px-")      # streamers: only the hoist end is traced
            elif ii["mime"] == "image/svg+xml" or ii["width"] > THUMB:
                out[t] = ii["thumburl"].split("?")[0]
            elif ii["width"] > SMALL[-1]:
                step = next(w for w in SMALL if w < ii["width"])
                path = url.split("/wikipedia/commons/")[1]
                out[t] = f"https://thumb.wikimedia.org/wikipedia/commons/thumb/{path}/{step}px-{path.rsplit('/', 1)[1]}"
            else:
                out[t] = url
        time.sleep(PAUSE)
    return out


def patient_get(url):
    """GET that sits out rate limits for as long as the server asks; gives up on a URL after 8 refusals."""
    for attempt in range(8):
        try:
            return get(url, binary=True)
        except urllib.error.HTTPError as e:
            if e.code != 429:
                raise
            after = e.headers.get("Retry-After", "")
            wait = int(after) + 1 if after.isdigit() else min(600, 30 * 2 ** attempt)
            print(f"rate limited, waiting {wait}s (Retry-After: {after or 'none'})", flush=True)
            time.sleep(wait)
    raise RuntimeError("still rate limited after 8 tries")


def trace_all(force=False, only=()):
    py = os.path.join(ROOT, ".venv", "bin", "python")
    out_path = os.path.join(HERE, "subdiv_traced.json")
    if force and not only:
        sys.exit("--force needs the codes to trace again: it replaces repaired entries")
    res = json.load(open(out_path)) if os.path.exists(out_path) else {}
    files = sorted(f for f in os.listdir(SRC) if f.endswith(EXTS))
    todo = [f for f in files if (not only or f[:-4] in only) and (force or f[:-4] not in res)]

    def trace_one(fname):
        code, err = fname[:-4], ""
        vector = fname.endswith(".svg") and code not in RASTER
        for script in ["trace_flag.py", "trace_raster.py"] if vector else ["trace_raster.py"]:
            try:
                r = subprocess.run(
                    [py, os.path.join(HERE, script), code, os.path.join(SRC, fname)],
                    capture_output=True,
                    text=True,
                    timeout=120,
                )
                if r.returncode == 0:
                    return code, json.loads(r.stdout)["layers"], None
                err = (r.stderr or f"exit {r.returncode}").strip().splitlines()[-1]
            except Exception as exc:
                err = str(exc)
        return code, None, err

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
    todo = [(code, file_title(u)) for code, u in manifest().items() if not local(code)][:limit]
    urls = image_urls(sorted({t for _, t in todo}))
    done = 0
    for n, (code, title) in enumerate(todo, 1):
        if title not in urls:
            print("skip", code, title, "not on Commons", flush=True)
            continue
        try:
            data = patient_get(urls[title])
            ext = next((e for e, m in MAGIC.items() if data.startswith(m)), None)
            if ext:
                open(os.path.join(SRC, code + ext), "wb").write(data)
                done += 1
                print(f"{n}/{len(todo)} {code} {len(data)} bytes", flush=True)
            else:
                print("skip", code, title, "not a bitmap", flush=True)
        except Exception as e:
            print("skip", code, title, e, flush=True)
        time.sleep(PAUSE)
    print("downloaded", done, "files;", len(os.listdir(SRC)), "in", SRC)
    if "--trace" in args:
        trace_all()


if __name__ == "__main__":
    main()
