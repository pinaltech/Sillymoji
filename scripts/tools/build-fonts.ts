/**
 * Sillymoji Phase 5 - font and web-bundle build (Spec 08 rule 4, section 26).
 *
 *   bun run build:fonts                  everything (web, COLRv1, extended COLRv1, sbix, CBDT)
 *   bun run build:fonts web              dist/web only (optimised SVG + PNG strikes)
 *   bun run build:fonts colrv1|extended|sbix|cbdt   one font only
 *   --with-preview                       also compile preview/ (and, for the extended font, extended-preview/); output names get "-Preview"
 *
 * Needs `scripts/font/setup.sh` once (creates .venv with nanoemoji / picosvg / skia-pathops / resvg / ninja).
 *
 * Tracks
 *   web     master SVGs, whitespace-minified, + PNG strikes 32/64/128/256 rendered with resvg
 *   colrv1  scripts/font/prep_colr.py (mask -> compound clipPath, blur -> layered expansion) -> nanoemoji glyf_colr_1; strict src/ RGI only
 *   extended  src/ + extended/ (Spec 27.2); text-default characters with a valid FE0F sequence are re-bound through cmap 14 (scripts/font/uvs.py)
 *   sbix    master SVGs straight to nanoemoji sbix, strikes 32/64/128/256
 *   cbdt    master SVGs straight to nanoemoji cbdt, strike 128
 */
import { Glob } from "bun";
import { mkdir, rm, readdir } from "node:fs/promises";
import { basename, join } from "node:path";
import { Resvg } from "@resvg/resvg-js";

const SRC_DIR = "src/regular";
const PREVIEW_DIR = "src/preview";
const EXTENDED_DIR = "src/extended";
const EXTENDED_PREVIEW_DIR = "src/extended-preview";
const DIST_WEB = "dist/web";
const DIST_FONTS = "dist/fonts";
const STAGE = ".build";
const VENV = ".venv/bin";
const SIZES = [32, 64, 128, 256];

const args = process.argv.slice(2);
const WITH_PREVIEW = args.includes("--with-preview");
const targets = new Set(args.filter((a) => !a.startsWith("--")));
const want = (t: string) => targets.size === 0 || targets.has(t);

function nanoName(stem: string): string {
  return `emoji_u${stem.replaceAll("-", "_")}.svg`;
}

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

async function run(cmd: string[], env: Record<string, string> = {}) {
  const proc = Bun.spawn(cmd, {
    stdout: "inherit",
    stderr: "inherit",
    env: { ...process.env, PATH: `${join(process.cwd(), VENV)}:${process.env.PATH}`, ...env },
  });
  const code = await proc.exited;
  if (code !== 0) throw new Error(`${cmd[0]} failed (${code})`);
}

async function buildWeb(files: string[]) {
  await rm(DIST_WEB, { recursive: true, force: true });
  await mkdir(join(DIST_WEB, "svg"), { recursive: true });
  for (const s of SIZES) await mkdir(join(DIST_WEB, "png", String(s)), { recursive: true });
  let bytesRaw = 0;
  let bytesMin = 0;
  for (const f of files) {
    const stem = basename(f, ".svg");
    const raw = await Bun.file(f).text();
    const min = minify(raw);
    bytesRaw += raw.length;
    bytesMin += min.length;
    await Bun.write(join(DIST_WEB, "svg", `${stem}.svg`), min);
    for (const s of SIZES) {
      const png = new Resvg(raw, { fitTo: { mode: "width", value: s }, font: { loadSystemFonts: false } }).render().asPng();
      await Bun.write(join(DIST_WEB, "png", String(s), `${stem}.png`), png);
    }
  }
  console.log(`web: ${files.length} SVG (${(bytesRaw / 1e6).toFixed(1)} MB -> ${(bytesMin / 1e6).toFixed(1)} MB) + PNG strikes ${SIZES.join("/")}`);
}

async function stageRaw(files: string[], dir: string) {
  await rm(dir, { recursive: true, force: true });
  await mkdir(dir, { recursive: true });
  for (const f of files) await Bun.write(join(dir, nanoName(basename(f, ".svg"))), Bun.file(f));
}

async function nanoemoji(stage: string, fmt: string, out: string, extra: string[] = []) {
  const svgs = (await readdir(stage)).filter((n) => n.endsWith(".svg")).sort().map((n) => join(stage, n));
  await mkdir(DIST_FONTS, { recursive: true });
  const buildDir = join(STAGE, `nano-${fmt}-${basename(out, ".ttf")}`);
  await rm(buildDir, { recursive: true, force: true });
  await run([join(VENV, "nanoemoji"), `--color_format=${fmt}`, "--family=Sillymoji", "--upem=1024", `--build_dir=${buildDir}`, `--output_file=${out}`, ...extra, ...svgs]);
  await Bun.write(join(DIST_FONTS, basename(out)), Bun.file(join(buildDir, basename(out))));
  console.log(`font: ${join(DIST_FONTS, basename(out))}`);
}

const SUFFIX = WITH_PREVIEW ? "-Preview" : "";

async function colr(tag: string, files: string[], outName: string, uvsDirs: string[]) {
  const stage = join(STAGE, `stage-${tag}`);
  await rm(stage, { recursive: true, force: true });
  await mkdir(stage, { recursive: true });
  // 8 parallel pre-processors, 100 files each
  const chunks: string[][] = [];
  for (let i = 0; i < files.length; i += 100) chunks.push(files.slice(i, i + 100));
  let next = 0;
  await Promise.all(
    Array.from({ length: 8 }, async () => {
      for (let chunk = chunks[next++]; chunk; chunk = chunks[next++]) {
        await run([join(VENV, "python"), "scripts/font/prep_colr.py", stage, ...chunk]);
      }
    }),
  );
  await nanoemoji(stage, "glyf_colr_1", outName);
  if (uvsDirs.length) {
    const tmp = join(DIST_FONTS, outName + ".tmp");
    await run([join(VENV, "python"), "scripts/font/uvs.py", join(DIST_FONTS, outName), tmp, ...uvsDirs]);
    await Bun.write(join(DIST_FONTS, outName), Bun.file(tmp));
    await rm(tmp);
  }
}

async function main() {
  const files = await sources();
  console.log(`${files.length} master SVGs${WITH_PREVIEW ? " (+ preview sets)" : ""}`);
  await mkdir(STAGE, { recursive: true });
  if (want("web")) await buildWeb(files);
  if (want("colrv1")) await colr("colrv1", await sources(SRC_DIR, ...(WITH_PREVIEW ? [PREVIEW_DIR] : [])), `Sillymoji-COLRv1${SUFFIX}.ttf`, []);
  if (want("extended")) {
    const dirs = [SRC_DIR, EXTENDED_DIR, ...(WITH_PREVIEW ? [PREVIEW_DIR, EXTENDED_PREVIEW_DIR] : [])];
    await colr("extended", await sources(...dirs), `Sillymoji-Extended-COLRv1${SUFFIX}.ttf`, [EXTENDED_DIR, ...(WITH_PREVIEW ? [EXTENDED_PREVIEW_DIR] : [])]);
  }
  if (want("sbix") || want("cbdt")) {
    const stage = join(STAGE, "stage-bitmap");
    await stageRaw(files, stage);
    if (want("sbix")) await nanoemoji(stage, "sbix", "Sillymoji-sbix.ttf", ["--bitmap_resolution=" + SIZES.join(",")]);
    if (want("cbdt")) await nanoemoji(stage, "cbdt", "Sillymoji-CBDT.ttf", ["--bitmap_resolution=128"]);
  }
}

main();
