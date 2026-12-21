# extended-preview

Staging area for unreleased, draft or experimental *extended-set* candidates (Spec 27.3). Holds 72 Unicode 19.0 candidates accepted at UTC #189: the Belarusian ruble sign, calx-2, retort-2, Leibniz letterlike and miscellaneous symbols `U+1DB1D–1DB2B`, and the Leibnizian Ambiguous Signs `U+1DC00–1DC35` (wave 12).
Generate with `python3 scripts/extended/gen.py --preview` from `scripts/extended/worklist-preview.txt`, lint with
`bun run lint src/extended-preview`. Never compiled into a release font unless `--with-preview` is passed to `bun run build:fonts`.
Layout mirrors `src/regular/` and `src/extended/`: `<NN-group>/<stem>.svg`, ZWJ / skin-tone stems in `<NN-group>/sequences/`; the group is column 3 of the worklist.
