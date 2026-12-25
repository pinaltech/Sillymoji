Status: running

# Polish board

The orchestrator's memory for `docs/polish-prompt.md`. Read this first after a summary or restart, then compare with
`git worktree list` and `subagent_status`.

Working branch: `main` (the checkout was clean at the start, 698a006a).

## Now

- Directories 1 to 3 are done and on `main`.
- Directory 4, step 7: all five lanes reviewed, approved and merged in `../worktrees/sillymoji-d04-int` (`polish/d04-int`), nothing sent back. Shared fixes committed there: rims, `path_bbox()` reads arcs, extended horns and bells follow `1f508`/`1f514`. Running: `spec-reviewer` `d04-spec` (run 1f89a7a9, detached copy). Meanwhile I tune the letter scale fix in `../worktrees/sillymoji-let` (`polish/let`, on top of d04-int). Then paste, artwork for new rules, CHANGELOG, `land.sh d04`, report; then the letter scale fix, then directory 5.

## Directories

| # | Directory | Designs | State |
|--:|:--|--:|:--|
| 1 | `regular/05-food-drink` | 132 | done |
| 2 | `regular/06-travel-places` | 221 | done |
| 3 | `regular/07-activities` | 85 | done |
| 4 | `regular/08-objects` | 268 | in progress |
| 5 | `regular/09-symbols` | 224 | todo |
| 6 | `regular/10-flags` | 270 | todo |
| 7 | `regular/03-components` | 9 | todo |
| 8 | `regular/01-smileys-emotion` | 172 | todo |
| 9 | `regular/04-animals-nature` | 161 | todo |
| 10 | `regular/02-people-body` | 390 | todo |
| 11 | `preview/02-people-body` | 1 | todo |
| 12 | `preview/04-animals-nature` | 2 | todo |
| 13 | `preview/05-food-drink` | 1 | todo |
| 14 | `preview/06-travel-places` | 1 | todo |
| 15 | `extended/01-smileys-emotion` | 13 | todo |
| 16 | `extended/02-people-body` | 29 | todo |
| 17 | `extended/04-animals-nature` | 9 | todo |
| 18 | `extended/05-food-drink` | 1 | todo |
| 19 | `extended/06-travel-places` | 30 | todo |
| 20 | `extended/07-activities` | 399 | todo |
| 21 | `extended/08-objects` | 338 | todo |
| 22 | `extended/09-symbols` | 4,785 | todo |
| 23 | `extended/10-flags` | 1,128 | todo |
| 24 | `extended-preview/09-symbols` | 72 | todo |
| 25 | `web-only/10-flags` | 3 | todo |

## Lanes running

`d04-spec` only.

## Tools of mine, outside the repo

- `../worktrees/tools/lanes.py SPEC.json [--check]` checks lane coverage, then makes worktrees, stem files and `brief.md` per lane.
  `../worktrees/tools/d01.py` writes the spec for directory 1; copy it for the next ones. `contest: true` for under 10 designs.
- Launch with the `subagent` tool, `tasks` with `cwd` per worktree; the task text points at the brief.
- `../worktrees/tools/collect.sh ID DIR RUNPREFIX...` prints all reports, shared requests and proposals of a finished directory and copies the review sheets.
- `../worktrees/tools/paste_spec.py REPORT.md`, run in the integration worktree, pastes a reviewer report (Current/New pairs and path tables); check its SKIP lines.
- `../worktrees/tools/land.sh ID DIR "feat msg" "docs msg"` squashes the integration branch, checks regen, fast-forwards `main` and cleans up. Edit CHANGELOG and docs in the integration worktree and commit first.
- The 64-launch cap counts per run tree (one launch call), so it doesn't limit the job.

## Lessons for later briefs

- Scattered marks (freckles, crumbs, grains): plain random placement clumps. Space them (`scatter()` in `food/bake.py`), keep them whole and off edges, hems and holes.
- Replacing a floating mark is better than deleting it if the surface would end up blanker than its neighbours.
- Grooves and strands: two or three faint ones per part. More reads as hair.
- Marks around a tube or can run edge to edge and curve like its visible end.
- A stacked solid is one wall shape under one top shape. Two shifted copies leave kinks at the ends.
- Clip stripes, seams and window bars to their part so they run edge to edge. A pill or round cap that stops short, or sticks out, reads as a sticker.
- Look for a sibling's treatment before inventing one (roof tiles, window bars, door seams): one construction per kind of thing across the whole directory.
- Rims on dark objects: narrow and quiet. The default `dark_rim()` is too wide for anything under 80px and glows on white.
- Two dots over a bar, or a seam under two lamps, read as a face. Check every new dot and line against what is already there.
- Details that failed: paper fringe as ticks (reads as stitches), a net as separate squares, a full second pass of lines on a small handle. Repeated ticks in a row nearly always read as stitches or thorns.
- `DARK_RIM` in `objlib.py` takes `(opacity, (dx, dy))` for a narrow object; ask for an entry in shared.md.
- Letters and digits stay as they are: their size is fixed in the symbols directory.
- Many descriptions were stale: compare every `@sym` text with the drawing.

## Accepted spec edits

- d01: R8 (fine specks evenly spread, minimum distance), R12 (marks on a tube curve like its visible end), §25.2 (upright wall is one shape; a box is one silhouette), §06/§25.3 pickle, §25/§25.1/§26 file names, tamale row. All were EDIT verdicts.

## Revisit list

- d01, low priority: `1f366`, `1f348`, `1f95c` (crossing translucent strokes add up, §12.9), `1f330` (brown under the pale base, §12.10).
- d02, low priority: `1f30d` (blue outside the land at the right edge, §12.10).

- d02: R22 (seams end at an edge or another seam, clipped), R17 (no window crosses on mosque, synagogue, temple, shrine), §20.4 (full-length livery stripes; roof signs before the body), §20.1 (scenic cards), §20 (`dark_rim` offset on small parts), §12.10 (no dark fringe around a light part), §06 row 05, about 60 stale paths. Rejected: lamps clear of stripes, spokes, building surfaces recipe, mountains recipe.

- d03: R12 (tape and grips on a stick), R22 (balls), §12.9 (crossing translucent strokes share one path), §12.10 (trims and caps are not exempt), §20.4 (paired X marks), §20.1 (`clip=` follows `g.xf`). Rejected: bows, rim formula, marks in rings, repainted strands.

## For later directories

- §12.10 fringes to fix: `1f3bd` (d03, armhole trim), `1f458` (d04, white cuffs), `1f41f` (d09, pale belly). Not scanned yet: people, flags, preview, extended.
- d04 `08-objects`, to follow the new R12: `1f941` (hoop should follow the head's front edge, `media.py`), `1f526` (grip lines, `light.py`), `1f52d` (gold rings, slight curve, `tools.py`).
- **Letter scale fix, between d04 and d05, by me:** `Shape.render()` and `_outline()` in `symlib.py` print the matrix with two decimals, so outlined letters are up to 20% too large or small and off centre. The patch is ready and tested in `../worktrees/tools/letter-scale.patch` (`git apply`): it gives scales under 0.1 four significant digits. It touches 49 regular symbols, 8 travel, 8 activities, 11 objects and about 1,500 extended glyphs; I looked at samples of all and they get better (kanji all one size, `WC` no longer small, keycap digits centred). To tune in the same commit: `31` on `1f4c6` runs into the curl, the four banknote signs `1f4b4`-`1f4b7` need one size inside the medallion, `1f4e7`; and reset the three centres in `travel/build.py` (`$` (64, 32), `H` (64, 30), `24` (64, 40)) that were shifted to cancel the error. Then regenerate world, symbols, extended, extended-preview, preview, look at all regular ones and a sample per extended series, and commit as `fix(symbols)`. Only then cut the d05 lanes.

## Decisions

- 2026-12-25: `git status` was clean, so work goes on `main`.
- 2026-12-25: setup done. Both agents start with the right model, and `restart_self` is available.

## Next steps

The routine that works, per directory (NN):
1. Review: `sheet` of each worktree at 300px, doubtful ones at 460px, copies in `.svg-loop/rv/` of the main checkout (reading images inside a worktree also loads its AGENTS.md). Read reports, `shared.md` and `spec-proposals.md`.
2. Merge all lanes into `../worktrees/sillymoji-dNN-int`, then one fresh `emoji-artist` there fixes the combined fault list and unifies treatments across lanes. At the same time one `spec-reviewer` in a detached copy `sillymoji-dNN-spec` judges all proposals, concatenated in `notes/dNN-spec/proposals.md`.
3. `paste_spec.py`, resume the follow-up artist for artwork that new rules call for, CHANGELOG, `land.sh`, report, board, next directory. Cut the next lanes while agents run.
