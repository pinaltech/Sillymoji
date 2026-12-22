# Extended Set (Opt-In Non-RGI Unicode)

Opt-in full-color Sillymoji assets for select non-RGI Unicode characters (Spec §27.2):

- **Subdivision flags (`10-flags/`, 1,097 SVGs):** ISO 3166-2 tag-sequence flags (`1f3f4-e00..-e007f`), built with `bun run build:subdivisions` (`scripts/flags/gen_subdiv.py`).
- **Non-RGI pictographs, game sets, and symbols (`01-smileys-emotion/` through `09-symbols/`, 2,311 SVGs):** Chess and fairy chess pieces, playing cards, mahjong tiles, dominoes, tarot trumps, xiangqi, dice, classic dingbats, retro arcade sprites, runes, hieroglyphs, I Ching, Braille, SignWriting, and more, built with `bun run build:extended` (`scripts/extended/gen.py`).

## Isolation & Build

- Layout mirrors `src/regular/`: `<NN-group>/<stem>.svg`, with ZWJ and skin-tone stems under `<NN-group>/sequences/` (subdivision tag flags stay flat in `10-flags/`).
- Never compiled into the default `Sillymoji-COLRv1.ttf` so monochrome prose/UI symbols are not hijacked in system fallback.
- Compiled into `dist/fonts/Sillymoji-Extended-COLRv1.ttf` via `bun run build:fonts extended`, with `scripts/font/uvs.py` binding any text-default characters that have a valid `FE0F` sequence through `cmap` format 14.

## Commands

```sh
bun run build:extended               # regenerate non-flag extended SVGs
bun run refit:extended               # refit 4px bleed guard into scripts/extended/fit.json
bun run build:subdivisions           # regenerate subdivision tag flags
bun run lint src/extended            # run full SVG linter over src/extended/
```
