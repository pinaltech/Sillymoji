import { Glob } from "bun";
import { basename } from "node:path";
import { Resvg } from "@resvg/resvg-js";

// Measures the rendered eyes of hero faces (spec §5.2) so "eyes too small" is a number, not a judgement call.
// Usage: bun run audit:eyes [dir]   prints one row per face, smallest eyes first; `bun run lint` reports R1 as warnings.

const R = 256; // render scale; 2x keeps 1px features measurable
const INK_ALPHA = 128; // ignore soft contact shadows and blur tails

export interface EyeMetrics {
  faceD: number; // face diameter in 128-grid px
  eyes: { w: number; h: number; area: number }[]; // two largest eye blobs, 128-grid px
  major: number; // smaller eye's longer side / faceD
  areaPct: number; // smaller eye's area / face area
}

function groupEnd(svg: string, start: number): number {
  const re = /<g\b[^>]*?(\/?)>|<\/g>/g;
  re.lastIndex = start;
  let depth = 0;
  for (let m = re.exec(svg); m; m = re.exec(svg)) {
    if (m[0] === "</g>") depth--;
    else if (!m[1]) depth++;
    if (depth === 0) return re.lastIndex;
  }
  return svg.length;
}

// Hide every layer except `keep`; wrapper layers (layer-fit, layer-head) that contain it stay visible.
function soloLayer(svg: string, keep: string): string {
  const at = svg.indexOf(`<g id="${keep}"`);
  return svg.replace(/<g id="(layer-[^"]+)"/g, (m, id, off: number) => {
    if (id === keep || (off < at && groupEnd(svg, off) > at)) return m;
    return `${m} display="none"`;
  });
}

const FACE_LAYERS = ["layer-face-sphere", "layer-ghost", "layer-visor", "layer-head"];

function alphaMask(svg: string): { a: Uint8Array; w: number; h: number } {
  const img = new Resvg(svg, { fitTo: { mode: "width", value: R }, font: { loadSystemFonts: false } }).render();
  const px = img.pixels; // resvg-js copies the buffer on every .pixels access
  const a = new Uint8Array(img.width * img.height);
  for (let i = 0; i < a.length; i++) a[i] = px[i * 4 + 3]! >= INK_ALPHA ? 1 : 0;
  return { a, w: img.width, h: img.height };
}

function blobs(m: { a: Uint8Array; w: number; h: number }) {
  const seen = new Uint8Array(m.a.length);
  const out: { x0: number; y0: number; x1: number; y1: number; n: number }[] = [];
  const stack: number[] = [];
  for (let s = 0; s < m.a.length; s++) {
    if (!m.a[s] || seen[s]) continue;
    const b = { x0: m.w, y0: m.h, x1: 0, y1: 0, n: 0 };
    seen[s] = 1;
    stack.push(s);
    while (stack.length) {
      const p = stack.pop() as number;
      const x = p % m.w;
      const y = (p - x) / m.w;
      b.n++;
      b.x0 = Math.min(b.x0, x);
      b.x1 = Math.max(b.x1, x);
      b.y0 = Math.min(b.y0, y);
      b.y1 = Math.max(b.y1, y);
      for (const q of [p - 1, p + 1, p - m.w, p + m.w]) {
        if (q < 0 || q >= m.a.length || seen[q] || !m.a[q]) continue;
        if ((q === p - 1 || q === p + 1) && Math.floor(q / m.w) !== y) continue;
        seen[q] = 1;
        stack.push(q);
      }
    }
    out.push(b);
  }
  return out.sort((p, q) => q.n - p.n);
}

export function measureEyes(svg: string): EyeMetrics | null {
  if (!svg.includes('id="layer-eyes"')) return null;
  const k = 128 / R;
  const faceLayer = FACE_LAYERS.find((l) => svg.includes(`<g id="${l}"`));
  if (!faceLayer) return null;
  const face = blobs(alphaMask(soloLayer(svg, faceLayer)))[0];
  if (!face) return null;
  const faceD = Math.max(face.x1 - face.x0 + 1, face.y1 - face.y0 + 1) * k;
  // the largest blobs are the two lenses; catchlights and halos merge into them
  const found = blobs(alphaMask(soloLayer(svg, "layer-eyes"))).slice(0, 2);
  if (found.length < 2) return null;
  const eyes = found.map((b) => ({ w: (b.x1 - b.x0 + 1) * k, h: (b.y1 - b.y0 + 1) * k, area: b.n * k * k }));
  const small = eyes[1]!;
  return {
    faceD,
    eyes,
    major: Math.max(small.w, small.h) / faceD,
    areaPct: (small.area / (Math.PI * (faceD / 2) ** 2)) * 100,
  };
}

// Rubric R1 (docs/QUALITY_RUBRIC.md). Thresholds sit just under the Tier-2 eye of 1f600 (15.2% wide, 3.4% of the face area),
// so only eyes visibly smaller than the standard friendly face are reported.
export const EYE_RULES = { openWidth: 0.14, openArea: 2.0, arcLength: 0.21 };

// Faces whose one small eye is the expression itself; the larger eye is checked instead.
export const EYE_EXCEPTIONS: Record<string, string> = {
  "1f92a": "zany face: one eye deliberately small",
  "1f974": "woozy face: uneven eyes",
};

export function eyeIssue(stem: string, svg: string): string | null {
  const m = measureEyes(svg);
  if (!m) return null;
  const e = (EYE_EXCEPTIONS[stem] ? m.eyes[0] : m.eyes[1])!;
  const area = (e.area / (Math.PI * (m.faceD / 2) ** 2)) * 100;
  const fill = e.area / (e.w * e.h);
  // filled lenses cover most of their box; closed arcs, chevrons and line eyes don't
  const open = fill >= 0.65 && e.h / e.w >= 0.45;
  if (open) {
    const wPct = e.w / m.faceD;
    if (wPct < EYE_RULES.openWidth || area < EYE_RULES.openArea)
      return `open eye ${e.w.toFixed(1)}x${e.h.toFixed(1)}px = ${(wPct * 100).toFixed(1)}% of face width, ${area.toFixed(2)}% of face area (min ${Math.round(EYE_RULES.openWidth * 100)}% / ${EYE_RULES.openArea}%)`;
  } else {
    const len = Math.max(e.w, e.h) / m.faceD;
    if (len < EYE_RULES.arcLength)
      return `closed/arc eye spans ${(len * 100).toFixed(1)}% of face width (min ${Math.round(EYE_RULES.arcLength * 100)}%)`;
  }
  return null;
}

if (import.meta.main) {
  const dir = process.argv[2] ?? "src/regular/01-smileys-emotion";
  const rows: [string, EyeMetrics, string | null][] = [];
  for await (const p of new Glob("**/*.svg").scan(dir)) {
    const svg = await Bun.file(`${dir}/${p}`).text();
    const m = measureEyes(svg);
    if (m) rows.push([basename(p, ".svg"), m, eyeIssue(basename(p, ".svg"), svg)]);
  }
  rows.sort((a, b) => a[1].areaPct - b[1].areaPct);
  console.log("stem\tfaceD\teyeW\teyeH\tmajor%\tarea%\tR1");
  for (const [s, m, issue] of rows) {
    const e = m.eyes[1]!;
    console.log(`${s}\t${m.faceD.toFixed(0)}\t${e.w.toFixed(1)}\t${e.h.toFixed(1)}\t${(m.major * 100).toFixed(1)}\t${m.areaPct.toFixed(2)}\t${issue ? "SMALL" : "ok"}`);
  }
}
