/**
 * Sillymoji Phase 5 - font and web-bundle build (Spec 08 rule 4, section 26).
 *
 *   bun run build:fonts                  everything (web, COLRv1, extended COLRv1, sbix, CBDT)
 *   bun run build:fonts web              dist/web only (optimised SVG + PNG strikes)
 *   bun run build:fonts colrv1|extended|sbix|cbdt   one font only
 *   --with-preview                       also compile preview/ (and, for the extended font, extended-preview/); output names get "-Preview"
 *   --clean                              drop the caches in .build/ and rebuild from scratch
 *
 * Needs `scripts/font/setup.sh` once (creates .venv with nanoemoji / picosvg / skia-pathops / resvg).
 *
 * Tracks
 *   web     master SVGs + web-only/, whitespace-minified, + PNG strikes 32/64/128/256 rendered with resvg
 *   colrv1  scripts/font/prep_colr.py (mask -> compound clipPath, blur -> gradient or traced levels) -> nanoemoji glyf_colr_1; strict src/ RGI only
 *   extended  src/ + extended/ (Spec 27.2); text-default characters with a valid FE0F sequence are re-bound through cmap 14 (scripts/font/uvs.py)
 *   sbix    master SVGs straight to nanoemoji sbix, strikes 32/64/128/256
 *   cbdt    master SVGs straight to nanoemoji cbdt, strike 128
 *
 * All fonts of one run go to a single scripts/font/build.py process, which shares glyph work between them and caches it.
 */
import { Glob } from "bun";
import { availableParallelism } from "node:os";
import { mkdir, rm, readdir } from "node:fs/promises";
import { basename, join } from "node:path";
import { version as RESVG_VERSION } from "@resvg/resvg-js/package.json";
import { renderAsync } from "@resvg/resvg-js";

const SRC_DIR = "src/regular";
const PREVIEW_DIR = "src/preview";
const EXTENDED_DIR = "src/extended";
const EXTENDED_PREVIEW_DIR = "src/extended-preview";
const WEB_ONLY_DIR = "src/web-only"; // no code points, so these must never reach a font job
const DIST_WEB = "dist/web";
const DIST_FONTS = "dist/fonts";
const STAGE = ".build";
const WEB_MANIFEST = join(STAGE, "web-manifest.json");
const SIZES = [32, 64, 128, 256];

const args = process.argv.slice(2);
const WITH_PREVIEW = args.includes("--with-preview");
const CLEAN = args.includes("--clean");
const targets = new Set(args.filter((a) => !a.startsWith("--")));
const want = (t: string) => targets.size === 0 || targets.has(t);

function minify(svg: string): string {
  return svg
    .replace(/<!--[\s\S]*?-->/g, "")
    .replace(/>\s+</g, "><")
    .replace(/\s+\/>/g, "/>")
    .replace(/\n\s*/g, " ")
    .trim();
}

async function sources(...dirs: string[]): Promise<string[]> {
  const out: string[] = [];
  for (const dir of dirs.length ? dirs : [SRC_DIR]) {
    if (!(await readdir(dir).then(() => true).catch(() => false))) continue;
    for await (const rel of new Glob("**/*.svg").scan(dir)) out.push(join(dir, rel));
  }
  return out.sort();
}

async function buildWeb(files: string[]) {
  const old: Record<string, string> = await Bun.file(WEB_MANIFEST).json().catch(() => ({}));
  // the manifest is rewritten only on success, so an interrupted run must not leave a stale one behind
  await rm(WEB_MANIFEST, { force: true });
  const svgDir = join(DIST_WEB, "svg");
  const pngDirs = SIZES.map((s) => join(DIST_WEB, "png", String(s)));
  const present = new Map<string, Set<string>>();
  for (const dir of [svgDir, ...pngDirs]) {
    await mkdir(dir, { recursive: true });
    present.set(dir, new Set(await readdir(dir)));
  }
  const manifest: Record<string, string> = {};
  let bytesRaw = 0;
  let bytesMin = 0;
  let rendered = 0;

  const build = async (f: string) => {
    const stem = basename(f, ".svg");
    const raw = await Bun.file(f).text();
    const min = minify(raw);
    bytesRaw += raw.length;
    bytesMin += min.length;
    const key = new Bun.CryptoHasher("sha256").update(`${RESVG_VERSION}\0${min}\0${raw}`).digest("hex");
    manifest[stem] = key;
    if (old[stem] === key && present.get(svgDir)!.has(`${stem}.svg`) && pngDirs.every((d) => present.get(d)!.has(`${stem}.png`))) return;
    rendered++;
    await Promise.all([
      Bun.write(join(svgDir, `${stem}.svg`), min),
      ...SIZES.map(async (s) => {
        const image = await renderAsync(raw, { fitTo: { mode: "width", value: s }, font: { loadSystemFonts: false } });
        await Bun.write(join(DIST_WEB, "png", String(s), `${stem}.png`), image.asPng());
      }),
    ]);
  };
  const queue = files.values();
  await Promise.all(
    Array.from({ length: availableParallelism() }, async () => {
      for (const f of queue) await build(f);
    }),
  );

  for (const [dir, names] of present) {
    for (const name of names) if (!(name.replace(/\.(svg|png)$/, "") in manifest)) await rm(join(dir, name), { recursive: true });
  }
  await Bun.write(WEB_MANIFEST, JSON.stringify(manifest));
  console.log(
    `web: ${files.length} SVG (${(bytesRaw / 1e6).toFixed(1)} MB -> ${(bytesMin / 1e6).toFixed(1)} MB) + PNG strikes ${SIZES.join("/")}, ${rendered} re-rendered`,
  );
}

type Job = { format: "glyf_colr_1" | "sbix" | "cbdt"; out: string; files: string[]; uvs?: string[]; pack?: boolean };

async function buildFonts(jobs: Job[]) {
  if (!jobs.length) return;
  const proc = Bun.spawn([".venv/bin/python", "scripts/font/build.py"], {
    stdin: new Blob([JSON.stringify(jobs)]),
    stdout: "inherit",
    stderr: "inherit",
  });
  const code = await proc.exited;
  if (code !== 0) throw new Error(`scripts/font/build.py failed (${code})`);
}

async function main() {
  const files = await sources();
  console.log(`${files.length} master SVGs${WITH_PREVIEW ? " (+ preview sets)" : ""}`);
  if (CLEAN) await rm(STAGE, { recursive: true, force: true });
  await mkdir(STAGE, { recursive: true });

  const suffix = WITH_PREVIEW ? "-Preview" : "";
  const jobs: Job[] = [];
  if (want("colrv1")) {
    jobs.push({
      format: "glyf_colr_1",
      out: join(DIST_FONTS, `Sillymoji-COLRv1${suffix}.ttf`),
      files: WITH_PREVIEW ? await sources(SRC_DIR, PREVIEW_DIR) : files,
    });
  }
  if (want("extended")) {
    const extended = [EXTENDED_DIR, ...(WITH_PREVIEW ? [EXTENDED_PREVIEW_DIR] : [])];
    jobs.push({
      format: "glyf_colr_1",
      out: join(DIST_FONTS, `Sillymoji-Extended-COLRv1${suffix}.ttf`),
      files: await sources(SRC_DIR, ...extended, ...(WITH_PREVIEW ? [PREVIEW_DIR] : [])),
      uvs: extended,
      pack: true, // regular + extended needs more than the 65,535 glyphs OpenType allows without it
    });
  }
  if (want("sbix")) jobs.push({ format: "sbix", out: join(DIST_FONTS, "Sillymoji-sbix.ttf"), files });
  if (want("cbdt")) jobs.push({ format: "cbdt", out: join(DIST_FONTS, "Sillymoji-CBDT.ttf"), files });

  if (want("web")) await buildWeb([...files, ...(await sources(WEB_ONLY_DIR))]);
  await buildFonts(jobs);
}

await main();
