# Emoji 19.0 — unreleased RGI candidates (preview)

Source: ESR Report for UTC #189 (L2/26-237), §2 — recommendations for Unicode 19.0 (five emoji: four characters + one RGI sequence).

| Stem | Emoji | CLDR short name | Group / subgroup | Proposal | Generator |
| --- | --- | --- | --- | --- | --- |
| `02-people-body/sequences/1f440-200d-27a1` | 👀➡️ | eyes looking right | People & Body / body-parts | L2/26-269 | `scripts/people/bodyparts_lane_B.py` `eye_ball()` (gaze mirrored; catchlights stay upper-left) |
| `05-food-drink/1fa7f` | ornate bottle | ornate bottle | Food & Drink / food-prepared | L2/26-270 | `scripts/preview/glyphs.py` |
| `04-animals-nature/1facb` | orchid | orchid | Animals & Nature / plant-flower | L2/26-271 | `scripts/preview/glyphs.py` |
| `04-animals-nature/1faca` | vulture | vulture | Animals & Nature / animal-bird | L2/26-272 | `scripts/preview/glyphs.py` |
| `06-travel-places/1f6da` | inukshuk | inukshuk | Travel & Places / place-other | see note | `scripts/preview/glyphs.py` |

Notes
* Code points and names are taken verbatim from the report and are provisional until Unicode 19.0 is final. The report lists the inukshuk proposal as L2/26-272 (same as vulture), which looks like a typo.
* The report also asks CLDR to rename 👀 `1f440` to "eyes looking left"; the existing `src/regular/02-people-body/1f440.svg` already glances left.
* Layout mirrors `src/regular/` (Spec §11.3 / §16): `<NN-group>/<stem>.svg`, ZWJ → `<NN-group>/sequences/`. 👀➡️ is filed under People & Body / body-parts, where Unicode (and `src/regular/02-people-body/1f440.svg`) puts 👀. When 19.0 ships, move each file into the same `src/regular/<group>/` path.

Regenerate (deterministic): `bun run build:preview` · refit bleed guard: `bun run refit:preview` · lint: `bun run lint src/preview`.
