// usage: bun scripts/tools/bbox.ts file.svg ...   -> JSON {stem: [minx,miny,maxx,maxy]} of non-transparent pixels @128px
import { Resvg } from "@resvg/resvg-js";
import { basename } from "node:path";
const out: Record<string, number[]> = {};
for (const file of process.argv.slice(2)) {
  const svg = await Bun.file(file).text();
  const { pixels, width, height } = new Resvg(svg, { fitTo: { mode: "width", value: 128 }, font: { loadSystemFonts: false } }).render();
  let x0 = width, y0 = height, x1 = -1, y1 = -1;
  for (let y = 0; y < height; y++) for (let x = 0; x < width; x++) {
    if (pixels[(y * width + x) * 4 + 3]! > 0) { if (x < x0) x0 = x; if (x > x1) x1 = x; if (y < y0) y0 = y; if (y > y1) y1 = y; }
  }
  out[basename(file, ".svg")] = [x0, y0, x1, y1];
}
console.log(JSON.stringify(out));
