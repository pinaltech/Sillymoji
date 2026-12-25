Status: running

# Polish board

The orchestrator's memory for `docs/polish-prompt.md`. Read this first after a summary or restart, then compare with
`git worktree list` and `subagent_status`.

Working branch: `main` (the checkout was clean at the start, 698a006a).

## Now

- Directories 1 and 2 are done and on `main`.
- Directory 4 lanes are cut in `../worktrees/tools/d04.py` (rerun for fresh lessons, then `lanes.py d04.json`).
- Directory 3, step 6/7: five lanes reviewed and merged in `../worktrees/sillymoji-d03-int` (`polish/d03-int`). Running: follow-up `d03-F` (run 11eac473; `1fa85` fringe, `1f94d` net, `1f38e` hair rim) and `spec-reviewer` `d03-spec` (run 0b7f81c3, detached copy). Everything else is approved. Then the usual routine, and directory 4.

## Directories

| # | Directory | Designs | State |
|--:|:--|--:|:--|
| 1 | `regular/05-food-drink` | 132 | done |
| 2 | `regular/06-travel-places` | 221 | done |
| 3 | `regular/07-activities` | 85 | in progress |
| 4 | `regular/08-objects` | 268 | todo |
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

`d03-F` and `d03-spec`, see above.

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

None yet.

- d02: R22 (seams end at an edge or another seam, clipped), R17 (no window crosses on mosque, synagogue, temple, shrine), §20.4 (full-length livery stripes; roof signs before the body), §20.1 (scenic cards), §20 (`dark_rim` offset on small parts), §12.10 (no dark fringe around a light part), §06 row 05, about 60 stale paths. Rejected: lamps clear of stripes, spokes, building surfaces recipe, mountains recipe.

## For later directories

- §12.10 fringes to fix: `1f3bd` (d03, armhole trim), `1f458` (d04, white cuffs), `1f41f` (d09, pale belly). Not scanned yet: people, flags, preview, extended.
- d04 `08-objects`, to follow the new R12: `1f941` (hoop should follow the head's front edge, `media.py`), `1f526` (grip lines, `light.py`), `1f52d` (gold rings, slight curve, `tools.py`).
- d05 `09-symbols`, own task for one lane: `symlib.f()` rounds the glyph matrix in `Shape.render()` and `_outline()` to two decimals, so outlined letters are up to 20% too large or small and about 1px off centre. Fix it with six significant digits, keep the letter sizes people see now (adjust the `size` arguments), and correct the centring. Reaches symbols, objects, activities, travel (`$` 1f3e6, `H` 1f3e8, `24` 1f3ea have shifted centres in `travel/build.py` to cancel it) and extended waves. Details in `../worktrees/notes/d02-A/shared.md`.

## Decisions

- 2026-12-25: `git status` was clean, so work goes on `main`.
- 2026-12-25: setup done. Both agents start with the right model, and `restart_self` is available.

## Next steps

The routine that works, per directory (NN):
1. Review: `sheet` of each worktree at 300px, doubtful ones at 460px, copies in `.svg-loop/rv/` of the main checkout (reading images inside a worktree also loads its AGENTS.md). Read reports, `shared.md` and `spec-proposals.md`.
2. Merge all lanes into `../worktrees/sillymoji-dNN-int`, then one fresh `emoji-artist` there fixes the combined fault list and unifies treatments across lanes. At the same time one `spec-reviewer` in a detached copy `sillymoji-dNN-spec` judges all proposals, concatenated in `notes/dNN-spec/proposals.md`.
3. `paste_spec.py`, resume the follow-up artist for artwork that new rules call for, CHANGELOG, `land.sh`, report, board, next directory. Cut the next lanes while agents run.
