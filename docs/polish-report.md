# Polish report

All 25 directories are finished, plus one repair round over the whole set, your four requests about the faces, and your request to fix the weak emojis.

**6,561 of 8,744 designs differ from the start of the job** (skin tones not counted). That is far more than the "most glyphs stay untouched" you asked for, for two reasons. In the extended symbols a rounding error had moved and resized about 2,200 signs, which now sit in the middle without looking any different. And many flags and signs differed from the official drawing. In the regular set, 1,421 of 1,932 designs changed, mostly by details of a pixel or two.

## One step is left for you

`main` is still at 405e6a6e, from before the extended objects (section 21). This checkout has uncommitted changes in `assets/showcase-light.png` and `assets/showcase-dark.png`, first made on 25 December at 19:24 and rebuilt on 26 December at 05:15, not by an agent of mine as far as I can tell. I didn't touch those two files, so the work is on `polish/main`, and the showcase of the finished set is one commit further, on `polish/showcase`. The two uncommitted files are byte for byte what `build:showcase` made from the set before the weak emojis (f154c389), so nothing is lost if you discard them:

```sh
git restore assets/showcase-light.png assets/showcase-dark.png
git switch main && git merge --ff-only polish/showcase
```

## Checks

- `check:generated` passes: every SVG matches its generator.
- All fonts and the web bundle are rebuilt in `dist/`, with and without the preview sets. `qa:parity` passes: 3,972 glyphs, mean difference 0.21, highest 0.56 (`1f38e`), limit 2.5. Before your last request it was 0.27 and 2.33.
- That check caught two faults that only showed in the font, both fixed (a4467259): the chess pawn had a lavender head, and a line ran across the goblin's nose.
- The extended font isn't covered by the check. I ran it anyway: only `1d173` to `1d17a` are over the limit, because text engines hide these invisible control characters.

## Your request: the weak emojis

436 designs are redrawn or repaired. Pictures, before (f154c389) and now, in `.svg-loop/polish/`: `weak-emojis-1.png` (animals and food), `weak-emojis-2.png` (places and objects), `weak-emojis-3.png` (people, faces, signs, flags), and `weak-emojis-doubtful.png`.

- **How:** twelve critics who knew neither the rules nor the history looked at the regular set, large and at 16px, and named about 110 weak entries, many of them whole families. Artists redrew those and went through the extended set. Three more critics checked 380 results, found 322 fine and named the faults of the rest, which are repaired.
- **By directory:** people 109, travel 66, objects 54, smileys 32, animals 27, food 22, flags 21, symbols 20, activities 16; extended set 69, among them 31 regional flags.
- **Best changes:** animals with the heads of their species (`1f9a1 1f9a7 1f412 1f9ab 1f42a 1f99b 1f40e`), wrestlers who grapple (`1f93c`), swimmers in the water (`1f3ca`), cars that are not buses (`1f698 1f694`), the track (`1f6e4`), the airline seat (`1f4ba`), shoes that can stand (`1f460 1f461`), the card index (`1f4c7`), the joker (`1f0cf`), and the dragon of Bhutan.
- **Faces:** glasses, monocle, stars, the long nose and hands are bigger and darker or paler than the face, so they show at 16px.
- **Fonts:** the converter drew blurs in three steps and some fades solid. It now draws both as the SVG files do, which removes that limitation (`1f96d 1f49e`).
- **Descriptions:** the 350 that still said the name twice are fixed, and hair and beards read as a phrase ("person with white hair").
- **Tried and dropped:** a lilac rim on `2714`, six crackers for `1f9e8`, wide-open halves of `1f38a` (a mushroom, then beetle wings), toes on `1f9d8` (beads, then a fist), poles on `1f38c` (§13.4 rules them out), other fizz on `1f37e`, scales on Bhutan's dragon.
- **Kept although a critic named them:** `1f48b 1f4a8 1f37e 1f945 1f4ec`. For `1f37e` and `1f945` every other version looked worse; the others read well enough as they are.

## Unfinished or uncertain

- **Weak at 16px:** the hands of `1f927` and `1fae1`, `1f978` (busy), `1f38c` (pale on white), the digits of `1f51e`, `1f10f`, `1f5bf` (dim on dark), and the arms of Andorra, Moldova and Montserrat, which are only a patch. `1f64d` and `1f64e` look alike there.
- The seals of three regional flags (`idnt idsu ngke`) keep a few crumbs of letters.
- `1f56e` is drawn as a closed book; Noto draws an open one.
- Not every design of the extended symbols and flags was looked at one by one at large size, only on contact sheets. Each was checked in its own directory's round, there partly by measuring.

## Look at these first

Before (start of the job) and now, in `.svg-loop/polish/`:

- `weak-emojis-1.png` to `-3.png` and `weak-emojis-doubtful.png`: your last request, against the state before it
- `faces-six-before-after.png` and `faces-all-before-after.png`: your requests about the faces
- `strongest.png`: 20 of the best changes
- `doubtful.png`: 20 changes you may not like
- `subdivision-flags.png`: regional flags beside their originals

## How many designs changed

| Directory | Changed | All | | Directory | Changed | All |
|:--|--:|--:|:--|:--|--:|--:|
| `regular/01-smileys-emotion` | 116 | 172 | | `extended/01-smileys-emotion` | 10 | 13 |
| `regular/02-people-body` | 254 | 390 | | `extended/02-people-body` | 23 | 29 |
| `regular/03-components` | 4 | 9 | | `extended/04-animals-nature` | 9 | 9 |
| `regular/04-animals-nature` | 124 | 161 | | `extended/05-food-drink` | 1 | 1 |
| `regular/05-food-drink` | 111 | 132 | | `extended/06-travel-places` | 28 | 30 |
| `regular/06-travel-places` | 192 | 221 | | `extended/07-activities` | 372 | 399 |
| `regular/07-activities` | 72 | 85 | | `extended/08-objects` | 323 | 338 |
| `regular/08-objects` | 232 | 268 | | `extended/09-symbols` | 3,533 | 4,785 |
| `regular/09-symbols` | 131 | 224 | | `extended/10-flags` | 818 | 1,128 |
| `regular/10-flags` | 185 | 270 | | `extended-preview/09-symbols` | 17 | 72 |
| `web-only/10-flags` | 2 | 3 | | `preview` (all four) | 4 | 5 |

The sections below count per round, so their numbers are lower: later rounds touched more designs.

## The ten best changes

1. **The faces with white eyes** (`1f631 1f633 1f92a 1f644 1f640 1faea`): clean eyes, and each one says its name.
2. **Hands on faces**: bent fingers, creases and wrists instead of gloves (`1f914 1f917 1f927 1f92d 1fae1`).
3. **Flags that match the real ones:** Serbia, Kiribati, Isle of Man, and the widths, stars and arms of about 170 others.
4. **Regional flags:** 818 of them, with missing parts of coats of arms back and brown and navy no longer turned into red and blue.
5. **The world map** `1f5fa` shows real continents.
6. **The bento** `1f371` is one box with a broccoli; the pie `1f967` has a woven lattice.
7. **Jeans, drum and books** (`1f456 1f941 1f4da`) are built like the real things.
8. **The zodiac** is one series with one line width.
9. **The footprints** `1f463` no longer have left and right swapped.
10. **Shadows and edges:** no more glow around white parts, orange stains on white or coloured hairlines, on about 200 designs.

## Rules that changed

The design spec has 1% more words than before, the rubric 14% more. The rules that matter, each with the mistake it stops:

- **A contact shadow is a dark shade of the surface it falls on** (§12.8, Shader 4): white parts glowed on dark ones, and red ones stained white ones.
- **No coloured hairline along an edge; trims fill the outline** (§12.10).
- **Seams, bands and stripes end at an edge** (R12, R22), and **specks are evenly spread** (R8): loose ends and clumps look like scratches and dirt.
- **Brows, eyes and mouth stay `8px` off the edge of the face, and brows are lighter, except in anger** (§5.3): your request.
- **Eyes with whites, tongues, hands and cats on faces** (§5.2, §14.2): described as they are drawn now.
- **Flags follow the official proportions, star points and turns; identical flags share one function** (§13.3).
- **Signs of one set match in width, height and size** (R7, §27.2).

Every accepted and rejected proposal is named in the sections below.

## Decisions you may want to undo

| Decision | Undo |
|:--|:--|
| Brows, hands, cats and tongues on 87 faces | revert 990eb3cb and a544df49 |
| `1fae5` is a dashed outline without a disc; `1f640` has no paws; `1f924` has no brows | part of 990eb3cb |
| The 436 redrawn weak designs | revert 15552d07; for one design take its old generator code and SVG from c3e7dd63 |
| Paler hands on faces, red stars on `1f929`, eyes in white lenses (`1f913 1f978`) | part of 15552d07 |
| `2714` is violet, `1f9e8` is one cracker, `1f0cf` a jester in a cap, `1fad2` a green and a purple olive | part of 15552d07 |
| The new font converter | revert e158433a |
| Chequer stripe on the taxi `1f695`, real coastlines on `1f5fa` | part of 61ef7293 |
| Flower on `1f4d4`, hills on the screen `1f5a5` | part of 77aa6e50 |
| Outlined letters at their true size, up to 20% different | revert e9adb352 |
| 2,213 traced signs centred | revert 6fb0f051 |
| Softer finger shading on the two darkest skin tones | see section 10 |
| Peru with its state arms, Bonaire with the Dutch flag, Oman's band at a quarter | see section 6 |
| Musical signs all purple | part of 07bc3f20 |

# Directory by directory

## 1. `regular/05-food-drink`: 100 of 132 designs changed (e7ba75de, spec 1b39836b)

- **Changed:** clumped seeds, crumbs, grains and freckles are evenly spread; floating strokes are anchored or gone. New structure: woven pie lattice (`1f967`), husk veins (`1f33d`), croissant layers (`1f950`), lemon wedge and shrimp segments (`1f958`), broccoli in the bento (`1f371`), juice carton without gaps (`1f9c3`), one-piece walls on `1f365` and `1f96e`. Many stale descriptions corrected.
- **Shared code:** `plate()` has no notch at its ends, and leaf veins start inside the leaf (`food/kit.py`).
- **Tried and dropped:** creases on `1f356` (the original strokes are back), dense piping on `1f9c1`, a spiral through the rim on `1f36d`, a hollow spoon on `1f963`.
- **Spec:** seven proposals, all accepted with tighter wording: R8 (even specks), R12 (marks on a tube follow its visible end), §25.2 (one-piece walls and boxes), the pickle and tamale entries, file names in §25 and §26.
- **Doubtful:** the freckles this round put on apple, mango and olive (`1f34e 1f96d 1fad2`) are gone again. The strokes on `1f356` still float, against R22, because every anchored version looked worse.

## 2. `regular/06-travel-places`: 152 of 221 designs changed (61ef7293, spec c3639ead)

- **Changed:** tiled roofs, brick, window bars and fluted columns on buildings; door nets, wipers, grilles and full-length stripes on vehicles; seams on trains, planes and boats; a shaded face on mountains; real coastlines on the world map (`1f5fa`) and more islands on the globes; no dark hairline on the moon phases. Fittings that hovered over roofs now sit on them.
- **Kept:** all 24 clock faces, most weather glyphs, signs, `1f3df`, `1f6d5`, `1f310`, `1f5fe`.
- **Tried and dropped:** shade faces on the purple hills of `1f304`, the Persian Gulf on `1f30d`, three-sided flap outlines on planes, a second locker on `1f692`, window crosses on `1f54c` and `1f54d`.
- **Spec:** accepted R17 (no window crosses on mosques, synagogues, temples, shrines), R22 (seams end at an edge), full-length livery stripes, scenic cards, small rims, new §12.10 (no dark fringe), about 60 stale paths. Rejected: recipes for roofs and mountains, spokes, lamps clear of stripes.
- **Doubtful:** the world map `1f5fa`, the taxi's chequer stripe `1f695` and the riders' hair on `1f3a2` are the most noticeable changes.

## 3. `regular/07-activities`: 67 of 85 designs changed (55e0adb6, spec 985b8618)

- **Changed:** tape and grips wrap their sticks; ball seams meet; medal ribbons have woven edges; the piñata (`1fa85`) has paper scallops, the lacrosse stick (`1f94d`) one continuous net, the tree (`1f384`) hanging garlands; colour fringes are gone from `1f3bd`, `1f9e8`, `1fa81` and `1fa86`; the two X marks on `1f94a` that read as eyes are one lacing.
- **Kept:** the four suits, dice, most balls, fireworks, `265f`, `1f004`, `1f0cf`.
- **Tried and dropped:** fringe as ticks on `1fa85`, a bare wooden throat on `1f3d3`, a ticket border on `1f39f`, a base seam on `1f579`.
- **Spec:** accepted R12 (bands on a stick end in a clean cut), R22 (ball seams), §12.9 (crossing translucent strokes), §12.10 (trims along an outline), §20.4 (paired X marks read as eyes), §20.1 (`clip=` and `g.xf`). Rejected: ribbon bow recipe, rim formula, marks in rings, repainted strands, puck rim.
- **Doubtful:** the scallops on `1fa85` and the coarser net on `1f94d` are the most noticeable changes.

## 4. `regular/08-objects`: 216 of 268 designs changed (77aa6e50, spec b865ec35; the commit title says 214)

- **Changed:** real pockets on the jeans (`1f456`), hems and seams on clothes, gold bands and page edges on books, rings through holes on calendars, a proper hoop on the drum (`1f941`), five separate beads per abacus rod (`1f9ee`), rim seams on every horn, wood grain on handles, a level liquid in the test tube (`1f9ea`), three fingers and two thumbs on the hamsa (`1faac`). Rims on dark objects no longer tint red, gold and white parts.
- **Extended:** `1f568 1f569 1f56a 1f56d 1fbfa` follow their regular siblings.
- **Tried and dropped:** engraved lines on banknotes, a toe seam on `1f45f`, feather barbs on `1f3f9`, a switch on `1f3a4`, shortened ribs on `1fa7b`.
- **Spec:** accepted R22 (clothes and bags), R12 (labels and book bands), R13 (liquids stay level), §20 (rims stay off light parts and under a third of a part). Rejected: recipes for back panels, binder rings, drum hoops, horn rims and wood grain, eyeball holes.
- **Doubtful:** the flower on `1f4d4` and the screen hills on `1f5a5` are the additions most likely to be noticed.

### Letters and digits in the whole set (e9adb352)

A rounding error drew outlined letters up to 20% too large or too small and about 1px off centre. The fix reaches 76 regular and about 1,500 extended glyphs. I looked at all regular ones and at 180 extended ones, including the 120 that change most. To undo it, revert that commit.

## 5. `regular/09-symbols`: 97 of 224 designs changed (2066cdde, spec 0e5d191e)

- **Changed:** geometry only. The 13 zodiac signs are one series of 9px round-ended strokes; media triangles are larger and match their bars; `2795 2796 2797` have equal bars; `2757 2753` and their siblings share cap line, dot and baseline; the eight prohibition signs share ring, slash and clearance; dense kanji have open counters; `2622` follows the official ratios.
- **Kept:** plain circles, squares and diamonds, straight arrows, digit keycaps, most letter tiles.
- **Tried and dropped:** a heavier `1f201`, thinner `%` and `&` on `1f523`, 16px bars on the maths signs.
- **Spec:** accepted R7 (signs of one set match), R18 (clear gap beside a slash), R21 (1.5px on badges), §12.10 (fringes in both directions), §19.1 and §19.2 details. Rejected: per-glyph recipes.
- **Decision:** the reviewer also wanted the pale edge around the dark patches of `26bd` removed. I kept it, because it holds the ball's outline on dark backgrounds.
- **Doubtful:** the zodiac (`2648` to `2653`, `26ce`) and `1f201` are the most visible changes.

## 6. `regular/10-flags`: 172 of 270 designs changed (c58c2cfc, spec 7fb42a7c)

More than expected, because many flags differed from the official design. Each lane compared its flags with the Noto Color Emoji font and, in doubt, with Wikimedia Commons.

- **Changed:** cross and stripe widths (Finland, Iceland, Faroe Islands, Guernsey, Georgia, Aruba), star points and turns (Burundi, Micronesia, Tuvalu, Timor-Leste, Cocos Islands), discs (Bangladesh, Greenland, Japan), real arms instead of generic shields (Serbia, St Helena, Tristan da Cunha, South Georgia, Pitcairn), redrawn emblems (Kiribati, Isle of Man, Hong Kong, Iran, Wales, Chagos Islands). No coloured hairline on white hoists.
- **Identical flags** (Norway/Svalbard/Bouvet, Spain/Ceuta & Melilla, US/Outlying Islands, Australia/Heard & McDonald, France and five territories, Netherlands/Caribbean Netherlands) share one function and render pixel for pixel the same.
- **Tried and dropped:** Tristan's gulls, five volcanoes on El Salvador, cow ovals on Andorra, a heavier edge on Guyana.
- **Spec:** §13.1 (white cloth is the base), §13.3 rules 1 to 4 and 8. Rejected: per-country cross tables, a minimum crest size.
- **Your call:** the Caribbean Netherlands (`1f1e7-1f1f6`) keeps the Dutch flag, its official one, where Noto shows Bonaire's. Peru (`1f1f5-1f1ea`) keeps its state arms, where Noto shows the civil flag. Oman's hoist band (`1f1f4-1f1f2`) stays a quarter wide, although a 2026 decree may widen it to a third.

## 7. `regular/03-components`: 4 of 9 designs changed (21992cb3, spec ae9fba12)

- **How:** five artists drew all nine alone; I took one artist's `1f9b0 1f9b2 1f9b3` and another's `1f9b1`. The five skin swatches are untouched.
- **Changed:** strands run into the hem notches, curls start at the scalloped edge, ears sit behind the bald head, no tile hairline under the shoulders.
- **Tried and dropped:** neck tendons and a nape fold on `1f9b2`, five strands on `1f9b3`, coils that close a lobe into a ball.
- **Spec:** the dark hair ramp in §4.5 now shows the real token values; one rule in §21.2 is shorter. Rejected: rules for curls and strand counts.

## 8. `regular/01-smileys-emotion`: 59 of 172 designs changed (a14c3bad, spec 45290426)

A second look: only named faults, no new detail. Eleven more glyphs changed in their description only.

- **Changed:** temple sweat starts at the outline of the face (`1f605 1f613 1f625 1f630 1f975`); the thumbs of seven faces with hands grow out of the palm; shadows of props, brows and clouds no longer fall on the background; violet, red and brown faces have brow and mouth shadows in their own colour instead of orange; seams and cracks reach their edges (`1f48b 1f48c 1f494 2764-200d-1fa79`); one smooth outline on the monkeys' hands.
- **Kept:** all plain hearts and bubbles, the plain faces, all eyes, brows and expressions.
- **Tried and dropped:** a round start on the sweat streams, a cover for the hairline behind the tongues (it drew a red frame), a clipped nose tip on `1f47a`.
- **Spec:** nine proposals accepted with tighter wording: §5.4b (sweat), §12.8 (blushes and shadows are clipped), §12.7 (opaque cloud hem), §07 (the anchors' wider eye halo is locked), Shader 4 (own-colour shadows), §14.4 (`1f4a2` and `1faef` as drawn). Rejected: translucent shade in §12.10, monkey hands, cracked hearts.
- **Doubtful:** the sweat streams are the most visible change.

## 9. `regular/04-animals-nature`: 115 of 161 designs changed (c65a14a0, spec 3a71e804)

A second look. The number is high because a few repeated faults ran through whole families; most changes are under 2px. No new layer of detail.

- **Changed:** no coloured hairline around pale bellies, cheeks and ear tips; the lavender rim stays on dark parts instead of hazing over red, gold and white; rings, bands and stripes on horns, tails and legs run edge to edge; antennae, tufts and eye stalks grow from behind the body; smoother joints on snake, snail and sauropod. The swan (`1f9a2`) sits in the same water as the duck, the eggs (`1faba`) lie in the nest, the rose (`1f339`) shows its thorns, the monarch (`1facc`) has its dots inside a clean border, the side fin of `1f420` is visible.
- **Kept:** most faces, the penguin, elephant, unicorn, peacock and the evergreen.
- **Tried and dropped:** a rim on the flamingo's bill, strands in the zebra's mane, a rim on the boar's crest, a pink blush on the caterpillar (it looked dirty on lime, so it has none now).
- **Spec:** §22.2 (cool rim on dark parts only, swan), §12.8 (which parts receive shadows), two shortenings. Rejected: a range for eye size, rings on horns, petal creases, belly recipes, which existing rules already cover.
- **Doubtful:** the monarch, the swan's water and the small mouth lines on cow, deer, giraffe and kangaroo are the most noticeable changes.

## 10. `regular/02-people-body`: 209 of 390 designs changed, in every skin tone (a82933a4, spec a6a0fe52)

A second look. Most changes repair one fault in a shared pose or garment, so they appear in every gender and tone. 86 more designs got only a corrected description.

- **Changed:** softer finger shading on the two darkest skin tones, where it read as dark slots; no pale scratch beside finger lines; no coloured hairline around hems, vests, belts, aprons and soles; upper arms run into the shirt (`1f930 1f931 1f37c`); hips stay under the hem; stethoscope, laptop, palette, microphone and bridal neckline are drawn properly; the groom (`1f470-200d-2642`) has lapels like `1f935`.
- **Wrong before:** the footprints (`1f463`) had left and right swapped, and long hair covered the partner's eye and lips in the kiss between two women.
- **Kept:** plain busts, most bare hands, the walkers, `1f646 1f937 1f938 1f9cf`.
- **Tried and dropped:** a snow track under the skis, opacity alone against the dark slots, a square sideburn on `1fac3`.
- **Spec:** §12.10 (trims fill the outline), §15.6 (garment parts along the outline, no hair across a kiss), §15.7 (also for busts; hips measured against the hem), R15 (no pale edge lines on skin). Six repeated passages in §15 are gone. I corrected the shade values for dark skin in §15.5 rule 14 myself, to match the approved drawing.
- **Doubtful:** the finger shading on dark skin reaches every hand in those tones. To undo it, restore the `.45` and `.6` values and the 1.3 blur in `kit_lane_B.py`.
- **Tool:** `review.py regen` now accepts designs that exist only with skin tones.


## 11. `preview/02-people-body`: 0 of 1 design changed (2bb79e12)

Five artists compared `1f440-200d-27a1` with `1f440`: same whites, lenses, glow and catchlights, only the gaze differs. The drawing stays. Both descriptions named a contact shadow that isn't there; they are corrected.

## 12. `preview/04-animals-nature`: 2 of 2 designs changed (f1d4d7ca, spec 50f75de3)

- **How:** five artists drew both alone; I took one artist's vulture and another's orchid, the versions with the fewest marks.
- **Vulture (`1faca`):** a scalloped row of wing feathers with seams that end in the notches, one clean ruff, feet that grip the branch, wrinkles on the bare neck, tail seams, bark lines.
- **Orchid (`1facb`):** tapered veins that grow out of the centre, ribs in the leaves, a crease in bud and sepals.
- **Spec:** all five artists found the same gap on their own: a white part on a dark one cast a pale glow instead of a shadow. §12.8 now says a contact shadow is never lighter than its surface, and `objlib.P()` has a `shadow=` option for it. The reviewer found about 20 older glyphs with that glow; they are on the list for the final round.

## 13. `preview/05-food-drink`: 1 of 1 design changed (c961335d, spec 85798c38)

- Five artists, one bottle (`1fa7f`); I took the quietest version. All five saw the same faults: two level bubbles over a round ruby read as a face, the glass edge stopped at the liquid line, and the ruby looked like a cube.
- **Changed:** the glass wall runs all round, the liquid surface ends at the glass, the ruby has a flat top with facets, the bubbles sit low and off centre, the foot has a seam.
- **Spec:** one proposal on glass edges rejected, because §25.2 and R20 cover it. One repeated sentence in §25.2 is gone.

## 14. `preview/06-travel-places`: 1 of 1 design changed (fd60d001, spec d12d9065)

- Five artists, one inukshuk (`1f6da`), and five nearly equal answers; I took the calmest.
- **Changed:** each stone has a lit top and a shaded side like the rock `1faa8`, casts a shadow on the stone it rests on, and two cracks start at an edge instead of five floating strokes.
- **Spec:** a rule for loose stones was rejected, because existing rules cover it. One sentence in Shader 6 read as if it forbade such planes and is now precise.

## 15. `extended/01-smileys-emotion`: 10 of 13 designs changed (6ac3d889, spec 10ae24c3)

- **Changed:** `1f5e9` and `1f5ee` are exact mirrors of `1f5e8` and `1f5ef`; pearl bubbles have the soft edge of the regular ones instead of a drawn line; the tails of `1f5ea` and `1f5eb` are pointed like `1f4ac`; `2661` and `1f394` have the lobes and cleft of the red heart; the bolt on `1f5f1` casts a dark shadow; the black skull `1f571` has the crack of `1f480` and a narrow rim.
- **Kept:** `1f5f0 1f5f2 263b`.
- **Spec:** §14.4 names the two extended hearts, §27.2 has two lines less. Rejected: a tail recipe, a rim limit for one glyph.
- **Doubtful:** `1f394` and `2661` change their outline the most.

## 16. `extended/02-people-body`: 21 of 29 designs changed (5d69ba10, spec a4bc0ea1)

- **Changed:** the eight dark pointing hands (and `261a 261b` in the symbols) lose their blurred lavender outline and get the narrow inner rim of other dark objects; every cuff has the hem of the regular hands; bumps at thumb and wrist are smooth; the lips `1f5e2` taper into the corners; the foil in `1f93b` no longer looks like an aircraft.
- **Regular glyphs that follow:** `1f91b 1f91c` (corner at the thumb, all tones) and `1f444` (tapered mouth line).
- **Kept:** the five stick figures, `1f58e 1f58f 1f591`.
- **Tried and dropped:** a wider rim, wider foil guards, a smoother heel on `1f592`.
- **Spec:** §15.2 (gloves carry an inner rim, never a glow), §27.2 (extended hands use the regular helpers), two shortenings. Rejected: a rule for stick figures.
- **Doubtful:** without the glow, the dark hands are a little quieter on dark backgrounds.

## 17. `extended/04-animals-nature`: 9 of 9 designs changed (0580c889, spec d247f7eb)

- **How:** five artists drew all nine alone; for each design I took the version with the cleanest joins and the fewest marks (three designs each from two artists, one each from the other three).
- **Cats:** the face is untouched. Bands, masks, straps and glasses arms run to the edge of the head instead of ending as pills; the ninja cat (`1f464`) shows its cheek stripes and has a wrapped sword grip; the astro cat's collar curves with the helmet; the dino hood's teeth grow from its opening; the hacker's hood has a seam and meets the laptop; no orange glow around the head inside a hood.
- **Flowers:** creases start under the centre on `2698` and `1f3f6`, the paper of `1f395` has a pale rim, long folds and a band cut at its edge.
- **Spec:** R12 now names straps and glasses arms. Three history notes in §27.2 are gone. Rejected: a costume rule, shorter whiskers.
- **Doubtful:** the ninja cat's stripes and the bouquet's rim are the most visible additions.

## 18. `extended/05-food-drink`: 1 of 1 design changed (b502a2b0, spec c108a110)

- Five artists, one cup (`26fe`). I took the version in which the cup rests on its saucer; the wide loose shadow made it hover before.
- **Changed:** no pale glow around cup, handle and saucer; crema ring on the coffee and an inner ring on the saucer, as on `2615`.
- **Spec:** §12.8 covers a white part that lies on a dark and a white surface at once. Rejected: one dark colour for both, a steam colour.

## 19. `extended/06-travel-places`: 28 of 30 designs changed (7d405422, spec 8bdf3b64)

- **Changed:** cars, truck, fire engine and locomotive have the doors, wipers, seams and full stripes of their regular siblings; planes are one silhouette with wing seams; roofs of `26eb` and `1f6d4` have tiles; the columns of `26ec` have full-length flutes; the moons have faint craters; the drop's highlight and the sun's pale centre are painted, where the background showed through before.
- **Redrawn from uneven font outlines:** the four rockets (one outline, turned), the stupa (`1f6d3`, it had see-through gaps), the two snowflakes, `2607` and `2608`.
- **Regular glyphs that follow:** `1f3db 1f3e6` (flutes run edge to edge) and `1f3ef` (no pale glow under the walls).
- **Kept:** `263c 26fb`.
- **Spec:** one sentence in §27.2 on how even the parts of a traced sign must be, with a tolerance. Rejected: a ban on tracing, painted highlights as a rule.
- **Doubtful:** the grass and cracks on `26fc` (as on `1faa6`), the cockpit window on `1f6e7 1f6ea` and the craters are the most visible additions.

### Centring in the extended set (6fb0f051)

A rounding error drew 2,213 traced signs slightly too large or too small and off centre. The median distance of the ink from the middle of the square drops from 0.7px to 0, the 90th percentile from 2.5px to 0.1px. No glyph changes its drawing. I measured all of them and looked at the 40 that move most. To undo it, revert that commit.

## 20. `extended/07-activities`: 364 of 399 designs changed (3e2da6c7, spec b6ab4c89)

- **Changed:** playing cards have one index size, a narrow `10` that fits and evenly spaced pips; mahjong and xiangqi pieces have a one-piece wall without notches, and dense characters keep their openings; domino grooves run edge to edge and pips sit in the middle of their half; all chess pieces share one narrow rim; paired eyes on the pixel sprites have one colour.
- **Regular glyphs that follow:** `1f004` (one-piece wall), `265f` (narrow rim), `1f0cf` (no orange shadow on the card).
- **Kept (35):** most pixel sprites, the four rifles, eight tarot cards, the shogi pieces, three dice.
- **Tried and dropped:** smaller pips, a heavier `10`, a long mane line on the knights, lowered glasses on `1f0e5`, snow on the branch tips of `1f0f3`.
- **Spec:** the rule for one-piece walls in §25.2 now names tiles, and §27.2 has the right hem colour for chess pieces and a rule for sprite eyes. Rejected: a card recipe, domino numbers, extra chess rules.
- **Doubtful:** the bird on `1f010` lost an odd limb, and the card pips are a little smaller.

## 21. `extended/08-objects`: 168 of 338 designs changed (07bc3f20, spec 8dfeb4b7)

- **Musical signs (112):** all purple, where clefs and a few signs were blue; partners are true mirrors (`1d110 1d111`, `1d10b`), notes with flags share one head, stem and flag shape, tremolo bars one thickness, rests and bars fill whole pixels at 16px, the pedal flower is one petal turned eight times. Compared with the Unicode 18.0 chart: the strokes on `1d1fd 1d1fe` ran the wrong way, `1d1c3` was as long as `1d1c1`, and `1d1d4 1d1d6 1d1db 1d1dd` lacked the line that joins their notes.
- **Documents and devices (56):** envelopes, pages, folders, phones, disks, printers and keyboards have the folds, seams and caps of their regular siblings; dark objects have a quiet rim; `1f5aa` and `1f5ab` are one drawing in two colours; the gear `26ee` has its handles between the teeth.
- **Regular glyphs that follow:** `1f4dd 1f4c8 1f4c9 1f4ca 1f4b9 1f0cf` (no orange shadow on white paper).
- **Kept (165):** most ornaments, note heads, clefs, dynamics letters, speakers and bells. Five more change only their description.
- **Tried and dropped:** purple strokes on the figured-bass digits (they vanish at 16px), a stronger rim on `1f57f`, a pearl shadow on paper (invisible).
- **Spec:** §12.8 (shadows of red and orange parts on paper), §20 (rim at 50%), §27.2 (colour of notation, crossing bars, length of rests). Rejected: recipes for notes and pages.
- **Doubtful:** `1d1ff` is redrawn after the chart with three staff lines instead of five, and `1d1c3` is small at 16px.

## 22. `extended/09-symbols`: 828 of 4,785 designs changed (1663e26e, spec 19a92076)

- **Letters and characters (about 350):** Japanese and Chinese characters in tiles and circles have lighter strokes, so their openings stay open; letters in unit squares stand apart; days, months and numbers with a full stop share one size; 19 circled characters lose an inner ring that their partners never had; circled digits `2780` to `2793` have the size of the other circled numbers.
- **Scripts (about 290):** runes fill their tile like other signs, hieroglyphs and runes have the same tile as the rest of the set, all clay discs share one ring and one sign size, and small, medium and large SignWriting arrows really differ in size.
- **Signs that showed the wrong form, checked against the Unicode 18.0 chart:** `1f16e` (a struck C, it showed a struck zero), `1f10f`, `1f71a 1f71b` (they showed the sun and the moon), `1f7fd 1f7fe 1f7ff` (outlines, not solid), `1f7f3`, `1ced3 1ced4 1cef5 1cef8 1f541`, `2b4e 2b4f` (short), `1f7ad` (it was the same as `1f7ac`), `2338 2339 233a`.
- **Stars, shapes and pixel art:** eleven stars are one arm turned five times; terminal lines end at the edge of their cell; paired wheels, eyes and windows of pixel pictures have one colour; no glow on dark tiles; partners such as `26d6 26d7` and `268a` to `268f` share one colour.
- **Kept:** 3,957, among them Braille, hexagrams, Tai Xuan Jing, all mosaics and nearly all arrows. 38 of these have a corrected description.
- **Tried and dropped:** more precise scales in `symlib.mtx()` (it moved 57 other designs, 13 of them for the worse), filled Phaistos signs.
- **Spec:** seven short edits in §27.2 (words for weight, separate parts stay apart, signs on discs, one colour for turned pairs, outlined shapes, clipped cells, runes) and two cuts. Rejected: a size table, rings on discs, accents of sprites, partner series, dark tiles.
- **Doubtful:** in `1f10f` the slash covers much of the dollar sign, because the chart asks for a backslash; `2b4e 2b4f` are faint at 16px.

## 23. `extended/10-flags`: 777 of 1,128 designs changed (5d288033, faa4b83d, spec a7dc0c83)

Every subdivision flag was compared with its original from Wikimedia Commons. Examples, each as original, before and after: `.svg-loop/polish/subdivision-flags.png`.

- **Arms and emblems (436 flags in the five lanes):** shifted second copies and slivers beside coats of arms are gone, missing parts are back (Centre-Val de Loire's red border, Podkarpackie's blue bands, Northern Ireland's star, Aceh's scales, Connecticut's grapes), wide emblems and rows of characters no longer shear on the wave, and discs are round.
- **Colours (416 flags):** maroon, navy, tan, brown and buff keep their name (Akita, Murcia, Louisiana, New Jersey, California's bear, Osun), and greens lose their neon tone.
- **Hairlines:** no coloured line along white, gold or pale edges (137 and 58 flags).
- **Kept (351):** 321 flags, the 26 letter tiles, `1f3f1 1f3f2 2690 2691`.
- **Tried and dropped:** the ramps of the national flags for all greens (further from the originals), ring lettering on two Kenyan and Nigerian seals, mottoes that stay unreadable.
- **Code:** the traced data can no longer be overwritten by accident (`fetch_commons.py` needs `--force`), and new recipes are in `retrace_charges.py`, `retrace_europe.py` and `retrace_details.py`. About 250 repairs from three lanes were made with scripts outside the repository: their result is in `subdiv_traced.json`, which is the source.
- **Spec:** §13.1 (emblems that settle as one), §13.4 (always the rectangle), §27.2 (colour names, whole fields, no facets); a long, outdated list of regions is gone.
- **Doubtful:** Yogyakarta and Papua (`idyo idpa`) are lighter than their near-black blue, because no national flag is that dark; small lettering in many seals stays partial.

## 24. `extended-preview/09-symbols`: 17 of 72 designs changed (7c42bfd7, spec 29e89cc3)

- Five artists compared all 72 signs with the charts in the proposals (L2/26-143 and others), most at 500 dpi or more. Two had a bar in the wrong place (`1dc07 1dc14`), one had uneven curls (`1db1e`); the rest match.
- **Dark corners:** thin blue and purple signs turned almost black at the lower corners and vanished on dark backgrounds. That is fixed on 15 signs here and, with the same change, on 339 released signs: all musical signs, the Roman numerals, the Leibnizian signs and 13 single ones. Only colour changed.
- **Spec:** one sentence with a limit for that. Rejected: two recipes for the grid.

## 25. `web-only/10-flags`: 2 of 3 designs changed (c0141114, spec 6ddead9b)

- **Changed:** Northern Cyprus: the star stood too far from the crescent; it now has the official distance and size, and the crescent has the same gap to both stripes. Somaliland: the star was 25% over its official size and is now 11% over; at the official size it fades to grey at 16px. South Ossetia is unchanged.
- **How:** contest of five; all five found the star of Northern Cyprus, three the one of Somaliland.
- **Tried and dropped:** turning crescent and star around the crescent (the star leaves the middle), Somaliland's star at 7.2 and 7.6.
- **Spec:** two proposals for a size limit rejected, because seven approved flags are further off; one repeated sentence in §13.3 removed. Those seven flags went on the revisit list.

### Descriptions (e3f8f8ed)

6,114 descriptions said the name of the emoji twice ("Sillymoji castle: castle: a Japanese castle ..."). They say it once now. No drawing changed.

## Revisit round: 248 designs changed (23925377)

Two faults had been found one by one in several directories, so five artists searched everything except the smileys for them:

- **Glowing and stained shadows:** a white part on a dark one threw a pale glow, and a red, gold or wooden part on a white one left an orange stain. About 150 designs now use a dark shade of the surface itself (food, travel, objects, hands on trousers, beaks on white birds).
- **Coloured hairlines:** a lower part that showed along the edge of an upper one, on about 60 designs, among them 28 flags. Three regional flags had the frame of the source picture traced along with them.
- **Single repairs:** the bento box `1f371` is one box again, the test tube `1f9ea` shows its glass, goggle straps wrap the hat, the ballot crosses `2717 2718` are smooth, and three regional flags are light blue again, not cobalt.
- **Emblem sizes, measured on Wikimedia Commons:** Chile, Cuba, Curaçao, Azerbaijan and Pakistan have the official size; Jordan's star stays 16% and Tunisia's disc 11% over it, because they fade or close up at 16px.
- **Left as it is:** the crossed flags `1f38c` have no poles because the spec wants it so (§13.4).

### Your request: another look at the faces (990eb3cb, spec a544df49)

You said the edited faces still had huge obvious mistakes, and asked whether some of the changes could go to the other faces. You were right on both counts: I had approved the faces at 300px and missed what shows at 900px. 87 of the 172 smileys changed. Pictures: `.svg-loop/polish/faces-six-before-after.png` and `faces-all-before-after.png`, both against the start of the job.

- **How:** two critics who knew neither the rules nor the history listed the faults. Three artists redrew the six faces with white eyes, two more did brows, cats and hands, and I took the best version of each. A third critic then refused seven faces, which were redrawn too.
- **The six faces:** `1f631` has frightened brows, small pupils and real hands with wrists. `1f633` blushes, over a short, tight mouth. `1f92a` has a tongue in one piece. `1f644` rolls both eyes up and to the side, with a crooked mouth. `1f640` is afraid, not surprised, with a cat's mouth. `1faea` has a smooth swollen head and two round eyeballs that push out. The ogre `1f479` only lost an edge in the shade of its eyes.
- **Carried over to other faces:**

| What | Where |
|:--|:--|
| Lighter brows, `8px` clear of the edge | nearly all faces with brows (`1f62d 1f92f 1f479 1f47a` keep theirs). `5.6px` over dark eyes, `4.7px` over white ones and behind glasses, `7px` in anger, because light brows cost anger its force |
| New hands with bent fingers, creases and wrists | `1f914 1f917 1f927 1f92b 1f92d 1f971 1fae1 1fae2 1fae3` |
| New tongue | `1f60b 1f61b 1f61c 1f61d 1f975`; inside open mouths it rises from the floor of the mouth |
| Ears, cheeks and whiskers | all nine cats |

- **Not carried over:** grins and faces without brows stay, because there the eyes would run into the mouth.
- **Redrawn because they missed their name:** `1fae5` is only a dashed outline now, `1f614` looks down, `1f925` and `1f47a` have a nose in one piece, `1f971` no longer eats its hand, `1f924` has no brows (with them it seemed to have four eyes).
- **Tried and dropped:** paws on `1f640` (they looked like fists in every version), an uneven `1faea` (you disliked that), pupils of `1f644` cut by the edge of the eye (looks like a mistake).
- **Doubtful:** `1fae5` is faint at 16px, as it should be. The hands, `1f913` and `1f978` were redrawn once more, see "the weak emojis".
- **To undo it,** revert the two commits.

### Your request: the eyes with white in them (c6ee2c25, spec fe7416f6)

First round. The section above describes how these faces look now.

You asked for the awkward white eyes, `1f631` above all, to be redone. All seven faces with such eyes have new ones: `1f631 1f633 1f92a 1f644 1f640 1f479 1faea`. Before and after: `.svg-loop/polish/eyes-before-after.png`.

- **What was wrong:** the whites were shaded grey like glass balls, the pupils were tiny, and two pieces of code drew the same eye in two ways.
- **How:** five artists redesigned all seven faces, each alone, after comparing at least five constructions. I took one entry whole, so that all seven share one eye; it went through another loop, and a reviewer checked it and wrote the rule.
- **Now:** a plain white oval with a faint shade at the bottom, and the glossy iris of the other smileys at a smaller size. It is taller and wider open on `1f631`, larger and straight ahead on `1f633`, and cut by the upper edge on `1f644`. Nothing outside the eyes changed.
- **Tried and dropped:** a thin warm rim (four of the five artists; it reads as spectacles), a dark lid line (a second eyebrow), a large pupil with a white ring (sweet, not afraid), smaller pupils on `1f631` (grey at 16px).
- **Spec:** §5.2 has a rule for eyes with whites; §4.3, §14.1, §14.3 and rubric R3 no longer contradict it; §06 describes the distorted face as it is.
- To undo it, revert the two commits.

### Your request: the distorted face (607e5186, spec f6b88d5d)

Second round. The head and eyes were redrawn once more, see above.

You passed on a check of `1faea`. Three of its four points were right: the eyes were uneven and looked sideways, the head looked melted rather than bent by a lens, and the wavy mouth looked queasy. The spec itself asked for that, so it changed too. The fourth (ink not plum, highlights missing) was not: the ink is the set's `#3B1A2E` and both eyes had both highlights.

- **How:** five artists, each alone, after at least four constructions; I took the one with the round mouth and the smallest pupils, because it shows shock and not sadness.
- **Now:** one lens formula bends the outline, the whites, the brows and the mouth. Two huge equal eyes look up, and the head is a smooth egg.
- **Tried and dropped:** a plain circle (wistful), a square-ish barrel (toast), eyes that push the outline out (a frog), pupils cut by the lid (`1f644`), a small frown (sad), no brows.

### Your request: proportions of the faces (607e5186, spec f6b88d5d)

Second round, for the six faces only. The next round took the brows and the border to all faces.

Three artists studied each point on its own, down to 16px and on both themes, and came to the same answers. You said the feedback was mostly about faces with white eyes, so those changed: `1f631 1f633 1f92a 1f644 1f640 1faea`. The ogre `1f479` keeps its proportions, since you liked it.

| Your point | Answer | Why |
|:--|:--|:--|
| Brows half as thick as the mouth line | Partly: two thirds, `4.7px` | Half has a contrast of 2.3 to 2.7:1 at 16px and fades; two thirds is the thinnest that averages over 3:1 |
| An invisible border at the edge of the face | Yes, `8px` | The brows were at -0.2 to 3.7px. At 12px and more the forehead goes bald and the emotion fades |
| Features closer to the middle | Yes, 2 to 3px a side | Stronger looks cross-eyed |
| Mouths higher | Yes, 2 to 4px closed, 1.5 to 2px open; `1f92a` stays | Its tilted grin is already high |
| Blush further in | Yes, 5px | More runs under the eyes |
| Brows and eyes lower | Yes, eyes 2 to 3px, brows with them | 4px runs into hands and mouth |
| The same for all faces | Not in this round; later the brows and the border, with other weights | At the same weight angry faces lose their anger, and grins would run into the eyes |

- **Why the ogre works:** its heavy brows lie on the eyes and point to the middle, which reads as anger. Raised brows have to be light.
- Pictures: `eyes-before-after.png`, `brow-weight-study.png`, `face-proportions-study.png` and `face-proportions-other-faces.png` (the trial for other faces) in `.svg-loop/polish/`.
