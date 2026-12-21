import { Glob } from "bun";
import { basename } from "node:path";
import { Resvg } from "@resvg/resvg-js";
import { XMLParser } from "fast-xml-parser";
import { eyeIssue } from "./face-metrics.ts";

interface LintIssue {
  file: string;
  rule: string;
  detail: string;
}

const SRC_DIR = process.argv[2] ?? "src/regular"; // optional path filter, e.g. `bun run lint src/regular/05-food-drink` or `bun run lint src`
const BLEED_PX = 4;
const SIZE = 128;

const parser = new XMLParser({
  ignoreAttributes: false,
  attributeNamePrefix: "@_",
  preserveOrder: true,
});

function hexToHsl(hex: string): [number, number, number] | null {
  const clean = hex.replace("#", "");
  const full =
    clean.length === 3
      ? clean
          .split("")
          .map((c) => c + c)
          .join("")
      : clean;
  if (full.length !== 6) return null;

  const r = Number.parseInt(full.slice(0, 2), 16) / 255;
  const g = Number.parseInt(full.slice(2, 4), 16) / 255;
  const b = Number.parseInt(full.slice(4, 6), 16) / 255;
  const max = Math.max(r, g, b);
  const min = Math.min(r, g, b);
  const l = (max + min) / 2;

  if (max === min) return [0, 0, l * 100];
  const d = max - min;
  const s = l > 0.5 ? d / (2 - max - min) : d / (max + min);
  let h = 0;
  if (max === r) h = ((g - b) / d + (g < b ? 6 : 0)) / 6;
  else if (max === g) h = ((b - r) / d + 2) / 6;
  else h = ((r - g) / d + 4) / 6;

  return [h * 360, s * 100, l * 100];
}

function checkBleed(svg: string): string | null {
  const resvg = new Resvg(svg, { fitTo: { mode: "width", value: SIZE }, font: { loadSystemFonts: false } });
  const { pixels, width, height } = resvg.render();

  for (let y = 0; y < height; y++) {
    for (let x = 0; x < width; x++) {
      const inBleed =
        x < BLEED_PX ||
        x >= width - BLEED_PX ||
        y < BLEED_PX ||
        y >= height - BLEED_PX;
      if (!inBleed) continue;

      const alpha = pixels[(y * width + x) * 4 + 3]!;
      if (alpha > 0) {
        return `non-transparent pixel at (${x}, ${y}) with alpha=${alpha}`;
      }
    }
  }
  return null;
}

function lintSvg(file: string, raw: string): LintIssue[] {
  const issues: LintIssue[] = [];
  const codepoint = basename(file, ".svg");
  // v1.2 (Spec 11.3): every stem, ZWJ and subdivision sequences included, namespaces its ids with the ENTIRE stem
  const expectedPrefix = `s${codepoint}-`;

  if (!raw.includes('viewBox="0 0 128 128"')) {
    issues.push({
      file,
      rule: "viewBox",
      detail: 'missing viewBox="0 0 128 128"',
    });
  }

  const ids = new Set<string>();
  const refs = new Set<string>();
  for (const match of raw.matchAll(/\bid="([^"]+)"/g)) {
    const id = match[1]!;
    ids.add(id);
    if (
      expectedPrefix &&
      /^(s[0-9a-f]+-|o[0-9a-f]+-)/.test(id) &&
      !id.startsWith(expectedPrefix)
    ) {
      issues.push({
        file,
        rule: "id-namespace",
        detail: `id "${id}" should start with "${expectedPrefix}"`,
      });
    }
  }

  for (const match of raw.matchAll(/url\(#([^)]+)\)/g)) {
    refs.add(match[1]!);
  }
  for (const ref of refs) {
    if (!ids.has(ref)) {
      issues.push({
        file,
        rule: "broken-ref",
        detail: `url(#${ref}) has no matching id`,
      });
    }
  }

  for (const match of raw.matchAll(/<clipPath[^>]*>([\s\S]*?)<\/clipPath>/g)) {
    if (match[1]!.includes("<use")) {
      issues.push({
        file,
        rule: "clipPath-use",
        detail: "<use> inside <clipPath> breaks font/vector compilers",
      });
    }
  }

  for (const match of raw.matchAll(/<filter\b([^>]*)>/g)) {
    const attrs = match[1]!;
    if (!attrs.includes('filterUnits="userSpaceOnUse"')) {
      issues.push({
        file,
        rule: "filter-units",
        detail: '<filter> must declare filterUnits="userSpaceOnUse"',
      });
    }
  }

  // Spec 12.1: a <clipPath> holds exactly ONE drawable child (resvg XORs overlapping children)
  for (const match of raw.matchAll(/<clipPath[^>]*>([\s\S]*?)<\/clipPath>/g)) {
    const kids = [...match[1]!.matchAll(/<(path|circle|ellipse|rect|polygon|polyline|line)\b/g)].length;
    if (kids > 1) {
      issues.push({ file, rule: "clipPath-xor", detail: `<clipPath> has ${kids} drawable children; use one compound <path> or a <mask>` });
    }
  }

  // Spec 12.7: no opaque OUTER-contour strokes.  A grown silhouette (fill colour == stroke colour, stroke >= 2px)
  // that is neither blurred nor translucent is the old `hem=True` outer outline.
  for (const match of raw.matchAll(/<(path|circle|ellipse|rect)\b([^>]*)>/g)) {
    const a = match[2]!;
    const fill = /\bfill="(#[0-9A-Fa-f]{6})"/.exec(a)?.[1];
    const stroke = /\bstroke="(#[0-9A-Fa-f]{6})"/.exec(a)?.[1];
    const sw = Number.parseFloat(/stroke-width="([\d.]+)"/.exec(a)?.[1] ?? "0");
    if (!fill || !stroke || fill !== stroke || sw < 2.0) continue;
    if (/stroke-opacity="0?\.[0-6]\d*"/.test(a) || /\bopacity="0?\.[0-6]\d*"/.test(a)) continue;
    // ancestors: look back for the nearest opened <g ...> on the same layer line
    const before = raw.slice(Math.max(0, match.index - 400), match.index);
    const g = [...before.matchAll(/<g\b([^>]*)>/g)].pop()?.[1] ?? "";
    if (/filter=/.test(g) || /\bopacity="0?\.[0-6]\d*"/.test(g)) continue;
    if (/<g\b[^>]*opacity="0?\.9\d*"/.test(before.slice(-200))) {
      issues.push({ file, rule: "outer-stroke", detail: `opaque outer contour stroke ${stroke} ${sw}px (spec 12.7)` });
      break;
    }
  }

  // Spec 5.3: eyebrows are always symmetric in count (a pair or none); a lone brow reads as a missing feature
  const browLayer = raw.match(/<g id="layer-eyebrows">([\s\S]*?)(?=\n\s*<g id="layer-|<\/svg>)/);
  if (browLayer) {
    const capsules = (browLayer[1]!.match(/clip-path="url\(#[^)]*\)"/g) ?? []).length;
    if (capsules !== 2) {
      issues.push({ file, rule: "eyebrow-pair", detail: `layer-eyebrows has ${capsules} brow capsule(s); expected exactly 2 (spec 5.3)` });
    }
  }

  // duplicate ids in one file
  const seen = new Set<string>();
  for (const match of raw.matchAll(/\bid="([^"]+)"/g)) {
    const id = match[1]!;
    if (seen.has(id)) issues.push({ file, rule: "duplicate-id", detail: `id "${id}" declared twice` });
    seen.add(id);
  }

  for (const match of raw.matchAll(/#([0-9a-fA-F]{3}|[0-9a-fA-F]{6})\b/g)) {
    const hex = `#${match[1]!}`;
    const hsl = hexToHsl(hex);
    if (!hsl) continue;
    const [, s, l] = hsl;
    if (l === 0) {
      issues.push({
        file,
        rule: "no-pure-black",
        detail: `forbidden pure black ${hex}`,
      });
    } else if (s < 8 && l < 85) {
      issues.push({
        file,
        rule: "no-neutral-gray",
        detail: `desaturated neutral gray ${hex} (S=${s.toFixed(1)}%, L=${l.toFixed(1)}%)`,
      });
    }
  }

  // spec 5.2: one dark bar per eye. A lid capsule (class="sm-lid", emitted by the smiley eye builders) on a face that
  // also has brows reads as double eyebrows.
  if (raw.includes('class="sm-lid"') && /id="[^"]*layer-eyebrows"/.test(raw)) {
    issues.push({ file, rule: "lid-with-brows", detail: "lidded eye draws a lid stroke under brows (spec 5.2); use lid=False" });
  }

  // named / functional black slips past the hex scan above (v1.3.5)
  for (const match of raw.matchAll(/\b(fill|stroke|stop-color|flood-color|lighting-color|color)\s*[=:]\s*"?\s*(black|rgba?\(\s*0\s*,\s*0\s*,\s*0\b[^)]*\))/gi)) {
    issues.push({ file, rule: "no-pure-black", detail: `forbidden pure black ${match[1]}=${match[2]}` });
  }

  const parsed = parser.parse(raw);
  const svgNode = parsed.find((n: Record<string, unknown>) => "svg" in n);
  if (!svgNode) {
    issues.push({ file, rule: "xml", detail: "invalid root <svg> element" });
    return issues;
  }

  const bleedErr = checkBleed(raw);
  if (bleedErr) {
    issues.push({ file, rule: "bleed-guard", detail: bleedErr });
  }

  return issues;
}

async function main() {
  const glob = new Glob("**/*.svg");
  const files: string[] = [];
  for await (const path of glob.scan(SRC_DIR)) {
    if (path.includes("/components/")) continue;
    files.push(`${SRC_DIR}/${path}`);
  }

  files.sort();
  let totalIssues = 0;
  let warnings = 0;

  for (const file of files) {
    const raw = await Bun.file(file).text();
    const issues = lintSvg(file, raw);
    for (const issue of issues) {
      console.error(`[FAIL] ${issue.file} (${issue.rule}): ${issue.detail}`);
      totalIssues++;
    }
    // design-quality rules from docs/QUALITY_RUBRIC.md warn instead of failing: some misses are deliberate expressions
    const eye = eyeIssue(basename(file, ".svg"), raw);
    if (eye) {
      console.error(`[WARN] ${file} (R1 eye-size): ${eye}`);
      warnings++;
    }
  }

  if (totalIssues > 0) {
    console.error(`\nLint failed: ${totalIssues} issue(s) across ${files.length} SVG(s).`);
    process.exit(1);
  }

  console.log(`Lint passed: ${files.length} SVG(s) verified.${warnings ? ` ${warnings} rubric warning(s); see docs/QUALITY_RUBRIC.md.` : ""}`);
}

main();