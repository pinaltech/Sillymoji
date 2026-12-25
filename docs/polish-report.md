# Polish report

What the polish job in `docs/polish-prompt.md` changed, directory by directory.

## 1. `regular/05-food-drink`: 100 of 132 designs changed (e7ba75de, spec 1b39836b)

- **Changed:** clumped seeds, crumbs, grains and freckles are evenly spread; floating strokes are anchored or gone. New structure: woven pie lattice (`1f967`), husk veins (`1f33d`), croissant layers (`1f950`), lemon wedge and shrimp segments (`1f958`), broccoli in the bento (`1f371`), juice carton without gaps (`1f9c3`), one-piece walls on `1f365` and `1f96e`. Many stale descriptions corrected.
- **Shared code:** `plate()` has no notch at its ends, and leaf veins start inside the leaf (`food/kit.py`).
- **Tried and dropped:** creases on `1f356` (the original strokes are back), dense piping on `1f9c1`, a spiral through the rim on `1f36d`, a hollow spoon on `1f963`.
- **Spec:** seven proposals, all accepted with tighter wording: R8 (even specks), R12 (marks on a tube follow its visible end), §25.2 (one-piece walls and boxes), the pickle and tamale entries, file names in §25 and §26.
- **Doubtful:** freckles on the red apple (`1f34e`), mango (`1f96d`) and olive (`1fad2`) are the additions most likely to be noticed. The strokes on `1f356` still float, against R22, because every anchored version looked worse.

