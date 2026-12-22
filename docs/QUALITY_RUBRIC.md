# Sillymoji Design Quality Rubric

The spec (`SILLYMOJI_DESIGN_SPEC_V1.md`) says how glyphs are built. This file says what makes a finished glyph look wrong, written as general rules so one fix can be applied across the whole set. Every rule comes from review feedback on real glyphs; the stems in the "Seen in" column are the cases that produced it.

Each rule has an ID. Cite it in critiques, commit messages and audit lists (`R4: 1f9b6 last toe floats outside the foot`).

## How to use this file

**Audit before fixing.** For a group-wide pass, do not fix as you go:

1. Render contact sheets of the group at `48px` and `16px` on `#FFFFFF` and `#1E1F22` (`scripts/tools/sheet.py`), and run `bun run lint <dir>` for the automated warnings.
2. Score every glyph against the rules below. Write one line per failure: `rule, stem, what is wrong, likely cause (glyph or shared helper)`. Change nothing yet.
3. Hand the list to the user for approval. They may strike items that are intentional.
4. Fix shared helpers first (one helper change can fix dozens of glyphs), then single glyphs, using the render loop in `AGENTS.md`.
5. Finish with a before/after contact sheet and lint.

**Single-glyph work** still checks every rule during the critique step of the `AGENTS.md` loop.

**Adding a rule.** When the same kind of complaint shows up twice, add a row: a general rule, a number or yes/no test where possible, and the stems it came from. Prefer extending an existing rule over adding a near-duplicate.

**Verified by:** `lint` = automated in `bun run lint` (warnings never fail the build); `inspect` = look at the `bun run inspect` 4x plate; `sheet` = compare against neighbours on a contact sheet.

## Rules

### Faces

| ID | Rule | Test | Seen in | Verified by |
| --- | --- | --- | --- | --- |
| R1 | Eyes are big enough to read at `16px`. | Open lens: width ≥ `14%` of the face diameter and area ≥ `2%` of the face area. Closed arcs, chevrons and line eyes span ≥ `21%` of the face width. Reference: `1f600` (`15.2%`, `3.4%`). `bun run audit:eyes` prints every face. | general feedback; first run flagged `1f47b 1f649 1f64a 1f978 1fae3` (fixed) | lint (`R1 eye-size`) |
| R2 | One dark bar per eye, and brows come in pairs or not at all. | Spec §5.2, §5.3. A lid stroke under a brow reads as double eyebrows. | `1f63c 1f606 1f60f 1fae3 1f613 1fae4` | lint (`eyebrow-pair`, `lid-with-brows`) |
| R3 | Features sit where the face expects them. | Eyes level within `1px` and mirrored about `x=64` unless the expression is asymmetric. The feature group is centred on the head, not dropped low. Halos and whites stay inside the lens (§14.1). A wink arc is smaller than the open lens and sits high: apex `~0.35·ry` above the lens centre, chord ≈ lens width, ink `r 2.8` (`wink_eye()`, §14.2). Closed-eye pairs use the same smaller scale in place (§14.2). | `1fae1` salute face too low; brand icon right eye too low, then too low and too big; `1f609 1f618 1f61c` wink too big; closed-eye pairs too heavy; white overlapping eyes | inspect |
| R4 | Small features that carry identity stay legible. | Noses, snouts and mouths on animals and creatures are at least `~10%` of the head width so they survive `16px`. | `1f98a` fox nose too small | sheet |

### Form and silhouette

| ID | Rule | Test | Seen in | Verified by |
| --- | --- | --- | --- | --- |
| R5 | Organic shapes have no hard corners. | Fruit, food, animals, bodies and plants: no corner on the outer silhouette with a radius below `6px` at `128px`. Tips (berry bottoms, ears, leaves) end in a rounded nose with near-horizontal tangents, never a point. | `1f353` strawberry sides too sharp | inspect |
| R6 | Nothing looks cropped. | No straight edge on the silhouette longer than `~40%` of the glyph width unless the real object has one (boxes, flags, screens). Rounded objects show their real top and side profile. | `1f3ae` controller top cut off; `1f974` right eye cut off | inspect, sheet |
| R7 | Proportions match the real object and the rest of the set. | Aspect ratio of the real thing (a guitar is longer than wide). Figures match the slimness of other figures and show the whole body when other platforms do. | `1f3b8` guitar squished, then stretched; `1f46f` bunny figures too wide | sheet |
| R8 | Repeated natural elements vary. | Strands, leaves, seeds and crumbs differ in size, angle and tint. No row of identical clones. | `1f35d` spaghetti strands uniform | inspect |

### Construction

| ID | Rule | Test | Seen in | Verified by |
| --- | --- | --- | --- | --- |
| R9 | Every part is attached to what it belongs to. | Ears leave the head tangentially from inside it (§14.3). Fingers and toes root inside the palm or foot. A tongue comes out of the mouth cavity, a thermometer out of the lips, a zipper pull sits on its track, a hat sits on the crown and hair comes out from under it. A thumb flows into the heel of the palm with no bump at the wrist, and a cuffed hand has a wrist inside the sleeve. No visible seam or floating gap at the join. | cat ears; `1f9b6` toe; `1f910` zipper; `1f92a` tongue; `1f912` thermometer; `1f973` party hat; `1f574` legs converge; `1f3cc` cap and hair; `1f44b 1f590 270b` bump beside the wrist | inspect |
| R10 | Overlaps follow physical depth, and accidental overlaps are gone. | Teeth sit inside the lips; a tongue never crosses the teeth or lips; a thumb never covers the base of its own hand; fork tines meet the handle at the same width. A "no" slash sits in front of the icon it blocks. Toppings sit on top of what they top. | `1f62c 1f601` teeth; `1f626 1f627 1f628 1f629` tongues; `1f62b` lines through lips; `1f90c` thumb over palm; `1f35d` fork and sauce; `1f51e 1f6ad 1f4f5` slash | inspect |
| R11 | Real gaps are open; continuous things stay continuous. | Separate fingers show a gap or a shading seam (`≥ 1.5px`), including the OK-sign loop. Holes are transparent (doughnut, between fork tines). Water, fog and clouds that should be one mass have no holes. | `270c` fingers merged; `1f44c` fingers touching; `1f369` no hole; `1f3ca` gaps in the water; `1f636-200d-1f32b` cloud too thin | inspect |
| R12 | Props wrap the form they sit on. | Bandages, masks, hats, straps and fillings follow the curve of the head, heart or shell. Straps go around the edge, not across the face. A comet's tail wraps the head of the comet. | `1f915` bandage; `1f637` mask; `1f9de` genie hat; `2764-200d-1fa79` heart bandage; `1f32e` taco filling; `2604` comet | inspect |
| R13 | Liquids come from a source and hug the surface. | Tears start under the eye, sweat at the hairline, drool at the mouth corner, each as one stream that follows the skin (§5.4b). No floating sticker drops. | `1f602 1f630 1f975 1f924` | inspect |

### Meaning and materials

| ID | Rule | Test | Seen in | Verified by |
| --- | --- | --- | --- | --- |
| R14 | The glyph shows its name and is correct. | Hand poses must be physically possible. Symbols match their official geometry. Real objects, not toy versions. The defining trait is visible at `16px` (woozy looks woozy, the melting face pools downward, the fog covers the mouth). | `2623` biohazard; `26a5` split; `1f52b` toy gun; `1f44c` impossible pose; `1f974 1fae0` | sheet |
| R15 | One material, one shader. | The same material (skin, finger tubes, metal, glass) is shaded the same way in every glyph. Highlights follow the form; no decorative shine shapes. | `270a` vs `1faf5` shading; OK-sign finger shading; `1f48e` V-shaped shine | sheet |
| R16 | Meaningful props are big enough. | Hearts, Zzz, sweat and similar props read at `16px`. Props never shrink the face below scale `0.88` (§14.2). | `1f970 1f63b 1f618 1f60d` hearts too small | sheet |
| R17 | No accidental readings. | At `16px` and `48px`, check that no part reads as an unintended face, body part or suggestive shape. | `270a` thumb placement | sheet |
