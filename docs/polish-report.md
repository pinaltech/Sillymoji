# Polish report

What the polish job in `docs/polish-prompt.md` changed, directory by directory.

## 1. `regular/05-food-drink`: 100 of 132 designs changed (e7ba75de, spec 1b39836b)

- **Changed:** clumped seeds, crumbs, grains and freckles are evenly spread; floating strokes are anchored or gone. New structure: woven pie lattice (`1f967`), husk veins (`1f33d`), croissant layers (`1f950`), lemon wedge and shrimp segments (`1f958`), broccoli in the bento (`1f371`), juice carton without gaps (`1f9c3`), one-piece walls on `1f365` and `1f96e`. Many stale descriptions corrected.
- **Shared code:** `plate()` has no notch at its ends, and leaf veins start inside the leaf (`food/kit.py`).
- **Tried and dropped:** creases on `1f356` (the original strokes are back), dense piping on `1f9c1`, a spiral through the rim on `1f36d`, a hollow spoon on `1f963`.
- **Spec:** seven proposals, all accepted with tighter wording: R8 (even specks), R12 (marks on a tube follow its visible end), §25.2 (one-piece walls and boxes), the pickle and tamale entries, file names in §25 and §26.
- **Doubtful:** freckles on the red apple (`1f34e`), mango (`1f96d`) and olive (`1fad2`) are the additions most likely to be noticed. The strokes on `1f356` still float, against R22, because every anchored version looked worse.

## 2. `regular/06-travel-places`: 152 of 221 designs changed (61ef7293, spec c3639ead)

- **Changed:** tiled roofs, brick, window bars and fluted columns on buildings; door nets, wipers, grilles and full-length stripes on vehicles; seams on trains, planes and boats; a shaded face on mountains; real coastlines on the world map (`1f5fa`) and more islands on the globes; no dark hairline on the moon phases. Fittings that hovered over roofs now sit on them.
- **Kept:** all 24 clock faces, most weather glyphs, signs, `1f3df`, `1f6d5`, `1f310`, `1f5fe`.
- **Tried and dropped:** shade faces on the purple hills of `1f304`, the Persian Gulf on `1f30d`, three-sided flap outlines on planes, a second locker on `1f692`, window crosses on `1f54c` and `1f54d`.
- **Spec:** accepted R17 (no window crosses on mosques, synagogues, temples, shrines), R22 (seams end at an edge), full-length livery stripes, scenic cards, small rims, new §12.10 (no dark fringe), about 60 stale paths. Rejected: recipes for roofs and mountains, spokes, lamps clear of stripes.
- **Doubtful:** the world map `1f5fa`, the taxi's chequer stripe `1f695` and the riders' hair on `1f3a2` are the most noticeable changes.

