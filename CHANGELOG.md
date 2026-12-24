# Changelog

All notable changes to Sillymoji are recorded here.

## [Unreleased]

## [0.1.1] - 2026-12-23

### Emoji
- **Climbers are seen from the side, looking up from the ground:** all 18 climbing emojis (`1f9d7`, every skin tone and gender) show the person in profile on a tall, thick rock wall that narrows toward the top, with hands and feet on coloured holds and a rope running up to an anchor.

## [0.1.0] - 2026-12-23

First release.

### Emoji
- **Unicode 18.0 RGI catalog (`src/regular/`, 3,972 SVGs):** every RGI emoji across the ten Unicode groups, drawn on a `128x128` grid with the locked honey-gold tokens in `tokens/palette.json`.
  - Every group is reviewed against `docs/QUALITY_RUBRIC.md` and drawn to stay readable at `16px` on light and dark backgrounds.
  - Surfaces are matte, shaded by colour from the upper left. Only glass, metal, gems, ice, and water carry a shine.
  - Flags wave without distorting their emblems: discs, stars, crests, and lettering keep their true shape. Canada's maple leaf, the maps of Cyprus and Kosovo, and the Arabic lettering on Iraq and Saudi Arabia use real outlines.
  - Globes and the map of Japan use real coastlines.
  - Swimmers, golfers, and water polo players differ between the neutral, woman, and man versions.
- **Emoji 19.0 preview (`src/preview/`, 5 SVGs):** candidates from UTC #189 (`L2/26-237`): eyes looking right, ornate bottle, orchid, vulture, and inukshuk.

### Extended set
- **Opt-in extended set (`src/extended/`, 6,732 SVGs):** non-RGI Unicode characters in the same style, shipped as a separate font so system fallback stays strict RGI.
  - 1,098 ISO 3166-2 subdivision tag flags, traced from reference files. Regions with no flag that could be confirmed are left out.
  - Game sets: chess and fairy chess, xiangqi, shatranj, playing cards, tarot, mahjong, dominoes, dice, and draughts. The tarot trumps (`1f0e0`–`1f0f5`) show the themes Unicode lists, such as life stages, seasons, and times of day, instead of the occult names.
  - Complete or near-complete symbol blocks: Miscellaneous Symbols, Dingbats, Ornamental Dingbats, Miscellaneous Technical, Arrows, Geometric Shapes, Alchemical Symbols, Musical Symbols, Enclosed Alphanumerics, Enclosed CJK, CJK Compatibility, Letterlike Symbols, Control Pictures, Symbols for Legacy Computing, Braille, Sutton SignWriting, I Ching, Tai Xuan Jing, Phaistos Disc, and Leibnizian operators.
  - Six Windows 10 cat sequences as `1f431-200d-*`: ninja, astro, dino, hacker, hipster, and stunt cat.
  - Every sign in Currency Symbols, Number Forms (fractions and Roman numerals), Supplemental Arrows-A, Runic, and Counting Rod Numerals, plus 59 Egyptian hieroglyphs.
  - Regional indicator letters `🇦–🇿` as letter tiles, so a lone or unpaired indicator renders instead of falling back to another font.
- **Extended preview (`src/extended-preview/`, 72 SVGs):** Unicode 19.0 candidates accepted at UTC #189, drawn to match the proposal charts: the Belarusian ruble sign, two alchemical symbols, Leibniz letterlike and miscellaneous symbols, and the Leibnizian Ambiguous Signs block.

### Fonts and web
- **Web-only flags (`src/web-only/`, 3 SVGs):** Somaliland, Northern Cyprus, and South Ossetia have no emoji sequence or ISO code, so they ship as `flag-<name>` SVG and PNG files in the web bundle and are not in any font.
- **Font and web builds (`bun run build:fonts`):** `Sillymoji-COLRv1.ttf`, `Sillymoji-Extended-COLRv1.ttf`, `Sillymoji-sbix.ttf`, `Sillymoji-CBDT.ttf`, and minified SVG plus `32/64/128/256px` PNG web bundles in `dist/`. Preview sets are included only with `--with-preview`.
- **Incremental builds:** compiled glyphs are cached by content in `.build/cache` and shared between fonts, so a rebuild only touches edited glyphs. `--clean` rebuilds from scratch.
- **Font revision follows `package.json`:** `0.1.0` is stored as `0.100`, the closest form OpenType allows.

### Tooling and docs
- **Generators:** deterministic Python generators in `scripts/` build every SVG, with selective regeneration by code point.
- **QA tooling:** SVG linter (`bun run lint`) for bleed, colour, ID, clip-path, and face rules; a 4x diagnostic plate with light and dark size strips (`bun run inspect`); hero-face eye measurements (`bun run audit:eyes`); and a `COLRv1` CIE76 parity check against the master SVGs (`bun run qa:parity`).
- **Design documentation:** the master specification (`docs/SILLYMOJI_DESIGN_SPEC_V1.md`) for grid, lighting, shaders, colour ramps, anatomy, and build gates, and a quality rubric (`docs/QUALITY_RUBRIC.md`) of 20 review rules with an audit-first process for group-wide passes.
