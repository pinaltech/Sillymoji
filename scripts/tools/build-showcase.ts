/**
 * Renders brand icon PNG and light/dark README showcase grids into assets/.
 *
 *   bun run build:showcase
 */
import { mkdir } from "node:fs/promises";
import { Resvg } from "@resvg/resvg-js";

const SHOWCASE_GLYPHS = [
  // Row 1: Smileys & Emotion
  "src/regular/01-smileys-emotion/1f600.svg",
  "src/regular/01-smileys-emotion/1f979.svg",
  "src/regular/01-smileys-emotion/1f62d.svg",
  "src/regular/01-smileys-emotion/1f923.svg",
  "src/regular/01-smileys-emotion/1f60e.svg",
  "src/regular/01-smileys-emotion/1f973.svg",
  "src/regular/01-smileys-emotion/1faeb.svg",
  "src/regular/01-smileys-emotion/1f47b.svg",
  "src/regular/01-smileys-emotion/2764.svg",
  "src/regular/01-smileys-emotion/2764-200d-1f525.svg",
  // Row 2: People & Animals
  "src/regular/02-people-body/1f44b.svg",
  "src/regular/02-people-body/1f44d.svg",
  "src/regular/02-people-body/1faf6.svg",
  "src/regular/02-people-body/sequences/1f468-200d-1f469-200d-1f467-200d-1f466.svg",
  "src/regular/02-people-body/sequences/1f9d1-200d-1f680.svg",
  "src/regular/04-animals-nature/1f436.svg",
  "src/regular/04-animals-nature/1f98a.svg",
  "src/regular/04-animals-nature/1f427.svg",
  "src/regular/04-animals-nature/1facc.svg",
  "src/regular/04-animals-nature/1f335.svg",
  // Row 3: Food & Travel
  "src/regular/05-food-drink/1f355.svg",
  "src/regular/05-food-drink/1f35d.svg",
  "src/regular/05-food-drink/1f32e.svg",
  "src/regular/05-food-drink/1f369.svg",
  "src/regular/05-food-drink/1f353.svg",
  "src/regular/05-food-drink/1fadd.svg",
  "src/regular/06-travel-places/1f680.svg",
  "src/regular/06-travel-places/1f6d9.svg",
  "src/regular/06-travel-places/1fa8b.svg",
  "src/regular/06-travel-places/1f30e.svg",
  // Row 4: Activities, Objects, Symbols & Flags
  "src/regular/07-activities/1f3c6.svg",
  "src/regular/07-activities/1f3ae.svg",
  "src/regular/07-activities/2728.svg",
  "src/regular/07-activities/1f52e.svg",
  "src/regular/08-objects/1f3b8.svg",
  "src/regular/08-objects/1f4a1.svg",
  "src/regular/08-objects/1f48e.svg",
  "src/regular/09-symbols/2705.svg",
  "src/regular/10-flags/1f3f3-200d-1f308.svg",
  "src/regular/10-flags/1f1ef-1f1f5.svg",
];

function renderPng(svg: string, width: number): Buffer {
  return new Resvg(svg, {
    fitTo: { mode: "width", value: width },
    font: { loadSystemFonts: false },
  })
    .render()
    .asPng();
}

async function renderGrid(
  glyphB64: string[],
  bg: string,
  border: string,
  outPath: string,
) {
  const cols = 10;
  const rows = Math.ceil(glyphB64.length / cols);
  const cell = 84;
  const gap = 16;
  const pad = 28;
  const width = pad * 2 + cols * cell + (cols - 1) * gap;
  const height = pad * 2 + rows * cell + (rows - 1) * gap;

  const images = glyphB64.map((b64, i) => {
    const col = i % cols;
    const row = Math.floor(i / cols);
    const x = pad + col * (cell + gap);
    const y = pad + row * (cell + gap);
    return `  <image href="${b64}" x="${x}" y="${y}" width="${cell}" height="${cell}" />`;
  });

  const svg = `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ${width} ${height}" width="${width}" height="${height}">
  <rect x="0.5" y="0.5" width="${width - 1}" height="${height - 1}" rx="20" fill="${bg}" stroke="${border}" stroke-width="1" />
${images.join("\n")}
</svg>`;

  const png = renderPng(svg, width * 2);
  await Bun.write(outPath, png);
  console.log(`wrote ${outPath} (${width * 2}x${height * 2})`);
}

async function main() {
  await mkdir("assets/brand", { recursive: true });

  const iconSvg = await Bun.file("assets/brand/icon.svg").text();
  await Bun.write("assets/brand/icon.png", renderPng(iconSvg, 256));
  console.log("wrote assets/brand/icon.png (256x256)");

  const glyphB64: string[] = [];
  for (const path of SHOWCASE_GLYPHS) {
    const raw = await Bun.file(path).text();
    const png = renderPng(raw, 168);
    glyphB64.push(`data:image/png;base64,${png.toString("base64")}`);
  }

  await renderGrid(glyphB64, "#FFFFFF", "#E2E8F0", "assets/showcase-light.png");
  await renderGrid(glyphB64, "#1E1F22", "#313338", "assets/showcase-dark.png");
}

main();
