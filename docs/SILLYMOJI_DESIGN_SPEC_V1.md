# SILLYMOJI v0.1.0 — Master Design System & Unicode 18.0 Specification
**Document ID:** `SILLYMOJI_DESIGN_SPEC_V1.md`  
**Version:** `v0.1.0` *(Design System & Implementation Specification — see Part II, Sections 11–29)*  
**System Title:** **Sillymoji** *(Temporary Working Title — Named for Silly Mountain, Pinal County, Arizona)*  
**Organization:** Pinal Technologies *(Sibling Product Architecture to Picacho)*  
**Target Standard:** Unicode Standard 18.0 / UTS #51 (`3,972` RGI Sequences & Components in `src/regular/`) + Unreleased RGI Staging (`src/preview/`) + Opt-In Extended Sets (`src/extended/`, `src/extended-preview/`)  
**Canonical Anchor Specimen:** `U+1F979` — Face Holding Back Tears (`1f979.svg`); the shared honey-sphere code below is quoted from `1f97a.svg`, whose sphere and `<defs>` are identical  
**Master Authoring Canvas:** `128 × 128` Scalable Vector Grid (`viewBox="0 0 128 128"`)  
**Production Targets:** Master SVG Source, OpenType `COLRv1` Vector Color Fonts (`Sillymoji-COLRv1.ttf`, `Sillymoji-Extended-COLRv1.ttf`), `sbix` / `CBDT` Bitmap Fallbacks (`32px`, `64px`, `128px`, `256px`), Optimized Web/UI Bundles

---

## 01. Brand Manifesto, Visual DNA & Competitive Positioning

Digital communication lives inside fast, dense interfaces—chat bubbles, reaction pills, notification badges, and inline prose—yet the emotions people reach for are warm, tactile, and deeply human. Most emoji systems force an uncomfortable trade-off: flat vector sets remain legible at `16px` but feel sterile and emotionally thin at `48px`; hyper-rendered 3D clay sets feel charming at hero sizes but turn rubbery, noisy, or detached from sharp UI typography in small inline text.

**Sillymoji** is Pinal Technologies' original, cross-platform emoji language designed to bridge that divide. Rooted in the sunlit desert warmth of Pinal County—where light shifts cleanly across golden hour from lemon through honey into amber rather than collapsing into gray—Sillymoji combines **pure geometric vector discipline** with **silky, non-aggressive multi-hue lighting**.

### The Six Foundational Pillars

1. **Pure Geometric Discipline Over Organic Wobble:** Every hero face is built on an exact mathematical circle (`cx="64" cy="64" r="56"`). Every closed stroke is a precision rounded capsule; every container badge is a controlled superellipse; every secondary human head is a clean vertical oval (`rx/ry ≈ 0.81–0.83`). Form comes strictly from light, color temperature, and clean proportion—never from hand-drawn contour distortion.
2. **Silky, Non-Aggressive Multi-Hue Volume:** We never darken a hue toward black or muddy gray, and we never suffocate shapes with harsh dark rim shading. A yellow face moves from clear yellow (`#FFE75E`) through honey gold (`#FFD53A`) and marigold (`#FFBC30`), reaching amber (`#FF9F2E` → `#FA8536`) only at the lower-right rim, with a soft gold bottom bounce (`#FFD04A`). This exact temperature-shifted logic governs every color family in the catalog.
3. **Lineless Silhouettes with Whisper-Soft Internal Grounding:** Outer contour outlines and floating whole-emoji drop shadows are banned across all `3,972` glyphs (see §12.7–12.8). Shapes separate from both `#FFFFFF` light-mode and `#121212` dark-mode surfaces through calibrated perimeter color shifts (warm amber on yellow faces, cool periwinkle-lavender gradient hems on white objects). Internal features sit physically on their parent volumes via soft, warm chromatic contact shadows (`stdDeviation="1.6"` at `16%–22%` opacity, clipped to the receiving surface)—never hard jagged ledges or neutral gray drop shadows.
4. **Warm Plum-Aubergine Ink (Zero Pure Black):** `#000000` is forbidden across the entire library. Eyebrows, closed eyes, closed mouths, and dark graphic accents are rooted in deep warm plum (`#3B1A2E` / `#26111F`); hero eye lenses and mouth cavities use the warmer cocoa-plum and wine ramps in §4.2. Hero curved lines (eyebrows, closed eyes, closed mouths) are constructed as closed rounded capsules with a **clipped, softly feathered dusty-plum upper-ridge sheen** (`#8C5978`, `stdDeviation="1.15"`), making every stroke read like smooth sculpted ceramic rather than a flat wire.
5. **Context-Aware Detail Scaling (Hero Faces vs. Secondary Subjects):** Detail density must match focal role. When a face *is* the emoji (Smileys & Emotion), it earns full glossy eye lenses, translucent lower-crescent halos, dual specular catchlights, and plump sculpted mouths. When a face is *not* the main subject (Family, People, Professions, Scenes), the geometry deliberately simplifies: heads become more oval, eyes shed halos and catchlights to become clean minimal plum ovals, and mouths thin into refined strokes so multi-figure scenes stay serene and readable at `16px`.
6. **Graphic Clarity Under Extreme Compression:** Every single glyph is engineered to communicate its emotional polarity or object identity inside `200ms` at `16px`, while rewarding close inspection at `48px–128px` with smooth caustics, subtle specular rims, and crisp negative-space choreography.

### Competitive Positioning Matrix

| Design Axis | Sillymoji v0.1.0 (Pinal Tech) | Microsoft Fluent UI (3D) | Apple Color Emoji | Google Noto Color Emoji |
| --- | --- | --- | --- | --- |
| **Rendering Medium** | Pure vector SVG / `COLRv1` with wide `userSpaceOnUse` gradients and strictly budgeted feathering | Pre-rendered 3D soft-clay meshes with subsurface scatter | High-detail skeuomorphic raster renders | Flat / lightly shaded bold graphic vectors |
| **Shading Temperament** | Silky, non-aggressive warm hue shifts; warm luminous cores; tinted ground bounce | Soft matte-plastic 3D shading with heavier ambient occlusion | Single-hue value darkening with airbrushed dark edges | Minimal two-tone fills; occasional hard shadow planes |
| **Feature Ink & Eyes** | Warm plum (`#3B1A2E`) with clipped feathered top-ridge sheen; tiered eye detail (oversized glossy amber-caustic ovals with lower-crescent rims on hero faces → minimal clean ovals on People) | Dark brown/black 3D orbs; stark opaque white sclera rings; single glossy gray-white highlight | Near-black features; photorealistic textures and dense micro-details | Flat dark brown (`#422B0D`) shapes; minimal gloss depth |
| **Open-Mouth & Expressive Craft** | Clean inner-framed plum lip seam, slim inset tooth bar, smooth single-arch tongue; open-ended upward closed eyes; unified bottom tear pools | Plump clay mouths; occasional exaggerated brow hooks | Detailed teeth/tongues that can read busy at small sizes | Graphic flat cavities; instant readability |
| **Small-Size Legibility (`16px`)** | Crisp vector silhouette, clean inter-feature gaps, context-scaled detail on People | Soft clay edges can haze slightly in dense inline text | Micro-textures muddy below `20px` | Strong `16px` clarity, lower tactile warmth at `48px+` |

---

## 02. Spatial Architecture, Master Grid & Camera Rigs

Every glyph across all ten Unicode groups shares one standardized mathematical coordinate system so a sentence mixing smileys, families, food, symbols, and flags locks into one coherent optical baseline.

### Master Canvas & Safe-Zone Topology

* **Coordinate System:** `viewBox="0 0 128 128"`, origin top-left `(0, 0)`, mathematical center `(64, 64)`. Round all path values to `0.01–0.1px` precision.
* **Primary Live Zone (`112 × 112`):** `8px` inset on all four sides (`x: 8..120`, `y: 8..120`). Every circular face, spherical ball, globe, clock, and standard circular fruit fills this exact footprint (`r = 56`).
* **Optical Overflow Trim Zone (`120 × 120`):** `4px` inset on all four sides (`x: 4..124`, `y: 4..124`). Reserved strictly for protruding accessories and fluid extensions—bottom tear pools (`y` down to `123.6`), cowboy hats, halos, horns, tall buildings, wide vehicles, and narrow diagonal tools—so irregular silhouettes achieve equal optical weight to a `112px` sphere.
* **Sacred Bleed Guard (`4px` Perimeter):** Coordinates `< 4` and `> 124` (including all Gaussian blur tails) must remain `100%` transparent across all `3,972` assets so font compilers and UI clip boxes never shave anti-aliased edges.

### Optical Keyline Matrix (Equal Visual Weight Normalization)

A `112 × 112` square carries `~27%` more pixel mass than a `112px` circle. Every silhouette class maps to its calibrated optical keyline:

| Silhouette Class | Target Footprint | Coordinate Bounds | Corner / Edge Treatment | Representative Emojis |
| --- | --- | --- | --- | --- |
| **Hero Circular Faces & Spheres** | `112 × 112` (`r = 56`) | `x: 8..120`, `y: 8..120` | Pure mathematical circle (`r = 56`) | Smileys, sports balls, moons, globes, peach |
| **Square / Container / Badges** | `98 × 98` (`87.5%` scale) | `x: 15..113`, `y: 15..113` | `rx="20–22"` smooth superellipse | Keycaps, zodiac tiles, gift box, calendar, swatches |
| **Vertical / Tall Objects** | `84 × 118` | `x: 22..106`, `y: 5..123` | `10px–16px` rounded caps | Lighthouse, rocket, bottle, phone, candle |
| **Horizontal / Wide Objects** | `118 × 84` | `x: 5..123`, `y: 22..106` | `10px–16px` rounded caps | Cars, trains, sunglasses, clouds, waving flags |
| **Diagonal / Dynamic Objects** | `114 × 114` (`45°` axis) | `x: 7..121`, `y: 7..121` | `8px–14px` rounded tips | Pickle, meteor, pencils, wrenches, net, guitars |
| **Faces with Headwear / Liquid Overflow** | Base `r = 52–56` + prop | Total inside `4..124` | Base circle may shift `+4px` Y for tall hats | Loudly crying pool, cowboy, halo, party face |
| **Multi-Person & Family Scenes** | `106 × 110` aggregate | `x: 11..117`, `y: 10..120` | Oval heads + curved torso bases | Family ZWJ sets, couples, people holding hands |

### Locked Camera Projection Standards

To prevent conflicting spatial languages inside one keyboard picker, every Sillymoji glyph uses exactly one of three camera projections:

1. **Front-Orthographic Hero (`0°` Elevation — ~70% of Catalog):** Straight-on elevation with zero linear perspective distortion. Volume is communicated entirely through studio light roll-off, rim bounce, and overlapping depth shadows. Mandatory for **all Smileys, People busts, Families, Hand gestures, Animal faces, Symbols, Keycaps, and Flags**.
2. **Gentle 3/4 Tabletop Tilt (`18°` Elevation, `20°` Left Yaw — ~20% of Catalog):** Slight friendly overhead tilt revealing both the hero top plane (toppings, foam, keyboard, roof) and the front-left side wall (catching our `315°` key light). Used for **Food & Drink, Luggage, Furniture, Architecture, Boats, and Boxed Objects**.
3. **Clean Left-Facing Side Profile (~10% of Catalog):** Graphic side silhouette facing **left** (honoring Unicode's default directional standard for vehicles, trains, walking/running people, and full-body animals). Explicit right-facing ZWJ sequences (`U+27A1`) flip posture geometry horizontally while **keeping lighting locked to `315°` upper-left**.

### Multi-Scale Legibility Standards

| Render Size | Scale Factor | Primary Stroke Floor (`128px` Master) | Minimum Landmark Gap | Acceptance Standard |
| --- | --- | --- | --- | --- |
| **`16px`** *(Inline Chat / Reactions)* | `0.125×` | `5.8px–7.2px` hero strokes (`0.73–0.90px` rendered), `4.7px` for closed eyes; brows: §5.3; `2.0px–2.2px` secondary smiles | `12px` between major hero landmarks; skin visible between brow and eye, except in anger | Instant silhouette and emotion recognition without dark features fusing |
| **`24px`** *(Messaging / Picker)* | `0.1875×` | `3.5px–4.5px` secondary structural elements (`0.66–0.84px` rendered) | `6px` between sub-elements | Honey-to-amber transition, soft bottom bounce, dual catchlights, and pool glints read cleanly |
| **`48px–128px`** *(Jumbo / Hero UI)* | `0.375×–1.0×` | `1.2px–2.5px` specular bevels, fracture lips, and meniscus ripples | Full multi-layer craft | Feathered ridge sheens, translucent socket halos, amber eye caustics, and warm contact shadows feel silky and tactile |

---

## 03. Studio Lighting Rig & The 9 Canonical Material Shaders

Every glyph in Sillymoji sits inside one shared desert-studio cyclorama. Light direction never rotates per object and never mirrors between left and right features.

### The Unified Three-Point Lighting Rig

1. **Primary Key Light (`315°` Upper-Left, `35°` Frontal Elevation):** Sets the focal center of every primary radial gradient (`fx="44" fy="28"` on `128×128`), anchors the shine on glass and metal (the material rule below), drives the large upper-left oval catchlight on every hero eye and glossy drop, and pushes all grounding contact shadows subtly down-right (`+0px–1.2px` X, `+1.3px–1.8px` Y).
2. **Broad Frontal Warm Fill (`270°` Overhead):** Keeps the central expression zone bright, cheerful, and saturated—eliminating heavy mid-face terminator bands or aggressive dark shading rings.
3. **Chromatic Ground Bounce (`180°` Bottom Rim / `135°` Secondary Specular):** A luminous floor reflection wrapping the bottom `16%–22%` contour of every volume (soft gold `#FFD04A` on yellow faces, hot rose `#FF78A8` on red hearts, periwinkle `#9CA8FF` on blue water, mint-aqua `#5CEAD4` on foliage) and generating the smaller lower-right circular bounce catchlight inside glossy eyes.

### The Material Rule: Shine Belongs to Glass and Metal

An upper-left shine is any pale hotspot, crown bloom, gloss ellipse, glare stroke, or top bevel glow. Only these surfaces carry one:

* **Metal:** gold, silver, steel, tin, bronze, foil, cutlery.
* **Glass, gems, and ice:** lenses, windows, screens, bulbs, bottles, drinking glasses, diamonds, ice cubes, soap bubbles, and the pearl in an oyster.
* **Loose water:** tears, sweat, and free droplets keep their glints (Shader 3).

Everything else is matte: faces, skin, hair, fur, food, fruit, cloth, paper, plastic, paint, ceramic, balls, badges, and flags. A matte volume starts at its *core* colour, darkens toward the lower right, and keeps its bottom bounce. Eye catchlights (Shader 2) and the ink ridge (Shader 4) are features, not shine, and stay.

`scripts/lib/shine.py` holds the rule. `shines(ramp, stem)` decides by ramp name, with a list of coloured glass and metal emojis and a list of emojis that use a metal ramp only for its colour. `matte(stops)` removes the hotspot from a gradient. In the ramp tables of §4 the *Highlight* column is painted at the focal point only on surfaces that shine; flat accents (`flat=True`) still run highlight → core → falloff.

### The 9 Canonical Material Shaders

#### Shader 1: Silky Matte-Satin Organic *(Hero Faces, Hearts, Hands, Fruits, Smooth Animals)*

Built as a **2-pass pure-gradient clipped stack** (zero blur filters on the body silhouette):

* **Pass A — Wide Directional Base Volume:** Single `gradientUnits="userSpaceOnUse"` radial gradient (`cx="52" cy="42" r="84" fx="44" fy="28"` on a `r=56` circle) transitioning through 6 stops, the first two equal so no hotspot shows, with zero aggressive dark outer wrap.
* **Pass B — Velvety Bottom Bounce:** Clipped radial ellipse at the bottom perimeter (`cx="66" cy="116" rx="46" ry="20"`) with a bounding-box gradient (`50% 50% r=50%`), peaking at `55%` on yellow and `65%–72%` in the other families' bounce hues, and fading cleanly to `0%` before colliding with lower facial features.
* **No crown pass.** The bounce must use bounding-box units, on every volume and not only the face sphere (hearts, clouds, creatures, bubbles, lips, props): a user-space circle wider than its ellipse is cut off mid-fade and leaves a visible edge. Give shallow glows a taller ellipse instead of a cut one, so they keep their strength. Check pale and wide shapes at `400px`, where the edge shows most.

#### Shader 2: Wet Glossy Lens *(Hero Expressive & Friendly Eyes, Gems, Glass Orbs)*

* **Pass A — Cocoa-Plum Base:** Vertical linear gradient (`46% 0%` → `54% 100%`) from espresso (`#2E1420`) through `#43202B` and `#6E3434` into chestnut (`#A2573F`). Animal eyes use the same four stops (`RAMPS["eye"]` in `scripts/world/animals/kit.py`), and animal tongues use the §4.2 coral ramp.
* **Pass B — Clipped Lower-Third Caustic:** Inset radial ellipse (`cy = eye_cy + 10.3px` on oversized eyes; `+7.0px` on standard eyes) glowing in amber (`#E08A55` at `46%–54%` → `0%`).
* **Pass C — Fresnel Edge Vignette:** Clipped radial rim (`0%` through `76%` → `#2A0E18` at `36%` at `100%`) trapping the internal caustic inside a crisp dark glassy edge (used on oversized eyes).
* **Pass D — Dual Unblurred Specular Catchlights:** Hard-edged upper-left tilted oval (`-20°` to `-22°`, `#FFFFFF` `96%` → `#FFF4EA` `86%`) + smaller circular lower-right bounce dot (`#FFFDF8` at `86%–90%`). Never blur catchlights and never mirror them horizontally.

#### Shader 3: Wet Glossy Liquid & Pools *(Tear Waterfalls, Tear Pools, Sweat, Rain, Waves)*

* **Pass A — Warm Cheek Cast Shadow:** Duplicate liquid path offset `translate(1.2 1.8)`, clipped to the receiving surface, filled in chromatic shadow (`#C94563` at `22%`, `blur stdDeviation="1.6"`).
* **Pass B — Unified Liquid Volume:** Single seamless `userSpaceOnUse` gradient from pale ice-cyan (`#B0F3FF` at `96%`) through sky-cerulean (`#3DBBFF`) and electric cobalt (`#2B6AF0`) to deep indigo-blue (`#3C46C9`).
* **Pass C — Surface Plane, Ripples & Glints:** On horizontal pools, layer a clipped radial top-lit puddle surface (`#B8F6FF` at `62%`), a soft periwinkle bottom lip bounce (`#9CA8FF` at `52%`), fine concentric splash ripple ellipses (`#E0FBFF` at `62%`, `1.3px`), vertical ribbon sheens (`2.8px` down streams), and crisp curved horizontal specular glints (`#FFFFFF` at `86%–92%`).

#### Shader 4: Clipped Feathered Tubular Ink *(Hero Eyebrows, Closed Hero Eyes, Closed Hero Mouths)*

Engineered specifically to eliminate broken diagonal stroke gradients, pasted-wire highlight lines, and jagged unblurred shadow ledges:

* **Pass A — Soft Grounding Shadow:** Centerline stroke shifted `+1.6px–1.7px` Y underneath in chromatic shadow (`#C46A1E` on yellow skin, `#1E4B9E` over blue tears, `#C2661F` near the lower cheek, cool periwinkle on white, otherwise a dark shade of the surface's own colour) at `22%` opacity with `feGaussianBlur stdDeviation="1.6"`.
* **Pass B — Closed Capsule Geometry:** Construct the rounded-cap arc as a true closed `<path>` capsule (two parallel offset quadratic Beziers joined by exact semicircle `<A>` endcaps) filled solid `#3B1A2E`, and register the identical path as a `<clipPath>`.
* **Pass C — Clipped Feathered Upper-Ridge Sheen:** Inside the capsule `<clipPath>`, stroke an offset upper-edge curve (`-1.8px` to `-2.2px` upward along the normal) in lighter dusty plum (`#8C5978` at `58%` opacity, width `~40%` of capsule diameter) feathered with `feGaussianBlur stdDeviation="1.15"`. Clipping traps the feather cleanly inside the silhouette so rounded caps and diagonal curves shade uniformly with zero bleed.

#### Shader 5: Translucent Socket Halo *(Under Oversized & Friendly Hero Eyes)*

* Offset an ellipse slightly down behind each eye (`+1.7px` Y on oversized eyes; `+0.8px` Y on standard eyes), cushioned behind by a `14%–16%` warm grounding ellipse (`#C8741C`, `blur 1.6`).
* Fill with a vertical linear gradient (`0%` opacity through `36%–45%` → `#FFF6D8` at `28%–34%` → `#FFFBEC` at `62%–76%`). Creates soft puppy-dog separation without copying stark opaque white sclera stickers.
* **Normative:** The halo is a **thin lower crescent only**, never visible on the sides of the eye (§14.1).

#### Shader 6: Flat Fractures *(Cracking Face, Broken Heart, Cracked Shell and Stone)*

* **Shape:** a jagged fissure, widest at the edge or break it grows from and narrowing to a point inside the part. It starts past that edge and is clipped to the part, so its root is cut flush. Small cracks may be an even-width stroke (`🐣 🪦`).
* **Colour:** one flat dark tone. Use plum ink `#3B1A2E` where the face features are plum ink (`1faeb`), otherwise the dark end of the part's own ramp. No gradient, no lit groove lip, no tint to set pieces apart.
* **Exception:** hearts may show a pale edge along the main break (`💔 ❤️‍🩹`), where it stands for the cut face of a thick object. Hairline cracks that branch from the break have none.

#### Shader 7: Matte Hardware & Molded Polymer *(Electronics, Cameras, Tools, Furniture, Vehicles)*

* Clean `135°` linear face gradients with hue-shifted deep crevices (`#2E1E3D` or `#5A658A`) along lower-right undersides. Screens always glow with soft sky or sunset gradients—never flat black. On a wide flat pane the bounce is a band along the bottom edge, never an isolated warm spot inside the pane, which reads as a stain (`📺 🖥`).

#### Shader 8: Brushed & Specular Metal *(Medals, Trophies, Keys, Swords, Coins, Utensils)*

* High-contrast 4-stop diagonal `135°` linear gradients alternating champagne/pure-white specular bands, rich metallic core (`#FFCF38` gold / `#D4DDF2` silver), a crisp dark reflection band (`#A64E29` / `#5C678F`), and a warm peach or cool sky bounce edge. Round metal parts use the radial volume with its highlight stop, a crown bloom, and a soft glare stroke.

#### Shader 9: Plush, Hair & Self-Lit Emissives

* **Plush, Hair & Foliage:** Smooth scalloped lobes built from overlapping circular arcs (never spiky micro-tufts). Shade the overall volume with a `315°` directional radial gradient, cast a soft `16%–18%` chromatic forehead/seam shadow (`blur 0.9`). No sheen ribbon.
* **Self-Lit Emissives (`🔥 ⭐ ⚡ 🪋`):** Invert luminance—bright `#FFFCE0` core radiating outward through `#FFE03D` and `#FF832B` to a hot translucent `#FF4545` / `#FF6BA6` edge, with zero dark drop shadow behind it and optional outer glow (`<= 28%` opacity) strictly inside `4..124`.

---

## 04. Complete Color System & Reusable Token Architecture

Every color stop across all `3,972` emojis derives from these locked token tables. Pure black (`#000000`) and desaturated mid-grays (`S < 8%`, `L < 85%`) are strictly prohibited.

### 4.1 Primary Yellow Honey Sphere Ramp (Canonical Hero Face)

Source: `face` in `tokens/palette.json`, read through `scripts/lib/tokens.py`. The same six base stops shade yellow hands and People skin.

| Token | Hex | Stop / Opacity | Structural Role |
| --- | --- | --- | --- |
| `--face-yellow` | `#FFE75E` | `0%–26%` (base sphere) | Clear yellow core |
| `--face-honey` | `#FFD53A` | `54%` (base sphere) | Honey-gold mid-curvature turn |
| `--face-marigold` | `#FFBC30` | `76%` (base sphere) | Cheek & side marigold falloff |
| `--face-amber` | `#FF9F2E` | `91%` (base sphere) | Lower-right amber transition |
| `--face-amber-edge` | `#FA8536` | `100%` (base sphere) | Outer lower-right edge |
| `--face-bounce` | `#FFD04A` | `0%` (`0.55` opacity) | Soft gold bottom ambient bounce |
| `--face-bounce-mid` | `#FFC440` | `50%` (`0.26` opacity) | Bounce falloff (ends in `#FFB733` at `0`) |
| `--face-shadow-warm` | `#C46A1E` | `16%–22%` (`blur 1.6`) | Grounding contact shadow for brows/closed eyes/hair |
| `--face-shadow-lower` | `#C2661F` | `16%–22%` (`blur 1.6`) | Grounding contact shadow for mouths & lower tears |
| `--face-shadow-eye` | `#C8741C` | `14%–16%` (`blur 1.6`) | Grounding ellipse behind open eyes |
| `--face-blush` | `#FF5E8A` | `0%` (`0.38–0.46` opacity) | Soft radial cheek blush bloom |

### 4.2 Feature Ink, Eyes, Mouths, Halos & Tears Ramp

| Token | Hex | Role | Usage |
| --- | --- | --- | --- |
| `--eye-rim` | `#2A0E18` | Deepest Fresnel / shadow | Outer eye vignette (`36%`); under-teeth cast shadow (`32%`) |
| `--eye-espresso` | `#2E1420` | Espresso | Top `0%` stop of hero glossy eyes |
| `--eye-cocoa` | `#43202B` | Cocoa-plum | `50%–52%` stop in glossy hero eyes |
| `--ink-plum-top` | `#26111F` | Deep espresso-plum | Secondary open mouths, small graphic accents, and animal markings |
| `--ink-lip-seam` | `#3F1824` | Crisp inner lip frame | `2.6px` clipped framing stroke around open grinning mouths |
| `--ink-plum-base` | `#3B1A2E` | Master feature ink | Primary fill for brows, closed eyes, closed mouths, secondary smiles |
| `--ink-eye-simple-top` | `#2D1324` | Secondary eye top | Minimal eye top stop for People/Family busts |
| `--ink-eye-simple-bot` | `#451F38` | Secondary eye bottom | Minimal eye bottom stop for People/Family busts |
| `--eye-russet` | `#6E3434` | Transitional russet | `80%–82%` stop in glossy hero eyes |
| `--eye-chestnut` | `#A2573F` | Chestnut base | `100%` lower stop in glossy hero eyes |
| `--eye-amber-glow` | `#E08A55` | Amber bloom | Inset lower-third eye caustic (`46%–54%` opacity, through `#A85A42`) |
| `--ink-ridge-sheen` | `#8C5978` | Dusty-plum ridge | Clipped feathered upper-ridge sheen on hero capsules (`58%`, `blur 1.15`) |
| `--halo-cream-soft` | `#FFF6D8` | Soft socket rim | Mid-stop (`28%–34%`) of lower hero eye halo |
| `--halo-cream-peak` | `#FFFBEC` | Bright socket lip | Bottom stop (`62%–76%`) of lower hero eye halo |
| `--catchlight-pure` | `#FFFFFF` | Primary specular peak | Upper-left eye catchlight (`96%`) & pool glints (`86%–92%`) |
| `--catchlight-warm` | `#FFF4EA` | Warm specular tail | Lower edge of primary catchlight (`86%`) & lower-right dot (`88%–90%`) |
| `--mouth-cavity-top` | `#35131F` | Open cavity top | Top stop of open grins & wailing mouths |
| `--mouth-cavity-mid` | `#5C1D2C` | Open cavity mid | Mid-stop of open grins & wailing mouths |
| `--mouth-cavity-bot` | `#8A2C38` | Open cavity floor | Warm wine lower mouth cavity |
| `--teeth-mid` | `#FFFBF4` | Ivory tooth body | `68%` stop of the tooth bar (from `#FFFFFF`) |
| `--teeth-low` | `#F3E2D6` | Ivory tooth shade | `100%` stop of the tooth bar |
| `--tongue-lit` | `#FFA595` | Tongue highlight | Upper-left sunlit tongue highlight |
| `--tongue-core` | `#FF7A72` | Tongue body | Core coral tongue tone |
| `--tongue-deep` | `#DB4A55` | Tongue edge | Deepened tongue lower perimeter |
| `--tear-ice` | `#B0F3FF` | Liquid highlight | Top stop of tear waterfalls & pool surface swell (`#B8F6FF`) |
| `--tear-sky` | `#3DBBFF` | Liquid body | Mid-upper glossy tear blue |
| `--tear-cobalt` | `#2B6AF0` | Liquid depth | Deep saturated waterfall & pool body |
| `--tear-indigo` | `#3C46C9` | Liquid base | Pool lower depth edge |
| `--tear-bounce` | `#9CA8FF` | Pool rim bounce | Periwinkle lower rim reflection along bottom puddle edge (`52%`) |

### 4.3 Light-Mode-Safe White & Neutral Object Ramp

White shapes (clouds, ghosts, standalone teeth and eyeballs, snowmen, rice, paper, doves) separate crisply on `#FFFFFF` UI without black or opaque outer outlines via cool periwinkle-lavender gradient hems:

| Token | Hex | Role | Usage |
| --- | --- | --- | --- |
| `--white-spec` | `#FFFFFF` | Pure highlight | Glare on glass and metal, upper teeth top |
| `--white-lit` | `#FAF9FF` | Warm pearl lit face | Primary `0%` lit volume on white objects |
| `--white-mid` | `#E9EBF6` | Soft alabaster body | Mid-tone (`52%` stop) |
| `--white-hem` | `#C5CCE6` | Periwinkle shadow hem | Side/lower curvature (`86%` stop) guaranteeing white-on-white contrast |
| `--white-rim` | `#A7B2DB` | Lavender-slate edge | Outer perimeter (`100%` stop) & subtle inset hems (`≤ 1.5px` at `24%–35%` opacity; see §12.7) |
| `--white-contact` | `#7E88B5` | Cool contact shadow | Grounding shadows cast onto white surfaces (`20%–28%`) |

### 4.4 Extended Multi-Hue Accent Ramps (All 11 Chromatic Families)

| Family | Highlight (`0%`) | Saturated Core (`35%`) | Hue-Shifted Falloff (`75%`) | Deep Rim (`100%`) | Ambient Bounce Glow |
| --- | --- | --- | --- | --- | --- |
| **Red** *(Hearts, Apples, Trucks)* | `#FFB58A` *(peach)* | `#FF5454` *(vermilion)* | `#C9164B` *(crimson-berry)* | `#9C1143` *(ruby)* | `#FF78A8` *(hot rose)* |
| **Orange** *(Tangerines, Foxes, Monarchs)* | `#FFE082` *(apricot)* | `#FF8C24` *(tangerine)* | `#E8502A` *(vermilion-orange)* | `#B82E42` *(terracotta)* | `#FF7388` *(coral-pink)* |
| **Green** *(Frogs, Pickles, Shirts)* | `#C8FA75` *(sunlit lime)* | `#3BD466` *(emerald)* | `#12A67C` *(jade-teal)* | `#0D696B` *(pine-teal)* | `#5CEAD4` *(mint-aqua)* |
| **Teal / Cyan** *(Waves, Gems)* | `#C4FFFF` *(ice-mint)* | `#29D4E8` *(turquoise)* | `#178CE0` *(cerulean)* | `#1D4BB8` *(deep ocean)* | `#70B8FF` *(sky-periwinkle)* |
| **Blue** *(Whales, Shirts, Sky)* | `#8CE6FF` *(glacier-aqua)* | `#2EA6FF` *(sky-blue)* | `#2B62F0` *(cobalt)* | `#2D32A6` *(indigo)* | `#858FFF` *(periwinkle)* |
| **Purple** *(Devils, Grapes, Shirts)* | `#E6BAFF` *(pastel lilac)* | `#9E5CFF` *(amethyst)* | `#6A32D9` *(royal violet)* | `#401C8C` *(indigo-plum)* | `#DE6BFF` *(orchid)* |
| **Pink** *(Blossoms, Shirts, Flamingos)* | `#FFD4E6` *(blush-cream)* | `#FF6EA6` *(bubblegum)* | `#DE3885` *(raspberry)* | `#9C1E63` *(deep berry)* | `#E87DFF` *(lavender-pink)* |
| **Brown / Wood** *(Bears, Chocolate)* | `#F2BE8A` *(honey-tan)* | `#BA7342` *(caramel)* | `#854434` *(cinnamon)* | `#54222D` *(espresso-plum)* | `#B85E6B` *(dusty rosewood)* |
| **Dark Slate** *(Cameras, Orcas, Tires)* | `#82759E` *(slate-lavender)* | `#4A3B61` *(dusk-aubergine)* | `#2E1E3D` *(plum-navy)* | `#1E1129` *(obsidian-plum)* | `#7A4E94` *(plum-violet)* |
| **Gold Metal** *(Medals, Crowns, Keys)* | `#FFFAD1` *(champagne)* | `#FFCF38` *(gold)* | `#E38D1E` *(amber-bronze)* | `#A64E29` *(copper)* | `#FF8C6B` *(warm peach)* |
| **Silver Metal** *(Cutlery, Swords, Robots)* | `#FFFFFF` *(mirror)* | `#D4DDF2` *(cool chrome)* | `#92A0C4` *(steel-periwinkle)* | `#5C678F` *(indigo-steel)* | `#B8C8F5` *(sky-silver)* |

### 4.5 Fitzpatrick Skin-Tone & Hair Ramps

| Skin Modifier | Highlight (`0%`) | Core (`35%`) | Falloff (`80%`) | Edge (`100%`) | Rim Bounce |
| --- | --- | --- | --- | --- | --- |
| **Default Yellow** | `#FFF29A` | `#FFE75E` | `#FFBC30` | `#FA8536` | `#FFD04A` |
| **`U+1F3FB` Light** | `#FFF1E6` | `#FFD6BA` | `#F0A38B` | `#D97E7B` | `#FFA3BA` |
| **`U+1F3FC` Medium-Light** | `#FFE3C7` | `#EDB58E` | `#CC8264` | `#B0615B` | `#EB8F9B` |
| **`U+1F3FD` Medium** | `#F2C499` | `#CF8F60` | `#A65E44` | `#874142` | `#D67682` |
| **`U+1F3FE` Medium-Dark** | `#CC8E66` | `#A1623F` | `#753B31` | `#592330` | `#B3586E` |
| **`U+1F3FF` Dark** | `#96624D` | `#6B3E33` | `#47212B` | `#301221` | `#8A405C` |

| Hair Swatch Ramp | Highlight (`0%`) | Mid Body (`38%`) | Shadow (`78%`) | Core (`100%`) | `sheen` Token (no ribbon, §03) |
| --- | --- | --- | --- | --- | --- |
| **Dark Espresso-Plum** *(lightened)* | `#80627C` | `#583754` | `#4F3350` | `#46304E` | `#A688A2` (`44%`) |
| **Warm Chestnut** | `#CF8E61` | `#94523A` | `#612D2B` | `#451C24` | `#E8AA7C` (`44%`) |
| **Golden Blonde** | `#FFF5A3` | `#F5C445` | `#CC812E` | `#964E29` | `#FFFCE0` (`50%`) |
| **Red / Ginger (`U+1F9B0`)** | `#FFAF66` | `#E05A2B` | `#B03235` | `#7D1E2E` | `#FFD4A3` (`48%`) |
| **Silver / White (`U+1F9B3`)** | `#FFFFFF` | `#E9EBF6` | `#B8C2E0` | `#8B96BD` | `#FFFFFF` (`60%`) |

---

## 05. Facial Architecture & The Context-Aware Detail Hierarchy

Sillymoji's expressive consistency relies on strict structural separation between **Hero Faces** (where the face *is* the entire emoji) and **Secondary Faces** (where people, families, or scenes are the subject).

### 5.1 Hero Face vs. Secondary Face Rulebook

| Feature | Hero Face (`😀 🥺 😭 😊 🫫`) | Secondary / Non-Hero Face (`👨‍👩‍👧‍👦 🧑 🧑‍🚀 👩‍⚕️`) |
| --- | --- | --- |
| **Head Silhouette** | Pure mathematical circle (`cx="64" cy="64" r="56"`, ratio `1.00`) | Elongated natural vertical oval (`rx/ry ≈ 0.81–0.83`; e.g., `17 × 21` adults, `15 × 18` children in group scenes) |
| **Eye Detail** | Full glossy lenses (amber caustics, lower-crescent halos, dual catchlights) or sculpted open-ended closed arcs | **Small glossy ovals:** 2-stop warm plum (`#2D1324` → `#74344F`) with **two small highlights**, a white oval at the upper left and a cream dot at the lower right. **No halos, no caustics.** Zombies (`🧟`) keep dull eyes |
| **Mouth Weight** | Plump `6.8px–7.4px` clipped beveled capsules (closed; a flat one centred at `y = 84` or `92`, since at `88` it smears over two pixel rows at `16px`) or richly framed D-cavities (open) | **Thinner, delicate smiles:** `2.0px–2.2px` round-capped solid `#3B1A2E` strokes in multi-person scenes (`2.8px–3.4px` on solo busts) |
| **Eyebrows** | Expressive clipped beveled capsules whenever emotion calls for them (weights: §5.3) | A pair of slim plum arches (`1.5` head units) on every person, omitted under glasses, masks and low brims, which are already a dark bar over the eye |
| **Ears & Neck** | Always omitted (clean floating sphere) | Included as soft lineless tinted ovals (`sfam-skin-ear`) and subtle curved collar shadows |

### 5.2 The Four-Tier Eye System

1. **Tier 1 — Oversized Expressive Hero Eyes (`🥺 🥹 😨`):** Plump vertical ovals (`rx="15" ry="16.5"`) centered slightly below equator (`cy="68.5"`, `14px` bridge gap). Framed underneath by the lower-crescent cream-pink halo (`#FFFBEC` at `76%`, §14.1), shaded cocoa-plum with `#E08A55` (`54%`) caustic + `#2A0E18` (`36%`) Fresnel rim, and finished with large `-22°` upper-left oval + lower-right dot catchlights. **Eyes with whites** (`😱 😳 🤪 🙄 🙀 👹 🫪`, `white_eye()` in `scripts/smileys/lib_lane_A.py`) set a smaller lens, without the halo, as the iris of a plain white oval (on `🫪` a round ball shaded along its whole rim): no outline, no hem, shaded only at the bottom or under an overlapping brow, with no visible line where the shade starts. The iris is whole, with white all round: cut by the edge with no lid over it, it looks like a clipping mistake. Only a brow may cover it (`👹`).
2. **Tier 2 — Standard Friendly Hero Eyes (`😀 🙂 🫫`):** Compact vertical ovals (`rx="8.6–8.8" ry="11.5–11.6"`, `cy="52–58.5"`). Subtle lower-crescent halo (`62%`), cocoa-plum base, amber lower glow (`46%`), and scaled dual catchlights (`rx="2.9" ry="3.7"` oval + `r="1.6"` dot).
3. **Tier 3 — Open-Ended Tubular Closed Hero Eyes (`😭 😊 😌`):** Built using the **Clipped Feathered Tubular Ink** recipe—clean, open-ended rounded-cap capsule arcs (never pinched into sharp almond tips, and never curling closed at the ends).
* *Differentiating Closed Eyes from Eyebrows:* When both appear together (as in `😭`), closed eyes remain unmistakably distinct from eyebrows through three simultaneous cues: (a) **sleeker stroke thickness** (`~4.7px` after the §14.2 closed-eye scale, vs. `6.6px` brows), (b) **symmetric upward arch (`⌒`)** spanning `~24px` over the eye socket vs. the angled, one-sided brows (`~23–25px`), and (c) **horizontal alignment** directly above the cheek/tear origin with `>= 10px` vertical breathing room below the brows.


4. **Tier 4 — Minimal Secondary Eyes (`👨‍👩‍👧‍👦 👩 👨 👧 👦`):** Vertical ellipses of `2.75 × 3.6` head units (`KINDS` in `core.py`; smaller on children) with a two-stop warm-plum gradient (`#2D1324` → `#74344F`), a white highlight at the upper left and a cream dot at the lower right (`Actor.eye()`). The highlights stay at the upper left of the canvas even on an upside-down head (`🤸`). Zero lower halos, zero caustics. Neutral people have one of three faces (`FACES`: level, arched or soft brows, each with its own smile), and two people in one picture never share one (`two_faces()`). Brows and mouths are `personFace` plum, darker on `🏾 🏿`.

#### Lid Line vs. Eyebrow: One Dark Bar Per Eye

Heavy-lidded and half-lidded eyes (`😒 😏 😔 😓 🤒 🤢 🤥 🫩`) can be built with an optional **lid stroke**: a plum capsule along the cut edge of the lens. That stroke uses the same ink, weight and curve as an eyebrow, so a lidded eye *with* brows above it reads as **double eyebrows**.

* **Faces that have eyebrows (`layer-eyebrows` present):** the lens is cut at the lid line with **no lid stroke** (`lid=False`). The brow itself is the dark bar and doubles as the lid; keep it directly above the cut (`~4px–10px`), angled to match the lid slope.
* **Faces with no eyebrows (`🥵`):** the lid stroke is allowed, because it is the only dark bar over the eye.
* **Never both.** If a face needs a visible lid line and brows, use a soft `#8C5978` shade along the lid edge (opacity `<= 34%`, no solid ink), never a second capsule.
* The catchlight on lidded eyes stays below the lid line (§14.1).

### 5.3 Eyebrow Curvature Taxonomy

Every eyebrow in Sillymoji is a single continuous quadratic Bezier (`Q`) converted to a closed rounded capsule of even weight with clipped upper-ridge sheen: about `5.6px` over dark eyes, `4.7px` over white eyes, none in ink over the dark rim of glasses (`🤓 🥸`), `7px` in anger (`😠 😡 😤 🤬 😈 👿 😾`). `😭` keeps `6.6px`, so that its brows differ from its closed eyes. Except in anger, a brow is lighter than the mouth line. Zero S-waves, zero tapered calligraphy tips, zero upturned outer hooks. **Border:** brows, eyes and mouth keep `8px` (scaled with the face) to the edge of every hero face; hands, tears, tongues and props may cross it. Shorten a brow before moving it in, or the pair reads as one bar; shorten an angry one from its outer end only, so that it still presses on the eye. `raised()`, `worried()` and `angry()` in `scripts/smileys/lib_lane_A.py` do this. `👹 👺` are exempt from weight and border.

**Pair Rule (mandatory):** Eyebrows always come as a matched **pair or not at all**. A single lone brow is banned—it reads as a missing feature. One-sided emotions (smirk `😏`, wry `😼`, woozy `🥴`) are expressed by *differentiating* the two brows (one raised arch + one lower flat/tilted brow, offset `>= 8px` vertically), never by deleting one. Glyphs whose eyes are squeezed into chevrons or closed arcs that occupy the brow zone (`😆 😂`) omit brows entirely. There are no exceptions: even hand-covered faces (`🫣`) keep both brows, with the covered side's brow riding just above the fingertips. `bun run lint` enforces exactly 2 brow capsules per `layer-eyebrows` (`eyebrow-pair`).

* **Pleading / Distressed (`🥺 😭 😟`):** Gentle **concave-up pleading scoop** (`╯` left, `╰` right)—outer end nearly horizontal (`~-11°`) rising smoothly toward the inner brow (`~-51°`), staying open and sympathetic rather than harsh vertical hooks.
* **Surprised / Raised (`😮 🤨`):** Classic **concave-down arch** (`╭` left, `╮` right) floating `8px–10px` above the eyes.
* **Determined / Angry (`😠 😤`):** Clean, straight-to-barely-curved inward diagonal (`╲` left, `╱` right) angled smoothly toward the nasal bridge.

### 5.4 Mouth Engineering & The Anti-Uncanny Standard

Open mouths are the #1 source of uncanny-valley artifacts in vector emoji design. Sillymoji enforces four hard rules for open grins (`😀 😃 😄 😁`):

1. **Clean D-Shape Cavity with Plum Lip Framing:** The mouth silhouette uses a gentle, happy downward-dipping upper curve (`Q 64.0 75.2` from `y=71.9` corners) sweeping into a deep friendly U-curve bottom (`y=103.8`). Always stroke the mouth path *inside* its own `<clipPath>` with `#3F1824` (`stroke-width="2.6"`) so the upper lip cleanly frames the teeth and prevents a pasted-denture look. Never put a pale white rim outside the mouth.
2. **Slim, Tucked Upper Tooth Bar:** Teeth sit recessed inside the upper mouth rim (`~6.5px` visible height, `#FFFFFF` → `#DDE3F3`) following the exact gentle smile curve, casting a soft `32%` `#1D0B17` shadow (`blur 1.1`) onto the cavity directly underneath. Never draw vertical tooth divider lines and never let teeth exceed `28%` of total mouth height. Clenched mouths (two tooth rows with a bite line: `😁 😬 🥶`) are the exception: they carry short, pale tooth ticks that touch neither the lip nor the bite line.
3. **Smooth Single-Arch Tongue:** Always use one clean, friendly rounded dome (`<ellipse cx="64" cy="102.8" rx="19.5" ry="10.4" />`), rising from the floor of the mouth where the lip line cuts it, shaded in warm coral (`#FFA595` → `#FF7A72` → `#DB4A55`). Never use double-humped heart/cleft tongue shapes or harsh floating white gloss spots inside the mouth.
4. **Wailing Open Mouth (`😭`):** Rounded vertical teardrop cavity (`25 × 25.5`, `x: 51.5..76.5`, `y: 76.4..102.0`) with a single smooth lower coral tongue dome (`rx="11.5" ry="7.6"`), leaving `~9px` chin clearance above bottom tear pools.

### 5.4b Cheek-Hugging Tears & Sweat (`😂 🤣 😹 😢 😿 🥲`; sweat `😅 😥 😓 😰 🥵`)

All single-eye and tears-of-joy tears (everything except the `😭` waterfall/pool and `🥹` brimming rims) are **integrated into the face, never floating stickers**. Each side is one continuous wet stream (Shader 3) that emerges from *under* the squeezed eye arc (tears layer sits beneath `layer-eyes`, so the lid overlaps the source), starts hair-thin (`~3px`) at the outer eye corner, curves outward along the cheek contour, and gradually swells into a single round bead (`r=5.4`) on the lower cheek, well clear of the mouth corners. One warm contact shadow grounds the stream on the skin, and one glint sits on the bead's upper-inner shoulder. No detached droplets, no overlapping drops, and the bead stays inside the face circle so no bleed reaches the `4px` guard. **Sweat** uses the same stream: it starts at the hairline and runs down the temple into a bead (`😅 😥 😰` right temple, `😓` left temple, `🥵` both temples plus forehead beads). A free-floating sweat drop anywhere on a face is a reject. The stream hugs the temple, and its root is either cut flush by the face outline or ends round at most `5px` inside it, never in a visible square cut; a stream that starts further in reads as a tear stuck on the face. `😱` shows fear with hands on the cheeks, not flying drops.

### 5.5 Tears & Bottom Pool Staging (`😭`)

* Tear waterfalls originate **cleanly behind the upward-arched closed eyes** (`y=56.8` curving up inside the eye thickness to `y=52.4`) with **zero eye-level swelling or bulges**.
* Both streams cascade straight down (`~13px` wide, `6.8px+` gap from the wailing mouth) and flare seamlessly into one **unified shimmering bottom tear pool** (`x: 13.5..114.5`, `y: 110.5..123.6`) sitting across the lower trim zone (`4..124`).
* Detail the pool with four crisp watery cues: top-lit puddle surface highlight (`#B8F6FF`), periwinkle bottom rim bounce (`#9CA8FF`), concentric splash ripples (`#E0FBFF`) where each stream meets the pool, and clean horizontal specular glints (`#FFFFFF`).

---

## 06. Complete Unicode 18.0 Category Art Direction (`3,972` Glyphs)

| # | Unicode 18.0 Group | Count | Primary Keyline & Projection | Dominant Shader Pairings |
| --- | --- | --- | --- | --- |
| **01** | **Smileys & Emotion** | `172` | `112×112` Circle / Front-Ortho | Matte-Satin Sphere + Glossy Lens + Clipped Tubular Ink + Flat Fractures |
| **02** | **People & Body** | `2,430` | `106×110` Oval Busts & Hands / Front-Ortho | Matte-Satin Skin + Hair Swatches + Minimal Tier-4 Eyes + Thin Smiles |
| **03** | **Components** | `9` | `98×98` Rounded Square (`rx=22`) | Skin & Hair Swatch Shaders |
| **04** | **Animals & Nature** | `161` | `112px` Heads / Left-Profile Bodies | Matte-Satin Organic + Scalloped Plush/Foliage + Glossy Eyes |
| **05** | **Food & Drink** | `132` | `18°` 3/4 Tabletop Tilt | Matte-Satin + Glass Caustics |
| **06** | **Travel & Places** | `221` | `118×84` Left Vehicles / `84×118` Tall Landmarks | Matte Hardware + Sky Glass + White Object Hem + Emissives |
| **07** | **Activities** | `85` | `112px` Balls / `98px–114px` Gear | Matte-Satin Spheres + Brushed Metal + Bold Graphic Pills |
| **08** | **Objects** | `268` | `45°` Diagonal Tools / `18°` Hardware | Matte Hardware + Glowing Screens + Brushed Metal + Glass |
| **09** | **Symbols** | `224` | `98×98` Rounded Badges (`rx=22`) | Satin Badge Ramps + Rounded Geometric White Pictograms |
| **10** | **Flags** | `270` | `116×84` Gently Waving Cloth | Official Heraldry + Shared Wave Shading + Periwinkle White Hem |
|  | **Total Unicode 18.0** | **`3,972`** |  |  |

### Group-by-Group Production Directives

1. **Smileys & Emotion (`172`):** Anchor every face on the shared honey sphere of the reference faces (`1f979`, `1f600`, `1f60a`, `1f62d`, `1faeb`). Swap base ramps for non-yellow states (`🥶` Blue, `🥵` Red-Tangerine, `🤢` Green, `😈` Purple).
* *Distorted Face (`🫪`, `1faea`, Emoji 17.0):* A shocked face seen through a fisheye lens, and an exception to the `r=56` circle. The head (`swollen_head()`) is convex all round, broad at the eyes and a little narrower at a soft chin: hollow sides read as an alien, an even oval as a squashed ball. Two equal round eyeballs, the largest of the set, nearly meet, and their small irises look up. Raised brows bend round them, and the mouth is open: a flat one reads as `😳`, a wavy one as queasy.
* *Cracking Face (`U+1FAEB`, Emoji 18.0):* Composed `🙂` expression (`Tier 2` eyes + closed smile capsule) on a sphere with four holes broken out of the rim along the diagonals (over a quarter of the sphere, deepest at the upper right and lower left), one jagged remnant of each slab drifting beside its hole (`28%–45%` of the hole, the rest is gone), and long tapered cracks running in from the breaks, in flat plum ink (R15).
* *Heart Family (`❤️` + 11 colorways):* Unified plump master silhouette (`107 × 97`, soft rounded apex at `y=113.5`), swapping only the `<defs>` ramp per color.


2. **People & Body (`2,430`):** Built via a parametric modular actor engine.
* *Hands (`👋 👍 🫶 🫹 🫺`):* Unified palm-and-thumb contours, naturally staggered curled digits with per-finger cylindrical shading and soft overlap creases (see §15.3), zero outlines, zero fingernails (except `💅`). Left/Right Thumb Signs (`🫹 🫺`, Emoji 18.0) mirror posture cleanly while keeping `315°` lighting locked.
* *People & Family Scenes (`👨‍👩‍👧‍👦 🧑 🧑‍⚕️`):* Enforce **Section 5.1** strictly—oval heads (`0.81–0.83`), Tier-4 minimal plum eyes, thin `2.0–2.2px` smiles, sculpted hair caps with `16%` forehead shadow, and clipped chromatic row-separation shadows (`#2D1236` at `26%`, `blur 2.2`) confined strictly to back-row torsos.


3. **Components (`9`):** `98 × 98` rounded-square tiles (`rx="22"`) showcasing each Fitzpatrick skin-tone gradient or a hair style on a bust seen from behind (§21.2).
4. **Animals & Nature (`161`):** Animal faces (`🐶 🐱 🦊 🐻`) keep glossy Tier-1/Tier-2 plum eyes with cream-white lineless snouts; full-body creatures face left by default.
* *Orca (`🫍`, Emoji 17.0):* Dark Slate body (`#82759E` → `#1E1129` + violet under-bounce) paired with light-mode-safe White Object Ramp patches.
* *Monarch Butterfly (`U+1FACC`, Emoji 18.0):* Symmetrical dynamic spread (`116 × 96`), Orange Ramp wing cells, deep warm plum venation (`#2B1324`), generous `4.5–5.5px` cream-white marginal spots.


5. **Food & Drink (`132`):** `18°` tabletop tilt, matte surfaces with glare only on glass and cutlery, zero cool-gray shadows on baked goods (always caramel/cinnamon `#BA7342` → `#854434`).
* *Pickle (`U+1FADD`, Emoji 18.0):* Whole curved dill pickle along the `45°` diagonal axis (`112 × 112`) in the matte `dill` ramp, studded with small raised warts (immediately distinct from sliced `🥒`; §25.3).


6. **Travel & Places (`221`):** Chunky toy-friendly left-facing vehicles with glowing `135°` sky-blue glass; clean 3–5 volume landmarks with sunlit left walls and lavender-violet right walls.
* *Lighthouse (`U+1F6D9`, Emoji 18.0):* `84 × 118` vertical keyline, Red + White Object Ramp stripes, coastal slate-brown rock base, soft **Self-Lit Emissive** golden lantern beams (`55%` → `0%`).
* *Meteor (`U+1FA8B`, Emoji 18.0):* `45°` charred Dark Slate core engulfed in a **Self-Lit Emissive** sunset fireball (`#FFFCE0` → `#FF832B` → `#FF4545`), separating cleanly from icy cyan Comet (`☄️`).


7. **Activities (`85`):** Sports balls reuse the `r=56` 3-pass spherical light rig; medals/trophies showcase **Shader 8** brushed metal; instruments/controllers simplify buttons to `>= 5px` tactile pills.
8. **Objects (`268`):** Pair **Shader 7** Matte Hardware with glowing screens or glossy glass; align hand tools along the `45°` diagonal.
* *Eraser (`U+1FA8C`, Emoji 18.0):* `18°` 3/4 rounded pink-coral rubber block tucked into a sky-blue/alabaster sleeve.
* *Net with Handle (`U+1FA8D`, Emoji 18.0):* `45°` honey-wood handle + bright coral/silver hoop + billowing translucent alabaster-mint mesh bag (`3–4` clean lattice curves, zero murky crosshatch).


9. **Symbols (`224`):** All enclosed badges/keycaps share one `98 × 98` (`rx="22"`) satin-shaded tile with a deepened lower lip and bold rounded white pictograms (§19.1). Round all triangle/octagon corners (`rx >= 8px`, on a badge `5px`).
10. **Flags (`270`):** One unified `116 × 84` (`rx="8"`) softly waving cloth silhouette (`±6px` gentle S-wave so heraldry stays undistorted at `16px`), overlaid with a shared translucent wave shading pass (`#2B1840` `16%` in the right valley) plus a `1.5px` `#A7B2DB` (`24%`) inner hem so white flag edges never vanish on light backgrounds. Exact mesh math and heraldry rules are specified in Section 13.

---

## 07. Approved Production Reference Anchors

Eleven finalized production SVGs are the **original reference emojis**. They anchor the system and prove every core rule in this manual. Review new or changed glyphs side by side with them (Gate 4, Gate 8):

| Reference File | Unicode | Role in System | Verified Bounds |
| --- | --- | --- | --- |
| **`1f979.svg`** | `U+1F979` | **Primary Anchor:** Face Holding Back Tears. Honey sphere, Tier-1 oversized glossy eyes with the lower-crescent halo and brimming tear rims, concave-up pleading brows, small sculpted smile | `8..120` (Zero bleed) |
| **`1f600.svg`** | `U+1F600` | **Open Grin Anchor:** Tier-2 friendly eyes + anti-uncanny D-mouth (`2.6px` plum lip seam, slim inset tooth bar, smooth single-arch tongue) | `8..120` (Zero bleed) |
| **`1f60a.svg`** | `U+1F60A` | **Blush & Arc Anchor:** Soft radial cheek blush blooms + sculpted smiling arcs | `8..120` (Zero bleed) |
| **`1f62d.svg`** | `U+1F62D` | **Liquid & Closed-Eye Anchor:** Tier-3 upward open-ended closed eyes (`~4.7px`, §14.2 scale), clean under-lid waterfalls, unified shimmering bottom tear pool | `8..119 × 8..123` (Zero bleed) |
| **`1faeb.svg`** | `U+1FAEB` | **Fracture Anchor:** Emoji 18.0 Cracking Face with four deep holes, one small remnant of each lost slab (`CHUNKS`) and long tapered cracks (`crack()`) in flat plum ink like the eyes and mouth, no lit lips or shell thickness | `4..124` (chunks drift past the sphere) |
| **`2764.svg`** | `U+2764` | **Accent Ramp Anchor:** Plump master heart silhouette proving the multi-hue Red Ramp | `10.5..117.5 × 16.5..113.5` |
| **`1f468-200d-1f469-200d-1f467-200d-1f466.svg`** | Family ZWJ | **Secondary-Face Anchor:** Oval heads (`0.81–0.83`), Tier-4 minimal eyes, thin `2.0–2.2px` smiles, 4 wardrobe ramps, clipped row depth | `11..116 × 10..119` (Zero bleed) |
| **`1fae0.svg`** | `U+1FAE0` | **Deformation Anchor:** Melting Face. Honey-sphere crown whose right side slumps into a flat matte puddle with a soft pale surface, mismatched sliding eyes close to Tier-2 size, sagging smile | `4..124 × 9..121` |
| **`1f35d.svg`** | `U+1F35D` | **Food Anchor:** Spaghetti. Tilted white plate with periwinkle hem, twirled golden strand nest, tomato sauce, meatball, basil, silver fork (§25, §26) | `8..119 × 24..117` (Zero bleed) |
| **`1f3b8.svg`** | `U+1F3B8` | **Object Anchor:** Guitar. Diagonal figure-eight orange body, plum sound hole and rosette, fretted wood neck, steel pegs and strings (§20) | `15..111 × 10..116` (Zero bleed) |
| **`1f1fa-1f1f8.svg`** | Flag RIS | **Flag Anchor:** Flag: United States. Shared `116 × 84` waving cloth, simplified heraldry (7 stripes, 13 rounded stars), wave shading pass, periwinkle hem (§13) | `6..121 × 22..105` cloth; shadow tail clipped to `4..124` (§13.1) |

The first seven anchors are frozen masters: their geometry is fixed, and their colours follow the `face`, `eye` and `mouth` tokens (§4.1–4.2). The slightly wider, unclipped eye halo of `1f600 1f979 1faeb` and `1f97a` is locked too; never copy it to another face (§14.1). Exceptions: the brows of `1f62d` and `1f979` follow §5.3, and the closed-eye groups of `1f60a` and `1f62d` carry the §14.2 closed-eye scale as a `transform` about each arc's centre, so they match the generated faces. `1fae0`, `1f35d`, `1f3b8`, and `1f1fa-1f1f8` stay generator-built so shared-helper fixes still reach them; after touching `lib_lane_A.py`, `objlib.py`/`symlib.py`, or `flaglib.py`, re-inspect these four before changing any other glyph.

### Shared Honey-Sphere Implementation (quoted from `1f97a.svg`; identical in `1f979.svg` and every yellow face)

Every circular face in Sillymoji clones `<defs>` prefixes (`s[codepoint]-*`) and `#layer-face-sphere` verbatim from this reference file:

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 128 128" width="128" height="128" role="img" aria-labelledby="title-1f97a desc-1f97a">
  <title id="title-1f97a">Pleading Face (U+1F97A) — Sillymoji v0.1.0 Anchor</title>
  <desc id="desc-1f97a">Lineless circular yellow pleading face emoji with silky honey shading from clear yellow through golden yellow to an amber lower-right rim, oversized glossy cocoa-plum eyes seated on soft translucent cream lower rims with amber lower glow and crisp dual catchlights, classic concave-up pleading eyebrows, and a small sculpted inverted-U frown.</desc>

  <defs>
    
    <clipPath id="s1f97a-clip-face">
      <circle cx="64" cy="64" r="56" />
    </clipPath>
    <clipPath id="s1f97a-clip-eye-l">
      <ellipse cx="42" cy="68.5" rx="15" ry="16.5" />
    </clipPath>
    <clipPath id="s1f97a-clip-eye-r">
      <ellipse cx="86" cy="68.5" rx="15" ry="16.5" />
    </clipPath>
    <clipPath id="s1f97a-clip-brow-l">
      <path d="M 28.47 43.25 Q 38.50 41.34 44.73 33.64 A 2.80 2.80 0 0 1 49.07 37.16 Q 41.50 46.46 29.53 48.75 A 2.80 2.80 0 0 1 28.47 43.25 Z" />
    </clipPath>
    <clipPath id="s1f97a-clip-brow-r">
      <path d="M 83.27 33.64 Q 89.50 41.34 99.53 43.25 A 2.80 2.80 0 0 1 98.47 48.75 Q 86.50 46.46 78.93 37.16 A 2.80 2.80 0 0 1 83.27 33.64 Z" />
    </clipPath>
    <clipPath id="s1f97a-clip-mouth">
      <path d="M 52.40 97.71 Q 64.00 86.09 75.60 97.71 A 3.60 3.60 0 0 1 70.40 102.69 Q 64.00 95.51 57.60 102.69 A 3.60 3.60 0 0 1 52.40 97.71 Z" />
    </clipPath>

    
    <filter id="s1f97a-blur-shadow" filterUnits="userSpaceOnUse" x="0" y="0" width="128" height="128">
      <feGaussianBlur stdDeviation="1.6" />
    </filter>
    <filter id="s1f97a-blur-ridge" filterUnits="userSpaceOnUse" x="0" y="0" width="128" height="128">
      <feGaussianBlur stdDeviation="1.15" />
    </filter>

    
    <radialGradient id="s1f97a-face-base" gradientUnits="userSpaceOnUse" cx="52" cy="42" r="84" fx="44" fy="28">
      <stop offset="0%" stop-color="#FFE75E" />
      <stop offset="26%" stop-color="#FFE75E" />
      <stop offset="54%" stop-color="#FFD53A" />
      <stop offset="76%" stop-color="#FFBC30" />
      <stop offset="91%" stop-color="#FF9F2E" />
      <stop offset="100%" stop-color="#FA8536" />
    </radialGradient>

    <radialGradient id="s1f97a-face-bounce" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#FFD04A" stop-opacity="0.55" />
      <stop offset="50%" stop-color="#FFC440" stop-opacity="0.26" />
      <stop offset="100%" stop-color="#FFB733" stop-opacity="0" />
    </radialGradient>

    
    <linearGradient id="s1f97a-socket-halo" x1="50%" y1="36%" x2="50%" y2="100%">
      <stop offset="0%" stop-color="#FFF6D8" stop-opacity="0" />
      <stop offset="42%" stop-color="#FFF6D8" stop-opacity="0.34" />
      <stop offset="100%" stop-color="#FFFBEC" stop-opacity="0.76" />
    </linearGradient>

    
    <linearGradient id="s1f97a-eye-base" x1="46%" y1="0%" x2="54%" y2="100%">
      <stop offset="0%" stop-color="#2E1420" />
      <stop offset="50%" stop-color="#43202B" />
      <stop offset="80%" stop-color="#6E3434" />
      <stop offset="100%" stop-color="#A2573F" />
    </linearGradient>

    <radialGradient id="s1f97a-eye-berry" cx="50%" cy="56%" r="50%" fx="50%" fy="58%">
      <stop offset="0%" stop-color="#E08A55" stop-opacity="0.54" />
      <stop offset="58%" stop-color="#A85A42" stop-opacity="0.22" />
      <stop offset="100%" stop-color="#43202B" stop-opacity="0" />
    </radialGradient>

    <radialGradient id="s1f97a-eye-rim" cx="50%" cy="48%" r="54%" fx="50%" fy="48%">
      <stop offset="0%" stop-color="#2E1420" stop-opacity="0" />
      <stop offset="76%" stop-color="#2E1420" stop-opacity="0" />
      <stop offset="100%" stop-color="#2A0E18" stop-opacity="0.36" />
    </radialGradient>

    <linearGradient id="s1f97a-catchlight" x1="20%" y1="0%" x2="80%" y2="100%">
      <stop offset="0%" stop-color="#FFFFFF" stop-opacity="0.96" />
      <stop offset="100%" stop-color="#FFF4EA" stop-opacity="0.86" />
    </linearGradient>
  </defs>

  
  <g id="layer-face-sphere">
    <circle cx="64" cy="64" r="56" fill="url(#s1f97a-face-base)" />
    <g clip-path="url(#s1f97a-clip-face)">
      <ellipse cx="66" cy="116" rx="46" ry="20" fill="url(#s1f97a-face-bounce)" />
    </g>
  </g>

  
  <g id="layer-eye-halos">
    <ellipse cx="41.2" cy="71.6" rx="16.4" ry="17.8" fill="#C8741C" fill-opacity="0.16" filter="url(#s1f97a-blur-shadow)" />
    <ellipse cx="86.8" cy="71.6" rx="16.4" ry="17.8" fill="#C8741C" fill-opacity="0.16" filter="url(#s1f97a-blur-shadow)" />
    <ellipse cx="41.4" cy="70.2" rx="16.4" ry="17.8" fill="url(#s1f97a-socket-halo)" />
    <ellipse cx="86.6" cy="70.2" rx="16.4" ry="17.8" fill="url(#s1f97a-socket-halo)" />
  </g>

  
  <g id="layer-eyes">
    <g id="eye-left">
      <ellipse cx="42" cy="68.5" rx="15" ry="16.5" fill="url(#s1f97a-eye-base)" />
      <g clip-path="url(#s1f97a-clip-eye-l)">
        <ellipse cx="42" cy="78.8" rx="11.8" ry="8" fill="url(#s1f97a-eye-berry)" />
        <ellipse cx="42" cy="68.5" rx="15" ry="16.5" fill="url(#s1f97a-eye-rim)" />
      </g>
      <ellipse cx="36.6" cy="60.8" rx="5.1" ry="6.3" transform="rotate(-22 36.6 60.8)" fill="url(#s1f97a-catchlight)" />
      <circle cx="48.2" cy="76.0" r="2.6" fill="#FFFDF8" fill-opacity="0.9" />
    </g>

    <g id="eye-right">
      <ellipse cx="86" cy="68.5" rx="15" ry="16.5" fill="url(#s1f97a-eye-base)" />
      <g clip-path="url(#s1f97a-clip-eye-r)">
        <ellipse cx="86" cy="78.8" rx="11.8" ry="8" fill="url(#s1f97a-eye-berry)" />
        <ellipse cx="86" cy="68.5" rx="15" ry="16.5" fill="url(#s1f97a-eye-rim)" />
      </g>
      <ellipse cx="80.6" cy="60.8" rx="5.1" ry="6.3" transform="rotate(-22 80.6 60.8)" fill="url(#s1f97a-catchlight)" />
      <circle cx="92.2" cy="76.0" r="2.6" fill="#FFFDF8" fill-opacity="0.9" />
    </g>
  </g>

  
  <g id="layer-eyebrows">
    <g id="brow-left">
      <path d="M 29.0 47.7 Q 40.0 45.6 46.9 37.1" fill="none" stroke="#C46A1E" stroke-opacity="0.22" stroke-width="5.8" stroke-linecap="round" filter="url(#s1f97a-blur-shadow)" />
      <g clip-path="url(#s1f97a-clip-brow-l)">
        <path d="M 28.47 43.25 Q 38.50 41.34 44.73 33.64 A 2.80 2.80 0 0 1 49.07 37.16 Q 41.50 46.46 29.53 48.75 A 2.80 2.80 0 0 1 28.47 43.25 Z" fill="#3B1A2E" />
        <path d="M 29.0 44.3 Q 39.5 42.2 46.1 34.0" fill="none" stroke="#8C5978" stroke-opacity="0.58" stroke-width="2.4" stroke-linecap="round" filter="url(#s1f97a-blur-ridge)" />
      </g>
    </g>

    <g id="brow-right">
      <path d="M 81.1 37.1 Q 88.0 45.6 99.0 47.7" fill="none" stroke="#C46A1E" stroke-opacity="0.22" stroke-width="5.8" stroke-linecap="round" filter="url(#s1f97a-blur-shadow)" />
      <g clip-path="url(#s1f97a-clip-brow-r)">
        <path d="M 83.27 33.64 Q 89.50 41.34 99.53 43.25 A 2.80 2.80 0 0 1 98.47 48.75 Q 86.50 46.46 78.93 37.16 A 2.80 2.80 0 0 1 83.27 33.64 Z" fill="#3B1A2E" />
        <path d="M 81.9 34.0 Q 88.5 42.2 99.0 44.3" fill="none" stroke="#8C5978" stroke-opacity="0.58" stroke-width="2.4" stroke-linecap="round" filter="url(#s1f97a-blur-ridge)" />
      </g>
    </g>
  </g>

  
  <g id="layer-mouth">
    <path d="M 55.0 101.9 Q 64.0 92.5 73.0 101.9" fill="none" stroke="#C2661F" stroke-opacity="0.22" stroke-width="7.4" stroke-linecap="round" filter="url(#s1f97a-blur-shadow)" />
    <g clip-path="url(#s1f97a-clip-mouth)">
      <path d="M 52.40 97.71 Q 64.00 86.09 75.60 97.71 A 3.60 3.60 0 0 1 70.40 102.69 Q 64.00 95.51 57.60 102.69 A 3.60 3.60 0 0 1 52.40 97.71 Z" fill="#3B1A2E" />
      <path d="M 54.6 97.9 Q 64.0 88.6 73.4 97.9" fill="none" stroke="#8C5978" stroke-opacity="0.58" stroke-width="2.9" stroke-linecap="round" filter="url(#s1f97a-blur-ridge)" />
    </g>
  </g>
</svg>
```

---

## 08. Technical SVG Hygiene, Parametric Assembly & Font Compilation

### SVG Authoring Standards

1. **Strict Global ID Namespacing:** Every `<defs>` ID is prefixed with `s<codepoint>-` (e.g., `s1f97a-face-base`, `s1f62d-clip-tears`). Multiple Sillymoji SVGs can be injected inline into the same web page or email client DOM with zero gradient or clip-path collisions.
2. **Direct Geometry Inside `<clipPath>`:** Always place the raw `<path>`, `<circle>`, or `<ellipse>` directly inside `<clipPath>` rather than referencing `<use href="..."/>`, guaranteeing `100%` compatibility with Illustrator, Figma, WeasyPrint, librsvg, and `nanoemoji` / `fonttools`.
3. **Mandatory `userSpaceOnUse` Bounds:** All primary directional radial gradients and all `<filter>` definitions must declare `userSpaceOnUse` (`x="0" y="0" width="128" height="128"` on filters) so bounding-box aspect ratios never distort gradients or crop blur tails.
4. **Dual-Track Compilation (`SVG`/`sbix`/`CBDT` vs. `COLRv1`):**
* **Master SVG, Web, Apple `sbix`, & Android `CBDT`:** Render directly from the master SVGs using the strictly budgeted `feGaussianBlur` filters (`stdDeviation="0.9–2.2"`).
* **OpenType `COLRv1` Vector Font Target:** Because `COLRv1` paint tables natively support radial/linear gradients, clipping, and alpha compositing—but not SVG Gaussian blur primitives or arbitrary luminance masks—the build pipeline deterministically compiles filtered elements into pure-gradient vector equivalents:
* `blur-shadow` → 2-pass expanded soft chromatic silhouette (`10%` outer + `14%` inner).
* `blur-ridge` → 3-step clipped vertical-offset normal ramp (`#6F3F5C` → `#522742` → `#3B1A2E`) inside the exact capsule `<clipPath>`.
* `blur-sep` → Clipped soft radial shadow ellipse centered on each foreground actor.




5. **One Child Per `<clipPath>`:** A `<clipPath>` holds exactly one drawable child; unions use one compound `<path>` or a white-filled `<mask>` (overlapping children XOR in `resvg`). See §12.1.
6. **Blur Tails Obey the Bleed Guard:** Wrap any shadow/glow/halo/rim that can approach the perimeter in a parent `<g>` clipped to `x=5 y=5 w=118 h=118`. See §12.2.
7. **Descriptive `<title>`/`<desc>`:** Describe shapes, colours and emotion, not the filename. See §12.4.
8. **No Neutral Greys, Ever:** `S < 8 %` with `L < 85 %` fails lint; use the periwinkle-tinted white, silver and slate ramps. See §12.5.
9. **Generated, Deterministic, Idempotent:** SVGs are build outputs of the generators in `scripts/`; re-running a generator reproduces its files byte-for-byte. Never hand-edit a generated SVG. See §16.
10. **File Naming:** Stems are lowercase hex code points joined by `-`, with `FE0F` removed, and the id prefix equals the stem. See §11.3.
11. **Direct `<clipPath>` Over `<mask>` Boilerplate & No Per-Path `<g>` Wrappers:** Use direct `<path fill="url(...)"/>` + single-child `<clipPath>` for single-shape parts. Reserve `<mask>` strictly for multi-shape unions or stroked-path sheens, and group repeated decorative strokes (such as pasta strands or highlights) into shared `<g>` containers so `COLRv1` paint graphs stay compact. See §12.9.
12. **No Opaque Outer-Stroke Hems & No Whole-Glyph Drop Shadows:** White and metallic parts separate via perimeter gradient falloff (plus an optional *inset* translucent hem), never an expanded outer stroke (`stroke-width="2.6–4.3"`). Contact shadows belong strictly between overlapping internal layers, not behind the whole emoji silhouette. See §12.7–12.8.

### Parametric People & ZWJ Assembly Engine

Rather than manually authoring `2,430` People & Body files, modular slot primitives (`head-oval`, `hair-back`, `hair-front`, `torso-adult`, `torso-child`, `hand-pose`, `accessory`) live in `scripts/people/` bound to `tokens/palette.json`. A deterministic compiler generates all skin-tone, gender, hair, directionality, and multi-person ZWJ combinations and validates every output against the bleed guard and `COLRv1` parity diff.

### Repository Layout

> **As built:** The planned tree was replaced by the actual generator-based layout documented in Section 16 (including `scripts/flags/`, `scripts/smileys/`, `scripts/people/`, `scripts/world/`, `scripts/symbols/`, `scripts/preview/`, `scripts/extended/`, `scripts/font/`, `tokens/palette.json`, and the `src/<set>/<group>/sequences/` routing rule). `scripts/tools/build-fonts.ts`, `scripts/font/` and `dist/` were delivered in Phase 5 (§29); only `tokens/lighting-rig.json` remains planned.

---

## 09. Hard-Won Anti-Patterns & QA Sign-Off Gates

Every failure mode below was uncovered and resolved during v0.1.0 prototyping and review. Treat this table as law during design review:

| Anti-Pattern (REJECT) | Why It Fails Visually | Sillymoji v0.1.0 Standard (PASS) |
| --- | --- | --- |
| **Shine on a matte surface (crown bloom, gloss ellipse, glare stroke)** | Skin, food and cloth look like plastic | Matte volume from the core colour; shine only on glass and metal (§03) |
| **Over-aggressive dark orange/red perimeter wrap** | Makes yellow smileys look sunburned, murky, or harsh | Single directional honey base (`#FFE75E` → `#FFD53A` → `#FFBC30` → `#FA8536`) with amber held to the lower-right rim + `55%` soft gold bottom bounce |
| **Stroke gradients or floating wire highlights on diagonal curves** | Bounding-box gradients fade one tip pale and the other dark; unclipped thin lines look like pasted wires | Closed capsule `<path>` + **clipped feathered upper-ridge sheen** (`#8C5978`, `blur 1.15`) |
| **Unblurred `+1px` colored shadow strokes** | Produces a jagged, dirty bottom ledge along brows and mouths | Soft `feGaussianBlur stdDeviation="1.6"` warm chromatic contact shadow (`16%–22%` opacity) |
| **Pinched almond tips or curling ends on closed eyes** | Looks harsh or overly stylized compared to our plump rounded brows | Open-ended upward tubular arcs (`~4.7–5.8px` thick, `⌒`) differentiated by sleeker weight and wider symmetric span |
| **Finger drawn on top of the palm** | Its round base cap and contact-shadow arc show as a bump, as if the finger were laid on the hand | Extended digits are `ext()` and drawn beneath the `name="palm"` blob; lying digits use `melt()` (§15.5 A) |
| **Separate thumb-base disc / long folded thumb ending in a bulb (`✊`)** | Reads as a stuck-on circle; a long diagonal thumb with a round end reads as phallic | Thumb-pad is part of the palm contour; folded thumb is short and flat, ends at the middle finger, root melted in (§15.5 B) |
| **Floating crease lines and knuckle ticks** | Look like seams or scratches on the skin | No lines between fingers; shade follows the finger in front (§15.5 D.15) |
| **Pointing fist as a square block with horizontal bars (`☝️ 👆`)** | Reads as a box with a stick attached, not a hand | Palm view: staggered knuckle stubs plus thumb across; back view: knuckle row plus thumb tucked on the side (§15.5 C) |
| **Crossing digits shaded through each other (`🤞 🫰`)** | The lower digit's shade stroke paints through the upper one, so it looks translucent | Tubular shade masked to the visible part of each digit (§15.5 D) |
| **Two hands stacking fingers over each other (`🤲 🙌 👐`)** | Reads as a sixth finger or a tangle | Hands touch only at an edge; check that `ext` survives `placed()` (§15.5 A, E) |
| **Water drawn as a straight-sided tub, or as separate strips with gaps (`🏊 🤽`)** | A tub reads as a container; gapped strips read as ribbons, not a body of water | One continuous, full-width body of water with the depth layers clipped inside it (§15.6) |
| **Turban as a flat badge with straight diagonal bands** | The cloth looks pasted on, not wrapped round the head | Lower edge dips over the forehead; folds follow the same wrap curve with contact shadows; the sides roll into shade (§15.6) |
| **Lid-line stroke plus eyebrows on the same eye (`😒 😏 😔 😓`)** | Two plum capsules stacked over one eye read as double eyebrows or a unibrow stack | One dark bar per eye: lidded eyes on faces with brows use a plain lens cut (no lid stroke); only brow-less faces may draw a lid stroke (§5.2) |
| **Eye-level tear bulges on `😭`** | Clutters the eye socket and fights the closed-eye silhouette | Clean straight waterfalls originating behind the upward eyes and merging into a **bottom tear pool** |
| **Uncanny open-grin mouths** *(outer white rim, thick teeth slab, cleft tongue)* | Reads like floating dentures or weird lipstick | Clipped `2.6px` dark plum inner lip seam (`#3F1824`), slim inset curved tooth bar (`~6.5px`), soft under-teeth shadow, single smooth coral tongue ellipse |
| **Circular faces, glossy eyes, or thick mouths on People/Family** | Turns multi-person scenes into crowded miniature smiley balls | Vertical oval heads (`0.81–0.83`), **Tier-4 minimal eyes** (no halos/catchlights), thin `2.0–2.2px` smiles |
| **Horizontally mirrored eye catchlights** | Breaks the global `315°` studio rig and makes faces look cross-eyed | Identical upper-left oval + lower-right dot orientation in **both** eyes |
| **Flat `#FFFFFF` white objects or `#000000` ink** | White disappears on light UI; pure black kills warmth | Cool periwinkle-lavender shadow hems (`#C5CCE6` / `#A7B2DB`) on white; `#3B1A2E` / `#26111F` warm plum ink |
| **Opaque expanded outer strokes on white/metal parts (`hem=True` as `stroke-width="2.6–4.3"`)** | Reads as a clunky blue-gray outline, breaking the lineless aesthetic | Perimeter gradient falloff (`#FAF9FF → #C5CCE6 → #9CA8D4`) + optional subtle *inset* hem (`≤ 1.5px`, `24%–35%` opacity) |
| **Floating whole-glyph drop shadows behind isolated objects or hands** | Creates a dirty halo in chat bubbles and reaction pills | Clip contact shadows strictly *between* overlapping internal layers (`pasta → plate`, `fingers → palm`, `front → back`) |
| **Horizontal "hot-dog" finger stacks, kinked 2-piece thumbs & ruler-straight seam lines** | Makes fists and hands look mechanical and flat | Unified palm-and-thumb Bezier contour, anatomically staggered curled fingers with per-finger cylindrical gradients, soft overlap shadows, and a rounded thenar pad (§15.3) |
| **Solid base blob with faint hairlines for tangled/stranded foods (`🍝`)** | Reads as a smooth omelette or beige bun at `16px–24px` | Layered, organically varied two-tone strands with no solid base mound behind them (§26.1) |

### The 8 Automated & Creative Sign-Off Gates

No SVG merges into `main` until it passes all eight gates:

1. **Zero-Bleed & Keyline Audit:** Automated bbox scan verifies `0` non-transparent pixels in the `4px` bleed guard (`0..3` and `125..127`) and exact optical keyline adherence.
2. **Outline & Pure-Black Lint:** Automated XML audit rejects outer contour strokes, `#000000`, and neutral desaturated grays.
3. **ID Namespace & Clip Hygiene:** Every `<defs>` ID matches `s<codepoint>-*`, every `url(#...)` resolves, and zero `<use>` elements or multi-child unions exist inside `<clipPath>`.
4. **`315°` Lighting Coherence:** Side-by-side contact sheet check against the §07 reference emojis (`1f979.svg` primary) confirming consistent upper-left key light, unmirrored catchlights, and bottom bounce.
5. **Dual-Theme Contrast Sweep:** Rendered at `16px`, `24px`, `48px`, and `128px` on `#FFFFFF`, `#F4F5F7`, `#1E1F22`, and `#000000` backgrounds.
6. **Inline `16px` Micro-Legibility Test:** Placed directly inside `14pt` chat copy next to `1f979`, `1f600`, `1f62d`, and Family; identity and emotion must read cleanly without collision.
7. **`COLRv1` Parity Verification:** Automated pixel-diff between master SVG raster and compiled `COLRv1` glyph (`mean ΔE < 2.5` at `48px`).
8. **5×5 Family Harmony Review:** Lead designer sign-off inspecting the asset surrounded by 24 already-approved Sillymoji glyphs for unified saturation heat, gloss level, and stroke weight.

---

## 10. v0.1.0 Production Roadmap & Release Milestones

| Phase | Scope | Key Deliverables | Exit Criterion |
| --- | --- | --- | --- |
| **Phase 1 — Expressive Spine** | `172` Smileys & Emotion + `48` base Hands & Hearts | Complete facial module library, all 12 heart colorways, `palette.json`, `lint-svg.ts` | `100%` 8-gate pass across all smileys; locked master shaders |
| **Phase 2 — Parametric People Engine** | `2,430` People & Body + `9` Components | Modular oval-head/Tier-4-eye/thin-smile & hand libraries in `scripts/people/` | Clean automated generation of all Fitzpatrick, gender, hair, and family sequences |
| **Phase 3 — Living World & Objects** | `161` Animals & Nature, `132` Food & Drink, `85` Activities, `268` Objects | Full material shader library proven across glass, brushed metal, plush, botanicals, hardware | `16px` readability verified across all `646` non-face hero silhouettes |
| **Phase 4 — Places, Symbols & Flags** | `221` Travel & Places, `224` Symbols, `270` Flags | Unified `98×98` badge master, unified `116×84` waving flag mesh + wave shading | Zero light-mode edge disappearance on white flags/clouds/symbols |
| **Phase 5 — Mastering & v0.1.0 Ship** | Full `3,972` Unicode 18.0 catalog | `Sillymoji-COLRv1.ttf`, `Sillymoji-sbix.ttf`, `CBDT` tables, optimized web SVG bundle | Full-catalog optical contact sheet sweep & `COLRv1` parity sign-off |

> **v0.1.0 status:** Every group is authored and lint-clean (`3,972` SVGs + `5` Emoji 19.0 staged in `src/preview/` and `6,732` Extended-set glyphs in `src/extended/`), the generator action items of §28 are implemented, and Phase 5 is built (§29): `Sillymoji-COLRv1.ttf`, `Sillymoji-sbix.ttf`, `Sillymoji-CBDT.ttf` and the web bundle. Remaining: manual QA gates 4–6 and 8 and the open items of §17. Full table in Section 11.2.

---

# PART II — Implementation & Quality Addenda (Production-Proven Rules)

> **Purpose of Part II.** Sections 01–10 are the original design intent. While building and auditing the full catalog (`3,972` Unicode 18.0 SVGs + `5` Emoji 19.0 staged), a number of rules were discovered, corrected, or made precise. This Part records them so every generator and future revision inherits the solved problems instead of rediscovering them. Where a Part II rule conflicts with an earlier section, **Part II wins**.

---

## 11. Production Status & File Naming

### 11.1 Production Status by Unicode Group

| # | Group | Target | Authored | State | Notes |
| --- | --- | --- | --- | --- | --- |
| 01 | Smileys & Emotion | `172` | `172` | **Complete, lint-clean** | Includes the hearts, cat faces, monkey faces and emotion symbols; weak-glyph register in §17. |
| 02 | People & Body | `2,430` | `2,430` | **Complete, lint-clean** | Generated by the parametric engine (§15); fist/thumb poses rebuilt to the §15.3 anatomy standard; no whole-hand drop shadows. |
| 03 | Components | `9` | `9` | **Complete, lint-clean** | `5` skin-tone and `4` hair-style swatch tiles from `scripts/world/components.py`, driven by `tokens/palette.json` (§21). |
| 04 | Animals & Nature | `161` | `161` | **Complete, lint-clean** | all `161` generated by `scripts/world/` (§22); the cat/monkey emotion faces live in Smileys. |
| 05 | Food & Drink | `132` | `132` | **Complete, lint-clean** | Generated by `scripts/world/food/` (§25–26); `2` ZWJ stems (`🍋‍🟩 🍄‍🟫`) route to `sequences/`. |
| 06 | Travel & Places | `221` | `221` | **Complete, lint-clean** | Generated by `scripts/world/` (§20); weak-glyph register in §20.4. |
| 07 | Activities | `85` | `85` | **Complete, lint-clean** | Generated by `scripts/world/` (§21). |
| 08 | Objects | `268` | `268` | **Complete, lint-clean** | Generated by `scripts/world/` (§20); includes the `26d3-200d-1f4a5` ZWJ stem under `sequences/`. |
| 09 | Symbols | `224` | `224` | **Complete, lint-clean** | Generated by `scripts/symbols/` (§19); lettering is outlined OFL geometry, no `<text>`. |
| 10 | Flags | `270` | `270` | **Complete, lint-clean** | Includes `3` subdivision tag-sequence flags and the non-country flags. |
| — | Unreleased RGI (`src/preview/`) | `5` | `5` | **Staged, lint-clean** | Emoji 19.0 candidates (`1fa7f`, `1facb`, `1faca`, `1f6da`, `1f440-200d-27a1`) (§27.1). |
| — | Extended Set (`src/extended/`) | `—` | `6,732` | **Complete** (waves 10–13 not yet linted or inspected) | `1,098` subdivision tag flags + `5,634` non-RGI pictographs, game sets, and symbols (§27.2). |
| — | Extended Preview (`src/extended-preview/`) | `—` | `72` | **Staged, lint-clean**, checked against the proposal charts | Unicode 19.0 candidates accepted at UTC #189: Belarusian ruble sign, calx-2, retort-2, Leibniz letterlike and miscellaneous symbols, and the Leibnizian Ambiguous Signs block (§27.3). |

> Counts follow the Unicode `emoji-test.txt` *fully-qualified* rows, with the trailing `FE0F` stripped from file names. The live file list is the source of truth for coverage.

### 11.2 File Naming Rule (Normative)

* File stem = lowercase hexadecimal code points joined by `-`, **with every `FE0F` removed** (e.g. `2764-200d-1f525.svg`, `1f3f4-e0067-e0062-e0065-e006e-e0067-e007f.svg`).
* No leading zero padding, no `u+` prefix, no uppercase. A single missing leading character (e.g. `f468-…` instead of `1f468-…`) silently creates a *different* emoji, so the linter and the coverage checker must compare against the Unicode list, not against sibling files.
* The `id` namespace prefix equals the file stem: `s1f97a-…`, `s1f1ee-1f1f1-…`. For ZWJ and subdivision stems the namespace is the **entire** stem so two sequences that share a first code point can never collide when inlined in one page. *(Enforced by `lint-svg.ts` for every stem, ZWJ and subdivision sequences included; `duplicate-id` is also enforced.)*

---

## 12. Renderer-Compatibility & Generator Hygiene Rules (Hard-Won)

These are the rules that actually bit us. All are enforced either by `lint-svg.ts` or by the generator libraries; the ones not yet enforced are marked **(proposed lint)**.

### 12.1 Never Union Shapes Inside One `<clipPath>`

`resvg` (the engine used by `lint-svg.ts`) evaluates a `<clipPath>` with multiple overlapping children by **XOR-ing** them (observed directly while building chevron eyes; other renderers may differ, which is why the safe form below is mandatory), so any area covered by two children becomes a *hole*.

* **Rule:** A `<clipPath>` contains **exactly one** child shape. A union of shapes must be expressed as **one compound `<path>`** with a non-zero fill rule, **or** the clip must be replaced by a `<mask>` whose children are painted `#FFFFFF`.
* **Rule:** For open strokes that need a clipped sheen (chevron/closed-arc eyes, the Shader 4 "capsule"), use a `<mask>` containing the *same stroked path* in white. Closed capsule `<clipPath>`s remain valid for brows and mouths that are a **single** closed path.
* **(enforced by `lint-svg.ts`, rule `clipPath-xor`)** Reject any `<clipPath>` with more than one drawable child.

### 12.2 Gaussian-Blur Tails Count Toward the Bleed Guard

`feGaussianBlur` spreads energy up to roughly `3 × stdDeviation` beyond the shape. A shadow that *looks* inside `4..124` can still leave an alpha of `1/255` at `x=124`. The linter treats **any** non-zero alpha in the `4px` perimeter as a failure.

* **Rule:** Every shadow, glow, rim light or halo that can approach the perimeter is wrapped in a group clipped to a safe rectangle, `x=5 y=5 width=118 height=118` (one pixel of safety inside the guard).
* **Rule:** The clip goes on a **parent `<g>`** around the filtered element. Putting `clip-path` on the filtered element itself clips *before* the blur and does nothing for the tail.
* Prefer `stdDeviation ≤ 2.2`; larger blurs require a bigger inset on the underlying shape.

### 12.3 Filters and Gradients Must Be Absolute

* Every `<filter>` declares `filterUnits="userSpaceOnUse"` and `x="0" y="0" width="128" height="128"`; bounding-box filters crop the shadows of thin shapes. Its `stdDeviation` is above `0`: a negative one is invalid and leaves a hard edge.
* Large directional gradients are `gradientUnits="userSpaceOnUse"`. Small per-feature gradients (eye lenses, tongues) may use object-bounding-box units **only** when the feature is a near-square ellipse; for elongated shapes (stripes, wind streaks, long hair) use user-space so the ramp does not stretch.
* **Stroke gradients on open paths are forbidden.** Where a stroke needs shading (hair ribbons, finger capsules), fill a closed outline instead, or mask a filled gradient through the stroke.

### 12.4 Textual Hygiene

* `<title id="title-<stem>">` and `<desc id="desc-<stem>">` are mandatory, referenced by `aria-labelledby`, and **must describe the glyph, not the file**: name the shapes, the colours and the emotion. Name only what is visible in the render. When a feature is removed or a shading rule changes, update the description in the same change. If a description and its render disagree, first decide which one is right: a missing defining part is an R14 fault in the drawing; a leftover word is a fault in the text.
* No `<style>`, no CSS classes, no external references, no `<image>`, no `<text>`: all lettering is converted to geometry. **(proposed lint)**

### 12.5 Colour Lint Details

* `#000000` (any `L = 0`) is rejected.
* **`lid-with-brows`:** the smiley eye builders mark a lid capsule with `class="sm-lid"`; lint rejects it on a face that also has `layer-eyebrows` (§5.2).
* **Named and functional black are rejected too:** `fill="black"`, `stroke="black"`, `stop-color="black"`, `rgb(0,0,0)` and `rgba(0,0,0,…)`. The hex scan alone missed them, and the lane B finger-highlight mask used `"black"` for its hidden region. Mask "hide" areas use plum-black `#0A0006` (`MASK_OUT` in `kit_lane_B.py`, about `0.8%` luminance, visually identical in a luminance mask).
* Any colour with `S < 8 %` **and** `L < 85 %` is rejected as a neutral grey. Use the periwinkle-tinted ramps (`--white-*`, **Silver Metal**, **Dark Slate**) instead.
* Pure white `#FFFFFF` is allowed only for specular highlights, teeth tops and flag fields **under** a pearl gradient.

### 12.6 Lint Performance

`lint-svg.ts` accepts an optional directory or file path, and the rasteriser is created with `loadSystemFonts: false` (the single largest cost: it rescanned system fonts for every file). A full run of `3,972` files now takes `~2.7 min` (was `7+`), one group `2–10 s`. Recommendations for full-repo runs:

* Cache a content-hash → result map so unchanged files are skipped.
* Run the full lint once per merge, not once per generator invocation.

### 12.7 No Opaque Outer-Stroke Hems (Amends `objlib.py` `hem=True`)

Review of generated world/food SVGs (`1f35d` plate and fork) revealed `hem=True` emitting an opaque expanded outer stroke (`stroke="#A7B2DB" stroke-width="2.6"` to `"4.33"` at `opacity="0.95"`) behind white and metallic parts. At `48px–128px` this reads as a clunky blue-gray outline, directly violating Pillar 3 (Lineless Silhouettes).

* **Rule:** White and silver parts separate on `#FFFFFF` UI primarily through their **perimeter radial gradient falloff** (`#FAF9FF → #E6E8F6 → #C5CCE6 → #9CA8D4`) and visible underside rims (such as a plate's lower lip).
* **Rule:** Where an extra edge hem is genuinely required (flat white flags, solo white clouds, thought balloons), it must be an **inset** stroke clipped *inside* the part silhouette (`≤ 1.5px` stroke width at `24%–35%` opacity)—never an expanded exterior stroke behind the shape. **Exception:** white clouds that overlap a yellow face (`😶‍🌫️ 😮‍💨`) may keep an opaque grown periwinkle hem of at most `1.2px` behind the union of their lobes, because they cross from yellow onto the UI background and need one edge that holds on both.
* **Implemented:** `symlib.lit()` draws `hem` as a `3px` outline stroke at `38%` opacity *inside* the part's mask/clip; for multi-primitive shapes each primitive's outline is hidden wherever it lies inside another primitive, so only the outline of the **union** survives (the hem draws no internal circle arcs; deliberate folds follow §14.2). `lint-svg.ts` rule `outer-stroke` rejects an opaque grown (fill = stroke) silhouette of `≥ 2px`.

### 12.8 No Floating Whole-Glyph Drop Shadows (Amends `objlib.py` & `hands.py`)

Review of `1f35d` (`layer-shadow` in `#4A2A66`) and `1f44d` (two stacked `#C9483B` + `#A64E29` shadows behind the entire fist) showed whole-emoji drop shadows creating a muddy halo in light-mode chat bubbles and reaction pills.

* **Rule:** Isolated emojis float natively in UI—**do not emit a global drop shadow behind the entire outer silhouette** of objects, food plates, or hands. (Waving flags in §13.1 are the sole narrow exception, using a whisper-soft `22%` `#7E88B5` shadow to sell cloth elevation.)
* **Rule:** This covers the emotion symbols, bubbles, liquid drops and creature glyphs of the smileys builders too (`shadow_path()` behind a whole silhouette).
* **Rule:** Cast contact shadows **exclusively between overlapping internal layers** (e.g., pasta onto plate well, sauce onto pasta, meatballs onto sauce, curled fingers onto palm, front-row children onto parents' torsos) and always clip them, and any blush, to the receiving surface; lint does not see a blur that leaks onto the background.
* **Implemented:** `objlib.P(sh=True)` emits a per-part shadow `<g mask="…cs-mask">` in the casting ramp's `deep` hue. Where that is lighter than the surface below (white on plum or red) it glows, and where it is red or orange on white paper (`📝`) it stains: pass a dark shade of the surface's own colour (`storm` deep for paper) as `shadow=`, as in `symlib.lit()`, or, for a pale part over both a dark and a white surface, `shadow=None` and one clipped cool `soft()` per white surface (a single colour glows on the dark one or turns beige on the white); `finish()` defines ONE mask (union of the `sh=True` parts), so a shadow that lands on a part drawn later is simply painted over. Pour every part that receives a shadow with `sh=True`: on an `sh=False` part the shadow is cut to the outline of whatever masked part lies behind it. In `hands.py` every skin group after the first casts a shadow masked to the groups beneath it (`build_pose`, `render_skin(shadow_mask=…)`). `symlib.lit()` does the same for symbols: `G.surf` lists the surfaces already drawn, a shadow is clipped to the ones it reaches, and the first surface (a tile, sphere or free-standing mark) casts nothing.

### 12.9 `COLRv1`-Friendly Clipping & DOM Complexity Budgets

Generators (`objlib.py`, `hands.py`) currently wrap every individual shape in a `<mask>` + three `128×128` `<rect>` fills and wrap every individual stroke in its own `<g id="layer-iNN">`. While visually valid in `resvg`, this creates `150+` groups and heavy mask stacks that slow down or degrade `COLRv1` compilation (`nanoemoji` must rasterize or heavily decompose luminance masks).

* **Rule:** For any single-path part, paint the base gradient **directly** on the `<path fill="url(...)"/>` and clip its bounce pass inside a single-child `<clipPath>` (matching `1f97a.svg`). *(Implemented in `symlib.lit()` for any single filled primitive: a one-child `<clipPath>` replaces the `<mask>`; the gradient rects are kept inside the clipped group.)*
* **Rule:** Reserve `<mask>` strictly for genuine multi-shape unions (§12.1) or stroked-path sheens.
* **Rule:** Group repeated texture strokes (pasta strands, fur ticks, hatch lines) under one semantic `<g id="layer-pasta-strands">` rather than emitting one `<g>` wrapper per path. Translucent strokes of a net, grid, scale pattern or seam that touch or cross share one path or one group opacity (`🏀 🎏`): separate strokes add up to a dot at every joint. Only a woven check (`🫙`) may add up.
* **Complexity Budget:** Target `≤ 35` paths for standard objects/smileys and `≤ 70` total paths for dense multi-strand compositions (e.g., `🍝` spaghetti). Where seeded-random strands are used, prefer **24–36 well-spaced, bold strands** over `60+` overlapping hairlines so `COLRv1` font tables stay lean and `16px` clarity stays crisp.

### 12.10 No Fringe Where Two Parts Share an Outline

* **Rule:** Where a light and a dark part share more than `20px` of outline (`🌓 ☯ 🚫`), end the lower one about `1.5px` under the upper one. Edge pixels mix both layers, and the lower one shows as a hairline: dark on `#FFFFFF`, pale on `#1E1F22`. Narrow stripes that cross the outline are exempt; a trim that runs along it (a hem, a shoe sole, `🎽`) or a cap over a rounded end (`🧨`) is not, however thin. The trim itself fills the outline: an inset leaves the same hairline, and so does a translucent trim (`🧚`), which is drawn opaque with the lower colour mixed in.

---

## 13. Flags Production Addendum (Amends Section 06, Directive 10)

### 13.1 The Shared Cloth Mesh (Exact Parameters)

All `270` flags use one mesh so the picker reads as a single material.

| Parameter | Value | Meaning |
| --- | --- | --- |
| Cloth rectangle | `x = 6`, `y = 28`, `width = 116`, `height = 72`, corner radius `8` | Flat flag before waving. |
| Wave | `y' = y − 6·sin(2π·(x − 6) / 116)` | One full period across the cloth: crest on the left, valley on the right (`±6px`). Applied to every stripe, cross, triangle, canton, panel and border. **Emblems ride the wave without shearing:** discs, stars, crests and lettering go through `emblem.settle()`, which moves each one with the cloth and turns it by `0.45 ×` the local slope but keeps its shape. Subdivision flags use `settle()` in `gen_subdiv.py`, which also undoes the stretch from the source flag's aspect ratio; flags whose charge or lettering must follow the wave are listed in `KEEP_WAVE`, and wide emblems, star rings and rows of characters that would shear or split in `ONE_PIECE`. |
| Resulting bounds | `x: 6..122`, `y: 22..106` | Inside the Section 02 *Horizontal / Wide Objects* keyline; the `116 × 84` figure in Section 06 is the bounding envelope including wave. |
| Polygon density | Straight edges are densified to ≤ `2.0px` segments before warping | Warping a long straight segment would otherwise stay straight. |
| Wave shading | Horizontal gradient `x: 6 → 122`: `#2B1840` `0 %` (64 %) → `16 %` (86 %) → `8 %` (100 %) | Right valley shade; cloth has no catch-light. |
| Bounce | Radial at `(64, 110)`, `r = 52`: periwinkle `#858FFF` `45 %` → `#9CA8FF` `18 %` → `0 %` | Chromatic ground bounce. |
| Inner hem | `1.5px` stroke, `#A7B2DB` at `24 %`, inset `0.75px` | Keeps white fields from vanishing on white UI. A cloth that is plum ink or near-black blue edge to edge (`🏴 🏴‍☠️`) uses a periwinkle hem at about `55 %` so its outline reads on `#1E1F22`. |
| Contact shadow | Cloth silhouette, `translate(1.2 1.8)`, `#7E88B5` `22 %`, `stdDeviation 1.6`, **clipped to `4..124`** | Cool-lavender shadow (never neutral grey), bleed-safe (§12.2). |
| Base fill | Pearl ramp radial `#FFFFFF → #FAF9FF → #E9EBF6 → #C5CCE6 → #A7B2DB` | White fields are *lit cloth*, not paper. Where white covers more than `30px` of the cloth outline in one run, it is this base showing, and no coloured field runs under it to the edge (§12.10). |

### 13.2 Colour Substitutions

* **"Black" is plum ink.** Black stripes (Germany, Palestine, Afghanistan, Jamaica, Kenya, Estonia …) use the **Dark Slate/Plum** ink ramp (`#4A2540 → #3B1A2E → #26111F`). At `16px` they still read as black.
* **"White" is pearl.** White stripes/fields are the pearl radial above, never flat.
* **Each national colour is a three-stop ramp** (highlight → core → deep) run on a shared `135°` axis across the whole cloth, so a tricolour shades as one continuous object rather than three stickers.
* **Added flag ramps** (hue-shifted, never darkened toward black):

| Key | Highlight | Core | Deep | Used for |
| --- | --- | --- | --- | --- |
| `saffron` | `#FFC35C` | `#FF9A2E` | `#F27A2A` | India |
| `sky` | `#5CC0FF` | `#2B9CF4` | `#2B62F0` | Ukraine, Scotland, light-blue fields |
| `cobalt` | `#4A86FF` | `#2B62F0` | `#2D4AC0` | Russia, Union Flag field |
| `wine` | `#C41E4A` | `#9C1143` | `#7A0E36` | Turkmenistan guls, Qatar |
| `amber` | `#FFB36B` | `#D9803A` | `#A8582E` | Mexico eagle |

### 13.3 Heraldry Simplification Rules

1. **Faithful geometry first:** stripe counts, proportions, canton size, emblem position and colours are official. Horizontal stripes and cross arms keep their official fraction of the flag's height; vertical bands and the hoist position of a cross keep theirs of its width. Only *detail* is reduced.
2. **Hairline floor:** no stroke thinner than `1.2px` at `128px` (`0.15px` at `16px` would vanish). Wheel spokes of an official count may go down to `0.7px` where `1.2px` would close them into a disc (India).
3. **Star rule:** stars get a same-colour round-join stroke (`0.4–1.6px`) so tips do not alias into needles. **Every star keeps its official number of points and its official turn**, alone or in a ring: upright on the EU flag, turned along the arc on Venezuela's. The number of stars may be reduced when the official one would exceed legibility (the **United States** uses `13`, not `50`); sun rays only when there are more than `24`.
4. **Coat-of-arms rule:** reduce a coat of arms to its **2–4 most recognisable silhouettes** in their official colours and order. Leave parts out, but never swap in others or a generic shield. Trace new animals and figures from the original (`trace_charge.py`): freehand ones came out as ducks. Never render micro-detail, inscriptions, banners or text; on traced subdivision flags lettering is whole or gone. An emblem that lies inside one stripe on the real flag stays at least `0.5px` clear of both edges after `settle()`, because the stripe slants more than the emblem; one that officially touches them (Ghana, Lebanon) ends on the edge.
5. **Inscription rule:** Arabic/Kufic edge text (Iran), national mottoes and similar are **omitted**; the white band stays clean. Where the script *is* the emblem (Iraq, Saudi Arabia) it is real lettering, from an OFL Noto font (`extract_arabic.py`) or traced from the original, never a squiggle.
6. **Union Flag canton** (UK, Australia, New Zealand and the Blue Ensign territories): one `ujack()` helper builds it parametrically — white diagonal strips `0.10·h`, counter-changed red strips `0.033·h` offset by `0.033·h`, white cross `0.30·h`, red cross `0.17·h`.
7. **Subdivision flags** (England, Scotland, Wales) use tag-sequence stems (`1f3f4-e0067-e0062-…-e007f`).
8. **Identical flags share one function, never a copy of its numbers:** French Guiana, Guadeloupe, Clipperton, Réunion, Mayotte, St. Martin → French tricolour; Bouvet, Svalbard & Jan Mayen → Norway; Caribbean Netherlands → Netherlands; Ceuta & Melilla → Spain; U.S. Outlying Islands → United States; Diego Garcia → British Indian Ocean Territory; Heard & McDonald → Australia. Each still gets its own namespaced file.
9. **Current flag wins:** the flag in current use that major emoji vendors show. Afghanistan therefore uses the **2013–2021 republic tricolour**.

### 13.4 Non-Rectangular and Non-Country Flags

* Silhouettes other than the `116 × 72` rectangle (Nepal's double pennant, the triangular flag, crossed flags, the chequered flag) keep the **same wave, satin, hem, bounce and shadow**, applied to their own outline. Subdivision flags always use the rectangle: the fields of a swallow tail or streamer run on to the fly, and the transparent ground of the source is never drawn.
* **No flagpoles anywhere.** A pole breaks the keyline and clutters `16px`; a triangular flag is a waving pennant cloth.
* Pirate flag: plum-ink cloth with a pearl skull-and-crossbones carrying the periwinkle hem; white flag: pearl cloth that depends entirely on the hem for separation; rainbow/transgender: banded ramps from Section 04.4 with hue-shifted bands.

### 13.5 Flag QA Checklist

* Wave is identical across the set (compare the left crest and right valley on any two flags).
* The hem is visible on white fields at `48px` on `#FFFFFF`.
* At `16px` on `#1E1F22` every flag is distinguishable from its neighbours in the contact sheet.
* Colour-weight sanity: no flag is visibly darker or lighter than the set average.

---

## 14. Smileys & Emotion Production Addendum (Amends Sections 03, 05, 06)

### 14.1 Shader 5 Revision — The Halo Is a Lower Crescent, Not a Ring

Review feedback showed the cream socket halo reading as "white overlapping the rest of the eye" because it peeked out on the **sides** of the lens. Shader 5 is therefore tightened:

* The halo ellipse has **zero outward X offset** and the **same width as the lens**.
* It is **clipped to the region below the lens' horizontal midline**, so only a thin lower crescent is visible.
* The warm grounding shadow behind it receives the **same lower-only clip**.
* No halo, catchlight or white may ever extend beyond the lens' leftmost and rightmost extremes; only eyes with whites (§5.2) show white around it.
* For half-lidded eyes the catchlight is pushed **below the lid line** so it never sits on the skin.

### 14.2 Expression Construction Rules

* **Tilted expressions** (`🤣`; also the rotated smile of `🙃` and the head-shaking faces): rotate the *features group* only (eyes, brows, mouth, blush). If glossy eyes rotate with it, turn their catchlights back with `eye(tilt=…)`. `🤪` tilts only its mouth and tongue (`20°` to the left); its mismatched white eyes stay upright, with pupils pointing in opposite directions. The face base gradient and bounce stay **un-rotated** so the `315°` key light never moves. Liquids (tears) live in **world space** so they fall down-and-outward whatever the tilt.
* **Squeezed chevron eyes** (`🤣 😆 😝`): a single `>`/`<` stroke `≈7px` with round caps and joins, masked sheen (§12.1), `+1.7px` soft shadow.
* **Brow omission is deliberate** on faces whose meaning is carried by the mouth or eyes alone. `🫤` (face with diagonal mouth) has **no eyebrows**: the lopsided mouth is the entire expression, and a lone raised brow made it read as `🤨`.
* **Kiss mouths** (`😗 😘 😙 😚 😽`): one plum ink stroke with two lobes pushed to the right, from `kiss_d()` in `scripts/lib/mouths.py`. The lower lip is the smaller lobe, so it does not read as a digit 3. Never a ring or an open oval: those read as a gasp or a doughnut.
* **Hands on faces** (`🤭 🫢 🫣 🤫 🤔 🫡 🤗`): hands are **paler than the face** (`SKIN` in `hands.py`) with an edge line that does the separating, like the monkey hands. The contact shadow is one small blur (offset `1, 2`) drawn under eyes and mouth: a wide dark one reads as a dirty glow. They follow §15.3 staggered-finger anatomy and must **not** cover features the emoji is meant to show (`🤗` hands sit outward and low so the open smile stays visible).
* **Hand shapes on faces:** every hand on a yellow face comes from `scripts/smileys/hands.py`: one union of parts under one gradient, never a palm laid over the fingers like a plate. Where a digit runs over the hand, its contour goes on as a crease that thins to nothing. Stacked horizontal finger bars are banned here too (§15.5 C.12); only the curled fingers of `🤔` lie in a row, each shorter than the one above.
  * **Edge line:** one opaque line (`EDGE`, `1px` visible) runs round the union, the same on and off the face. Without it the hands melt into the face at `48px`; at `1.6px` it reads as a sticker outline. Monkey hands get a thinner one (`~0.8px`) in dark brown. This is the one exception to §12.7.
  * Hands on the cheeks (`😱`) cup the face: heel under the jaw, fingers on circles round the middle of the face, fingertips at the temples, the outer edge within `2px` of the edge of the face, no wrist. `🤔` has a straight index along the chin. `🫡` salutes with the right hand, on the left of the picture. `🥱` holds a hand in front of the lower half of the open mouth and has no tear.
* **Tongue out (`😛 😜 😝 🤪 😋 🥵`):** use `tongue_out()` (or `grin_tongue()` for the standard grin). The tongue is one shape swept along a root-bend-tip curve. Its sides are near parallel: it is widest where it crosses the lower lip and covers the seam, then narrows a little to a round tip. Fill, edge line and crease fade in together inside the mouth, so no back end shows and no line starts or ends on the skin. No sheen stroke: the tongue is matte. Rejects: a closed outline visible inside the cavity (reads as a sticker), a waist at the lip (a slab of meat), and a tab pasted under a closed smile line. `😋` is the one closed mouth: its tongue comes out from under the ink line, which is drawn over it and shades it (`cast=`). Animals follow the same logic: `🐶 🦮` have an open mouth behind the tongue.
* **Sibling grins must differ at `16px`:**
  * `😃` has visibly bigger eyes than `😀` (`rx 10.6 × ry 15.2` vs. Tier-2).
  * `😁` and `😄` have smiling closed-eye arcs, never open eyes.
  * `☺️` has closed downward arcs, blush and a broad smile. `😌` keeps the smaller smile.
  * `🤭` giggles: smiling arcs and blush behind the hand.
* **Winks (`😉 😘 😜`, brand icon):** the closed eye is sized and placed from the open lens beside it (`rx`, `ry`, centre `cy`), never drawn at full both-eyes-closed size. Build it with `wink_eye()` in `scripts/smileys/gen_lane_A.py`: arc apex at `cy − 0.35·ry` (about `4px` above the lens centre), chord `2·rx + 1` (the lens width), rise `ry`, ink `r = 2.8`. A full-size arc (`w 22`, `r 3.4`) with its apex below the lens centre reads as a dropped, heavier eye. The chord floor keeps the arc at the R1 `21%` minimum.
* **Closed-eye pairs** (smiling arcs `😄 😁 😂 😊 🥰 😋 🤗 🤭 😙 🥳 😸 😽`, downward arcs `☺️ 😚 😮‍💨 😌 😪 😴 😞 🥱 🤤`) use the same smaller scale: chord `×0.83`, rise `×0.8`, ink radius `×0.8` against the old `22px`/`r 3.6` arcs (`CLOSED_*` in `gen_lane_A.py`, `closed_arcs()` in `gen_lane_B.py`). Each arc keeps its visual centre, so the eyes do not move. Downward arcs add `1px` to the chord to stay above the R1 `21%` floor. Squeezed chevrons and line eyes (`😆 😝 🤣 😑`) are not closed arcs and keep their size.
* **Closed eyes never sit under brows** (`😮‍💨 😞 🤤`): two dark bars per eye read as stacked brows (§5.2). `😞` shows disappointment with drooping closed arcs and a frown alone. The one exception is `😭` (§5.2).
* **`😩` is half-lidded** (brows act as lids, no lid stroke), so it differs from the wide-eyed `😨` at `16px`.
* **Props never shrink the face.** A face that carries a prop (Zzz, party hat, halo, hearts, hair puffs, tufts, mask straps; also `👺 🤡 😷`) stays at scale `≥ 0.88` (`r ≥ 49`) and lets the prop overlap the face or use the trim zone. Only the head-motion faces (`🙂‍↔️ 🙂‍↕️`), whose arcs need the side margin, go down to `0.76`. A face at `0.8` or less next to its siblings reads as a different, smaller emoji.
* **Marks that sit on the UI background, not on the face, use a mid-value colour.** The head-motion arcs of `🙂‍↔️ 🙂‍↕️` are rose `#F25782` with a `#FFC2D3` ridge, the same colour as the People motion lines. Plum face ink is reserved for features drawn on the face, because it disappears on `#1E1F22`.
* **Near-black objects get an inner rim.** `🖤` carries a periwinkle (`#B3BCFF`, `50%`, `5px`, `blur 1.2`) rim stroke clipped inside the heart and shifted up-left, so only the lower-right edge (away from the key light) lights up. It separates the heart from dark UI at `16px` and never haloes on white.
* **Steam and breath (`😤 😮‍💨`):** `😤` has two small nostrils on the skin; just below each, a thin jet starts and swells into a puff over the cheek, clear of the mouth corners. The breath of `😮‍💨` starts at the lips, with no skin between. Never loose clouds.
* **Folds in clouds on faces (`😶‍🌫️ 😮‍💨 😤`):** a few tapered folds show that the lobes overlap. Each fold starts at a notch in the outline, follows the rim of the front lobe for about `40–60°` over the lobe behind it, and fades to a point. Use periwinkle (`#A7B2DB` or the cloud's own hem colour), at most `2px` wide, and at most one fold per notch. Stagger the notches: folds that face each other read as a ring, and folds in line read as an S. No full circle arcs and no fold that starts inside the cloud.
* **Props that overflow** (hats, hearts, clouds, tissues, tears) may use the `4..124` trim zone but must keep every blur tail inside the guard (§12.2).

### 14.3 Cat, Monkey and Creature Faces

* **Cat ears are part of the head silhouette.** Ear bases are tucked **inside** the head circle and both ear edges run into the head in a soft bend, with no straight line from tip to cheek and no hollow under the ear. A flat "shelf" where an ear meets the cheek is a rejection. Inner ear = pink gradient with round corners, ending before the skull. Whiskers = `2` per side in opaque warm brown, `2.6px` at a round root on the cheek and tapering to a point outside the face.
* Monkey faces: brown plush ramp (Brown/Wood family), cream muzzle and eye patches, plum eyes with Tier-2 catchlights; hands are plump mitten hands with **unambiguous coverage** (eyes / ears / mouth). Finger seams run only between the touching fingers and stop at the palm's top edge, and there is no thumb crease (§15.5 D.15). The two hands touch only at an edge: `🙈`'s thumbs point outward, and `🙊`'s hands meet fingertip to fingertip over the mouth with the thumbs tucked, never crossing (§15.5 E.16).
* Creature faces (`👹 👺 👽 👾 🤖 💩 🤡 👻`): follow the same sphere and bounce logic with their own colour family; white elements on the outline carry the periwinkle hem. `👺`'s long nose grows from a broad base with one nostril between the eyes and tapers to a small rounded tip at the lower-left edge of the face. It has no bulb, and it stays clear of the pupils and the mouth. It is lit a step brighter than the face and casts a deep shadow, so it reads as a protruding snout rather than a capsule stuck on. Its gold eyes are `28 × 25` with plum pupils of `13.2 × 15.6`.
* **Detail on creature faces goes on hard or layered parts, not on blank skin, fur or cloth.** Horns carry three tapered growth ridges, the same set on `😈 👿 👹`. `💀` has one unbranched crack from the crown edge, and `☠️` inherits it. `💩` has fold grooves along its tiers, `👺` has two strands in each white brow, and `🤖` has corner rivets, an antenna collar and grooved ear bolts. Tried and removed: crown stripes on the cat faces (they read as claw marks, then as stuck-on tabs, and crowd the brows of `🙀 😿`), hem folds on `👻` (a bib, then tusks) and curl seams on `🤡` hair (dirt, because only a sliver of hair shows).

### 14.4 Hearts and Emotion Symbols

* All heart colourways copy the `2764` plump master silhouette and swap only the `<defs>` ramp and the matching ambient-bounce hue from Section 04.4. The extended `2661` has the same outline, and `1f394` its lobes and cleft.
* Emotion symbols follow the keyline table: tall or wide objects on the object keylines, badges on the `98 × 98` tile. Pure marks (anger, collision, dizzy, sweat, ZZZ) are **self-lit emissive**.
* **Pierced hearts (`💘`):** the arrow passes *through* the heart. The fletching and rear shaft are drawn behind the heart, and the front shaft and head are drawn over it. An arrow lying entirely on top is a reject.
* **Kiss mark (`💋`):** a symmetric, untilted lip print with a centred seam.
* **Anger symbol (`💢`):** four thick round-capped red strokes, one per quadrant, each bending toward the centre and leaving an open cross between them, spanning about `108 × 108` and centred.
* **Fight cloud (`🫯`):** a scalloped pearl dust cloud with a golden fist and a blue-trousered leg in a red sneaker that separate from the cloud by colour, plus gold stars.
* **Thought balloon / dashing away:** pearl bodies need a stronger periwinkle gradient hem because they sit alone on the canvas; wind streaks are `10–12px` thick with curled ends.

### 14.5 Detail Hierarchy Reminder

Hero faces get the full Tier-1/Tier-2 eye system. The moment a face becomes a **secondary** element (a face on a cat body, a face in a cloud) detail may drop one tier, but eye halos still follow §14.1.

---

## 15. People & Body Production Addendum (Amends Sections 05, 06, 07, 08)

### 15.1 Engine Architecture

* **One library, two lanes.** `scripts/people/core.py` is the shared actor library (heads, Tier-4 eyes, thin smiles, ears/neck, hair back/front styles, torsos, wardrobe, skin/hair tokens, `assemble()` / `write_svg()`). It is changed **additively only**.
* **One light for people** (`scripts/people/light.py`). Every form (head, hair, shirt, limb, shoe) is a closed outline with one diagonal gradient (lit core → falloff, `lit_stops()`), a soft narrow light edge towards the upper left and a deeper edge away from it. The edge is not a shine (§3): it is the highlight colour of the same ramp. No round, airbrushed volumes, no coloured bounce along the bottom of a garment, and no edge where one part grows out of another or in an armpit.
* **Hands** have their own library, `scripts/people/hands.py`: palm blobs, staggered curled fingers, unified thumb curves, side hands, fists, pointing, pinching, handshake and cuff helpers, all driven by the same skin ramps.
* **Tokens** live in `tokens/palette.json` (skin ramps with `rimBounce`, hair swatches, wardrobe ramps for the `12` accent families, ink ramp). Generators read it; nothing hard-codes a skin hex.
* **Everything is generated.** No People file is hand-edited; generators are deterministic and idempotent.
* **Matrix expansion:** a *design* is defined once and expanded across gender (`♀ ♂ ⚧`), Fitzpatrick tone (`🏻 🏼 🏽 🏾 🏿`), direction (`➡`) and multi-person tone combinations.

### 15.2 Dark Skin Tones Need Active Separation

`1f3fe` and `1f3ff` skin, especially with dark hair, merge into dark UI backgrounds at `16px`. Rules:

* **No rim light on people.** Skin and hair have no outline or glow in any tone: the former periwinkle rim read as a blue aura on white. Separation comes from the ramps themselves. The plum gloves in the extended set are objects: they carry the inner rim of §20 (`glove_rim()` in `wave14_hands.py`), never an outer glow.
* **Dark hair** has no sheen ribbon. Its ramp ends at `#46304E`, never near black, so the edge stays visible on `#1E1F22`; the volume starts at the mid-tone (`#583754`). The ramp is the same in every skin tone.
* Dark-skin silhouettes must still be shaded with the **sunset logic** (highlight → core → falloff → edge → rim bounce), not flat brown.
* Fantasy complexions (zombie green, genie blue, fur) are additive ramps with the same five keys; they are **never** a Fitzpatrick substitute.

### 15.3 Hand & Finger Anatomy Rules

Review of generated `1f44d` (Thumbs Up) revealed four recurring defects in `hands.py`: identical-width horizontal finger pills stacked edge-to-edge ("hot-dog stack"), kinked two-capsule thumbs, ruler-straight seam lines, and flat union shading across digits. All hand poses must obey the following anatomical standards:

* **Unified Palm & Thumb Silhouette:** Author the palm and extended thumb as **one continuous Bezier contour** flowing smoothly out of the wrist/palm—never two disconnected capsules joined at an abrupt kink.
* **Naturally Staggered Curled Fingers:** In fists and thumbs-up/down poses, curled fingers sit on the **curled side of the fist** (not spanning the full width of the palm) with realistic anatomical stagger: **middle finger longest**, index slightly shorter meeting the thumb base, ring tucked inward, and **pinky shortest and tucked lowest** (`~72%` of middle-finger reach).
* **Per-Finger Cylindrical Shading & Soft Overlap Shadows:** Give each curled finger its own vertical cylindrical gradient (progressively warmer/deeper from index down to pinky so lower digits pick up the bottom bounce) plus a soft chromatic contact shadow (`#CC5229`, `22%–24%`, `blur 1.6`, offset `translate(-0.8 2.0)`) cast onto the digit below. **Ban ruler-straight horizontal seam lines** (`L`) and matching hairline highlight bars across flat union fills.
* **Thenar (Thumb-Pad) Volume:** The thumb-pad is part of the **palm contour itself** (the palm blob bulges on the thumb side), never a disc on top (§15.5, rule 4).
* **No Global Fist Drop Shadow:** Remove whole-hand exterior drop shadows (§12.8); keep shadows strictly internal between digits and palm.
* **Finger Proportions & Nails:** Finger width `15.5–18px` (`rx = 7.75–8.7`), lineless, zero fingernails except `💅`.
* **Pinching hand (`🤏`):** the palm side, seen from beside the pinky. Index and thumb reach out to the left, their pads apart by a small even gap. The other three are folded on the palm and face the viewer, each lying over the next. Round ends on the far side point the fingers the wrong way.
* **Pointing at viewer (`🫵`):** the arm comes in from the upper right out of a blue cuff and the index runs down-left toward the viewer. It widens from the knuckle into a domed pad (pad radius **≤ 1.5×** the knuckle radius) that is the nearest and largest element and breaks the outline of the hand. The other three fingers are folded and the thumb lies low across the fist: an upright thumb reads as a thumbs-up. The pad gets a weak bottom bounce and no highlight. Never draw the finger hanging straight down (R17).
* **Side hands (`🫱 🫲 🫳 🫴`)** are a flat open hand with the four fingers held together, rotated into place, with a cuff at the wrist: `🫱 🫲` palm side with the thumb on top, `🫳` back of the hand (no palm creases) drooping slightly, `🫴` palm up and slightly raised/cupped. Palms stay plain (`🫴 🤲`): a shaded hollow reads as a dent. The four must be told apart at `24px` by more than a small rotation. Never an edge-on "mitten" lump with stacked lines. **Pushing hands (`🫷 🫸`)** are turned side-on: the forearm comes in from a cuff, the wrist bends up, the palm faces the direction of the push, and the other fingers step out behind the index.
* **Two-tone handshakes:** both hands share scale and contrast.

### 15.5 Hand Construction Rules (Mandatory, from the hands review)

A full render review of every hand found the same handful of construction mistakes repeated across many glyphs: fingers lying *on* the palm with round root caps, stuck-on thumb discs, floating crease lines, thumbs rooted on the wrong side, and digits stacking over each other. These rules are binding for every glyph that contains a hand, in any lane. The `hands.py` helpers named below implement them—use the helpers, do not re-solve these by hand.

**0. The skeleton (`scripts/people/skeleton.py`).** Every bare finger gesture is posed with joint angles, never with coordinates.

* One set of bones, widths and knuckles serves all hands. A pose names the angles of its fingers (`knuckle`, `middle`, `tip`, `splay`) and thumb (`out`, `lift`, `bend`, `tip`); a finger it leaves out is straight. `LIMITS` holds what a hand can do, and an angle outside it raises `JointError`.
* The joints are points in space. A `Camera(yaw, pitch)` projects them straight on to the page, so foreshortening, draw order and the outline of the palm follow from the pose. Turning on the page is the pose's own `rot`. Pick the camera that shows the gesture: the front for raised fingers and fists, the pinky side (`-40…-60`) for `👌 🤏`, the thumb side (`105…120`, mirrored) for `🤌 🫶`, the back (`180`) for `🤚 👆`.
* **Roots are seamless.** A straight finger reaches about `13` units into the palm (`Hand.root()`), so its round end never shows at the side of the hand. `fillet()` rolls a ball into every corner between a digit and the palm: small between fingers, wide in the web of the thumb (`web=` sets it where a loop has to stay open), and very wide on the outside. The palm is drawn twice, below the digits for the outline and above their roots with a blurred edge (`part.soft`), so finger shade fades out over the root instead of stopping in a line. Check joins at `500px`: no step at the index or pinky, no shade cut off across the palm.
* A new pose starts from an existing one. `Hand.gap(a, b)` measures the space between two fingertips.
* The joints guarantee anatomy, not meaning: a possible hand can still be unreadable, so the review gate (F) applies to every pose.
* Drawn without it: `🫰` (its V needs a longer reach than the bones allow), hands on props or in each other (`✍️ 🤳 🙏 🤝 🤲`), `🫵 🫴 🫷 🫸`, bust hands, and the hands on faces.

**A. Where a digit meets the hand (the root)**

1. **Extended fingers and an extended thumb grow out from *under* the palm.** Mark them with `ext()` (or build them with `finger()`, which does it) and give the palm blob `name="palm"`; `Group` draws every `ext` part *before* the palm so the palm edge hides their round base caps. A finger drawn on top of the palm—showing a rounded bump plus a contact-shadow arc at its base—is a reject.
2. **Digits that lie on the palm (folded thumb, a thumb on a fist, fingers wrapping a prop) use `melt()`.** Its tip half casts the contact shadow; its root half is drawn *after* it with no shadow and no sheen in the same skin gradient, so the root dissolves into the palm. Never end a lying digit in a round cap or ball.
3. **Roots stay inside the silhouette.** The root circle of any melted or `ext` digit must sit fully inside the palm contour (keep its edge `≥ 2px` inside). A root that pokes past the palm edge reads as a knob. The usual place is beside the wrist, where the round root of an open thumb showed as a raised bump. `audit_pose()` measures this (`root-knob`) and refuses to write the glyph.
4. **No separate thenar/thumb-base disc** (`ell(...)` on top of the palm). The palm contour supplies that volume (§15.3).
5. **`ext` must survive re-placement.** Two-hand compositions copy parts through `placed()`/`xf_part()`, which must carry the `ext` flag; check two-hand glyphs (`🙌 👐 🤲 👏`) after any change to the hand kit.

6a. **A digit's shading only shows where that digit is visible (enforced in `render_skin`).** Each digit's shade stroke is masked to the digit minus every part drawn after it, with a feathered (`blur 1.8`) edge. Without this mask, the shading of a finger or thumb that is `ext` (under the palm) painted straight through the palm, and the digit read as lying on top of the hand.
6b. **One continuous body gets one gradient.** If a body is split into several groups only for draw order (the heel of a side-on fist and the thumb pad drawn over the finger rolls, or `💪`'s arm and its fist), give them the same `Group(share=...)` key. They then share one gradient box, so the join shows no colour seam. That body's contact shadow lands only on the parts it actually covers (`shadow_on=`), never on its own other half. The smiley hands use one gradient box for the whole hand for the same reason.

**B. Thumbs**

6. **The thumb is rooted on the thumb side of the palm.** In palm view of a right hand, that's the viewer's left, at the lower edge. It must never cross, touch or pass through the pinky or the curled ring/pinky fingers.
7. **An open-hand thumb is one smooth curved digit** (`smooth()` through 3 points, tapering `~11.8 → 9.2`), emerging from under the palm's lower-left edge. The palm carries the thumb (`thumb_palm()`): its contour follows the thumb's outer edge and runs into the heel as one convex curve, with a soft web between thumb and index. The heel is a plain rounded end with **no bump, corner or notch at the wrist**. It is never two capsules with a visible joint, and it has **no fold-crease line** drawn on the palm beside it.
8. **A folded thumb** (`ACROSS` in `skeleton.py`) lies across the curled fingers, foreshortened towards the viewer, and leaves the knuckles free. It never ends in a round bulb at either end. Such a thumb reads as phallic, which happened on `✊`.
9. **The back view tucks the thumb along the side** of the hand (no thumb across the back). It is `ext`, drawn *under* the back of the hand, so only its outer curve shows past the edge (`👆 👇 👈 👉`).
9a. **A loop made by two digits (`👌`) sits outside the palm.** The index curls out of the palm's upper-left edge and the thumb rises from the thenar side, and their tips stop `3–4px` apart, round a clear hole. Both roots are inside the palm, and the loop chains carry no sheen. A loop centred on the palm edge is half covered and reads as a knob.
9b. **A folded thumb on a smiley fist (`🤫`)** follows rules 2, 3 and 8.

9c. **Wrists.** A hand without a sleeve has no wrist: the palm closes in the rounded heel of rule 7. A hand with a cuff always has one: the palm narrows into a straight wrist that runs **inside** the cuff, and the cuff is drawn over it (`👆 👇 👈 👉 🫱 🫲 🫳 🫴 🤛 🤜 🫵`). A ball-shaped palm resting against a sleeve is a reject. Every cuff carries one hem seam (`hem_seam()`): a single line in the ramp's shadow colour, `1.5px`, opacity `.42`, parallel to the opening the hand comes out of, at 30% of the cuff's depth and clipped to the cuff. No buttons, stitches or second line.

**C. Curled fingers**

10. **Palm view:** each curled finger is a knuckle-topped stub lying on the palm (rounded top = knuckle, rounded bottom = fingertip pressed in), staggered (**middle highest, pinky shortest and lowest**), `cast=True`, no sheen.
11. **Back view:** the curled fingers show as a row of knuckle humps rising just above the top edge (drawn `ext`, under the back of the hand). The back stays plain: no grooves run down from the valleys.
11a. **Fingers bend at joints.** A bent finger is straight between its joints and turns only close to them (`bent()`, used by the skeleton). A finger that curves along its whole length (`smooth()`) reads as a tentacle.
12. **Ban identical horizontal bars across a square fist** (the old `☝️ 🖕 👆–👉` look) and ban stacking three or four equal pills on top of each other.

**D. Overlaps and shading**

13. **Crossing digits (`🤞 🫰`):** the digit underneath shows its shading only where it is visible (6a), so nothing reads as translucent.
14. **Tubular shading is uniform.** Every limb and digit chain (fingers, thumbs, curled stubs and rolls, knuckle humps, arms, legs, sleeves) gets the same tube shader, whatever its legacy `sheen` flag: ONE continuous shade stroke `0.62 r` away from the `315°` light (`width 0.7 r`, `opacity .3`, `blur 1.3`; `.4` on `1F3FE` and `.46` on `1F3FF`, both `blur 2`, so fingers stay apart without reading as slots). Metal limbs (`🦾 🦿`) add ONE lit stroke `0.4 r` toward the light (`width 0.42 r`, `opacity .34`, `blur .9`), following the chain's local normal and trimmed at the root and tip (`kit_lane_B.tubular()` / `render_skin`). A single path per chain cannot stack or dash at the joints of a subdivided chain, which is what used to cause red/white blotches. Exempt: melted roots (they must dissolve into the body) and bodies built with `as_body()` / `tube=False` (torsos, pelvises, necks, shoes, hair and manes). Lane A limbs use `lib_lane_A.tube_abs()` / `tube()` with the same numbers and the same colour derivation; hand-drawn one-off sheen lines on limbs are banned.
15. **No drawn lines between fingers.** Creases at the fork, seams along touching fingers and grooves between curled ones were all tried: they look scratched on and run over the neighbouring finger. What separates two fingers is shade that follows the edge of the one in front: its contact shadow, and `part.halo = True` where its lit edge lies over the other finger. Hands on faces keep the thin creases of their edge line (§14.2).

**E. Compositions and props**

16. **Two hands never stack fingers over each other.** They may touch at an edge (pinky edges for `🤲`, thumb tips for `🙌`), but the fingers of one hand must not lie across the other hand.
17. **Handshake (`🤝`):** two forearms rise from cuffs in the lower corners into one clasp. Never two fists side by side.
    * *Construction (`pose_handshake()`):* the near (right) hand shows its back and wraps four fingers over the far (left) hand. The far hand's thumb is drawn last and closes over the near hand's web, and its fingertips come out below. Each hand holds the other, so two-tone pairs still read as one clasp. No seams run between the wrapped fingers.
18. **Hands holding a prop are built in prop-aligned coordinates** (distance along the prop, offset across it; confirm the sign of the normal against a render).
    * **Pen (`✍️`):** the index lies along the top of the pen and the thumb pinches from below, with a sliver of pen visible between their tips. The rest of the fingers curl under the hand, and the nib touches the ink mark.
    * **Phone (`🤳`):** the fingers wrap across the phone from under the hand (roots hidden), with the fingertips curling at the far edge and the thumb along the near edge.
19. **Framing:** a hand fills the keyline like its siblings. Wide or foreshortened poses (`🫵 🤙`, splayed hands) get a smaller `box` so they don't read as zoomed in.

**F. Review gate (required before a hand change is accepted)**

* **Automated audit:** `build_pose()` runs `audit_pose()` on every lane B hand and body pose and refuses to write the glyph if a group has an ellipse centred on its palm after the palm (thenar disc, A.4), or a digit longer than `20` units drawn after the palm with its root inside and its tip outside (an extended digit lying on the hand, A.1). `melt()` digits and short curled stubs (C.10) are exempt. Smiley hands are not audited yet.

* Render every touched hand glyph at **≥ 300px and at 16px**, plus at least two Fitzpatrick tones including `1f3ff`. Changes to shared helpers (`skeleton.py`, `open_hand`, `melt`, `Group`, `xf_part`) require re-rendering **all** hand glyphs, not only the one being fixed.
* Check every rule of A to E, and look for blotches.
* Regenerate with `python3 scripts/people/gen_lane_B.py --group hands` and pass `bun run lint src/regular/02-people-body`.

### 15.6 People & Body Review Pass (Normative)

A render review of all `390` base People & Body glyphs (plus every `1f3ff` variant on `#1E1F22` and the mixed-tone pairs) produced these rules. They extend §15.3–§15.5.

**Hands**

* **Side-on fist:** `👍 👎 🤛 🤜` are the front-view skeleton fist laid on its side. `💪` is an upright one, palm towards the shoulder, whose wrist runs on into the forearm. `side_fist_groups()` serves only the extended pointing hands seen from the thumb side.
* **Pinching hand (`🤏`):** the palm side, seen from beside the pinky. Index and thumb reach out to the left, their pads apart by a small even gap. The other three are folded on the palm and face the viewer, each lying over the next. Round ends on the far side point the fingers the wrong way.
* **Pinched fingers (`🤌`):** seen from the thumb side and a little from behind, with a cuffed wrist. The fingers bend at the knuckle and lean in, each stepping out behind the one before, and their tips gather on the tip of the thumb. A small opening stays between thumb and index. A closed bundle with lines running to one point reads as an onion.
* **Heart hands (`🫶`):** seen from the thumb side. The fingers arch over and come down to meet at the cleft; the thumbs are straight and run down to meet at the bottom point. The palms sit low at the sides.
* **Thumb signs (`1faf9 1fafa`):** an upright skeleton fist seen from the palm side, the thumb held straight out to the side. `1fafa` is `1faf9` mirrored.
* **Folded hands (`🙏`):** two hands pressed palm to palm, fingers up, turned slightly toward the viewer: each hand shows four narrow fingers side by side (`ext`, under the palm) stepping down from the tallest at the centre seam to the pinky at the outer edge, with grooves between them; the thumbs lie along the inner edge (`melt()`); the palms taper into the wrists. The two halves touch only along the centre line.
* **Flat hands (`👏`, the `🫱–🫴` family):** the fingers are held together. Knuckles are pulled in (`xoff ≈ ±2.4`) so there are no gaps between fingers for another hand's fingers to show through. Clapping is two flat hands turned the same way, joined at the heels and open at the fingertips. The near one hides the far thumb.
* **Fork of two raised fingers:** the top of the palm lies below the knuckles, so the fingers part where their own edges meet, not on a flat ledge.
* **No blurred shadow under a sleeve cuff** (`cuff()`), a bone or a hearing aid. That shadow reads as a floating halo (§12.8).
* **Ink marks next to props use a mid-value colour that reads on both themes** (`✍️` uses the pen's violet `#9E5CFF`, not plum ink).

**Body parts** are one continuous contour each, with interior detail drawn as filled, softly shaded shapes rather than floating blurred strokes:

* `👃` is a single wedge: a narrow bridge flaring into a rounded tip and wings, with the nostrils as soft shadows. It never has a separate shaft, ball tip or side balls.
* `👂 🦻` have a lobe and a tragus notch, a recessed concha bowl lit from the upper left, and one antihelix ridge.
* `🦵` is a thigh, a shin that is fullest at the calf and slim at the ankle, and a `shoe_shape()` foot, joined by `fillet()` in every inner corner. `🦿` is its mechanical sibling.
* `🦶` is seen from above: a heel-to-ball sole with five toes, the big toe largest. The sole is drawn again over the toe roots with a soft edge, like the palm of a hand (§15.5 0).
* `💪` is one arm contour: shoulder, peaked bicep, a notch at the inner elbow, then the forearm, which narrows into the wrist of the fist.

**Figures and scenes**

* **Water** (`🏊 🤽 🚣`) is **one continuous body** under the figure, with a wavy surface and a shallow convex underside, so it is lens-shaped: never separate strips, a straight-sided tub or a trapezoid. Depth is drawn *inside* that silhouette. Under swimmers it is opaque, ends in points and is at most a sixth of the glyph width high (`patch_of_sea()`): the body is cut at the waterline and no limb shows through.
* **Activity siblings must differ by more than colour.** `🚵` adds a two-peak mountain backdrop and fat tyres over `🚴`.
* **`🤸` is a cartwheel:** hands planted wide on the ground, the head between the arms, the legs scissored into a star. It has no ground shadow.
* **Head tilt pivots on the chin point** (`18` head units below the centre). For large tilts (an inverted head), offset the placement by `(-k·sin t, -k + k·cos t)` with `k = 18·s`, or the head detaches from the neck.
* **Gestures are busts** (`🙍 🙎 🙅 🙆 💁 🙋 🧏 🙇 🤦 🤷`): cropped at the waist (`bust()`), with real hands (`bust_hand()`) and thick sleeves, so the face and hands that carry the meaning are large. Full bodies are for poses that need the legs. **`🙅`:** the forearms cross in a large X in front of the chest, open hands up beside the face.
* **`💆`:** the masseur's hands lie flat on the hair from above, without thumbs, which read as horns beside the face. The forearms come out of their own sleeves (`shirt2`) at the top corners, each ending in a white cuff, so they never read as the client's own raised arms in mitts.
* **Heads sit on the shoulders:** the neck shows only `~4–7px` between chin and collar (`🧖` used to float on a long neck).
* **Necks are columns, not balls.** Every bust neck comes from `core.neck_d()`: straight sides from under the jaw that end in the neckline. `neck_stops()` shades it, deepest under the chin and lit at the collar. Rejects: an ellipse under the chin, a neck brighter than the jaw above it, and a cast shadow round the neck.
* **Feeding (`🤱`, `🧑‍🍼` family):** the swaddled baby lies along the parent's forearm. Its head (`cradled_baby()`) is a newborn in profile: big cranium, full cheek, button nose, closed eye, fine hair. `🤱` draws the shirt aside and the baby is latched to the breast; the bottle version holds the teat at the mouth. The parent looks down. No cloth over the baby's face.
* **Pregnancy (`🤰 🫃 🫄`, `pregnant_side()`)** is a side profile facing left: the belly is the widest part of the outline and the near hand rests on it.
* **Hairy creature (`🫈`, `sasquatch_lane_B.py`)** is a sasquatch: cone-shaped head set into the shoulders, heavy brow, bare tan face, long arms, big feet, matted fur (`shag()`) that hangs in tiers: two on the torso and one on each upper arm, each ending in its own row of locks with a contact shadow. No loose V ticks on the coat and no pale gloss strokes (R15, R22). Never a human face with hair around it.
* **Boards and skis:** each foot stands on its own ski or flat across the board, and `ride()` turns rider and board together. `⛷ 🏂` go down a snow slope. `🏄` is barefoot with both feet planted. `🧗` is on the rock face, hands and feet on holds. `👯` dances. `🧖` is a towel-wrapped bust behind a bank of steam.
* **Open mouths at figure scale** use `open_mouth_xml()`: a wide smile with an upper tooth band and a tongue, or clenched teeth (`🏋️`). As on the smileys, the plum lip line is drawn over teeth and tongue so both sit inside the mouth. Never a plain dark wedge.
* **Kiss (`💏` and its sequences):** the two heads lean toward each other and the faces meet, with puckered lips at the point of contact and no hair across either face. Closed eyes and a heart alone are not a kiss: `💏` must differ from `💑` at `24px`.
* **Holding hands (`👫 👬 👭`, `🧑‍🤝‍🧑` and every gendered/toned `…‍🤝‍…` stem)** are drawn by `pose_pair()` in `front_lane_B.py`, `🧍` by the same code. Shoulders, sleeves and body are one outline with an open gap under each arm, and the held hands are two smooth hands with one thumb, never separate fingers. Each figure takes its own gender styling, clothes and skin tone. In same-gender pairs the second figure changes shirt and hair colour so the two stay distinct. The inner arms hang down and the two hands clasp between the hips. The outer arms hang relaxed at the sides.
* **`👯` and the `1f430` pairs** are two slim full-body standing figures, like every other activity figure, never two wide busts. Each person's arm uses their own sleeve and **their own skin tone**, and the inner hands clasp between them.
* **Wrapped headwear (turbans):** the silhouette is wider than the skull. Its lower edge dips over the forehead, the near side sitting lower, the way a ring around a sphere looks from eye level. The fabric folds follow that same curve, each with a soft contact shadow under it, and the sides roll into shade. A flat badge with straight diagonal bands is a reject.
* **Cradling hands (`🤰 🫃 🫄`, `plump_hand()`):** fingers held together and drawn under the palm, one gradient wide enough that the fingertips never reach the red edge stop, one soft contact shadow on the belly, and no gloss blob or seam lines.
* **Spread fingers carry no seams**. A foreshortened finger (`🫵`) carries no knuckle crease.
* **Generic uniforms carry no national symbols** (an astronaut gets mission patches, not a flag).
* **Uniform marks:** shoulder boards, yokes and sashes follow the shoulder curve of that figure's own torso and run to its edge; none ends in a straight cut in the middle of the shirt. Clip small marks to a slightly smaller copy of the torso (`on_shirt()` in `roles_lane_A.py`), because a second antialiased edge on the silhouette thickens it; bands and garment parts along the outline fill it (R12, §12.10).
* **Shoes:** only running and sports shoes and climbing shoes carry a sole strip. Everyday shoes stay plain: a quiet sole was tried on `🚶 🧍 🕺` and does not show at `48px`.
* **Gendered facial hair follows the gender:** a mustache or beard appears only on the `♂` variant (`🧞‍♂️`), never on the neutral or `♀` versions. Single gender-neutral stems such as `👲` (person with skullcap) have none.
* **Prop shadows stay on the receiver:** a prop's contact shadow is clipped to the shirt (or to the hair, for crowns and halos) via `shadow(on=...)`, never spilling past the figure (§12.8).
* **Headgear and hair:** caps and helmets fit the skull, with the brim growing out of the hem above the eyes. Hair comes out from **under** the hat, flush with its edge, and hangs behind the ear (`_hair_under_hat()`), so the neutral, `♀` and `♂` variants differ. A full hairstyle drawn behind a hat shows as a loose crescent beside the dome and is a reject. On busts, a hat narrower than the hair (`🧙`) sets `Actor.hair_top` so no hair shows above the brim.
* **Santa hats (`🎅 🤶 🧑‍🎄`):** the red cap fills everything between the fur band and its fold, so no hair shows above the band. Fur trim, pom-pom and collar use `fluff()`: many uneven tufts merged under one gradient, with short soft curls of shade. A row of equal, separately shaded circles reads as beads and is a reject.
* **Troll (`🧌`, `troll_lane_B.py`):** a stout full-body creature built on the hand engine with its own material palettes. Arms are `melt()` digits rooted in the torso, the hand closes round the club with separate fingers, and the ragged tunic, hair, ears and nose each cast a contact shadow on what they cover.
* **Held props sit where they are used:** a singer's mic grille sits beside the chin, with the handle angled down to the hand.

### 15.7 Limb Attachment (Normative)

`Figure.build()` in `rig_lane_B.py` attaches the limbs in one pass, so pose code only places joints. Busts and figures drawn without it follow the same rules:

* **Elbows and knees are joints.** A pose gives the shoulder and wrist (or hip and ankle) and `shape_limbs()` works out the joint between them: upper and lower bone keep the proportion of the rig (`UA : FA`), a limb is stretched by at most about a third, and the bend is a short curve (`bent()`), never a corner. The ends never move, so a hand stays on its prop.
* **No joint bends backwards.** Side-on figures face left: a forearm folds forward from the elbow and a shin back from the knee. `arm_chain()` and `leg_chain()` raise `JointError` past `10°` the wrong way (front views pass `side=False`). An arm swung back therefore has its elbow behind the body and the hand in front of the elbow: `🧑‍🦽` pushes the top of the rim, `🚶` swings a bent arm. Limbs written as bare `limb()` points are not checked, so check them by eye.
* **Shoes and bare feet** come from `shoe_shape()`: flat sole, low rounded toe, instep that rises to the ankle, heel. `shape_shoes()` turns every two-circle shoe into one, its sole away from the knee; set `part.sole` where that is wrong (the back foot of `🧎` lies on its instep). Never a pill. A foot kicked up behind (`🏃 🧎`) hangs from the shin with its toe down and the sole facing back.
* **Shoulders are at the top.** Every arm root lies `SHOULDER` (`1.5`) below the neck point, just under the chin. Seen from the front, `front_torso()` is widest at the shoulders, level with the arm roots, and narrows to the waist; on busts the shoulder line drops by `19` over its width and sleeves start about `14` below the collar. Arms that start lower grow out of the ribs. A hand on a grip keeps its place (`arm_chain(reach=...)`), and the elbow is worked out. `core.Actor.torso_d()` drops at most `19` (`KINDS["adult"]`), or a tall bust (`💑 💏 👪 🤱`) slopes like a bell.
* **Sleeves melt into the torso.** Every arm chain that ends at a hand is split by `melt_limb()`: the outer part keeps its contact shadow and sheen, and the shoulder root (the first quarter of the upper arm: more hides where the arm starts, and it seems to begin at the chest) is drawn after it with no shadow and no sheen. The run's contact shadow is cast from the outer part only (`render_skin(shadow_shape=...)`).
* **One garment, one gradient.** All runs of the same garment material share one gradient box (skin, shoes and gloves keep per-run boxes), so a sleeve in its own run shades exactly like the torso it grows from and the melted root is invisible.
* **Hands come out of the cuff.** `hand_part()` is a placeholder: the pass matches it to the arm chain ending at it and replaces it with a `mitten()` along the forearm direction (slim at the wrist, fuller at the knuckles, about `2.6 r` long) drawn **just before that arm**, so the sleeve end covers its root and casts its shadow on it. A hand with no arm ending near it keeps its own shape.
* **Shirt over pants.** In side views the hip seat and the near leg are drawn *before* the torso, so the shirt hem covers the hip and the thigh comes out from under it; the torso casts onto the pants, never the other way round. In front views the pelvis and hanging legs are no wider than the hem (radius: the last value of `r` in `torso_chain()`), and a thigh that swings out shows no knob at its root.
* **A raised bare arm** (`💃`) is drawn behind the bodice so its shoulder grows out from under it.
* **Heads sit on the shoulders** in every pose, including bows (`🙇`).
* **A hand that touches the face** (`🤦`) is a real hand whose fingertips run over the hair, because skin on skin has no contrast of its own, and whose bare wrist joins it to the sleeve. Never a round paw with radiating stubs.
* **Ears of turned heads** (`💏 🤰 🫃 🫄`) come from `Actor.turned_ear()`: a full upper rim, a small lobe and one fold, in the colour of the face, over its back edge. Never a plain orange oval on the hair.

### 15.4 Figures

* Tier-4 heads (`rx/ry ≈ 0.81–0.83`), glossy plum eyes with two small highlights (§5.2), slim brows, `2.0–2.2px` smiles, **no halos**.
* **Clothes:** a shirt ends in a nearly flat hem with a stitched band and its sleeves in straight cuffs with the same band (`hemmed()`, `sweep()`), never in a round U. Only singlets and leotards run on over the hips.
* **Trousers and shoes are one line:** the leg hangs over its shoe (`Figure._tuck_shoes()`), so no collar shows as a ledge. Shoes have a pale sole and a toe cap; bare feet have neither.
* **A raised arm** leaves the shoulder in one line: `armpit()` rounds the corner under it, so the shoulder of the body does not stick out below the arm (`🙋 🙆`). An arm that leaves the body at the shoulder casts no shadow on it; only an arm across the body does.
* Full-body figures face **left**; right-facing (`➡`) variants **mirror the geometry only** — gradients and lighting stay locked to `315°`.
* Silhouette figures (`👤 👥 🗣`-style) use a lavender-aubergine ramp so they work on both light and dark.
* Multi-person scenes use one scale and a shared baseline; back-row torsos receive the clipped chromatic separation shadow (`#2D1236`, `26 %`, `blur 2.2`).
* Each person in a couple/family takes its **own** tone token, so mixed-tone sequences are independent combinations.

---

## 16. Generator Architecture & Actual Repository Layout (Amends Section 08)

The generators are part of the deliverable. Authored SVGs are **build outputs**; the Python scripts are the source of truth.

```text
sillymoji/
├── docs/SILLYMOJI_DESIGN_SPEC_V1.md   # this specification
├── tokens/palette.json                # locked skin / hair / wardrobe / ink ramps
├── scripts/
│   ├── tools/                         # lint-svg.ts, svg-loop.ts, bbox.ts, build-fonts.ts, build-showcase.ts, sheet.py, qa_people.py
│   ├── lib/                           # refit.py (shared 4px bleed-guard refit helper), tokens.py (hero-face values from palette.json)
│   ├── font/                          # setup.sh, build.py, prep_colr.py, blur.py, uvs.py, parity.py, requirements.txt
│   ├── flags/                         # gen.py, flaglib.py, gen_lane_A/B.py, gen_fix.py, gen_subdiv.py, fetch_commons.py, trace_*.py, ref/
│   ├── smileys/                       # gen.py, gen_anchors.py, hands.py, lib_lane_A/B.py, gen_lane_A/B.py, gen_1f923.py
│   ├── world/                         # gen.py, objlib.py, reg.py, fit.json, activities/, animals/, food/, objects/, travel/
│   ├── symbols/                       # gen.py, symlib.py, pics.py, reg.py, groups/
│   ├── people/                        # gen.py, core.py, hands.py, troll_lane_B.py, lane A/B builders
│   ├── preview/                       # gen.py, glyphs.py, worklist.txt, fit.json
│   └── extended/                      # gen.py, extract.py, fit.json, worklist*.txt, waves/, data/
└── src/
    ├── regular/                       # Strict Unicode 18.0 RGI catalog (3,972)
    │   ├── 01-smileys-emotion/        # 172
    │   ├── 02-people-body/            # base stems + sequences/ (2,430)
    │   ├── 03-components/             # 9 swatch tiles
    │   ├── 04-animals-nature/         # 161 (ZWJ in sequences/)
    │   ├── 05-food-drink/             # 132 (2 ZWJ stems in sequences/)
    │   ├── 06-travel-places/          # 221
    │   ├── 07-activities/             # 85
    │   ├── 08-objects/                # 268 (+ sequences/ for ZWJ stem)
    │   ├── 09-symbols/                # 224 (flat; keycaps are <cp>-20e3)
    │   └── 10-flags/                  # 270
    ├── preview/                       # Unreleased RGI emoji candidates (e.g., Emoji 19.0), same <NN-group>/(sequences/) layout as regular/
    ├── extended/                      # Opt-in non-RGI Unicode emojis, same <NN-group>/(sequences/) layout as regular/
    │   └── 01-smileys-emotion/ … 10-flags/#   (no 03-components; subdivision tag flags are flat in 10-flags/, like regular/10-flags/)
    └── extended-preview/              # Unreleased or experimental extended-set candidates, same layout
```

**Conventions**

* Worklists (`lane_*.txt`) are TSV: `stem  name  unicode-subgroup  emoji-version`.
* Generators support selective regeneration (`--only STEM…` / positional stems / `--group`), always write into `src/`, and print `wrote N svgs`.
* **Output routing:** single-code-point, no-modifier emoji → `src/<set>/<group>/<stem>.svg`; any stem containing `200d` or a skin modifier (`1f3fb–1f3ff`) → `src/<set>/<group>/sequences/<stem>.svg`. `src/regular/`, `src/preview/`, `src/extended/` and `src/extended-preview/` use the identical `<group>/` folder names and routing (`scripts/world/reg.py` `DIRS` / `group_dir()`); the group is column 3 of each worklist. Non-RGI stems are filed under the group of their nearest RGI analogue (games → Activities, music/computer/office → Objects, sky & weather/vehicles/places → Travel & Places, hands/figures → People & Body, hearts/bubbles/faces → Smileys & Emotion, flags/pennants → Flags, everything script-, sign- or notation-like → Symbols).

---

## 17. Quality Register — Open Weak-Glyph & Generator Backlog

Items still open for second-pass polish (items resolved in Passes 1–2, Food Pass 1 and the generator items are tracked in §23, §24, §26 and §28):

| Glyph / Class | Problem | Recommended fix | Acceptance test |
| --- | --- | --- | --- |
| `🫂` Hug | Simplified silhouette | Second-pass pose | Distinguishable from siblings at `24px` |
| `🩲` | Flat fabric fill | Subtle woven/pleat shading without cluttering `16px` | Clean at `48px` and `16px` |
| Cat/monkey/invader micro-features | Fine at `128px`, mushy at `16px` | Slightly larger whiskers/ears, fewer fine strokes | Crisp in the `16px` inline strip |
| Hands, other poses (`✌️ 🤟 🤘 🤙 👌 🫰 🙌` …) | Still built from the original pill/finger helpers (straight seams remain on open hands); whole-hand shadow is gone, anatomy is not yet reworked | Extend the staggered-digit / per-finger-group pattern of `thumb_up_groups()` to open and gesture hands | Natural finger fan at `48px`; no ruler-straight seams |
| Single-prim `lit()` for strokes | Stroked single paths (`L()`) still use a `<mask>`; fine for `COLRv1` (§29) but heavier than a clip | Outline strokes once at author time and reuse `<clipPath>` | `< 1.1` mask per glyph on average |

---

## 18. QA Gate Status & Recommended Process Changes

### 18.1 Which of the Eight Gates Are Automated Today

| Gate | State | Implementation |
| --- | --- | --- |
| 1. Zero-bleed & keyline audit | **Automated (bleed)**, keyline semi-automated | `lint-svg.ts` rasterises at `128px` and rejects any non-zero alpha in the `4px` border; `bbox.ts` & `core.fit_report()` check bounds. |
| 2. Outline & pure-black lint | **Automated** | Colour rules (§12.5) plus rule `outer-stroke` (§12.7). |
| 3. ID namespace & clip hygiene | **Automated** | Full-stem prefix (ZWJ included), `duplicate-id`, broken `url(#…)` refs, `<use>` in `<clipPath>`, `clipPath-xor` (§12.1), filter units. |
| 4. `315°` lighting coherence | Manual | Contact sheet vs `1f97a`. |
| 5. Dual-theme contrast sweep | Manual | Ad-hoc renders on `#FFFFFF` / `#1E1F22`; should be scripted. |
| 6. Inline `16px` micro-legibility | Manual | Ad-hoc strips. |
| 7. `COLRv1` parity | **Automated** | `scripts/font/parity.py` (§29.4). |
| 8. 5×5 family harmony | Manual | Needs a contact-sheet generator surrounding each candidate with `24` approved glyphs. |

### 18.2 Recommended Additions

1. **Coverage gate:** compare `src/regular/**` against `emoji-test.txt` and fail on missing, extra or mis-named stems.
2. ~~XOR clip lint~~ — done (§12.1).
3. ~~Outer-stroke lint~~ — done (§12.7); a *mask-bloat* warning for single-path `<mask>` wrappers (§12.9) is still proposed.
4. ~~Neighbour-collision lint~~ — done (`duplicate-id`).
5. **Automated contact sheets** per subgroup and a `16px / 24px / 48px / 128px × 4 backgrounds` sweep (Gate 5/6) saved under `dist/qa/`.
6. **Weak-glyph register as data:** move §17 into `tokens/known-weak.json`.
7. **Incremental lint** (§12.6) and **CI determinism check** (regenerate and diff).

### 18.3 Process Rules From This Build

* **Generators, not hand edits.** Change the generator and regenerate every dependent stem (skin tones, genders, directions).
* **One writer per file.** Parallel lanes own disjoint stem lists and scripts; shared libraries change additively.
* **Review at full size AND `16px`.** Defects like halo slivers, awkward finger stacks, and outer-stroke hems hide on medium thumbnails—inspect at `300–400px` *and* `16px`.
* **Fix classes, not instances.** When a review catches a defect (halo slivers, whisker offset, hot-dog fingers, outer-stroke hems), fix the shared primitive (`objlib.py`, `hands.py`, `core.py`) so the entire class improves together.
* **Regenerate the whole group after scripted edits.** Prevents silent constant/import breakage across sibling builders.
* **Refit only what you changed.** `gen.py --refit STEM…` with the edited stems. Refitting a whole module moves glyphs whose drawing did not change and hides the real edits in the diff.
* **Generate, then lint, then build, then parity, in that order.** `qa:parity` compares against whatever font is in `dist/`. If the build failed or was skipped, the ΔE numbers describe the old font.
* **Prove there is no drift before a commit.** Stage the SVGs, rerun the generators, and expect an empty `git diff`.
* **Parallel reviewers split by generator directory** (`smileys` + `people`, `world` + `symbols`), carry the list of requested changes so none is undone, and leave commits and font builds to the lead.

---

## 19. Symbols Production Addendum (Amends Section 06, Directive 9)

All `224` Symbols are generated by `scripts/symbols/gen.py` (`python3 scripts/symbols/gen.py [STEM…]`, byte-for-byte deterministic) into `src/regular/09-symbols/`. Stems follow §11.3 (`a9`, `2122`, `23-20e3`); keycaps stay in the flat group folder.

### 19.1 Families and Keylines

| Family | Construction |
| --- | --- |
| Badges and keycaps | One `98 × 98` / `rx 22` satin tile (Shader 1 volume, deepened lower lip) carrying a **bold rounded white pictogram** (strokes mostly `8–14px`, shadow in the tile's *deep* hue, bounce tinted by the tile's bounce hue but kept off a detached dot or ray). |
| Spheres (`🔴`–`⚪`, `⛔`, `☢️ ☣️`, `㊗️ ㊙️`, prohibition discs) | `r = 56` three-pass sphere (`112 × 112` keyline). Prohibition signs draw the red ring and slash **in front of** the plum ink pictogram (rubric `R10`); the pictogram stays `2px` inside the ring, with its identifying parts clear of the slash. |
| Geometric tiles | Same tile at `98 / 76 / 56 / 38px` (`rx = 22.5%` of side); diamonds `110 / 66px` with `rx 11 / 8`; triangles `112` wide with `rx 12`. |
| Free-standing marks (`❗ ❓ ⭕ ❌ ✔ ⚜ 🔱 ➰ ➿ 🫟`) | Same satin pour with no tile; white marks carry a subtle periwinkle hem; `⚫` carries a lilac rim for dark UIs, and `✔`, too thin for one, is a violet mid value. |

Ramp choice: blue = navigation and media, red = prohibition/blood type/danger, green = confirm/recycle, orange = bright/new/value, purple = zodiac/faith, teal = water/medical/wireless, dark plum (`slate`) = legal marks and `BACK/END/ON!/SOON/TOP`.

* **Pearl objects with little dark detail** (domino tiles, blank pages) use the `#7E8BC4` hem of the pearl symbols, and plum tablets carry a lilac rim, so their outline holds at `16px` on the hard theme.
* **Black and white shapes separate on both themes.** Black (plum/slate) shapes carry the `#9C8CC4` hem and a lower-right periwinkle band (`dark_rim()`, `#B3BCFF`, `55%`); white (pearl) shapes carry a `#7E8BC4` hem and the same band in `#7E8BC4` at `50%` (`edge_band()` in `groups/geo.py`). Every pearl symbol uses the `#7E8BC4` hem, never the default `#A7B2DB`, which fades on `#FFFFFF` below `24px`. The thin white marks (`❔ ❕`) use a wider, stronger band (`k=(3.6, 4.0)`, `80%`), because nothing else holds them on `#FFFFFF` at `16px`. A shape family uses one treatment across all its sizes. Dark badges (`BACK`, `TOP`, `©`, `✖`, `🔲`, `📴`) use the same hem and rim through `slate_tile()`.

### 19.2 Lettering Is Geometry

`<text>` is forbidden (§12.4), so letters, numerals and kana/kanji are **outlined glyph paths**, extracted once by `extract_glyphs.py` from SIL-OFL-1.1 fonts (M PLUS Rounded 1c ExtraBold, Noto Sans Symbols `wght 800`, Noto Sans Devanagari `wght 800`) into `glyph_data.py`. Each glyph is re-stroked with a round-join `grow` (`0.5–3.6px`; kanji `≤ 0.9px`, and `0` where an opening would be under `4px`). Multi-letter badges use `word()` in `pics.py`, which keeps a clear gap (`2.6–4px`) between thickened letters and shrinks the word to fit the tile.

### 19.3 Renderer Notes

* Colour-agnostic `Shape` objects render as mask/clip content, hem, shadow and ink from one definition.
* Holes use even-odd compound paths or plum ink laid over white; `#000000` is never used, even inside masks.

---

## 20. Objects and Travel & Places Production Addendum (Amends Section 06, Directives 6 and 8)

All `489` glyphs (`221` Travel & Places, `268` Objects) come from `scripts/world/gen.py` into `src/regular/06-travel-places/` and `src/regular/08-objects/`. ZWJ stems (`⛓️‍💥`) route to `sequences/` per §16.

* **Dark-bodied objects carry the inner rim.** Any object whose outer edge is mostly below `1.9:1` contrast against `#1E1F22` is listed in `objlib.DARK_RIM`; `finish()` then pours `dark_rim()` (§21.1) at `50%` over the union of its surface parts; a stronger rim glows on white. Re-run the edge-contrast audit after adding a dark object. Keep the rim off red, gold and white parts: one that stands clear of the dark body is poured with `sh=False` (`💄 🎓`), and an object with only one dark part (`✒️ 🕶 🧤 🥾 🔏 📓`) calls `dark_rim()` on that part instead, right after it is drawn. Reduce the offset `k` on a small part (`(1.2, 1.2)` on the `8px` crown of `⌚`): a rim wider than a third of a part turns it lavender on white.
* **Attached parts are drawn under the body they grow from** (`📹`'s eyepiece and handle, like `🎣`'s fin): never butted against it with a gap.

### 20.1 Part-Stack Construction

An emoji is a stack of **parts** poured through the `objlib.py` satin shader with ramps from `tokens/palette.json` (plus derived `glass`, `wood`, `sand`, `rock`, `storm`, `steel`, `cream`, `brick`, `flame`, `olive`).

* **Internal contact shadows only** (§12.8).
* **Upright then rotate:** Diagonal tools, pens, instruments and rockets are authored upright and rotated via `g.xf`. *(`clip=` takes one path string, written in the same upright coordinates.)*
* **White & emissive parts:** Pearl parts separate via perimeter periwinkle gradients + optional inset hem (§12.7); emissives add a `glow()` radial halo clamped inside `6..122`.
* **Scenic places** (`🌄 🌅 🌆 🌇 🌃 🌉 🏙 🌁 🏞 🌌`) sit on one `108 × 104`, `rx 20` rounded card with a vertical sky gradient. Windows and stars clear the card's edge and corners by 1.5px or are left out, and a glow is cut to the card. Buildings run past the card's floor, and the outer ones past its sides, so no sliver of sky shows there.
* **Lettering** is outlined glyph geometry (§19.2).

### 20.2 Camera Simplification

For v0.1.0, most Objects and Travel glyphs are drawn front-orthographic (vehicles in left-facing side profile); the `18°` tabletop tilt of §02 is applied where it reads naturally (`📦`, `🕋`, `🪌`).

### 20.3 The Bleed-Guard Fit Pass

Parts are authored freely; `python3 scripts/world/gen.py --refit [STEM…]` renders with `resvg`, measures non-transparent extent, and updates `scripts/world/fit.json` to keep all ink inside `x, y = 5..122 px`. Re-run `--refit` after changing any builder.

### 20.4 Review Pass Rules (Normative)

A render review of every Objects, Travel & Places and Activities glyph produced these rules:

* **Parts grow from under the body they belong to.** Handles, grips, fins, tails, roof signs and light bars are drawn *before* the body so its edge hides their roots. A handle floating below a loudspeaker or megaphone (`📢 📣`) is a reject.
* **No implied faces** (extends §25.2 to every group). Two matching dots or dark ovals above a bar or arc read as eyes, and two separate X marks side by side do so even without one (`🥊`). The trackball (`🖲`) puts its ball off-centre with the buttons stacked beside it, the videocassette (`📼`) has a full and a smaller roll in two windows with the label between them, the confetti ball (`🎊`) has a lit rose lining instead of two dark lenses, and the hatching chick's (`🐣`) shell has one off-centre crack instead of two ticks.
* **A telephone handset is not headphones or a magnet** (`📞`): one curved piece laid on the diagonal, its round ear- and mouthpiece both turned inward with dark perforated faces, and nothing between them.
* **Devices are current products** (`📱 📲 💻`): `smartphone()` has an edge-to-edge screen with a camera cut-out, app icons and a dock; the laptop shows a keyboard and trackpad in perspective.
* **Wire objects are one wire** (`📎 🖇`, `gem_clip()`): two loose ends and no closed loop. Chains (`⛓`, `chain_strand()`) alternate face-on and edge-on links.
* **Planes over a runway are in side view** (`🛫 🛬`, `plane_side()`): nose up for departure, nose down for arrival.
* **One tool, one silhouette** (`🔧`): the jaw is a single head with a cut mouth that the shaft runs into.
* **Cut-outs are real cut-outs** (`🧩`): jigsaw dents are bites out of the contour, never outline strokes laid on a square.
* **Tabletop tilt for pools and basins** (`♨️`): an elliptical water surface inside a ring of uneven stones, not a flat pill or a smooth tub.
* **Cloud bands overlap what they sit on** (`🗻`): one scalloped bank across the foot, never floating pills.
* **Wheels touch what they stand on** (`🚃 🚄 🚅 🚈 🚊 🚋`): every wheel meets its rail or ground line with no gap.
* **Road vehicles show which end is the front** (`🚌 🚎 🚐`): a windscreen or sloped nose at the left end. Doors are framed panels inside the body, never a bright pill across the stripe. On any vehicle, a livery stripe is clipped to the body and runs from edge to edge; only a framed door, a lamp or a wheel arch interrupts it.
* **Water has a shaped surface** (`🚢 🛥 🛳 🛶 ⛴ ⛵ 🛟 🏝`): wave crests along the top edge or an elliptical plane, with the hull still readable. A straight rounded-rectangle slab reads as a tray.
* **Flags without posts (`🚩 🎌`, §13.4):** `🚩` is a waving pennant cloth with no pole; `🎌` is a mirrored pair of cloths whose darker hoist headings cross in an X.
* **More implied faces removed:** `🥥`'s pores are a small cluster off-centre, `🥫`'s label shows a big tomato on a cream band.
* **Recognisable silhouettes:** `💺` has a backrest, a seat plane and armrests on a rail; `🛩`'s propeller sits on the spinner; `🪃` is a true V; `🧤` is a pair; `🥌`'s handle stands on the stone; `🥎` is optic yellow so it differs from `🎾`.
* **Shoes:** the heel sits under the back of the sole, and heeled shoes (`👞 👠 👡 👢`) stand on the ball of the foot and the heel, both on one ground line.

## 21. Activities and Components Production Addendum (Amends Section 06, Directives 3 and 7)

`85` Activities (`src/regular/07-activities/`) and `9` Components (`src/regular/03-components/`) are built by `scripts/world/`.

### 21.1 Activities

* **Near-black objects separate from dark UI.** Plum/slate bodies (`♠ ♣ ♟ 🎱 🎮`) carry `dark_rim()` (`objlib.py`): the part of the silhouette not covered by a copy of itself shifted up-left `(3, 3.4)`, feathered (`blur 1.1`) and filled `#B3BCFF` at `55%` (`45%` on `🎮`). It sits inside the object on the edge away from the key light, so it never haloes on white.
* **Hanging and attached parts touch what they hang from.** A cord reaches into the body it holds (`🎐`).
* **Props held as a pair show both members.** `🎿` poles stand outside the skis from grip to tip, so the solid disc baskets stay visible; open rings near the tips read as scissor loops.
* **Emblems contrast with their metal.** Stars on gold (`🏅 🎖 🏆`) use `raised_star()`: a pale fill over a bronze rim. Gold on gold vanishes below `48px`.
* **Ball markings stop at the seams.** Panel lines and wound strands are clipped to their own sector (`🏐 🧶`); strands that cross read as basketball seams.
* **Committed SVGs must equal a fresh generator run.** Run `gen.py` (without `--refit`, §18.3) over a whole group before review; stale files hide fixed bugs.

* **Balls** reuse the `r = 56` three-pass sphere with clipped flat ink markings so satin volume and bounce light stay unbroken.
* **Awards** use brushed metal ramps (`gold`, `silver`, `bronze`) with outlined glyph numerals (§19.2).
* **Events and games** are self-lit where glowing, with halos clamped inside `6..122`.
* **Suits** `♥ ♦` are matte red.

### 21.2 Components

Components are standalone single-code-point files in `src/regular/03-components/`.

* **Skin tones** (`1F3FB–1F3FF`): `98 × 98`, `rx 22` satin tiles poured straight from `tokens/palette.json`, as one uninterrupted surface (no inset tile, no pasted shine bar).
* **Hair styles** (`1F9B0–1F9B3`): one shared bust seen **from behind** on a pearl tile (slate tile for white hair): long wavy red hair, a round curly cloud, a white bob, a bald head. The back view fills the tile with hair and avoids a blank face; a loose tuft reads as a leaf, feather or claw.
* **Dark tiles separate from dark UI.** `1F3FE`, `1F3FF` and the slate `1F9B3` tile carry a periwinkle (`#B3BCFF`, `5px`, `blur 1.2`, `50%`; `38%` on `1F3FE`) rim stroke clipped inside the tile and shifted up-left (`inner_rim()`), so only the lower-right edge lights up.
* **Subjects are cropped by the tile, never cut short above it:** the shoulders run off its bottom edge (§12.10).
* **Curls are coils, not balls.** `1F9B1` is one shaded cloud with a scalloped edge; curls are soft spiral grooves of varied size and direction on that single volume. Shading each curl on its own reads as grapes or chocolates.

---

## 22. Animals & Nature Production Addendum (Amends Section 06, Directive 4)

All `161` Animals & Nature glyphs come from `scripts/world/animals/`. Five ZWJ stems (`🐻‍❄️ 🐈‍⬛ 🐕‍🦺 🐦‍⬛ 🐦‍🔥`) route to `04-animals-nature/sequences/`.

### 22.1 Two Families, One Kit

* **Faces** (`27` mammals + frog + dragon): front-view `r ≈ 46` heads from `animals/kit.py` with Tier-1 glossy plum eyes (unmirrored catchlights), cream lineless muzzles, rounded-triangle plum noses, and rosy cheeks.
* **Full-body creatures** face **left** (§02). Mammals share `quad()`; birds share `sbird()`; marine animals, reptiles and bugs are bespoke compositions on the same part stack.
* **Bugs** maintain `≥ 4.4 px` leg strokes; the monarch uses `#2B1324` venation and cream marginal spots.
* **Plants** use `petals()` and `leaf_d()` primitives.

### 22.2 Review Pass Rules (Normative)

* **Four-legged animals stand level (`quad()`).** Head, neck, torso and near legs are one closed outline (`silhouette_d()`), so no notch shows at chest or rump. The torso follows `barrel_d()`: a straight back from withers to rump. An elliptical body with the feet drawn forward reads as an animal squatting. The head has the profile of its species: hoofed animals never get a round head with an oval muzzle and a button nose, which reads as a dog.
* **Ears grow out of the skull.** `🐱`'s ears and head are one silhouette; `🦁`'s ears are rooted behind the face, not loose in the mane.
* **Swimming birds (`🦆 🪿 🦢`)** sit in the water: `float_on()` draws the surface over the lower body.
* **Fins and flukes share the body ramp** (`🐬`) and are drawn first. Steel-coloured fins read as separate parts.
* **Bird tails are tapered feathers** fanning from under the back (`🐓` sickle tail, `🐔` short upturned tuft), never a pipe stroke or a flat slab.
* **Legs and feet attach** (`🐇`): feet and front legs are drawn under the body, never a free-floating oval or a stroke over the body.
* **Spines, legs and tails root inside the body** (`🐉 🦈`): drawn first so the body hides their bases.
* **Distinct details:** `🦜` has a big hooked beak, `🫎` has palmate antlers with rounded tines, `🫏`'s mane is a tuft over the poll (not a pill on the forehead), `🐚` is a tilted spire of tapering whorls with a wide aperture (no concentric rings inside it, which read as an eye), and the `🦲` swatch is a whole bald head with ears.
* **Bellies sit between the near legs** (`belly_d()`): a shallow dome clipped to the torso, so each leg stays joined to the flank by its coat colour. Never a full oval across the leg tops.
* **Curved necks, tails and horns use `ribbon_d()`**: cubic edges and round ends. Polygon ribbons show facets on wide bends.
* **Straps and harnesses are clipped to the torso with `sh=False`**, because a clipped part's contact shadow is not clipped with it.
* **Four-legged animals stand on jointed legs** (`front_leg()`, `hind_leg()`): front legs drop straight from the shoulder; hind legs have a thigh, a tucked knee and a hock that bends backwards. Far legs are darker and drawn behind. Never four identical posts.
* **Full-body cats hold the head in three-quarter view facing left** (`🐈 🐈‍⬛ 🐅 🐆`, `cat_head()`): short muzzle and face shifted left, a narrower far eye, both ears rooted in the skull with the far one behind it. Never a front-on head on a left-facing body, and never a long-snouted profile, which reads as a seal or bear.
* **A cool rim is for dark coats and dark parts only** (plum, black, slate), with the reduced offset of §20 on thin legs and tails. On warm mid and light coats (`🐂 🐎`) and bright parts (`🐞` shell, `🐃` horns) a lavender rim reads as a smudged second outline.
* **No sticker badges on animals** (`🐻‍❄️`): the white coat alone separates the polar bear from `🐻`.

## 23. Weak-Glyph Pass 1 (Resolved)

Second-pass redraws live in `scripts/symbols/groups/fix.py`, `scripts/world/fixes.py` and `scripts/world/animals/fix.py`:

| Glyph(s) | Class fix |
| --- | --- |
| `🚫`-family prohibition signs (`🚳 🚭 🚯 🚱 🚷 📵 🔞`) | Superseded by rubric `R10` and §19.1. |
| `☣️` `🛂` `➿` `〽️` | Tapering biohazard claws; globe on passport; open double loop; bold hand-drawn zigzag for part-alternation mark. |
| `🦍 🦧 🦄` | Gorilla crest & brow shelf; orangutan cheek flanges & beard; left-profile unicorn with spiral horn & streaming mane. |
| `🐘 🦣` | Tapering ridged trunks (`taper_d`) and tapered ivory tusks. |
| `🐩 🦮` | Dedicated clipped poodle silhouette; rigid steel handle on pearl guide-dog harness. |
| `🐢 🦎` | Separately lit turtle scutes + marginal ring; jointed three-toed lizard legs & tapering tail. |
| `🪸 🪼` | Real part opacity (`P(..., op=)`) for translucent glass layers. |
| `🐾` | Heart-shaped main pad with four tapered teardrop toe pads. |
| `🌊 🌠 ☄️ 🪋` | Hollow overhanging wave crest with foam lip; layered tapering trails. |
| `🏚️ 🛘` | Stronger structural collapse, fallen debris, boulder mass & dust cloud. |
| `🧬 🪍` | Thicker helix strands/rungs; heavier net mesh with translucent mint bag. |
| Clothing `🩰 🥻 🩱 🩲 👚` & shoes `👠 👡 🥿 👞` | Dedicated garment and shoe-last silhouettes. |
| `🏐 🥍 🏸 🪅 🪢 🧵 🎑` | True S-band volleyball; heavier racket strings; donkey piñata; over/under trefoil knot; threaded spool; larger moon & plumes. |

---

## 24. Weak-Glyph Pass 2 and the Whisker Fix (Resolved)

### 24.1 Whiskers (Class Bug Fixed)

Split the whisker helper into `whiskers(g, cx, y, ln, spread, gap)` (fanning outward from muzzle center on front faces `🐱 🐭 🐰`) and `whiskers_side(g, x, y, ln, spread)` (fanning left from snout tip on side-view animals `🐈 🐁 🐀 🦦 🦭`).

### 24.2 Redrawn in Pass 2

| Glyph(s) | Fix |
| --- | --- |
| `🩲` | Waistband stitch line along curved leg openings. |
| `🚼` `🚸` | Side-view crawling baby; two children holding hands over zebra stripes. |
| `🧿` | Teardrop glass talisman with gold loop and concentric rings. |
| Dark skin + dark hair | Lightened dark-hair ramp (`highlight #80627C`, `mid #583754`, `shadow #4F3350`, `core #46304E`), no rim light across all People files. |
| Flags `🇦🇱 🇦🇶 🇧🇹 🇲🇽 🏴󠁧󠁢󠁷󠁬󠁳󠁿` | Antarctic continent and Welsh dragon drawn by hand; the other emblems traced from the originals (`scripts/flags/charges.json`). |

---

## 25. Food & Drink Production Addendum (Amends Section 06, Directive 5)

All `132` Food & Drink glyphs are generated by `scripts/world/food/*.py` (`python3 scripts/world/gen.py [STEM…]`, `python3 scripts/world/gen.py --refit STEM…`, `bun run lint src/regular/05-food-drink`). The two ZWJ stems (`1f34b-200d-1f7e9` lime, `1f344-200d-1f7eb` brown mushroom) route to `05-food-drink/sequences/`.

### 25.1 Builders

| Module | Glyphs | Contents |
| --- | --- | --- |
| `kit.py` | — | Food ramps (`crust`, `toast`, `crumb`, `choc`, `cheese`, `meat`, `roast`, `tomato`, `milk`, `tea`, `coffee`, `beer`, `wine`, `ice`, `glassw`, `terra`, `tin`, `honey`, …), `ball()/oval()`, `plate()`, `fork_d()`, `steam()`, `sprinkles()`, `glass_wall()` |
| `fruit.py` | `20` | Whole and cut fruit, including citrus |
| `veg.py` | `20` | Vegetables, legumes, nuts, ginger, mushroom, **Pickle** |
| `bake.py` | `13` | Bread family, pancakes, waffle, cheese, meats, bacon |
| `meal.py` | `21` | Burger, fries, pizza, sandwich, taco family, egg, pans/pots, salad, popcorn, pantry |
| `asian.py` | `17` | Bento, rice, noodle, sushi and dessert dishes |
| `sweet.py` | `14` | Ice creams, doughnut, cookie, cakes, pie, chocolate, candy, custard, honey |
| `drink.py` | `20` | Glassware drinks, cups, bottles, boxes, ice |
| `ware.py` | `7` | Chopsticks, cutlery, jar, amphora |

### 25.2 Rules Established

* **Tabletop tilt, applied where it is free:** Round tops (plates, bowls, cups, pies, doughnuts, bagels, cookies) are ellipses with `ry ≈ 0.3–0.7 rx` and a visible front wall; whole fruits and vegetables stay front-orthographic. An upright wall or the side of a tile (every group: 🀄 ⛀) is one shape, the top outline swept through the thickness; a second copy of the top placed lower leaves a notch at both ends.
* **A box is one silhouette** (`🧃 🧈`): draw the whole outline once and clip square-cornered faces, labels and bands to it. Faces rounded one by one leave gaps where three meet, unless the full silhouette lies underneath (`🧊`).
* **Baked goods use caramel / cinnamon shadows only** (`#854434`–`#6E2E2A`); zero cool grey on bread, pastry, pizza, or cookies.
* **Food is matte (§03):** no white ovals or streaks on fruit, glaze, sauce, or ceramic.
* **Glass = Shader 2 caustics stack:** Liquid first, translucent `glassw` wall (`op 0.2–0.55`, periwinkle `#8FA6E8` hem) over it, then crisp white vertical streaks.
* **Steam is periwinkle** (`#B8C4F0`), not white, so it survives light UI.
* **Faces are never implied:** Avoid accidental ellipse-above-arc pairs in food glyphs.
* **Mask guard:** Every `<mask>` is `0..128`, so parts drawn beyond `0..128` are clipped flat before the fit pass can see them. Verify unfitted renders with `bbox.ts` so nothing touches `0` or `127`.

### 25.3 Directive Anchors

* **Pickle (`🫝`, Emoji 18.0):** Whole curved dill pickle along the `45°` axis in the matte `dill` ramp, with small warts (lit top, dark underside) that never touch. No glints.
* **Lime (`🍋‍🟩`):** Dark-green whole lime plus cut wheel with eight pale segments.
* **Brown mushroom (`🍄‍🟫`):** Chestnut cap with cream freckles, cream stem with periwinkle hem.
* **Addendum (`🔫`):** Redrawn from a toy water pistol to a plain semi-automatic handgun in `scripts/world/activities/game.py`.

---

## 26. Food & Drink Weak-Glyph Pass 1 (Resolved)

Redrawn in place across `scripts/world/food/*.py`; all `132` Food & Drink files re-linted clean:

| Glyph(s) | Fix |
| --- | --- |
| `🫔` Tamale | Cream masa log on one opened straw-coloured husk with lengthwise ribs, red sauce wave, single tie at the gathered end (eliminates candy/corn-dog read). |
| `🍝` Spaghetti | Seeded-random two-tone strands (varying width, length, sweep, and golden-to-cream tint) winding organically over a soft periwinkle plate shadow with **no solid filled base mound** (eliminates the "omelette" read), paired with marinara sauce, textured meatball, basil leaf, and the shared `fork_d()` four-tine silver fork twirling the nest. |
| `🥗` `🍲` | Toppings enlarged `~40%` for `16px` legibility. |
| `🥭` Mango | Asymmetric kidney silhouette with concave lower left, green-to-gold-to-red blush, dark stem scar. |
| `🍽️ 🍴 🥄 🔪` Cutlery | Darker `cutlery` ramp (`#A3B1DE → #3E4A7C`) with `#7E88B5` rim so metal holds on white UI. |
| `🫗` Pouring liquid | Pitcher, long arcing ribbon, and separate clear tumbler with surface ripple and splash. |

### 26.1 Textured / Stranded Food Optimization Note — Implemented

The updated `1f35d` Spaghetti proves that **layered, non-uniform two-tone strands without a solid base blob** read unmistakably as spaghetti rather than a smooth yellow mound. For Phase 5 (`COLRv1` compilation) and visual consistency:

* Strip the `2.6px` and `4.33px` opaque `#A7B2DB` outer strokes from the plate and fork (`hem=True`, §12.7) and remove the global `layer-shadow` behind the plate (§12.8).
* Group the noodle strokes into one `<g id="layer-pasta-strands">` rather than `120+` single-path `<g>` tags, and target `28–36` bold strands (with `~1.8px–2.2px` caramel contrast) to cut `COLRv1` paint-graph complexity in half while keeping the exact organic look.

### 26.2 Food & Drink Pass 2 (Resolved)

Every one of the `132` glyphs went through the render → critique → fix loop from `AGENTS.md` (1–4 passes each) in `scripts/world/food/`; the group re-lints clean and `fit.json` was refit for the affected stems. A contact sheet at `48px` and `16px` on `#FFFFFF` and `#1E1F22` was checked for ramp drift, accidental faces (§25), and washout on white.

| Module | Redrawn | Passed unchanged |
| --- | --- | --- |
| `fruit.py`, `veg.py` | All `40` | — |
| `bake.py` | All `13` | — |
| `meal.py` | `20` | `🌮` (redesigned separately) |
| `asian.py` | All `17` | — |
| `sweet.py` | `9` | `🧁 🍫 🍭 🍯`, `🍩` (redesigned separately) |
| `drink.py` | `17` | `🍼 🍸 🍹` |
| `ware.py` | All `7` | — |

Shared-helper changes that reach more than one glyph:

* `meal.lettuce_band()` has rounded ends (`🍔`; imported by `asian.py`).
* `drink.mug()` uses a `lager` ramp with thinner glass and flute lines (`🍺 🍻`).
* `drink.cube()` honours its `ramp` argument and has a darker hem (`🧊`).
* `fruit.lemon_body()` replaces `lemon_d()` and is shared by `🍋` and `🍋‍🟩`.
* `🏺` Amphora: ovoid body tapering to a separate foot; neck ring, meander band and ray frieze are clipped to the body so the bands follow its curve instead of overhanging the silhouette.
* `🫙` Jar: jam stops below the shoulder so clear glass headspace reads as glass; gingham cloth cover and string tie over the lid.

### 26.3 Food & Drink Pass 3: Rubric Review (Resolved)

* **Clear glass never shadows its own contents.** `glass()` and `glass_wall()` register the glass as a shadow receiver (`kit.receive()`) but cast nothing; a cast shadow turned beer, whisky and ice cream grey.
* **Open vessels have an open outline.** `kit.open_rim()` drops the top edge of a glass outline, because the rim ellipse already draws it.
* **Cutlery is one outline.** `fork_d()` traces tines, slots, shoulder and handle as a single path, so the hem has no internal seams.
* **Potato eyes are oval dimples, not crescents** (crescents read as smiling closed eyes). Candy wrappers flare in rounded ruffles, not points.
* **Colour blushes blend out** (`blur >= 9`); a tighter blur leaves a visible disc.

Ramp names are global (one `RAMPS` dict is shared by `objlib`, `symlib`, and every world module). New food ramps must not reuse an existing name: the pickled-plum ramp in `asian.py` is `umeboshi` because `plum` is already defined in `symbols/symlib.py` and used by `world/fixes.py`, `world/activities/`, and the extended symbol waves.

---

## 27. Preview & Extended Sets (`src/preview/`, `src/extended/`, `src/extended-preview/`)

Non-finalized and non-RGI emojis live in three dedicated directories beside `src/regular/` so the core Unicode 18.0 RGI catalog remains strictly 1:1 with `emoji-test.txt`. All three directories obey the exact same Sillymoji v0.1.0 visual language, `128 × 128` grid, `4px` bleed guard, `s<stem>-` ID namespacing, and `lint-svg.ts` gates as `src/regular/`.

### 27.1 Unreleased RGI Staging (`src/preview/` — Replaces `upcoming/`)

`src/preview/` holds unreleased RGI emoji candidates recommended by UTC for upcoming Unicode versions until the standard is finalized and promoted into `src/regular/`.

- **Current Contents (Emoji 19.0, L2/26-237 / UTC #189):** `1fa7f` Ornate Bottle, `1facb` Orchid, `1faca` Vulture, `1f6da` Inukshuk, and the RGI sequence `1f440-200d-27a1` Eyes Looking Right; laid out like `src/regular/` (`05-food-drink/`, `04-animals-nature/`, `06-travel-places/`, `02-people-body/sequences/`).
- **Tooling:** Generated by `scripts/preview/gen.py` (byte-for-byte deterministic, own `scripts/preview/fit.json`), linted via `bun run lint src/preview`.
- **Promotion Rule:** Once a Unicode version is finalized, move its stems from `src/preview/<group>/` into the same `src/regular/<group>/` directory and migrate its builders into `scripts/world/` or `scripts/people/`.

### 27.2 Opt-In Extended Emoji Set (`src/extended/`)

`src/extended/` turns select non-RGI Unicode characters—primarily orphaned pictographs, complete game sets, and classic dingbats—into full-color Sillymoji assets.

- **Scope & Examples:**
  - *Non-RGI Pictograph Orphans:* `🥆` (`U+1F946` Rifle), `🥋` (`U+1F93B` Modern Pentathlon), and non-RGI Supplemental Symbols/Webdings pictographs (`U+1F571`–`U+1F5FF` gaps).
  - *Complete Game Sets:* Full Chess set (`♔`–`♟`), Playing Cards (`U+1F0A1`–`U+1F0DE`), and Mahjong Tiles (`U+1F000`–`U+1F02B`).
  - *Classic Dingbats:* `★`, `☆`, `♪`, `♫`, `♡`, and similar symbols for opt-in web/chat packs.
- **System-Fallback Isolation:** `src/extended/` is **never** bundled into the default `Sillymoji-COLRv1.ttf` font, preventing color emojis from hijacking monochrome UI icons or prose symbols in OS/browser font fallback chains.
- **Variation Selector Safety:** For any text-default Unicode character in `src/extended/` that has a valid `FE0F` variation sequence, bind the color glyph via a `cmap` format 14 UVS entry rather than overriding the bare text-default codepoint.
- **Tooling:** Generated by `scripts/extended/gen.py` (own `scripts/extended/fit.json`), linted via `bun run lint src/extended`.
- **Current Contents (`6732`):** `1098` subdivision tag-sequence flags (`src/extended/10-flags/1f3f4-e00..-e007f.svg`, flat like `src/regular/10-flags/`, generated by `scripts/flags/gen_subdiv.py` / `bun run build:subdivisions` with the waving-cloth flag kit). **Inclusion rule: a region is only in the set if it actually has a flag** - so Indian states, Danish/Icelandic regions, El Salvador/Honduras/Guatemala departments, Cuba, the Dominican Republic and most Caribbean parishes are deliberately absent (existence checked against Wikipedia/Wikimedia sources in the Philippines, Kenya, Mexico, Sweden and Norway passes). The full list is `REGIONS` in `gen_subdiv.py`. All `1098` flags are **traced from the real flag geometry** on Wikimedia Commons (`scripts/flags/fetch_commons.py` fetches politely and `trace_flag.py` (picosvg) or `trace_raster.py` (bitmaps and SVGs picosvg cannot flatten) writes `scripts/flags/subdiv_traced.json`; `gen_subdiv.py` redraws the layers in the Sillymoji cloth kit; each Commons colour snaps to the nearest §13.2 flag ramp when close in hue and lightness, and otherwise gets a generated ramp lifted to the same vibrancy, so traced flags match the RGI set's colour weight; navy never becomes `sky`, maroon never `red`, and tan or brown never `saffron` or `gold`, but gold printed dull stays `gold`); the glyph waves below (`5634`): wave 14 (`scripts/extended/waves/wave14_hands.py`) redraws the `22` People & Body hands of waves 3 and 9 and the two black indexes `261a 261b` of wave 10 with the RGI hand library (`scripts/people/hands.py`); wave 13 (`scripts/extended/waves/wave13_tiles_phaistos.py` + `data/wave13_table.py`, `198`): the `26` regional indicator letters `U+1F1E6–1F1FF` as blue letter tiles in `src/extended/10-flags/` (single or unpaired indicators only; flag pairs still resolve to the RGI flag ligatures), the `25` squared CJK ideographs without RGI emoji (`U+1F200` and the `U+1F210–1F23B` gaps) as glossy kanji tiles, the remaining `36` Phaistos Disc signs including the combining oblique stroke, `32` Control Pictures, OCR `⑄ ⑆ ⑈` and CJK marks `〓 〶 〷 〾 〿` (Noto outlines via `extract.py --target fonts8`), the Unicode 16 delete forms `␧ ␨ ␩` (drawn; Control Pictures is complete) and the `68` remaining Letterlike Symbols (Noto Sans Black; `℡ ℻ ℀ ℁ ℅ ℆ ⅍` on pearl tablets, the rest satin glyphs coloured by family: double-struck teal, script purple, black-letter red, turned/reversed orange, Hebrew gold, liturgical and apothecary signs brick; the block is complete); wave 12 (`scripts/extended/waves/wave12_leibniz.py` + `data/wave12_table.py`): the `29` Unicode 18.0 Leibnizian operators `U+1DB00–1DB1C` in `src/extended/`, plus `72` Unicode 19.0 candidates in `src/extended-preview/` (§27.3). No font covers them: rectilinear signs are redrawn from stem/bar centrelines measured on the proposal charts, curved signs are drawn by hand from the charts, all in the satin blue strokes of the wave-9 Leibniz signs; wave 11 (`scripts/extended/waves/wave11_legacy_drawn.py` + `data/wave11_table.py`, `384`) finishes the wave-10 blocks: `235` Legacy Computing Supplement glyphs from Adwaita Mono outlines (SIL OFL, `extract.py --target fonts7` → `font_data7.py`) on the terminal tablet, where glyphs whose ink reaches the cell edge keep the stretched character cell and free-standing pictographs are scaled to the tablet; `30` Musical Symbols combining marks (Noto Music) and the `8` invisible beam/tie/slur/phrase controls drawn as purple signs with opening/closing brackets; `56` drawn Legacy Computing Supplement glyphs no font covers (quadrant chess pieces, runner and person halves, half flying saucers and speckle fills as terminal pixel cells; tank, rocket booster, roller-coaster car, bassinet, airplanes, explosions and the portrait PC as colour pixel sprites); and the `55` Unicode 17.0/18.0 additions to these blocks (names copied from UCD 18.0 because Python's database stops at 16.0): Legacy Computing pictographs (snake, saucer, nose, fragile, office building, tree, apple, cherry, strawberry), stress marks, half/one-and-a-half sharps and reversed flats with arrows, figured-bass digits with strokes, longa rest, equals with infinity, tomobiki, asteroid second forms and the new Geometric Shapes Extended circles, cubes, squares, triangles and rhombus; wave 10 (`scripts/extended/waves/wave10_block_fill2.py` + `data/wave10_table.py`, frozen inventory in `data/wave10_inventory.py`, `2485`) fills Miscellaneous Symbols, Dingbats, Ornamental Dingbats, Miscellaneous Technical, Arrows, Miscellaneous Symbols and Arrows, Geometric Shapes (+ Extended), Alchemical Symbols, Musical Symbols, Enclosed Alphanumerics (+ Supplement), Enclosed CJK, CJK Compatibility and Symbols for Legacy Computing (+ Supplement). Each glyph's style is chosen from its Unicode name: satin Noto outlines (`extract.py --target fonts6` → `font_data6.py`) coloured by keyword (suits, stars, arrows, shapes, metals), keyboard keys on pearl tablets, circled/squared letters, numbers, Hangul, kana and ideographs as glossy discs and rounded squares with outlined pearl text, CJK unit squares as pearl glyphs on navy (telegraph: orange) squares, and Legacy Computing art on the plum terminal tablet placed by its true character cell. Legacy Computing Supplement has no Noto coverage: its `342` block mosaics (octants, separated sextants/quadrants, sixteenths, fractional blocks) and `36` outlined letters/digits are drawn from their names; its other `291` glyphs are finished in wave 11; wave 9 (`scripts/extended/waves/wave9_block_fill.py` + `data/wave9_table.py`, `115`) finishes six blocks: shatranj ferz and alfil `U+1FA54–1FA57` (Chess Symbols is now complete), up-pointing, small and northeast airplanes `1F6E7 1F6E8 1F6EA` and the rounded triangle `1F6C6`, the `12` circled crosses formee, dotted half-circles and hooks `U+1F900–1F90B`, the `66` remaining Miscellaneous Symbols and Pictographs (shadowed circles, crosses pommee and latin crosses, closed book, no piracy, clamshell phone, black pushpin, lower-left pencil, left writing hand, `13` sideways/backhand/left-hand pointing indexes, keyboard and mouse, networked computers, calculator, white floppy, tape cartridge, fax, optical disc, framed tiles/X, the `12` note/document/page variants, window controls, font size, page with circled text, right speech/left thought/left anger bubbles, lightning mood, script ballot X and light check), the `20` Unicode 17/18 Miscellaneous Symbols Supplement additions (alchemical oil inverted, moon-Jupiter, salt of tartar, nested radicals, Leibnizian signs, sectors, measured angles, angle opening up, hyperbola; drawn from the code chart, no font covers them yet) and the `9` remaining Roman coin and weight signs `U+10190–1019B` (Ancient Symbols is now complete); abstract marks are Noto Sans Symbols 2 outlines via `extract.py --target fonts5` → `font_data5.py`, everything else is drawn; wave 8 (`scripts/extended/waves/wave8_braille_signwriting.py` + `wave8_table.py`, `1238`): punctuation (`⁇ ⁈ † ‡ § ¶ ⁋ ⁕ ‰ ‱`), UI arrows, geometric targets/pies/half-squares, math & science classics, Unicode 15 dwarf planets and sky events, tally marks and `20` Kaktovik numerals, Japanese era seals/unit/month/day square tiles, OCR check icons, Roman symbols, `24` Elder Futhark runes, `14` more Egyptian hieroglyphs, `8` Anatolian pictographs (winged sun disk, stag, hare, eagle, lightning, chariot, sword, house), `1FBFA` alarm bell, `87` Tai Xuan Jing monograms/digrams/tetragrams, all `256` Braille patterns and all `672` Sutton SignWriting glyphs (SignWriting, runes, hieroglyphs, math and CJK-square outlines from SIL OFL Noto fonts via `extract.py --target fonts4` → `font_data4.py`; the `87` Tai Xuan Jing and `256` Braille glyphs are drawn procedurally); wave 7 (`scripts/extended/waves/wave7_badges_scripts.py` + `wave7_table.py`, `215`): the `22` remaining negative squared letters `🅲–🆉`, `37` circled/squared/tortoise-shell CJK badges (weekday elements `㊊–㊐`, everyday circled badges, broadcast squares `🈑 🈓 🈔 🈙 🈟 🈡 🈢 🈤 🈥`, baseball tags `🉀–🉈`), `6` more Unicode 16 arcade sprites (4 rifles, eight rays in/out), Unicode 17 `16` geomantic figures `U+1CEE0–1CEEF` and `17` historical asteroid symbols `U+1CEC0–1CED0` (hand-drawn, no font covers them yet), `16` editorial/control-picture symbols, `11` keycap/hardware symbols, `12` religion/weather/astrology symbols, `16` alchemical labware & substances, `20` Linear B ideograms, `20` Mayan numerals (drawn), and `22` circled/negative-circled numbers; font-based outlines via `extract.py --target fonts3` → `font_data3.py`; wave 6 mega-packs (`scripts/extended/waves/wave6_dominoes_chess.py`, `248`): all `100` Domino Tiles `U+1F030–1F093` (horizontal/vertical backs + 7×7 pip pairs), all `84` Neutral & Rotated Fairy Chess Pieces `U+1FA00–1FA53` (neutral, 45°-step rotated, turned, equihoppers, knight-queen/rook/bishop; reuses `chess_piece()` with the teal `chessn` ramp) and the `64` I Ching Hexagrams `U+4DC0–4DFF` (King Wen table of trigram pairs); wave 5 (`scripts/extended/waves/wave5_pictographs.py` + `wave5_table.py`, `142`): `19` skipped official-block pictographs (`📾 🎘 🛲 🛓 🛔 🛉 🛊 🗠 🌢 🌣 🎔 🎕 🎜 🎝 🏱 🏲 🏶 🗰 🗱`), `15` tech/media badges (`🆛–🆬`, `🄭`), `15` stars/florals/ornaments (`✦ ✧ ⯨ ⯩ ✪ ✯ ✰ ⚝ ✿ ❀ ❁ ❅ ❆ ❖ 🙾`), `38` retro office/webdings pictographs (speakers, handsets, phones, floppies, keyboard, mice, monitor, printer, envelopes, documents, folders, refresh, bubbles, impact rays, rockets), `16` keyboard/media/circuit glyphs (`⌂ ⎙ ⎚ ⭾ ⮐ ⎈ ⏴–⏷ ⏚` + antenna, transistors, logic gates), `11` sheet-music glyphs (clefs, fermata, segno, coda, whole–sixteenth notes), `10` world-currency coins, `8` I Ching trigrams `☰–☷`, `10` Phaistos pictographs; pictograph outlines come from SIL OFL fonts (`extract.py --target fonts2` → `font_data2.py`) while tablets, badges, coins and trigrams are drawn; wave 4 (`scripts/extended/waves/wave4_tarot_arcade.py`, `110`): licensing marks `🄯 🅭 🅮 🅯 🄎 🄏 ℗ ℞`, proto-emoji/East Asian `〠 〒 〄 ⛻ ⛼ 🉠–🉥`, Egyptian hieroglyphs `𓂀 𓋹 𓇼 𓃠 𓅓 𓆏 𓆈 𓆉 𓆝` (outlines from Noto Sans Egyptian Hieroglyphs, OFL, via `extract.py --target fonts1`), minor bodies `⚳–⚸ ⯰ ⯲`, status/ornaments `⚭ ⚮ ⚯ ⚲ ⯑ ☡ ❦ ❧` (`⯰ ⯲ ⯑ ☡ ❦ ❧` outlines from Noto Sans Symbols 2, OFL), Tarot Fool + trumps `🃠–🃵` (`22`; the card back `🂠` already existed), and `44` Unicode 16 retro-arcade pixel sprites (go-karts, stick figures, aliens, saucers, rockets, atomic bombs, mushroom cloud, snake heads, fish, bird, neutral face, quarter-cut discs; `U+1CC00–1CC96`); wave 3 (`scripts/extended/waves/wave3_retro_xiangqi.py`, `69`): power/UI/retro tech `⏻ ⏾ ⏿ ⌥ ⎇ 🖳 🖴 🖀 🗔 🕫 🕬 🕭 🖄 🖅`, `☻ 🗢`, reversed/turned hands `🖑 🖒 🖓 🖔 🖏`, manicules `☜ ☞ ☟`, stick figures `🯅–🯉`, alchemy `🜁–🜄 🜚 🜛 🜍 🜔`, vehicles/objects `🛱 🛦 ⛟ ⛍ ⛇ ⚘ ⛾ 🕱 🕏`, checkboxes/flags/crosses `☐ ☒ 🗹 ⍻ ⚐ ⚑ 🕈 ☨ ☩`, Xiangqi `🩠–🩭` (`14`; CJK outlines added to `cjk_data.py`); wave 2 (`scripts/extended/waves/wave2_board_astro.py`, `54`): dice `⚀–⚅`, draughts `⛀–⛃`, shogi `☖ ☗`, `‽ ⌘ 🛈 🛇`, `♬ ♭ ♮ ♯`, `☥ ☭ ⛤ ⛧ ☤`, `⚢–⚥`, `₿`, planets `☿ ♁ ♃–♇`, `☼ ☽ ☾`, ARIB leftovers `⛐ ⛨ ⛫ ⛬ ⛯ ⛭ ⛮`, recycling `♳–♹`; wave 1 (`120`): chess `U+2654–265E` (`11`; `♟` is already RGI), playing cards `U+1F0A0–1F0DE` (back + `56` suit cards; Knight is lettered `C`) plus both jokers `U+1F0BF`, `U+1F0DF` (`59`), mahjong `U+1F000–1F02B` without RGI `🀄` (`43`), dingbats `★ ☆ ♡ ♪ ♫` (`5`), `🥆` Rifle and `🤻` Modern Pentathlon (`2`). Card ranks and tile numerals are outlined geometry (Latin/digits from `glyph_data.py`; `東南西北發萬一…九梅蘭竹菊春夏秋冬` from Noto Sans CJK JP Black via `extract.py --target cjk`, SIL OFL 1.1).
- **Smileys & Emotion redraws (`13`, supersede the wave notes above):** every glyph in `src/extended/01-smileys-emotion/` is drawn freestanding in wave 1, 3 or 9; none uses a font outline or a pearl tablet.
  - Pearl bubbles use `soft_bubble()` (`bubble` ramp, feathered `#7E8BC4` hem): the `pearl` ramp fades into `#FFFFFF` at `16px`, and a hard hem reads as an outline.
  - **Bubble direction:** the tail sits on the side the name gives (left = lower left, right = lower right), like RGI `1f5e8` and `1f5ef`. The Unicode code chart draws these the other way round; do not flip single glyphs to match it. Left/right partners share one mirrored outline.
- **Hands:** extended hands use the same `hands.py` helpers and options as their regular counterparts. When a regular hand changes, `wave14_hands.py` follows in the same change.
- **Traced flags:** each render is compared with its Commons source before it ships: every field, stripe, quarter, ray and main emblem is present, with no offset copies, stray slivers, faceted curves or partial lettering. A field runs whole under a charge that settles: a hole in the charge's shape stays on the wave and shows as a second copy. Dashed strokes, `<use>`, patterns and thin outlines are the usual losses.
- **Animals & Nature redraws (`3`, supersede the wave notes above):** `1f395 1f3f6 2698` live in wave 15, drawn freestanding with the RGI plant kit (`scripts/world/animals/plant.py`).
- **Objects redraws (`31`, supersede the wave notes above):** the office, phone, media and computer pictographs live in wave 16, drawn freestanding with the proportions of their RGI relatives. Only the beam, tie, slur and phrase controls (`1d173`–`1d17a`) keep a pearl tablet.
  - Black/white pairs (`1f57f`/`1f57e`, `1f5aa`/`1f5ab`) are one drawing, in the `black` ramp with `dark_rim()` and in `pearl`. Folders `1f5c0`/`1f5c1` are blue so they differ from RGI `1f4c1`/`1f4c2`.
  - Musical Symbols are matte and purple, clefs included; blue marks only the stroke through a figured-bass digit and the brackets on a tablet.
  - Staves, barlines and hairpins are drawn (`RULED` in wave 10) with strokes of at least `8px`, on the pixel grid of the Symbols rules below. Traced signs with thinner strokes get extra weight from `HEAVIER` and `MARK_WEIGHT`.
- **Activities rules:**
  - Black chess, shatranj and draughts pieces use `plum` with a `#B7A9D9` hem (draughts `#9C8CC4`) and `dark_rim()`, like RGI `265f`; `chess_shape()` and `chess_paint()` in wave 1 draw every piece, fairy pieces included, as one silhouette with the foot of `265f`.
  - Tarot trumps show the themes annotated in `NamesList.txt` (French Tarot Nouveau: individual, childhood, … collective), never the occult major arcana. Morning to night share one landscape panel, and the four seasons share one tree (`season()`).
  - Mahjong tiles share the body of `1f004` through `tile()`, and the two extra jokers share `joker_card()` with `1f0cf`.
  - The horizontal domino six is two rows of three; vertical tiles are the same drawing turned a quarter.
  - Symbols for Legacy Computing sprites (`sprite()`) stay pixel art, never smooth drawings of the same object. A pair of eyes or nostrils is one flat colour.
- **Symbols rules (supersede the wave notes above):**
  - Alchemical and non-APL technical signs come from Noto Sans Symbols **Medium** (`SM` in the wave 5, 7 and 10 tables). Black closes their counters.
  - Badge tiles and tablets in this set are `112 × 112` (`8..120`, `rx 26`), larger than the `98px` RGI badges of §19.1. They carry denser content (three-letter units, kana words, mosaics) that needs the room at `16px`. Use one tile size across the set; do not shrink single series to match RGI.
  - `tablet()` and the art on it are matte. Arrows, keys and pictographs are freestanding; pearl tablets are left for OCR, tally, Kaktovik, SignWriting and the letterlike abbreviations.
  - Single letters and numbers in badges go through `badge_line()` (wave 2), which holds one size and baseline per series.
  - Touching mosaic cells and crossing bars are one outline (`union_d()`, `frame()` in wave 10), never separate rects.
  - **Size, weight and position words count.** A shape named tiny, very small, small or medium is drawn smaller than its full-size partner, one named heavy, bold or solid is visibly heavier than its plain partner as far as its counters allow, and marks told apart only by their place or length in the cell (scan lines, box lines, low quotation marks, mensural rests) keep it. Never box-fit or centre such glyphs one by one. Two code points render the same only if their chart forms are the same.
  - **Stroke floor.** Traced signs keep strokes of about `6px` or more at `128px` after scaling, as far as their counters allow. Set the outline `grow` from the fitted scale, not as one constant per font, and never join letters or parts that are separate in the chart. On a tablet the sign spans at least `70%` of it; on a `112px` disc it stays within `50px` of the centre. Equal parts of a traced star, snowflake, flower or wheel match within `1.5px` when turned about its centre, and so do the members of a directional set or turned pair (`1f66c`–`1f66f`, `269e 269f`), which also share one ramp; if they do not match, draw one and turn it. A sign whose chart form is uneven keeps it.
  - **Straight bars sit on the pixel grid.** A freestanding sign drawn from straight bars uses strokes of `8px` (or a multiple) with edges on multiples of `8`, so every bar and gap fills whole pixels at `16px`. A single stem may sit `4px` off centre for this. Such signs from one chart block share one scale.
  - **Check against the chart.** A sign no font covers is compared side by side with its cell in the current Unicode chart, and its name is copied from the names list. Every part of the chart form (stars, dot rows, stroke ends) is present, and an outlined geometric shape is never drawn solid.
  - **Legacy Computing pieces** of a larger picture keep their character cell and are clipped to it, listed by code point, not guessed from ink that touches the edge. Whole pictographs are scaled uniformly.
  - Silver signs and scissors use the `alloy` ramp, which holds on both `#FFFFFF` and `#1E1F22`. Do not use `plum`, `slate` or `navy` for a freestanding symbol, and give a one-colour `blue` or `purple` sign a gradient frame (`bbox`) wide enough that less than `2%` of its area is under `1.9:1` on `#1E1F22`.
- **Waves 17 and 18 (`227`):**
  - Wave 17 (`wave17_cats.py`, `6`) draws the cat sequences Microsoft shipped in Windows 10 (`1f431-200d-{1f464,1f680,1f409,1f4bb,1f453,1f3cd}`). They reuse the helpers of the RGI cat face `1f431`, so a change to that face carries over.
  - Wave 18 (`wave18_currency_scripts.py` + `data/wave18_table.py`, `221`) completes Currency Symbols (`26`), Number Forms (`60`), Supplemental Arrows-A (`16`), Runic (`65`) and Counting Rod Numerals (`18`) and adds `36` hieroglyphs. Outlines come from `extract.py --target fonts9`; `20c1`–`20c4` are drawn from the 18.0 code chart, and the long single arrows are drawn because the font's are too thin at `16px`.
  - Small letters, punctuation runes and short-twig staves have their own size and height in `RUNE_FIT`. All hieroglyphs of waves 4, 8 and 18 share one size and line weight through `waves/hiero.py`; busy figures are filled solid with cut-out details.
- **Variation-selector result:** none of these code points has a valid `FE0F` sequence in `emoji-variation-sequences.txt` (18.0), so they are mapped directly in the *opt-in* font; `scripts/font/uvs.py` still rebinds any future text-default promotion through cmap 14 and removes the bare mapping.

### 27.3 Extended Preview Staging (`src/extended-preview/`)

`src/extended-preview/` stages unreleased, draft, or experimental extended-set candidates—such as newly proposed non-RGI Unicode characters or work-in-progress extended symbols—before they are promoted to `src/extended/`.

- **Tooling:** Generated by `scripts/extended/gen.py --preview` (sharing `scripts/extended/fit.json`), linted via `bun run lint src/extended-preview`.
- **Current Contents (`72`, wave 12):** Unicode 19.0 candidates accepted at UTC #189 (L2/26-232): `U+20C5` Belarusian ruble sign (L2/26-089), `U+1CED1` calx-2 (L2/26-017), `U+1CED5` retort-2 (L2/25-131), `U+1DB1D–1DB21` letterlike symbols (L2/26-142, reordered by L2/26-259), `U+1DB22–1DB2B` miscellaneous symbols (L2/26-140R) and `U+1DC00–1DC35` Leibnizian Ambiguous Signs (L2/26-143; the five variation sequences are not drawn). Promote to `src/extended/` when Unicode 19.0 is released, re-checking names and glyphs against the final charts.
- **Exclusion from Release Fonts:** Never compiled into default or standard extended release fonts unless explicitly requested via a `--with-preview` build flag.

### 27.4 Web-Only Flags (`src/web-only/`)

`src/web-only/10-flags/flag-<name>.svg` holds flags of self-governing states that have neither an emoji sequence nor an ISO 3166 code: Somaliland, Northern Cyprus and South Ossetia. `scripts/flags/gen_web_only.py` (`bun run build:web-flags`) draws them with the §13 cloth kit, and `build:fonts web` adds them to `dist/web/`. They are never compiled into a font, because an invented code would not work in any other font or app and could clash with a later assignment. A state that gets a real code moves to `src/extended/` or `src/regular/`.

---

## 28. Summary of Generator Action Items (Pre-Phase 5) — All Implemented

Before running Phase 5 (`Sillymoji-COLRv1.ttf` / `Sillymoji-sbix.ttf` mastering), apply these four targeted generator upgrades so the entire catalog inherits every visual improvement automatically:

1. **`scripts/people/hands.py` — Anatomical Hand Overhaul (§15.3):** Replace edge-to-edge horizontal finger stacks, two-capsule kinked thumbs, and straight seam lines with unified palm-and-thumb Bezier contours, naturally staggered curled digits with per-finger cylindrical gradients, a thumb-pad formed by the palm contour (no separate thenar disc), and internal-only contact shadows, following the construction rules in §15.5. Regenerate all hand & gesture sequences.
2. **`scripts/world/objlib.py` — Lineless Hem & Internal-Only Shadow Refactor (§12.7–12.8):** Change `hem=True` from an opaque expanded outer stroke to a subtle inset stroke (`≤ 1.5px`, `24%–35%` opacity) clipped inside the part, and retire the global `layer-shadow` pass behind isolated objects in favor of internal layer-to-layer contact shadows.
3. **`scripts/world/objlib.py` & `scripts/people/hands.py` — `COLRv1` Clip & Group Cleanup (§12.9):** Emit direct `<path fill="url(...)"/>` + single-child `<clipPath>` for single-shape parts (reserving `<mask>` strictly for multi-shape unions) and collapse single-path `<g id="layer-iNN">` wrappers into semantic groups.
4. **`scripts/tools/lint-svg.ts` — Gate 2 & 3 Automation (§18.2):** Add automated checks for multi-child `<clipPath>` XOR hazards, opaque outer-contour strokes, and full-stem ID prefixes on ZWJ sequences.
5. **`scripts/tools/build-fonts.ts` — Multi-Target Font Outputs (§27):** Emit `dist/fonts/Sillymoji-COLRv1.ttf` (strict `src/regular/` RGI only, safe for system-wide fallback) and `dist/fonts/Sillymoji-Extended-COLRv1.ttf` (`src/regular/` + `src/extended/`, with `cmap` format 14 UVS bindings for text-default symbols), plus an optional `--with-preview` flag to include `src/preview/` and `src/extended-preview/` for testing builds.

### 28.1 Implementation Record

| # | Item | Where | Result |
| --- | --- | --- | --- |
| 1 | Hand anatomy | `scripts/people/hands.py` `thumb_up_groups()`, `front_fist_groups()`, `oncoming_groups()`, `side_fist_groups()`; `Group(**skin)`; `kit_lane_B.render_skin(shadow_mask=)` | `👍 👎 👊 ✊ 🤛 🤜` and the four thumb-sign directions use one palm+thumb contour, four staggered finger groups (middle longest, pinky `~72%`, lowest, warmest bounce), per-finger gradients and clipped internal shadows. `290` hand files regenerated. |
| 2 | Inset hem + internal-only shadows | `symbols/symlib.py` `lit()`, `world/objlib.py` `P()`/`finish()` | No outer `#A7B2DB` strokes, no `layer-shadow`. All `875` world, `224` symbol and `5` staged glyphs regenerated and refit. |
| 3 | Clip & group cleanup | `symlib.lit()` | Single filled primitive → one-child `<clipPath>`; `<mask>` kept for unions and strokes. Spaghetti strands moved into three semantic groups (`layer-pasta-strands`, `-fork-strands`, `-fork-wraps`), `28` bold strands, meatball micro-dots replaced by five `≥ 1.8px` dots. |
| 4 | Lint gates | `scripts/tools/lint-svg.ts` | `clipPath-xor`, `outer-stroke`, `duplicate-id`, full-stem id prefix for sequences. The new gates immediately found and fixed: duplicate `layer-sweat` (`1f631`), duplicate `layer-skull` (`2620`), a `10`-child clipPath (`1f92f`, unused, removed) and an off-canvas wing (`1fabd`, redrawn; geometry beyond `0..128` is cut flat by the mask, §25.2). |
| 5 | Multi-target fonts | `scripts/tools/build-fonts.ts`, `scripts/font/uvs.py` | `colrv1` (strict `src/regular/`), `extended` (`src/regular/` + `src/extended/`), `--with-preview` (adds `src/preview/`, `src/extended-preview/`, names get `-Preview`); `bun run build:fonts [web\|colrv1\|extended\|sbix\|cbdt]`. |

---

## 29. Phase 5 — Font Compilation & Web Bundle (Amends Section 08, Rule 4)

`bun run setup:fonts` (once; creates `.venv` from `scripts/font/requirements.txt`) and `bun run build:fonts [web|colrv1|sbix|cbdt]` produce every deliverable into `dist/` (git-ignored, as are `.build/` and `.venv/`).

### 29.1 Deliverables

| File | Contents |
| --- | --- |
| `dist/fonts/Sillymoji-COLRv1.ttf` (about `6 MB`) | `glyf` + `COLR` v1 + `CPAL` + `GSUB` ligatures, `3,972` glyphs, `upem 1024`; strict `src/regular/` RGI only |
| `dist/fonts/Sillymoji-Extended-COLRv1.ttf` (about `12 MB`) | `src/regular/` + `src/extended/` (packed: §29.6); opt-in only, never a system fallback; `cmap 14` binder `scripts/font/uvs.py` (currently binds `0` code points, §27.2) |
| `dist/fonts/Sillymoji-sbix.ttf` (about `60 MB`) | `sbix` strikes `32 / 64 / 128 / 256 px` |
| `dist/fonts/Sillymoji-CBDT.ttf` (about `16 MB`) | `CBDT`/`CBLC` strike `128 px` |
| `dist/web/svg/` | all master SVGs, whitespace-minified (blur kept) |
| `dist/web/png/{32,64,128,256}/` | PNG strikes rendered by `resvg` from the masters |
| `dist/qa/specimen.html`, `dist/qa/colrv1-parity.json` | light/dark `16–96 px` specimen; per-glyph parity |

Sequences (ZWJ, skin tones, flags, keycaps, `FE0F`) come from the `GSUB` ligatures `nanoemoji` derives from the file names (§11.3); verified in a browser for flags, family, `❤️‍🔥` and skin-tone thumbs. The staging areas (`src/preview/`, `src/extended-preview/`) are deliberately **not** compiled unless `--with-preview` is passed.

### 29.2 The `COLRv1` Pre-Processor (`scripts/font/prep_colr.py`)

`COLRv1` has no mask and no blur, and `picosvg` silently **drops `<mask>`** (every lit part then paints its gradient as a full-canvas rectangle). The pre-processor makes the masters font-safe without touching them, using `skia-pathops`:

* **`<mask>` → `<clipPath>` with one compound path.** White shapes are united (strokes outlined with round caps/joins, even-odd holes preserved); near-black leaves (the inset-hem unions, §12.7) are subtracted. Blurred near-black leaves keep their soft edge only over flat or blurred artwork.
* **`feGaussianBlur` → a gradient or traced levels** (`scripts/font/blur.py`). A blurred ellipse becomes one ellipse with a radial gradient; any other shape is blurred on a grid and traced along `3`–`12` evenly spaced levels.
* **A gradient mask (a fade) is composited** (`PaintComposite`, `SRC_IN`). Its stops must be white with varying opacity, or the build stops.

### 29.3 Bitmap Tracks

`sbix` and `CBDT` are built from the **unmodified** masters (`resvg` honours masks and real blur) and are therefore pixel-faithful; `nanoemoji` palette-quantises and zopfli-compresses the PNGs.

### 29.4 Gate 7 — `COLRv1` Parity

`scripts/font/parity.py FONT [--step N]` shapes every stem with HarfBuzz, renders the compiled glyph with `blackrenderer`/Skia and the master with `resvg`, supersamples both `4×`, box-filters to `48 px` and reports mean CIE76 ΔE over white. Result for `Sillymoji-COLRv1.ttf`: **mean about `0.2`, max about `0.6`, `0` of `3,972` glyphs ≥ `2.5`**. Per-glyph data: `all` in `dist/qa/colrv1-parity.json`. The extended font scores a mean of about `0.3` over its own glyphs (`--src src/extended`), and no drawn glyph reaches `1`. The invisible musical controls `1d173`–`1d17a` read `12`–`18` because HarfBuzz hides them.

### 29.5 Known Limitations

| Item | Problem | Recommended fix |
| --- | --- | --- |
| `sbix` size | `~60 MB` (`3,972` glyphs × `4` strikes) | Ship only the `64` and `256` strikes for Apple targets |
| Web SVG weight | `~126 MB` (blur and long paths dominate) | `svgo` path rounding, brotli on the CDN |
| Browser support | Desktop Firefox does not render `CBDT` web fonts; `sbix` is Apple-only | `COLRv1` for the web, `sbix`/`CBDT` for native |
| `03-components` | The nine swatch tiles compile as ordinary glyphs | Confirm per platform whether they belong in the font |
| Fill plus stroke of one path in one part | An outline made by stroking the same path that is filled can render differently in the font (`📲` arrow edge) | Draw the larger outline as its own filled shape |
| Extended font size | About `61,500` of the `65,535` glyphs OpenType allows are in use | Split the subdivision flags into their own font before the set grows by another `~4,000` shapes |

### 29.6 Build Pipeline (`scripts/font/build.py`)

All fonts of one `build:fonts` run are compiled by a single process that uses `nanoemoji` as a library.

* **Glyph cache.** `glyphs.py` compiles each SVG once per toolchain version into `.build/cache`, keyed on content. Fonts share entries (the `128 px` strike serves `sbix` and `CBDT`), a font with unchanged inputs is skipped, and entries unused for `14` days are deleted. `--clean` starts over.
* **Patches.** `fast_picosvg.py` (lazy path strings, memoised geometry, a second try where Skia fails) and `fast_colr.py` (layer-reuse trie, palette index, shape reuse from the largest donor) replace hot spots of the versions pinned in `requirements.txt`. After bumping a pin, compare the font with one built by the stock tools.
* **Packing (extended font only).** Neighbouring layers with the same opaque paint are united when no other glyph reuses their shapes, and the otherwise empty base glyph carries one of the layers. The build stops with a clear message if the font still needs more than `65,535` glyphs.
