# AGENTS.md

Sillymoji: geometric vector emoji set for Unicode 18.0 by Pinal Technologies. Deterministic Python generators build master `128x128` SVGs; Bun/TypeScript tooling lints, inspects, and compiles OpenType `COLRv1`, `sbix`, `CBDT`, and web bundles.

## Design Spec & Tokens

- **Master specification:** `docs/SILLYMOJI_DESIGN_SPEC_V1.md` is normative for grid, lighting, shaders, color ramps, anatomy, font compilation, and QA gates.
- **Never read the spec whole.** List sections with `rg -n '^## ' docs/SILLYMOJI_DESIGN_SPEC_V1.md`, then read only the section you need:
  - `§02` grid, keylines, safe zones, camera rigs
  - `§03` lighting rig (`315°` upper-left), the shine rule (glass and metal only) and the 9 material shaders
  - `§04` locked color ramps
  - `§05` & `§14` hero vs. secondary faces, eyes, eyebrows, mouths, tears, smileys
  - `§12` renderer compatibility (`resvg` / `COLRv1` / `picosvg` hygiene)
  - `§13` flags kit & heraldry simplification
  - `§15` People & Body actors, dark-skin separation, hand & full-body anatomy
  - `§16` generator architecture & output routing
  - `§19–§26` category addenda (Symbols, Objects, Travel, Activities, Animals, Food)
  - `§27` preview & extended sets (`src/preview/`, `src/extended/`, `src/extended-preview/`)
  - `§29` font build (`COLRv1` pre-processor, `sbix`, `CBDT`, parity gate)
- **Quality rubric:** `docs/QUALITY_RUBRIC.md` lists the review rules (`R1`–`R22`) that make a finished glyph look wrong: soft organic corners, eye size, attached parts, wrapping props, and so on. Use it for every critique and for group-wide audits.
- **Color tokens:** `tokens/palette.json` holds the locked face, eye, mouth, skin, hair, wardrobe, and ink hex ramps. Generators read it; do not hard-code token hexes.

## Layout

```text
sillymoji/
├── assets/                   # brand icon (assets/brand/icon.{svg,png}) & README showcase PNGs
├── docs/                     # SILLYMOJI_DESIGN_SPEC_V1.md
├── tokens/                   # palette.json (locked color ramps)
├── src/
│   ├── regular/              # strict Unicode 18.0 RGI catalog (3,972 SVGs across 01..10)
│   ├── preview/              # unreleased RGI candidates (Emoji 19.0; 5 SVGs)
│   ├── extended/             # opt-in non-RGI Unicode emojis & subdivision flags (6,732 SVGs)
│   ├── extended-preview/     # unreleased/draft extended-set candidates
│   └── web-only/             # flags without a code point; web bundle only, never in a font (3 SVGs)
├── scripts/
│   ├── tools/                # lint-svg.ts, svg-loop.ts, bbox.ts, build-fonts.ts, build-showcase.ts, sheet.py, qa_people.py, review.py (before/after sheets, escape check, fast lint, parallel regeneration)
│   ├── lib/                  # refit.py (shared 4px bleed-guard refit engine), tokens.py (hero-face values from palette.json), shine.py (which surfaces shine)
│   ├── font/                 # setup.sh, build.py (cached font compiler), glyphs.py, prep_colr.py, blur.py, fast_*.py, uvs.py, parity.py, requirements.txt
│   ├── smileys/              # gen.py, gen_anchors.py, gen_lane_A/B.py, gen_1f923.py, hands.py (hands on faces), lib_lane_A/B.py
│   ├── people/               # gen.py, core.py, skeleton.py (jointed hand, poses as angles), light.py (edge light), front_lane_B.py (standing people and pairs), hands.py, lane A/B builders
│   ├── world/                # gen.py, objlib.py, reg.py, fit.json, activities/, animals/, food/, objects/, travel/
│   ├── symbols/              # gen.py, symlib.py, pics.py, reg.py, groups/
│   ├── flags/                # gen.py, flaglib.py, emblem.py, heraldry.py, gen_core.py, gen_lane_A/B.py, gen_fix.py, gen_subdiv.py, fetch_commons.py, trace_*.py and retrace*.py (subdiv_traced.json, charges.json), ref/
│   ├── preview/              # gen.py, glyphs.py, worklist.txt, fit.json
│   └── extended/             # gen.py, extract.py, fit.json, worklist*.txt, waves/, data/
├── dist/                     # gitignored build outputs (fonts/, web/, qa/)
├── .build/                   # gitignored nanoemoji/picosvg staging
└── .venv/                    # gitignored Python font toolchain
```

**Output routing:** single-code-point stems go in `src/<set>/<NN-group>/<stem>.svg`. Stems containing `200d` or a skin-tone modifier (`1f3fb`–`1f3ff`, with a hyphen) go in `src/<set>/<NN-group>/sequences/<stem>.svg` (except subdivision tag flags, which sit flat in `10-flags/`). `src/preview/`, `src/extended/`, and `src/extended-preview/` mirror `src/regular/`.

## Scripts & Commands

Generators are the source of truth; SVGs are deterministic build outputs. Always edit the generator and re-run it rather than hand-patching generated SVGs.

| Command | What it does |
| --- | --- |
| `bun run lint [path]` | Lint SVGs (default `src/regular`, or e.g. `bun run lint src`, `src/regular/01-smileys-emotion`, `src/preview`, `src/extended`) |
| `bun run check:generated` | Re-run every generator and fail if `src/` differs from git (the CI `generated` job) |
| `bun run audit:eyes [dir]` | Measure hero-face eyes against rubric `R1`, smallest first (default `src/regular/01-smileys-emotion`) |
| `bun run inspect <file.svg>` | Render 4x diagnostic grid plate + light/dark `128/48/24/16px` strip (`scripts/tools/svg-loop.ts`) |
| `bun run build:smileys` | Regenerate `src/regular/01-smileys-emotion/` (`scripts/smileys/gen.py`) |
| `bun run build:people` | Regenerate `src/regular/02-people-body/` (`scripts/people/gen.py`) |
| `bun run build:flags` | Regenerate `src/regular/10-flags/` (`scripts/flags/gen.py`) |
| `bun run build:symbols` | Regenerate `src/regular/09-symbols/` (`scripts/symbols/gen.py`) |
| `bun run build:world` | Regenerate groups 03–08 (`scripts/world/gen.py`); `bun run refit:world` updates `fit.json` |
| `bun run build:preview` | Regenerate `src/preview/`; `bun run refit:preview` updates `fit.json` |
| `bun run build:extended` | Regenerate `src/extended/` non-flag glyphs; `bun run refit:extended` updates `fit.json` |
| `bun run build:subdivisions` | Regenerate `src/extended/10-flags/` subdivision tag flags (`scripts/flags/gen.py --lane subdiv`) |
| `bun run build:web-flags` | Regenerate `src/web-only/10-flags/` (`scripts/flags/gen.py --lane web`) |
| `bun run fetch:subdivisions` | Fetch & trace Wikimedia Commons flags (needs `SILLYMOJI_CONTACT=...` and `.venv`) |
| `bun run setup:fonts` | Create `.venv` with `nanoemoji`, `picosvg`, `skia-pathops`, `fonttools`, `resvg-cli`, `ninja` |
| `bun run build:fonts [targets]` | Build `web`, `colrv1`, `extended`, `sbix`, `cbdt` into `dist/`; add `--with-preview` to include preview sets; unchanged glyphs come from `.build/cache`, `--clean` rebuilds from scratch |
| `bun run qa:parity` | Gate 7: CIE76 ΔE comparison between `dist/fonts/Sillymoji-COLRv1.ttf` and master SVGs |
| `bun run build:showcase` | Regenerate `assets/brand/icon.png` and `assets/showcase-{light,dark}.png` |

Every generator domain exposes a unified `python3 scripts/<domain>/gen.py` CLI supporting selective regeneration (e.g., `python3 scripts/world/gen.py 1f355`, `python3 scripts/people/gen.py 1f44d`, `python3 scripts/people/gen.py --lane B --group hands`, `python3 scripts/smileys/gen.py 1f603 1f923`, `python3 scripts/flags/gen.py 1f1ef-1f1f5`).

## Non-Negotiable SVG Invariants

1. **Canvas & bleed:** `viewBox="0 0 128 128"`, live safe zone `8..120`, optical trim `4..124`. The `4px` perimeter (`< 4` and `> 124`), including all blur tails, must stay 100% transparent.
2. **Colors:** Zero pure black (`#000000`, `black`, `rgb(0,0,0)`) and zero neutral gray (`S < 8%, L < 85%`). Master ink is warm plum `#3B1A2E`. White shapes separate on `#FFFFFF` via periwinkle hems (`#C5CCE6` / `#A7B2DB`).
3. **Lineless & internal shadows:** No opaque outer contour strokes (§12.7) and no whole-emoji exterior drop shadows (§12.8). Grounding shadows are internal, warm, soft, and clipped to the receiving surface.
4. **Lighting:** Fixed `315°` upper-left key light everywhere. When mirroring left/right poses, flip geometry only—never flip light direction or catchlights. Only glass, gems, metal, ice and loose water get an upper-left shine; everything else is matte (`scripts/lib/shine.py`).
5. **ID & renderer hygiene:** Prefix every `<defs>` ID with the full file stem (`s<stem>-*`), no duplicate IDs, no broken `url(#...)` refs. Every `<filter>` declares `filterUnits="userSpaceOnUse" x="0" y="0" width="128" height="128"`. Every `<clipPath>` has at most ONE drawable child (`resvg` XORs multiple children; use a `<mask>` for unions). Never use `<text>`, `<image>`, `<style>`, or `<use>` inside `<clipPath>`.
6. **Faces:** Eyebrows always come in a pair (2 capsules) or not at all (`eyebrow-pair`). Never combine a lidded eye stroke (`sm-lid`) with eyebrows (`lid-with-brows`). Secondary faces (People/Family) use Tier-4 plum ovals with two small highlights and slim brows, never halos (§5.2).

## SVG Authoring Workflow

You are a precision vector illustrator and SVG engineer. Never guess raw Bézier coordinates blindly—plan geometry mathematically, construct forms from simple primitives and boolean masks, and verify every output visually before finishing.

### 1. Mandatory Spatial Plan (Before Writing Any SVG / Generator Geometry)
Before writing SVG geometry, write a brief `<spatial_plan>` block covering:
1. **Canvas & Keyline:** `viewBox="0 0 128 128"`, live safe zone (`8..120`), bleed guard (`4px`), and keyline class (§02).
2. **Primary Landmarks & Coordinates:** Explicit `(x, y)` centers, radii, and bounding boxes for every major part.
3. **Proportions & Clearances:** Explicit gaps, overlaps, and aspect ratios.
4. **Z-Order Stack:** Back-to-front layer list, noting which layers cast contact shadows onto which receiving layers.
5. **Lighting Direction:** Fixed `315°` upper-left key light, bottom bounce placement, and shine only on glass or metal.

### 2. Primitives & Boolean Composition First
1. **Prefer primitives over freehand `<path>`:** Compose transformed `<circle>`, `<ellipse>`, `<rect rx="...">`, and `<polygon>` shapes instead of long multi-segment cubic Bézier strings.
2. **Use boolean composition (`<mask>` & `<clipPath>`):**
   - **Union:** Overlapping `#FFFFFF` primitives inside a `<mask>`, painted with one unified gradient `<rect>` (zero internal seams).
   - **Subtraction:** `#FFFFFF` base followed by `#000000` cutouts inside a `<mask>`.
   - **Containment:** Clip highlights, shadows, and markings to a single-child `<clipPath>` (or `<mask>` for multi-shape unions).
3. **When `<path>` is allowed:** Short, single-purpose curves (1–3 `Q` or `C` commands max) calculated from your `<spatial_plan>` anchors.

### 3. Mandatory Visual Feedback Loop
You are NOT done after writing the first draft. After every SVG or generator edit:
1. **Render:** Run `bun run inspect <file.svg>` (`scripts/tools/svg-loop.ts`) to produce the diagnostic plate (4x zoomed `16px` grid + `#FFFFFF` / `#1E1F22` `128/48/24/16px` strips) and check bbox/bleed/XOR diagnostics.
2. **Inspect & critique honestly:** View the rendered PNG—not the XML—and check:
   - *Silhouette:* Reads unmistakably at `16px` and `48px` without a label?
   - *Anatomy / proportions:* Anything disconnected, stiff, lumpy, or misaligned on the `16px` grid?
   - *Depth & separation:* Internal soft shadows? Light shapes separate on `#FFFFFF` and dark shapes on `#1E1F22`?
   - *Artifacts:* Clipped blur tails, gaps, XOR notches, or seams?
   - *Rubric:* Does it pass every rule in `docs/QUALITY_RUBRIC.md`? Name failures by rule ID.
3. **Iterate:** Fix exact coordinates/primitives, regenerate, and re-render until every check passes (minimum 1 revision pass; cap at 4 passes unless asked for more).

## Before Finishing

```sh
bun run lint <touched-dir>     # fast: bleed guard, colors, IDs, clipPath XOR, outer-stroke, brows
bun run inspect <touched.svg>  # visual check on light/dark at 128/48/24/16px
```

- Treat `[WARN]` lines from lint (rubric rules) as review items: fix them or say why the glyph is an exception.
- For a pass over a whole group, follow the audit-first process in `docs/QUALITY_RUBRIC.md`: list failures, get approval, then fix shared helpers before single glyphs.
- When changing shared hand/body helpers (`scripts/people/skeleton.py`, `hands.py`, `core.py`, `rig_lane_B.py`), regenerate the whole affected group and spot-check `1f3ff` on `#1E1F22` (§15.5 F).
- When changing `scripts/font/*.py` or `scripts/tools/build-fonts.ts`, run `bun run build:fonts colrv1` and `bun run qa:parity`.

## Don't

- Hand-edit generated SVGs in `src/` without updating their Python generator.
- Give `src/web-only/` flags invented code points or add them to a font.
- Bundle `src/extended/` or `src/preview/` into the default `Sillymoji-COLRv1.ttf` (system fallback must stay strict RGI).
- Use `#000000`, `black`, `rgb(0,0,0)`, or desaturated neutral gray (`S < 8%, L < 85%`).
- Put multiple drawable shapes or `<use>` inside a `<clipPath>`.
- Edit `bun.lock` or `.venv/` by hand.
- Commit `scripts/flags/commons_src/`, `dist/`, `.build/`, `.svg-loop/`, or `fun/`.
- Push or create releases unless explicitly asked.

## Code Comments & Writing Style

### Code Comments
- **Explain *why*, never *what*.** Do not narrate code (`# increment counter`, `# build path`). Comment only non-obvious geometry workarounds, renderer quirks, or spec constraints.
- **Keep comments sparse.** No section banners (`# === Helpers ===`), no inline change narration, and no repeating what names already say.
- **No docstrings on internal helpers.** Skip JSDoc/docstrings on private functions or small utilities.

### No AI-Speak (Docs, Commits & Replies)
- **Ban AI buzzwords.** Avoid *delve, seamless, effortlessly, streamline, elevate, empower, unlock, robust, leverage, comprehensive,* and *crucial*.
- **Avoid robotic phrasing.** Skip "Not just X — it's Y" constructions, excessive em-dashes, filler adverbs (*simply, easily, seamlessly*), and overly polite openers (*"Great!", "Feel free to..."*).
- **Default to brevity.** Cut throat-clearing, hedging, and redundant adjectives. If a word adds no information, delete it.

## Commits & Changelog

Conventional Commits in plain voice: `fix(hands): keep folded thumb inside palm contour on 1f44a`. Until v0.1.0 ships, `CHANGELOG.md` describes what the first release contains (under `## [0.1.0]`), not changes between commits. After that, user-facing changes go under `## [Unreleased]`: **bold one-line summary**, then what changed.
