<p align="center">
  <img src="assets/brand/icon.png" width="128" height="128" alt="Sillymoji icon">
</p>

<h1 align="center">Sillymoji</h1>

<p align="center"><strong>Geometric vector emoji set for Unicode 18.0.</strong></p>

<p align="center">
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-fa8536" alt="License: MIT"></a>
  <a href="package.json"><img src="https://img.shields.io/badge/version-0.1.0-ffbc30" alt="Version: 0.1.0"></a>
  <a href="docs/SILLYMOJI_DESIGN_SPEC_V1.md"><img src="https://img.shields.io/badge/Unicode-18.0-3b1a2e" alt="Unicode 18.0"></a>
</p>

<p align="center">Made by <a href="https://pinal.tech">Pinal Technologies</a></p>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/showcase-dark.png">
  <img src="assets/showcase-light.png" alt="Sillymoji showcase across smileys, people, animals, food, travel, activities, objects, symbols, and flags">
</picture>

Sillymoji is a cross-platform emoji set named for Silly Mountain in Pinal County, Arizona. Every glyph is generated deterministically as a lineless `128x128` SVG with `315°` upper-left key lighting, warm desert hue shifts (lemon to honey gold, with amber at the lower-right rim), and warm plum ink (`#3B1A2E`, zero pure black) so glyphs hold up at `16px` inline text and `128px` hero sizes on both light and dark surfaces.

## Catalog

| Directory | Scope | Glyphs | Included in default font |
| --- | --- | ---: | --- |
| `src/regular/` | Unicode 18.0 RGI across all 10 groups (`01-smileys-emotion` – `10-flags`) | `3,972` | Yes (`Sillymoji-COLRv1.ttf`, `sbix`, `CBDT`) |
| `src/preview/` | Unreleased RGI candidates (Emoji 19.0, UTC #189 `L2/26-237`) | `5` | Opt-in (`--with-preview`) |
| `src/extended/` | Opt-in non-RGI Unicode pictographs, game sets, symbols, and 1,098 ISO 3166-2 subdivision flags | `6,732` | Separate font (`Sillymoji-Extended-COLRv1.ttf`) |
| `src/extended-preview/` | Unreleased or draft extended-set candidates | `72` | Opt-in (`--with-preview`) |
| `src/web-only/` | Flags with no emoji sequence or ISO code: Somaliland, Northern Cyprus, South Ossetia | `3` | No font; web bundle only |

### Unicode 18.0 Groups (`src/regular/`)

| # | Group | Glyphs |
| --- | --- | ---: |
| `01` | Smileys & Emotion | `172` |
| `02` | People & Body (including Fitzpatrick & ZWJ sequences) | `2,430` |
| `03` | Components (skin & hair swatches) | `9` |
| `04` | Animals & Nature | `161` |
| `05` | Food & Drink | `132` |
| `06` | Travel & Places | `221` |
| `07` | Activities | `85` |
| `08` | Objects | `268` |
| `09` | Symbols | `224` |
| `10` | Flags | `270` |

## Build Fonts & Web Bundles

Requirements: [Bun](https://bun.sh) and Python 3.

```sh
bun install
bun run setup:fonts          # creates .venv with nanoemoji, picosvg, skia-pathops, resvg-cli, ninja
bun run build:fonts          # builds web bundle + COLRv1 + Extended COLRv1 + sbix + CBDT into dist/
```

Build individual targets or include preview candidates:

```sh
bun run build:fonts web
bun run build:fonts colrv1
bun run build:fonts extended
bun run build:fonts sbix cbdt
bun run build:fonts colrv1 --with-preview
```

### Build Deliverables (`dist/`)

| Output | Description |
| --- | --- |
| `dist/fonts/Sillymoji-COLRv1.ttf` | Vector `glyf` + `COLRv1` + `CPAL` + `GSUB` ligatures (`3,972` strict RGI glyphs, safe for system fallback) |
| `dist/fonts/Sillymoji-Extended-COLRv1.ttf` | `src/regular/` + `src/extended/` opt-in vector font with `cmap` format 14 UVS protection for text-default symbols |
| `dist/fonts/Sillymoji-sbix.ttf` | Apple `sbix` bitmap strikes at `32 / 64 / 128 / 256px` |
| `dist/fonts/Sillymoji-CBDT.ttf` | `CBDT`/`CBLC` bitmap strike at `128px` |
| `dist/web/svg/` | Whitespace-minified master SVGs |
| `dist/web/png/{32,64,128,256}/` | PNG strikes rendered via `resvg` |

## Regenerate & Verify SVGs

The Python scripts under `scripts/` are the source of truth; SVGs under `src/` are deterministic build outputs.

```sh
bun run build:smileys        # src/regular/01-smileys-emotion/
bun run build:people         # src/regular/02-people-body/
bun run build:world          # src/regular/03..08 (animals, food, travel, activities, objects, components)
bun run build:symbols        # src/regular/09-symbols/
bun run build:flags          # src/regular/10-flags/
bun run build:preview        # src/preview/
bun run build:extended       # src/extended/ (non-flag glyphs)
bun run build:subdivisions   # src/extended/10-flags/
bun run build:web-flags      # src/web-only/10-flags/
```

### Linting & Visual QA

```sh
bun run lint                                          # verify all 3,972 SVGs in src/regular/
bun run lint src                                      # verify every SVG across all four sets
bun run lint src/regular/01-smileys-emotion           # lint one group (or `src/preview`, `src/extended`)
bun run check:generated                               # regenerate everything and fail if src/ drifts from git
bun run inspect src/regular/01-smileys-emotion/1f979.svg   # 4x grid plate + light/dark 128/48/24/16px strip
bun run qa:parity                                     # CIE76 ΔE check between COLRv1 font and master SVGs
bun run build:showcase                                # regenerate assets/brand/icon.png & showcase grids
```

`lint-svg.ts` checks `viewBox="0 0 128 128"`, the `4px` transparent bleed guard at `128px`, full-stem ID namespacing (`s<stem>-*`), broken/duplicate IDs, `<clipPath>` XOR hazards, `<filter filterUnits="userSpaceOnUse">`, pure-black and neutral-gray bans, opaque outer strokes, and eyebrow/lid rules.

## Design Specification

- [Master Design Specification](docs/SILLYMOJI_DESIGN_SPEC_V1.md): grid, optical keylines, lighting rig, 9 canonical shaders, facial anatomy, category rules, and QA gates.
- [Color Tokens](tokens/palette.json): locked Fitzpatrick skin ramps, hair swatches, wardrobe accents, and warm-plum ink values.
- [Preview Set](src/preview/README.md), [Extended Set](src/extended/README.md), and [Extended Preview](src/extended-preview/README.md): staging rules and worklists.

## Repository Layout

```text
sillymoji/
├── assets/                   # brand icon and README showcase renders
├── docs/                     # SILLYMOJI_DESIGN_SPEC_V1.md
├── tokens/                   # palette.json
├── src/
│   ├── regular/              # Unicode 18.0 RGI master SVGs (01..10)
│   ├── preview/              # unreleased RGI staging (Emoji 19.0)
│   ├── extended/             # opt-in non-RGI emojis & subdivision flags
│   └── extended-preview/     # unreleased extended-set staging
├── scripts/                  # SVG generators, linter, visual loop, font compiler
├── AGENTS.md                 # engineering & SVG authoring rules for contributors/agents
├── CHANGELOG.md              # release history
├── LICENSE                   # MIT License
└── package.json              # scripts & dependencies
```

## License & Attributions

Sillymoji is released under the [MIT License](LICENSE).

- Select script, CJK, and technical symbol outlines in `src/extended/` (mahjong/xiangqi labels, runes, Egyptian hieroglyphs, Sutton SignWriting, and CJK badges) are extracted from Google Noto fonts licensed under the [SIL Open Font License 1.1](https://openfontlicense.org/).
- Traced subdivision flag geometry in `scripts/flags/subdiv_traced.json` is derived from public-domain and Wikimedia Commons reference flags.
