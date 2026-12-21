import { mkdir } from "node:fs/promises";
import { basename, dirname, join, resolve } from "node:path";
import { Resvg } from "@resvg/resvg-js";

interface Diagnostics {
  width: number;
  height: number;
  bbox: { minX: number; minY: number; maxX: number; maxY: number } | null;
  bleedViolations: number;
  clipXorWarnings: string[];
  pathCount: number;
  primitiveCount: number;
  longestPathLen: number;
}

const SIZE = 128;
const BLEED = 4;

function analyzeSvg(svg: string): { png: Buffer; diag: Diagnostics } {
  const resvg = new Resvg(svg, { fitTo: { mode: "width", value: SIZE } });
  const rendered = resvg.render();
  const { pixels, width, height } = rendered;
  const png = rendered.asPng();

  let minX = width;
  let minY = height;
  let maxX = -1;
  let maxY = -1;
  let bleedViolations = 0;

  for (let y = 0; y < height; y++) {
    for (let x = 0; x < width; x++) {
      const alpha = pixels[(y * width + x) * 4 + 3];
      if (alpha === 0) continue;
      if (x < minX) minX = x;
      if (y < minY) minY = y;
      if (x > maxX) maxX = x;
      if (y > maxY) maxY = y;
      if (x < BLEED || x >= width - BLEED || y < BLEED || y >= height - BLEED) {
        bleedViolations++;
      }
    }
  }

  const clipXorWarnings: string[] = [];
  for (const m of svg.matchAll(/<clipPath[^>]*id="([^"]+)"[^>]*>([\s\S]*?)<\/clipPath>/g)) {
    const drawables = m[2].match(/<(path|circle|ellipse|rect|polygon)\b/g) ?? [];
    if (drawables.length > 1) {
      clipXorWarnings.push(`${m[1]} has ${drawables.length} children (resvg XOR hazard)`);
    }
  }

  const paths = [...svg.matchAll(/<path\b[^>]*\bd="([^"]+)"/g)];
  const primitives = svg.match(/<(circle|ellipse|rect|polygon)\b/g) ?? [];
  const longestPathLen = paths.reduce((max, m) => Math.max(max, m[1].length), 0);

  return {
    png,
    diag: {
      width,
      height,
      bbox: maxX >= 0 ? { minX, minY, maxX, maxY } : null,
      bleedViolations,
      clipXorWarnings,
      pathCount: paths.length,
      primitiveCount: primitives.length,
      longestPathLen,
    },
  };
}

/**
 * Renders a 900x560 diagnostic contact sheet PNG:
 * - Left: 512x512 (4x zoom) over checkerboard with 16px coordinate grid + 4px red bleed box
 * - Right-top: Light UI (#FFFFFF) at 128px, 48px, 24px, 16px
 * - Right-bottom: Dark UI (#1E1F22) at 128px, 48px, 24px, 16px
 */
function renderDiagnosticPlate(candidatePng: Buffer): Buffer {
  const b64 = `data:image/png;base64,${candidatePng.toString("base64")}`;
  const gridLines: string[] = [];
  for (let i = 16; i < 128; i += 16) {
    const p = i * 4;
    const stroke = i === 64 ? "#2563EB" : "#64748B";
    const opacity = i === 64 ? "0.45" : "0.25";
    gridLines.push(
      `<line x1="${24 + p}" y1="24" x2="${24 + p}" y2="536" stroke="${stroke}" stroke-opacity="${opacity}" stroke-width="1" />`,
      `<line x1="24" y1="${24 + p}" x2="536" y2="${24 + p}" stroke="${stroke}" stroke-opacity="${opacity}" stroke-width="1" />`,
      `<text x="${24 + p}" y="16" font-size="11" text-anchor="middle" fill="#475569" font-family="monospace">${i}</text>`,
      `<text x="18" y="${28 + p}" font-size="11" text-anchor="end" fill="#475569" font-family="monospace">${i}</text>`,
    );
  }

  const plateSvg = `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 560" width="900" height="560">
  <defs>
    <pattern id="chk" width="16" height="16" patternUnits="userSpaceOnUse">
      <rect width="16" height="16" fill="#F8FAFC" />
      <rect width="8" height="8" fill="#E2E8F0" />
      <rect x="8" y="8" width="8" height="8" fill="#E2E8F0" />
    </pattern>
  </defs>
  <rect width="900" height="560" fill="#F1F5F9" />

  <!-- 4x Magnified Grid View -->
  <rect x="24" y="24" width="512" height="512" fill="url(#chk)" stroke="#CBD5E1" />
  <image href="${b64}" x="24" y="24" width="512" height="512" />
  ${gridLines.join("\n  ")}
  <!-- 4px Bleed Guard (16px at 4x) & 8px Live Zone (32px at 4x) -->
  <rect x="40" y="40" width="480" height="480" fill="none" stroke="#EF4444" stroke-opacity="0.65" stroke-dasharray="6 4" stroke-width="1.5" />
  <rect x="56" y="56" width="448" height="448" fill="none" stroke="#10B981" stroke-opacity="0.45" stroke-dasharray="4 4" stroke-width="1" />

  <!-- Light UI Strip -->
  <rect x="560" y="24" width="316" height="244" rx="14" fill="#FFFFFF" stroke="#E2E8F0" />
  <text x="576" y="48" font-size="12" fill="#64748B" font-family="monospace">LIGHT (#FFFFFF) — 128 / 48 / 24 / 16px</text>
  <image href="${b64}" x="576" y="64" width="128" height="128" />
  <image href="${b64}" x="720" y="104" width="48" height="48" />
  <image href="${b64}" x="784" y="116" width="24" height="24" />
  <image href="${b64}" x="824" y="120" width="16" height="16" />

  <!-- Dark UI Strip -->
  <rect x="560" y="292" width="316" height="244" rx="14" fill="#1E1F22" />
  <text x="576" y="316" font-size="12" fill="#94A3B8" font-family="monospace">DARK (#1E1F22) — 128 / 48 / 24 / 16px</text>
  <image href="${b64}" x="576" y="332" width="128" height="128" />
  <image href="${b64}" x="720" y="372" width="48" height="48" />
  <image href="${b64}" x="784" y="384" width="24" height="24" />
  <image href="${b64}" x="824" y="388" width="16" height="16" />
</svg>`;

  const resvg = new Resvg(plateSvg, {
    fitTo: { mode: "width", value: 900 },
    font: { loadSystemFonts: true },
  });
  return resvg.render().asPng();
}

function formatDiagnostics(d: Diagnostics): string {
  const bboxStr = d.bbox
    ? `x=${d.bbox.minX}..${d.bbox.maxX}, y=${d.bbox.minY}..${d.bbox.maxY}`
    : "EMPTY (no visible pixels)";
  return [
    `BBox: ${bboxStr}`,
    `Bleed violations (4px border): ${d.bleedViolations}`,
    `Geometry: ${d.primitiveCount} primitives, ${d.pathCount} paths (longest d=${d.longestPathLen} chars)`,
    d.clipXorWarnings.length > 0
      ? `ClipPath XOR warnings: ${d.clipXorWarnings.join("; ")}`
      : "ClipPath XOR warnings: none",
  ].join("\n");
}

function extractSvg(text: string): string | null {
  const match = text.match(/<svg[\s\S]*?<\/svg>/i);
  return match ? match[0] : null;
}

async function callVisionModel(messages: unknown[]): Promise<string> {
  const apiKey = process.env.OPENAI_API_KEY;
  const baseUrl = process.env.OPENAI_BASE_URL ?? "https://api.openai.com/v1";
  const model = process.env.SVG_MODEL ?? "gpt-4.1";
  if (!apiKey) {
    throw new Error("Set OPENAI_API_KEY (and optionally OPENAI_BASE_URL / SVG_MODEL) for autonomous loop mode.");
  }

  const res = await fetch(`${baseUrl}/chat/completions`, {
    method: "POST",
    headers: {
      Authorization: `Bearer ${apiKey}`,
      "Content-Type": "application/json",
    },
    body: JSON.stringify({ model, messages, temperature: 0.2 }),
  });

  if (!res.ok) {
    throw new Error(`Model API error ${res.status}: ${await res.text()}`);
  }
  const data = (await res.json()) as {
    choices: Array<{ message: { content: string } }>;
  };
  return data.choices[0]?.message?.content ?? "";
}

async function runInspectMode(svgPath: string, outDir: string) {
  const raw = await Bun.file(svgPath).text();
  const { png, diag } = analyzeSvg(raw);
  const plate = renderDiagnosticPlate(png);

  await mkdir(outDir, { recursive: true });
  const stem = basename(svgPath, ".svg");
  const platePath = join(outDir, `${stem}-plate.png`);
  await Bun.write(platePath, plate);

  console.log(`Rendered diagnostic plate: ${platePath}`);
  console.log(formatDiagnostics(diag));
  if (diag.bleedViolations > 0 || diag.clipXorWarnings.length > 0) {
    process.exitCode = 1;
  }
}

async function runAutonomousLoop(
  prompt: string,
  outSvgPath: string,
  systemPromptPath: string | null,
  maxIters: number,
) {
  const systemPrompt = systemPromptPath
    ? await Bun.file(systemPromptPath).text()
    : "Plan geometry spatially before writing XML. Favor transformed primitives and <mask>/<clipPath> boolean composition over long <path> strings. Output valid 128x128 SVG. On critique turns, respond with PASS if the rendered plate looks great, otherwise output an improved <svg>...</svg>.";

  const outDir = join(dirname(resolve(outSvgPath)), ".svg-loop");
  await mkdir(outDir, { recursive: true });
  const stem = basename(outSvgPath, ".svg");

  const messages: unknown[] = [
    { role: "system", content: systemPrompt },
    { role: "user", content: prompt },
  ];

  for (let iter = 1; iter <= maxIters; iter++) {
    console.log(`\n--- Iteration ${iter}/${maxIters} ---`);
    const reply = await callVisionModel(messages);
    messages.push({ role: "assistant", content: reply });

    if (iter > 1 && /\bPASS\b/.test(reply) && !reply.includes("<svg")) {
      console.log("Model signed off with PASS.");
      return;
    }

    const svg = extractSvg(reply);
    if (!svg) {
      console.error("No <svg> block found in model reply; requesting retry.");
      messages.push({ role: "user", content: "No <svg>...</svg> block was found. Output the complete SVG." });
      continue;
    }

    await Bun.write(outSvgPath, svg);
    const { png, diag } = analyzeSvg(svg);
    const plate = renderDiagnosticPlate(png);
    const platePath = join(outDir, `${stem}-iter${iter}.png`);
    await Bun.write(platePath, plate);

    const report = formatDiagnostics(diag);
    console.log(`Saved ${outSvgPath} & ${platePath}\n${report}`);

    if (iter === maxIters) break;

    messages.push({
      role: "user",
      content: [
        {
          type: "text",
          text: [
            `Here is the rendered diagnostic plate for iteration ${iter}.`,
            report,
            "Critique the actual rendered image brutally (silhouette at 16px, proportions against the 16px grid, light/dark contrast, bleed/clip issues).",
            "If it genuinely meets every standard with zero flaws, reply with PASS. Otherwise list the exact primitive/coordinate fixes and output the improved <svg>...</svg>.",
          ].join("\n\n"),
        },
        {
          type: "image_url",
          image_url: { url: `data:image/png;base64,${plate.toString("base64")}` },
        },
      ],
    });
  }
}

async function main() {
  const args = process.argv.slice(2);
  const flag = (name: string): string | null => {
    const idx = args.indexOf(name);
    return idx >= 0 && args[idx + 1] ? args[idx + 1] : null;
  };

  const prompt = flag("--prompt");
  const out = flag("--out") ?? "out.svg";
  const systemFile = flag("--system");
  const maxIters = Number.parseInt(flag("--max-iters") ?? "4", 10);

  if (prompt) {
    await runAutonomousLoop(prompt, out, systemFile, maxIters);
    return;
  }

  const svgFile = args.find((a) => !a.startsWith("--"));
  if (!svgFile) {
    console.error(
      "Usage:\n" +
        "  Agent inspect mode:  bun run inspect <file.svg> [--out-dir .svg-loop]\n" +
        '  Autonomous API loop: bun run scripts/tools/svg-loop.ts --prompt "..." --out path.svg [--system prompt.md] [--max-iters 4]',
    );
    process.exit(1);
  }

  await runInspectMode(svgFile, flag("--out-dir") ?? ".svg-loop");
}

main();