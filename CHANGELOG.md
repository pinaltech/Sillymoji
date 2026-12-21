# Changelog

All notable changes to Sillymoji are recorded here.

## [Unreleased]

First release.

### Added
- **Unicode 18.0 RGI catalog (`src/regular/`, 3,972 SVGs):** every RGI emoji across the ten Unicode groups, drawn on a `128x128` grid with the locked desert-sunset tokens in `tokens/palette.json` and built by deterministic Python generators in `scripts/`.
- **Emoji 19.0 preview (`src/preview/`, 5 SVGs):** candidates from UTC #189 (`L2/26-237`): eyes looking right, ornate bottle, orchid, vulture, and inukshuk.
- **Opt-in extended set (`src/extended/`, 6,516 SVGs):** non-RGI Unicode characters in the same style, shipped as a separate font so system fallback stays strict RGI.
  - 1,109 ISO 3166-2 subdivision tag flags.
  - Game sets: chess and fairy chess, xiangqi, shatranj, playing cards, tarot, mahjong, dominoes, dice, and draughts.
  - Complete or near-complete symbol blocks: Miscellaneous Symbols, Dingbats, Ornamental Dingbats, Miscellaneous Technical, Arrows, Geometric Shapes, Alchemical Symbols, Musical Symbols, Enclosed Alphanumerics, Enclosed CJK, CJK Compatibility, Letterlike Symbols, Control Pictures, Symbols for Legacy Computing, Braille, Sutton SignWriting, I Ching, Tai Xuan Jing, Phaistos Disc, and Leibnizian operators.
  - Regional indicator letters `🇦–🇿` as letter tiles, so a lone or unpaired indicator renders instead of falling back to another font.
- **Extended preview (`src/extended-preview/`, 72 SVGs):** Unicode 19.0 candidates accepted at UTC #189: the Belarusian ruble sign, two alchemical symbols, Leibniz letterlike and miscellaneous symbols, and the Leibnizian Ambiguous Signs block.
- **Font and web builds (`bun run build:fonts`):** `Sillymoji-COLRv1.ttf`, `Sillymoji-Extended-COLRv1.ttf`, `Sillymoji-sbix.ttf`, `Sillymoji-CBDT.ttf`, and minified SVG plus `32/64/128/256px` PNG web bundles in `dist/`. Preview sets are included only with `--with-preview`.
- **QA tooling:** SVG linter (`bun run lint`) for bleed, colour, ID, clip-path, and face rules; a 4x diagnostic plate with light and dark size strips (`bun run inspect`); hero-face eye measurements (`bun run audit:eyes`); and a `COLRv1` CIE76 parity check against the master SVGs (`bun run qa:parity`).
- **Design documentation:** the master specification (`docs/SILLYMOJI_DESIGN_SPEC_V1.md`) for grid, lighting, shaders, colour ramps, anatomy, and build gates, and a quality rubric (`docs/QUALITY_RUBRIC.md`) of 17 review rules with an audit-first process for group-wide passes.
